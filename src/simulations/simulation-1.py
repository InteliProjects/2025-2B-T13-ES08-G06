"""
SIMULAÇÃO 1: VERIFICAÇÃO DE MELHORIAS
Objetivo: Verificar se as táticas de resiliência (checkpoint/rollback) funcionam corretamente
Carga: LEVE - para observar comportamento normal do sistema
"""

import requests
import time
import json
from datetime import datetime

API_URL = "http://localhost:5000"

# Configurações LEVES para observar melhorias
NUM_USERS = 10  # Poucos usuários para carga controlada
NUM_REQUESTS_PER_USER = 20  # Total: 200 requisições
DOCUMENT_IDS = list(range(1, 11))

class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{text.center(70)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 70}{Colors.END}\n")

def print_success(text):
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")

def print_error(text):
    print(f"{Colors.RED}✗ {text}{Colors.END}")

def print_info(text):
    print(f"{Colors.BLUE}ℹ {text}{Colors.END}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")

def test_health():
    """Testa endpoint de saúde"""
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code == 200:
            print_success("API está saudável")
            return True
        print_error(f"API retornou status {response.status_code}")
        return False
    except Exception as e:
        print_error(f"Não foi possível conectar à API: {e}")
        return False

def test_heartbeat():
    """Testa tática de monitoramento - Heartbeat"""
    print_info("Testando HEARTBEAT (Monitoramento)...")
    try:
        response = requests.get(f"{API_URL}/heartbeat", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print_success(f"Heartbeat funcionando - Status: {data['status']}")
            print(f"  └─ Uptime: {data['uptime']:.2f}s")
            print(f"  └─ Banco: {data['database']}")
            print(f"  └─ Documentos: {data['document_count']}")
            return True
        print_error(f"Heartbeat falhou com status {response.status_code}")
        return False
    except Exception as e:
        print_error(f"Erro no heartbeat: {e}")
        return False

def get_document_count():
    """Obtém contagem atual de documentos"""
    try:
        response = requests.get(f"{API_URL}/documents", timeout=5)
        if response.status_code == 200:
            data = response.json()
            return data['count']
        return None
    except:
        return None

def create_checkpoint():
    """Cria checkpoint - Tática de Prevenção"""
    print_info("Criando CHECKPOINT (Prevenção)...")
    try:
        response = requests.post(f"{API_URL}/checkpoint", timeout=10)
        if response.status_code == 201:
            data = response.json()
            print_success(f"Checkpoint criado: {data['checkpoint_id']}")
            print(f"  └─ Documentos salvos: {data['documents_saved']}")
            print(f"  └─ Timestamp: {data['timestamp']}")
            return data['checkpoint_id']
        print_error(f"Falha ao criar checkpoint: {response.status_code}")
        return None
    except Exception as e:
        print_error(f"Erro ao criar checkpoint: {e}")
        return None

def perform_operations():
    """Realiza operações para modificar o estado"""
    print_info("Realizando operações no sistema...")
    operations = {
        'created': 0,
        'updated': 0,
        'errors': 0
    }
    
    # Criar 5 novos documentos
    print("  └─ Criando 5 novos documentos...")
    for i in range(5):
        try:
            data = {
                'title': f'Documento de Teste {i+1}',
                'content': f'Conteúdo criado para teste de checkpoint/rollback'
            }
            response = requests.post(f"{API_URL}/documents", json=data, timeout=5)
            if response.status_code == 201:
                operations['created'] += 1
        except:
            operations['errors'] += 1
    
    # Atualizar documentos existentes
    print("  └─ Atualizando documentos existentes...")
    for doc_id in [1, 2, 3]:
        try:
            data = {
                'title': f'Documento {doc_id} - MODIFICADO',
                'content': 'Este documento foi modificado durante o teste'
            }
            response = requests.put(f"{API_URL}/documents/{doc_id}", json=data, timeout=5)
            if response.status_code == 200:
                operations['updated'] += 1
        except:
            operations['errors'] += 1
    
    print_success(f"Operações concluídas:")
    print(f"  └─ Criados: {operations['created']}")
    print(f"  └─ Atualizados: {operations['updated']}")
    if operations['errors'] > 0:
        print_warning(f"  └─ Erros: {operations['errors']}")
    
    return operations

def test_rollback(checkpoint_id):
    """Testa tática de recuperação - Rollback"""
    print_info("Executando ROLLBACK (Recuperação)...")
    try:
        response = requests.post(
            f"{API_URL}/rollback",
            json={'checkpoint_id': checkpoint_id},
            timeout=30
        )
        if response.status_code == 200:
            data = response.json()
            print_success("Rollback executado com sucesso!")
            print(f"  └─ Checkpoint: {data['checkpoint_id']}")
            print(f"  └─ Documentos restaurados: {data['documents_restored']}")
            print(f"  └─ Timestamp original: {data['checkpoint_timestamp']}")
            return True
        print_error(f"Rollback falhou: {response.status_code}")
        return False
    except Exception as e:
        print_error(f"Erro no rollback: {e}")
        return False

def verify_restoration(original_count):
    """Verifica se o sistema foi restaurado corretamente"""
    print_info("Verificando restauração...")
    current_count = get_document_count()
    
    if current_count == original_count:
        print_success(f"Sistema restaurado corretamente! Documentos: {current_count}")
        return True
    else:
        print_error(f"Restauração incorreta! Esperado: {original_count}, Atual: {current_count}")
        return False

def run_simulation_1():
    """Executa a Simulação 1 completa"""
    print_header("SIMULAÇÃO 1: VERIFICAÇÃO DE MELHORIAS")
    print(f"{Colors.BOLD}Objetivo:{Colors.END} Validar funcionamento das táticas de resiliência")
    print(f"{Colors.BOLD}Carga:{Colors.END} LEVE (10 usuários, 200 requisições)")
    print(f"{Colors.BOLD}Táticas testadas:{Colors.END} Heartbeat, Checkpoint, Rollback\n")
    
    results = {
        'health': False,
        'heartbeat': False,
        'checkpoint': False,
        'rollback': False,
        'restoration': False
    }
    
    # FASE 1: Verificações iniciais
    print_header("FASE 1: Verificações Iniciais")
    results['health'] = test_health()
    if not results['health']:
        print_error("Sistema não está disponível. Abortando teste.")
        return
    
    results['heartbeat'] = test_heartbeat()
    
    # FASE 2: Estado inicial
    print_header("FASE 2: Captura do Estado Inicial")
    original_count = get_document_count()
    if original_count:
        print_success(f"Estado inicial: {original_count} documentos")
    else:
        print_error("Não foi possível obter estado inicial")
        return
    
    # FASE 3: Criar checkpoint
    print_header("FASE 3: Criar Checkpoint (Prevenção)")
    checkpoint_id = create_checkpoint()
    results['checkpoint'] = checkpoint_id is not None
    
    if not checkpoint_id:
        print_error("Não foi possível criar checkpoint. Abortando teste.")
        return
    
    time.sleep(1)
    
    # FASE 4: Modificar estado
    print_header("FASE 4: Modificar Estado do Sistema")
    operations = perform_operations()
    
    time.sleep(1)
    
    # FASE 5: Verificar mudanças
    print_header("FASE 5: Verificar Mudanças")
    modified_count = get_document_count()
    if modified_count and modified_count != original_count:
        print_success(f"Estado modificado: {original_count} → {modified_count} documentos")
        print_info(f"Diferença: +{modified_count - original_count} documentos")
    else:
        print_warning("Estado não foi modificado como esperado")
    
    # FASE 6: Executar rollback
    print_header("FASE 6: Executar Rollback (Recuperação)")
    results['rollback'] = test_rollback(checkpoint_id)
    
    time.sleep(1)
    
    # FASE 7: Verificar restauração
    print_header("FASE 7: Verificar Restauração")
    results['restoration'] = verify_restoration(original_count)
    
    # FASE 8: Teste final de heartbeat
    print_header("FASE 8: Verificação Final")
    test_heartbeat()
    
    # RESULTADOS FINAIS
    print_header("RESULTADOS DA SIMULAÇÃO 1")
    
    total_tests = len(results)
    passed_tests = sum(results.values())
    
    print(f"{Colors.BOLD}Resumo dos Testes:{Colors.END}\n")
    
    for test_name, passed in results.items():
        status = f"{Colors.GREEN}✓ PASSOU{Colors.END}" if passed else f"{Colors.RED}✗ FALHOU{Colors.END}"
        print(f"  {test_name.replace('_', ' ').title()}: {status}")
    
    print(f"\n{Colors.BOLD}Score Final:{Colors.END} {passed_tests}/{total_tests} testes passaram")
    
    success_rate = (passed_tests / total_tests) * 100
    print(f"{Colors.BOLD}Taxa de Sucesso:{Colors.END} {success_rate:.1f}%\n")
    
    if success_rate == 100:
        print_success("🎉 TODAS as táticas de resiliência estão funcionando corretamente!")
    elif success_rate >= 80:
        print_warning("⚠️  A maioria das táticas funciona, mas há melhorias necessárias")
    else:
        print_error("❌ Sistema apresenta problemas graves nas táticas de resiliência")
    
    print_header("SIMULAÇÃO 1 CONCLUÍDA")
    
    return results

if __name__ == "__main__":
    run_simulation_1()