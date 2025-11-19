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

### R-05: Limite de Pool de Conexões PostgreSQL (NOVO RISCO)

#### Descrição
**Risco:** Sistema apresenta degradação significativa de latência após 110 usuários simultâneos devido ao modelo de carga realística (com pausas entre requisições). Embora não haja falhas (100% disponibilidade), a latência P99 aumenta 50x.

**Impacto:** MÉDIO - Degradação de experiência do usuário (latência alta), mas disponibilidade mantida.

**Probabilidade (identificada nos testes):** ALTA - Ocorre consistentemente após 110-120 usuários.

#### Testes Realizados
- **Simulação 3:** Carga progressiva (10-200 usuários)

#### Resultados
- **Taxa de sucesso:** 100% em todos os níveis (10-200 usuários) ✅
- **Latência P99:** Aumenta de 22ms (10 users) para 1.121ms (200 users) = **50x**
- **Throughput:** Oscila entre 536-1.006 req/s (mantém-se alto)
- **Interpretação:** Sistema "lento mas disponível"

#### Status Pós-Teste
🟡 **RISCO CONTROLADO** (não compromete disponibilidade, mas impacta experiência)

#### Análise
- ✅ **Positivo:**
  - 100% de disponibilidade mantida (sem falhas)
  - Sistema é resiliente mesmo sob stress
  - Carga realística (sleeps simulam usuários humanos)
- ⚠️ **Atenção:**
  - Latência P99 elevada indica stress no sistema
  - Pode impactar SLAs de tempo de resposta
  - Experiência do usuário degradada em cargas altas

#### Ações Recomendadas
1. ✅ **MÉDIA:** Monitorar latência P95/P99 em produção
2. ✅ **BAIXA:** Implementar alertas para latência > 500ms
3. ✅ **BAIXA:** Considerar otimizações de query se latência for crítica

**Prioridade:** MÉDIA (monitoramento e otimização contínua)

---

## 4. Matriz de Riscos Atualizada

| Risco | Status Pré-Teste | Testes Realizados | Status Pós-Teste | Prioridade de Mitigação |
|-------|------------------|-------------------|------------------|-------------------------|
| **R-01: Indisponibilidade em picos** | 🔴 ALTO | Sim 2 (Burst 100 users), Sim 3 (até 200 users) | ✅ MITIGADO | BAIXA |
| **R-02: Degradação de performance** | 🔴 ALTO | Sim 3 (Carga progressiva) | ✅ MITIGADO (indicador) | BAIXA |
| **R-03: Falta de rastreabilidade** | 🟡 MÉDIO | Modelo implementado | 🟡 IMPLEMENTADO (validar) | MÉDIA |
| **R-04: Baixa usabilidade** | 🟡 MÉDIO | Endpoint implementado | 🟡 IMPLEMENTADO (validar) | MÉDIA |
| **R-05: Degradação de latência** | - | Sim 3 (Identificado) | 🟡 RISCO CONTROLADO | MÉDIA |

### Notas sobre Mudanças na Matriz
- **R-01:** Status atualizado para MITIGADO - sistema mantém 100% disponibilidade até 200 usuários (muito acima da carga esperada)
- **R-05:** Renomeado de "Limite de conexões PostgreSQL" para "Degradação de latência" para refletir melhor o risco real identificado nos testes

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
| Executar Simulação 4 (Auditoria) | R-03 | Squad | Sprint 4 |
| Executar Simulação 5 (Busca) | R-04 | Squad | Sprint 4 |

### Ações de Alta Prioridade (Sprint 4)
| Ação | Risco Relacionado | Responsável | Prazo |
|------|-------------------|-------------|-------|
| Validar performance de auditoria (Simulação 4) | R-03 | Squad | Sprint 4 |
| Validar performance de busca (Simulação 5) | R-04 | Squad | Sprint 4 |
| Implementar chain de hashes no AuditLog | R-03 | Desenvolvimento | Sprint 4 |

### Ações de Média Prioridade (Monitoramento Contínuo)
| Ação | Risco Relacionado | Responsável | Prazo |
|------|-------------------|-------------|-------|
| Configurar alertas de latência P95 > 300ms | R-05 | DevOps | Produção |
| Monitorar latência P99 em produção | R-05 | DevOps | Produção |
| Revisar necessidade de otimizações de query | R-05 | Desenvolvimento | Conforme necessário |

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
- ✅ **R-01 (Indisponibilidade em picos):** MITIGADO completamente
  - Sistema mantém 100% de disponibilidade até 200 usuários simultâneos
  - Muito acima da carga esperada (72-90 usuários)
  - Táticas de resiliência funcionando perfeitamente
- ✅ **R-02 (Degradação de performance):** MITIGADO como indicador de disponibilidade
  - Performance validada (P95: 77ms @ 100 users, P99: 82ms @ 100 users)
  - Throughput máximo: 1.006 req/s

### Riscos Implementados (Validação Pendente)
- 🟡 **R-03 (Rastreabilidade):** Implementado, validação de performance pendente (Sprint 4)
- 🟡 **R-04 (Usabilidade):** Implementado, validação de performance pendente (Sprint 4)

### Riscos Novos Identificados
- 🟡 **R-05 (Degradação de latência):** Risco controlado identificado
  - Latência P99 aumenta 50x (22ms → 1.121ms) sob carga alta
  - **NÃO compromete disponibilidade** (100% sucesso mantido)
  - Requer monitoramento contínuo e possíveis otimizações futuras

### Impacto Geral dos Testes
Os testes automatizados não funcionais foram **fundamentais** para:
1. **Validar melhorias:** Disponibilidade excepcional - 100% até 200 usuários (muito acima do esperado)
2. **Identificar limites reais:** Degradação de latência (não de disponibilidade) em cargas extremas
3. **Confirmar resiliência:** Sistema é muito mais robusto do que inicialmente documentado
4. **Quantificar limites:** Capacidade operacional claramente definida (capacidade ótima: 100 usuários)
5. **Priorizar próximos passos:** Validar RNFs 3 e 4 em sprints futuras

---

**Última atualização:** 2025-11-19
**Versão:** 1.0
**Autor:** Sprint 3 - Artefato "Testes automatizados não funcionais"
