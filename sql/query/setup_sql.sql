/*
==============================================================
SETUP SQL SERVER - CASE KPMG E-COMMERCE
==============================================================
Este script:
1. Cria o usuário teamvendas para acesso do Power BI
2. Configura permissões adequadas
3. Cria views úteis para análise
4. Queries de validação dos dados
==============================================================
*/

USE ecommerce;
GO

-- ==============================================================
-- 1. CRIAR USUÁRIO PARA POWER BI
-- ==============================================================

PRINT '>>> Criando usuário teamvendas...'

-- Remove o usuário se já existir (para reexecução)
IF EXISTS (SELECT * FROM sys.database_principals WHERE name = 'teamvendas')
BEGIN
    DROP USER teamvendas;
    PRINT '   ✓ Usuário antigo removido'
END

IF EXISTS (SELECT * FROM sys.server_principals WHERE name = 'teamvendas')
BEGIN
    DROP LOGIN teamvendas;
    PRINT '   ✓ Login antigo removido'
END

-- Cria o login
CREATE LOGIN teamvendas WITH PASSWORD = '1q2w3e4r';
PRINT '   ✓ Login criado'

-- Cria o usuário no banco
CREATE USER teamvendas FOR LOGIN teamvendas;
PRINT '   ✓ Usuário criado'

-- Concede permissões de leitura
ALTER ROLE db_datareader ADD MEMBER teamvendas;
PRINT '   ✓ Permissão de leitura concedida'

-- Permissão específica na tabela vendas
GRANT SELECT ON dbo.vendas TO teamvendas;
PRINT '   ✓ Permissão na tabela vendas concedida'

GO

-- ==============================================================
-- 2. CRIAR VIEWS PARA POWER BI
-- ==============================================================

PRINT '>>> Criando views para análise...'

-- View: Vendas Consolidadas (mais fácil para o Power BI)
IF OBJECT_ID('dbo.vw_vendas_consolidadas', 'V') IS NOT NULL
    DROP VIEW dbo.vw_vendas_consolidadas;
GO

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
    DATENAME(MONTH, dtVenda) AS nomesMes,
    DATEPART(QUARTER, dtVenda) AS trimestre,
    DATENAME(WEEKDAY, dtVenda) AS diaSemana
FROM dbo.vendas;
GO

PRINT '   ✓ View vw_vendas_consolidadas criada'

-- View: Resumo por Vendedor
IF OBJECT_ID('dbo.vw_resumo_vendedor', 'V') IS NOT NULL
    DROP VIEW dbo.vw_resumo_vendedor;
GO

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
GROUP BY cdVendedor;
GO

PRINT '   ✓ View vw_resumo_vendedor criada'

-- View: Resumo por Mês
IF OBJECT_ID('dbo.vw_vendas_mensais', 'V') IS NOT NULL
    DROP VIEW dbo.vw_vendas_mensais;
GO

CREATE VIEW dbo.vw_vendas_mensais AS
SELECT 
    YEAR(dtVenda) AS ano,
    MONTH(dtVenda) AS mes,
    COUNT(*) AS qtdVendas,
    SUM(valor) AS valorTotal,
    AVG(valor) AS ticketMedio
FROM dbo.vendas
GROUP BY YEAR(dtVenda), MONTH(dtVenda);
GO

PRINT '   ✓ View vw_vendas_mensais criada'

-- Concede permissão nas views para teamvendas
GRANT SELECT ON dbo.vw_vendas_consolidadas TO teamvendas;
GRANT SELECT ON dbo.vw_resumo_vendedor TO teamvendas;
GRANT SELECT ON dbo.vw_vendas_mensais TO teamvendas;

GO

-- ==============================================================
-- 3. QUERIES DE VALIDAÇÃO
-- ==============================================================

PRINT ''
PRINT '==============================================================';
PRINT '   VALIDAÇÃO DOS DADOS';
PRINT '==============================================================';
PRINT ''

-- Total de registros
PRINT '>>> Total de registros na tabela vendas:'
SELECT COUNT(*) AS TotalRegistros FROM dbo.vendas;

-- Resumo por vendedor
PRINT ''
PRINT '>>> Resumo por vendedor:'
SELECT 
    cdVendedor,
    COUNT(*) AS QtdVendas,
    SUM(valor) AS ValorTotal,
    AVG(valor) AS TicketMedio
FROM dbo.vendas
GROUP BY cdVendedor
ORDER BY cdVendedor;

-- Vendedor 7 (deve ter valor fixo de R$ 70)
PRINT ''
PRINT '>>> Verificando vendedor 7 (valor fixo R$ 70):'
SELECT 
    cdVendedor,
    COUNT(*) AS QtdVendas,
    MIN(valor) AS ValorMinimo,
    MAX(valor) AS ValorMaximo,
    AVG(valor) AS ValorMedio
FROM dbo.vendas
WHERE cdVendedor = 7
GROUP BY cdVendedor;

-- Verificar se vendedor 10 foi excluído
PRINT ''
PRINT '>>> Verificando se vendedor 10 foi excluído:'
SELECT 
    CASE 
        WHEN COUNT(*) = 0 THEN '✓ Vendedor 10 não encontrado (correto!)'
        ELSE '✗ ERRO: Vendedor 10 ainda existe no banco!'
    END AS Status
FROM dbo.vendas
WHERE cdVendedor = 10;

-- Período das vendas
PRINT ''
PRINT '>>> Período das vendas:'
SELECT 
    MIN(dtVenda) AS PrimeiraVenda,
    MAX(dtVenda) AS UltimaVenda,
    DATEDIFF(DAY, MIN(dtVenda), MAX(dtVenda)) AS DiasEntreDatas
FROM dbo.vendas;

-- Distribuição por ano
PRINT ''
PRINT '>>> Distribuição por ano:'
SELECT 
    YEAR(dtVenda) AS Ano,
    COUNT(*) AS QtdVendas,
    SUM(valor) AS ValorTotal
FROM dbo.vendas
GROUP BY YEAR(dtVenda)
ORDER BY Ano;

PRINT ''
PRINT '==============================================================';
PRINT '   ✅ SETUP SQL CONCLUÍDO COM SUCESSO!';
PRINT '==============================================================';
PRINT ''
PRINT 'Credenciais para Power BI:'
PRINT '   Servidor: (localdb)\MSSQLLocalDB'
PRINT '   Banco: ecommerce'
PRINT '   Usuário: teamvendas'
PRINT '   Senha: 1q2w3e4r'
PRINT ''

GO
