# Previsao com features calculadas do banco

import sqlite3
import pickle
import pandas as pd
import numpy as np

print("=" * 70)
print("PREVISOES COM MODELO SALVO (FEATURES CALCULADAS)")
print("=" * 70)

# Conectar ao banco
db_path = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\output\ecommerce.db"
conn = sqlite3.connect(db_path)

# Carregar modelo e objetos
caminho_modelo = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\models\modelo_regressao_linear.pkl"
caminho_scaler = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\models\scaler.pkl"
caminho_features = r"C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\models\features_list.pkl"

with open(caminho_modelo, 'rb') as f:
    modelo = pickle.load(f)

with open(caminho_scaler, 'rb') as f:
    scaler = pickle.load(f)

with open(caminho_features, 'rb') as f:
    features_lista = pickle.load(f)

print("Modelo, scaler e features carregados!")

# Funcao de previsao
def prever_valor(dados, modelo, scaler, features_lista):
    dados_ordenados = dados[features_lista]
    dados_scaled = scaler.transform(dados_ordenados)
    predicao = modelo.predict(dados_scaled)
    return predicao

# Carregar dados completos do banco
df_completo = pd.read_sql("SELECT * FROM vendas LIMIT 10", conn)

print("\nDados carregados do banco:")
print(df_completo[['cdCliente', 'cdProduto', 'cdVendedor', 'valor']].head())

# Processar data
df_completo['dtVenda'] = pd.to_datetime(df_completo['dtVenda'], format='%d/%m/%Y')
df_completo['mes'] = df_completo['dtVenda'].dt.month
df_completo['dia'] = df_completo['dtVenda'].dt.day
df_completo['dia_semana'] = df_completo['dtVenda'].dt.dayofweek

# Calcular features agregadas
vendas_por_cliente = df_completo.groupby('cdCliente').size().to_dict()
df_completo['qtd_vendas_cliente'] = df_completo['cdCliente'].map(vendas_por_cliente)

valor_medio_vendedor = df_completo.groupby('cdVendedor')['valor'].mean().to_dict()
df_completo['valor_medio_vendedor'] = df_completo['cdVendedor'].map(valor_medio_vendedor)

vendas_por_produto = df_completo.groupby('cdProduto').size().to_dict()
df_completo['qtd_vendas_produto'] = df_completo['cdProduto'].map(vendas_por_produto)

valor_total_cliente = df_completo.groupby('cdCliente')['valor'].sum().to_dict()
df_completo['valor_total_cliente'] = df_completo['cdCliente'].map(valor_total_cliente)

print("\nFeatures calculadas!")

# Verificar se todas as features necessarias existem
features_faltando = [f for f in features_lista if f not in df_completo.columns]
if features_faltando:
    print(f"\nAVISO: Features faltando: {features_faltando}")
else:
    print("\nTodas as features presentes!")

# Fazer previsoes
valores_previstos = prever_valor(df_completo, modelo, scaler, features_lista)
df_completo['Valor_Previsto'] = valores_previstos

# Calcular erro
df_completo['Erro'] = abs(df_completo['valor'] - df_completo['Valor_Previsto'])
df_completo['Erro_Percentual'] = (df_completo['Erro'] / df_completo['valor'] * 100).round(2)

# Mostrar resultados
print("\n" + "=" * 70)
print("RESULTADOS DAS PREVISOES")
print("=" * 70)
print("\n")
print(df_completo[['cdCliente', 'cdProduto', 'valor', 'Valor_Previsto', 
                    'Erro', 'Erro_Percentual']].to_string(index=False))

print("\n" + "=" * 70)
print("ESTATISTICAS")
print("=" * 70)
print(f"\nErro medio:           R$ {df_completo['Erro'].mean():.2f}")
print(f"Erro mediano:         R$ {df_completo['Erro'].median():.2f}")
print(f"Erro minimo:          R$ {df_completo['Erro'].min():.2f}")
print(f"Erro maximo:          R$ {df_completo['Erro'].max():.2f}")
print(f"Erro percentual:      {df_completo['Erro_Percentual'].mean():.1f}%")

# Salvar resultados
df_completo.to_csv('previsoes_resultado.csv', index=False, encoding='utf-8-sig')
print("\nResultados salvos: previsoes_resultado.csv")

conn.close()
print("\nConexao fechada!")
