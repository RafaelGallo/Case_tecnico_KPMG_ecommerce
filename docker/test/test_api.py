import psycopg2
import pandas as pd
import sys

DATABASE_URL = "postgresql://admin:admin123@localhost:5432/ecommerce"
CSV_PATH = "../output/vendas_tratadas.csv"

print("=" * 70)
print("CARREGANDO DADOS NO BANCO")
print("=" * 70)

# Conectar
print("\nConectando ao banco...")
conn = psycopg2.connect(DATABASE_URL)
cursor = conn.cursor()
print("Conectado com sucesso!")

# Carregar CSV
print(f"\nCarregando CSV: {CSV_PATH}")
df = pd.read_csv(CSV_PATH)
print(f"Total de registros: {len(df)}")
print(f"Colunas: {list(df.columns)}")

# Converter data
df['dtVenda'] = pd.to_datetime(df['dtVenda'], format='%d/%m/%Y')

# Inserir dados
print("\nInserindo dados...")
sucesso = 0

for idx, row in df.iterrows():
    try:
        query = """
        INSERT INTO vendas (cdCliente, cdVendedor, cdProduto, valor, dtVenda,
                            Nome, Pais, Regiao, Cidade, Endereco, Email,
                            nomeVendedor, descProduto, estoque)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        cursor.execute(query, (
            int(row['cdCliente']), int(row['cdVendedor']), int(row['cdProduto']),
            float(row['valor']), row['dtVenda'],
            row.get('Nome'), row.get('Pais'), row.get('Regiao'),
            row.get('Cidade'), row.get('Endereco'), row.get('Email'),
            row.get('nomeVendedor'), row.get('descProduto'), row.get('estoque')
        ))
        
        sucesso += 1
        if (idx + 1) % 50 == 0:
            print(f"  {idx + 1} registros...")
            conn.commit()
    
    except Exception as e:
        print(f"Erro linha {idx}: {e}")

conn.commit()

# Verificar
cursor.execute("SELECT COUNT(*) FROM vendas")
total = cursor.fetchone()[0]

cursor.execute("SELECT SUM(valor), AVG(valor) FROM vendas")
stats = cursor.fetchone()

print("\n" + "=" * 70)
print(f"Registros inseridos: {sucesso}")
print(f"Total no banco:      {total}")
print(f"Valor total:         R$ {stats[0]:,.2f}")
print(f"Ticket medio:        R$ {stats[1]:,.2f}")
print("=" * 70)

conn.close()
