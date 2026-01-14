# criar_app.ps1
$appContent = @'
from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'database': os.getenv('DATABASE_URL')})

@app.route('/')
def home():
    return jsonify({'message': 'API KPMG', 'version': '1.0'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
'@

$appContent | Out-File -FilePath "C:\Users\rafae.RAFAEL_NOTEBOOK\Downloads\kpmg_case\docker\app.py" -Encoding UTF8

Write-Host "Arquivo app.py criado com sucesso!"
