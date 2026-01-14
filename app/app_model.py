# Importar bibliotecas

import pickle
import pandas as pd
import numpy as np

print("=" * 70)
print("PREVISOES COM MODELO SALVO")
print("=" * 70)

# Carregar modelo e objetos

caminho_modelo = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\models\modelo_regressao_linear.pkl"
caminho_scaler = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\models\scaler.pkl"
caminho_features = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\models\features_list.pkl"

# Carregar modelo
with open(caminho_modelo, 'rb') as f:
    modelo = pickle.load(f)
print("Modelo carregado com sucesso!")

# Carregar scaler (se existir)
try:
    with open(caminho_scaler, 'rb') as f:
        scaler = pickle.load(f)
    print("Scaler carregado com sucesso!")
except:
    print("Scaler nao encontrado")
    scaler = None

# Carregar lista de features (se existir)
try:
    with open(caminho_features, 'rb') as f:
        features_lista = pickle.load(f)
    print("Lista de features carregada com sucesso!")
    print(f"\nFeatures necessarias ({len(features_lista)}):")
    for i, feat in enumerate(features_lista, 1):
        print(f"  {i:2d}. {feat}")
except:
    print("Lista de features nao encontrada")
    features_lista = None

# Criar dados de exemplo para previsao

# Exemplo 1: Uma venda
exemplo_1 = pd.DataFrame({
    'cdCliente': [138],
    'cdProduto': [1940],
    'cdVendedor': [3],
    'estoque': [5],
    'mes': [2],
    'dia': [15],
    'dia_semana': [3],
    'qtd_vendas_cliente': [5],
    'valor_medio_vendedor': [450.00],
    'qtd_vendas_produto': [8],
    'valor_total_cliente': [2500.00]
})

print("\nExemplo 1 - Uma venda:")
print("-" * 70)
print(exemplo_1.T)

# Exemplo 2: Multiplas vendas
exemplo_2 = pd.DataFrame({
    'cdCliente': [138, 154, 148, 183, 143],
    'cdProduto': [1940, 1551, 1844, 1827, 1959],
    'cdVendedor': [3, 7, 1, 4, 5],
    'estoque': [5, 3, 8, 9, 1],
    'mes': [2, 2, 1, 1, 3],
    'dia': [15, 10, 18, 22, 27],
    'dia_semana': [3, 2, 5, 1, 4],
    'qtd_vendas_cliente': [5, 3, 7, 2, 4],
    'valor_medio_vendedor': [450.00, 70.00, 380.00, 520.00, 290.00],
    'qtd_vendas_produto': [8, 5, 6, 9, 3],
    'valor_total_cliente': [2500.00, 800.00, 3200.00, 950.00, 1600.00]
})

print("\nExemplo 2 - Multiplas vendas:")
print("-" * 70)
print(exemplo_2)

# Funcao para fazer previsao

def prever_valor(dados, modelo, scaler=None, features_lista=None):
    """
    Faz previsao de valor usando modelo treinado
    
    Args:
        dados: DataFrame com features
        modelo: Modelo treinado
        scaler: StandardScaler (opcional)
        features_lista: Lista de features na ordem correta
    
    Returns:
        Array com previsoes
    """
    
    # Garantir ordem correta das features
    if features_lista is not None:
        dados_ordenados = dados[features_lista]
    else:
        dados_ordenados = dados
    
    # Normalizar se scaler existir
    if scaler is not None:
        dados_scaled = scaler.transform(dados_ordenados)
    else:
        dados_scaled = dados_ordenados
    
    # Fazer previsao
    predicao = modelo.predict(dados_scaled)
    
    return predicao

# Fazer previsoes
print("\n" + "=" * 70)
print("PREVISOES")
print("=" * 70)

# Previsao 1
pred_1 = prever_valor(exemplo_1, modelo, scaler, features_lista)
print(f"\nExemplo 1:")
print(f"  Valor predito: R$ {pred_1[0]:.2f}")

# Previsao 2
pred_2 = prever_valor(exemplo_2, modelo, scaler, features_lista)
print(f"\nExemplo 2 (multiplas vendas):")
for i, pred in enumerate(pred_2, 1):
    print(f"  Venda {i}: R$ {pred:.2f}")

# Interface de previsao

def prever_venda_interativa():
    """Interface simples para fazer previsoes"""
    
    print("\n" + "=" * 70)
    print("INTERFACE DE PREVISAO")
    print("=" * 70)
    
    # Solicitar dados
    print("\nInsira os dados da venda:")
    print("-" * 70)
    
    dados_input = {}
    
    campos = {
        'cdCliente': 'Codigo do Cliente (ex: 138)',
        'cdProduto': 'Codigo do Produto (ex: 1940)',
        'cdVendedor': 'Codigo do Vendedor (ex: 3)',
        'estoque': 'Estoque (ex: 5)',
        'mes': 'Mes (1-12)',
        'dia': 'Dia (1-31)',
        'dia_semana': 'Dia da Semana (0-6, 0=segunda)',
        'qtd_vendas_cliente': 'Qtd Vendas Cliente (ex: 5)',
        'valor_medio_vendedor': 'Valor Medio Vendedor (ex: 450.00)',
        'qtd_vendas_produto': 'Qtd Vendas Produto (ex: 8)',
        'valor_total_cliente': 'Valor Total Cliente (ex: 2500.00)'
    }
    
    for campo, descricao in campos.items():
        valor = input(f"{descricao}: ")
        dados_input[campo] = float(valor)
    
    # Criar DataFrame
    df_input = pd.DataFrame([dados_input])
    
    # Fazer previsao
    predicao = prever_valor(df_input, modelo, scaler, features_lista)
    
    print("\n" + "=" * 70)
    print("RESULTADO DA PREVISAO")
    print("=" * 70)
    print(f"\nValor previsto: R$ {predicao[0]:.2f}")
    print("=" * 70)
    
    return predicao[0]

# Descomentar para usar:
# prever_venda_interativa()

# Prever valores diretamente do banco de dados

import sqlite3

db_path = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\output\ecommerce.db"
conn = sqlite3.connect(db_path)

# Carregar dados do banco
query = """
SELECT 
    cdCliente,
    cdProduto,
    cdVendedor,
    valor,
    estoque
FROM vendas
LIMIT 10
"""

df_banco = pd.read_sql(query, conn)

print("\nDados carregados do banco:")
print("-" * 70)
print(df_banco)

# Adicionar features que faltam (calcular ou usar valores padroes)
df_banco['mes'] = 2
df_banco['dia'] = 15
df_banco['dia_semana'] = 3
df_banco['qtd_vendas_cliente'] = 5
df_banco['valor_medio_vendedor'] = 400.00
df_banco['qtd_vendas_produto'] = 6
df_banco['valor_total_cliente'] = 2000.00

# Fazer previsoes
valores_previstos = prever_valor(df_banco, modelo, scaler, features_lista)
df_banco['Valor_Previsto'] = valores_previstos

# Calcular erro
df_banco['Erro'] = abs(df_banco['valor'] - df_banco['Valor_Previsto'])

print("\nPrevisoes realizadas:")
print("-" * 70)
print(df_banco[['valor', 'Valor_Previsto', 'Erro']])

conn.close()

# Visualizar previsoes vs valores reais

import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Grafico 1: Scatter
axes[0].scatter(df_banco['valor'], df_banco['Valor_Previsto'], 
                alpha=0.7, s=100, color='#00338D', edgecolors='black')
axes[0].plot([df_banco['valor'].min(), df_banco['valor'].max()],
             [df_banco['valor'].min(), df_banco['valor'].max()],
             'r--', lw=2, label='Linha Ideal')
axes[0].set_xlabel('Valor Real (R$)', fontsize=12)
axes[0].set_ylabel('Valor Previsto (R$)', fontsize=12)
axes[0].set_title('Previsoes vs Valores Reais', fontsize=13, fontweight='bold')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Grafico 2: Barras comparativas
x = range(len(df_banco))
width = 0.35
axes[1].bar([i - width/2 for i in x], df_banco['valor'], width, 
            label='Real', color='#0091DA', alpha=0.8)
axes[1].bar([i + width/2 for i in x], df_banco['Valor_Previsto'], width,
            label='Previsto', color='#00A3A1', alpha=0.8)
axes[1].set_xlabel('Venda', fontsize=12)
axes[1].set_ylabel('Valor (R$)', fontsize=12)
axes[1].set_title('Comparacao Real vs Previsto', fontsize=13, fontweight='bold')
axes[1].legend()
axes[1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('previsoes_resultado.png', dpi=300, bbox_inches='tight')
plt.show()

print("\nGrafico salvo: previsoes_resultado.png")
