-- Criar schema
CREATE SCHEMA IF NOT EXISTS public;

-- Criar tabela vendas
CREATE TABLE IF NOT EXISTS vendas (
    id SERIAL PRIMARY KEY,
    cdCliente INTEGER NOT NULL,
    cdVendedor INTEGER NOT NULL,
    cdProduto INTEGER NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    dtVenda DATE NOT NULL,
    dtInsercao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    Nome VARCHAR(255),
    Pais VARCHAR(100),
    Regiao VARCHAR(100),
    Cidade VARCHAR(100),
    Endereco VARCHAR(255),
    Email VARCHAR(255),
    nomeVendedor VARCHAR(255),
    descProduto VARCHAR(255),
    estoque INTEGER
);

-- Criar indices
CREATE INDEX idx_vendas_cliente ON vendas(cdCliente);
CREATE INDEX idx_vendas_vendedor ON vendas(cdVendedor);
CREATE INDEX idx_vendas_produto ON vendas(cdProduto);
CREATE INDEX idx_vendas_data ON vendas(dtVenda);

-- Criar view vendas mensais
CREATE OR REPLACE VIEW vw_vendas_mensais AS
SELECT 
    EXTRACT(YEAR FROM dtVenda) AS ano,
    EXTRACT(MONTH FROM dtVenda) AS mes,
    COUNT(*) AS qtdVendas,
    SUM(valor) AS valorTotal,
    AVG(valor) AS ticketMedio
FROM vendas
GROUP BY EXTRACT(YEAR FROM dtVenda), EXTRACT(MONTH FROM dtVenda)
ORDER BY ano, mes;

-- Criar view resumo vendedor
CREATE OR REPLACE VIEW vw_resumo_vendedor AS
SELECT 
    cdVendedor,
    nomeVendedor,
    COUNT(*) AS qtdVendas,
    SUM(valor) AS valorTotal,
    AVG(valor) AS ticketMedio,
    MIN(valor) AS valorMinimo,
    MAX(valor) AS valorMaximo
FROM vendas
GROUP BY cdVendedor, nomeVendedor
ORDER BY valorTotal DESC;

-- Mensagem de sucesso
SELECT 'Banco de dados inicializado com sucesso!' AS status;
