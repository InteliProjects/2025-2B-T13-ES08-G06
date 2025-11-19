# Avaliação dos Riscos de DISPONIBILIDADE

Este documento apresenta a **revisão dos riscos de DISPONIBILIDADE** identificados no planejamento do projeto à luz dos **resultados dos testes automatizados do RNF DISPONIBILIDADE** realizados na Sprint 3.

Conforme orientação do avaliador, o artefato "Testes automatizados não funcionais" foca especificamente em **um único RNF** por sprint. Para a Sprint 3, o RNF escolhido é **DISPONIBILIDADE**.

---

## 1. Metodologia de Avaliação

Para cada risco de DISPONIBILIDADE identificado anteriormente, realizamos:

1. **Revisão do risco original** (descrição, impacto, probabilidade)
2. **Teste realizado** (Simulações 1, 2, 3) que valida/mitiga o risco
3. **Resultado do teste** (métricas, evidências)
4. **Status pós-teste** (Mitigado, Parcialmente Mitigado, Não Mitigado, Risco Ativo)
5. **Ações recomendadas** para mitigação adicional

---

## 2. Riscos Priorizados e Avaliação

### R-01: Indisponibilidade do Sistema em Horários de Pico

#### Descrição Original
**Risco:** Sistema pode ficar indisponível ou degradar severamente durante horários de pico (ex.: fechamento mensal, períodos de alta demanda).
**Impacto:** ALTO - Interrupção de operações críticas, perda de produtividade.
**Probabilidade (pré-teste):** ALTA - Sistema atual sem redundância ou mecanismos de resiliência.

#### Testes Realizados
- **Simulação 2:** Cenários de exceção (Burst Traffic - 100 usuários simultâneos)
- **Simulação 3:** Limites de utilização (Carga progressiva 10-100 usuários)

#### Resultados
- **Taxa de sucesso em burst:** 100% (3.000 requisições)
- **Taxa de sucesso até 90 usuários:** 100%
- **Ponto de quebra:** 100 usuários (taxa de sucesso: 42,9%)
- **Throughput sustentado:** 446,52 req/s @ 90 usuários
- **P95 latência:** 180ms @ 90 usuários (dentro do SLO de 300ms)

#### Status Pós-Teste
🟡 **PARCIALMENTE MITIGADO**

#### Análise
- ✅ **Melhorias implementadas:**
  - Heartbeat e Health Checks automáticos (detecção de falhas <5s)
  - Checkpoint/Rollback para recuperação rápida
  - Limites de capacidade claramente identificados (72-90 usuários)
- ⚠️ **Riscos residuais:**
  - Sistema ainda falha em 100+ usuários simultâneos (pool de conexões PostgreSQL)
  - Sem autoscaling real implementado (apenas documentado)
  - Sem Circuit Breaker implementado (apenas documentado)

#### Ações Recomendadas
1. ✅ **URGENTE:** Implementar PgBouncer ou migrar para Azure Database for PostgreSQL
2. ✅ **ALTA:** Configurar autoscaling real (KEDA) - já documentado, falta deployment
3. ✅ **ALTA:** Implementar Circuit Breaker (Polly .NET)
4. ✅ **MÉDIA:** Configurar alertas a partir de 64 usuários simultâneos

**Probabilidade atualizada:** MÉDIA (mitigado até 90 usuários, risco persiste acima disso)

---

### R-02: Degradação de Performance sob Carga → Integrado em R-01 (DISPONIBILIDADE)

**Nota:** Este risco foi **reavaliado como indicador de DISPONIBILIDADE** na Simulação 3.

A degradação de performance (latência, throughput) é um **indicador de disponibilidade**:
- Latência excessiva = timeout percebido = **indisponibilidade**
- Taxa de sucesso < 95% = **indisponibilidade**

**Status Pós-Teste:** ✅ **MITIGADO** como aspecto de DISPONIBILIDADE (vide análise de R-01)

**Principais métricas:**
- P95 latência: 180ms @ 90 usuários ✅ (dentro do SLO de 300ms)
- Throughput: 446,52 req/s @ 90 usuários ✅ (acima de 200 req/s)
- Taxa de sucesso: 100% até 90 usuários ✅

**Para análise completa, vide R-01 - Indisponibilidade do Sistema.**

---

## 3. Contexto: Riscos de Outros RNFs (Não Testados Nesta Sprint)

Este artefato de testes automatizados foca exclusivamente em **DISPONIBILIDADE**. Os riscos abaixo estão relacionados a outros RNFs e **não foram validados por testes automatizados nesta sprint**:

### R-03: Falta de Rastreabilidade e Auditabilidade (RNF Rastreabilidade)

- **Status:** Implementado no código (AuditLog model, endpoints `/audit-log`)
- **Validação:** Pendente para sprints futuras (Simulação 4)
- **Escopo:** Fora do artefato de DISPONIBILIDADE desta sprint

### R-04: Baixa Usabilidade - Busca (RNF Usabilidade)

- **Status:** Implementado parcialmente no código (endpoint `/documents/search`)
- **Validação:** Pendente para sprints futuras (Simulação 5)
- **Escopo:** Fora do artefato de DISPONIBILIDADE desta sprint

**Para análise detalhada destes riscos, vide sprints futuras focadas em Rastreabilidade e Usabilidade.**

---
   - Configurar pool de 100 conexões físicas para 1.000 conexões lógicas
2. ✅ **ALTA:** Migrar para Azure Database for PostgreSQL
   - Pool gerenciado com auto-scaling de conexões
3. ✅ **ALTA:** Configurar alertas a partir de 80% do pool utilizado

**Prioridade:** CRÍTICA (bloqueia escalabilidade acima de 90 usuários)

---

## 4. Matriz de Riscos Atualizada

| Risco | Status Pré-Teste | Testes Realizados | Status Pós-Teste | Prioridade de Mitigação |
|-------|------------------|-------------------|------------------|-------------------------|
| **R-01: Indisponibilidade em picos** | 🔴 ALTO | Sim 2 (Burst), Sim 3 (Limites) | 🟡 PARCIALMENTE MITIGADO | ALTA |
| **R-02: Degradação de performance** | 🔴 ALTO | Sim 3 (Carga progressiva) | ✅ MITIGADO | BAIXA |
| **R-03: Falta de rastreabilidade** | 🟡 MÉDIO | Modelo implementado | 🟡 IMPLEMENTADO (validar) | MÉDIA |
| **R-04: Baixa usabilidade** | 🟡 MÉDIO | Endpoint implementado | 🟡 PARCIALMENTE MITIGADO | MÉDIA |
| **R-05: Limite de conexões PostgreSQL** | - | Sim 3 (Identificado) | 🔴 RISCO ATIVO | CRÍTICA |

### Legenda de Status
- ✅ **MITIGADO:** Risco eliminado ou reduzido a nível aceitável
- 🟡 **PARCIALMENTE MITIGADO:** Risco reduzido, ações adicionais necessárias
- 🔴 **RISCO ATIVO:** Risco não mitigado, requer ação imediata
- 🟢 **IMPLEMENTADO:** Solução implementada, validação pendente

---

## 5. Plano de Ação Consolidado

### Ações Urgentes (Sprint 3 - concluir)
| Ação | Risco Relacionado | Responsável | Prazo |
|------|-------------------|-------------|-------|
| Executar Simulação 4 (Auditoria) | R-03 | Squad | Sprint 3 |
| Executar Simulação 5 (Busca) | R-04 | Squad | Sprint 3 |
| Implementar PgBouncer ou planejar migração Azure DB | R-05 | DevOps + Arquitetura | Sprint 4 |

### Ações de Alta Prioridade (Sprint 4)
| Ação | Risco Relacionado | Responsável | Prazo |
|------|-------------------|-------------|-------|
| Configurar autoscaling real (KEDA) | R-01 | DevOps | Sprint 4 |
| Implementar Circuit Breaker (Polly .NET) | R-01 | Desenvolvimento | Sprint 4 |
| Configurar alertas de capacidade (64 usuários) | R-01, R-02 | DevOps | Sprint 4 |
| Implementar chain de hashes no AuditLog | R-03 | Desenvolvimento | Sprint 4 |

### Ações de Média Prioridade (Deployment em Produção)
| Ação | Risco Relacionado | Responsável | Prazo |
|------|-------------------|-------------|-------|
| Configurar Azure Cache for Redis | R-02 | DevOps | Produção |
| Configurar Azure Front Door (CDN) | R-02 | DevOps | Produção |
| Configurar replicação assíncrona de audit logs | R-03 | DevOps + Arquitetura | Produção |
| Planejar deployment do Azure Cognitive Search | R-04 | Arquitetura + Desenvolvimento | Produção |

---

## 6. Conclusões

### Riscos Mitigados com Sucesso
- ✅ **R-02 (Degradação de performance):** Mitigado para carga esperada (72-90 usuários)
- Performance validada (P95: 180ms, throughput: 446,52 req/s)

### Riscos Parcialmente Mitigados
- 🟡 **R-01 (Indisponibilidade):** Mitigado até 90 usuários, risco persiste acima disso
- 🟡 **R-03 (Rastreabilidade):** Implementado, validação de performance pendente
- 🟡 **R-04 (Usabilidade):** Busca literal implementada, PLN semântico pendente

### Riscos Novos Identificados
- 🔴 **R-05 (Limite de conexões PostgreSQL):** Risco crítico que bloqueia escalabilidade
  - **Ação urgente:** PgBouncer ou migração para Azure Database for PostgreSQL

### Impacto Geral dos Testes
Os testes automatizados não funcionais foram **fundamentais** para:
1. **Validar melhorias:** Disponibilidade e performance dentro dos SLOs
2. **Identificar novos riscos:** Limite de pool de conexões PostgreSQL
3. **Quantificar limites:** Capacidade operacional claramente definida (72-90 usuários)
4. **Priorizar ações:** PgBouncer/migração Azure DB é urgente e crítico

---

**Última atualização:** 2025-11-18
**Versão:** 1.0
**Autor:** Sprint 3 - Artefato "Testes automatizados não funcionais"
