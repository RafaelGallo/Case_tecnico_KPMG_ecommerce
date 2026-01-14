from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
import pandas as pd
import pickle
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Configuracao do banco
DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://admin:admin123@localhost:5432/ecommerce')

# Carregar modelo
MODEL_PATH = '/models/modelo_regressao_linear.pkl'
SCALER_PATH = '/models/scaler.pkl'
FEATURES_PATH = '/models/features_list.pkl'

def get_db_connection():
    conn = psycopg2.connect(DATABASE_URL)
    return conn

# Rota de health check
@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'timestamp': datetime.now().isoformat()})

# Rota para listar vendas
@app.route('/vendas', methods=['GET'])
def get_vendas():
    limit = request.args.get('limit', 100, type=int)
    offset = request.args.get('offset', 0, type=int)
    
    conn = get_db_connection()
    query = f"SELECT * FROM vendas ORDER BY dtVenda DESC LIMIT {limit} OFFSET {offset}"
    df = pd.read_sql(query, conn)
    conn.close()
    
    return jsonify({
        'total': len(df),
        'data': df.to_dict(orient='records')
    })

# Rota para estatisticas
@app.route('/estatisticas', methods=['GET'])
def get_estatisticas():
    conn = get_db_connection()
    
    query = """
    SELECT 
        COUNT(*) as total_vendas,
        SUM(valor) as valor_total,
        AVG(valor) as ticket_medio,
        MIN(valor) as valor_minimo,
        MAX(valor) as valor_maximo,
        COUNT(DISTINCT cdCliente) as total_clientes,
        COUNT(DISTINCT cdVendedor) as total_vendedores,
        COUNT(DISTINCT cdProduto) as total_produtos
    FROM vendas
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    
    return jsonify(df.to_dict(orient='records')[0])

# Rota para vendas por vendedor
@app.route('/vendas/vendedor/<int:cdVendedor>', methods=['GET'])
def get_vendas_vendedor(cdVendedor):
    conn = get_db_connection()
    query = f"SELECT * FROM vw_resumo_vendedor WHERE cdVendedor = {cdVendedor}"
    df = pd.read_sql(query, conn)
    conn.close()
    
    if len(df) == 0:
        return jsonify({'error': 'Vendedor nao encontrado'}), 404
    
    return jsonify(df.to_dict(orient='records')[0])

# Rota para previsao
@app.route('/prever', methods=['POST'])
def prever():
    try:
        # Carregar modelo
        with open(MODEL_PATH, 'rb') as f:
            modelo = pickle.load(f)
        
        with open(SCALER_PATH, 'rb') as f:
            scaler = pickle.load(f)
        
        with open(FEATURES_PATH, 'rb') as f:
            features_lista = pickle.load(f)
        
        # Obter dados do request
        dados = request.json
        df_input = pd.DataFrame([dados])
        
        # Fazer previsao
        X = df_input[features_lista]
        X_scaled = scaler.transform(X)
        previsao = modelo.predict(X_scaled)[0]
        
        return jsonify({
            'valor_previsto': round(float(previsao), 2),
            'dados_input': dados
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Rota para inserir venda
@app.route('/vendas', methods=['POST'])
def inserir_venda():
    dados = request.json
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
    INSERT INTO vendas (cdCliente, cdVendedor, cdProduto, valor, dtVenda, 
                        Nome, Pais, Regiao, Cidade, Endereco, Email, 
                        nomeVendedor, descProduto, estoque)
    VALUES (%(cdCliente)s, %(cdVendedor)s, %(cdProduto)s, %(valor)s, %(dtVenda)s,
            %(Nome)s, %(Pais)s, %(Regiao)s, %(Cidade)s, %(Endereco)s, %(Email)s,
            %(nomeVendedor)s, %(descProduto)s, %(estoque)s)
    RETURNING id
    """
    
    cursor.execute(query, dados)
    venda_id = cursor.fetchone()[0]
    conn.commit()
    conn.close()
    
    return jsonify({'id': venda_id, 'message': 'Venda inserida com sucesso'}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
