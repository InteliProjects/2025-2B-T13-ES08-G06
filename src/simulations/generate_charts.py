"""
Script para gerar gráficos PNG a partir dos CSVs de métricas
Visualizações de DISPONIBILIDADE para análise visual
"""

import csv
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from pathlib import Path

# Configuração de estilo
plt.style.use('seaborn-v0_8-darkgrid')

# Caminhos
BASE_DIR = Path(__file__).parent.parent.parent
CSV_DIR = BASE_DIR / "documentos" / "testes_nfunc" / "evidencias" / "csv"
CHARTS_DIR = BASE_DIR / "documentos" / "testes_nfunc" / "evidencias" / "graficos"


def load_csv_data(csv_path):
    """Carrega dados do CSV"""
    data = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)
    return data


def chart_simulation_3_availability():
    """Gráfico: Taxa de Sucesso vs Carga (Simulação 3)"""
    csv_path = CSV_DIR / "simulation-3-progressive-load.csv"
    if not csv_path.exists():
        print(f"⚠ CSV não encontrado: {csv_path}")
        return

    data = load_csv_data(csv_path)

    users = [int(row['users']) for row in data]
    success_rates = [float(row['success_rate_pct']) for row in data]

    fig, ax = plt.subplots(figsize=(14, 7))

    # Linha de taxa de sucesso
    ax.plot(users, success_rates, marker='o', linewidth=2, markersize=6, color='#2ecc71', label='Taxa de Sucesso')

    # Linha de referência SLO (95%)
    ax.axhline(y=95, color='#e74c3c', linestyle='--', linewidth=2, label='SLO Mínimo (95%)')

    # Linha de referência Ideal (99.9%)
    ax.axhline(y=99.9, color='#3498db', linestyle='--', linewidth=1.5, alpha=0.7, label='SLO Ideal (99.9%)')

    ax.set_xlabel('Usuários Simultâneos', fontsize=12, fontweight='bold')
    ax.set_ylabel('Taxa de Sucesso (%)', fontsize=12, fontweight='bold')
    ax.set_title('Simulação 3: Taxa de Sucesso vs Carga Progressiva\nIndicador de DISPONIBILIDADE', fontsize=14, fontweight='bold', pad=20)

    ax.set_xlim(0, max(users) + 10)
    ax.set_ylim(90, 101)

    ax.legend(loc='lower left', fontsize=10)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    output_path = CHARTS_DIR / "simulation-3-availability.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"✓ Gráfico gerado: {output_path.name}")


def chart_simulation_3_latency():
    """Gráfico: Latência (P95, P99) vs Carga (Simulação 3)"""
    csv_path = CSV_DIR / "simulation-3-progressive-load.csv"
    if not csv_path.exists():
        print(f"⚠ CSV não encontrado: {csv_path}")
        return

    data = load_csv_data(csv_path)

    users = [int(row['users']) for row in data]
    p50 = [int(row['p50_latency_ms']) for row in data]
    p95 = [int(row['p95_latency_ms']) for row in data]
    p99 = [int(row['p99_latency_ms']) for row in data]

    fig, ax = plt.subplots(figsize=(14, 7))

    # Linhas de percentis
    ax.plot(users, p50, marker='o', linewidth=2, markersize=5, color='#2ecc71', label='P50 (Mediana)', alpha=0.7)
    ax.plot(users, p95, marker='s', linewidth=2, markersize=5, color='#f39c12', label='P95')
    ax.plot(users, p99, marker='^', linewidth=2, markersize=5, color='#e74c3c', label='P99')

    # Linha de referência SLO (300ms)
    ax.axhline(y=300, color='#95a5a6', linestyle='--', linewidth=2, label='SLO Latência (300ms)')

    ax.set_xlabel('Usuários Simultâneos', fontsize=12, fontweight='bold')
    ax.set_ylabel('Latência (ms)', fontsize=12, fontweight='bold')
    ax.set_title('Simulação 3: Latência vs Carga Progressiva\nIndicador de DISPONIBILIDADE (Timeout Percebido)', fontsize=14, fontweight='bold', pad=20)

    ax.set_xlim(0, max(users) + 10)

    ax.legend(loc='upper left', fontsize=10)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    output_path = CHARTS_DIR / "simulation-3-latency.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"✓ Gráfico gerado: {output_path.name}")


def chart_simulation_3_throughput():
    """Gráfico: Throughput vs Carga (Simulação 3)"""
    csv_path = CSV_DIR / "simulation-3-progressive-load.csv"
    if not csv_path.exists():
        print(f"⚠ CSV não encontrado: {csv_path}")
        return

    data = load_csv_data(csv_path)

    users = [int(row['users']) for row in data]
    throughput = [float(row['throughput_req_s']) for row in data]

    fig, ax = plt.subplots(figsize=(14, 7))

    # Barra de throughput
    colors = ['#2ecc71' if t >= 200 else '#f39c12' for t in throughput]
    ax.bar(users, throughput, width=8, color=colors, alpha=0.7, edgecolor='black', linewidth=0.5)

    # Linha de referência SLO (200 req/s)
    ax.axhline(y=200, color='#e74c3c', linestyle='--', linewidth=2, label='SLO Mínimo (200 req/s)')

    ax.set_xlabel('Usuários Simultâneos', fontsize=12, fontweight='bold')
    ax.set_ylabel('Throughput (req/s)', fontsize=12, fontweight='bold')
    ax.set_title('Simulação 3: Throughput vs Carga Progressiva\nIndicador de DISPONIBILIDADE (Capacidade de Processar)', fontsize=14, fontweight='bold', pad=20)

    ax.set_xlim(0, max(users) + 15)

    # Legenda customizada
    green_patch = mpatches.Patch(color='#2ecc71', alpha=0.7, label='Acima do SLO (≥200 req/s)')
    orange_patch = mpatches.Patch(color='#f39c12', alpha=0.7, label='Abaixo do SLO (<200 req/s)')
    ax.legend(handles=[green_patch, orange_patch], loc='upper left', fontsize=10)

    ax.grid(True, alpha=0.3, axis='y')

    plt.tight_layout()
    output_path = CHARTS_DIR / "simulation-3-throughput.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"✓ Gráfico gerado: {output_path.name}")


def chart_summary_all_simulations():
    """Gráfico: Resumo de Todas as Simulações"""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 6))

    # Simulação 1: Táticas de Resiliência
    tactics = ['Health\nCheck', 'Heartbeat', 'Checkpoint', 'Rollback', 'Restoration']
    results = [100, 100, 100, 100, 100]  # 5/5 passaram

    ax1.bar(tactics, results, color='#2ecc71', alpha=0.7, edgecolor='black', linewidth=1)
    ax1.axhline(y=100, color='#3498db', linestyle='--', linewidth=1.5, alpha=0.7, label='Meta (100%)')
    ax1.set_ylabel('Taxa de Sucesso (%)', fontsize=11, fontweight='bold')
    ax1.set_title('Simulação 1:\nTáticas de Resiliência', fontsize=12, fontweight='bold')
    ax1.set_ylim(0, 110)
    ax1.grid(True, alpha=0.3, axis='y')

    # Simulação 2: Cenários de Exceção
    scenarios = ['Normal', 'Burst', 'Concurrent', 'Massive\nCreate', 'Checkpoints']
    results_2 = [100, 100, 100, 100, 100]  # Todos 100%

    ax2.bar(scenarios, results_2, color='#3498db', alpha=0.7, edgecolor='black', linewidth=1)
    ax2.axhline(y=95, color='#e74c3c', linestyle='--', linewidth=1.5, alpha=0.7, label='SLO (95%)')
    ax2.set_ylabel('Taxa de Sucesso (%)', fontsize=11, fontweight='bold')
    ax2.set_title('Simulação 2:\nCenários de Exceção', fontsize=12, fontweight='bold')
    ax2.set_ylim(0, 110)
    ax2.grid(True, alpha=0.3, axis='y')

    # Simulação 3: Capacidade Máxima
    key_loads = ['10\nusers', '50\nusers', '100\nusers', '150\nusers', '200\nusers']
    success_rates = [100, 100, 100, 100, 100]  # Todos 100%

    ax3.bar(key_loads, success_rates, color='#f39c12', alpha=0.7, edgecolor='black', linewidth=1)
    ax3.axhline(y=99.9, color='#3498db', linestyle='--', linewidth=1.5, alpha=0.7, label='SLO (99.9%)')
    ax3.axhline(y=95, color='#e74c3c', linestyle='--', linewidth=1.5, alpha=0.7, label='Mínimo (95%)')
    ax3.set_ylabel('Taxa de Sucesso (%)', fontsize=11, fontweight='bold')
    ax3.set_title('Simulação 3:\nCargas Progressivas', fontsize=12, fontweight='bold')
    ax3.set_ylim(0, 110)
    ax3.grid(True, alpha=0.3, axis='y')

    fig.suptitle('Resumo: Testes de DISPONIBILIDADE - Sprint 3\nTodas as Simulações Alcançaram 100% de Taxa de Sucesso',
                 fontsize=14, fontweight='bold', y=1.02)

    plt.tight_layout()
    output_path = CHARTS_DIR / "summary-all-simulations.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"✓ Gráfico gerado: {output_path.name}")


def main():
    print("=" * 70)
    print("GERAÇÃO DE GRÁFICOS DE DISPONIBILIDADE")
    print("=" * 70)
    print()

    # Criar diretório de gráficos se não existir
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    # Gerar gráficos da Simulação 3
    print("Gerando gráficos da Simulação 3...")
    chart_simulation_3_availability()
    chart_simulation_3_latency()
    chart_simulation_3_throughput()

    # Gerar resumo geral
    print("\nGerando resumo de todas as simulações...")
    chart_summary_all_simulations()

    print("\n" + "=" * 70)
    print("GERAÇÃO DE GRÁFICOS CONCLUÍDA")
    print("=" * 70)
    print(f"\nGráficos salvos em: {CHARTS_DIR}")


if __name__ == "__main__":
    main()
