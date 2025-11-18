# Testes Automatizados Não Funcionais - Guia de Reprodutibilidade

Este documento contém todas as informações necessárias para **reproduzir completamente** os testes automatizados não funcionais realizados na Sprint 3.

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
├── app.py                  # API mockada Flask + PostgreSQL
├── docker-compose.yml      # Infraestrutura (API + DB)
├── Dockerfile             # Container da API
├── requirements.txt       # Dependências Python
├── simulation-1.py        # Simulação 1: Disponibilidade (Health, Heartbeat, Checkpoint, Rollback)
├── simulation-2.py        # Simulação 2: Exceções (Burst, Concorrência, Criação Massiva)
└── simulation-3.py        # Simulação 3: Limites (Carga Progressiva 10-100 usuários)

documentos/testes_nfunc/
├── README.md              # Este arquivo
├── 01_mapa_testes.md      # Mapa completo de testes (RNF → Teste → Evidência)
├── 03_avaliacao_resultados.md  # Análise de conformidade com SLOs
├── 04_avaliacao_riscos.md      # Avaliação de riscos pós-testes
├── dados/                 # CSVs com métricas (a gerar)
├── graficos/              # Gráficos PNG (a gerar)
└── registros/             # Logs de execução (a gerar)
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
curl http://localhost:5000/health
```

**Resposta esperada:**
```json
{
  "status": "healthy",
  "timestamp": "2025-11-18T..."
}
```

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

Para salvar em arquivos:
```bash
python3 simulation-1.py > ../../documentos/testes_nfunc/registros/simulation-1_output.log
python3 simulation-2.py > ../../documentos/testes_nfunc/registros/simulation-2_output.log
python3 simulation-3.py > ../../documentos/testes_nfunc/registros/simulation-3_output.log
```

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

**Resultados esperados:**
- Capacidade ótima: 90 usuários (100% sucesso, P95: 180ms)
- Capacidade recomendada: 72 usuários (com margem de segurança)
- Ponto de quebra: 100 usuários (taxa de sucesso: 42,9%)
- Throughput sustentado: ~446 req/s @ 90 usuários

**Níveis testados:** 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 usuários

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

### Problema: "Port 5000 is already in use"
**Causa:** Outro serviço está usando a porta 5000.
**Solução:**
```bash
# Ver o processo na porta 5000
lsof -i :5000  # macOS/Linux

# Parar o serviço ou mudar a porta no docker-compose.yml
# Editar docker-compose.yml:
# ports:
#   - "5001:5000"  # Usar porta 5001 no host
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
curl http://localhost:5000/health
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
- `documentos/testes_nfunc/registros/simulation-1_output.log`
- `documentos/testes_nfunc/registros/simulation-2_output.log`
- `documentos/testes_nfunc/registros/simulation-3_output.log`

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
echo "RNFs testados: Disponibilidade, Desempenho"
echo ""

# Criar diretórios de saída
mkdir -p ../../documentos/testes_nfunc/registros

# Iniciar infraestrutura
echo "[1/5] Iniciando infraestrutura (Docker Compose)"
docker compose up -d --build

echo "[2/5] Aguardando health checks (~10s)"
sleep 10

# Verificar saúde da API
echo "[3/5] Verificando saúde da API"
curl -s http://localhost:5000/health | grep -q "healthy" && echo "✅ API está saudável" || echo "❌ API não respondeu"

# Executar simulações
echo "[4/5] Executando simulações"
echo "  → Simulação 1: Disponibilidade (Health, Heartbeat, Checkpoint, Rollback)"
python3 simulation-1.py | tee ../../documentos/testes_nfunc/registros/simulation-1_output.log

echo "  → Simulação 2: Exceções (Burst, Concorrência, Criação Massiva)"
python3 simulation-2.py | tee ../../documentos/testes_nfunc/registros/simulation-2_output.log

echo "  → Simulação 3: Limites (Carga Progressiva)"
python3 simulation-3.py | tee ../../documentos/testes_nfunc/registros/simulation-3_output.log

# Parar infraestrutura
echo "[5/5] Parando infraestrutura"
docker compose down

echo ""
echo "=== Testes concluídos com sucesso! ==="
echo "Resultados em: documentos/testes_nfunc/registros/"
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

**Última atualização:** 2025-11-18
**Versão:** 1.0
**Autor:** Sprint 3 - Artefato "Testes automatizados não funcionais"
