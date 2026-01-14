import pyodbc
import pandas as pd

CSV_PATH = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\output\vendas_tratadas.csv"

print("Carregando CSV tratado...")
df = pd.read_csv(CSV_PATH)
print(f"Linhas lidas: {len(df)}")

# Converte dtVenda para datetime e formato americano (YYYY-MM-DD)
df["dtVenda"] = pd.to_datetime(df["dtVenda"], format="%d/%m/%Y")
df["dtVenda"] = df["dtVenda"].dt.strftime("%Y-%m-%d")

print("Datas convertidas com sucesso!")

# Conexão ao SQL Server LocalDB
print("🔌 Conectando ao LocalDB...")
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=(localdb)\\MSSQLLocalDB;"
    "DATABASE=ecommerce;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()

print("Inserindo registros na tabela dbo.vendas...")

for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO dbo.vendas (cdCliente, cdProduto, cdVendedor, valor, dtVenda)
        VALUES (?, ?, ?, ?, ?)
    """,
    int(row["cdCliente"]),
    int(row["cdProduto"]),
    int(row["cdVendedor"]),
    float(row["valor"]),
    row["dtVenda"]
    )

conn.commit()
cursor.close()
conn.close()

print("IMPORTAÇÃO CONCLUÍDA — dados inseridos com sucesso!")
