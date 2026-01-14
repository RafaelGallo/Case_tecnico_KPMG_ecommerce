import pandas as pd
import pyodbc
from pathlib import Path

print("\nCarregando vendas *brutas*...")

INPUT_DIR = Path(r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\input")

arquivos = list(INPUT_DIR.glob("Vendas*.csv"))
if not arquivos:
    raise FileNotFoundError("Nenhum arquivo 'Vendas*.csv' encontrado!")

df = pd.concat([pd.read_csv(f) for f in arquivos], ignore_index=True)

print("\nColunas detectadas:")
print(df.columns.tolist())

# Padroniza nomes (apesar de já estar limpo)
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "")
    .str.replace("_", "")
)

# Garante nomes finais
df = df.rename(columns={
    "cdcliente": "cdCliente",
    "cdproduto": "cdProduto",
    "cdvendedor": "cdVendedor",
    "valor": "valor",
    "dtvenda": "dtVenda"
})

# Criar idVenda sequencial artificial
df.insert(0, "idVenda", range(1, len(df) + 1))

print(f"\nidVenda adicionado automaticamente (1 até {len(df)})")

print("\nColunas finais padronizadas:")
print(df.columns.tolist())
print(f"\nTotal de linhas no bruto: {len(df)}")

# Inserindo no SQL LOCALDB
print("\n🔌 Conectando ao LocalDB...")
conn = pyodbc.connect(
    r"DRIVER={ODBC Driver 17 for SQL Server};"
    r"SERVER=(localdb)\MSSQLLocalDB;"
    r"DATABASE=ecommerce;"
    r"Trusted_Connection=yes;"
)
cursor = conn.cursor()

# Drop tabela se existir
cursor.execute("""
IF OBJECT_ID('dbo.vendas_bruto','U') IS NOT NULL DROP TABLE dbo.vendas_bruto;
""")
conn.commit()

# Cria tabela igual ao CSV bruto expandido
cursor.execute("""
CREATE TABLE dbo.vendas_bruto (
    idVenda INT,
    cdCliente INT,
    cdProduto INT,
    cdVendedor INT,
    valor FLOAT,
    dtVenda VARCHAR(50)
);
""")
conn.commit()

print("Inserindo registros...")
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO dbo.vendas_bruto 
            (idVenda, cdCliente, cdProduto, cdVendedor, valor, dtVenda)
        VALUES (?, ?, ?, ?, ?, ?)
    """,
    row.idVenda,
    row.cdCliente,
    row.cdProduto,
    row.cdVendedor,
    row.valor,
    row.dtVenda)

conn.commit()
cursor.close()
conn.close()

print("\nBRUTO carregado com sucesso!")
print("Verifique com:\n   SELECT COUNT(*) FROM dbo.vendas_bruto")