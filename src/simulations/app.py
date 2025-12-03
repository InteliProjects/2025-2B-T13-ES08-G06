from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_caching import Cache
from datetime import datetime
from collections import deque
import os
import json
import time
import statistics

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://user:password@db:5432/documents_db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# AJ-02: Configuração de Cache em Memória
# Cache para reduzir latência em queries repetidas
app.config['CACHE_TYPE'] = 'SimpleCache'  # Cache em memória
app.config['CACHE_DEFAULT_TIMEOUT'] = 60  # TTL padrão de 60 segundos

db = SQLAlchemy(app)
cache = Cache(app)

# Variáveis para checkpoint e rollback
checkpoint_store = {}
last_checkpoint_time = None

# AJ-03: Métricas de Latência para Monitoramento
# Armazena latências das últimas requisições (janela de 1 minuto)
latency_window = deque(maxlen=1000)  # Últimas 1000 requisições
LATENCY_THRESHOLD_P95 = 200  # ms - threshold para alerta de degradação

# Modelo do Documento
class Document(db.Model):
    __tablename__ = 'documents'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

# Inicializar banco de dados
with app.app_context():
    db.create_all()
    
    # Popular banco se estiver vazio
    if Document.query.count() == 0:
        sample_docs = [
            Document(title="Documento 1", content="Este é o primeiro documento de teste."),
            Document(title="Documento 2", content="Conteúdo do segundo documento."),
            Document(title="Documento 3", content="Terceiro documento com informações importantes."),
            Document(title="Documento 4", content="Documento sobre arquitetura de software."),
            Document(title="Documento 5", content="Guia de boas práticas de programação."),
            Document(title="Documento 6", content="Manual de operações do sistema."),
            Document(title="Documento 7", content="Documento de requisitos funcionais."),
            Document(title="Documento 8", content="Especificação técnica do projeto."),
            Document(title="Documento 9", content="Relatório de testes automatizados."),
            Document(title="Documento 10", content="Documentação da API REST."),
        ]
        db.session.add_all(sample_docs)
        db.session.commit()
        print("Banco de dados populado com 10 documentos!")

# ============ MIDDLEWARE PARA MÉTRICAS DE LATÊNCIA ============

@app.before_request
def start_timer():
    """Registra o início da requisição para cálculo de latência"""
    request.start_time = time.time()

@app.after_request
def record_latency(response):
    """
    AJ-03: Registra latência de cada requisição para monitoramento
    Permite cálculo de métricas P95/P99 em tempo real
    """
    if hasattr(request, 'start_time'):
        latency_ms = (time.time() - request.start_time) * 1000  # Converte para ms
        latency_window.append(latency_ms)
    return response

# ============ ENDPOINTS BÁSICOS ============

@app.route('/health', methods=['GET'])
@cache.cached(timeout=10)  # AJ-02: Cache de 10s para health check
def health():
    """
    Endpoint básico de saúde
    Cache: 10 segundos (alta frequência de consulta)
    """
    return jsonify({'status': 'healthy', 'timestamp': datetime.utcnow().isoformat()}), 200

@app.route('/documents', methods=['GET'])
@cache.cached(timeout=60, query_string=True)  # AJ-02: Cache de 60s para listagem
def get_documents():
    """
    Listar todos os documentos
    Cache: 60 segundos (reduz carga no banco para queries repetidas)
    """
    try:
        documents = Document.query.all()
        return jsonify({
            'success': True,
            'count': len(documents),
            'documents': [doc.to_dict() for doc in documents]
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/documents/<int:doc_id>', methods=['GET'])
def get_document(doc_id):
    """Consultar um documento específico"""
    try:
        document = Document.query.get(doc_id)
        if not document:
            return jsonify({'success': False, 'error': 'Documento não encontrado'}), 404
        return jsonify({'success': True, 'document': document.to_dict()}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/documents', methods=['POST'])
def create_document():
    """
    Criar um novo documento
    AJ-02: Invalida cache após operação de escrita
    """
    try:
        data = request.get_json()

        if not data or 'title' not in data or 'content' not in data:
            return jsonify({'success': False, 'error': 'Título e conteúdo são obrigatórios'}), 400

        new_doc = Document(
            title=data['title'],
            content=data['content']
        )
        db.session.add(new_doc)
        db.session.commit()

        # AJ-02: Invalida cache de documentos após criar novo documento
        cache.delete_memoized(get_documents)

        return jsonify({
            'success': True,
            'message': 'Documento criado com sucesso',
            'document': new_doc.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/documents/<int:doc_id>', methods=['PUT'])
def update_document(doc_id):
    """
    Editar um documento existente
    AJ-02: Invalida cache após operação de escrita
    """
    try:
        document = Document.query.get(doc_id)
        if not document:
            return jsonify({'success': False, 'error': 'Documento não encontrado'}), 404

        data = request.get_json()

        if 'title' in data:
            document.title = data['title']
        if 'content' in data:
            document.content = data['content']

        db.session.commit()

        # AJ-02: Invalida cache de documentos após atualização
        cache.delete_memoized(get_documents)

        return jsonify({
            'success': True,
            'message': 'Documento atualizado com sucesso',
            'document': document.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

# ============ TÁTICAS DE RESILIÊNCIA ============

@app.route('/heartbeat', methods=['GET'])
def heartbeat():
    """
    HEARTBEAT - Monitoramento com Métricas de Latência (AJ-03)
    Verifica se o serviço está respondendo e retorna métricas de performance

    Status:
    - "healthy": Operando normalmente (P95 < 200ms)
    - "degraded": Latência elevada mas disponível (P95 >= 200ms)
    - "unhealthy": Erro de conexão com banco
    """
    try:
        # Testa conexão com banco de dados
        doc_count = Document.query.count()
        db_status = 'connected'

        # AJ-03: Calcula métricas de latência P95/P99
        latency_metrics = {}
        status = 'healthy'

        if len(latency_window) >= 10:  # Mínimo de 10 amostras
            sorted_latencies = sorted(latency_window)
            n = len(sorted_latencies)

            # Calcula percentis
            p50_index = int(n * 0.50)
            p95_index = int(n * 0.95)
            p99_index = int(n * 0.99)

            latency_metrics = {
                'sample_size': n,
                'avg_latency_ms': round(statistics.mean(sorted_latencies), 2),
                'p50_latency_ms': round(sorted_latencies[p50_index], 2),
                'p95_latency_ms': round(sorted_latencies[p95_index], 2),
                'p99_latency_ms': round(sorted_latencies[p99_index], 2),
                'min_latency_ms': round(min(sorted_latencies), 2),
                'max_latency_ms': round(max(sorted_latencies), 2)
            }

            # AJ-03: Determina status baseado em threshold de P95
            if latency_metrics['p95_latency_ms'] >= LATENCY_THRESHOLD_P95:
                status = 'degraded'
                latency_metrics['warning'] = f"P95 latency ({latency_metrics['p95_latency_ms']}ms) exceeds threshold ({LATENCY_THRESHOLD_P95}ms)"

    except Exception as e:
        doc_count = 0
        db_status = f'error: {str(e)}'
        status = 'unhealthy'
        latency_metrics = {}

    response = {
        'status': status,
        'timestamp': datetime.utcnow().isoformat(),
        'uptime': time.time(),
        'database': db_status,
        'document_count': doc_count,
        'service': 'Document API',
        'version': '1.1.0'  # Atualizado com AJ-02 e AJ-03
    }

    # Adiciona métricas de latência se disponíveis
    if latency_metrics:
        response['latency_metrics'] = latency_metrics

    return jsonify(response), 200

@app.route('/checkpoint', methods=['POST'])
def checkpoint():
    """
    CHECKPOINT - Prevenção
    Salva o estado atual do sistema para possível recuperação
    AJ-02: Invalida cache após criar checkpoint
    """
    global checkpoint_store, last_checkpoint_time

    try:
        # Captura todos os documentos
        documents = Document.query.all()

        checkpoint_data = {
            'timestamp': datetime.utcnow().isoformat(),
            'document_count': len(documents),
            'documents': [doc.to_dict() for doc in documents]
        }

        checkpoint_id = f"checkpoint_{int(time.time())}"
        checkpoint_store[checkpoint_id] = checkpoint_data
        last_checkpoint_time = datetime.utcnow()

        # Manter apenas os últimos 5 checkpoints
        if len(checkpoint_store) > 5:
            oldest_key = min(checkpoint_store.keys())
            del checkpoint_store[oldest_key]

        # AJ-02: Invalida cache após checkpoint (estado pode ter mudado)
        cache.clear()

        return jsonify({
            'success': True,
            'checkpoint_id': checkpoint_id,
            'timestamp': checkpoint_data['timestamp'],
            'documents_saved': len(documents),
            'message': 'Checkpoint criado com sucesso'
        }), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/checkpoint', methods=['GET'])
def list_checkpoints():
    """Lista todos os checkpoints disponíveis"""
    return jsonify({
        'success': True,
        'checkpoints': list(checkpoint_store.keys()),
        'count': len(checkpoint_store),
        'last_checkpoint': last_checkpoint_time.isoformat() if last_checkpoint_time else None
    }), 200

@app.route('/rollback', methods=['POST'])
def rollback():
    """
    ROLLBACK - Recuperação
    Restaura o sistema para um estado anterior salvo em checkpoint
    AJ-02: Invalida cache após rollback (estado restaurado)
    """
    try:
        data = request.get_json()

        if not data or 'checkpoint_id' not in data:
            # Se não especificado, usa o checkpoint mais recente
            if not checkpoint_store:
                return jsonify({
                    'success': False,
                    'error': 'Nenhum checkpoint disponível'
                }), 404

            checkpoint_id = max(checkpoint_store.keys())
        else:
            checkpoint_id = data['checkpoint_id']

        if checkpoint_id not in checkpoint_store:
            return jsonify({
                'success': False,
                'error': f'Checkpoint {checkpoint_id} não encontrado'
            }), 404

        # Recupera dados do checkpoint
        checkpoint_data = checkpoint_store[checkpoint_id]

        # Remove todos os documentos atuais
        Document.query.delete()

        # Restaura documentos do checkpoint
        for doc_data in checkpoint_data['documents']:
            restored_doc = Document(
                id=doc_data['id'],
                title=doc_data['title'],
                content=doc_data['content'],
                created_at=datetime.fromisoformat(doc_data['created_at']),
                updated_at=datetime.fromisoformat(doc_data['updated_at'])
            )
            db.session.add(restored_doc)

        db.session.commit()

        # AJ-02: Invalida todo o cache após rollback (estado completamente alterado)
        cache.clear()

        return jsonify({
            'success': True,
            'checkpoint_id': checkpoint_id,
            'checkpoint_timestamp': checkpoint_data['timestamp'],
            'documents_restored': len(checkpoint_data['documents']),
            'message': 'Rollback executado com sucesso'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)