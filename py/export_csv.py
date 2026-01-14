import pyodbc
import pandas as pd

server = r"(localdb)\MSSQLLocalDB"
database = "ecommerce"

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={server};DATABASE={database};"
    "Trusted_Connection=yes;"
)

df = pd.read_sql("SELECT * FROM vendas", conn)

output = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\sql\vendas_export.csv"
df.to_csv(output, index=False)

print(f"Exportado para: {output}")
