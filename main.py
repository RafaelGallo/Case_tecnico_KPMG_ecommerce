"""
Main - Pipeline Completo de Vendas 
-----------------------------------------------
Fluxo:
1. ETL dos arquivos brutos
2. Aplicação de regras de negócio
3. Enriquecimento com dimensões
4. Salvar CSV tratado
5. Carregar no banco SQL Server LocalDB
"""

import os
import json
import pandas as pd
import pyodbc
from tqdm import tqdm
import sys


# Configuração geral
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config", "config_etl.json")

# Carrega o arquivo de configuração JSON que contém parâmetros do ETL
with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    config = json.load(f)

# Define o caminho onde estão os arquivos de entrada (vendas, clientes, produtos, vendedores)
INPUT_PATH = config["input_path"]
OUTPUT_PATH = config["output_path"]

# Converte INPUT_PATH para caminho absoluto caso seja relativo
if not os.path.isabs(INPUT_PATH):
    INPUT_PATH = os.path.join(BASE_DIR, INPUT_PATH)

# Converte OUTPUT_PATH para caminho absoluto caso seja relativo
if not os.path.isabs(OUTPUT_PATH):
    OUTPUT_PATH = os.path.join(BASE_DIR, OUTPUT_PATH)

# Carrega as configurações de regras de negócio do arquivo config
VENDEDOR_ERRO = config["vendedor_erro"]
VENDEDOR_FIXO = config["vendedor_fixo"]
VALOR_FIXO = config["valor_fixo"]

# Cria o diretório de saída caso não exista
os.makedirs(OUTPUT_PATH, exist_ok=True)

# Cria o diretório "Destino Vendas" para as vendas do vendedor 10
DESTINO_VENDAS = os.path.join(OUTPUT_PATH, "Destino Vendas")
os.makedirs(DESTINO_VENDAS, exist_ok=True)


def verificar_arquivos_necessarios():
    """
    Verifica se todos os arquivos necessários existem na pasta de input
    """
    print(f"\nVerificando arquivos em: {INPUT_PATH}")
    
    if not os.path.exists(INPUT_PATH):
        print(f"ERRO: Pasta de input não encontrada!")
        print(f"   Esperado: {INPUT_PATH}")
        sys.exit(1)
    
    # Lista todos os arquivos na pasta
    todos_arquivos = os.listdir(INPUT_PATH)
    print(f"\nArquivos encontrados na pasta:")
    for arq in todos_arquivos:
        print(f"   - {arq}")
    
    # Verifica arquivos de vendas
    arquivos_vendas = [f for f in todos_arquivos if f.lower().startswith("vendas") and f.endswith(".csv")]
    
    if len(arquivos_vendas) == 0:
        print(f"\nERRO: Nenhum arquivo de vendas encontrado!")
        print(f"   Os arquivos devem começar com 'vendas' ou 'Vendas' e terminar com '.csv'")
        print(f"\nCertifique-se de que os arquivos estão em: {INPUT_PATH}")
        sys.exit(1)
    
    print(f"\n✓ Encontrados {len(arquivos_vendas)} arquivo(s) de vendas:")
    for arq in arquivos_vendas:
        tamanho = os.path.getsize(os.path.join(INPUT_PATH, arq))
        print(f"   - {arq} ({tamanho:,} bytes)")
    
    # Verifica arquivos obrigatórios
    arquivos_obrigatorios = {
        "Clientes.csv": "Dimensão de clientes",
        "Vendedor.txt": "Dimensão de vendedores",
        "Produto.txt": "Dimensão de produtos"
    }
    
    print(f"\nVerificando arquivos de dimensão:")
    faltando = []
    
    for arquivo, descricao in arquivos_obrigatorios.items():
        caminho = os.path.join(INPUT_PATH, arquivo)
        if os.path.exists(caminho):
            tamanho = os.path.getsize(caminho)
            print(f"{arquivo} ({tamanho:,} bytes) - {descricao}")
        else:
            print(f"{arquivo} - NÃO ENCONTRADO")
            faltando.append(arquivo)
    
    if faltando:
        print(f"\nERRO: Arquivos obrigatórios não encontrados:")
        for arq in faltando:
            print(f"   - {arq}")
        print(f"\nColoque todos os arquivos em: {INPUT_PATH}")
        sys.exit(1)
    
    print(f"\nTodos os arquivos necessários foram encontrados!")
    return arquivos_vendas

# ETL
def normalizar_colunas(df):
    """
    Normaliza os nomes das colunas dos arquivos de vendas para um padrão único
    """
    rename_dict = {}
    for col in df.columns:
        col_norm = col.lower().strip().replace("_", "").replace(" ", "")
        if "cliente" in col_norm:
            rename_dict[col] = "cdCliente"
        elif "vendedor" in col_norm:
            rename_dict[col] = "cdVendedor"
        elif "produto" in col_norm:
            rename_dict[col] = "cdProduto"
        elif "valor" in col_norm:
            rename_dict[col] = "valor"
        elif "data" in col_norm or col_norm.startswith("dt"):
            rename_dict[col] = "dtVenda"

    df = df.rename(columns=rename_dict)

    required = ["cdCliente", "cdVendedor", "cdProduto", "valor", "dtVenda"]
    for col in required:
        if col not in df.columns:
            df[col] = None
    return df[required]


# Lê o arquivo de dimensão de clientes (CSV delimitado por ponto e vírgula)
def ler_dimensao_clientes(path):
    """
    Lê o arquivo de clientes e retorna um DataFrame
    """
    with open(path, encoding="latin1") as f:
        linhas = f.read().splitlines()
    header = linhas[0].split(";")
    registros = []
    for linha in linhas[1:]:
        campos = linha.split(";")
        campos = (campos + [""] * len(header))[:len(header)]
        if campos[0].isdigit():
            registros.append(campos)
    df = pd.DataFrame(registros, columns=header)
    df = df.rename(columns={header[0]: "cdCliente"})
    df["cdCliente"] = df["cdCliente"].astype(int)
    return df


# Lê o arquivo de vendedores (TXT com formato: código nome)
def ler_vendedores(path):
    """
    Lê o arquivo de vendedores e retorna um DataFrame
    """
    rows = []
    with open(path, encoding="latin1") as f:
        for line in f.read().splitlines():
            parts = line.split()
            if parts and parts[0].isdigit():
                rows.append([int(parts[0]), " ".join(parts[1:])])
    return pd.DataFrame(rows, columns=["cdVendedor", "nomeVendedor"])


# Lê o arquivo de produtos (CSV com delimitador especial pipe |)
def ler_produtos(path):
    """
    Lê o arquivo de produtos e retorna um DataFrame
    """
    raw = pd.read_csv(path, header=None, sep=";", encoding="latin1")
    df = raw.iloc[1:, 0].str.split("|", expand=True)
    df.columns = ["cdProduto", "descProduto", "estoque"]
    df["cdProduto"] = df["cdProduto"].astype(int)
    df["estoque"] = df["estoque"].astype(int)
    return df

# Carrega todos os arquivos de vendas (que começam com "vendas") e concatena em um único DataFrame
def carregar_vendas(arquivos_vendas):
    """
    Carrega dinamicamente todos os arquivos de vendas da pasta input
    """
    dfs = []
    for arq in tqdm(arquivos_vendas, desc="Carregando vendas"):
        try:
            df_temp = pd.read_csv(os.path.join(INPUT_PATH, arq))
            df_temp = normalizar_colunas(df_temp)
            dfs.append(df_temp)
        except Exception as e:
            print(f"\n⚠ Erro ao processar {arq}: {e}")
    
    if len(dfs) == 0:
        print("\n❌ ERRO: Nenhum arquivo de vendas pôde ser carregado!")
        sys.exit(1)
    
    return pd.concat(dfs, ignore_index=True)

# Aplica as regras de negócio: separa vendas com vendedor erro e aplica valor fixo para vendedor específico
def aplicar_regras(df):
    """
    Aplica as regras de negócio:
    - Remove vendedor erro (ID 10)
    - Aplica valor fixo de R$ 70 para vendedor 7
    """
    df_ok = df[df["cdVendedor"] != VENDEDOR_ERRO].copy()
    df_erro = df[df["cdVendedor"] == VENDEDOR_ERRO].copy()
    
    # Aplica valor fixo de R$ 70 para o vendedor 7
    df_ok.loc[df_ok["cdVendedor"] == VENDEDOR_FIXO, "valor"] = VALOR_FIXO
    
    return df_ok, df_erro

# Enriquece o DataFrame de vendas com dados de clientes, vendedores e produtos
def enriquecer(df):
    """
    Faz o merge com as dimensões de clientes, vendedores e produtos
    """
    clientes = ler_dimensao_clientes(os.path.join(INPUT_PATH, "Clientes.csv"))
    vendedores = ler_vendedores(os.path.join(INPUT_PATH, "Vendedor.txt"))
    produtos = ler_produtos(os.path.join(INPUT_PATH, "Produto.txt"))
    
    df = df.merge(clientes, on="cdCliente", how="left")
    df = df.merge(vendedores, on="cdVendedor", how="left")
    df = df.merge(produtos, on="cdProduto", how="left")
    
    return df

# SQL Loader
def carregar_sql(df):
    """
    Carrega os dados tratados no SQL Server LocalDB
    """
    try:
        # Converte a coluna dtVenda para formato datetime antes de inserir
        df_sql = df.copy()
        df_sql['dtVenda'] = pd.to_datetime(df_sql['dtVenda'], errors='coerce')
        
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            r"SERVER=(localdb)\MSSQLLocalDB;"
            "DATABASE=ecommerce;"
            "Trusted_Connection=yes;"
        )
        cursor = conn.cursor()

        # Limpa a tabela antes de inserir novos dados
        cursor.execute("DELETE FROM dbo.vendas")

        # Insere os dados linha por linha
        for _, row in tqdm(df_sql.iterrows(), total=len(df_sql), desc="Inserindo SQL"):
            cursor.execute("""
                INSERT INTO dbo.vendas (
                    cdCliente, cdProduto, cdVendedor, valor, dtVenda
                ) VALUES (?, ?, ?, ?, ?)""",
                int(row.cdCliente), 
                int(row.cdProduto), 
                int(row.cdVendedor),
                float(row.valor), 
                row.dtVenda
            )

        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"\n⚠ Aviso: Não foi possível conectar ao SQL Server: {e}")
        print("   Os arquivos CSV foram gerados, mas os dados não foram carregados no banco.")
        return False

def gerar_relatorio_execucao(vendas_bruto, vendas_trat, vendas_erro):
    """
    Gera um relatório resumido da execução do pipeline
    """
    print("\n" + "=" * 60)
    print("   RELATÓRIO DE EXECUÇÃO")
    print("=" * 60)
    print(f"\nTotal de registros carregados: {len(vendas_bruto):,}")
    print(f"✓ Registros válidos processados: {len(vendas_trat):,}")
    print(f"✗ Registros com erro (Vendedor 10): {len(vendas_erro):,}")
    print(f"\nValor total de vendas válidas: R$ {vendas_trat['valor'].sum():,.2f}")
    
    # Estatísticas por vendedor
    print("\nTop 5 Vendedores (por quantidade):")
    top_vendedores = vendas_trat.groupby('cdVendedor').size().sort_values(ascending=False).head()
    for vend, qtd in top_vendedores.items():
        print(f"   Vendedor {vend}: {qtd:,} vendas")
    
    print("\n✓ Arquivos gerados:")
    print(f" - {OUTPUT_PATH}/vendas_tratadas.csv")
    print(f" - {DESTINO_VENDAS}/vendas_vendedor10.csv")
    print("=" * 60)


# Main Run
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("   PIPELINE DE VENDAS - CASE KPMG E-COMMERCE")
    print("=" * 60)

    # Verifica se todos os arquivos necessários existem
    arquivos_vendas = verificar_arquivos_necessarios()

    # Etapa 1: Carrega e normaliza todos os arquivos de vendas
    print("\n[1/6] Carregando arquivos de vendas...")
    vendas_bruto = carregar_vendas(arquivos_vendas)
    print(f"✓ {len(vendas_bruto):,} registros carregados")

    # Etapa 2: Aplica as regras de negócio e separa vendas válidas das inválidas
    print("\n[2/6] Aplicando regras de negócio...")
    vendas_trat, vendas_erro = aplicar_regras(vendas_bruto)
    print(f"{len(vendas_trat):,} vendas válidas")
    print(f"{len(vendas_erro):,} vendas com erro (vendedor 10)")

    # Etapa 3: Enriquece os dados com informações de clientes, vendedores e produtos
    print("\n[3/6] Enriquecendo dados com dimensões...")
    vendas_final = enriquecer(vendas_trat)
    print(f"✓ Dados enriquecidos com sucesso")

    # Etapa 4: Salva o DataFrame tratado e enriquecido em CSV
    print("\n[4/6] Salvando arquivos CSV...")
    vendas_final.to_csv(os.path.join(OUTPUT_PATH, "vendas_tratadas.csv"), index=False, encoding="utf-8-sig")
    print(f"✓ Arquivo salvo: vendas_tratadas.csv")

    # Etapa 5: Salva as vendas com erro (vendedor ID 10) em arquivo separado na pasta "Destino Vendas"
    vendas_erro.to_csv(os.path.join(DESTINO_VENDAS, "vendas_vendedor10.csv"), index=False, encoding="utf-8-sig")
    print(f"✓ Arquivo salvo: Destino Vendas/vendas_vendedor10.csv")

    # Etapa 6: Carrega os dados tratados no banco SQL Server LocalDB
    print("\n[5/6] Carregando dados no SQL Server...")
    sql_ok = carregar_sql(vendas_final)
    if sql_ok:
        print(f"✓ {len(vendas_final):,} registros inseridos no banco")

    # Etapa 7: Gera relatório de execução
    print("\n[6/6] Gerando relatório...")
    gerar_relatorio_execucao(vendas_bruto, vendas_trat, vendas_erro)
    print("\nPIPELINE CONCLUÍDO COM SUCESSO!\n")
