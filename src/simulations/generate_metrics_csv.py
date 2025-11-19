"""
Script para gerar CSVs de métricas a partir dos logs das simulações
Extrai métricas de DISPONIBILIDADE para análise quantitativa
"""

import re
import csv
import os
from pathlib import Path

# Caminhos
BASE_DIR = Path(__file__).parent.parent.parent
LOGS_DIR = BASE_DIR / "documentos" / "testes_nfunc" / "evidencias" / "logs"
CSV_DIR = BASE_DIR / "documentos" / "testes_nfunc" / "evidencias" / "csv"


def parse_simulation_1(log_path):
    """Extrai métricas da Simulação 1 (Táticas de Resiliência)"""
    with open(log_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extrair score e taxa de sucesso
    score_match = re.search(r'Score Final:\s+(\d+)/(\d+)', content)
    success_match = re.search(r'Taxa de Sucesso:\s+([\d.]+)%', content)

    if score_match and success_match:
        score = int(score_match.group(1))
        total = int(score_match.group(2))
        success_rate = float(success_match.group(1))

        return [{
            'simulation': 'Simulação 1 - Táticas de Resiliência',
            'metric': 'Taxa de Sucesso das Táticas',
            'value': success_rate,
            'unit': '%',
            'target': '100',
            'status': 'PASSOU' if success_rate == 100 else 'FALHOU',
            'details': f'{score}/{total} táticas funcionando'
        }]

    return []


def parse_simulation_2(log_path):
    """Extrai métricas da Simulação 2 (Cenários de Exceção)"""
    with open(log_path, 'r', encoding='utf-8') as f:
        content = f.read()

    metrics = []

    # Padrão para extrair métricas de cada cenário
    scenario_pattern = r'Cenário: (\w+).*?Total de requisições: (\d+).*?Sucessos: (\d+) \(([\d.]+)%\).*?Erros HTTP: (\d+).*?Timeouts: (\d+)'

    for match in re.finditer(scenario_pattern, content, re.DOTALL):
        scenario = match.group(1)
        total_req = int(match.group(2))
        successes = int(match.group(3))
        success_rate = float(match.group(4))
        errors = int(match.group(5))
        timeouts = int(match.group(6))

        metrics.append({
            'simulation': f'Simulação 2 - Cenário {scenario}',
            'metric': 'Taxa de Sucesso',
            'value': success_rate,
            'unit': '%',
            'target': '95',
            'status': 'PASSOU' if success_rate >= 95 else 'FALHOU',
            'details': f'{successes}/{total_req} requisições'
        })

        metrics.append({
            'simulation': f'Simulação 2 - Cenário {scenario}',
            'metric': 'Total de Requisições',
            'value': total_req,
            'unit': 'req',
            'target': '-',
            'status': 'INFO',
            'details': f'Erros: {errors}, Timeouts: {timeouts}'
        })

    return metrics


def parse_simulation_3(log_path):
    """Extrai métricas da Simulação 3 (Limites do Sistema)"""
    with open(log_path, 'r', encoding='utf-8') as f:
        content = f.read()

    metrics = []

    # Padrão para extrair resultados por nível
    level_pattern = r'Usuários: (\d+).*?Duração: ([\d.]+)s.*?Throughput: ([\d.]+) req/s.*?Taxa de sucesso: ([\d.]+)%.*?Tempo médio: (\d+)ms.*?P50: (\d+)ms \| P95: (\d+)ms \| P99: (\d+)ms'

    for match in re.finditer(level_pattern, content, re.DOTALL):
        users = int(match.group(1))
        duration = float(match.group(2))
        throughput = float(match.group(3))
        success_rate = float(match.group(4))
        avg_time = int(match.group(5))
        p50 = int(match.group(6))
        p95 = int(match.group(7))
        p99 = int(match.group(8))

        metrics.append({
            'users': users,
            'duration_s': duration,
            'throughput_req_s': throughput,
            'success_rate_pct': success_rate,
            'avg_latency_ms': avg_time,
            'p50_latency_ms': p50,
            'p95_latency_ms': p95,
            'p99_latency_ms': p99,
            'status': 'DISPONÍVEL' if success_rate >= 95 else 'INDISPONÍVEL'
        })

    return metrics


def main():
    print("=" * 70)
    print("GERAÇÃO DE CSVs DE MÉTRICAS DE DISPONIBILIDADE")
    print("=" * 70)
    print()

    # Criar diretório de CSVs se não existir
    CSV_DIR.mkdir(parents=True, exist_ok=True)

    # Simulação 1
    print("Processando Simulação 1...")
    sim1_log = LOGS_DIR / "simulation-1.log"
    if sim1_log.exists():
        metrics_1 = parse_simulation_1(sim1_log)
        csv_1 = CSV_DIR / "simulation-1-tactics.csv"

        with open(csv_1, 'w', newline='', encoding='utf-8') as f:
            if metrics_1:
                writer = csv.DictWriter(f, fieldnames=metrics_1[0].keys())
                writer.writeheader()
                writer.writerows(metrics_1)

        print(f"✓ CSV gerado: {csv_1.name}")
    else:
        print(f"⚠ Log não encontrado: {sim1_log}")

    # Simulação 2
    print("\nProcessando Simulação 2...")
    sim2_log = LOGS_DIR / "simulation-2.log"
    if sim2_log.exists():
        metrics_2 = parse_simulation_2(sim2_log)
        csv_2 = CSV_DIR / "simulation-2-scenarios.csv"

        with open(csv_2, 'w', newline='', encoding='utf-8') as f:
            if metrics_2:
                writer = csv.DictWriter(f, fieldnames=metrics_2[0].keys())
                writer.writeheader()
                writer.writerows(metrics_2)

        print(f"✓ CSV gerado: {csv_2.name}")
    else:
        print(f"⚠ Log não encontrado: {sim2_log}")

    # Simulação 3
    print("\nProcessando Simulação 3...")
    sim3_log = LOGS_DIR / "simulation-3.log"
    if sim3_log.exists():
        metrics_3 = parse_simulation_3(sim3_log)
        csv_3 = CSV_DIR / "simulation-3-progressive-load.csv"

        with open(csv_3, 'w', newline='', encoding='utf-8') as f:
            if metrics_3:
                writer = csv.DictWriter(f, fieldnames=metrics_3[0].keys())
                writer.writeheader()
                writer.writerows(metrics_3)

        print(f"✓ CSV gerado: {csv_3.name}")
        print(f"  → {len(metrics_3)} níveis de carga registrados")
    else:
        print(f"⚠ Log não encontrado: {sim3_log}")

    print("\n" + "=" * 70)
    print("GERAÇÃO DE CSVs CONCLUÍDA")
    print("=" * 70)


if __name__ == "__main__":
    main()
