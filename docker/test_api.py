import requests
import json

BASE_URL = "http://localhost:5000"

# Health check
response = requests.get(f"{BASE_URL}/health")
print("Health:", response.json())

# Estatisticas
response = requests.get(f"{BASE_URL}/estatisticas")
print("\nEstatisticas:", json.dumps(response.json(), indent=2))

# Listar vendas
response = requests.get(f"{BASE_URL}/vendas?limit=5")
print(f"\nVendas: {response.json()['total']} registros")

# Fazer previsao
dados_previsao = {
    "cdCliente": 138,
    "cdProduto": 1940,
    "cdVendedor": 3,
    "estoque": 5,
    "mes": 2,
    "dia": 15,
    "dia_semana": 3,
    "qtd_vendas_cliente": 5,
    "valor_medio_vendedor": 450.00,
    "qtd_vendas_produto": 8,
    "valor_total_cliente": 2500.00
}

response = requests.post(f"{BASE_URL}/prever", json=dados_previsao)
print("\nPrevisao:", response.json())