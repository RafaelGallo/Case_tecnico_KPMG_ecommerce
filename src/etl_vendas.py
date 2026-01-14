"""
ETL de Vendas
-------------
Fluxo:
1. Ler arquivos brutos de vendas
2. Normalizar colunas (cliente/vendedor/produto/valor/data)
3. Aplicar regras de negócio:
    - Excluir vendedor inválido
    - Ajustar valor para vendedor específico
4. Enriquecer dados com informações de clientes, vendedores e produtos
5. Validar e salvar CSV tratado

Configuração carregada via config/config_etl.json
"""

import os
import json
import pandas as pd
from tqdm import tqdm


# Configuração

# Pasta do projeto (pai de /src)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Caminho do arquivo JSON com configurações
CONFIG_PATH = os.path.join(BASE_DIR, "config", "config_etl.json")

# Carrega parâmetros do arquivo de configuração
with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    config = json.load(f)

INPUT_PATH = config["input_path"]
OUTPUT_PATH = config["output_path"]

# Se paths não forem absolutos, converte para caminho raiz do projeto
if not os.path.isabs(INPUT_PATH):
    INPUT_PATH = os.path.join(BASE_DIR, INPUT_PATH)

if not os.path.isabs(OUTPUT_PATH):
    OUTPUT_PATH = os.path.join(BASE_DIR, OUTPUT_PATH)

# Regras de negócio extraídas do config
VENDEDOR_ERRO = config["vendedor_erro"]
VENDEDOR_FIXO = config["vendedor_fixo"]
VALOR_FIXO = config["valor_fixo"]

# Garante que a pasta OUTPUT exista
os.makedirs(OUTPUT_PATH, exist_ok=True)

# Funções
def normalizar_colunas(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normaliza nomes de colunas para um padrão:
        cdCliente, cdVendedor, cdProduto, valor, dtVenda

    Caso alguma coluna esteja ausente, adiciona com valor None.
    """
    rename_dict = {}

    for col in df.columns:
        # Padroniza texto para comparação
        col_norm = col.lower().strip().replace("_", "").replace(" ", "")

        # Detecta qual coluna representa cada campo
        if "cliente" in col_norm:
            rename_dict[col] = "cdCliente"
        elif "vendedor" in col_norm:
            rename_dict[col] = "cdVendedor"
        elif "produto" in col_norm:
            rename_dict[col] = "cdProduto"
        elif "valor" in col_norm:
            rename_dict[col] = "valor"
        elif "data" in col_norm or "venda" in col_norm or col_norm.startswith("dt"):
            rename_dict[col] = "dtVenda"

    # Renomeia conforme dicionário construído
    df = df.rename(columns=rename_dict)

    # Garante que todas as colunas necessárias existam
    required_cols = ["cdCliente", "cdVendedor", "cdProduto", "valor", "dtVenda"]
    for col in required_cols:
        if col not in df.columns:
            df[col] = None

    # Retorna apenas as colunas padronizadas
    return df[required_cols]


def ler_vendedores(path: str) -> pd.DataFrame:
    """
    Lê arquivo Vendedor.txt (formato livre)
    Considera apenas linhas cujo primeiro token é numérico.
    """
    cleaned = []
    with open(path, encoding="latin1") as f:
        for line in f.read().splitlines():
            line = line.strip()
            if not line:
                continue

            parts = line.split()

            # Ignora cabeçalho ou linhas inválidas
            if not parts[0].isdigit():
                continue

            codigo = int(parts[0])
            nome = " ".join(parts[1:])
            cleaned.append([codigo, nome])

    return pd.DataFrame(cleaned, columns=["cdVendedor", "nomeVendedor"])


def ler_produtos(path: str) -> pd.DataFrame:
    """
    Lê arquivo Produto.txt com separador '|'
    Retorna DataFrame com cdProduto, descProduto e estoque
    """
    raw = pd.read_csv(path, sep=";", encoding="latin1", engine="python", header=None)

    # Divide primeira linha para extrair cabeçalho (não é usado depois)
    raw_header = raw.iloc[0, 0].split("|")

    # Divide linhas em colunas
    df = raw.iloc[1:].copy()
    df = df[0].str.split("|", expand=True)
    df.columns = ["cdProduto", "descProduto", "estoque"]

    # Converte campos numéricos
    df["cdProduto"] = df["cdProduto"].astype(int)
    df["estoque"] = df["estoque"].astype(int)

    return df


def ler_dimensao(path: str) -> pd.DataFrame:
    """
    Lê Clientes.csv de forma robusta:
    - Trata linhas quebradas ou com colunas faltantes
    - Ignora registros inválidos
    - Remove duplicados
    """
    with open(path, encoding="latin1") as f:
        linhas = f.read().splitlines()

    header = linhas[0].split(";")
    registros = []

    for linha in linhas[1:]:
        if not linha.strip():
            continue

        campos = linha.split(";")

        # Completa campos faltantes
        if len(campos) < len(header):
            campos += [""] * (len(header) - len(campos))

        campos = campos[:len(header)]

        # Aceita apenas linhas cujo código de cliente é numérico
        if not campos[0].isdigit():
            continue

        registros.append(campos)

    df = pd.DataFrame(registros, columns=header)

    # Limpa espaços e padroniza
    df = df.apply(lambda col: col.astype(str).str.strip())

    # Renomeia primeira coluna
    df = df.rename(columns={header[0]: "cdCliente"})
    df["cdCliente"] = df["cdCliente"].astype(int)

    return df.drop_duplicates(subset="cdCliente")


def carregar_vendas() -> pd.DataFrame:
    """
    Carrega todos os arquivos VendasNN.csv encontrados na pasta de entrada
    Normaliza colunas antes de concatenar.
    """
    arquivos = [
        f for f in os.listdir(INPUT_PATH)
        if f.lower().startswith("vendas") and f.lower().endswith(".csv")
    ]

    print(f"Lendo arquivos de vendas ({len(arquivos)})...")
    dfs = []

    for arq in tqdm(arquivos, desc="Carregando arquivos", unit="arquivo"):
        df_temp = pd.read_csv(os.path.join(INPUT_PATH, arq))
        df_temp = normalizar_colunas(df_temp)
        dfs.append(df_temp)

    df_final = pd.concat(dfs, ignore_index=True)
    print("\nColunas vendas:", df_final.columns.tolist())
    return df_final


def aplicar_regras(df: pd.DataFrame):
    """
    Aplica regras de negócio definidas no config JSON:
    - Exclui vendas de vendedor proibido
    - Ajusta valor para vendedor específico
    Retorna dados tratados e excluídos separadamente.
    """
    df_tratado = df[df["cdVendedor"] != VENDEDOR_ERRO].copy()
    df_erro = df[df["cdVendedor"] == VENDEDOR_ERRO].copy()

    # Ajusta valores de vendedor fixo
    df_tratado.loc[df_tratado["cdVendedor"] == VENDEDOR_FIXO, "valor"] = VALOR_FIXO

    print("\nAplicando regras:")
    print(f"- Excluídas vendedor {VENDEDOR_ERRO}: {len(df_erro)}")
    print(f"- Ajustadas vendedor {VENDEDOR_FIXO}: {len(df_tratado[df_tratado['cdVendedor']==VENDEDOR_FIXO])}")

    return df_tratado, df_erro


def enriquecer(df: pd.DataFrame) -> pd.DataFrame:
    """
    Enriquecer vendas com dados de clientes, vendedores e produtos
    via merge (left join).
    """
    clientes = ler_dimensao(os.path.join(INPUT_PATH, "Clientes.csv"))
    vendedores = ler_vendedores(os.path.join(INPUT_PATH, "Vendedor.txt"))
    produtos = ler_produtos(os.path.join(INPUT_PATH, "Produto.txt"))

    # Conversão explícita
    df["cdCliente"] = df["cdCliente"].astype(int)
    df["cdVendedor"] = df["cdVendedor"].astype(int)
    df["cdProduto"] = df["cdProduto"].astype(int)

    # Junções sucessivas
    df = df.merge(clientes, on="cdCliente", how="left")
    df = df.merge(vendedores, on="cdVendedor", how="left")
    df = df.merge(produtos, on="cdProduto", how="left")

    return df


def validar(df: pd.DataFrame):
    """
    Exibe contagem de linhas e valores nulos por coluna.
    """
    print("\n===== VALIDANDO =====")
    print("Linhas:", len(df))
    print("Nulos:\n", df.isna().sum())


# Main
if __name__ == "__main__":
    print("\n=== INICIANDO ETL MELHORADO ===")

    df_raw = carregar_vendas()
    df_tratado, df_excluido = aplicar_regras(df_raw)
    df_final = enriquecer(df_tratado)
    validar(df_final)

    # Salva arquivos de saída
    df_final.to_csv(os.path.join(OUTPUT_PATH, "vendas_tratadas.csv"), index=False)
    df_excluido.to_csv(os.path.join(OUTPUT_PATH, "vendas_vendedor10.csv"), index=False)

    print("\n=== ETL FINALIZADO ===")