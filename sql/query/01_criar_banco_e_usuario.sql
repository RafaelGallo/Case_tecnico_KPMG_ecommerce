-- Criação do banco de dados
IF DB_ID('ecommerce') IS NULL
BEGIN
    CREATE DATABASE ecommerce;
END;
GO

USE ecommerce;
GO

-- Criação de login e usuário para o time de vendas
IF NOT EXISTS (SELECT 1 FROM sys.server_principals WHERE name = 'teamvendas')
BEGIN
    CREATE LOGIN teamvendas
    WITH PASSWORD = '1q2w3e4r',
         CHECK_POLICY = OFF;
END;
GO

IF NOT EXISTS (SELECT 1 FROM sys.database_principals WHERE name = 'teamvendas')
BEGIN
    CREATE USER teamvendas FOR LOGIN teamvendas;
END;
GO

-- Concede permissão de leitura
GRANT SELECT ON SCHEMA::dbo TO teamvendas;
GO
