# Testes Automatizados Não Funcionais - Guia de Reprodutibilidade

Este documento contém todas as informações necessárias para **reproduzir completamente** os testes automatizados não funcionais de **DISPONIBILIDADE** realizados na Sprint 3.

**RNF Testado:** DISPONIBILIDADE (SLO 99,9%)
**Conforme orientação do avaliador**, os testes automatizados focam especificamente em **um único RNF por sprint**.

---

## Pré-requisitos

### Software Necessário
- **Docker:** 20.10+ ([Instalar Docker](https://docs.docker.com/get-docker/))
- **Docker Compose:** 2.0+ (geralmente incluído no Docker Desktop)
- **Python:** 3.9+ (para rodar os scripts de simulação)
- **pip:** Gerenciador de pacotes Python

### Verificar Instalação
```bash
docker --version
docker compose version
python3 --version
pip3 --version
```

### Sistema Operacional
- ✅ **Linux** (Ubuntu, Debian, etc.)
- ✅ **macOS**
- ✅ **Windows** (via WSL2 ou Docker Desktop)

---

## Estrutura do Projeto

```
src/simulations/
├── app.py                   # API mockada Flask + PostgreSQL
├── docker-compose.yml       # Infraestrutura (API + DB) - Portas: 5433 (DB), 5001 (API)
├── Dockerfile              # Container da API
├── requirements.txt        # Dependências Python
├── simulation-1.py         # Simulação 1: Táticas de Resiliência
├── simulation-2.py         # Simulação 2: Cenários de Exceção
├── simulation-3.py         # Simulação 3: Limites (Carga Progressiva 10-200 usuários)
├── generate_metrics_csv.py # Gerar CSVs de métricas a partir dos logs
└── generate_charts.py      # Gerar gráficos PNG a partir dos CSVs

documentos/testes_nfunc/
├── README.md               # Este arquivo (guia de reprodutibilidade)
├── 01_mapa_testes.md       # Mapa completo de testes (RNF → Teste → Evidência)
├── 03_avaliacao_resultados.md   # Análise de conformidade com SLOs
├── 04_avaliacao_riscos.md       # Avaliação de riscos pós-testes
└── evidencias/             # Evidências geradas pelos testes
    ├── VALIDACAO.md        # Validação de consistência das evidências
    ├── simulation-1.log    # Log da Simulação 1
    ├── simulation-2.log    # Log da Simulação 2
    ├── simulation-3.log    # Log da Simulação 3
    ├── csv/                # Métricas estruturadas
    │   ├── simulation-1-tactics.csv
    │   ├── simulation-2-scenarios.csv
    │   └── simulation-3-progressive-load.csv
    └── graficos/           # Visualizações PNG
        ├── simulation-3-availability.png
        ├── simulation-3-latency.png
        ├── simulation-3-throughput.png
        └── summary-all-simulations.png
```

---

## Guia Rápido: Executar TODOS os Testes

### Passo 1: Navegar para o diretório de simulações
```bash
cd src/simulations
```

### Passo 2: Iniciar a infraestrutura (API + PostgreSQL)
```bash
docker compose up -d --build
```

**O que acontece:**
- Container `db` (PostgreSQL 15) sobe e inicializa o banco
- Container `api` (Flask) sobe, conecta-se ao banco e popula 10 documentos de exemplo
- Health check do PostgreSQL garante que o banco está pronto antes da API iniciar

**Aguardar:** ~10-15 segundos para health checks

### Passo 3: Verificar se a API está respondendo
```bash
curl http://localhost:5001/health
```

**Resposta esperada:**
```json
{
  "status": "healthy",
  "timestamp": "2025-11-19T..."
}
```

**Nota:** A API roda na porta **5001** (não 5000) para evitar conflitos.

### Passo 4: Executar as simulações
```bash
# Simulação 1: Disponibilidade (Health, Heartbeat, Checkpoint, Rollback)
python3 simulation-1.py

# Simulação 2: Exceções (Burst, Concorrência, Criação Massiva)
python3 simulation-2.py

# Simulação 3: Limites (Carga Progressiva)
python3 simulation-3.py
```

### Passo 5: Ver os resultados
Os resultados são impressos no terminal (stdout).

Para salvar em arquivos (logs):
```bash
python3 simulation-1.py > ../../documentos/testes_nfunc/evidencias/simulation-1.log
python3 simulation-2.py > ../../documentos/testes_nfunc/evidencias/simulation-2.log
python3 simulation-3.py > ../../documentos/testes_nfunc/evidencias/simulation-3.log
```

### Passo 5b: Gerar CSVs de métricas (opcional)
```bash
python3 generate_metrics_csv.py
```

**O que é gerado:**
- `evidencias/csv/simulation-1-tactics.csv` (métricas das táticas de resiliência)
- `evidencias/csv/simulation-2-scenarios.csv` (métricas dos cenários de exceção)
- `evidencias/csv/simulation-3-progressive-load.csv` (métricas de carga progressiva)

### Passo 5c: Gerar gráficos PNG (opcional)
```bash
python3 generate_charts.py
```

**O que é gerado:**
- `evidencias/graficos/simulation-3-availability.png` (taxa de sucesso vs carga)
- `evidencias/graficos/simulation-3-latency.png` (latência P50/P95/P99 vs carga)
- `evidencias/graficos/simulation-3-throughput.png` (throughput vs carga)
- `evidencias/graficos/summary-all-simulations.png` (resumo de todas as simulações)

### Passo 6: Parar a infraestrutura
```bash
docker compose down
```

**Para limpar volumes (reset completo do banco):**
```bash
docker compose down -v
```

---

## Executar Testes Individualmente

### Simulação 1: Disponibilidade (Táticas de Resiliência)

**Objetivo:** Validar Health Check, Heartbeat, Checkpoint e Rollback

```bash
cd src/simulations
docker compose up -d --build
sleep 10
python3 simulation-1.py
```

**Tempo de execução:** ~5-10 segundos

**Resultados esperados:**
- ✅ Health: Status `healthy`
- ✅ Heartbeat: Status `alive`, database `connected`
- ✅ Checkpoint: Criado com sucesso
- ✅ Rollback: 100% de restauração
- ✅ Taxa de sucesso geral: 100%

---

### Simulação 2: Cenários de Exceção

**Objetivo:** Validar robustez sob condições adversas

```bash
cd src/simulations
docker compose up -d --build
sleep 10
python3 simulation-2.py
```

**Tempo de execução:** ~30-40 segundos

**Resultados esperados:**
- Total de requisições: 5.750
- Taxa de sucesso: 100%
- Erros/Timeouts/Exceções: 0

**Cenários testados:**
1. Carga Normal (baseline)
2. Burst Traffic (100 usuários simultâneos)
3. Escritas Concorrentes
4. Criação Massiva de Documentos
5. Checkpoints Rápidos Sucessivos

---

### Simulação 3: Limites de Utilização

**Objetivo:** Identificar capacidade ótima e ponto de quebra

```bash
cd src/simulations
docker compose up -d --build
sleep 10
python3 simulation-3.py
```

**Tempo de execução:** ~2-3 minutos

**Resultados esperados (Dados Reais):**
- **Taxa de sucesso:** 100% em todos os níveis (10-200 usuários)
- **Nenhum ponto de quebra identificado** até 200 usuários
- **Throughput máximo:** 1.006 req/s @ 100 usuários
- **Latência P95:** 77ms @ 100 usuários (dentro do SLO de 300ms)
- **Degradação de latência P99:** 22ms (10 users) → 1.121ms (200 users) = 50x
  - **Importante:** Degradação de latência NÃO compromete disponibilidade (100% sucesso mantido)

**Níveis testados:** 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200 usuários

---

## Troubleshooting

### Problema: "Cannot connect to the Docker daemon"
**Causa:** Docker não está rodando.
**Solução:**
```bash
# macOS/Windows: Abrir Docker Desktop
# Linux:
sudo systemctl start docker
```

### Problema: "Port 5001 is already in use" ou "Port 5433 is already in use"
**Causa:** Outro serviço está usando as portas configuradas.
**Solução:**
```bash
# Ver processos nas portas
lsof -i :5001  # API (macOS/Linux)
lsof -i :5433  # PostgreSQL (macOS/Linux)

# Parar os serviços conflitantes ou mudar as portas no docker-compose.yml
# Editar docker-compose.yml:
# api:
#   ports:
#     - "5002:5000"  # Usar porta 5002 no host
# db:
#   ports:
#     - "5434:5432"  # Usar porta 5434 no host

# Atualizar simulation-*.py para usar a nova porta da API
```

### Problema: "Connection refused" ao executar simulações
**Causa:** API ainda não está pronta.
**Solução:**
```bash
# Aguardar mais tempo (health checks podem demorar)
sleep 15

# Verificar logs
docker compose logs api

# Verificar se a API está respondendo
curl http://localhost:5001/health
```

### Problema: "ModuleNotFoundError: No module named 'requests'"
**Causa:** Dependências Python não instaladas no host.
**Solução:**
```bash
# As simulações rodam fora do container, então precisam das dependências instaladas
pip3 install requests
```

### Problema: Simulação 3 muito lenta
**Causa:** Hardware limitado (CPU/memória).
**Solução:**
```bash
# Reduzir o número de níveis testados
# Editar simulation-3.py:
# Mudar de range(10, 101, 10) para range(10, 51, 10)
```

---

## Interpretação dos Resultados

### Simulação 1: Taxa de Sucesso
- **100%:** Todas as táticas (Health, Heartbeat, Checkpoint, Rollback) funcionam perfeitamente
- **< 100%:** Alguma tática falhou, investigar logs

### Simulação 2: Taxa de Sucesso por Cenário
- **100%:** Sistema robusto sob condições adversas
- **95-99%:** Aceitável, mas pode indicar problemas de concorrência
- **< 95%:** Sistema não atende ao SLO de disponibilidade

### Simulação 3: Métricas de Performance
- **P95 latência:**
  - ✅ **< 300ms:** Dentro do SLO
  - ⚠️ **300-500ms:** Aceitável, mas próximo do limite
  - ❌ **> 500ms:** Fora do SLO, investigar bottlenecks

- **Throughput:**
  - ✅ **≥ 200 req/s:** Dentro do SLO
  - ⚠️ **100-200 req/s:** Abaixo da meta
  - ❌ **< 100 req/s:** Insuficiente

- **Taxa de Sucesso:**
  - ✅ **100%:** Sistema estável
  - ⚠️ **95-99%:** Aceitável
  - ❌ **< 95%:** Ponto de quebra identificado

---

## Evidências Geradas

Após executar os testes, os seguintes artefatos são gerados:

### Logs de Execução
- `documentos/testes_nfunc/evidencias/simulation-1.log` ✅ **GERADO**
- `documentos/testes_nfunc/evidencias/simulation-2.log` ✅ **GERADO**
- `documentos/testes_nfunc/evidencias/simulation-3.log` ✅ **GERADO**

### Métricas CSV
- `documentos/testes_nfunc/evidencias/csv/simulation-1-tactics.csv` ✅ **GERADO**
- `documentos/testes_nfunc/evidencias/csv/simulation-2-scenarios.csv` ✅ **GERADO**
- `documentos/testes_nfunc/evidencias/csv/simulation-3-progressive-load.csv` ✅ **GERADO**

### Gráficos PNG
- `documentos/testes_nfunc/evidencias/graficos/simulation-3-availability.png` ✅ **GERADO**
- `documentos/testes_nfunc/evidencias/graficos/simulation-3-latency.png` ✅ **GERADO**
- `documentos/testes_nfunc/evidencias/graficos/simulation-3-throughput.png` ✅ **GERADO**
- `documentos/testes_nfunc/evidencias/graficos/summary-all-simulations.png` ✅ **GERADO**

### Validação
- `documentos/testes_nfunc/evidencias/VALIDACAO.md` - Validação de consistência ✅ **GERADO**

### Análises e Documentação
- `documentos/testes_nfunc/01_mapa_testes.md` - Mapa RNF → Teste
- `documentos/testes_nfunc/03_avaliacao_resultados.md` - Análise de conformidade
- `documentos/testes_nfunc/04_avaliacao_riscos.md` - Avaliação de riscos

### Síntese Final
- `documentos/Projeto.md` - **Seção 11:** Evidências de Testes Não Funcionais

---

## Perguntas Frequentes

### P: Preciso rodar os testes em ordem?
**R:** Não, os testes são independentes. Cada simulação pode ser executada individualmente.

### P: Posso rodar as simulações múltiplas vezes?
**R:** Sim, mas recomenda-se fazer `docker compose down -v` entre execuções para reset completo do banco.

### P: Quanto tempo leva para executar todos os testes?
**R:** ~3-5 minutos no total (incluindo startup da infraestrutura).

### P: Os testes modificam dados permanentemente?
**R:** Não, todos os dados são armazenados no container Docker e são perdidos ao fazer `docker compose down -v`.

### P: Posso automatizar a execução de todos os testes?
**R:** Sim, veja a seção "Script de Automação" abaixo.

---

## Script de Automação (run_all_tests.sh)

Para executar todos os testes com um único comando, crie o script `run_all_tests.sh`:

```bash
#!/bin/bash
set -e

echo "=== Iniciando suite completa de testes não funcionais ==="
echo "RNF testado: DISPONIBILIDADE (SLO 99,9%)"
echo ""

# Criar diretórios de saída
mkdir -p ../../documentos/testes_nfunc/evidencias/csv
mkdir -p ../../documentos/testes_nfunc/evidencias/graficos

# Iniciar infraestrutura
echo "[1/7] Iniciando infraestrutura (Docker Compose)"
docker compose up -d --build

echo "[2/7] Aguardando health checks (~10s)"
sleep 10

# Verificar saúde da API
echo "[3/7] Verificando saúde da API"
curl -s http://localhost:5001/health | grep -q "healthy" && echo "✅ API está saudável" || echo "❌ API não respondeu"

# Executar simulações
echo "[4/7] Executando simulações"
echo "  → Simulação 1: Táticas de Resiliência"
python3 simulation-1.py | tee ../../documentos/testes_nfunc/evidencias/simulation-1.log

echo "  → Simulação 2: Cenários de Exceção"
python3 simulation-2.py | tee ../../documentos/testes_nfunc/evidencias/simulation-2.log

echo "  → Simulação 3: Limites (Carga Progressiva 10-200 usuários)"
python3 simulation-3.py | tee ../../documentos/testes_nfunc/evidencias/simulation-3.log

# Gerar CSVs de métricas
echo "[5/7] Gerando CSVs de métricas"
python3 generate_metrics_csv.py

# Gerar gráficos PNG
echo "[6/7] Gerando gráficos PNG"
python3 generate_charts.py

# Parar infraestrutura
echo "[7/7] Parando infraestrutura"
docker compose down

echo ""
echo "=== Testes concluídos com sucesso! ==="
echo "Evidências geradas em: documentos/testes_nfunc/evidencias/"
echo "  - Logs: simulation-{1,2,3}.log"
echo "  - CSVs: csv/simulation-{1,2,3}-*.csv"
echo "  - Gráficos: graficos/*.png"
```

**Executar:**
```bash
cd src/simulations
chmod +x run_all_tests.sh
./run_all_tests.sh
```

---

## Referências

- **Projeto.md Seção 4.1.2:** Seleção dos RNFs críticos
- **Projeto.md Seção 9:** Revisão do Modelo de Simulação (resultados detalhados)
- **Projeto.md Seção 11:** Evidências de Testes Não Funcionais (síntese)
- **01_mapa_testes.md:** Mapeamento completo RNF → Teste → Evidência
- **03_avaliacao_resultados.md:** Análise de conformidade com SLOs
- **04_avaliacao_riscos.md:** Avaliação de riscos pós-testes

---

## Suporte

Para questões ou problemas:
1. Verificar logs: `docker compose logs api` ou `docker compose logs db`
2. Consultar documentação do Docker: https://docs.docker.com
3. Consultar troubleshooting acima

---

**Última atualização:** 2025-11-19
**Versão:** 1.1 (Atualizado com resultados reais e geração de evidências)
**Autor:** Sprint 3 - Artefato "Testes automatizados não funcionais"
