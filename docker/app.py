from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://admin:admin123@postgres:5432/ecommerce')

def get_db_connection():
    try:
        return psycopg2.connect(DATABASE_URL)
    except Exception as e:
        print(f"Erro ao conectar: {e}")
        return None

@app.route('/health', methods=['GET'])
def health():
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM vendas")
            total = cursor.fetchone()[0]
            conn.close()
            db_status = 'connected'
            db_info = {'total_vendas': total}
        else:
            db_status = 'disconnected'
            db_info = {}
    except Exception as e:
        db_status = 'error'
        db_info = {'error': str(e)}
    
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.now().isoformat(),
        'database': db_status,
        'info': db_info
    })

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'API KPMG E-commerce',
        'version': '1.0.0',
        'endpoints': {
            'health': '/health',
            'vendas': '/vendas?limit=10&offset=0',
            'estatisticas': '/estatisticas',
            'vendas_vendedor': '/vendas/vendedor/<id>',
            'vendas_mes': '/vendas/mes/<ano>/<mes>',
            'top_produtos': '/top/produtos?limit=10',
            'top_vendedores': '/top/vendedores?limit=10'
        }
    })

@app.route('/vendas', methods=['GET'])
def get_vendas():
    try:
        limit = min(request.args.get('limit', 10, type=int), 1000)
        offset = request.args.get('offset', 0, type=int)
        
        conn = get_db_connection()
        if not conn:
            return jsonify({'error': 'Database connection failed'}), 500
        
        query = f"""
        SELECT id, cdCliente, cdVendedor, cdProduto, valor, dtVenda,
               Nome, nomeVendedor, descProduto, estoque
        FROM vendas 
        ORDER BY dtVenda DESC 
        LIMIT {limit} OFFSET {offset}
        """
        
        df = pd.read_sql(query, conn)
        conn.close()
        
        return jsonify({
            'total': len(df),
            'limit': limit,
            'offset': offset,
            'data': df.to_dict(orient='records')
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/estatisticas', methods=['GET'])
def get_estatisticas():
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({'error': 'Database connection failed'}), 500
        
        query = """
        SELECT 
            COUNT(*) as total_vendas,
            COALESCE(SUM(valor), 0) as valor_total,
            COALESCE(AVG(valor), 0) as ticket_medio,
            COALESCE(MIN(valor), 0) as valor_minimo,
            COALESCE(MAX(valor), 0) as valor_maximo,
            COUNT(DISTINCT cdCliente) as total_clientes,
            COUNT(DISTINCT cdVendedor) as total_vendedores,
            COUNT(DISTINCT cdProduto) as total_produtos
        FROM vendas
        """
        
        df = pd.read_sql(query, conn)
        conn.close()
        
        result = df.to_dict(orient='records')[0]
        result['valor_total'] = float(result['valor_total'])
        result['ticket_medio'] = float(result['ticket_medio'])
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/vendas/vendedor/<int:cdVendedor>', methods=['GET'])
def get_vendas_vendedor(cdVendedor):
    try:
        conn = get_db_connection()
        query = f"""
        SELECT 
            cdVendedor,
            nomeVendedor,
            COUNT(*) as qtdVendas,
            SUM(valor) as valorTotal,
            AVG(valor) as ticketMedio
        FROM vendas
        WHERE cdVendedor = {cdVendedor}
        GROUP BY cdVendedor, nomeVendedor
        """
        
        df = pd.read_sql(query, conn)
        conn.close()
        
        if len(df) == 0:
            return jsonify({'error': 'Vendedor nao encontrado'}), 404
        
        return jsonify(df.to_dict(orient='records')[0])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/top/produtos', methods=['GET'])
def get_top_produtos():
    try:
        limit = min(request.args.get('limit', 10, type=int), 50)
        
        conn = get_db_connection()
        query = f"""
        SELECT 
            cdProduto,
            descProduto,
            COUNT(*) as qtdVendas,
            SUM(valor) as valorTotal,
            AVG(valor) as ticketMedio
        FROM vendas
        GROUP BY cdProduto, descProduto
        ORDER BY qtdVendas DESC
        LIMIT {limit}
        """
        
        df = pd.read_sql(query, conn)
        conn.close()
        
        return jsonify({
            'total': len(df),
            'data': df.to_dict(orient='records')
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/top/vendedores', methods=['GET'])
def get_top_vendedores():
    try:
        limit = min(request.args.get('limit', 10, type=int), 50)
        
        conn = get_db_connection()
        query = f"""
        SELECT 
            cdVendedor,
            nomeVendedor,
            COUNT(*) as qtdVendas,
            SUM(valor) as valorTotal,
            AVG(valor) as ticketMedio
        FROM vendas
        GROUP BY cdVendedor, nomeVendedor
        ORDER BY valorTotal DESC
        LIMIT {limit}
        """
        
        df = pd.read_sql(query, conn)
        conn.close()
        
        return jsonify({
            'total': len(df),
            'data': df.to_dict(orient='records')
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Iniciando API KPMG na porta 5000...")
    app.run(host='0.0.0.0', port=5000, debug=True)
