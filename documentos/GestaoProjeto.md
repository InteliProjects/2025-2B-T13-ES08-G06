<Table>
  <tr>
    <td><a href="https://www.metro.sp.gov.br/"><img src="img/logo-metrosp.png" alt="Metrô SP" border="0" width="120" height="150"></a></td>
    <td>
      <a href="https://www.inteli.edu.br/"><img src="img/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0" width="200" height="80"></a>
    </td>
  </tr>
</Table>


# Nome do Projeto: Arquitetura para Agente de IA – Portfólio de Projetos do Metrô

## Nome do Grupo: Estação JCPB (Grupo 6)

## Integrantes
- [Felipe Zillo](https://www.linkedin.com/in/fernandobertholdo/)
- [Fernando Bertholdo](https://www.linkedin.com/in/fernandobertholdo/)
- [Giacomo Zema](https://www.linkedin.com/in/fernandobertholdo/)
- [Henrique Botti](https://www.linkedin.com/in/fernandobertholdo/)
- [João Guilherme Salomão](https://www.linkedin.com/in/joao-guilherme-salomao/)
- [Lucca Henrique Pereira](https://www.linkedin.com/in/lucca-henrique-pereira/)
- [Vinícius Maciel Flor](https://www.linkedin.com/in/vinicius-maciel-flor/)

---

# Sumário
- [Nome do Projeto: Arquitetura para Agente de IA – Portfólio de Projetos do Metrô](#nome-do-projeto-arquitetura-para-agente-de-ia--portfólio-de-projetos-do-metrô)
  - [Nome do Grupo: Estação JCPB (Grupo 6)](#nome-do-grupo-estação-jcpb-grupo-6)
  - [Integrantes](#integrantes)
- [Sumário](#sumário)
- [1. Introdução](#1-introdução)
- [2. Avaliação das Sprints](#2-avaliação-das-sprints)
  - [2.1 Sprint 1](#21-sprint-1)
    - [2.1.1 Resumo da Sprint](#211-resumo-da-sprint)
    - [2.1.2 Forças e Fraquezas](#212-forças-e-fraquezas)
    - [2.1.3 Ações de Melhoria (verificáveis)](#213-ações-de-melhoria-verificáveis)
    - [2.1.4 Riscos identificados (Sprint 1) e Acompanhamento](#214-riscos-identificados-sprint-1-e-acompanhamento)
    - [2.1.5 Alinhamento com o Escritório de Projetos (PMO)](#215-alinhamento-com-o-escritório-de-projetos-pmo)
  - [2.2 Sprint 2](#22-sprint-2)
    - [2.2.1 Resumo da Sprint](#221-resumo-da-sprint)
    - [2.2.2 Forças e Fraquezas](#222-forças-e-fraquezas)
    - [2.2.3 Ações de Melhoria (verificáveis)](#223-ações-de-melhoria-verificáveis)
    - [2.2.4 Evolução vs Sprint 1](#224-evolução-vs-sprint-1)
    - [2.2.5 Alinhamento com PMO](#225-alinhamento-com-pmo)
  - [2.3 Sprint 3](#23-sprint-3)
    - [2.3.1 Resumo da Sprint](#231-resumo-da-sprint)
    - [2.3.2 Forças e Fraquezas](#232-forças-e-fraquezas)
    - [2.3.3 Ações de Melhoria (verificáveis)](#233-ações-de-melhoria-verificáveis)
    - [2.3.4 Evolução vs Sprint 2](#234-evolução-vs-sprint-2)
    - [2.3.5 Alinhamento com PMO](#235-alinhamento-com-pmo)
  - [2.4 Sprint 4](#24-sprint-4)
    - [2.4.1 Resumo da Sprint](#241-resumo-da-sprint)
    - [2.4.2 Forças e Fraquezas](#242-forças-e-fraquezas)
    - [2.4.3 Ações de Melhoria (verificáveis)](#243-ações-de-melhoria-verificáveis)
    - [2.4.4 Evolução vs Sprint 3](#244-evolução-vs-sprint-3)
    - [2.4.5 Alinhamento com PMO](#245-alinhamento-com-pmo)
  - [2.5 Sprint 5](#25-sprint-5)
    - [2.5.1 Resumo da Sprint](#251-resumo-da-sprint)
    - [2.5.2 Forças e Fraquezas](#252-forças-e-fraquezas)
    - [2.5.3 Ações de Melhoria (verificáveis)](#253-ações-de-melhoria-verificáveis)
    - [2.5.4 Evolução vs Sprint 4](#254-evolução-vs-sprint-4)
    - [2.5.5 Alinhamento com PMO](#255-alinhamento-com-pmo)
- [3. Análise de Riscos](#3-análise-de-riscos)
  - [3.1 Riscos Identificados e Acompanhamento (vivo)](#31-riscos-identificados-e-acompanhamento-vivo)
  - [3.2 Mitigação de Riscos (planos e resultados)](#32-mitigação-de-riscos-planos-e-resultados)
- [4. Análise Post Mortem (preencher na Sprint 5)](#4-análise-post-mortem-preencher-na-sprint-5)
  - [4.1 Sucessos do Projeto](#41-sucessos-do-projeto)
  - [4.2 Oportunidades de Melhoria](#42-oportunidades-de-melhoria)
  - [4.3 Lições Aprendidas](#43-lições-aprendidas)
- [Referências e Evidências](#referências-e-evidências)

---

# 1. Introdução

Este documento registra a **gestão evolutiva do projeto** ao longo do módulo, consolidando:
1) a avaliação de cada sprint; 2) a análise e acompanhamento de riscos; 3) as lições aprendidas e melhorias
contínuas. O objetivo é garantir **consistência de critérios** entre sprints e **evidências objetivas** de evolução,
conforme orientação da professora orientadora.

**Âmbito**
- Este documento cobre gestão de projeto (avaliações, riscos, melhorias).  
- A **gestão de configuração** (GitFlow, convenções, CI/CD, segredos etc.) é detalhada em `GestaoConfiguracao.md`.
- O **planejamento da Sprint 2** (tasks com métrica T‑shirt) será feito e mantido no **Trello** do grupo; aqui
registramos apenas o *link* e o racional das decisões.

**Critérios e Métricas consistentes (mantidos em todas as sprints)**
- **Comunicação e colaboração:** presença/qualidade em dailies e reviews; clareza de combinações; rapidez de feedback.
- **Qualidade de commits/PRs:** granularidade, escopos pequenos, mensagens significativas, PRs com descrição/Checklist.
- **Cumprimento de DoR/DoD:** entrada clara (DoR) e saída verificável (DoD) por artefato/tarefa.
- **Documentação e rastreabilidade:** atualização de docs (`documentos/*.md`), referências a PRs/Trello, anexos e prints.
- **Riscos e mitigação:** identificação precoce, plano de ação, *owner* e acompanhamento por sprint.
- **Aderência ao PMO/critérios da banca:** alinhamento com o Escritório de Projetos e as rubricas do módulo.

> **Como ler a avaliação:** Cada sprint repete estes critérios e mostra **evidências** (links/prints), além de **comparar a evolução** 
> em relação à sprint anterior (manter os mesmos critérios é essencial para mostrar evolução de fato).

---

# 2. Avaliação das Sprints

## 2.1 Sprint 1

### 2.1.1 Resumo da Sprint
- **Foco:** Definição do contexto de negócio/PMO e início da documentação arquitetural; mapeamento de RNFs; análise inicial de riscos.
- **Principais entregas (evidências):**
  - Documento `Projeto.md` com: visão de negócio (2.1), volumes/indicadores operacionais, RNFs (4.1) e estrutura de simulação (3.1/3.2).  
    _Referência:_ PRs e commits da Sprint 1.
  - Matriz/descrição de riscos com oportunidades de melhoria de SLAs.  
    _Referência:_ PR com “riscos e oportunidades de SLA” + imagem `matriz de risco.png` (adicione links).
  - Introdução e background do documento do projeto (glossário/termos e motivação).

> **Observação:** O plano de tasks T‑shirt da Sprint 2 será mantido no **Trello** (link nesta seção assim que publicado).

### 2.1.2 Forças e Fraquezas
**Forças**
- Entregas técnicas **consistentes** na documentação do sistema atual e requisitos arquiteturais (RNFs).  
- Boa base de **riscos iniciais** e **volumes operacionais** que suportam decisões arquiteturais.
- Estrutura de **simulação** planejada para avaliar atributos de qualidade.

**Fraquezas**
- **Gestão de projeto** ainda sem critérios registrados desde o dia 1 (ausência de baseline comparável).  
- **Rotina de comunicação** (dailies/artefatos de reunião) com registros parciais. Nem todos os membros têm sido proativos e sempre presentes nos rituais, algumas informações se perdem.
- **Trello** não presente na Sprint, e tivemos que  fazer um acompanhamento de tasks improvisando (falta de links cruzados e DoR/DoD por tarefa).
- **Dúvidas** quanto ao que deverá ser entregue na Sprint 5 dificulta a estruturação da base.

### 2.1.3 Ações de Melhoria (verificáveis)
| Ação | Critério impactado | Responsável | Evidência esperada | Prazo |
|---|---|---|---|---|
| Padronizar e registrar critérios (esta lista) | Consistência/avaliação | PO / Scrum Master | Seção 1 deste doc + uso nas sprints seguintes | Imediato |
| Instituir dailies com pauta e *notes* | Comunicação | SM | Nova ata a cada daily | Sprint 2 |
| PR checklist e DoD por tipo de artefato | Qualidade de PR/DoD | Todos | Template de PR + DoD por artefato | Sprint 2 |
| Trello | Rastreabilidade | Todos | Cards com links de PR e PR com link do card | Sprint 2 |
| Quadro de riscos vivo | Riscos | Todos / PO | Tabela 3.1 atualizada por sprint | Revisada e atualizada no começo e fim de toda sprint |

### 2.1.4 Riscos identificados (Sprint 1) e Acompanhamento
- **R‑01 Disponibilidade/Performance** — risco de degradação sob pico de acesso; _mitigação inicial:_ cenários de simulação e *stress tests* planejados.
- **R‑02 Confidencialidade/Compliance** — restrições do ecossistema Microsoft e não repúdio; _mitigação:_ trilhas de auditoria e políticas de acesso.
- **R‑03 Qualidade dos dados** — erro humano no input e inconsistência de listas; _mitigação:_ validações, automações e checklists de entrada.
- **R‑04 Integração** — fragilidade em fluxos entre SharePoint/Power BI/Automate; _mitigação:_ contratos de integração e monitoramento.

> Ver Tabela 3.1 para o formato completo de acompanhamento (probabilidade, impacto, dono, status e evidências).

### 2.1.5 Alinhamento com o Escritório de Projetos (PMO)
- A documentação segue a orientação de **evidência mensurável**, rastreável e com **consistência** de critérios.
- O planejamento da **Sprint 2** com **T‑shirt** ficará no **Trello** (board do grupo), e **este documento** guarda o racional, decisões e evidências de avaliação.

---

## 2.2 Sprint 2

### 2.2.1 Resumo da Sprint
- **Foco:** Estruturação técnica da arquitetura do sistema (níveis C1–C2), consolidação dos requisitos não funcionais e criação do ambiente de documentação e rastreabilidade de artefatos (Trello + PRs).  
- **Principais entregas (evidências):**  
  - Diagramas **C1 e C2** no padrão C4 Model, representando o contexto e a estrutura técnica do **Sistema de Gestão Inteligente de Portfólio (SGIPM)**.  
  - Tabela de **RNFs vulneráveis e priorizados**, conectada à ISO 25010 e RM-ODP (segurança, disponibilidade, rastreabilidade e interoperabilidade).  
  - Criação e utilização efetiva do **Trello** como ferramenta de rastreabilidade (cards vinculados a PRs e critérios DoR/DoD).  
  - Registro de **dailies e atas semanais**, fortalecendo a comunicação interna e o acompanhamento do progresso técnico.  

---

### 2.2.2 Forças e Fraquezas  

**Forças**  
- **Alinhamento técnico sólido**: o time estruturou de forma consistente os containers e integrações entre Power BI, Automate e Azure AI, conforme restrições corporativas da Power Platform (apenas ideia arquitetural).
- **Evolução metodológica**: os critérios de DoR/DoD passaram a ser aplicados em PRs e revisões, melhorando a qualidade das entregas.  
- **Organização e rastreabilidade**: o Trello centralizou fluxos e permitiu relacionar PRs e artefatos com clareza, reduzindo perdas de contexto.  
- **Documentação arquitetural consistente**: as decisões técnicas e diagramas evoluíram com base na arquitetura sustentável descrita no documento corporativo.  

**Fraquezas**  
- **Integração prática ainda limitada**: a arquitetura conceitual foi definida, mas a configuração real de pipelines e automações ainda não foi iniciada.  
- **Cobertura parcial de testes**: faltam cenários simulados para avaliar disponibilidade e performance sob múltiplos acessos.  
- **Dependência de dados internos**: o uso de datasets do Power BI e listas SharePoint reais depende da equipe de TI do Metrô, o que impacta o avanço do ambiente de teste.  
- **Documentação visual**: os diagramas (C2) ainda carecem de ajustes estéticos e hierárquicos para leitura fluida (excesso de sobreposição).  

---

### 2.2.3 Ações de Melhoria (verificáveis)

| Ação | Critério impactado | Evidência esperada | Prazo |
|---|---|---|---|
| Padronizar diagramas (C3–C4) em Draw.io | Clareza técnica | Diagramas C3 e C4 revisados e publicados | Sprint 3 |
| Implementar simulação de acessos simultâneos (fila e prioridades) | Disponibilidade / Desempenho | Relatório com TR e logs simulados | Sprint 3 |
| Criar scripts para automação de logs (Power Automate) | Rastreabilidade | Flow funcional e vinculado a SharePoint | Sprint 3 |
| Ampliar documentação de integração Azure AI ↔ Power BI | Interoperabilidade | Seção 3.2 atualizada com fluxos | Sprint 3 |
| Checklist de PR revisado com critérios de arquitetura | Governança técnica | Template PR revisado com DoR/DoD aplicados | Sprint 3 |

---

### 2.2.4 Evolução vs Sprint 1

| Aspecto | Sprint 1 | Sprint 2 | Evolução |
|---|---|---|---|
| **Pontualidade** | Acompanhamento informal, sem Trello | Organização e controle via Trello | Melhorou |
| **Divisão de tarefas** | Distribuição manual | Cards com T-shirt sizes e DoR/DoD definidos | Claridade |
| **Comunicação** | Dailies inconsistentes | Dailies com pauta fixa e ata registrada | Mais coesão |
| **Documentação técnica** | Somente base textual | Diagramas C1–C2 + RNFs priorizados | Expansão |
| **Gestão de riscos** | Riscos iniciais levantados | Riscos revisados e reclassificados (probabilidade/impacto) | Evolução |
| **Revisões (PRs)** | Sem checklist padrão | Checklists ativos e validações cruzadas | Maturidade |
| **Integração com PMO** | Contexto e RNFs descritos | Arquitetura alinhada ao PMO corporativo e Microsoft stack | Consolidação |

---

### 2.2.5 Alinhamento com PMO  
- A documentação da Sprint 2 manteve o foco na **gestão de arquitetura sustentável**, respeitando **restrições de compliance e confidencialidade** do ecossistema Microsoft.  
- A equipe evoluiu a aderência aos **requisitos corporativos** descritos no documento “Plataforma Tecnológica Metrô” (uso controlado de Power Automate, AI Builder e Copilot Studio).  
- As decisões técnicas priorizaram **resiliência, rastreabilidade e eficiência operacional**, pilares do PMO do Metrô conforme metas estratégicas de 2025.  
- O **Trello da Sprint 2** evidencia o uso de critérios de DoR/DoD e rastreabilidade PR ↔ Card.  


### Conclusão da Sprint 2
A Sprint 2 representou a **transição entre o diagnóstico e a consolidação da arquitetura técnica**, com forte ênfase na padronização de artefatos, na clareza documental e no alinhamento com as diretrizes corporativas do Metrô e Microsoft Power Platform. O grupo demonstrou maturidade crescente na gestão e integração das entregas, e prepara a base técnica para as próximas sprints de **simulação, automação e validação de desempenho**.

---

## 2.3 Sprint 3
> **Nota:** Manter a mesma estrutura de avaliação e comparação com a sprint imediatamente anterior.

### 2.3.1 Resumo da Sprint
- _Foco, entregas e PRs._

### 2.3.2 Forças e Fraquezas
- **Forças:** _…_
- **Fraquezas:** _…_

### 2.3.3 Ações de Melhoria (verificáveis)
- _Tabela com ações, responsáveis e prazos._

### 2.3.4 Evolução vs Sprint 2
- _Comparação dos mesmos critérios, destacando aprendizados e ganhos._

### 2.3.5 Alinhamento com PMO
- _Notas sobre aderência e evidências._

---

## 2.4 Sprint 4
> **Nota:** Manter os mesmos critérios e estrutura.

### 2.4.1 Resumo da Sprint
- _Foco, entregas e PRs._

### 2.4.2 Forças e Fraquezas
- **Forças:** _…_
- **Fraquezas:** _…_

### 2.4.3 Ações de Melhoria (verificáveis)
- _Tabela com ações, responsáveis e prazos._

### 2.4.4 Evolução vs Sprint 3
- _Comparação dos mesmos critérios._

### 2.4.5 Alinhamento com PMO
- _Notas e evidências._

---

## 2.5 Sprint 5
> **Nota:** Manter os mesmos critérios e estrutura.

### 2.5.1 Resumo da Sprint
- _Foco, entregas e PRs._

### 2.5.2 Forças e Fraquezas
- **Forças:** _…_
- **Fraquezas:** _…_

### 2.5.3 Ações de Melhoria (verificáveis)
- _Tabela com ações, responsáveis e prazos._

### 2.5.4 Evolução vs Sprint 4
- _Comparação dos mesmos critérios._

### 2.5.5 Alinhamento com PMO
- _Notas e evidências._

---

# 3. Análise de Riscos

## 3.1 Riscos Identificados e Acompanhamento (vivo)
> **Formato de acompanhamento por sprint** — manter esta tabela atualizada a cada review.

| ID | Risco | Categoria | Prob. | Impacto | Severidade | Mitigação | Dono | Status | Evidências |
|---|---|---|---|---|---|---|---|---|---|
| R‑01 | Degradação sob pico de acesso | Disponibilidade/Perf. | _M_ | _A_ | _A_ | Cenários de simulação e *stress test* | Nome | Em curso | [Seção 3.2.1 - Cenários S1 e S2](../documentos/Projeto.md#32-modelagem-comportamental-e-simulação-dos-rnfs) + [Seção 3.1.3 - Pipeline de requisições](../documentos/Projeto.md#313-estrutura-e-conexões-entre-os-elementos) |
| R‑02 | Vazamento/uso indevido de dados | Segurança/Compliance | _B_ | _A_ | _A_ | Controles de acesso, auditoria, não repúdio | Nome | Planejado | [Seção 2.2 - Riscos de Conformidade](../documentos/Projeto.md#22-riscos-e-oportunidades) + [Seção 2.2 - Oportunidades Segurança](../documentos/Projeto.md#oportunidades-de-melhoria-dos-slas) |
| R‑03 | Inconsistência de dados | Qualidade de dados | _M_ | _M_ | _M_ | Validações/automação de entrada | Nome | Em curso | [Seção 2.1 - Fluxos Principais](../documentos/Projeto.md#fluxos-principais-do-portfólio) + [Seção 2.2 - Vulnerabilidades](../documentos/Projeto.md#vulnerabilidades-e-taxas-de-incidentes-em-processos-manuais) |
| R‑04 | Fragilidade de integração | Integração | _M_ | _M_ | _M_ | Contratos/monitoramento | Nome | Em curso | [Seção 2.2 - Riscos Técnicos](../documentos/Projeto.md#riscos-técnicos) + [Seção 4.1.3.1 - Camadas Arquiteturais](../documentos/Projeto.md#411-estrutura-e-conexões-do-modelo) |
| … | … | … | … | … | … | … | … | … | … |

> **Legenda:** Probabilidade (B=Baixa, M=Média, A=Alta). Impacto (B/M/A). Severidade calculada conforme matriz acordada com o PMO.

## 3.2 Mitigação de Riscos (planos e resultados)
> Foco em ações de **alto retorno (ROI)**, baixo‑médio esforço e aderentes ao ecossistema Microsoft/Power Platform e Azure. Cada item traz passos práticos, custos aproximados e benefícios esperados com KPIs para verificação.

### 3.2.0 Resumo de priorização (alto retorno)

| Ação | Risco(s) alvo | Esforço | Custo estimado | Benefício esperado | Prioridade |
|---|---|---|---|---|---|
| Observabilidade SRE (App Insights + Azure Monitor) c/ alertas | R‑01, R‑04 | S | R$ 0–800/mês | ↓ MTTR 30–50%, ↑ SLO | P0 |
| Timeouts/Retry/Circuit Breaker nas integrações | R‑01, R‑04 | M | R$ 0 (dev) | ↓ falhas transitórias 40–70% | P0 |
| IAM: MFA + Princípio do Menor Privilégio | R‑02 | S | R$ 0 | ↓ risco de acesso indevido | P0 |
| Gestão de Segredos (Azure Key Vault) | R‑02 | S | R$ 100–400/mês | ↓ risco de vazamento de credenciais | P0 |
| Validações de entrada (formularios/listas) | R‑03 | S | R$ 0 | ↓ inconsistência 30–60% | P1 |
| Backup/retentiva + teste de restore | R‑01, R‑03 | M | R$ 100–600/mês | Recuperação em horas (RTO/RPO) | P1 |
| Testes de contrato + monitoramento de integrações | R‑04 | M | R$ 0–300/mês | ↓ quebras de integração | P1 |

---

### 3.2.1 R‑01 Disponibilidade/Performance — degradação sob picos

| Ação | Passos de implementação | Custo estimado | Benefício esperado | Prazo | KPI |
|---|---|---|---|---|---|
| Observabilidade SRE (Application Insights + Azure Monitor) | 1) Habilitar App Insights em apps/flows; 2) Criar dashboards (latência, taxa de erro, saturação); 3) Alertas por SLO (p95 latência, disponibilidade); 4) Runbooks de incidentes | R$ 0–800/mês (consumo) | ↓ MTTR 30–50%; maior visibilidade de gargalos | 1–2 sem | MTTR, p95 latência, taxa de erro |
| Timeouts, Retries com Exponencial Backoff e Circuit Breaker | 1) Padronizar timeouts por integração; 2) Implementar retry idempotente; 3) Circuit breaker para dependências instáveis | R$ 0 (desenvolvimento) | ↓ falhas transitórias 40–70%; ↑ resiliência | 1–2 sem | Erros 5xx/timeout por integração |
| Autoescalonamento e Limites | 1) Configurar autoscale em App Service/Functions; 2) Definir limites de consumo (throttling); 3) Teste de stress | R$ 0–500/mês (var. carga) | ↑ disponibilidade sob pico; custo elástico | 2–3 sem | Disponibilidade, custo por uso |
| Cache/CDN (quando aplicável) | 1) Habilitar cache de respostas estáveis; 2) CDN/Azure Front Door; 3) Compressão e caching headers | R$ 100–600/mês | ↓ latência; ↓ carga em backend | 2–4 sem | Latência média, acertos de cache |
| Backups e Teste de Restore | 1) Políticas de backup; 2) Testes trimestrais de restore; 3) Runbook de DR | R$ 100–600/mês | RTO<8h; RPO<24h | 2–3 sem | Tempo de restore, sucesso de testes |

---

### 3.2.2 R‑02 Confidencialidade/Compliance — acesso e não repúdio

| Ação | Passos de implementação | Custo estimado | Benefício esperado | Prazo | KPI |
|---|---|---|---|---|---|
| IAM com MFA e Menor Privilégio | 1) Habilitar MFA (AAD); 2) Revisar grupos/roles; 3) Segregar ambientes (dev/test/prod) | R$ 0 | ↓ risco de credencial comprometida | 1 sem | % contas com MFA; acessos negados corretos |
| Gestão de Segredos (Azure Key Vault) | 1) Migrar segredos para Key Vault; 2) Rotacionar chaves; 3) Acesso via MSI | R$ 100–400/mês | ↓ vazamento de segredos; auditoria | 1–2 sem | Segredos fora de código; eventos de acesso |
| Criptografia e Trilhas de Auditoria | 1) TLS em trânsito; 2) Criptografia em repouso; 3) Logs imutáveis (Log Analytics) | R$ 100–500/mês | Não repúdio; conformidade LGPD | 2–3 sem | % tráfego TLS; auditorias sem não conformidade |
| WAF/Proteções de Borda | 1) Azure WAF/Front Door; 2) Regras OWASP; 3) Rate limiting | R$ 200–800/mês | ↓ superfície de ataque | 3–4 sem | Incidentes de segurança bloqueados |

---

### 3.2.3 R‑03 Qualidade dos Dados — erro humano e inconsistência

| Ação | Passos de implementação | Custo estimado | Benefício esperado | Prazo | KPI |
|---|---|---|---|---|---|
| Validações de Entrada | 1) Regras em formulários (Power Apps/SharePoint); 2) Máscaras e tipos; 3) Campos obrigatórios | R$ 0 | ↓ inconsistência 30–60% | 1–2 sem | Taxa de rejeição na entrada; erros por campo |
| Regras de Negócio Centralizadas | 1) Camada de validação compartilhada; 2) Automação de checagem (Power Automate) | R$ 0–100/mês | Dados coerentes entre fluxos | 2–3 sem | Número de inconsistências por integração |
| Scorecards de Qualidade + Reconciliação | 1) Métricas (completude, unicidade); 2) Relatórios Power BI; 3) Reconciliação periódica | R$ 0–200/mês | Visibilidade e ação pró‑ativa | 3–4 sem | Índice de qualidade > 95% |
| Versionamento e Trilhas de Alteração | 1) Histórico de alterações; 2) Rollback de registros críticos | R$ 0–150/mês | Rastreabilidade e reversão rápida | 3–4 sem | Tempo de correção de dados |

---

### 3.2.4 R‑04 Integração — fragilidade entre sistemas

| Ação | Passos de implementação | Custo estimado | Benefício esperado | Prazo | KPI |
|---|---|---|---|---|---|
| Contratos de Integração e Versionamento | 1) Schemas/contratos (OpenAPI/JSON Schema); 2) Versionar APIs; 3) Depreciação controlada | R$ 0 | ↓ quebras por mudança | 2 sem | Falhas por incompatibilidade |
| Fila/Assíncrono com DLQ | 1) Azure Service Bus/Queues; 2) Retry e DLQ; 3) Idempotência | R$ 100–400/mês | Isola picos e falhas | 3–4 sem | Mensagens em DLQ; tempo de processamento |
| Testes de Contrato/Consumer‑Driven | 1) Pact/contratos; 2) Pipeline CI | R$ 0–300/mês | Detecta quebra cedo | 2–3 sem | Quebras detectadas em CI |
| Observabilidade ponta‑a‑ponta | 1) Correlation IDs; 2) Logs distribuidos; 3) Dashboard de fluxo | R$ 0–200/mês | Diagnóstico rápido | 2–3 sem | Tempo para causa‑raiz |

---

### 3.2.5 Roadmap de execução priorizado

- Semana 1–2 (P0 – alto ROI): Observabilidade + alertas; Timeouts/Retry/Circuit Breaker; IAM com MFA; Key Vault; Validações simples de entrada.
- Semana 3–4 (P1): Backups e teste de restore; Contratos de integração + testes de contrato; Fila/DLQ para integrações críticas.
- Semana 5–6 (P1/P2): Autoescalonamento e limites; Cache/CDN/WAF quando aplicável; Scorecards de qualidade de dados.
- Contínuo: Revisão mensal de riscos, ajuste de SLOs/alertas e exercícios de DR.

---

### 3.2.6 Resultados medidos
- Registrar mensalmente: disponibilidade (%), MTTR, p95 de latência, incidentes de segurança, índice de qualidade de dados, falhas de integração por contrato.
- Meta inicial: MTTR < 2h; disponibilidade ≥ 99,5%; p95 < 2s em operações críticas; zero segredos em código; score de dados ≥ 95%.

### 3.2.7 Aprendizados
- Retroalimentar as decisões de arquitetura e critérios de DoR/DoD com os achados (ex.: novos limites de tempo, validações necessárias).
- Atualizar runbooks após cada incidente e revisar alertas para evitar tanto alarmes falsos quanto lacunas de detecção.

---

# 4. Análise Post Mortem (preencher na Sprint 5)

## 4.1 Sucessos do Projeto
- _O que funcionou muito bem? (processo, técnica, colaboração, valor entregue ao parceiro)_
- _Exemplos e evidências (PRs, métricas, prints)._

## 4.2 Oportunidades de Melhoria
- _O que poderia ter sido melhor? (planejamento, comunicação, qualidade técnica)_
- _Propostas concretas para próximos ciclos._

## 4.3 Lições Aprendidas
- _Padrões e anti‑padrões observados; decisões que deram certo/errado e por quê._
- _Recomendações para times futuros que evoluírem este sistema._

---

# Referências e Evidências
- **Projeto (documentação):** `documentos/Projeto.md` (seções de RNFs, volumes operacionais, simulação, riscos).
- **Gestão de Configuração:** `documentos/GestaoConfiguracao.md`.
- **Planejamento (Sprint 2 T‑shirt):** _Link do Board do Trello_
- **PRs e Commits relevantes:** _Links dos PRs mergeados por sprint_

