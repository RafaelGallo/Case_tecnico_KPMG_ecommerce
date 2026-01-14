import pyodbc

server = r"(localdb)\MSSQLLocalDB"

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={server};"
    "Trusted_Connection=yes;"
)
conn.autocommit = True
cursor = conn.cursor()

cursor.execute("IF DB_ID('ecommerce') IS NULL CREATE DATABASE ecommerce;")

print("Banco criado/verificado: ecommerce")

cursor.close()
conn.close()
