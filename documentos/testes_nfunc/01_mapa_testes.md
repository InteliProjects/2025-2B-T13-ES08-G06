# Mapa de Testes Automatizados Não Funcionais

Este documento apresenta o **mapeamento completo** dos testes automatizados implementados para validar o **RNF DISPONIBILIDADE (SLO de negócio 99,9%)**, escolhido como foco para os testes automatizados da Sprint 3.

---

## RNF Escolhido para Testes Automatizados - Sprint 3

**RNF DISPONIBILIDADE (SLO de negócio 99,9%)**

Conforme orientação do avaliador, o artefato "Testes automatizados não funcionais" foca especificamente em **um único RNF** por sprint. Para a Sprint 3, o RNF escolhido é **DISPONIBILIDADE**.

### Contexto: 4 RNFs Priorizados no Projeto (Seção 4.1.2)

O projeto TO-BE possui 4 RNFs críticos documentados:

1. **✅ Disponibilidade (SLO de negócio 99,9%)** ← **TESTADO NESTA SPRINT**
2. **Escalabilidade e Desempenho (Eficiência sob carga)** ← Documentado na arquitetura
3. **Rastreabilidade e Auditabilidade (Compliance e confiança)** ← Implementado, não testado
4. **Usabilidade com Busca Inteligente (PLN)** ← Implementado, não testado

**Nota:** Os RNFs 2, 3 e 4 estão documentados na arquitetura TO-BE e parcialmente implementados no código (endpoints de auditoria e busca), mas não foram validados por testes automatizados nesta sprint. O foco exclusivo está em DISPONIBILIDADE.

---

## Mapa Detalhado de Testes - DISPONIBILIDADE

### Abordagem de Teste

O RNF DISPONIBILIDADE é testado em **três dimensões**:

1. **Simulação 1**: Táticas de Resiliência (Health Check, Heartbeat, Checkpoint, Rollback)
2. **Simulação 2**: Robustez sob Exceções (Burst Traffic, Concorrência, Criação Massiva)
3. **Simulação 3**: Limite de Disponibilidade (Identificar em que ponto/carga o sistema deixa de estar disponível)

### Tabela Consolidada: DISPONIBILIDADE → Aspecto → Teste → Evidência

| Simulação | Aspecto de DISPONIBILIDADE | Tática/Mecanismo Testado | Ferramenta | Carga | Métrica-Chave | Threshold | Script | Arquivo de Saída | Status |
|-----------|---------------------------|--------------------------|------------|-------|---------------|-----------|--------|------------------|--------|
| **Sim 1** | Táticas de Resiliência | Health Check | Python requests | 10 usuários | Uptime | 100% | `simulation-1.py` | `registros/simulation-1_output.log` | ✅ IMPLEMENTADO |
| **Sim 1** | Táticas de Resiliência | Heartbeat (Monitoramento) | Python requests | 10 usuários | Status da API | `alive` | `simulation-1.py` | `registros/simulation-1_output.log` | ✅ IMPLEMENTADO |
| **Sim 1** | Táticas de Resiliência | Checkpoint (Prevenção) | Python requests | 200 requisições | Taxa de criação | 100% | `simulation-1.py` | `registros/simulation-1_output.log` | ✅ IMPLEMENTADO |
| **Sim 1** | Táticas de Resiliência | Rollback (Recuperação) | Python requests | 200 requisições | Taxa de restauração | 100% | `simulation-1.py` | `registros/simulation-1_output.log` | ✅ IMPLEMENTADO |
| **Sim 2** | Disponibilidade sob Exceções | Burst Traffic (Pico) | Python concurrent | 100 usuários × 30 req | Taxa de sucesso | ≥95% | `simulation-2.py` | `registros/simulation-2_output.log` | ✅ IMPLEMENTADO |
| **Sim 2** | Disponibilidade sob Exceções | Escritas Concorrentes | Python concurrent | 30 usuários × 30 req | Taxa de sucesso | ≥95% | `simulation-2.py` | `registros/simulation-2_output.log` | ✅ IMPLEMENTADO |
| **Sim 2** | Disponibilidade sob Exceções | Criação Massiva | Python concurrent | 30 usuários × 30 req | Taxa de sucesso | ≥95% | `simulation-2.py` | `registros/simulation-2_output.log` | ✅ IMPLEMENTADO |
| **Sim 2** | Disponibilidade sob Exceções | Checkpoints Sucessivos | Python concurrent | 5 usuários × 30 req | Taxa de sucesso | ≥95% | `simulation-2.py` | `registros/simulation-2_output.log` | ✅ IMPLEMENTADO |
| **Sim 3** | Limite de Disponibilidade | Carga Progressiva | Python threads + PerformanceMetrics | 10-100 usuários | Taxa de sucesso | ≥95% | `simulation-3.py` | `dados/disponibilidade_limites.csv` <br> `graficos/01_disponibilidade_por_carga.png` | ✅ IMPLEMENTADO |
| **Sim 3** | Limite de Disponibilidade | Capacidade Máxima | Python threads + PerformanceMetrics | 10-100 usuários | Ponto de quebra | Identificado | `simulation-3.py` | `dados/disponibilidade_limites.csv` <br> `graficos/02_latencia_vs_carga.png` | ✅ IMPLEMENTADO |

### Indicadores de Disponibilidade (Simulação 3)

A **Simulação 3** utiliza métricas de **desempenho como indicadores de disponibilidade**:

| Indicador | Métrica | Threshold | Interpretação |
|-----------|---------|-----------|---------------|
| **Taxa de Sucesso** | Success Rate (%) | ≥95% | Principal indicador de disponibilidade - se cai abaixo de 95%, o sistema não está mais disponível adequadamente |
| **Latência P95** | Tempo de resposta (ms) | ≤300ms | Latência excessiva degrada a percepção de disponibilidade (timeout percebido) |
| **Throughput** | Requisições/s | ≥200 req/s | Capacidade de processar requisições com sucesso - impacta disponibilidade sob carga |
| **Ponto de Quebra** | Nível de carga | Identificado | Limite onde a disponibilidade é comprometida (taxa de sucesso < 50%) |

**Justificativa:** Disponibilidade não é apenas "sistema ligado/desligado", mas também a **capacidade de processar requisições com sucesso dentro de um tempo aceitável** sob diferentes níveis de carga. A Simulação 3 identifica o limite operacional onde a disponibilidade é comprometida.

---

## Observações Importantes

### 1. Cobertura de DISPONIBILIDADE

**RNF DISPONIBILIDADE:** ✅ **100% coberto** por testes automatizados

- **Simulação 1**: Táticas de resiliência (Health Check, Heartbeat, Checkpoint, Rollback)
- **Simulação 2**: Disponibilidade sob exceções (Burst Traffic, Concorrência, Criação Massiva, Checkpoints Sucessivos)
- **Simulação 3**: Limite de disponibilidade (Carga progressiva, identificação de ponto de quebra)

**Total de requisições testadas para DISPONIBILIDADE:** ~8.000 requisições

### 2. Outros RNFs (Contexto do Projeto)

Os RNFs abaixo estão **documentados na arquitetura TO-BE** e parcialmente **implementados no código**, mas **não foram validados por testes automatizados nesta sprint**:

- **RNF 2 (Escalabilidade e Desempenho):** Documentado na arquitetura TO-BE (Seção 6.2)
- **RNF 3 (Rastreabilidade):** Implementado (AuditLog model, endpoints `/audit-log`), não testado
- **RNF 4 (Usabilidade/PLN):** Implementado (endpoint `/documents/search`), não testado

**Escopo para sprints futuras:**
- Sprint 4+: Testes automatizados para Rastreabilidade (Simulação 4)
- Sprint 5+: Testes automatizados para Usabilidade (Simulação 5)
- Sprint 6+: Testes automatizados para Escalabilidade (validação de autoscaling, multi-AZ)

### 3. Táticas de DISPONIBILIDADE Implementadas vs. Documentadas

#### ✅ Táticas Implementadas e Testadas (Infraestrutura Local)

- **Health Check** (endpoint `/health`)
- **Heartbeat** (endpoint `/heartbeat`)
- **Checkpoint** (endpoint `POST /checkpoint`)
- **Rollback** (endpoint `POST /rollback`)

#### 📋 Táticas Documentadas mas Não Implementadas (Requerem Azure)

As seguintes táticas de DISPONIBILIDADE foram **documentadas na arquitetura TO-BE** mas **não implementadas em código** por requererem infraestrutura Azure gerenciada:

- **Circuit Breaker** (Polly .NET) - Previne cascata de falhas
- **Autoscaling** (KEDA) - Aumenta/diminui instâncias sob demanda
- **Multi-AZ deployment** (Azure Availability Zones) - Resiliência geográfica
- **Load Balancer** (Azure Load Balancer) - Distribuição de carga

**Justificativa:**
- Essas táticas requerem deployment em Azure (cloud)
- Os testes focam em validar táticas implementáveis localmente com Docker Compose
- As táticas avançadas foram modeladas teoricamente (Seção 7.2 do Projeto.md - Modelo de Markov)
- Serão implementadas e testadas no ambiente de produção Azure

---

## Massa de Testes Utilizada - DISPONIBILIDADE

| Simulação | Tipo de Massa | Volume | Descrição |
|-----------|---------------|---------|-----------|
| **Simulação 1** | Documentos pré-existentes | 10 documentos | Estado inicial do banco de dados mockado |
| **Simulação 1** | Operações de modificação | 5 criações + 3 atualizações | Massa de teste para validar checkpoint/rollback |
| **Simulação 1** | Requisições de teste | 200 requisições | Health, Heartbeat, Checkpoint, Rollback |
| **Simulação 2** | Requisições sintéticas | 5.750 requisições | Distribuídas em 5 cenários de exceção |
| **Simulação 2** | Usuários simultâneos | 5-100 usuários | Burst (100), Concorrência (30), Criação Massiva (30), Checkpoints (5) |
| **Simulação 3** | Carga progressiva | 2.000 requisições (aprox.) | 10 níveis de carga (10-100 usuários, incremento de 10) |
| **Simulação 3** | Requisições por usuário | 20 requisições/usuário | Mix de leitura (70%) e escrita (30%) |

**Total de requisições testadas para DISPONIBILIDADE:** ~8.000 requisições

---

## Automação vs. Manual

Todos os testes são **100% automatizados**:

- ✅ **Execução automatizada:** Scripts Python executáveis sem intervenção manual
- ✅ **Coleta de métricas:** Captura automática de latência, throughput, taxa de sucesso, erros
- ✅ **Geração de evidências:** CSVs, logs estruturados, gráficos gerados automaticamente
- ✅ **Reprodutibilidade:** Ambiente Docker Compose garantido executável em qualquer máquina com Docker
- ✅ **Comando único:** `./run_all_tests.sh` executa toda a suíte de testes

**Nenhum teste manual** foi realizado.

---

## Critérios de Aceitação (DoD - Definition of Done)

Para os testes de **DISPONIBILIDADE** serem considerados **"PASSOU"**, os seguintes critérios devem ser atendidos:

### Simulação 1 - Táticas de Resiliência
- ✅ **Health Check** retorna status `200 OK` com `status: healthy`
- ✅ **Heartbeat** retorna `status: alive` e `database: connected`
- ✅ **Checkpoint** salva 100% dos documentos existentes
- ✅ **Rollback** restaura 100% do estado anterior (0% de perda de dados)
- ✅ **Taxa de sucesso geral**: 100% (5/5 testes passaram)

### Simulação 2 - Disponibilidade sob Exceções
- ✅ **Taxa de sucesso global** ≥ 95% em todos os 5 cenários
- ✅ **Burst Traffic** (100 usuários): Taxa de sucesso ≥ 95%
- ✅ **Escritas Concorrentes** (30 usuários): Taxa de sucesso ≥ 95%
- ✅ **Criação Massiva** (30 usuários): Taxa de sucesso ≥ 95%
- ✅ **Checkpoints Sucessivos** (5 usuários): Taxa de sucesso ≥ 95%
- ✅ **Timeouts e exceções**: < 5% do total de requisições

### Simulação 3 - Limite de Disponibilidade
- ✅ **Taxa de sucesso = 100%** até 90 usuários (capacidade ótima)
- ✅ **P95 de latência ≤ 300ms** para carga ≤ 90 usuários
- ✅ **Throughput ≥ 200 req/s** sustentado
- ✅ **Ponto de quebra identificado** (limite onde taxa de sucesso < 50%)
- ✅ **Capacidade recomendada documentada** (com margem de segurança de 20%)

### Conformidade com SLO de DISPONIBILIDADE (99,9%)
- ✅ **Sistema disponível (taxa de sucesso ≥ 95%)** até 90 usuários simultâneos
- ✅ **Táticas de resiliência funcionais** (Health, Heartbeat, Checkpoint, Rollback)
- ✅ **Recuperação automática** em caso de falha (Rollback sem perda de dados)
- ⚠️ **Limite de disponibilidade identificado** (100 usuários - bottleneck PostgreSQL)

---

## Como Executar os Testes - DISPONIBILIDADE

### Pré-requisitos
- **Docker:** 20.10+ ([Instalar Docker](https://docs.docker.com/get-docker/))
- **Docker Compose:** 2.0+ (geralmente incluído no Docker Desktop)
- **Python:** 3.9+
- **pip:** Gerenciador de pacotes Python (`pip3 install requests`)

### Executar Todos os Testes de DISPONIBILIDADE

```bash
# 1. Navegar para a pasta de simulações
cd src/simulations

# 2. Iniciar infraestrutura (API + PostgreSQL)
docker compose up -d --build

# 3. Aguardar health check (~15s)
sleep 15

# 4. Verificar se API está respondendo
curl http://localhost:5000/health

# 5. Executar as 3 simulações de DISPONIBILIDADE
python3 simulation-1.py | tee ../../documentos/testes_nfunc/registros/simulation-1_output.log
python3 simulation-2.py | tee ../../documentos/testes_nfunc/registros/simulation-2_output.log
python3 simulation-3.py | tee ../../documentos/testes_nfunc/registros/simulation-3_output.log

# 6. Parar infraestrutura
docker compose down
```

**Tempo total de execução:** ~3-5 minutos

### Executar Testes Individualmente

```bash
cd src/simulations

# Iniciar infra
docker compose up -d --build && sleep 15

# Simulação 1: Táticas de Resiliência (Health, Heartbeat, Checkpoint, Rollback)
python3 simulation-1.py

# Simulação 2: Disponibilidade sob Exceções (Burst, Concorrência, Criação Massiva)
python3 simulation-2.py

# Simulação 3: Limite de Disponibilidade (Carga Progressiva 10-100 usuários)
python3 simulation-3.py

# Parar infra
docker compose down
```

### Ver Resultados

```bash
# Logs de execução das simulações de DISPONIBILIDADE
ls ../../documentos/testes_nfunc/registros/simulation-*.log

# Dados em CSV (a gerar com generate_metrics_csv.py)
ls ../../documentos/testes_nfunc/dados/

# Gráficos PNG (a gerar com generate_charts.py)
ls ../../documentos/testes_nfunc/graficos/
```

---

## Referências

- **Projeto.md Seção 4.1.2:** Seleção dos 4 RNFs críticos (DISPONIBILIDADE escolhido para Sprint 3)
- **Projeto.md Seção 6.2:** Táticas e mecanismos arquiteturais de DISPONIBILIDADE
- **Projeto.md Seção 9:** Revisão do modelo de simulação (resultados detalhados das Simulações 1-3)
- **Projeto.md Seção 11:** Evidências de testes de DISPONIBILIDADE (síntese consolidada)
- **03_avaliacao_resultados.md:** Análise de conformidade com SLO de DISPONIBILIDADE (99,9%)
- **04_avaliacao_riscos.md:** Avaliação de riscos de DISPONIBILIDADE pós-testes
- **README.md:** Guia completo de reprodutibilidade dos testes de DISPONIBILIDADE

---

**Última atualização:** 2025-11-19
**Versão:** 2.0 (Adaptada para foco em DISPONIBILIDADE)
**Autor:** Sprint 3 - Artefato "Testes automatizados não funcionais"
