"""
SIMULAÇÃO 2: CENÁRIOS DE EXCEÇÃO
Objetivo: Identificar quebras, falhas e comportamento sob condições adversas
Carga: MÉDIA COM PICOS - para forçar exceções
"""

import requests
import concurrent.futures
import time
import random
from datetime import datetime
from collections import defaultdict

API_URL = "http://localhost:5000"

# Configurações para FORÇAR EXCEÇÕES
NUM_USERS_NORMAL = 30  # Carga normal
NUM_USERS_SPIKE = 100  # Pico de carga
NUM_REQUESTS_PER_USER = 30  # Total variável
DOCUMENT_IDS = list(range(1, 11))

class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.BOLD}{Colors.MAGENTA}{'=' * 70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.MAGENTA}{text.center(70)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.MAGENTA}{'=' * 70}{Colors.END}\n")

def print_success(text):
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")

def print_error(text):
    print(f"{Colors.RED}✗ {text}{Colors.END}")

def print_info(text):
    print(f"{Colors.BLUE}ℹ {text}{Colors.END}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")

stats = defaultdict(lambda: defaultdict(int))
errors_detail = defaultdict(list)

def scenario_normal_load(user_id):
    """Cenário 1: Carga normal"""
    for i in range(NUM_REQUESTS_PER_USER):
        try:
            doc_id = random.choice(DOCUMENT_IDS)
            response = requests.get(f"{API_URL}/documents/{doc_id}", timeout=5)
            
            if response.status_code == 200:
                stats['normal']['success'] += 1
            else:
                stats['normal']['errors'] += 1
                errors_detail['normal'].append(f"HTTP_{response.status_code}")
        except requests.exceptions.Timeout:
            stats['normal']['timeouts'] += 1
            errors_detail['normal'].append('Timeout')
        except Exception as e:
            stats['normal']['exceptions'] += 1
            errors_detail['normal'].append(type(e).__name__)
        
        time.sleep(random.uniform(0.05, 0.15))

def scenario_burst_traffic(user_id):
    """Cenário 2: Tráfego em rajada (burst)"""
    for i in range(NUM_REQUESTS_PER_USER):
        try:
            # Rajadas rápidas sem delay
            operation = random.choice(['read', 'write'])
            
            if operation == 'read':
                doc_id = random.choice(DOCUMENT_IDS)
                response = requests.get(f"{API_URL}/documents/{doc_id}", timeout=2)
            else:
                doc_id = random.choice(DOCUMENT_IDS)
                data = {'title': f'Burst {user_id}-{i}', 'content': 'Burst test'}
                response = requests.put(f"{API_URL}/documents/{doc_id}", json=data, timeout=2)
            
            if response.status_code in [200, 201]:
                stats['burst']['success'] += 1
            else:
                stats['burst']['errors'] += 1
                errors_detail['burst'].append(f"HTTP_{response.status_code}")
        except requests.exceptions.Timeout:
            stats['burst']['timeouts'] += 1
            errors_detail['burst'].append('Timeout')
        except Exception as e:
            stats['burst']['exceptions'] += 1
            errors_detail['burst'].append(type(e).__name__)

def scenario_concurrent_writes(user_id):
    """Cenário 3: Escritas concorrentes no mesmo documento"""
    target_doc = 1  # Todos escrevem no documento 1
    
    for i in range(NUM_REQUESTS_PER_USER):
        try:
            data = {
                'title': f'Concurrent Write from User {user_id}',
                'content': f'Written at {datetime.now()} by user {user_id}'
            }
            response = requests.put(f"{API_URL}/documents/{target_doc}", json=data, timeout=3)
            
            if response.status_code == 200:
                stats['concurrent']['success'] += 1
            else:
                stats['concurrent']['errors'] += 1
                errors_detail['concurrent'].append(f"HTTP_{response.status_code}")
        except requests.exceptions.Timeout:
            stats['concurrent']['timeouts'] += 1
            errors_detail['concurrent'].append('Timeout')
        except Exception as e:
            stats['concurrent']['exceptions'] += 1
            errors_detail['concurrent'].append(type(e).__name__)
        
        time.sleep(random.uniform(0, 0.05))

def scenario_massive_creates(user_id):
    """Cenário 4: Criação massiva de documentos"""
    for i in range(NUM_REQUESTS_PER_USER):
        try:
            data = {
                'title': f'Mass Create {user_id}-{i}',
                'content': f'Created by user {user_id} at {datetime.now()}'
            }
            response = requests.post(f"{API_URL}/documents", json=data, timeout=3)
            
            if response.status_code == 201:
                stats['massive_create']['success'] += 1
            else:
                stats['massive_create']['errors'] += 1
                errors_detail['massive_create'].append(f"HTTP_{response.status_code}")
        except requests.exceptions.Timeout:
            stats['massive_create']['timeouts'] += 1
            errors_detail['massive_create'].append('Timeout')
        except Exception as e:
            stats['massive_create']['exceptions'] += 1
            errors_detail['massive_create'].append(type(e).__name__)
        
        time.sleep(random.uniform(0, 0.02))

def scenario_rapid_checkpoints(user_id):
    """Cenário 5: Checkpoints rápidos sucessivos"""
    for i in range(10):  # Menos requisições, mas mais pesadas
        try:
            response = requests.post(f"{API_URL}/checkpoint", timeout=10)
            
            if response.status_code == 201:
                stats['checkpoints']['success'] += 1
            else:
                stats['checkpoints']['errors'] += 1
                errors_detail['checkpoints'].append(f"HTTP_{response.status_code}")
        except requests.exceptions.Timeout:
            stats['checkpoints']['timeouts'] += 1
            errors_detail['checkpoints'].append('Timeout')
        except Exception as e:
            stats['checkpoints']['exceptions'] += 1
            errors_detail['checkpoints'].append(type(e).__name__)
        
        time.sleep(0.1)

def run_scenario(scenario_func, num_users, scenario_name):
    """Executa um cenário de teste"""
    print_info(f"Executando: {scenario_name}")
    print(f"  └─ Usuários: {num_users}")
    print(f"  └─ Requisições por usuário: {NUM_REQUESTS_PER_USER if 'checkpoint' not in scenario_name else 10}")
    
    start_time = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_users) as executor:
        futures = [executor.submit(scenario_func, i) for i in range(num_users)]
        concurrent.futures.wait(futures)
    
    duration = time.time() - start_time
    print_success(f"Concluído em {duration:.2f}s")
    
    return duration

def analyze_scenario_results(scenario_name):
    """Analisa resultados de um cenário"""
    scenario_stats = stats[scenario_name]
    
    total = sum(scenario_stats.values())
    if total == 0:
        print_warning(f"Nenhuma requisição registrada para {scenario_name}")
        return
    
    print(f"\n{Colors.BOLD}Cenário: {scenario_name.upper()}{Colors.END}")
    print(f"  Total de requisições: {total}")
    print(f"  └─ Sucessos: {scenario_stats['success']} ({scenario_stats['success']/total*100:.1f}%)")
    print(f"  └─ Erros HTTP: {scenario_stats['errors']} ({scenario_stats['errors']/total*100:.1f}%)")
    print(f"  └─ Timeouts: {scenario_stats['timeouts']} ({scenario_stats['timeouts']/total*100:.1f}%)")
    print(f"  └─ Exceções: {scenario_stats['exceptions']} ({scenario_stats['exceptions']/total*100:.1f}%)")
    
    # Análise de erros
    if errors_detail[scenario_name]:
        error_counts = defaultdict(int)
        for error in errors_detail[scenario_name]:
            error_counts[error] += 1
        
        print(f"\n  {Colors.YELLOW}Tipos de erros encontrados:{Colors.END}")
        for error_type, count in sorted(error_counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"    • {error_type}: {count} ocorrências")
    
    # Avaliação
    success_rate = scenario_stats['success'] / total * 100
    if success_rate >= 95:
        print_success(f"  Avaliação: EXCELENTE (taxa de sucesso: {success_rate:.1f}%)")
    elif success_rate >= 80:
        print_warning(f"  Avaliação: ACEITÁVEL (taxa de sucesso: {success_rate:.1f}%)")
    elif success_rate >= 50:
        print_warning(f"  Avaliação: PROBLEMÁTICO (taxa de sucesso: {success_rate:.1f}%)")
    else:
        print_error(f"  Avaliação: CRÍTICO (taxa de sucesso: {success_rate:.1f}%)")

def run_simulation_2():
    """Executa a Simulação 2 completa"""
    print_header("SIMULAÇÃO 2: CENÁRIOS DE EXCEÇÃO")
    print(f"{Colors.BOLD}Objetivo:{Colors.END} Identificar falhas, quebras e pontos fracos")
    print(f"{Colors.BOLD}Carga:{Colors.END} MÉDIA COM PICOS E CONDIÇÕES ADVERSAS")
    print(f"{Colors.BOLD}Cenários:{Colors.END} 5 cenários de stress diferentes\n")
    
    # Verificar se API está disponível
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code != 200:
            print_error("API não está disponível. Abortando.")
            return
        print_success("API disponível. Iniciando testes...\n")
    except:
        print_error("Não foi possível conectar à API. Abortando.")
        return
    
    # CENÁRIO 1: Carga Normal (baseline)
    print_header("CENÁRIO 1: Carga Normal (Baseline)")
    run_scenario(scenario_normal_load, NUM_USERS_NORMAL, "Carga Normal")
    time.sleep(2)
    
    # CENÁRIO 2: Tráfego em Rajada
    print_header("CENÁRIO 2: Tráfego em Rajada (Burst Traffic)")
    print_warning("Este cenário pode causar timeouts!")
    run_scenario(scenario_burst_traffic, NUM_USERS_SPIKE, "Tráfego em Rajada")
    time.sleep(3)
    
    # CENÁRIO 3: Escritas Concorrentes
    print_header("CENÁRIO 3: Escritas Concorrentes no Mesmo Documento")
    print_warning("Testando condição de corrida (race condition)!")
    run_scenario(scenario_concurrent_writes, NUM_USERS_NORMAL, "Escritas Concorrentes")
    time.sleep(2)
    
    # CENÁRIO 4: Criação Massiva
    print_header("CENÁRIO 4: Criação Massiva de Documentos")
    print_warning("Pode sobrecarregar o banco de dados!")
    run_scenario(scenario_massive_creates, NUM_USERS_NORMAL, "Criação Massiva")
    time.sleep(3)
    
    # CENÁRIO 5: Checkpoints Rápidos
    print_header("CENÁRIO 5: Checkpoints Rápidos Sucessivos")
    print_warning("Testando operações pesadas em sequência!")
    run_scenario(scenario_rapid_checkpoints, 5, "Checkpoints Rápidos")
    time.sleep(2)
    
    # ANÁLISE DOS RESULTADOS
    print_header("ANÁLISE DETALHADA DOS CENÁRIOS")
    
    for scenario_name in ['normal', 'burst', 'concurrent', 'massive_create', 'checkpoints']:
        analyze_scenario_results(scenario_name)
    
    # RESUMO GERAL
    print_header("RESUMO GERAL DA SIMULAÇÃO 2")
    
    total_requests = sum(sum(scenario_stats.values()) for scenario_stats in stats.values())
    total_success = sum(scenario_stats['success'] for scenario_stats in stats.values())
    total_errors = sum(scenario_stats['errors'] for scenario_stats in stats.values())
    total_timeouts = sum(scenario_stats['timeouts'] for scenario_stats in stats.values())
    total_exceptions = sum(scenario_stats['exceptions'] for scenario_stats in stats.values())
    
    print(f"{Colors.BOLD}Estatísticas Globais:{Colors.END}")
    print(f"  Total de requisições: {total_requests}")
    print(f"  └─ Sucessos: {total_success} ({total_success/total_requests*100:.1f}%)")
    print(f"  └─ Erros HTTP: {total_errors} ({total_errors/total_requests*100:.1f}%)")
    print(f"  └─ Timeouts: {total_timeouts} ({total_timeouts/total_requests*100:.1f}%)")
    print(f"  └─ Exceções: {total_exceptions} ({total_exceptions/total_requests*100:.1f}%)")
    
    # PROBLEMAS IDENTIFICADOS
    print(f"\n{Colors.BOLD}Problemas Identificados:{Colors.END}")
    
    problems = []
    
    for scenario_name, scenario_stats in stats.items():
        total = sum(scenario_stats.values())
        if total > 0:
            success_rate = scenario_stats['success'] / total * 100
            timeout_rate = scenario_stats['timeouts'] / total * 100
            
            if success_rate < 80:
                problems.append(f"Taxa de sucesso baixa em '{scenario_name}': {success_rate:.1f}%")
            if timeout_rate > 10:
                problems.append(f"Muitos timeouts em '{scenario_name}': {timeout_rate:.1f}%")
    
    if problems:
        for i, problem in enumerate(problems, 1):
            print_error(f"{i}. {problem}")
    else:
        print_success("Nenhum problema crítico identificado!")
    
    # RECOMENDAÇÕES
    print(f"\n{Colors.BOLD}Recomendações:{Colors.END}")
    
    overall_success_rate = total_success / total_requests * 100 if total_requests > 0 else 0
    
    if overall_success_rate < 70:
        print_error("• Sistema está falhando em condições adversas")
        print("  → Implementar circuit breaker")
        print("  → Adicionar rate limiting")
        print("  → Melhorar tratamento de erros")
    elif overall_success_rate < 85:
        print_warning("• Sistema funciona mas tem problemas sob stress")
        print("  → Otimizar queries do banco")
        print("  → Adicionar cache")
        print("  → Revisar timeouts")
    else:
        print_success("• Sistema se comporta bem em cenários adversos")
        print("  → Monitorar continuamente")
        print("  → Implementar alertas para anomalias")
    
    if total_timeouts > total_requests * 0.05:
        print_warning("• Muitos timeouts detectados")
        print("  → Aumentar timeout ou otimizar operações")
    
    print_header("SIMULAÇÃO 2 CONCLUÍDA")

if __name__ == "__main__":
    run_simulation_2()