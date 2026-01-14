import pyodbc

server = r"(localdb)\MSSQLLocalDB"
database = "ecommerce"

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={server};DATABASE={database};"
    "Trusted_Connection=yes;"
)
conn.autocommit = True
cursor = conn.cursor()

cursor.execute("""
IF OBJECT_ID('vendas', 'U') IS NOT NULL DROP TABLE vendas;

CREATE TABLE vendas (
    idVenda INT IDENTITY(1,1) PRIMARY KEY,
    cdCliente INT,
    cdProduto INT,
    cdVendedor INT,
    valor DECIMAL(10,2),
    dtVenda DATE
);
""")

print("✔ Tabela criada: vendas")

cursor.close()
conn.close()
