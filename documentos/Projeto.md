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

- **Elementos do sistema envolvidos nos RNFs selecionados:**  
  _(Liste os componentes, módulos, serviços ou processos do sistema que serão considerados na simulação, e associe-os aos RNFs analisados.)_

- **Estrutura e conexões entre os elementos:**  
  _(Descreva as relações entre os componentes simulados e justifique a escolha dos parâmetros de simulação. Pode incluir diagramas, fluxos de dados, filas, threads e elementos paralelos de processamento.)_

---

## 3.2 Modelagem Comportamental e Simulação dos RNFs
_(Descreva os cenários de simulação definidos, os dados utilizados, as execuções realizadas e os resultados obtidos.)_

- **Cenários de simulação:** _(Liste os cenários e parâmetros simulados.)_  
- **Dados e evidências:** _(Apresente os registros de simulação e as métricas observadas.)_

---

## 3.3 Consolidação dos Resultados da Simulação
_(Apresente uma análise integrada dos resultados obtidos nas simulações, destacando os principais achados e implicações para a arquitetura do sistema.)_

---

# 4. Arquitetura do Sistema Novo – Especificação de Requisitos

Esta seção descreve a **evolução do sistema** a partir da análise do estado atual, detalhando os **requisitos funcionais e não funcionais** (com base nas normas ISO/IEC 25010 e ISO/IEC 10746).  
O objetivo é evidenciar as melhorias esperadas no sistema novo, considerando **usabilidade, desempenho, segurança, confiabilidade e tolerância a falhas**.

---

## 4.1 Requisitos Não Funcionais do Sistema Novo

### 4.1.1 Requisitos vulneráveis no sistema atual

Conforme a análise do cenário **AS-IS**, foram identificadas vulnerabilidades associadas aos principais Requisitos Não Funcionais (RNFs) conforme as normas **ISO 25010** e **ISO 10746/ODP**, considerando as perspectivas de **Segurança, Confiabilidade, Eficiência de Desempenho, Usabilidade** e **Manutenibilidade**.

| RNF                                                                 | Vulnerabilidade Observada                                                           | Risco de Negócio                                  | Indicador Atual (Baseline)                                      |
| ------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------- | --------------------------------------------------------------- |
| **Rastreabilidade/Auditabilidade** (Segurança: accountability)      | Alterações em documentos (PDF/planilhas) sem trilha completa (quem, o quê, quando). | Fraudes, disputas contratuais, não conformidade.  | % de eventos sem log; nº de incidentes de “autor desconhecido”. |
| **Disponibilidade** (Confiabilidade)                                | Ambiente sem redundância e alto acoplamento; quedas durante picos de acesso.        | Perda de receita e paralisação operacional.       | Uptime mensal, MTTR, nº de incidentes por pico.                 |
| **Escalabilidade e Desempenho** (Eficiência de Desempenho)          | Busca e geração de relatórios degradam com volume; ausência de autoscaling e cache. | Respostas lentas e gargalos em horários críticos. | p95/p99 de latência; throughput (req/s).                        |
| **Usabilidade e Descoberta de Informação** (Usabilidade)            | Busca literal em PDFs; baixa encontrabilidade e navegação não orientada a tarefas.  | Retrabalho, erros e baixa adoção da solução.      | Tempo para localizar artefato; taxa de sucesso na 1ª busca.     |
| **Integridade/Versionamento de Dados** (Segurança/Manutenibilidade) | Múltiplas cópias divergentes sem controle de versão imutável.                       | Decisões baseadas em documentos desatualizados.   | % de documentos com versão única; incidentes de inconsistência. |
| **Observabilidade** (Manutenibilidade)                              | Logs dispersos, sem correlação e ausência de métricas/tracing.                      | MTTR elevado e dificuldade de diagnóstico.        | Cobertura de logs por domínio; tempo médio de diagnóstico.      |

Essas vulnerabilidades impactam diretamente a confiabilidade e a eficiência do ambiente atual do **PMO do Metrô-SP**, comprometendo a rastreabilidade e a consistência operacional necessárias para a automação inteligente planejada.

---

### 4.1.2 Seleção dos RNFs críticos (2 a 4)

Com base na análise de risco e impacto sobre os objetivos estratégicos do Metrô-SP, foram priorizados **quatro RNFs críticos** para o redesenho do sistema (**TO-BE**). A seleção foi fundamentada em critérios de **valor de negócio, risco operacional e alinhamento ao roadmap de IA corporativa**.

| RNF Crítico                                                   | Justificativa de Seleção                                                                        | Conexão com Estratégia e Riscos                                                                |
| ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| **Disponibilidade (SLO de negócio 99,9%)**                    | Garante continuidade dos serviços críticos e estabilidade operacional durante picos sazonais.   | **Crescimento e sazonalidade:** mitigação de paradas em horários de fechamento e alta demanda. |
| **Escalabilidade e Desempenho (Eficiência sob carga)**        | Sustenta o aumento de volume de usuários e relatórios sem degradação.                           | **Eficiência e OPEX:** redução de gargalos e melhoria da experiência sob carga.                |
| **Rastreabilidade e Auditabilidade (Compliance e confiança)** | Permite evidência forense e accountability sobre qualquer modificação.                          | **Compliance e reputação:** reduz risco regulatório e disputas internas/externas.              |
| **Usabilidade com Busca Inteligente (PLN)**                   | Facilita a encontrabilidade de artefatos e otimiza a navegação por meio de indexação semântica. | **Produtividade e adoção:** melhora a eficiência operacional e reduz o tempo de busca.         |

Esses RNFs endereçam diretamente as dimensões da **ISO 10746/ODP**, conforme os pontos de vista:

* **Empresa:** Políticas de SLO/SLA e trilhas de auditoria.
* **Informação:** Modelo canônico e versionamento de documentos.
* **Computacional:** Serviços de *Search*, *Audit*, *AuthZ* e *Document*.
* **Engenharia:** Observabilidade, filas, cache e métricas de desempenho.
* **Tecnologia:** Bancos com replicação, message broker e APM para rastreio.

Em conjunto, esses requisitos sustentam a visão de uma arquitetura **resiliente, auditável e centrada em IA**, garantindo confiabilidade e eficiência contínuas para o **portfólio de projetos do Metrô-SP**.

### 4.1.3 Estrutura estática do modelo

#### Elementos por RNF

| RNF                                                           | Elementos Envolvidos                                                                                                                                                                           | Nível de Melhoria                                                                                                       | Descrição da Simulação                                                                       |
| ------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| **1. Disponibilidade (Confiabilidade)**                       | - Balanceador de carga (Azure Load Balancer / Traffic Manager)<br>- Servidores redundantes em múltiplas zonas (multi-AZ)<br>- Health Checks + Circuit Breaker<br>- Backup/Restore e replicação | **AS-IS:** ambiente único, sem redundância.<br>**TO-BE:** disponibilidade 99,9%, RPO ≤ 15min, RTO ≤ 30min               | Simulação de falhas e failover para verificar uptime e MTTR sob carga simulada.              |
| **2. Escalabilidade e Desempenho (Eficiência de Desempenho)** | - Filas assíncronas (Azure Service Bus)<br>- Cache distribuído (Redis)<br>- CDN para estáticos<br>- Auto Scaling de contêineres                                                                | **AS-IS:** degradação em picos e lentidão de relatórios.<br>**TO-BE:** throughput ≥ 200 req/s sustentado, p95 ≤ 300 ms. | Simulação de 500 usuários simultâneos com picos de requisição e análise de latência p95/p99. |
| **3. Rastreabilidade e Auditabilidade (Segurança)**           | - Append-only audit log com hash<br>- Controle RBAC/ABAC<br>- Banco de auditoria separado e imutável                                                                                           | **AS-IS:** logs dispersos e incompletos.<br>**TO-BE:** 100% dos eventos críticos logados, tamper-evidence validada.     | Simulação de operações CRUD com verificação de hash, timestamps e autoria de usuário.        |
| **4. Usabilidade e Busca Inteligente (Usabilidade/PLN)**      | - Mecanismo híbrido (keyword + semântico)<br>- Indexação com embeddings (Azure Cognitive Search)<br>- UX orientada a tarefas<br>- Curadoria de sinônimos                                       | **AS-IS:** busca literal e pouco eficiente.<br>**TO-BE:** sucesso ≥ 90% na 1ª tentativa, tempo médio ≤ 45s.             | Simulação de buscas por artefatos de projeto com telemetria de tempo e taxa de sucesso.      |

---

#### 4.1.3.1 Estrutura e Conexões do Modelo

**Camadas Arquiteturais (visão ODP/Computacional e Engenharia)**

* **Frontend (UX/Portal PMO):** acessado via SharePoint com integração Power BI; coleta telemetria de busca e interação.
* **Middleware (API Gateway + Filas):** media chamadas para serviços de auditoria, busca e documentos.
* **Serviços Principais (Microserviços):**

  * **Audit Service:** registra logs imutáveis com hash e carimbo temporal.
  * **Search Service:** realiza consultas híbridas (texto + vetor).
  * **Document Service:** gerencia versões e metadados de portfólio.
  * **Monitor Service:** coleta métricas (uptime, latência, throughput).
* **Banco e Infraestrutura (Camada de Dados e Engenharia):**

  * Banco relacional (PostgreSQL/Azure SQL) + Storage para versões.
  * Redis para cache, Service Bus para mensageria, APM (Application Insights) para tracing.


#### 4.1.3.2 Diagrama RM-ODP Simplificado (PlantUML)

<p align="center">
  <img src="./img/rnfs.png" alt="Diagrama RM-ODP - Estrutura Estática do Modelo" width="750"/>
  <br/>
  <em>Figura 1 — Diagrama RM-ODP: Estrutura Estática do Modelo.</em>
</p>


#### 4.1.3.3 Justificativa de Parametrização

| Entrada                          | Saída                              | Métricas-Alvo               | Justificativa                                                              |
| -------------------------------- | ---------------------------------- | --------------------------- | -------------------------------------------------------------------------- |
| Nº de usuários simultâneos (500) | Throughput e latência (req/s e ms) | p95 ≤ 300 ms                | Reflete pico realista de uso pelo PMO durante fechamento de portfólio.     |
| Falhas de nó (1/100h)            | MTTR e uptime (%)                  | 99,9% uptime                | Reproduz incidentes típicos de manutenção e valida resiliência multi-zona. |
| Eventos CRUD por usuário         | Logs e hashes gerados              | 100% cobertura de log       | Assegura conformidade e rastreabilidade de todas as ações.                 |
| Consultas de busca (100/dia)     | Taxa de sucesso e tempo médio      | 90% sucesso na 1ª tentativa | Mede eficácia de UX + motor de busca semântico.                            |

---

#### 4.1.3.4 Valor de Negócio (Síntese Técnica)

A estrutura modelada garante **resiliência, performance e confiabilidade auditável**, permitindo que o Metrô tenha uma base sólida para evolução com IA. Cada RNF reforça pilares críticos do negócio: **operacionalidade contínua (disponibilidade)**, **resposta sob pico (desempenho)**, **conformidade (rastreabilidade)** e **eficiência de uso (usabilidade)** — diretamente alinhados à visão de arquitetura sustentável e ao roadmap de automação inteligente do PMO.

---

### 4.1.4 Evidências de Melhoria e Plano de Validação

Para garantir que as melhorias planejadas sejam mensuráveis e alinhadas aos objetivos de negócio do Metrô-SP, foram definidos indicadores de desempenho e critérios de aceitação baseados em medições objetivas e auditorias contínuas.

#### Indicadores e Metas de Usabilidade

| Indicador (Usabilidade) | Baseline (AS-IS)* | Meta 90 dias (TO-BE) | Como Medir |
|--------------------------|-------------------|----------------------|-------------|
| **Tempo para encontrar artefato (p95)** | A levantar (ex.: 6 min) | ≤ 45 s | *Product analytics* + *tracing* de buscas |
| **Sucesso na 1ª busca** | 55–65% | ≥ 90% | Testes moderados + logs de busca |
| **Erros por uso indevido (edições sem trilha)** | 5/mês | 0/mês | Auditoria mensal do audit log |
| **SUS (System Usability Scale)** | 62 | ≥ 82 | Pesquisa trimestral com usuários |
| **Tempo de onboarding (T90)** | 3 dias | ≤ 1 dia | Medição de tempo até “primeira vitória” |

> *O baseline será coletado nas duas primeiras semanas com instrumentação de telemetria e 5–7 testes de usabilidade moderados focados em tarefas críticas.*

#### Plano de Medição e Validação

- **Telemetria:** Coleta de eventos de busca, abertura e edição; uso de *trace IDs* ponta a ponta; *RUM* (Real User Monitoring) para latência.  
- **Testes de Carga:** Simulações de pico realistas para validar o cumprimento de SLOs (p95 ≤ 300 ms, uptime ≥ 99,9%).  
- **Auditoria:** Execução mensal de queries de completude de logs e verificação de integridade de versões imutáveis.  
- **UX Research:** Aplicação trimestral do questionário SUS e mensuração de sucesso em 5 tarefas críticas do PMO.  

#### Mapa “Risco → Controle → Evidência” (por RNF selecionado)

| Risco Identificado | Controle Implementado | Evidência de Melhoria |
|--------------------|----------------------|----------------------|
| **Downtime em fechamento (Disponibilidade)** | Multi-AZ, *circuit breaker*, *health checks* | Relatório de SLO 99,9% + análise de *error budget* |
| **Degradação em picos (Escalabilidade)** | Autoscaling + cache distribuído + filas assíncronas | Relatórios de carga com p95/p99 e throughput sustentado |
| **Disputa/autoria de alterações (Rastreabilidade)** | *Append-only log* + hash de conteúdo e timestamps | Amostra auditada com verificação de imutabilidade |
| **Busca ineficiente (Usabilidade/PLN)** | Índice híbrido (keyword + vetorial) + UX por tarefa | Painel de KPIs de busca (tempo, sucesso, retrabalho) |

#### Valor de Negócio Consolidado

- **Receita protegida:** sistema disponível em picos (SLO 99,9%).  
- **Redução de OPEX:** tempo de busca reduzido de minutos para segundos.  
- **Compliance reforçado:** todas as ações auditáveis com evidência forense.  
- **Produtividade ampliada:** UX simplificada e busca semântica aumentam a taxa de sucesso e reduzem retrabalho.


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

