# Avaliação dos Riscos Resultantes

Este documento apresenta a **revisão dos riscos** identificados no planejamento do projeto à luz dos **resultados dos testes automatizados não funcionais** realizados na Sprint 3.

---

## 1. Metodologia de Avaliação

Para cada risco identificado anteriormente, realizamos:

1. **Revisão do risco original** (descrição, impacto, probabilidade)
2. **Teste realizado** que valida/mitiga o risco
3. **Resultado do teste** (métricas, evidências)
4. **Status pós-teste** (Mitigado, Parcialmente Mitigado, Não Mitigado)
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

### R-02: Degradação de Performance sob Carga

#### Descrição Original
**Risco:** Performance do sistema degrada significativamente com aumento de usuários e volume de dados.
**Impacto:** ALTO - Experiência do usuário comprometida, timeouts, lentidão.
**Probabilidade (pré-teste):** ALTA - Sistema atual sem cache, autoscaling ou otimizações.

#### Testes Realizados
- **Simulação 3:** Carga progressiva (10-100 usuários)
- Métricas coletadas: throughput, latência (P50, P95, P99), taxa de sucesso

#### Resultados
- **Degradação perceptível:** A partir de 30 usuários (tempo de resposta +142%)
- **Degradação aceitável:** Até 90 usuários (P95: 180ms, dentro do SLO de 300ms)
- **Degradação crítica:** 100 usuários (P95: 412ms, +1.273% vs baseline)
- **Throughput máximo:** 657,33 req/s @ 100 usuários (com 57% de falha)

#### Status Pós-Teste
✅ **MITIGADO** (para carga esperada até 72-90 usuários)

#### Análise
- ✅ **Melhorias validadas:**
  - Performance aceitável até 90 usuários (P95 < 300ms)
  - Throughput sustentado de 446,52 req/s (bem acima da meta de 200 req/s)
  - Limites operacionais claramente definidos
- ⚠️ **Riscos residuais:**
  - Degradação progressiva a partir de 30 usuários
  - Falta cache distribuído (Redis) - apenas documentado
  - Falta CDN para estáticos - apenas documentado

#### Ações Recomendadas
1. ✅ **ALTA:** Configurar cache distribuído (Azure Cache for Redis)
2. ✅ **MÉDIA:** Configurar CDN (Azure Front Door)
3. ✅ **BAIXA:** Otimizar queries de banco de dados (índices, views materializadas)

**Probabilidade atualizada:** BAIXA (para carga esperada até 72 usuários)

---

### R-03: Falta de Rastreabilidade e Auditabilidade

#### Descrição Original
**Risco:** Impossibilidade de auditar operações críticas (quem fez o quê, quando).
**Impacto:** ALTO - Risco regulatório, disputas internas, falta de accountability.
**Probabilidade (pré-teste):** ALTA - Sistema atual sem log estruturado ou auditoria.

#### Testes Realizados
- **Implementação:** Modelo AuditLog com hash SHA-256
- **Endpoints:** POST /audit-log, GET /audit-log, GET /audit-log/verify
- **Testes projetados:** Simulação 4 (a implementar)

#### Resultados
- ✅ **Modelo implementado:** AuditLog (append-only, hash SHA-256)
- ✅ **Imutabilidade:** Endpoint PUT/DELETE retorna HTTP 403 (bloqueado)
- ✅ **Tamper-evident:** Hash SHA-256 calculado automaticamente
- 🟡 **Validação pendente:** Simulação 4 (100 eventos, validar performance e integridade)

#### Status Pós-Teste
🟡 **IMPLEMENTADO** (validação de performance pendente)

#### Análise
- ✅ **Melhorias implementadas:**
  - Modelo AuditLog append-only
  - Hash SHA-256 para tamper-evident
  - Endpoint de verificação de integridade
  - Bloqueio de modificação/deleção de logs
- ⚠️ **Riscos residuais:**
  - Performance de escrita de log não validada (meta: P95 < 100ms)
  - Chain de hashes não implementada (apenas hash individual)
  - Replicação assíncrona não implementada (apenas documentada)

#### Ações Recomendadas
1. ✅ **URGENTE:** Executar Simulação 4 para validar performance (P95 < 100ms)
2. ✅ **ALTA:** Implementar chain de hashes (hash do evento anterior no evento atual)
3. ✅ **MÉDIA:** Configurar replicação assíncrona para Azure Monitor
4. ✅ **BAIXA:** Configurar alertas para eventos críticos (DELETE, UPDATE em recursos sensíveis)

**Probabilidade atualizada:** BAIXA (implementação concluída, validação pendente)

---

### R-04: Baixa Usabilidade (Dificuldade de Encontrar Informações)

#### Descrição Original
**Risco:** Usuários não conseguem encontrar documentos/informações rapidamente.
**Impacto:** MÉDIO - Perda de produtividade, frustração, baixa adoção da solução.
**Probabilidade (pré-teste):** ALTA - Sistema atual com busca literal manual em PDFs.

#### Testes Realizados
- **Implementação:** Endpoint POST /documents/search (busca literal SQL ILIKE)
- **Testes projetados:** Simulação 5 (250 docs, 100 buscas)

#### Resultados
- ✅ **Endpoint implementado:** Busca literal em título e conteúdo (case-insensitive)
- 🟡 **Validação pendente:** Simulação 5 (tempo P95 < 2s, taxa de sucesso ≥ 90%)
- ❌ **Busca semântica (PLN):** Não implementada (requer Azure Cognitive Search)

#### Status Pós-Teste
🟡 **PARCIALMENTE MITIGADO** (busca literal implementada, PLN pendente)

#### Análise
- ✅ **Melhorias implementadas:**
  - Busca automatizada via API REST
  - Busca case-insensitive em título e conteúdo
  - Performance esperada: < 100ms (busca literal em PostgreSQL)
- ⚠️ **Riscos residuais:**
  - Busca literal não captura sinônimos ou contexto semântico
  - PLN semântico requer Azure Cognitive Search (roadmap futuro)
  - Taxa de sucesso depende da qualidade da massa de dados

#### Ações Recomendadas
1. ✅ **ALTA:** Executar Simulação 5 para validar performance (P95 < 2s)
2. ✅ **MÉDIA:** Planejar deployment do Azure Cognitive Search (PLN semântico)
3. ✅ **BAIXA:** Definir vocabulário controlado para aumentar taxa de sucesso

**Probabilidade atualizada:** MÉDIA (busca literal funcional, PLN semântico pendente)

---

## 3. Novos Riscos Identificados

### R-05: Limite de Capacidade do PostgreSQL (Pool de Conexões)

#### Descrição
**Risco:** Pool de conexões do PostgreSQL esgota em ~100 usuários simultâneos, causando falha de 57% das requisições.
**Impacto:** ALTO - Sistema fica inutilizável acima de 100 usuários.
**Probabilidade:** ALTA (validado na Simulação 3)

#### Evidência
- **Simulação 3 - Nível 10 (100 usuários):**
  - Taxa de sucesso: 42,9%
  - Erros: 1.143 requisições falharam
  - Causa raiz: Pool de conexões padrão (100 conexões) esgotou

#### Status
🔴 **RISCO ATIVO** (não mitigado)

#### Ações Recomendadas
1. ✅ **URGENTE:** Implementar PgBouncer (connection pooling inteligente)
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
