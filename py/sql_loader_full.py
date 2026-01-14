import os
import pandas as pd
import pyodbc
from tqdm import tqdm

# ===== CONFIG =====
CSV_PATH = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\output\vendas_tratadas.csv"

SERVER = "localhost"
DATABASE = "KPMG"
USERNAME = "sa"
PASSWORD = "your_password_here"   # troque!

# ===== CONEXÃO =====
conn = pyodbc.connect(
    f"DRIVER={{ODBC Driver 17 for SQL Server}};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    f"UID={USERNAME};"
    f"PWD={PASSWORD}"
)
cursor = conn.cursor()

print("\n=== Conectado ao SQL Server ===")

# ===== 1. DROP + CREATE TABLE =====
print("\nRemovendo tabela dbo.vendas (se existir)...")
cursor.execute("IF OBJECT_ID('dbo.vendas','U') IS NOT NULL DROP TABLE dbo.vendas;")
conn.commit()

print("Criando tabela dbo.vendas...")
cursor.execute("""
CREATE TABLE dbo.vendas (
    cdCliente    INT,
    cdProduto    INT,
    cdVendedor   INT,
    valor        DECIMAL(10,2),
    dtVenda      DATE,

    Nome         NVARCHAR(200),
    Pais         NVARCHAR(100),
    Regiao       NVARCHAR(100),
    Cidade       NVARCHAR(100),
    Endereco     NVARCHAR(200),
    Email        NVARCHAR(200),

    nomeVendedor NVARCHAR(100),
    descProduto  NVARCHAR(200),
    estoque      INT
);
""")
conn.commit()
print("✔ Tabela criada com sucesso")

# ===== 2. CARREGAR CSV =====
print("\nCarregando CSV tratado...")
df = pd.read_csv(CSV_PATH)
print(f"Registros carregados: {len(df)}")

# ===== 3. INSERT ROWS =====
print("\nInserindo registros na tabela...")

for _, row in tqdm(df.iterrows(), total=len(df)):
    cursor.execute("""
        INSERT INTO dbo.vendas (
            cdCliente, cdProduto, cdVendedor, valor, dtVenda,
            Nome, Pais, Regiao, Cidade, Endereco, Email,
            nomeVendedor, descProduto, estoque
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, 
    int(row.cdCliente),
    int(row.cdProduto),
    int(row.cdVendedor),
    float(row.valor),
    row.dtVenda,
    row.Nome,
    row.Pais,
    row.Regiao,
    row.Cidade,
    row.Endereco,
    row.Email,
    row.nomeVendedor,
    row.descProduto,
    int(row.estoque)
    )

conn.commit()
print("\n✔ Dados inseridos com sucesso!")

cursor.close()
conn.close()
print("=== Processo concluído ===")
