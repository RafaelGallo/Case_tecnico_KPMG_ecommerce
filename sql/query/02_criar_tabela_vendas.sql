USE ecommerce;
GO

IF OBJECT_ID('dbo.vendas', 'U') IS NOT NULL
    DROP TABLE dbo.vendas;
GO

CREATE TABLE dbo.vendas (
    idVenda       INT IDENTITY(1,1) PRIMARY KEY,
    cdCliente     INT       NOT NULL,
    cdProduto     INT       NOT NULL,
    cdVendedor    INT       NOT NULL,
    valor         DECIMAL(10,2) NOT NULL,
    dtVenda       DATE      NOT NULL,

    -- Dimensão Cliente
    Nome          VARCHAR(200) NULL,
    Pais          VARCHAR(100) NULL,
    Regiao        VARCHAR(100) NULL,
    Cidade        VARCHAR(100) NULL,
    Endereco      VARCHAR(200) NULL,
    Email         VARCHAR(150) NULL,

    -- Dimensão Vendedor
    nomeVendedor  VARCHAR(150) NULL,

    -- Dimensão Produto
    descProduto   VARCHAR(150) NULL,
    estoque       INT NULL
);
GO
