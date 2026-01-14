USE ecommerce;
GO

IF OBJECT_ID('dbo.vendas', 'U') IS NOT NULL
    DROP TABLE dbo.vendas;
GO

CREATE TABLE dbo.vendas (
    idVenda      INT IDENTITY(1,1) PRIMARY KEY,
    cdCliente    INT       NOT NULL,
    cdProduto    INT       NOT NULL,
    cdVendedor   INT       NOT NULL,
    valor        DECIMAL(10,2) NOT NULL,
    dtVenda      DATE      NOT NULL,
    Nome         VARCHAR(200) NULL,
    Pais         VARCHAR(100) NULL,
    Regiao       VARCHAR(100) NULL,
    Cidade       VARCHAR(100) NULL,
    Endereco     VARCHAR(255) NULL,
    Email        VARCHAR(200) NULL,
    nomeVendedor VARCHAR(200) NULL,
    descProduto  VARCHAR(200) NULL,
    estoque      INT NULL
);
GO
