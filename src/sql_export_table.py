import os
import pyodbc
import pandas as pd

# Caminho de saída
output_folder = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\sql"
os.makedirs(output_folder, exist_ok=True)

output_path = os.path.join(output_folder, "vendas_exportada.csv")

# Conexão
conn = pyodbc.connect(
    r"Driver={ODBC Driver 17 for SQL Server};"
    r"Server=(localdb)\MSSQLLocalDB;"
    r"Database=ecommerce;"
    r"Trusted_Connection=yes;"
)

print("Lendo tabela dbo.vendas do SQL Server...")
df = pd.read_sql("SELECT * FROM dbo.vendas", conn)

print(f"Total de linhas lidas: {len(df)}")

print("Salvando CSV...")
df.to_csv(output_path, index=False)

print(f"Exportação concluída com sucesso!")
print(f"Arquivo salvo em: {output_path}")
