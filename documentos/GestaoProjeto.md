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
> **Nota:** Preencher ao final da Sprint 2 com a mesma estrutura e critérios da Sprint 1.

### 2.2.1 Resumo da Sprint
- _Descrição do foco, entregas principais e links para PRs/artefatos._

### 2.2.2 Forças e Fraquezas
- **Forças:** _…_
- **Fraquezas:** _…_

### 2.2.3 Ações de Melhoria (verificáveis)
- _Tabela repetindo o mesmo formato da 2.1.3, com ações, responsáveis e prazos._

### 2.2.4 Evolução vs Sprint 1
- _Comparar indicadores e critérios (comunicação, PRs, DoR/DoD, documentação, riscos). Mostrar evolução qualitativa/quantitativa._

### 2.2.5 Alinhamento com PMO
- _Evidências de aderência à rubrica e critérios de avaliação; link para o Trello com T‑shirt._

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
- **Plano de mitigação por risco:** ações, marcos, responsáveis, datas e resultado esperado.
- **Resultados medidos:** registre o efeito da mitigação (ex.: redução de incidentes, melhoria de tempo de resposta).
- **Aprendizados:** o que ajustar para a sprint seguinte.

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

