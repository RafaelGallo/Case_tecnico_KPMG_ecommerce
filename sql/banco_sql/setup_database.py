"""
Setup Database - Configuração SQL Server
----------------------------------------
Este script:
1. Cria o banco de dados ecommerce
2. Cria a tabela vendas
3. Cria o usuário teamvendas
4. Cria views úteis para Power BI
5. Valida a configuração
"""

import pyodbc
import sys


def conectar_master():
    """Conecta ao banco master para operações administrativas"""
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            r"SERVER=(localdb)\MSSQLLocalDB;"
            "DATABASE=master;"
            "Trusted_Connection=yes;",
            autocommit=True
        )
        return conn
    except Exception as e:
        print(f"Erro ao conectar ao SQL Server: {e}")
        sys.exit(1)


def conectar_ecommerce():
    """Conecta ao banco ecommerce"""
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            r"SERVER=(localdb)\MSSQLLocalDB;"
            "DATABASE=ecommerce;"
            "Trusted_Connection=yes;"
        )
        return conn
    except Exception as e:
        print(f"Erro ao conectar ao banco ecommerce: {e}")
        sys.exit(1)


def criar_banco_dados():
    """Cria o banco de dados ecommerce se não existir"""
    print("\n[1/5] Criando banco de dados...")
    
    conn = conectar_master()
    cursor = conn.cursor()
    
    # Verifica se o banco já existe
    cursor.execute("""
        SELECT database_id 
        FROM sys.databases 
        WHERE name = 'ecommerce'
    """)
    
    if cursor.fetchone() is None:
        cursor.execute("CREATE DATABASE ecommerce")
        print("  ✓ Banco de dados 'ecommerce' criado")
    else:
        print("  ✓ Banco de dados 'ecommerce' já existe")
    
    cursor.close()
    conn.close()


def criar_tabela_vendas():
    """Cria a tabela vendas"""
    print("\n[2/5] Criando tabela vendas...")
    
    conn = conectar_ecommerce()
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
    print("  ✓ Tabela 'vendas' criada")
    
    # Cria índices para performance
    indices = [
        "CREATE INDEX idx_vendas_cliente ON dbo.vendas(cdCliente)",
        "CREATE INDEX idx_vendas_vendedor ON dbo.vendas(cdVendedor)",
        "CREATE INDEX idx_vendas_produto ON dbo.vendas(cdProduto)",
        "CREATE INDEX idx_vendas_data ON dbo.vendas(dtVenda)"
    ]
    
    for idx_sql in indices:
        cursor.execute(idx_sql)
    
    print("  ✓ Índices criados")
    
    conn.commit()
    cursor.close()
    conn.close()


def criar_usuario_powerbi():
    """Cria o usuário teamvendas para acesso do Power BI"""
    print("\n[3/5] Configurando usuário para Power BI...")
    
    # Conecta ao master para criar login
    conn_master = conectar_master()
    cursor_master = conn_master.cursor()
    
    # Remove login se já existir
    cursor_master.execute("""
        IF EXISTS (SELECT * FROM sys.server_principals WHERE name = 'teamvendas')
        BEGIN
            DROP LOGIN teamvendas
        END
    """)
    
    # Cria o login
    cursor_master.execute("CREATE LOGIN teamvendas WITH PASSWORD = '1q2w3e4r'")
    print("  ✓ Login 'teamvendas' criado")
    
    cursor_master.close()
    conn_master.close()
    
    # Conecta ao banco ecommerce para criar usuário
    conn = conectar_ecommerce()
    cursor = conn.cursor()
    
    # Remove usuário se já existir
    cursor.execute("""
        IF EXISTS (SELECT * FROM sys.database_principals WHERE name = 'teamvendas')
        BEGIN
            DROP USER teamvendas
        END
    """)
    
    # Cria o usuário
    cursor.execute("CREATE USER teamvendas FOR LOGIN teamvendas")
    print("  ✓ Usuário 'teamvendas' criado no banco")
    
    # Concede permissões
    cursor.execute("ALTER ROLE db_datareader ADD MEMBER teamvendas")
    cursor.execute("GRANT SELECT ON dbo.vendas TO teamvendas")
    print("  ✓ Permissões concedidas")
    
    conn.commit()
    cursor.close()
    conn.close()


def criar_views():
    """Cria views úteis para análise no Power BI"""
    print("\n[4/5] Criando views para Power BI...")
    
    conn = conectar_ecommerce()
    cursor = conn.cursor()
    
    # View 1: Vendas Consolidadas
    cursor.execute("""
        IF OBJECT_ID('dbo.vw_vendas_consolidadas', 'V') IS NOT NULL
            DROP VIEW dbo.vw_vendas_consolidadas
    """)
    
    cursor.execute("""
        CREATE VIEW dbo.vw_vendas_consolidadas AS
        SELECT 
            idVenda,
            cdCliente,
            cdProduto,
            cdVendedor,
            valor,
            dtVenda,
            dtInsercao,
            YEAR(dtVenda) AS anoVenda,
            MONTH(dtVenda) AS mesVenda,
            DATENAME(MONTH, dtVenda) AS nomeMes,
            DATEPART(QUARTER, dtVenda) AS trimestre,
            DATENAME(WEEKDAY, dtVenda) AS diaSemana
        FROM dbo.vendas
    """)
    print("  ✓ View 'vw_vendas_consolidadas' criada")
    
    # View 2: Resumo por Vendedor
    cursor.execute("""
        IF OBJECT_ID('dbo.vw_resumo_vendedor', 'V') IS NOT NULL
            DROP VIEW dbo.vw_resumo_vendedor
    """)
    
    cursor.execute("""
        CREATE VIEW dbo.vw_resumo_vendedor AS
        SELECT 
            cdVendedor,
            COUNT(*) AS qtdVendas,
            SUM(valor) AS valorTotal,
            AVG(valor) AS ticketMedio,
            MIN(valor) AS valorMinimo,
            MAX(valor) AS valorMaximo,
            MIN(dtVenda) AS primeiraVenda,
            MAX(dtVenda) AS ultimaVenda
        FROM dbo.vendas
        GROUP BY cdVendedor
    """)
    print("  ✓ View 'vw_resumo_vendedor' criada")
    
    # View 3: Vendas Mensais
    cursor.execute("""
        IF OBJECT_ID('dbo.vw_vendas_mensais', 'V') IS NOT NULL
            DROP VIEW dbo.vw_vendas_mensais
    """)
    
    cursor.execute("""
        CREATE VIEW dbo.vw_vendas_mensais AS
        SELECT 
            YEAR(dtVenda) AS ano,
            MONTH(dtVenda) AS mes,
            COUNT(*) AS qtdVendas,
            SUM(valor) AS valorTotal,
            AVG(valor) AS ticketMedio
        FROM dbo.vendas
        GROUP BY YEAR(dtVenda), MONTH(dtVenda)
    """)
    print("  ✓ View 'vw_vendas_mensais' criada")
    
    # Concede permissões nas views
    cursor.execute("GRANT SELECT ON dbo.vw_vendas_consolidadas TO teamvendas")
    cursor.execute("GRANT SELECT ON dbo.vw_resumo_vendedor TO teamvendas")
    cursor.execute("GRANT SELECT ON dbo.vw_vendas_mensais TO teamvendas")
    print("  ✓ Permissões nas views concedidas")
    
    conn.commit()
    cursor.close()
    conn.close()


def validar_configuracao():
    """Valida se tudo foi configurado corretamente"""
    print("\n[5/5] Validando configuração...")
    
    conn = conectar_ecommerce()
    cursor = conn.cursor()
    
    # Verifica se a tabela existe
    cursor.execute("""
        SELECT COUNT(*) 
        FROM INFORMATION_SCHEMA.TABLES 
        WHERE TABLE_NAME = 'vendas'
    """)
    
    if cursor.fetchone()[0] > 0:
        print("  ✓ Tabela 'vendas' encontrada")
    else:
        print("  ✗ Tabela 'vendas' não encontrada")
    
    # Verifica views
    views = ['vw_vendas_consolidadas', 'vw_resumo_vendedor', 'vw_vendas_mensais']
    for view in views:
        cursor.execute(f"""
            SELECT COUNT(*) 
            FROM INFORMATION_SCHEMA.VIEWS 
            WHERE TABLE_NAME = '{view}'
        """)
        
        if cursor.fetchone()[0] > 0:
            print(f"  ✓ View '{view}' encontrada")
        else:
            print(f"  ✗ View '{view}' não encontrada")
    
    # Verifica usuário
    cursor.execute("""
        SELECT COUNT(*) 
        FROM sys.database_principals 
        WHERE name = 'teamvendas'
    """)
    
    if cursor.fetchone()[0] > 0:
        print("  ✓ Usuário 'teamvendas' encontrado")
    else:
        print("  ✗ Usuário 'teamvendas' não encontrado")
    
    cursor.close()
    conn.close()


def exibir_info_conexao():
    """Exibe informações para conexão no Power BI"""
    print("\n" + "=" * 60)
    print("CONFIGURAÇÃO CONCLUÍDA COM SUCESSO!")
    print("=" * 60)
    print("\nCredenciais para Power BI:")
    print("   Servidor: (localdb)\\MSSQLLocalDB")
    print("   Banco: ecommerce")
    print("   Usuário: teamvendas")
    print("   Senha: 1q2w3e4r")
    print("\nTabelas/Views disponíveis:")
    print("   - dbo.vendas (tabela principal)")
    print("   - dbo.vw_vendas_consolidadas")
    print("   - dbo.vw_resumo_vendedor")
    print("   - dbo.vw_vendas_mensais")
    print("\nPróximo passo: Execute python main.py para carregar dados")
    print("=" * 60 + "\n")

def main():
    """Executa todas as etapas de configuração do banco"""
    print("=" * 60)
    print("   SETUP DATABASE - CASE KPMG E-COMMERCE")
    print("=" * 60)
    
    try:
        criar_banco_dados()
        criar_tabela_vendas()
        criar_usuario_powerbi()
        criar_views()
        validar_configuracao()
        exibir_info_conexao()
        
    except Exception as e:
        print(f"\nERRO durante a configuração: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()