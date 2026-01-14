## USAR BANCO
USE ecommerce;
GO

# VISÃO GERAL
SELECT TOP 20 * FROM vendas;
SELECT COUNT(*) AS total_vendas FROM vendas;
SELECT SUM(valor) AS receita_total FROM vendas;
SELECT AVG(valor) AS ticket_medio FROM vendas;

# VENDEDORES
SELECT 
    cdVendedor,
    COUNT(*) AS total_vendas,
    SUM(valor) AS receita
FROM vendas
GROUP BY cdVendedor
ORDER BY receita DESC;

SELECT TOP 5
    cdVendedor,
    SUM(valor) AS receita
FROM vendas
GROUP BY cdVendedor
ORDER BY receita DESC;

SELECT
    cdVendedor,
    SUM(valor) AS receita,
    AVG(valor) AS ticket_medio,
    MIN(valor) AS menor_venda,
    MAX(valor) AS maior_venda
FROM vendas
GROUP BY cdVendedor
ORDER BY receita DESC;

SELECT
    cdVendedor,
    COUNT(*) AS qtd_vendas
FROM vendas
GROUP BY cdVendedor
ORDER BY qtd_vendas DESC;

SELECT
    cdVendedor,
    SUM(valor) AS receita,
    RANK() OVER (ORDER BY SUM(valor) DESC) AS ranking
FROM vendas
GROUP BY cdVendedor;

## PRODUTOS
SELECT 
    cdProduto,
    COUNT(*) AS qtd_vendida
FROM vendas
GROUP BY cdProduto
ORDER BY qtd_vendida DESC;

SELECT 
    cdProduto,
    SUM(valor) AS receita
FROM vendas
GROUP BY cdProduto
ORDER BY receita DESC;

## PRAZO
SELECT 
    dtVenda,
    COUNT(*) AS vendas_por_dia,
    SUM(valor) AS receita_por_dia
FROM vendas
GROUP BY dtVenda
ORDER BY dtVenda;

SELECT 
    YEAR(dtVenda) AS ano,
    MONTH(dtVenda) AS mes,
    SUM(valor) AS receita_mes
FROM vendas
GROUP BY YEAR(dtVenda), MONTH(dtVenda)
ORDER BY ano, mes;

# REGRA DO CASE

SELECT 
    cdVendedor,
    COUNT(*) AS vend_70_preco_fixo
FROM vendas
WHERE valor = 70
GROUP BY cdVendedor;

SELECT *
FROM vendas
WHERE cdVendedor = 10;

# TABELA COMPLETA PARA POWER BI
SELECT 
    idVenda,
    cdCliente,
    cdProduto,
    cdVendedor,
    valor,
    dtVenda,
    YEAR(dtVenda) AS ano,
    MONTH(dtVenda) AS mes,
    DAY(dtVenda) AS dia
FROM vendas;

# MANUTENÇÃO
TRUNCATE TABLE vendas;
