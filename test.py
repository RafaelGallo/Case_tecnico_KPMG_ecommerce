"""
Test - Testes do Pipeline de Vendas
-----------------------------------
Este script testa:
1. Estrutura de pastas e arquivos
2. Configurações do projeto
3. Conexão com banco de dados
4. Funções de ETL
5. Regras de negócio
"""

import os
import json
import pandas as pd
import pyodbc
import sys
from datetime import datetime


# Obtém o diretório base do projeto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config", "config_etl.json")


class TestePipeline:
    """Classe para executar todos os testes do pipeline"""
    
    def __init__(self):
        self.erros = []
        self.avisos = []
        self.sucessos = []
    
    def adicionar_sucesso(self, mensagem):
        """Registra um teste bem-sucedido"""
        self.sucessos.append(mensagem)
        print(f"  ✓ {mensagem}")
    
    def adicionar_erro(self, mensagem):
        """Registra um erro crítico"""
        self.erros.append(mensagem)
        print(f"  ✗ ERRO: {mensagem}")
    
    def adicionar_aviso(self, mensagem):
        """Registra um aviso não-crítico"""
        self.avisos.append(mensagem)
        print(f"  ⚠ AVISO: {mensagem}")


def testar_estrutura_pastas(teste):
    """
    Verifica se todas as pastas necessárias existem
    """
    print("\n[1/7] Testando estrutura de pastas...")
    
    pastas_necessarias = [
        "config",
        os.path.join("data", "input"),
        os.path.join("data", "output")
    ]
    
    for pasta in pastas_necessarias:
        caminho = os.path.join(BASE_DIR, pasta)
        if os.path.exists(caminho):
            teste.adicionar_sucesso(f"Pasta encontrada: {pasta}")
        else:
            teste.adicionar_erro(f"Pasta não encontrada: {pasta}")


def testar_arquivo_config(teste):
    """
    Verifica se o arquivo de configuração existe e é válido
    """
    print("\n[2/7] Testando arquivo de configuração...")
    
    if not os.path.exists(CONFIG_PATH):
        teste.adicionar_erro("Arquivo config_etl.json não encontrado")
        return None
    
    teste.adicionar_sucesso("Arquivo config_etl.json encontrado")
    
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            config = json.load(f)
        teste.adicionar_sucesso("Arquivo JSON válido")
    except json.JSONDecodeError:
        teste.adicionar_erro("Arquivo JSON inválido ou corrompido")
        return None
    
    # Verifica campos obrigatórios
    campos_obrigatorios = [
        "input_path",
        "output_path",
        "vendedor_erro",
        "vendedor_fixo",
        "valor_fixo"
    ]
    
    for campo in campos_obrigatorios:
        if campo in config:
            teste.adicionar_sucesso(f"Campo '{campo}' encontrado: {config[campo]}")
        else:
            teste.adicionar_erro(f"Campo obrigatório '{campo}' não encontrado")
    
    return config


def testar_arquivos_entrada(teste, config):
    """
    Verifica se os arquivos de entrada necessários existem
    """
    print("\n[3/7] Testando arquivos de entrada...")
    
    if config is None:
        teste.adicionar_erro("Não foi possível testar arquivos (config inválido)")
        return
    
    input_path = config.get("input_path", "data/input")
    if not os.path.isabs(input_path):
        input_path = os.path.join(BASE_DIR, input_path)
    
    # Verifica arquivos obrigatórios
    arquivos_obrigatorios = {
        "Clientes.csv": "Arquivo de clientes",
        "Vendedor.txt": "Arquivo de vendedores",
        "Produto.txt": "Arquivo de produtos"
    }
    
    for arquivo, descricao in arquivos_obrigatorios.items():
        caminho = os.path.join(input_path, arquivo)
        if os.path.exists(caminho):
            tamanho = os.path.getsize(caminho)
            teste.adicionar_sucesso(f"{descricao} encontrado ({tamanho} bytes)")
        else:
            teste.adicionar_erro(f"{descricao} não encontrado: {arquivo}")
    
    # Verifica arquivos de vendas
    if os.path.exists(input_path):
        arquivos_vendas = [f for f in os.listdir(input_path) 
                          if f.lower().startswith("vendas") and f.endswith(".csv")]
        
        if len(arquivos_vendas) > 0:
            teste.adicionar_sucesso(f"Encontrados {len(arquivos_vendas)} arquivo(s) de vendas")
        else:
            teste.adicionar_aviso("Nenhum arquivo de vendas encontrado (Vendas*.csv)")


def testar_conexao_banco(teste):
    """
    Testa a conexão com o SQL Server LocalDB
    """
    print("\n[4/7] Testando conexão com banco de dados...")
    
    try:
        # Tenta conectar ao banco
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            r"SERVER=(localdb)\MSSQLLocalDB;"
            "DATABASE=ecommerce;"
            "Trusted_Connection=yes;",
            timeout=5
        )
        teste.adicionar_sucesso("Conexão com banco estabelecida")
        
        cursor = conn.cursor()
        
        # Verifica se a tabela existe
        cursor.execute("""
            SELECT COUNT(*) 
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_NAME = 'vendas'
        """)
        
        if cursor.fetchone()[0] > 0:
            teste.adicionar_sucesso("Tabela 'vendas' encontrada")
            
            # Verifica estrutura da tabela
            cursor.execute("""
                SELECT COLUMN_NAME, DATA_TYPE 
                FROM INFORMATION_SCHEMA.COLUMNS 
                WHERE TABLE_NAME = 'vendas'
            """)
            
            colunas = cursor.fetchall()
            teste.adicionar_sucesso(f"Tabela possui {len(colunas)} coluna(s)")
            
            # Verifica quantidade de registros
            cursor.execute("SELECT COUNT(*) FROM dbo.vendas")
            qtd_registros = cursor.fetchone()[0]
            
            if qtd_registros > 0:
                teste.adicionar_sucesso(f"Tabela contém {qtd_registros} registro(s)")
            else:
                teste.adicionar_aviso("Tabela está vazia (nenhum registro)")
        else:
            teste.adicionar_erro("Tabela 'vendas' não encontrada")
        
        cursor.close()
        conn.close()
        
    except pyodbc.Error as e:
        teste.adicionar_erro(f"Falha na conexão com banco: {str(e)}")


def testar_funcao_normalizar(teste):
    """
    Testa a função de normalização de colunas
    """
    print("\n[5/7] Testando função de normalização...")
    
   
