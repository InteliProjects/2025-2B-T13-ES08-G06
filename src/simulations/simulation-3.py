"""
SIMULAÇÃO 3: LIMITES DO SISTEMA
Objetivo: Identificar limites de utilização, capacidade máxima e degradação
Carga: PROGRESSIVA - aumenta gradualmente até quebrar
"""

import requests
import concurrent.futures
import time
import random
from datetime import datetime
from collections import defaultdict
import threading

API_URL = "http://localhost:5000"

# Configurações PROGRESSIVAS
INITIAL_USERS = 10
MAX_USERS = 200
USER_INCREMENT = 10
REQUESTS_PER_USER = 0.5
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
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'=' * 70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text.center(70)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 70}{Colors.END}\n")

def print_success(text):
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")

def print_error(text):
    print(f"{Colors.RED}✗ {text}{Colors.END}")

def print_info(text):
    print(f"{Colors.CYAN}ℹ {text}{Colors.END}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")

class PerformanceMetrics:
    def __init__(self):
        self.lock = threading.Lock()
        self.response_times = []
        self.success_count = 0
        self.error_count = 0
        self.timeout_count = 0
        
    def add_response_time(self, time_ms):
        with self.lock:
            self.response_times.append(time_ms)
    
    def increment_success(self):
        with self.lock:
            self.success_count += 1
    
    def increment_error(self):
        with self.lock:
            self.error_count += 1
    
    def increment_timeout(self):
        with self.lock:
            self.timeout_count += 1
    
    def get_stats(self):
        with self.lock:
            total = self.success_count + self.error_count + self.timeout_count
            
            if not self.response_times:
                return {
                    'total': total,
                    'success': self.success_count,
                    'errors': self.error_count,
                    'timeouts': self.timeout_count,
                    'success_rate': 0,
                    'avg_response_time': 0,
                    'p50': 0,
                    'p95': 0,
                    'p99': 0,
                    'max_response_time': 0
                }
            
            sorted_times = sorted(self.response_times)
            
            return {
                'total': total,
                'success': self.success_count,
                'errors': self.error_count,
                'timeouts': self.timeout_count,
                'success_rate': (self.success_count / total * 100) if total > 0 else 0,
                'avg_response_time': sum(self.response_times) / len(self.response_times),
                'p50': sorted_times[len(sorted_times) // 2],
                'p95': sorted_times[int(len(sorted_times) * 0.95)],
                'p99': sorted_times[int(len(sorted_times) * 0.99)] if len(sorted_times) > 100 else sorted_times[-1],
                'max_response_time': max(self.response_times)
            }
    
    def reset(self):
        with self.lock:
            self.response_times = []
            self.success_count = 0
            self.error_count = 0
            self.timeout_count = 0

def simulate_user_load(user_id, metrics):
    """Simula carga de um usuário"""
    for i in range(REQUESTS_PER_USER):
        operation = random.choices(['read', 'write'], weights=[0.7, 0.3])[0]
        
        start_time = time.time()
        
        try:
            if operation == 'read':
                doc_id = random.choice(DOCUMENT_IDS)
                response = requests.get(f"{API_URL}/documents/{doc_id}", timeout=5)
            else:
                doc_id = random.choice(DOCUMENT_IDS)
                data = {
                    'title': f'Load Test {user_id}-{i}',
                    'content': f'Content from user {user_id}'
                }
                response = requests.put(f"{API_URL}/documents/{doc_id}", json=data, timeout=5)
            
            response_time = (time.time() - start_time) * 1000  # ms
            
            if response.status_code in [200, 201]:
                metrics.add_response_time(response_time)
                metrics.increment_success()
            else:
                metrics.increment_error()
                
        except requests.exceptions.Timeout:
            metrics.increment_timeout()
        except Exception:
            metrics.increment_error()
        
        time.sleep(random.uniform(0.01, 0.05))

def run_load_level(num_users):
    """Executa um nível de carga"""
    metrics = PerformanceMetrics()
    
    print_info(f"Testando com {num_users} usuários...")
    
    start_time = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_users) as executor:
        futures = [executor.submit(simulate_user_load, i, metrics) for i in range(num_users)]
        concurrent.futures.wait(futures)
    
    duration = time.time() - start_time
    stats = metrics.get_stats()
    
    throughput = stats['total'] / duration if duration > 0 else 0
    
    return {
        'num_users': num_users,
        'duration': duration,
        'throughput': throughput,
        **stats
    }

def display_level_results(results):
    """Exibe resultados de um nível"""
    print(f"\n  {Colors.BOLD}Resultados:{Colors.END}")
    print(f"    Usuários: {results['num_users']}")
    print(f"    Duração: {results['duration']:.2f}s")
    print(f"    Throughput: {results['throughput']:.2f} req/s")
    print(f"    Taxa de sucesso: {results['success_rate']:.1f}%")
    print(f"    Tempo médio: {results['avg_response_time']:.0f}ms")
    print(f"    P50: {results['p50']:.0f}ms | P95: {results['p95']:.0f}ms | P99: {results['p99']:.0f}ms")
    print(f"    Máximo: {results['max_response_time']:.0f}ms")
    print(f"    Erros: {results['errors']} | Timeouts: {results['timeouts']}")

def analyze_degradation(all_results):
    """Analisa degradação de performance"""
    print_header("ANÁLISE DE DEGRADAÇÃO")
    
    baseline = all_results[0]
    
    print(f"{Colors.BOLD}Baseline (menor carga):{Colors.END}")
    print(f"  Usuários: {baseline['num_users']}")
    print(f"  Taxa de sucesso: {baseline['success_rate']:.1f}%")
    print(f"  Tempo médio: {baseline['avg_response_time']:.0f}ms")
    print(f"  Throughput: {baseline['throughput']:.2f} req/s")
    
    print(f"\n{Colors.BOLD}Degradação por nível:{Colors.END}\n")
    
    breaking_point = None
    performance_degradation = []
    
    for i, result in enumerate(all_results):
        if i == 0:
            continue
        
        # Calcular degradação
        response_time_increase = ((result['avg_response_time'] - baseline['avg_response_time']) 
                                  / baseline['avg_response_time'] * 100) if baseline['avg_response_time'] > 0 else 0
        
        throughput_change = ((result['throughput'] - baseline['throughput']) 
                            / baseline['throughput'] * 100) if baseline['throughput'] > 0 else 0
        
        success_rate_drop = baseline['success_rate'] - result['success_rate']
        
        print(f"  {Colors.CYAN}Nível {i+1}: {result['num_users']} usuários{Colors.END}")
        print(f"    Tempo de resposta: +{response_time_increase:.1f}%")
        print(f"    Throughput: {throughput_change:+.1f}%")
        print(f"    Taxa de sucesso: {result['success_rate']:.1f}% ({success_rate_drop:+.1f}%)")
        
        # Detectar ponto de quebra
        if result['success_rate'] < 80 and breaking_point is None:
            breaking_point = result['num_users']
            print_error(f"    ⚠️  PONTO DE QUEBRA DETECTADO!")
        
        if response_time_increase > 100:
            print_warning(f"    ⚠️  Degradação significativa de performance!")
        
        performance_degradation.append({
            'users': result['num_users'],
            'response_time_increase': response_time_increase,
            'throughput_change': throughput_change,
            'success_rate': result['success_rate']
        })
        
        print()
    
    return breaking_point, performance_degradation

def find_optimal_capacity(all_results):
    """Identifica capacidade ótima do sistema"""
    print_header("CAPACIDADE ÓTIMA DO SISTEMA")
    
    # Critérios para capacidade ótima:
    # 1. Taxa de sucesso >= 95%
    # 2. P95 < 500ms
    # 3. Sem timeouts significativos (<5%)
    
    optimal_level = None
    max_capacity = None
    
    for result in all_results:
        timeout_rate = (result['timeouts'] / result['total'] * 100) if result['total'] > 0 else 0
        
        meets_criteria = (
            result['success_rate'] >= 95 and
            result['p95'] < 500 and
            timeout_rate < 5
        )
        
        if meets_criteria:
            optimal_level = result
        
        if result['success_rate'] >= 50:  # Ainda funciona minimamente
            max_capacity = result
    
    if optimal_level:
        print_success(f"Capacidade Ótima Encontrada:")
        print(f"  Usuários simultâneos: {optimal_level['num_users']}")
        print(f"  Throughput: {optimal_level['throughput']:.2f} req/s")
        print(f"  Taxa de sucesso: {optimal_level['success_rate']:.1f}%")
        print(f"  P95: {optimal_level['p95']:.0f}ms")
        print(f"  Recomendação: Operar com até {int(optimal_level['num_users'] * 0.8)} usuários para margem de segurança")
    else:
        print_warning("Capacidade ótima não identificada - sistema está sobrecarregado em todos os níveis")
    
    if max_capacity:
        print(f"\n{Colors.BOLD}Capacidade Máxima (degradada):{Colors.END}")
        print(f"  Usuários simultâneos: {max_capacity['num_users']}")
        print(f"  Taxa de sucesso: {max_capacity['success_rate']:.1f}%")
        print_warning("  ⚠️  Performance já está comprometida neste nível")
    
    return optimal_level, max_capacity

def generate_recommendations(breaking_point, optimal_level, all_results):
    """Gera recomendações baseadas nos testes"""
    print_header("RECOMENDAÇÕES")
    
    print(f"{Colors.BOLD}1. Limites Operacionais:{Colors.END}")
    
    if optimal_level:
        safe_capacity = int(optimal_level['num_users'] * 0.8)
        print(f"  • Operar com até {safe_capacity} usuários simultâneos")
        print(f"  • Configurar alertas a partir de {int(safe_capacity * 0.9)} usuários")
    else:
        print(f"  • Sistema não suporta carga adequadamente")
        print(f"  • Necessário escalar recursos imediatamente")
    
    print(f"\n{Colors.BOLD}2. Escalabilidade:{Colors.END}")
    
    if breaking_point:
        print(f"  • Ponto de quebra em {breaking_point} usuários")
        print(f"  • Implementar auto-scaling antes de atingir {int(breaking_point * 0.7)} usuários")
    else:
        print(f"  • Sistema é resiliente aos níveis testados")
        print(f"  • Considerar testes com cargas maiores")
    
    # Análise de tempo de resposta
    last_result = all_results[-1]
    
    print(f"\n{Colors.BOLD}3. Performance:{Colors.END}")
    
    if last_result['avg_response_time'] > 500:
        print(f"  • Tempo de resposta muito alto: {last_result['avg_response_time']:.0f}ms")
        print(f"  • Implementar cache para reduzir latência")
        print(f"  • Otimizar queries do banco de dados")
    elif last_result['avg_response_time'] > 200:
        print(f"  • Tempo de resposta aceitável: {last_result['avg_response_time']:.0f}ms")
        print(f"  • Considerar otimizações se houver crescimento")
    else:
        print(f"  • Excelente tempo de resposta: {last_result['avg_response_time']:.0f}ms")
    
    print(f"\n{Colors.BOLD}4. Resiliência:{Colors.END}")
    
    timeout_rate = (last_result['timeouts'] / last_result['total'] * 100) if last_result['total'] > 0 else 0
    
    if timeout_rate > 10:
        print(f"  • Taxa de timeout alta: {timeout_rate:.1f}%")
        print(f"  • Implementar circuit breaker")
        print(f"  • Configurar rate limiting")
    elif timeout_rate > 5:
        print(f"  • Taxa de timeout moderada: {timeout_rate:.1f}%")
        print(f"  • Monitorar tendência de crescimento")
    else:
        print(f"  • Taxa de timeout baixa: {timeout_rate:.1f}%")
        print(f"  • Sistema resiliente")

def run_simulation_3():
    """Executa a Simulação 3 completa"""
    print_header("SIMULAÇÃO 3: LIMITES DO SISTEMA")
    print(f"{Colors.BOLD}Objetivo:{Colors.END} Identificar capacidade máxima e limites operacionais")
    print(f"{Colors.BOLD}Estratégia:{Colors.END} Carga PROGRESSIVA até encontrar ponto de quebra")
    print(f"{Colors.BOLD}Range:{Colors.END} {INITIAL_USERS} a {MAX_USERS} usuários (incremento de {USER_INCREMENT})")
    print(f"{Colors.BOLD}Requisições:{Colors.END} {REQUESTS_PER_USER} por usuário em cada nível\n")
    
    # Verificar se API está disponível
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code != 200:
            print_error("API não está disponível. Abortando.")
            return
        print_success("API disponível. Iniciando testes progressivos...\n")
    except:
        print_error("Não foi possível conectar à API. Abortando.")
        return
    
    all_results = []
    current_users = INITIAL_USERS
    
    # Executar testes progressivos
    print_header("EXECUÇÃO DOS TESTES PROGRESSIVOS")
    
    level = 1
    while current_users <= MAX_USERS:
        print(f"\n{Colors.BOLD}{'─' * 70}{Colors.END}")
        print(f"{Colors.BOLD}NÍVEL {level}: {current_users} usuários simultâneos{Colors.END}")
        print(f"{Colors.BOLD}{'─' * 70}{Colors.END}")
        
        results = run_load_level(current_users)
        all_results.append(results)
        
        display_level_results(results)
        
        # Verificar se deve continuar
        if results['success_rate'] < 50:
            print_error("\n⚠️  Taxa de sucesso muito baixa. Sistema em falha crítica!")
            print_error("Interrompendo testes progressivos.")
            break
        
        if results['success_rate'] < 80:
            print_warning("\n⚠️  Sistema apresentando degradação significativa.")
        
        current_users += USER_INCREMENT
        level += 1
        
        # Pausa entre níveis
        if current_users <= MAX_USERS:
            print_info(f"\nAguardando {2}s antes do próximo nível...")
            time.sleep(2)
    
    # Análises
    breaking_point, degradation = analyze_degradation(all_results)
    optimal_level, max_capacity = find_optimal_capacity(all_results)
    
    # Gerar gráfico de resumo
    print_header("RESUMO VISUAL DA PERFORMANCE")
    
    print(f"\n{Colors.BOLD}Evolução da Taxa de Sucesso:{Colors.END}\n")
    for result in all_results:
        bar_length = int(result['success_rate'] / 2)  # Escala para 50 chars
        bar = '█' * bar_length
        
        if result['success_rate'] >= 95:
            color = Colors.GREEN
        elif result['success_rate'] >= 80:
            color = Colors.YELLOW
        else:
            color = Colors.RED
        
        print(f"  {result['num_users']:3d} users: {color}{bar}{Colors.END} {result['success_rate']:.1f}%")
    
    print(f"\n{Colors.BOLD}Evolução do Tempo de Resposta (P95):{Colors.END}\n")
    max_p95 = max(r['p95'] for r in all_results)
    for result in all_results:
        bar_length = int((result['p95'] / max_p95) * 50) if max_p95 > 0 else 0
        bar = '█' * bar_length
        
        if result['p95'] < 200:
            color = Colors.GREEN
        elif result['p95'] < 500:
            color = Colors.YELLOW
        else:
            color = Colors.RED
        
        print(f"  {result['num_users']:3d} users: {color}{bar}{Colors.END} {result['p95']:.0f}ms")
    
    # Recomendações
    generate_recommendations(breaking_point, optimal_level, all_results)
    
    # Sumário Final
    print_header("SUMÁRIO FINAL")
    
    print(f"{Colors.BOLD}Resultados Chave:{Colors.END}")
    
    if optimal_level:
        print_success(f"✓ Capacidade ótima: {optimal_level['num_users']} usuários")
    else:
        print_error("✗ Capacidade ótima não identificada")
    
    if breaking_point:
        print_warning(f"⚠ Ponto de quebra: {breaking_point} usuários")
    else:
        print_success(f"✓ Sem ponto de quebra até {all_results[-1]['num_users']} usuários")
    
    best_throughput = max(r['throughput'] for r in all_results)
    print_info(f"ℹ Throughput máximo: {best_throughput:.2f} req/s")
    
    print_header("SIMULAÇÃO 3 CONCLUÍDA")

if __name__ == "__main__":
    run_simulation_3()