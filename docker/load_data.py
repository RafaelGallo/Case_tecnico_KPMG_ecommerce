import psycopg2
import pandas as pd
import sys

# Configuracao
DATABASE_URL = "postgresql://admin:admin123@localhost:5432/ecommerce"
CSV_PATH = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\output\Destino Vendas\vendas_tratadas.csv"

def carregar_dados():
    print("Conectando ao banco de dados...")
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()
    
    print(f"Carregando dados de {CSV_PATH}...")
    df = pd.read_csv(CSV_PATH)
    
    print(f"Total de registros: {len(df)}")
    
    # Converter data
    df['dtVenda'] = pd.to_datetime(df['dtVenda'], format='%d/%m/%Y')
    
    # Inserir dados
    print("Inserindo dados...")
    for idx, row in df.iterrows():
        query = """
        INSERT INTO vendas (cdCliente, cdVendedor, cdProduto, valor, dtVenda,
                            Nome, Pais, Regiao, Cidade, Endereco, Email,
                            nomeVendedor, descProduto, estoque)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        cursor.execute(query, (
            row['cdCliente'], row['cdVendedor'], row['cdProduto'], 
            row['valor'], row['dtVenda'], row.get('Nome'), 
            row.get('Pais'), row.get('Regiao'), row.get('Cidade'),
            row.get('Endereco'), row.get('Email'), row.get('nomeVendedor'),
            row.get('descProduto'), row.get('estoque')
        ))
        
        if (idx + 1) % 100 == 0:
            print(f"  {idx + 1} registros inseridos...")
    
    conn.commit()
    print(f"\n{len(df)} registros inseridos com sucesso!")
    
    # Verificar
    cursor.execute("SELECT COUNT(*) FROM vendas")
    total = cursor.fetchone()[0]
    print(f"Total no banco: {total}")
    
    conn.close()

if __name__ == '__main__':
    try:
        carregar_dados()
    except Exception as e:
        print(f"Erro: {e}")
        sys.exit(1)
