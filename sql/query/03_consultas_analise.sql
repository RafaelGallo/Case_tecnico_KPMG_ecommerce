USE ecommerce;
GO

-- 1) Faturamento total
SELECT SUM(valor) AS faturamento_total
FROM dbo.vendas;

-- 2) Faturamento por mês e ano
SELECT
    YEAR(dtVenda) AS ano,
    MONTH(dtVenda) AS mes,
    SUM(valor) AS faturamento
FROM dbo.vendas
GROUP BY YEAR(dtVenda), MONTH(dtVenda)
ORDER BY ano, mes;

-- 3) Top 5 clientes por faturamento
SELECT TOP 5
    cdCliente,
    Nome,
    SUM(valor) AS faturamento
FROM dbo.vendas
GROUP BY cdCliente, Nome
ORDER BY faturamento DESC;

-- 4) Top 5 vendedores por faturamento
SELECT TOP 5
    cdVendedor,
    nomeVendedor,
    SUM(valor) AS faturamento
FROM dbo.vendas
GROUP BY cdVendedor, nomeVendedor
ORDER BY faturamento DESC;

-- 5) Faturamento por país
SELECT
    Pais,
    SUM(valor) AS faturamento
FROM dbo.vendas
GROUP BY Pais
ORDER BY faturamento DESC;

-- 6) Estoque total por produto
SELECT
    cdProduto,
    descProduto,
    MAX(estoque) AS estoque_atual
FROM dbo.vendas
GROUP BY cdProduto, descProduto
ORDER BY estoque_atual ASC;
