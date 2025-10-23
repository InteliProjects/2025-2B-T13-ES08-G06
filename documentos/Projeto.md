<Table>
  <tr>
    <td><a href= "https://www.metro.sp.gov.br/"><img src="img/logo-metrosp.png" alt="Centro Paula Souza" border="0"></td>
    <td>
      <a href= "https://www.inteli.edu.br/"><img src="img/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
    </td>
  </tr>
</table>

# Nome do Projeto: <nome do projeto>

## Nome do Grupo: <nome do grupo>

## Integrantes:

- <a href="https://www.linkedin.com/in/username/">Nome</a>
- <a href="https://www.linkedin.com/in/username/">Nome</a>
- <a href="https://www.linkedin.com/in/username/">Nome</a>
- <a href="https://www.linkedin.com/in/username/">Nome</a>
- <a href="https://www.linkedin.com/in/username/">Nome</a>
- <a href="https://www.linkedin.com/in/username/">Nome</a>
- <a href="https://www.linkedin.com/in/username/">Nome</a>
- <a href="https://www.linkedin.com/in/username/">Nome</a>

# Sumário
Incluir Sumário

# Projeto · Módulo 08 – Arquitetura Digital Segura e Tolerante a Falhas

---

# 1. Introdução

## 1.1 Termos e Abreviações
_(Liste e defina siglas, termos técnicos e nomenclaturas utilizadas no projeto.)_

## 1.2 Contexto e Motivação
_(Descreva o contexto do parceiro, o problema identificado e a motivação para o desenvolvimento da solução.)_

## 1.3 Objetivo
_(Apresente o objetivo geral e os objetivos específicos do projeto.)_

---

# 2. Descrição do Sistema Atual

## 2.1 Visão Geral e Contexto de Negócio
_(Descreva o sistema atual sob a ótica arquitetural e de negócio, destacando seus pontos fortes e oportunidades de melhoria.)_

### Business Drivers e Finalidade Baseada em Dados
- **Setor de aplicação:** _(Informe o(s) setor(es) ou domínio(s) de atuação do sistema.)_
- **Adição de valor:** _(Explique como o sistema agrega valor ao negócio ou aos usuários.)_
- **Processos de negócio e fluxos críticos suportados:**  
  _(Descreva os fluxos de negócio suportados e o papel do sistema nesses fluxos. Inclua diagramas, fluxogramas ou tabelas se necessário.)_
- **Volumes operacionais:**  
  _(Informe dados quantitativos como número de usuários, transações, registros, incidentes ou falhas relevantes.)_
- **Estratégias de crescimento:**  
  _(Explique planos ou estratégias de evolução do sistema frente aos desafios identificados.)_

---

## 2.2 Riscos e Oportunidades
_(Identifique riscos e oportunidades associados ao sistema atual, considerando aspectos técnicos, de negócio e legais.)_

### Matriz de Riscos
_(Insira aqui uma tabela com probabilidade × impacto dos riscos identificados.)_

### Riscos ligados ao sistema
_(Liste vulnerabilidades técnicas, de negócio ou de conformidade legal observadas no sistema.)_

### Oportunidades de melhoria dos SLAs
_(Descreva possibilidades de aprimorar níveis de serviço, incluindo segurança, disponibilidade, desempenho e tolerância a falhas.)_

---

# 3. Visão de Modelo Comportamental (Simulação do Sistema Atual)

Esta seção deve apresentar a **modelagem comportamental** do sistema atual e os **experimentos de simulação** realizados para observar seu comportamento frente a cenários críticos, especialmente aqueles relacionados a **Requisitos Não Funcionais (RNFs)**, como desempenho, segurança, privacidade e tolerância a falhas.

---

## 3.1 Estrutura Estática do Modelo
_(Apresente os elementos e parâmetros da simulação, evidenciando como o modelo representa o comportamento do sistema atual.)_

### 3.1.1 Tipos de Acesso e Contexto Operacional

O sistema do Metrô possui **dois tipos distintos de acesso**, cada um com características e exigências próprias em termos de carga, segurança e disponibilidade:

| Tipo de Acesso | Público-Alvo | Características | RNFs mais impactados |
|----------------|---------------|-----------------|----------------------|
| **1. Acesso Interno** | Colaboradores e gestores do Metrô-SP | Ambiente autenticado; uso controlado; até ~500 usuários simultâneos; operações administrativas e de gestão de projetos. | **Rastreabilidade**, **Segurança** e **Integridade dos dados**. |
| **2. Acesso Público** | Cidadãos e sociedade civil | Consulta aberta de documentos; alto volume de acessos em horários de pico; comportamento imprevisível. | **Disponibilidade**, **Desempenho** e **Usabilidade da busca**. |

Essas distinções afetam diretamente a modelagem dos cenários de simulação.  
O **acesso público** tende a apresentar picos de requisições significativamente maiores, especialmente durante períodos de divulgação de novos projetos ou relatórios.  
Já o **acesso interno** tem menor variação de carga, mas exige rastreabilidade e segurança mais rigorosas.

---

### 3.1.2 Elementos do sistema envolvidos nos RNFs selecionados

- **RNF 1 — Disponibilidade (Confiabilidade):**  
  - Traffic Manager / Azure Load Balancer; health checks (5 s); circuit breaker (abre com 50 % de falhas em 30 s); ambiente multi-AZ; replicação assíncrona (RPO 15 min); autoscaling com mínimo de 2 pods por zona.  
  - **Níveis simulados:** AS-IS (única zona, sem redundância) × TO-BE (multi-AZ com failover automático).  
  - **Métricas:** uptime, MTTR, janelas de indisponibilidade e backlog durante failover.  

- **RNF 2 — Escalabilidade e Desempenho (Eficiência):**  
  - API Gateway → Service Bus (fila) → workers (pods) com threads; Redis (cache 60–80 %); CDN de estáticos.  
  - **Níveis simulados:** c pods ∈ {2, 4, 8}; w threads/pod ∈ {4, 8}; picos variam conforme o tipo de acesso:  
    - **Interno:** até 500 usuários (~200 req/s).  
    - **Público:** acesso público (~2000–4000 req/s).  
  - **Métricas:** throughput (req/s), latência p50/p95/p99, Wq (fila) e timeouts.  

- **RNF 3 — Rastreabilidade / Auditabilidade (Segurança):**  
  - Serviço de auditoria append-only com hash (SHA-256); carimbo temporal; RBAC/ABAC; banco dedicado replicado.  
  - **Níveis simulados:** 1k, 5k e 10k eventos/min com perda de rede de 0,5–1 %.  
  - **Métricas:** cobertura de log, latência p95 de escrita, taxa de reprocesso e detecção de adulteração.  

- **RNF 4 — Usabilidade e Busca Inteligente (PLN):**  
  - Mecanismo híbrido (keyword + semântico); índice de embeddings; curadoria de sinônimos; telemetria de busca.  
  - **Níveis simulados:** coleções de 50k e 250k documentos; cold-start × cache aquecido.  
  - **Métricas:** tempo até o 1º resultado (p95), sucesso na 1ª busca, cliques/tarefa e abandono.  

---

### 3.1.3 Estrutura e conexões entre os elementos

- **Pipeline de requisições:**  
  - **Entradas λ(t):** 
    - **Interno:** base 100 req/s; picos de 200 req/s entre 10 h e 16 h.  
    - **Público:** base 500 req/s; picos de 2000–4000 req/s; jitter ± 10 %.  

  - **Processamento:** API Gateway → fila (Service Bus) → c pods × w threads. Tempos de serviço log-normal: 
    - Document ≈ 60 ms (σ 20);
    - Search keyword ≈ 80 ms; 
    - Semântico ≈ 120 ms (com cache 45–60 ms);
    - Timeout 300 ms; 
    - DLQ em estouro; 
    - Circuit-breaker abre com 50 % de falhas em 30 s (meia-vida 60 s).  

  - **Saídas:** throughput, latência p95/p99, Wq, timeouts e tamanho médio de fila.  

- **Fluxo de consultas e ataques (privacidade):**  
  - 2–5 % de consultas maliciosas (SQLi, scraping, authZ-bypass) com bursts às 12 h e 18 h.  

  - WAF (detecção 99 %, FP 0,3 %) → AuthN (OIDC) → ABAC → Audit → Search.  

  - **Métricas:** consultas seguras, bloqueadas, incidentes (FN) e latência por classe.  

- **Auditoria append-only:**  
  - 1k – 10k eventos/min; perda de rede 0,5–1 %; buffer → escrita assíncrona em batch (10–50) → hashing encadeado → replicação.  

  - **Saídas:** cobertura 100 %, p95 de escrita < 50 ms, reprocessos e provas de imutabilidade.  

- **Disponibilidade / failover:**  
  - Falha de nó (1/100 h), falha de zona (1/1000 h), manutenção (15 min/mês).  

  - Health-checks (5 s), promoção automática (RTO ≤ 30 min), redistribuição de tráfego.  

  - **Saídas:** MTTR, perda de throughput, SLO mensal e error-budget.  

- **Parâmetros-resumo TO-BE:** 
  - c pods = 4 (→ escala automática até 12–16 em pico público);  
  - w threads/pod = 8; 
  - timeout 3 s; 
  - fila máx 10k; 
  - cache-hit 70 %; 
  - pico público 2000–4000 req/s por 20 min.  

---

## 3.2 Modelagem Comportamental e Simulação dos RNFs

### 3.2.1 Cenários de simulação
  - **S1: Pico controlado de acessos (RNF: Desempenho / Disponibilidade):**  
    - Simula o acesso **público** simultâneo (λ ≈ 2000–4000 req/s).  
    - Objetivo: comparar throughput, latência p95/p99 e timeouts entre AS-IS × TO-BE.  
  - **S2: Falha de zona durante pico (RNF: Disponibilidade):**  
    - Simula falha de uma zona em meio ao pico público.
    - Objetivo: medir MTTR efetivo, backlog máximo e SLO.  
  - **S3: Tráfego misto com ataques (RNF: Segurança / Auditabilidade + Desempenho):**  
    - Simula o uso combinado (interno + público) com 5 % de requisições maliciosas em bursts.  
    - Objetivo: avaliar taxa de bloqueio, incidentes (FN) e impacto na latência.  
  - **S4: Busca híbrida em coleção grande (RNF: Usabilidade / PLN + Desempenho):**  
    - Simula o comportamento de busca no acesso **público** com 250k documentos.  
    - Objetivo: medir tempo até 1º resultado (p95) e sucesso na 1ª busca, considerando cold-start × cache aquecido.  
  - **S5: Auditoria sob carga com perda de rede (RNF: Auditabilidade / Integridade):**  
    - Simula o acesso **interno**, com 10k eventos/min por 15 min e perda de rede de 1 %.  
    - Objetivo: avaliar cobertura de log, p95 de escrita e imutabilidade.  

---

### 3.2.2 Dados e evidências
  - Registros de simulação salvos em `/documentos/simulacao/dados-cenarios.csv` (séries temporais) e `/documentos/simulacao/metricas-resumo.csv` (KPIs por cenário).  
  - Gráficos esperados: linhas (λ, throughput, backlog); boxplots (latências); barras (consultas seguras/bloqueadas); séries temporais (cobertura de log).  

  - **KPIs planejados por cenário:**  
    - **S1:** throughput, p95/p99, Wq, timeouts, DLQ.  
    - **S2:** MTTR, perda de throughput, backlog máx, SLO, error-budget.  
    - **S3:** % bloqueio (WAF/ABAC), % incidentes (FN), latência p95 por classe.  
    - **S4:** p95 1º resultado, sucesso 1ª busca, cliques/tarefa.  
    - **S5:** cobertura de log, p95 escrita, reprocessos, verificação de hash.  

  - **Critérios de aceitação (TO-BE):**  
    - Disponibilidade ≥ 99,9 %; MTTR ≤ 30 s em falha de zona; p95 ≤ 300 ms em pico; timeouts ≤ 1 %.  
    - Bloqueio de ataques ≥ 99 %; FN ≤ 0,1 %.  
    - Cobertura de auditoria 100 %; p95 escrita ≤ 50 ms.  
    - Sucesso na 1ª busca ≥ 90 %; p95 ≤ 450 ms (250k docs).  

---

### Tabela de traço (RNF × Cenários × Métricas)

<div align="center">

| RNF | Cenários | Principais métricas |
| --- | --- | --- |
| Disponibilidade | S1, S2 | uptime, MTTR, perda de throughput, backlog, error-budget |
| Desempenho / Escalabilidade | S1, S2, S4 | throughput, p95/p99, Wq, timeouts, p95 1º resultado |
| Rastreabilidade / Auditabilidade | S3, S5 | cobertura de log, p95 escrita, reprocessos, tamper-evidence |
| Usabilidade / Busca Inteligente | S4 | sucesso 1ª busca, p95 1º resultado, cliques/tarefa, abandono |

</div>

---

**Plano de execução (somente planejamento):**  
  1. Preparar dados de entrada (curvas λ(t) específicas para acessos interno e público, corpus de documentos, consultas, operações CRUD e perfis de ataque).  
  2. Parametrizar o simulador (c pods, w threads, timeout, fila máx, cache-hit).  
  3. Executar cenários AS-IS × TO-BE e coletar KPIs.  
  4. Gerar gráficos (linhas, boxplots, barras, séries temporais).  
  5. Comparar com as metas e documentar conclusões por RNF.  

---


## 3.3 Consolidação dos Resultados da Simulação
_(Apresente uma análise integrada dos resultados obtidos nas simulações, destacando os principais achados e implicações para a arquitetura do sistema.)_

---

# 4. Arquitetura do Sistema Novo – Especificação de Requisitos

Esta seção descreve a **evolução do sistema** a partir da análise do estado atual, detalhando os **requisitos funcionais e não funcionais** (com base nas normas ISO/IEC 25010 e ISO/IEC 10746).  
O objetivo é evidenciar as melhorias esperadas no sistema novo, considerando **usabilidade, desempenho, segurança, confiabilidade e tolerância a falhas**.

---

## 4.1 Requisitos Não Funcionais do Sistema Novo
_(Mapeie os requisitos não funcionais priorizados para orientar o desenvolvimento do novo sistema.)_

- **Requisitos vulneráveis no sistema atual:** _(Liste e descreva sucintamente os RNFs com fragilidades observadas.)_  
- **Seleção dos RNFs críticos (2 a 4):** _(Justifique a escolha dos RNFs que terão foco no projeto, relacionando-os às estratégias do negócio e aos riscos identificados.)_

---

## 4.2 Justificativas e Melhorias Esperadas
_(Apresente a argumentação técnica e de negócio para os RNFs selecionados, evidenciando os ganhos projetados para o novo sistema.)_

- **Controle de riscos e mitigação:** _(Explique como o novo sistema corrige os problemas identificados no atual.)_  
- **Melhorias em usabilidade e experiência:** _(Descreva ganhos esperados de eficiência e confiabilidade.)_  
- **Indicadores e evidências de melhoria:** _(Liste métricas que poderão comprovar os resultados esperados.)_

---

## 4.3 Consolidação dos Requisitos e Diretrizes para a Nova Arquitetura
_(Sintetize os requisitos funcionais e não funcionais que nortearão o projeto da nova arquitetura.)_

---

# 5. Avaliação dos Mecanismos Utilizados no Sistema Atual (Diagnóstico ATAM)

Esta seção detalha os **mecanismos e componentes arquiteturais** do sistema atual que justificam as **limitações e vulnerabilidades** observadas nos RNFs.  
O objetivo é compreender **as causas dos defeitos** e construir a base para propor **táticas e soluções evolutivas**.

---

## 5.1 Revisão do Mapa de RNFs e Vulnerabilidades
_(Apresente a consolidação dos RNFs analisados no sistema atual, destacando vulnerabilidades e controles existentes.)_

---

## 5.2 Táticas Arquiteturais e Componentes Adotados
_(Descreva os componentes e táticas arquiteturais implementadas para monitorar, atender e recuperar os RNFs.)_

---

## 5.3 Análise de Causas e Impactos
_(Apresente uma análise integrada das causas das vulnerabilidades encontradas e seus impactos sobre o negócio e o desempenho do sistema.)_

---

# 6. Especificação da Solução Técnica do Sistema Novo

_(Descreva como a nova arquitetura elimina as vulnerabilidades e implementa melhorias técnicas e de negócio.)_

---

## 6.1 Revisão do Mapa de RNFs do Sistema Novo
_(Consolide os RNFs aprimorados, detalhando entradas, saídas e controles planejados.)_

---

## 6.2 Táticas Arquiteturais e Componentes Adotados
_(Apresente as táticas e os componentes técnicos que garantem o atendimento dos RNFs.)_

---

## 6.3 Justificativas Arquiteturais e Racional das Decisões
_(Relacione decisões arquiteturais às vulnerabilidades anteriores e às metas de negócio.)_

---

## 6.4 Consolidação Técnica da Solução
_(Sintetize as decisões e seus impactos sobre a qualidade do sistema.)_

---

# 7. Simulação do Sistema Novo
_(Apresente a simulação comparativa entre o sistema atual e o sistema novo, evidenciando as melhorias obtidas nos RNFs selecionados.)_

---

# 8. Implementação dos Mecanismos Arquiteturais
_(Descreva brevemente a implementação prática das táticas e componentes arquiteturais definidos.)_

---

## 8.1 Testes e Validação dos Mecanismos
_(Resuma os testes automatizados criados para validar os mecanismos implementados e indique onde estão localizados no repositório.)_

---

# 9. Revisão do Modelo de Simulação do Sistema Novo
_(Apresente a revisão do modelo de simulação e a comparação entre os resultados do sistema atual e do novo, incluindo condições normais, de exceção e de limite.)_

---

# 10. Ajustes na Implementação
_(Liste os ajustes realizados após os testes, indicando melhorias, critérios de aceitação e evidências no repositório.)_

---

# 11. Evidências de Testes Não Funcionais
_(Apresente os resultados e análises dos testes automatizados não funcionais realizados após os ajustes de implementação.)_

---

# 12. Medição e Avaliação do Sistema Novo
_(Descreva como as medições estruturais e comportamentais comprovam o aprimoramento arquitetural obtido.)_

---

# 13. Tradeoffs Arquiteturais
_(Analise os ganhos e perdas resultantes das decisões arquiteturais e o impacto sobre os requisitos não funcionais e o negócio.)_

---

# 14. [A construir]
_(As próximas seções serão adicionadas conforme os artefatos da Sprint 5 forem definidos.)_

# Referências
_conteúdo_

