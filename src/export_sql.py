import pyodbc

server = r"(localdb)\MSSQLLocalDB"
database = "ecommerce"
output = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\sql\vendas_dump.sql"

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={server};DATABASE={database};"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()

cursor.execute("SELECT cdCliente, cdProduto, cdVendedor, valor, dtVenda FROM vendas")
rows = cursor.fetchall()

with open(output, "w", encoding="utf-8") as f:
    f.write("INSERT INTO vendas (cdCliente, cdProduto, cdVendedor, valor, dtVenda) VALUES\n")

    for i, row in enumerate(rows):
        line = f"({row[0]}, {row[1]}, {row[2]}, {row[3]}, '{row[4]}')"
        f.write(line + (",\n" if i < len(rows)-1 else ";\n"))

print(f"✔ Dump SQL salvo em:\n{output}")
