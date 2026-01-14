SELECT 
    cdVendedor,
    COUNT(*) AS total_vendas,
    SUM(valor) AS receita
FROM vendas
GROUP BY cdVendedor
ORDER BY receita DESC;
