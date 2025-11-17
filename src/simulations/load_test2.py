import requests
import concurrent.futures
import time
import random
import json
from datetime import datetime
from collections import defaultdict

# Configurações
API_URL = "http://localhost:5000"
NUM_USERS = 600  # Número de usuários simultâneos
NUM_REQUESTS_PER_USER = 35  # Requisições por usuário
DOCUMENT_IDS = list(range(1, 11))  # IDs dos documentos existentes (1-10)

# Estatísticas globais
stats = {
    'total_requests': 0,
    'successful_requests': 0,
    'failed_requests': 0,
    'response_times': [],
    'errors': defaultdict(int),
    'operations': defaultdict(int)
}

def get_random_document_id():
    """Retorna um ID de documento existente"""
    return random.choice(DOCUMENT_IDS)

def simulate_user(user_id):
    """Simula o comportamento de um usuário"""
    user_stats = {
        'user_id': user_id,
        'requests': 0,
        'success': 0,
        'failed': 0,
        'operations': defaultdict(int)
    }
    
    for i in range(NUM_REQUESTS_PER_USER):
        # Distribuição de operações:
        # 60% leitura, 30% atualização, 10% criação
        operation = random.choices(
            ['read', 'update', 'create'],
            weights=[0.6, 0.3, 0.1]
        )[0]
        
        start_time = time.time()
        
        try:
            if operation == 'read':
                # Consultar documento existente
                doc_id = get_random_document_id()
                response = requests.get(f"{API_URL}/documents/{doc_id}", timeout=10)
                user_stats['operations']['read'] += 1
                
            elif operation == 'update':
                # Atualizar documento existente
                doc_id = get_random_document_id()
                data = {
                    'title': f'Documento Atualizado {user_id}-{i}',
                    'content': (
                        f'Conteúdo atualizado pelo usuário {user_id} '
                        f'na iteração {i} às {datetime.now()}'
                    )
                }
                response = requests.put(f"{API_URL}/documents/{doc_id}", json=data, timeout=10)
                user_stats['operations']['update'] += 1
                
            elif operation == 'create':
                # Criar novo documento
                data = {
                    'title': f'Novo Documento {user_id}-{i}',
                    'content': f'Criado pelo usuário {user_id} na iteração {i}'
                }
                response = requests.post(f"{API_URL}/documents", json=data, timeout=10)
                user_stats['operations']['create'] += 1
            
            response_time = time.time() - start_time
            
            # Aqui só conta como sucesso se o HTTP for 200 ou 201
            if response.status_code in [200, 201]:
                user_stats['success'] += 1
                stats['response_times'].append(response_time)
            else:
                user_stats['failed'] += 1
                stats['errors'][f"HTTP_{response.status_code}"] += 1
                
        except requests.exceptions.Timeout:
            user_stats['failed'] += 1
            stats['errors']['Timeout'] += 1
        except requests.exceptions.ConnectionError:
            user_stats['failed'] += 1
            stats['errors']['ConnectionError'] += 1
        except Exception as e:
            user_stats['failed'] += 1
            stats['errors'][type(e).__name__] += 1
        finally:
            # Toda tentativa conta como uma requisição,
            # mesmo se caiu em exceção lá em cima.
            user_stats['requests'] += 1
        
        # Pequeno delay aleatório entre requisições (0-100ms)
        time.sleep(random.uniform(0, 0.1))
    
    return user_stats

def create_checkpoint():
    """Cria um checkpoint antes do teste"""
    try:
        response = requests.post(f"{API_URL}/checkpoint", timeout=10)
        if response.status_code == 201:
            data = response.json()
            print(f"✓ Checkpoint criado: {data['checkpoint_id']}")
            return data['checkpoint_id']
        else:
            print(f"⚠ Falha ao criar checkpoint: {response.status_code}")
            return None
    except Exception as e:
        print(f"⚠ Erro ao criar checkpoint: {e}")
        return None

def test_rollback(checkpoint_id):
    """Testa o rollback após o teste de carga"""
    if not checkpoint_id:
        print("⚠ Sem checkpoint para rollback")
        return
    
    try:
        print(f"\nExecutando rollback para checkpoint: {checkpoint_id}")
        response = requests.post(
            f"{API_URL}/rollback",
            json={'checkpoint_id': checkpoint_id},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Rollback executado com sucesso!")
            print(f"  - Documentos restaurados: {data['documents_restored']}")
            print(f"  - Timestamp do checkpoint: {data['checkpoint_timestamp']}")
        else:
            print(f"✗ Falha no rollback: {response.status_code}")
            print(f"  Resposta: {response.text}")
    except Exception as e:
        print(f"✗ Erro ao executar rollback: {e}")

def check_health():
    """Verifica a saúde da API antes do teste"""
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✓ API está saudável")
            return True
        else:
            print(f"✗ API retornou status {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Não foi possível conectar à API: {e}")
        return False

def run_load_test():
    """Executa o teste de carga"""
    print("=" * 60)
    print("TESTE DE CARGA - API DE DOCUMENTOS")
    print("=" * 60)
    print(f"Usuários simultâneos: {NUM_USERS}")
    print(f"Requisições por usuário: {NUM_REQUESTS_PER_USER}")
    print(f"Total de requisições (esperado): {NUM_USERS * NUM_REQUESTS_PER_USER}")
    print(f"IDs de documentos válidos: {DOCUMENT_IDS}")
    print("=" * 60)
    
    # Verificar saúde da API
    print("\n1. Verificando saúde da API...")
    if not check_health():
        print("\n✗ API não está disponível. Abortando teste.")
        return
    
    # Criar checkpoint
    print("\n2. Criando checkpoint antes do teste...")
    checkpoint_id = create_checkpoint()
    
    # Iniciar teste
    print(f"\n3. Iniciando teste de carga...")
    start_time = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=NUM_USERS) as executor:
        futures = [executor.submit(simulate_user, i) for i in range(NUM_USERS)]
        user_results = [future.result() for future in concurrent.futures.as_completed(futures)]
    
    end_time = time.time()
    duration = end_time - start_time
    
    # Agregar estatísticas
    for user_stat in user_results:
        stats['total_requests'] += user_stat['requests']
        stats['successful_requests'] += user_stat['success']
        stats['failed_requests'] += user_stat['failed']
        for op, count in user_stat['operations'].items():
            stats['operations'][op] += count
    
    # Calcular métricas
    if stats['response_times']:
        avg_response_time = sum(stats['response_times']) / len(stats['response_times'])
        min_response_time = min(stats['response_times'])
        max_response_time = max(stats['response_times'])
        
        # Percentis
        sorted_times = sorted(stats['response_times'])
        p50 = sorted_times[len(sorted_times) // 2]
        p95 = sorted_times[int(len(sorted_times) * 0.95)]
        p99 = sorted_times[int(len(sorted_times) * 0.99)]
    else:
        avg_response_time = min_response_time = max_response_time = 0
        p50 = p95 = p99 = 0
    
    throughput = stats['total_requests'] / duration if duration > 0 else 0
    success_rate = (
        stats['successful_requests'] / stats['total_requests'] * 100
        if stats['total_requests'] > 0 else 0
    )
    
    # Exibir resultados
    print("\n" + "=" * 60)
    print("RESULTADOS DO TESTE DE CARGA")
    print("=" * 60)
    print(f"\n📊 Estatísticas Gerais:")
    print(f"  Duração total: {duration:.2f}s")
    print(f"  Total de requisições: {stats['total_requests']}")
    print(f"  Requisições bem-sucedidas: {stats['successful_requests']}")
    print(f"  Requisições falhas: {stats['failed_requests']}")
    print(f"  Taxa de sucesso: {success_rate:.2f}%")
    print(f"  Throughput: {throughput:.2f} req/s")
    
    print(f"\n⚡ Tempos de Resposta (apenas requisições HTTP bem-sucedidas):")
    print(f"  Média: {avg_response_time*1000:.2f}ms")
    print(f"  Mínimo: {min_response_time*1000:.2f}ms")
    print(f"  Máximo: {max_response_time*1000:.2f}ms")
    print(f"  P50 (mediana): {p50*1000:.2f}ms")
    print(f"  P95: {p95*1000:.2f}ms")
    print(f"  P99: {p99*1000:.2f}ms")
    
    print(f"\n🔧 Operações Realizadas:")
    for op, count in stats['operations'].items():
        percentage = (count / stats['total_requests'] * 100) if stats['total_requests'] > 0 else 0
        print(f"  {op.capitalize()}: {count} ({percentage:.1f}%)")
    
    if stats['errors']:
        print(f"\n❌ Erros Encontrados:")
        for error, count in stats['errors'].items():
            print(f"  {error}: {count}")
    
    # Testar rollback
    if checkpoint_id:
        print("\n" + "=" * 60)
        print("TESTANDO RECUPERAÇÃO (ROLLBACK)")
        print("=" * 60)
        test_rollback(checkpoint_id)
    
    print("\n" + "=" * 60)
    print("TESTE CONCLUÍDO")
    print("=" * 60)
    
    # Avaliar resultado
    if success_rate < 95:
        print("\n⚠️  ALERTA: Taxa de sucesso abaixo de 95%")
        print("   O sistema pode estar sobrecarregado!")
    elif max_response_time > 5:
        print("\n⚠️  ALERTA: Tempo de resposta máximo muito alto (>5s)")
        print("   Considere otimizar o sistema!")
    else:
        print("\n✓ Sistema passou no teste de carga!")

if __name__ == "__main__":
    run_load_test()
