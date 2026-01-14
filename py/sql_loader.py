import os
import pandas as pd
import pyodbc

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE_DIR, "output", "vendas_tratadas.csv")

# Ajuste o server conforme seu ambiente
CONN_STR = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=(localdb)\\MSSQLLocalDB;"
    "DATABASE=ecommerce;"
    "Trusted_Connection=yes;"
)

print("Carregando CSV tratado...")
df = pd.read_csv(CSV_PATH)

print(f"Registros carregados do CSV: {len(df)}")

# Converte dtVenda de string dd/mm/yyyy para formato datetime
df["dtVenda"] = pd.to_datetime(df["dtVenda"], format="%d/%m/%Y", errors="coerce")

if df["dtVenda"].isna().sum() > 0:
    print("Atenção: datas inválidas encontradas em dtVenda.")

conn = pyodbc.connect(CONN_STR)
cursor = conn.cursor()

insert_sql = """
INSERT INTO dbo.vendas (
    cdCliente, cdProduto, cdVendedor, valor, dtVenda,
    Nome, Pais, Regiao, Cidade, Endereco, Email,
    nomeVendedor, descProduto, estoque
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

print("Inserindo registros na tabela dbo.vendas...")

for _, row in df.iterrows():
    cursor.execute(
        insert_sql,
        int(row["cdCliente"]),
        int(row["cdProduto"]),
        int(row["cdVendedor"]),
        float(row["valor"]),
        row["dtVenda"],
        row.get("Nome", None),
        row.get("Pais", None),
        row.get("Regiao", None),
        row.get("Cidade", None),
        row.get("Endereco", None),
        row.get("Email", None),
        row.get("nomeVendedor", None),
        row.get("descProduto", None),
        int(row["estoque"]) if not pd.isna(row["estoque"]) else None
    )

conn.commit()
cursor.close()
conn.close()

print("Importação finalizada com sucesso.")
