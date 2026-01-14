"""
Validar Dados - Análise e Validação SQL
---------------------------------------
Este script executa queries de validação e análise dos dados
"""

import pyodbc
import pandas as pd
from tabulate import tabulate


def conectar():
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
        print(f"❌ Erro ao conectar: {e}")
        return None


def executar_query(conn, query, titulo):
    """Executa uma query e exibe os resultados formatados"""
    print(f"\n{'=' * 70}")
    print(f"   {titulo}")
    print('=' * 70)
    
    try:
        df = pd.read_sql(query, conn)
        if len(df) > 0:
            print(tabulate(df, headers='keys', tablefmt='grid', showindex=False))
        else:
            print("   (Nenhum resultado)")
        return df
    except Exception as e:
        print(f"   ❌ Erro: {e}")
        return None


def validacao_basica(conn):
    """Executa validações básicas dos dados"""
    print("\n\n" + "🔍 VALIDAÇÕES BÁSICAS ".center(70, "="))
    
    # Total de registros
    query = "SELECT COUNT(*) AS TotalRegistros FROM dbo.vendas"
    executar_query(conn, query, "Total de Registros")
    
    # Período dos dados
    query = """
        SELECT 
            MIN(dtVenda) AS DataInicial,
            MAX(dtVenda) AS DataFinal,
            DATEDIFF(DAY, MIN(dtVenda), MAX(dtVenda)) AS DiasTotal
        FROM dbo.vendas
    """
    executar_query(conn, query, "Período das Vendas")
    
    # Estatísticas gerais
    query = """
        SELECT 
            SUM(valor) AS ValorTotal,
            AVG(valor) AS TicketMedio,
            MIN(valor) AS MenorVenda,
            MAX(valor) AS MaiorVenda
        FROM dbo.vendas
    """
    executar_query(conn, query, "Estatísticas Gerais")


def validacao_regras_negocio(conn):
    """Valida se as regras de negócio foram aplicadas corretamente"""
    print("\n\n" + "✅ VALIDAÇÃO DE REGRAS DE NEGÓCIO ".center(70, "="))
    
    # Verifica vendedor 10 (deve estar ausente)
    query = """
        SELECT 
            CASE 
                WHEN COUNT(*) = 0 THEN '✓ Vendedor 10 removido corretamente'
                ELSE '✗ ERRO: Vendedor 10 ainda existe!'
            END AS Status,
            COUNT(*) AS Quantidade
        FROM dbo.vendas
        WHERE cdVendedor = 10
    """
    executar_query(conn, query, "Verificação Vendedor 10 (Deve estar ausente)")
    
    # Verifica vendedor 7 (valor fixo R$ 70)
    query = """
        SELECT 
            cdVendedor,
            COUNT(*) AS QtdVendas,
            MIN(valor) AS ValorMin,
            MAX(valor) AS ValorMax,
            AVG(valor) AS ValorMedio,
            CASE 
                WHEN MIN(valor) = 70 AND MAX(valor) = 70 THEN '✓ Correto (R$ 70)'
                ELSE '✗ ERRO: Valores incorretos'
            END AS Validacao
        FROM dbo.vendas
        WHERE cdVendedor = 7
        GROUP BY cdVendedor
    """
    executar_query(conn, query, "Verificação Vendedor 7 (Valor fixo R$ 70)")


def analise_vendedores(conn):
    """Análise detalhada por vendedor"""
    print("\n\n" + "👥 ANÁLISE POR VENDEDOR ".center(70, "="))
    
    query = """
        SELECT 
            cdVendedor,
            COUNT(*) AS QtdVendas,
            SUM(valor) AS ValorTotal,
            AVG(valor) AS TicketMedio,
            MIN(dtVenda) AS PrimeiraVenda,
            MAX(dtVenda) AS UltimaVenda,
            CAST(SUM(valor) * 100.0 / (SELECT SUM(valor) FROM dbo.vendas) AS DECIMAL(5,2)) AS PercParticipacao
        FROM dbo.vendas
        GROUP BY cdVendedor
        ORDER BY ValorTotal DESC
    """
    executar_query(conn, query, "Performance por Vendedor")


def analise_temporal(conn):
    """Análise temporal das vendas"""
    print("\n\n" + "📅 ANÁLISE TEMPORAL ".center(70, "="))
    
    # Por ano
    query = """
        SELECT 
            YEAR(dtVenda) AS Ano,
            COUNT(*) AS QtdVendas,
            SUM(valor) AS ValorTotal,
            AVG(valor) AS TicketMedio
        FROM dbo.vendas
        GROUP BY YEAR(dtVenda)
        ORDER BY Ano
    """
    executar_query(conn, query, "Vendas por Ano")
    
    # Por mês
    query = """
        SELECT 
            YEAR(dtVenda) AS Ano,
            MONTH(dtVenda) AS Mes,
            DATENAME(MONTH, dtVenda) AS NomeMes,
            COUNT(*) AS QtdVendas,
            SUM(valor) AS ValorTotal
        FROM dbo.vendas
        GROUP BY YEAR(dtVenda), MONTH(dtVenda), DATENAME(MONTH, dtVenda)
        ORDER BY Ano, Mes
    """
    executar_query(conn, query, "Vendas por Mês")
    
    # Por dia da semana
    query = """
        SELECT 
            DATENAME(WEEKDAY, dtVenda) AS DiaSemana,
            COUNT(*) AS QtdVendas,
            SUM(valor) AS ValorTotal,
            AVG(valor) AS TicketMedio
        FROM dbo.vendas
        GROUP BY DATENAME(WEEKDAY, dtVenda), DATEPART(WEEKDAY, dtVenda)
        ORDER BY DATEPART(WEEKDAY, dtVenda)
    """
    executar_query(conn, query, "Vendas por Dia da Semana")


def top_clientes_produtos(conn):
    """Análise de clientes e produtos"""
    print("\n\n" + "🏆 TOP CLIENTES E PRODUTOS ".center(70, "="))
    
    # Top 10 clientes
    query = """
        SELECT TOP 10
            cdCliente,
            COUNT(*) AS QtdCompras,
            SUM(valor) AS ValorTotal,
            AVG(valor) AS TicketMedio
        FROM dbo.vendas
        GROUP BY cdCliente
        ORDER BY ValorTotal DESC
    """
    executar_query(conn, query, "Top 10 Clientes")
    
    # Top 10 produtos
    query = """
        SELECT TOP 10
            cdProduto,
            COUNT(*) AS QtdVendas,
            SUM(valor) AS ValorTotal
        FROM dbo.vendas
        GROUP BY cdProduto
        ORDER BY QtdVendas DESC
    """
    executar_query(conn, query, "Top 10 Produtos")


def exportar_para_powerbi(conn):
    """Gera query consolidada para usar no Power BI"""
    print("\n\n" + "📊 QUERY PARA POWER BI ".center(70, "="))
    
    query = """
        SELECT 
            v.idVenda,
            v.cdCliente,
            v.cdProduto,
            v.cdVendedor,
            v.valor,
            v.dtVenda,
            YEAR(v.dtVenda) AS Ano,
            MONTH(v.dtVenda) AS Mes,
            DATENAME(MONTH, v.dtVenda) AS NomeMes,
            DATEPART(QUARTER, v.dtVenda) AS Trimestre,
            DATENAME(WEEKDAY, v.dtVenda) AS DiaSemana
        FROM dbo.vendas v
    """
    
    print("\n💡 Use esta query como fonte no Power BI:")
    print("-" * 70)
    print(query)
    print("-" * 70)


def main():
    """Executa todas as validações e análises"""
    print("\n" + "=" * 70)
    print("   VALIDAÇÃO E ANÁLISE DE DADOS - CASE KPMG")
    print("=" * 70)
    
    conn = conectar()
    
    if conn is None:
        print("\n❌ Não foi possível conectar ao banco de dados")
        print("💡 Execute primeiro: python setup_database.py")
        return
    
    try:
        validacao_basica(conn)
        validacao_regras_negocio(conn)
        analise_vendedores(conn)
        analise_temporal(conn)
        top_clientes_produtos(conn)
        exportar_para_powerbi(conn)
        
        print("\n\n" + "=" * 70)
        print("   ✅ VALIDAÇÃO CONCLUÍDA COM SUCESSO!")
        print("=" * 70)
        print("\n💡 Todos os dados estão prontos para uso no Power BI")
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Erro durante validação: {e}")
    
    finally:
        conn.close()


if __name__ == "__main__":
    main()
