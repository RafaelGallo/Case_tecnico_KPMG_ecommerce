"""
Gerar DB - Cria apenas ecommerce.db
-----------------------------------
Cria banco SQLite a partir dos CSVs processados
"""

import pandas as pd
import sqlite3
import os


# Caminhos
BASE_DIR = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case"
INPUT_DIR = os.path.join(BASE_DIR, "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
DB_PATH = os.path.join(OUTPUT_DIR, "ecommerce.db")


def criar_banco():
    """Cria o banco ecommerce.db"""
    print("=" * 70)
    print("   CRIANDO ecommerce.db")
    print("=" * 70)
    
    # Remove banco antigo
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
        print("\n  → Banco antigo removido")
    
    print(f"\n  → Criando: {DB_PATH}")
    
    # Cria conexão
    conn = sqlite3.connect(DB_PATH)
    
    # 1. Vendas tratadas
    print("\n  [1/4] Carregando vendas...")
    csv_vendas = os.path.join(OUTPUT_DIR, "vendas_tratadas.csv")
    if os.path.exists(csv_vendas):
        df = pd.read_csv(csv_vendas)
        df.to_sql('vendas', conn, if_exists='replace', index=False)
        print(f"  ✓ {len(df)} vendas carregadas")
    
    # 2. Clientes
    print("\n  [2/4] Carregando clientes...")
    csv_clientes = os.path.join(INPUT_DIR, "Clientes.csv")
    if os.path.exists(csv_clientes):
        df = pd.read_csv(csv_clientes, sep=';', encoding='latin1')
        df = df.dropna(how='all')
        df.to_sql('clientes', conn, if_exists='replace', index=False)
        print(f"  ✓ {len(df)} clientes carregados")
    
    # 3. Vendedores
    print("\n  [3/4] Carregando vendedores...")
    txt_vendedor = os.path.join(INPUT_DIR, "Vendedor.txt")
    if os.path.exists(txt_vendedor):
        rows = []
        with open(txt_vendedor, encoding="latin1") as f:
            for line in f.read().splitlines():
                parts = line.split()
                if parts and parts[0].isdigit():
                    rows.append([int(parts[0]), " ".join(parts[1:])])
        df = pd.DataFrame(rows, columns=["cdVendedor", "nomeVendedor"])
        df.to_sql('vendedores', conn, if_exists='replace', index=False)
        print(f"  ✓ {len(df)} vendedores carregados")
    
    # 4. Produtos
    print("\n  [4/4] Carregando produtos...")
    txt_produto = os.path.join(INPUT_DIR, "Produto.txt")
    if os.path.exists(txt_produto):
        raw = pd.read_csv(txt_produto, header=None, sep=";", encoding="latin1")
        df = raw.iloc[1:, 0].str.split("|", expand=True)
        df.columns = ["cdProduto", "descProduto", "estoque"]
        df["cdProduto"] = df["cdProduto"].astype(int)
        df["estoque"] = df["estoque"].astype(int)
        df.to_sql('produtos', conn, if_exists='replace', index=False)
        print(f"  ✓ {len(df)} produtos carregados")
    
    # Criar índices
    print("\n Criando índices...")
    cursor = conn.cursor()
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_vendas_cliente ON vendas(cdCliente)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_vendas_vendedor ON vendas(cdVendedor)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_vendas_produto ON vendas(cdProduto)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_vendas_data ON vendas(dtVenda)")
    print("Índices criados")
    
    # Criar view consolidada
    print("\n Criando view...")
    cursor.execute("""
        CREATE VIEW IF NOT EXISTS vw_vendas_completas AS
        SELECT 
            v.*,
            vend.nomeVendedor,
            p.descProduto
        FROM vendas v
        LEFT JOIN vendedores vend ON v.cdVendedor = vend.cdVendedor
        LEFT JOIN produtos p ON v.cdProduto = p.cdProduto
    """)
    print("View criada")
    
    conn.commit()
    
    # Validação
    cursor.execute("SELECT COUNT(*) FROM vendas")
    total = cursor.fetchone()[0]
    
    cursor.execute("SELECT SUM(valor) FROM vendas")
    valor = cursor.fetchone()[0]
    
    print("\n" + "=" * 70)
    print("BANCO CRIADO COM SUCESSO!")
    print("=" * 70)
    print(f"\nArquivo: ecommerce.db")
    print(f"Local: {OUTPUT_DIR}")
    print(f"Vendas: {total} registros")
    print(f"Total: R$ {valor:,.2f}")
    print(f"Tamanho: {os.path.getsize(DB_PATH) / 1024:.2f} KB")
    print("\n" + "=" * 70 + "\n")
    
    conn.close()

if __name__ == "__main__":
    criar_banco()
