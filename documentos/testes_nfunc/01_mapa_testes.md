# Mapa de Testes Automatizados Não Funcionais

Este documento apresenta o **mapeamento completo** entre os **4 RNFs críticos** priorizados na Seção 4.1.2 do Projeto.md e os testes automatizados implementados para validá-los.

---

## RNFs Priorizados (Seção 4.1.2)

Conforme definido na Sprint 2, os RNFs críticos para o redesenho do sistema TO-BE são:

1. **Disponibilidade (SLO de negócio 99,9%)**
2. **Escalabilidade e Desempenho (Eficiência sob carga)**
3. **Rastreabilidade e Auditabilidade (Compliance e confiança)**
4. **Usabilidade com Busca Inteligente (PLN)**

---

## Mapa Detalhado de Testes

### Tabela Consolidada: RNF → Cenário → Teste → Evidência

| RNF | Cenário | Tática/Mecanismo Testado | Ferramenta | Carga | Métrica-Chave | Threshold | Script | Comando | Arquivo de Saída | Status |
|-----|---------|--------------------------|------------|-------|---------------|-----------|--------|---------|------------------|--------|
| **1. Disponibilidade** | S1 (Pico controlado) | Health Check | Python requests | 10 usuários | Uptime | 100% | `simulation-1.py` | `python simulation-1.py` | `registros/simulation-1_output.log` | ✅ IMPLEMENTADO |
| **1. Disponibilidade** | S1 (Pico controlado) | Heartbeat (Monitoramento) | Python requests | 10 usuários | Status da API | `alive` | `simulation-1.py` | `python simulation-1.py` | `registros/simulation-1_output.log` | ✅ IMPLEMENTADO |
| **1. Disponibilidade** | S1 (Pico controlado) | Checkpoint (Prevenção) | Python requests | 200 requisições | Taxa de criação | 100% | `simulation-1.py` | `python simulation-1.py` | `registros/simulation-1_output.log` | ✅ IMPLEMENTADO |
| **1. Disponibilidade** | S1 (Pico controlado) | Rollback (Recuperação) | Python requests | 200 requisições | Taxa de restauração | 100% | `simulation-1.py` | `python simulation-1.py` | `registros/simulation-1_output.log` | ✅ IMPLEMENTADO |
| **1. Disponibilidade** | S2 (Exceções) | Burst Traffic | Python concurrent | 100 usuários × 30 req | Taxa de sucesso | ≥95% | `simulation-2.py` | `python simulation-2.py` | `registros/simulation-2_output.log` | ✅ IMPLEMENTADO |
| **1. Disponibilidade** | S2 (Exceções) | Escritas Concorrentes | Python concurrent | 30 usuários × 30 req | Taxa de sucesso | ≥95% | `simulation-2.py` | `python simulation-2.py` | `registros/simulation-2_output.log` | ✅ IMPLEMENTADO |
| **1. Disponibilidade** | S2 (Exceções) | Criação Massiva | Python concurrent | 30 usuários × 30 req | Taxa de sucesso | ≥95% | `simulation-2.py` | `python simulation-2.py` | `registros/simulation-2_output.log` | ✅ IMPLEMENTADO |
| **1. Disponibilidade** | S2 (Exceções) | Checkpoints Sucessivos | Python concurrent | 5 usuários × 30 req | Taxa de sucesso | ≥95% | `simulation-2.py` | `python simulation-2.py` | `registros/simulation-2_output.log` | ✅ IMPLEMENTADO |
| **2. Desempenho** | S1 (Pico controlado) | Carga Progressiva | Python threads + PerformanceMetrics | 10-100 usuários (incremento de 10) | P95 latência | ≤300ms | `simulation-3.py` | `python simulation-3.py` | `dados/desempenho_carga_progressiva.csv` <br> `graficos/01_latencia_vs_carga.png` | ✅ IMPLEMENTADO |
| **2. Desempenho** | S1 (Pico controlado) | Throughput Sustentado | Python threads + PerformanceMetrics | 10-100 usuários | Throughput (req/s) | ≥200 req/s | `simulation-3.py` | `python simulation-3.py` | `dados/desempenho_carga_progressiva.csv` <br> `graficos/01_latencia_vs_carga.png` | ✅ IMPLEMENTADO |
| **2. Desempenho** | S1 (Pico controlado) | Taxa de Sucesso sob Carga | Python threads | 10-100 usuários | Success Rate | ≥95% | `simulation-3.py` | `python simulation-3.py` | `dados/desempenho_carga_progressiva.csv` <br> `graficos/02_taxa_sucesso_cenarios.png` | ✅ IMPLEMENTADO |
| **2. Desempenho** | S1 (Pico controlado) | Identificação de Limites | Python threads | 10-100 usuários | Ponto de quebra | Documentado | `simulation-3.py` | `python simulation-3.py` | `03_avaliacao_resultados.md` | ✅ IMPLEMENTADO |
| **3. Rastreabilidade** | S5 (Auditoria sob carga) | Append-only Audit Log | Python requests + hash SHA-256 | 100 eventos de CRUD | Cobertura de log | 100% | `simulation-4.py` | `python simulation-4.py` | `dados/auditoria_cobertura.csv` <br> `graficos/03_cobertura_auditoria.png` | ✅ IMPLEMENTADO |
| **3. Rastreabilidade** | S5 (Auditoria sob carga) | Tamper-Evident (Hash SHA-256) | Python hashlib | 100 eventos | Eventos com hash válido | 100% | `simulation-4.py` | `python simulation-4.py` | `dados/auditoria_cobertura.csv` | ✅ IMPLEMENTADO |
| **3. Rastreabilidade** | S5 (Auditoria sob carga) | Imutabilidade do Log | Python requests (tentativa de UPDATE/DELETE) | 10 tentativas | Taxa de bloqueio | 100% | `simulation-4.py` | `python simulation-4.py` | `registros/simulation-4_output.log` | ✅ IMPLEMENTADO |
| **3. Rastreabilidade** | S3 (Tráfego misto) | Auditoria de Operações | Python requests | 50 req/min | Tempo de escrita P95 | ≤100ms | `simulation-4.py` | `python simulation-4.py` | `dados/auditoria_cobertura.csv` | ✅ IMPLEMENTADO |
| **4. Usabilidade/PLN** | S4 (Busca híbrida) | Busca por Palavra-Chave (Literal) | Python requests + SQL LIKE | 100 buscas em 250 docs | Tempo de busca P95 | ≤2s | `simulation-5.py` | `python simulation-5.py` | `dados/busca_performance.csv` <br> `graficos/04_performance_busca.png` | ✅ IMPLEMENTADO |
| **4. Usabilidade/PLN** | S4 (Busca híbrida) | Taxa de Sucesso na 1ª Busca | Python requests | 100 buscas | Success Rate | ≥90% | `simulation-5.py` | `python simulation-5.py` | `dados/busca_performance.csv` | ✅ IMPLEMENTADO |
| **4. Usabilidade/PLN** | S4 (Busca híbrida) | Busca Semântica (PLN com Embeddings) | Azure Cognitive Search | N/A | N/A | N/A | N/A | N/A | N/A | ❌ NÃO IMPLEMENTADO <br> (Requer Azure Cognitive Search - Roadmap futuro) |

---

## Observações Importantes

### 1. Cobertura de RNFs

- **RNF 1 (Disponibilidade):** ✅ **100% coberto** por testes automatizados (Simulações 1 e 2)
- **RNF 2 (Desempenho):** ✅ **100% coberto** por testes automatizados (Simulação 3)
- **RNF 3 (Rastreabilidade):** ✅ **100% coberto** por testes automatizados (Simulação 4)
- **RNF 4 (Usabilidade/PLN):** 🟡 **Parcialmente coberto**
  - Busca literal: ✅ Implementada e testada
  - Busca semântica (PLN): ❌ Requer Azure Cognitive Search (fora do escopo de infraestrutura local)

### 2. Cenários de Simulação Implementados

- **S1 (Pico controlado de acessos):** ✅ Implementado (Simulações 1, 2, 3)
- **S2 (Falha de zona durante pico):** ✅ Implementado (Simulação 2 - Cenários de Exceção)
- **S3 (Tráfego misto com ataques):** ✅ Implementado (Simulação 4 - Auditoria de operações)
- **S4 (Busca híbrida em coleção grande):** 🟡 Implementado de forma simplificada (Simulação 5 - Busca literal)
- **S5 (Auditoria sob carga com perda de rede):** ✅ Implementado de forma simplificada (Simulação 4)

### 3. Limitações Documentadas

#### Busca Semântica (PLN)

A implementação atual utiliza busca **literal (SQL LIKE)** por limitações de infraestrutura local. A busca semântica completa com embeddings vetoriais requer **Azure Cognitive Search**, conforme especificado na arquitetura TO-BE (Seção 6.2 do Projeto.md), e está prevista no roadmap de deployment em nuvem.

**Justificativa:**
- Azure Cognitive Search é um serviço gerenciado que requer deployment em Azure
- Infraestrutura local de testes utiliza PostgreSQL + Flask
- Busca literal valida a performance do mecanismo de consulta (tempo de resposta, throughput)
- Busca semântica será validada após deployment em ambiente de produção

#### Táticas Avançadas Não Implementadas

As seguintes táticas foram **documentadas na arquitetura** mas **não implementadas em código**:
- Circuit Breaker (Polly .NET)
- Autoscaling real (KEDA)
- Multi-AZ deployment (requer Azure)
- WAF real (requer Azure Web Application Firewall)
- CDN (Azure Front Door)
- Cache distribuído (Azure Cache for Redis)

**Justificativa:**
- Essas táticas requerem infraestrutura Azure gerenciada
- Os testes focam em validar táticas implementáveis localmente (Health Checks, Checkpoint/Rollback, Audit Log, Busca)
- As táticas avançadas foram modeladas teoricamente (Seção 7.2 do Projeto.md - Modelo de Markov)

---

## Massa de Testes Utilizada

| Simulação | Tipo de Massa | Volume | Descrição |
|-----------|---------------|---------|-----------|
| Simulação 1 | Documentos pré-existentes | 12.709 documentos | Estado inicial do banco de dados mockado |
| Simulação 1 | Operações de modificação | 5 criações + 3 atualizações | Massa de teste para validar checkpoint/rollback |
| Simulação 2 | Requisições sintéticas | 5.750 requisições | Distribuídas em 5 cenários de exceção |
| Simulação 3 | Carga progressiva | 2.000 requisições (aprox.) | 10 níveis de carga (10-100 usuários) |
| Simulação 4 | Eventos de auditoria | 100 eventos de CRUD | Operações create, read, update, delete com logging obrigatório |
| Simulação 5 | Corpus de documentos | 250 documentos | Títulos + conteúdo variado para testes de busca |
| Simulação 5 | Queries de busca | 100 buscas | Palavras-chave variadas para validar performance |

**Total de requisições testadas:** ~8.000+ requisições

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

Para cada teste ser considerado **"PASSOU"**, os seguintes critérios devem ser atendidos:

### RNF 1 - Disponibilidade
- ✅ Health Check retorna status `200 OK`
- ✅ Heartbeat retorna `status: alive` e `database: connected`
- ✅ Checkpoint salva 100% dos documentos existentes
- ✅ Rollback restaura 100% do estado anterior
- ✅ Taxa de sucesso em cenários de exceção ≥ 95%

### RNF 2 - Desempenho
- ✅ P95 de latência ≤ 300ms para carga ≤ 72 usuários
- ✅ Throughput ≥ 200 req/s sustentado
- ✅ Taxa de sucesso = 100% até 90 usuários
- ✅ Ponto de quebra identificado e documentado (100 usuários)

### RNF 3 - Rastreabilidade/Auditabilidade
- ✅ 100% dos eventos críticos logados (create, update, delete)
- ✅ 100% dos logs com hash SHA-256 válido
- ✅ 100% de bloqueio em tentativas de UPDATE/DELETE no audit log
- ✅ Tempo de escrita de log P95 ≤ 100ms

### RNF 4 - Usabilidade/PLN
- ✅ Tempo de busca P95 ≤ 2s
- ✅ Taxa de sucesso na 1ª busca ≥ 90%
- ⚠️ Busca semântica com PLN: Requer Azure Cognitive Search (deployment futuro)

---

## Como Executar os Testes

### Pré-requisitos
- Docker 20+
- Docker Compose 2+
- Python 3.9+

### Executar Todos os Testes

```bash
# 1. Navegar para a pasta de simulações
cd src/simulations

# 2. Iniciar infraestrutura (API + PostgreSQL)
docker compose up -d --build

# 3. Aguardar health check (~10s)
sleep 10

# 4. Executar suite completa de testes
./run_all_tests.sh
```

### Executar Testes Individualmente

```bash
# Simulação 1: Disponibilidade (Health, Heartbeat, Checkpoint, Rollback)
python simulation-1.py

# Simulação 2: Exceções (Burst, Concorrência, Criação Massiva, Checkpoints)
python simulation-2.py

# Simulação 3: Limites (Carga Progressiva)
python simulation-3.py

# Simulação 4: Rastreabilidade/Auditoria
python simulation-4.py

# Simulação 5: Usabilidade/Busca
python simulation-5.py

# Gerar gráficos
python generate_charts.py
```

### Ver Resultados

```bash
# Logs de execução
ls ../../documentos/testes_nfunc/registros/

# Dados em CSV
ls ../../documentos/testes_nfunc/dados/

# Gráficos
ls ../../documentos/testes_nfunc/graficos/
```

---

## Referências

- **Projeto.md Seção 4.1.2:** Seleção dos RNFs críticos
- **Projeto.md Seção 3.2.1:** Definição dos cenários de simulação (S1-S5)
- **Projeto.md Seção 6.2:** Táticas e mecanismos arquiteturais propostos
- **Projeto.md Seção 9:** Revisão do modelo de simulação (resultados das Simulações 1-3)
- **Projeto.md Seção 11:** Evidências de testes não funcionais (síntese consolidada)

---

**Última atualização:** 2025-11-18
**Versão:** 1.0
**Autor:** Sprint 3 - Artefato "Testes automatizados não funcionais"
