from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import json
import time
import hashlib

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://user:password@db:5432/documents_db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Variáveis para checkpoint e rollback
checkpoint_store = {}
last_checkpoint_time = None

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

# Modelo de Audit Log (Append-only)
class AuditLog(db.Model):
    __tablename__ = 'audit_logs'

    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(100), nullable=False)
    action = db.Column(db.String(50), nullable=False)  # CREATE, READ, UPDATE, DELETE
    resource_type = db.Column(db.String(50), nullable=False)  # document, checkpoint, etc
    resource_id = db.Column(db.Integer, nullable=True)
    details = db.Column(db.Text, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    hash_sha256 = db.Column(db.String(64), nullable=False)  # Hash para tamper-evident

    def to_dict(self):
        return {
            'id': self.id,
            'user': self.user,
            'action': self.action,
            'resource_type': self.resource_type,
            'resource_id': self.resource_id,
            'details': self.details,
            'timestamp': self.timestamp.isoformat(),
            'hash_sha256': self.hash_sha256
        }

    def calculate_hash(self):
        """Calcula hash SHA-256 do evento para garantir tamper-evident"""
        data_to_hash = f"{self.user}|{self.action}|{self.resource_type}|{self.resource_id}|{self.timestamp.isoformat()}|{self.details}"
        return hashlib.sha256(data_to_hash.encode('utf-8')).hexdigest()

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

# ============ ENDPOINTS BÁSICOS ============

@app.route('/health', methods=['GET'])
def health():
    """Endpoint básico de saúde"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.utcnow().isoformat()}), 200

@app.route('/documents', methods=['GET'])
def get_documents():
    """Listar todos os documentos"""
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
    """Criar um novo documento"""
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
    """Editar um documento existente"""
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
    HEARTBEAT - Monitoramento
    Verifica se o serviço está respondendo e retorna métricas básicas
    """
    try:
        # Testa conexão com banco de dados
        doc_count = Document.query.count()
        db_status = 'connected'
    except Exception as e:
        doc_count = 0
        db_status = f'error: {str(e)}'
    
    return jsonify({
        'status': 'alive',
        'timestamp': datetime.utcnow().isoformat(),
        'uptime': time.time(),
        'database': db_status,
        'document_count': doc_count,
        'service': 'Document API',
        'version': '1.0.0'
    }), 200

@app.route('/checkpoint', methods=['POST'])
def checkpoint():
    """
    CHECKPOINT - Prevenção
    Salva o estado atual do sistema para possível recuperação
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

# ============ AUDITORIA E RASTREABILIDADE ============

@app.route('/audit-log', methods=['POST'])
def create_audit_log():
    """
    AUDIT LOG - Rastreabilidade
    Registra um evento de auditoria (append-only)
    """
    try:
        data = request.get_json()

        if not data or 'user' not in data or 'action' not in data or 'resource_type' not in data:
            return jsonify({
                'success': False,
                'error': 'Campos obrigatórios: user, action, resource_type'
            }), 400

        # Criar entrada de auditoria
        audit_entry = AuditLog(
            user=data['user'],
            action=data['action'],
            resource_type=data['resource_type'],
            resource_id=data.get('resource_id'),
            details=data.get('details', '')
        )

        # Calcular hash antes de salvar
        audit_entry.hash_sha256 = audit_entry.calculate_hash()

        db.session.add(audit_entry)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Evento de auditoria registrado',
            'audit_log': audit_entry.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/audit-log', methods=['GET'])
def get_audit_logs():
    """
    Listar todos os eventos de auditoria (somente leitura - append-only)
    """
    try:
        # Parâmetros opcionais de filtro
        user = request.args.get('user')
        action = request.args.get('action')
        resource_type = request.args.get('resource_type')
        limit = request.args.get('limit', type=int)

        query = AuditLog.query.order_by(AuditLog.timestamp.desc())

        if user:
            query = query.filter_by(user=user)
        if action:
            query = query.filter_by(action=action)
        if resource_type:
            query = query.filter_by(resource_type=resource_type)
        if limit:
            query = query.limit(limit)

        logs = query.all()

        return jsonify({
            'success': True,
            'count': len(logs),
            'audit_logs': [log.to_dict() for log in logs]
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/audit-log/<int:log_id>', methods=['PUT', 'DELETE'])
def modify_audit_log(log_id):
    """
    Bloquear modificação/deleção de logs (append-only enforcement)
    """
    return jsonify({
        'success': False,
        'error': 'Operação não permitida: Audit Log é append-only (imutável)'
    }), 403

@app.route('/audit-log/verify', methods=['GET'])
def verify_audit_logs():
    """
    Verificar integridade dos logs de auditoria
    Recalcula hashes e compara com os armazenados
    """
    try:
        logs = AuditLog.query.all()
        total = len(logs)
        valid = 0
        invalid = 0
        invalid_ids = []

        for log in logs:
            expected_hash = log.calculate_hash()
            if log.hash_sha256 == expected_hash:
                valid += 1
            else:
                invalid += 1
                invalid_ids.append(log.id)

        integrity = 'VALID' if invalid == 0 else 'COMPROMISED'

        return jsonify({
            'success': True,
            'integrity': integrity,
            'total_logs': total,
            'valid_logs': valid,
            'invalid_logs': invalid,
            'invalid_log_ids': invalid_ids,
            'message': f'Verificação concluída: {valid}/{total} logs válidos'
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============ BUSCA (USABILIDADE) ============

@app.route('/documents/search', methods=['POST'])
def search_documents():
    """
    BUSCA - Usabilidade
    Busca literal em documentos (SQL LIKE)
    """
    try:
        data = request.get_json()

        if not data or 'query' not in data:
            return jsonify({'success': False, 'error': 'Campo obrigatório: query'}), 400

        search_query = data['query']
        search_pattern = f'%{search_query}%'

        # Busca em título e conteúdo (ILIKE = case-insensitive no PostgreSQL)
        results = Document.query.filter(
            db.or_(
                Document.title.ilike(search_pattern),
                Document.content.ilike(search_pattern)
            )
        ).all()

        return jsonify({
            'success': True,
            'query': search_query,
            'results_count': len(results),
            'results': [doc.to_dict() for doc in results]
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)