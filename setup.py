"""
Setup - Configuração Inicial do Projeto
---------------------------------------
Este script:
1. Cria a estrutura de pastas necessárias
2. Gera o arquivo de configuração config_etl.json
3. Cria o banco de dados SQL Server LocalDB
4. Cria a tabela de vendas no banco
"""

import os
import json
import pyodbc
import sys


# Obtém o diretório base do projeto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def criar_estrutura_pastas():
    """
    Cria as pastas necessárias para o projeto
    """
    print("\n[1/4] Criando estrutura de pastas...")
    
    pastas = [
        os.path.join(BASE_DIR, "config"),
        os.path.join(BASE_DIR, "data", "input"),
        os.path.join(BASE_DIR, "data", "output")
    ]
    
    for pasta in pastas:
        os.makedirs(pasta, exist_ok=True)
        print(f"  ✓ Pasta criada/verificada: {pasta}")


def criar_arquivo_config():
    """
    Gera o arquivo de configuração JSON com parâmetros do ETL
    """
    print("\n[2/4] Criando arquivo de configuração...")
    
    config = {
        "input_path": "data/input",
        "output_path": "data/output",
        "vendedor_erro": 10,
        "vendedor_fixo": 5,
        "valor_fixo": 100.0,
        "database": {
            "driver": "ODBC Driver 17 for SQL Server",
            "server": "(localdb)\\MSSQLLocalDB",
            "database": "ecommerce",
            "trusted_connection": "yes"
        }
    }
    
    config_path = os.path.join(BASE_DIR, "config", "config_etl.json")
    
    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4, ensure_ascii=False)
    
    print(f"  ✓ Arquivo criado: {config_path}")


def criar_banco_dados():
    """
    Cria o banco de dados SQL Server LocalDB se não existir
    """
    print("\n[3/4] Configurando banco de dados SQL Server...")
    
    try:
        # Conecta ao master para criar o banco
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            r"SERVER=(localdb)\MSSQLLocalDB;"
            "DATABASE=master;"
            "Trusted_Connection=yes;",
            autocommit=True
        )
        cursor = conn.cursor()
        
        # Verifica se o banco já existe
        cursor.execute("""
            SELECT database_id 
            FROM sys.databases 
            WHERE name = 'ecommerce'
        """)
        
        if cursor.fetchone() is None:
            print("  → Criando banco de dados 'ecommerce'...")
            cursor.execute("CREATE DATABASE ecommerce")
            print("  ✓ Banco de dados criado com sucesso")
        else:
            print("  ✓ Banco de dados 'ecommerce' já existe")
        
        cursor.close()
        conn.close()
        
    except pyodbc.Error as e:
        print(f"  ✗ Erro ao criar banco de dados: {e}")
        sys.exit(1)


def criar_tabela_vendas():
    """
    Cria a tabela de vendas no banco de dados
    """
    print("\n[4/4] Criando tabela de vendas...")
    
    try:
        # Conecta ao banco ecommerce
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            r"SERVER=(localdb)\MSSQLLocalDB;"
            "DATABASE=ecommerce;"
            "Trusted_Connection=yes;"
        )
        cursor = conn.cursor()
        
        # Remove a tabela se já existir
        cursor.execute("""
            IF OBJECT_ID('dbo.vendas', 'U') IS NOT NULL
                DROP TABLE dbo.vendas
        """)
        
        # Cria a tabela vendas
        cursor.execute("""
            CREATE TABLE dbo.vendas (
                idVenda INT IDENTITY(1,1) PRIMARY KEY,
                cdCliente INT NOT NULL,
                cdProduto INT NOT NULL,
                cdVendedor INT NOT NULL,
                valor DECIMAL(10,2) NOT NULL,
                dtVenda DATE NOT NULL,
                dtInsercao DATETIME DEFAULT GETDATE()
            )
        """)
        
        conn.commit()
        print("  ✓ Tabela 'vendas' criada com sucesso")
        
        # Cria índices para melhorar performance
        print("  → Criando índices...")
        
        indices = [
            "CREATE INDEX idx_vendas_cliente ON dbo.vendas(cdCliente)",
            "CREATE INDEX idx_vendas_vendedor ON dbo.vendas(cdVendedor)",
            "CREATE INDEX idx_vendas_produto ON dbo.vendas(cdProduto)",
            "CREATE INDEX idx_vendas_data ON dbo.vendas(dtVenda)"
        ]
        
        for idx_sql in indices:
            cursor.execute(idx_sql)
        
        conn.commit()
        print("  ✓ Índices criados com sucesso")
        
        cursor.close()
        conn.close()
        
    except pyodbc.Error as e:
        print(f"  ✗ Erro ao criar tabela: {e}")
        sys.exit(1)


def verificar_prerequisites():
    """
    Verifica se os pré-requisitos estão instalados
    """
    print("\n=== VERIFICANDO PRÉ-REQUISITOS ===")
    
    try:
        import pandas
        print("  ✓ pandas instalado")
    except ImportError:
        print("  ✗ pandas não encontrado. Execute: pip install pandas")
        return False
    
    try:
        import pyodbc
        print("  ✓ pyodbc instalado")
    except ImportError:
        print("  ✗ pyodbc não encontrado. Execute: pip install pyodbc")
        return False
    
    try:
        import tqdm
        print("  ✓ tqdm instalado")
    except ImportError:
        print("  ✗ tqdm não encontrado. Execute: pip install tqdm")
        return False
    
    return True


def main():
    """
    Executa todas as etapas de configuração do projeto
    """
    print("=" * 50)
    print("   SETUP - Pipeline de Vendas")
    print("=" * 50)
    
    # Verifica pré-requisitos
    if not verificar_prerequisites():
        print("\n✗ Instale as dependências antes de continuar")
        sys.exit(1)
    
    # Executa as etapas de setup
    criar_estrutura_pastas()
    criar_arquivo_config()
    criar_banco_dados()
    criar_tabela_vendas()
    
    print("\n" + "=" * 50)
    print("  ✓ SETUP CONCLUÍDO COM SUCESSO!")
    print("=" * 50)
    print("\nPróximos passos:")
    print("  1. Coloque os arquivos de dados em: data/input/")
    print("     - Vendas*.csv")
    print("     - Clientes.csv")
    print("     - Vendedor.txt")
    print("     - Produto.txt")
    print("  2. Execute o pipeline: python main.py")
    print()


if __name__ == "__main__":
    main()