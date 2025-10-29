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
| Termo / Abreviação | Definição |
|---------------------|------------|
| Metrô-SP | Companhia do Metropolitano de São Paulo, responsável pela operação e expansão da rede metroviária da Região Metropolitana de São Paulo. |
| PMO Corporativo | Escritório de Gerenciamento de Projetos do Metrô-SP, responsável por estruturar e gerenciar o portfólio estratégico, garantindo alinhamento com os objetivos organizacionais e com o Planejamento Plurianual do Governo do Estado. |
| Portfólio de Projetos | Conjunto de programas e projetos estratégicos gerenciados pelo PMO, que visam atender às metas corporativas e de governo. |
| Arquitetura de Software | Estrutura organizacional de um sistema composta por componentes, interfaces e padrões que definem como o software é desenvolvido, mantido e integrado. |
| Agente Inteligente | Sistema de software capaz de atuar de forma autônoma, analisando dados e executando tarefas ou recomendações com base em critérios pré-estabelecidos. |
| Governança de Portfólio | Conjunto de processos, papéis e responsabilidades que garantem que os projetos estejam alinhados à estratégia organizacional, otimizando recursos e priorizando entregas. |
| Integração de Sistemas | Processo de conectar diferentes aplicações ou bases de dados para permitir a troca de informações e o funcionamento coordenado de processos digitais. |
| Rastreabilidade | Capacidade de acompanhar a origem, o histórico e as ações realizadas sobre os dados de um sistema, garantindo auditoria e confiabilidade. |
| Escalabilidade | Propriedade de um sistema que permite expandir sua capacidade de processamento ou armazenamento sem comprometer o desempenho. |
| Sustentabilidade Tecnológica | Capacidade de uma solução de se manter eficiente, atualizável e compatível com novas tecnologias ao longo do tempo, sem demandar reestruturações profundas. |

## 1.2 Contexto e Motivação
A Companhia do Metropolitano de São Paulo é responsável pela operação e expansão da rede metroviária da Região Metropolitana de São Paulo, transportando diariamente milhões de passageiros e desempenhando papel central na mobilidade urbana da maior metrópole do país. Além de suas atividades operacionais, a empresa conduz um extenso portfólio de projetos estratégicos voltados à expansão, modernização e eficiência operacional, todos gerenciados sob a governança do PMO Corporativo.

O atual processo de gestão do portfólio é robusto e estruturado, porém ainda exige grande esforço manual para coleta, validação e atualização de informações. Essa realidade gera dependência de planilhas, diferentes plataformas e verificações repetitivas, o que consome tempo e reduz a agilidade na análise dos resultados. Diante desse cenário, surgiu a necessidade de evoluir a arquitetura tecnológica que sustenta o ambiente de gestão do portfólio, criando uma base sólida e escalável para futuras integrações com soluções de automação e inteligência artificial.

A motivação do projeto está em apoiar o Metrô-SP no avanço de sua transformação digital, promovendo uma arquitetura moderna que garanta segurança, rastreabilidade e eficiência no fluxo de informações. Essa evolução permitirá reduzir riscos operacionais, aumentar a confiabilidade dos dados e preparar a organização para incorporar tecnologias inteligentes de forma sustentável e estratégica.

---

## 1.3 Objetivo
### Objetivo Geral
Desenvolver uma arquitetura de software flexível e sustentável para o ambiente de gestão de portfólio de projetos do Metrô de São Paulo, com foco em preparar a infraestrutura tecnológica da companhia para futuras integrações com agentes de automação e inteligência artificial.

### Objetivos Específicos
- Mapear os processos e fluxos críticos do portfólio atual, identificando pontos de ineficiência e oportunidades de automação.  
- Definir uma arquitetura modular que permita escalabilidade, interoperabilidade e rastreabilidade das informações.  
- Garantir padrões de segurança, confidencialidade e conformidade com as políticas internas da empresa.  
- Propor camadas de integração que facilitem a adoção futura de soluções inteligentes sem necessidade de reestruturações profundas.  
- Contribuir para a maturidade digital do PMO Corporativo, promovendo eficiência operacional e melhor aproveitamento dos recursos tecnológicos existentes.  

---


# 2. Descrição do Sistema Atual

## 2.1 Visão Geral e Contexto de Negócio

O Metrô de São Paulo é uma das principais operadoras de transporte público do país e desempenha um papel estratégico na mobilidade urbana da Região Metropolitana. A empresa não apenas executa operações diárias de transporte, como também conduz uma série de programas e projetos voltados à expansão, modernização e sustentabilidade de sua rede. Para gerenciar esse ecossistema complexo, o PMO Corporativo coordena o portfólio estratégico, garantindo o alinhamento entre os objetivos corporativos e as metas de governo.

O sistema atual de gestão de portfólio funciona como o núcleo de controle dessas iniciativas. Ele reúne informações sobre o desempenho físico, financeiro e operacional dos projetos, consolidando dados que subsidiam a tomada de decisão pela alta gestão. Apesar de possuir uma base sólida de governança, o processo ainda é fortemente dependente de controles manuais e da utilização de planilhas externas, o que limita a escalabilidade e aumenta a probabilidade de inconsistências.

Entre os pontos fortes do modelo atual estão a maturidade metodológica do PMO, o alinhamento estratégico com o Planejamento Plurianual e o compromisso institucional com a transparência. Entretanto, há oportunidades claras de melhoria, especialmente na automação dos fluxos de informação, na padronização das integrações entre sistemas e na rastreabilidade dos dados.

O projeto propõe, portanto, o desenvolvimento de uma arquitetura de software flexível e sustentável, capaz de suportar evoluções tecnológicas futuras e integrar, de forma segura, novos componentes de automação. Essa arquitetura atuará como base para reduzir retrabalhos, fortalecer a confiabilidade das informações e ampliar a capacidade analítica do Metrô, contribuindo diretamente para uma governança de portfólio mais eficiente, transparente e orientada por dados.

---

### Business Drivers e Finalidade Baseada em Dados
- **Setor de aplicação:** 
O projeto está inserido no setor de transporte público metropolitano, mais especificamente no sistema metroviário de São Paulo. A Companhia do Metrô é uma empresa pública fundada em 1968 e vinculada à Secretaria de Transportes Metropolitanos do Estado. É responsável pela operação, planejamento e expansão da rede sobre trilhos da Região Metropolitana de São Paulo, que transporta milhões de pessoas todos os dias e integra diversos modais, como trens e ônibus urbanos. Além de sua função operacional, o Metrô atua como agente de inovação e planejamento estratégico, conduzindo obras de alta complexidade técnica e social, que exigem governança sólida, eficiência de recursos e integração entre áreas de engenharia, operação e gestão.
- **Adição de valor:** 
O projeto gera valor para o Metrô de São Paulo ao propor uma arquitetura moderna, flexível e sustentável, pensada para preparar o ambiente tecnológico da companhia para a futura integração de soluções de inteligência artificial na gestão do portfólio de projetos. Hoje, grande parte das atividades relacionadas ao controle de dados, conformidade e acompanhamento de indicadores ainda depende de intervenções manuais, o que limita a agilidade e a consistência das informações.

A nova arquitetura cria as bases para superar essas limitações, organizando os fluxos de dados, padronizando integrações e estabelecendo princípios de segurança, rastreabilidade e escalabilidade. Dessa forma, o Metrô passa a dispor de uma infraestrutura sólida que permitirá, no futuro, a adoção de agentes inteligentes e automações sem a necessidade de grandes reestruturações. Além de reduzir riscos e retrabalho, o projeto contribui para a evolução digital da empresa, fortalecendo a governança de portfólio e criando um ecossistema mais eficiente, transparente e preparado para decisões orientadas por dados.

- **Processos de negócio e fluxos críticos suportados:**  
  ## 2.1 Processos de Negócio e Fluxos Críticos Suportados

O processo de gestão de portfólio do Metrô de São Paulo envolve diversas etapas que garantem o acompanhamento físico, financeiro e estratégico dos projetos corporativos. Esse fluxo é coordenado pelo PMO Corporativo, que consolida dados de diferentes áreas e gera relatórios de desempenho para a diretoria e para o Governo do Estado.  

Apesar da maturidade do processo, boa parte das atividades ainda depende de intervenções manuais, planilhas e verificações repetitivas. Isso gera vulnerabilidades como retrabalho, inconsistência de dados e defasagem na atualização das informações.  

O projeto propõe uma arquitetura tecnológica que organiza e padroniza esse fluxo, preparando o ambiente do portfólio para futuras integrações com sistemas inteligentes. Assim, a nova estrutura garantirá que os dados sejam processados de forma segura, rastreável e eficiente, reduzindo falhas humanas e aumentando a confiabilidade das informações.  

---

### **Fluxos Principais do Portfólio**

| Etapa | Descrição | Responsável | Vulnerabilidades Atuais | Valor Esperado com a Nova Arquitetura |
|-------|------------|--------------|--------------------------|----------------------------------------|
| **1. Entrada de Dados dos Projetos** | Inserção de informações sobre escopo, cronograma, orçamento e indicadores. | Gerentes de projetos | Falta de padronização e alto risco de erro humano. | Padronização de formulários e registro centralizado de dados. |
| **2. Consolidação e Validação** | Conferência e consolidação das informações enviadas pelas áreas. | PMO Corporativo | Processos manuais e lentos, sem integração entre sistemas. | Automação das validações e sincronização entre bases internas. |
| **3. Monitoramento de Indicadores** | Acompanhamento de metas e desempenho do portfólio. | Diretoria e PMO | Indicadores defasados e consolidados tardiamente. | Atualização em tempo real e visualização integrada. |
| **4. Geração de Relatórios** | Criação de relatórios corporativos e de governança. | PMO e Planejamento | Alto tempo de consolidação e divergências de dados. | Relatórios automatizados e integrados ao banco principal. |
| **5. Armazenamento e Auditoria** | Registro histórico e rastreabilidade de alterações. | Governança e Compliance | Falta de logs e dificuldade em auditar mudanças. | Log estruturado, versionamento e trilhas de auditoria automatizadas. |

---

<p align="center">
  <img src="./img/fluxograma.png" alt="Fluxograma de processos - situação atual e proposta" width="700"/>
</p>

**Figura 1 – Fluxo atual e proposto de gestão de portfólio do Metrô-SP**

---

### **Principais Benefícios Esperados**
- Redução de erros e inconsistências nos dados.  
- Eliminação de retrabalho e otimização do tempo de análise.  
- Aumento da rastreabilidade e da confiabilidade das informações.  
- Melhoria na governança e transparência dos resultados.  
- Estrutura tecnológica pronta para suportar futuras automações e agentes inteligentes.


- **Processos de negócio e fluxos críticos suportados:**  
  _(Descreva os fluxos de negócio suportados e o papel do sistema nesses fluxos. Inclua diagramas, fluxogramas ou tabelas se necessário.)_
- **Volumes operacionais:**  
  
  **Métricas Operacionais da Rede Metroviária:**
  
  | Métrica | Valor | Observação |
  |---------|-------|------------|
  | Passageiros diários (rede total) | 4 milhões | Incluindo concessionárias |
  | Passageiros diários (Metrô-SP) | 3 milhões | Linhas operadas diretamente |
  | Passageiros transportados (2019 - rede total) | 1,5 bilhão | Ano recorde pré-pandemia |
  | Passageiros transportados (2019 - Metrô-SP) | 1,1 bilhão | Linhas sob gestão direta |
  | Linhas em operação | 6 totais / 4 diretas | Metrô-SP opera 4 linhas |
  | Extensão da rede | 104,2 km / 71,4 km | Total / sob gestão direta |
  | Estações | 91 totais / 63 diretas | Total / sob responsabilidade direta |
  
  **Volumes do PMO Corporativo (Estimativas):**
  
  | Métrica | Volume Mensal/Anual | Horas Estimadas |
  |---------|---------------------|-----------------|
  | Projetos ativos simultaneamente | 30-50 projetos | - |
  | Novos projetos por ano | 80-120 projetos/ano | - |
  | Equipe do PMO | 15-25 pessoas | - |
  | Horas administrativas | - | 2.400-4.000 horas/mês |
  | Documentos gerados | 150-300 documentos/mês | - |
  | Relatórios de status | 30-50 relatórios/mês | - |
  | Processos de aprovação | 200-400 processos/mês | - |
  | Reuniões de acompanhamento | 120-200 reuniões/mês | - |
  
  **Vulnerabilidades e Taxas de Incidentes em Processos Manuais:**
  
  | Área de Vulnerabilidade | Nível de Risco | Taxa de Erro Estimada | Impacto Operacional |
  |-------------------------|----------------|----------------------|---------------------|
  | Processos Manuais de Entrada de Dados | Alto | 15-25% | Retrabalho, dados inconsistentes |
  | Verificação de Qualidade das Informações | Alto | 10-20% | Decisões baseadas em informações imprecisas |
  | Acompanhamento de Pendências | Médio-Alto | 20-30% | Atrasos em entregas, não conformidades |
  | Geração de Relatórios | Médio | 10-15% | Tempo excessivo gasto em tarefas operacionais |
  | Consolidação Multiplataforma | Alto | 15-25% | Perda de dados, duplicações, inconsistências |
  | Controle de Conformidade e SLA | Médio-Alto | 12-18% | Multas, penalidades, perda de credibilidade |
  | Rastreabilidade de Ações | Médio | 8-12% | Dificuldade em auditorias e compliance |
  | Integração entre Sistemas | Alto | 18-28% | Processos fragmentados, baixa eficiência |
  | Gestão de Mudanças de Portfólio | Médio | 10-15% | Desalinhamento estratégico |
  
  **Contexto de Falhas e Incidentes Críticos:**
  
  | Tipo de Incidente | Frequência/Duração | Impacto |
  |-------------------|-------------------|---------|
  | Falhas no sistema CCO (Centro de Controle Operacional) | Até 3 dias de duração | Operação comprometida |
  | Incidentes críticos | A cada 4 dias em períodos de pico | Alta criticidade operacional |
  | Operação manual emergencial | Velocidade reduzida (30 km/h) | Redução de capacidade operacional |
- **Estratégias de crescimento:**  
  _(Explique planos ou estratégias de evolução do sistema frente aos desafios identificados.)_

---

## 2.2 Riscos e Oportunidades
_(Identifique riscos e oportunidades associados ao sistema atual, considerando aspectos técnicos, de negócio e legais.)_

### Matriz de Riscos
A matriz abaixo foi elaborada com base na análise do sistema atual de gestão de portfólio do Metrô-SP, considerando seus fluxos, limitações e potenciais de evolução. O objetivo é identificar vulnerabilidades técnicas, operacionais e de conformidade que possam impactar o desempenho e, ao mesmo tempo, apontar oportunidades de melhoria nos níveis de serviço (SLA) — especialmente em segurança, disponibilidade, rastreabilidade e desempenho.

<div align="center">
  <sub>Figura 2.2.1 - Matriz de Riscos</sub>
  <br><br>
  <img src="./img/matriz de risco.png" alt="Matriz SWOT" width="100%">
  <br><br>
  <sup>Fonte: Material produzido pela equipe do projeto (2025)</sup>
</div>


**Riscos Técnicos:**

| Risco | Descrição | Impacto | Probabilidade |
|-------|-----------|---------|---------------|
| Fragmentação de plataformas | Sistema atual distribuído em múltiplas ferramentas (SharePoint, Power BI, MIRO, MS Office) sem integração adequada | Alto - Perda de dados, duplicações, inconsistências (15-25% taxa de erro) | Alta |
| Dependência de processos manuais | 15-25% de erros em entrada de dados manual, 10-20% em verificação de qualidade | Alto - Retrabalho constante e dados inconsistentes | Alta |
| Baixa rastreabilidade de ações | Dificuldade em auditorias e compliance (8-12% taxa de erro) | Médio - Riscos em auditorias e não repúdio de ações | Média |
| Integração precária entre sistemas | 18-28% de taxa de erro em processos de integração | Alto - Processos fragmentados e baixa eficiência | Alta |
| Vulnerabilidade a falhas do CCO | Histórico de falhas com duração de até 3 dias | Alto - Operação comprometida, necessidade de operação manual reduzida | Média |

**Riscos de Negócio:**

| Risco | Descrição | Impacto | Probabilidade |
|-------|-----------|---------|---------------|
| Não conformidade com SLA | 12-18% de taxa de erro em controle de conformidade | Alto - Multas, penalidades, perda de credibilidade | Média-Alta |
| Atrasos em entregas | 20-30% de pendências não atendidas no prazo | Médio-Alto - Atrasos em entregas, não conformidades | Alta |
| Desalinhamento estratégico | 10-15% de erros em gestão de mudanças de portfólio | Médio - Projetos desalinhados com objetivos organizacionais | Média |
| Sobrecarga operacional | 2.400-4.000 horas/mês em tarefas administrativas manuais | Alto - Equipe focada em tarefas operacionais ao invés de estratégicas | Alta |
| Decisões baseadas em dados imprecisos | 10-20% de erros na verificação de qualidade das informações | Alto - Decisões estratégicas comprometidas | Média-Alta |

**Riscos de Conformidade e Legal:**

| Risco | Descrição | Impacto | Probabilidade |
|-------|-----------|---------|---------------|
| Violação de confidencialidade | Risco de compartilhamento de dados por serviços externos não homologados | Crítico - Vazamento de dados estratégicos, questões legais | Baixa-Média |
| Falta de não repúdio | Ausência de registro imutável de ações realizadas no sistema | Médio-Alto - Dificuldade em comprovar ações em processos legais | Média |
| Não conformidade regulatória | Dificuldade em atender requisitos de compliance e auditorias | Alto - Penalidades, multas, perda de credibilidade institucional | Média |
| Integridade de dados comprometida | Perda ou corrupção de dados em consolidações multiplataforma (15-25%) | Alto - Impacto em relatórios e decisões estratégicas | Média-Alta |

### Oportunidades de melhoria dos SLAs

**Segurança e Confidencialidade:**

| Oportunidade | Descrição | Benefício Esperado | Indicador de Melhoria |
|--------------|-----------|-------------------|----------------------|
| Implementação de controles de acesso baseados em perfil | Garantir que cada usuário acesse apenas informações permitidas ao seu perfil | Conformidade com LGPD e normas de segurança | Redução de 100% em acessos não autorizados |
| Rastreabilidade com não repúdio | Registro imutável de todas as ações realizadas no sistema, incluindo consultas | Auditabilidade completa e evidências irrefutáveis | Melhoria de 30% na rastreabilidade (de 88-92% para 100%) |
| Criptografia e confidencialidade de dados | Garantir que dados não sejam compartilhados por serviços externos não homologados | Proteção total de informações estratégicas | Eliminação de riscos de vazamento |
| Integridade em integrações | Mecanismos de validação e checksum em todas as integrações | Dados íntegros em todas as plataformas | Redução de 15-25% para <5% em erros de consolidação |

**Disponibilidade e Tolerância a Falhas:**

| Oportunidade | Descrição | Benefício Esperado | Indicador de Melhoria |
|--------------|-----------|-------------------|----------------------|
| Arquitetura resiliente com redundância | Implementar mecanismos de failover e backup automático | Continuidade operacional mesmo em falhas críticas | SLA de disponibilidade >99,5% |
| Recuperação automática de falhas | Sistema capaz de se recuperar de falhas sem intervenção manual | Redução de tempo de inatividade | Redução de falhas de 3 dias para <4 horas |
| Monitoramento proativo | Alertas automáticos de anomalias e falhas iminentes | Prevenção de incidentes antes que afetem operação | Detecção 35% mais precoce de riscos |
| Operação contínua multiplataforma | Sistema resiliente mesmo com mudança de plataformas subjacentes | Flexibilidade para evolução tecnológica | Zero downtime em migrações |

**Desempenho e Eficiência:**

| Oportunidade | Descrição | Benefício Esperado | Indicador de Melhoria |
|--------------|-----------|-------------------|----------------------|
| Automação de entrada de dados | Redução de processos manuais com IA | Economia de 720-1.200 horas/mês | Redução de 30% no tempo de entrada/validação |
| Geração automatizada de relatórios | Relatórios gerados em minutos ao invés de dias | Economia de 300-500 horas/mês | Redução de 50% no tempo de geração |
| Assistente inteligente de dúvidas | Respostas instantâneas sem dependência de especialistas | Economia de 400-600 horas/mês | Redução de 40% no tempo gasto com dúvidas |
| Consolidação inteligente multiplataforma | Integração automática entre sistemas | Economia de 350-550 horas/mês | Redução de 40% no tempo de consolidação |
| Otimização de processos de aprovação | Workflows automatizados e inteligentes | Agilidade em 200-400 aprovações/mês | Redução de 25% no tempo de aprovação |

**Precisão e Qualidade:**

| Oportunidade | Descrição | Benefício Esperado | Indicador de Melhoria |
|--------------|-----------|-------------------|----------------------|
| Validação automática de dados | Verificação de qualidade via IA | Dados mais confiáveis para decisões | Redução de erros de 10-20% para <5% |
| Análise preditiva de riscos | Detecção precoce de problemas em projetos | Projetos mais resilientes | Aumento de 35% na detecção precoce |
| Avaliação de qualidade de planejamento | Nota automática com sugestões de melhoria | Planos de projeto mais robustos | Melhoria de 40% na qualidade do planejamento |
| Controle de conformidade automatizado | Verificação contínua de aderência a normativos | Conformidade garantida | Melhoria de 30% na conformidade com SLA |

**Transparência e Proatividade:**

| Oportunidade | Descrição | Benefício Esperado | Indicador de Melhoria |
|--------------|-----------|-------------------|----------------------|
| Dashboards em tempo real | Visibilidade instantânea do status de todos os projetos | Decisões mais rápidas e informadas | Acesso a informações em <5 segundos |
| Alertas e lembretes proativos | Sistema identifica e notifica pendências automaticamente | Maior aderência a prazos | Redução de 25% em pendências não atendidas |
| Relatórios auditáveis | Geração automática com trilha de auditoria | Transparência total para stakeholders | 100% de rastreabilidade em relatórios |
| Comunicação automatizada | Notificações e atualizações automáticas para partes interessadas | Melhor comunicação com stakeholders | Redução de 40% em tempo de comunicação |

**Métricas Consolidadas de SLA:**

| Indicador | Valor Atual | Meta Novo Sistema | Melhoria Esperada |
|-----------|-------------|-------------------|-------------------|
| Disponibilidade do sistema | ~95% | >99,5% | +4,5% |
| Tempo de resposta médio | Minutos/Horas | <5 segundos | Redução de 95% |
| Taxa de erros em dados | 10-25% | <5% | Redução de 50-80% |
| Conformidade com prazos | 70-80% | >95% | +15-25% |
| Tempo de geração de relatórios | Dias | Minutos | Redução de 99% |
| Tempo de recuperação (MTTR) | Até 3 dias | <4 horas | Redução de 95% |

---

# 3. Visão de Modelo Comportamental (Simulação do Sistema Atual)

Esta seção deve apresentar a **modelagem comportamental** do sistema atual e os **experimentos de simulação** realizados para observar seu comportamento frente a cenários críticos, especialmente aqueles relacionados a **Requisitos Não Funcionais (RNFs)**, como desempenho, segurança, privacidade e tolerância a falhas.

---

## 3.1 Estrutura Estática do Modelo

### 3.1.1 Tipos de Acesso e Contexto Operacional

&emsp;O sistema do Metrô possui **dois tipos distintos de acesso**, cada um com características e exigências próprias em termos de carga, segurança e disponibilidade:

| Tipo de Acesso | Público-Alvo | Características | RNFs mais impactados |
|----------------|---------------|-----------------|----------------------|
| **1. Acesso Interno** | Colaboradores e gestores do Metrô-SP | Ambiente autenticado; uso controlado; até ~500 usuários simultâneos; operações administrativas e de gestão de projetos. | **Rastreabilidade**, **Segurança** e **Integridade dos dados**. |
| **2. Acesso Público** | Cidadãos e sociedade civil | Consulta aberta de documentos; alto volume de acessos em horários de pico; comportamento imprevisível. | **Disponibilidade**, **Desempenho** e **Usabilidade da busca**. |

&emsp;Essas distinções afetam diretamente a modelagem dos cenários de simulação.  
&emsp;O **acesso público** tende a apresentar picos de requisições significativamente maiores, especialmente durante períodos de divulgação de novos projetos ou relatórios.  
&emsp;Já o **acesso interno** tem menor variação de carga, mas exige rastreabilidade e segurança mais rigorosas.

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

**Tabela de traço (RNF × Cenários × Métricas)**

<div align="center">

| RNF | Cenários | Principais métricas |
| --- | --- | --- |
| Disponibilidade | S1, S2 | uptime, MTTR, perda de throughput, backlog, error-budget |
| Desempenho / Escalabilidade | S1, S2, S4 | throughput, p95/p99, Wq, timeouts, p95 1º resultado |
| Rastreabilidade / Auditabilidade | S3, S5 | cobertura de log, p95 escrita, reprocessos, tamper-evidence |
| Usabilidade / Busca Inteligente | S4 | sucesso 1ª busca, p95 1º resultado, cliques/tarefa, abandono |

</div>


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

### 6.2.1 Monitoramento de RNFs

&emsp;O monitoramento contínuo dos Requisitos Não Funcionais (RNFs) visa garantir a observabilidade, rastreabilidade e a melhoria contínua da qualidade do sistema. Cada RNF aprimorado possui um componente e técnica de medição associados, permitindo coleta automática de métricas, geração de alertas e visualização em dashboards.

---

#### **Mapa “RNF → Monitorado por”**

<div align="center">

| **RNF** | **Componente de Monitoramento** | **Onde Vive** | **O que é Medido / Alertado** |
|----------|----------------------------------|----------------|-------------------------------|
| **Rastreabilidade / Accountability** | **Application Insights + Log Analytics (KQL)** | Middleware de auditoria na API, APIM policies (in/out), App Insights SDK (OpenTelemetry). | Ações por `userId`, `operationName`, `resultCode`, correlacionadas por `traceId/requestId`. Alerta para acessos fora do horário ou a dados sensíveis. |
| **Disponibilidade / Confiabilidade** | **Azure Monitor + App Insights Availability** | Health endpoints dos microserviços, ping tests de disponibilidade. | Uptime, latência P95/P99, taxa de erro. Alerta para SLO < 99,5% ou latência > 2s. |
| **Integridade de Dados** | **Azure SQL Auditing/CDC + Log Analytics** | Camada de persistência (SSOT), rotas de quarentena na API. | Falhas de validação, violações de integridade, diffs por CDC. Alerta para aumento anômalo de falhas. |
| **Eficiência de Desempenho** | **App Insights (Dependency/Requests) + Service Bus Metrics** | Functions/containers de jobs e cache Redis. | Throughput, tempo fim-a-fim, acertos de cache. Alerta para fila acima do limite ou cache hit < 60%. |
| **Usabilidade / Experiência** | **App Insights (telestrations/customEvents)** | Front-end (web/app) e BFF. | Erros de formulário, abandono por etapa, feedback. Alerta para abandono > 30% em etapa crítica. |
| **Escalabilidade / Evolutividade** | **Log Analytics + CI/CD (Azure DevOps / GitHub Actions)** | Pipeline CI/CD e headers de versão no APIM. | Erros por versão, rollback rate, tempo de rollout. Alerta para falhas pós-deploy. |
| **Interoperabilidade** | **APIM Analytics + App Insights Dependencies** | Políticas de transformação e workers adaptadores. | Sucesso/falha por parceiro, latência e mapeamentos. Alerta para taxa de erro > limiar. |
| **Auditabilidade / Transparência** | **Purview + Log Analytics (KQL Reports)** | Catálogo/datalake e camadas de consulta sensível. | Relatórios “quem alterou o quê/quando/por quê”. Alerta para consultas massivas a PII. |
| **Manutenibilidade / Governança Técnica** | **Azure Monitor (Workbooks) + Linters/Sonar Logs** | Pipelines e configuração central. | MTTR, falhas por serviço, cobertura de testes, drift IaC. Alerta para drift ou falhas repetidas. |
| **Segurança / Fraude** | **Microsoft Sentinel (SIEM) + Logic Apps (SOAR)** | WAF, APIM, middleware ABAC e eventos de domínio. | Score de risco, padrão de bot, takeover attempts. Playbooks automáticos para MFA step-up, bloqueio e reprocessamento. |

</div>

---

#### **Onde vivem os principais componentes**

- **APIM/WAF:** rate-limit, bot detection, mTLS/OIDC, analytics de integrações.  
- **APIs/Functions/Containers:** logs estruturados (`requestId`, `userId`, `claims`), validação de schema, idempotência e ABAC.  
- **Application Insights / OpenTelemetry:** tracing ponta-a-ponta (`traceId`), métricas de performance e disponibilidade.  
- **Azure Monitor / Workbooks:** painéis de SLI/SLO e visão executiva.  
- **Log Analytics (KQL):** consultas, relatórios e correlação de eventos.  
- **Azure SQL / Dataverse (CDC/Auditing):** auditoria e integridade.  
- **Service Bus / Event Grid:** métricas de fila/evento e backpressure.  
- **Redis:** métricas de cache e latência.  
- **Microsoft Purview:** linhagem de dados, catálogo e retenção.  
- **Microsoft Sentinel + Logic Apps:** correlação de segurança e orquestração de resposta.

### 6.2.2 Prevenção e Reação do Sistema Novo

&emsp;O sistema novo incorpora mecanismos de **prevenção** (para impedir falhas, fraudes e violações antes que ocorram) e de **reação** (para responder automaticamente ou de forma assistida quando um incidente é detectado).  
Esses mecanismos utilizam camadas complementares — **WAF/APIM**, **autenticação forte**, **validação de dados**, **monitoramento contínuo** e **orquestração de resposta (SOAR)** — integradas aos serviços do sistema.

---

#### **Tabela – RNF / Prevenção nova / Reação nova**

<div align="center">

| **RNF** | **Prevenção Proposta** | **Reação Proposta** |
|----------|------------------------|---------------------|
| **Rastreabilidade / Accountability** | Todas as requisições autenticadas via **OIDC**; inclusão obrigatória de **requestId/userId** em logs e auditorias; **assinatura digital** em documentos. | Correlação automática de logs via **traceId**; disparo de alerta em **Logic Apps** para atividades fora do padrão; bloqueio temporário de credenciais suspeitas. |
| **Disponibilidade / Confiabilidade** | **Autoscaling** horizontal em picos; **circuit-breaker**, **retry com backoff** e **cache** de resposta; replicação geográfica. | Detecção de degradação via **App Insights Availability**; acionar failover automático; notificar time de operação via **Teams/Email**. |
| **Integridade de Dados** | **Validação de schema e regra de negócio** no back-end; **idempotency-key** e **Transactional Outbox** para evitar duplicação; FK/unique no SSOT. | Identificação de anomalias por **CDC**; envio a “quarentena” para revisão manual; reprocessamento controlado após correção. |
| **Eficiência de Desempenho** | **Ingestão assíncrona** e uso de **cache Redis**; compressão e paginação; balanceamento de carga dinâmico. | Aumento automático de pods/threads via **autoscaling**; alerta em caso de filas acima do limite; ajuste de timeout e reprocessamento de eventos pendentes. |
| **Usabilidade / Experiência** | Validação de formulário em tempo real; mensagens claras de erro; endpoints estáveis com versionamento. | Coleta de telemetria de UX e replay de sessões problemáticas; ajuste dinâmico via **feature flags** para reduzir abandono. |
| **Escalabilidade / Evolutividade** | Estrutura modular e **contratos versionados (v1/v2)**; **CI/CD** com testes automatizados e canary deploy. | Rollback automático via pipeline se erro P1 detectado; notificação de falhas em canais de operação; versionamento incremental sem downtime. |
| **Interoperabilidade** | Integrações autenticadas por **mTLS/OIDC** via **APIM**; contratos e schemas versionados; adaptação de payloads. | Bloqueio temporário de integrações com alta taxa de falha; alertas automáticos para APIs externas fora de SLA. |
| **Auditabilidade / Transparência** | **Log estruturado + evento de domínio** para toda operação sensível; catalogação de dados no **Purview**. | Geração automática de relatórios de auditoria (KQL); alerta em **Sentinel** para volume anômalo de consultas a PII. |
| **Manutenibilidade / Governança Técnica** | **Infra como Código (IaC)** com validações de política; revisão de código automatizada; ownership por serviço. | Rollback automatizado em falha de deploy; alerta em caso de drift IaC; abertura automática de ticket no pipeline. |
| **Segurança / Fraude** | **WAF** com rate-limit e bot detection; autenticação **MFA step-up**; **ABAC** (controle por atributos de negócio); análise em tempo real de eventos. | **Microsoft Sentinel (SIEM)** correlaciona tentativas suspeitas e aciona **SOAR (Logic Apps)**: bloqueio de token, MFA obrigatório e reprocessamento seguro da transação. |

</div>

---

#### **Componentes de suporte preventivo e reativo**

- **Prevenção (camada pró-ativa):**
  - **WAF + APIM:** bloqueio antecipado de bots, DDoS e requisições anômalas.  
  - **OIDC / MFA / ABAC:** autenticação e autorização baseadas em atributos e fatores.  
  - **Validação e Idempotência:** schemas JSON, chaves de idempotência e transações atômicas.  
  - **Autoscaling e Circuit Breaker:** resiliência e estabilidade sob carga.  
  - **Infra como Código (Bicep/Terraform):** governança e consistência de ambientes.  

- **Reação (camada corretiva):**
  - **Application Insights + Log Analytics:** detecção de falhas e anomalias.  
  - **Azure Monitor Alerts + Logic Apps:** respostas automatizadas (restart, notificação, rollback).  
  - **Service Bus Dead Letter Queue (DLQ):** isolamento de mensagens inválidas para análise.  
  - **Microsoft Sentinel + SOAR:** resposta a incidentes de segurança e fraude.  
  - **Purview + KQL Reports:** auditoria pós-incidente e rastreabilidade de dados sensíveis.  

### 6.2.3 Recuperação e Continuidade do Sistema Novo

&emsp;O sistema novo foi projetado com base em uma **arquitetura resiliente e observável**, garantindo que falhas possam ser detectadas, isoladas e recuperadas com mínimo impacto nos usuários e nas operações.  
Cada RNF crítico possui um **plano de contingência** associado, com procedimentos automáticos de restauração e uma cadeia de notificação definida.

---

<div align="center">

#### **Tabela – Runbook de Incidente por RNF**

| **RNF** | **Recuperação / Continuidade** | **Ação Inicial e Responsável** |
|----------|--------------------------------|--------------------------------|
| **Rastreabilidade / Accountability** | Logs e trilhas de auditoria são armazenados de forma imutável em **Log Analytics + Purview**, permitindo restauração completa das evidências. Backups automáticos e redundância de logs garantem não perda de histórico. | **Responsável:** Auditor de Segurança / DevOps. <br> **Passo 1:** Confirmar integridade dos logs via checksum; reexecutar pipeline de sincronização em caso de perda parcial. |
| **Disponibilidade / Confiabilidade** | **Failover automático** entre regiões (Active/Passive) e **autoscaling** sob demanda. Serviços são orquestrados por **Kubernetes** e monitorados via **Azure Monitor**. | **Responsável:** SRE / Operações. <br> **Passo 1:** Receber alerta (Azure Monitor); validar estado dos pods e filas; aplicar **redeploy automatizado** via pipeline CI/CD. |
| **Integridade de Dados** | Banco principal (**Azure SQL/Dataverse**) possui **backup contínuo** e **point-in-time restore**. Eventos são reaplicados a partir da **Transactional Outbox** e logs CDC. | **Responsável:** DBA / DevOps. <br> **Passo 1:** Avaliar o escopo da corrupção; restaurar backup incremental mais recente e reprocessar eventos pendentes. |
| **Eficiência de Desempenho** | Se o desempenho for degradado, **autoscaling** e **cache Redis** são ajustados automaticamente. Processos pesados são reencaminhados para **fila de retry (Service Bus DLQ)**. | **Responsável:** Time de Performance. <br> **Passo 1:** Analisar métricas no App Insights; liberar workers adicionais e reprocessar filas. |
| **Usabilidade / Experiência** | Aplicação cliente utiliza **mensagens de fallback** e **modo offline** temporário. Métricas UX ajudam a priorizar correções e garantir continuidade mínima de uso. | **Responsável:** Time de Produto / UX. <br> **Passo 1:** Identificar impacto no front; ativar feature flag de fallback e registrar incidente no backlog. |
| **Escalabilidade / Evolutividade** | Em caso de falha em uma nova versão, há **rollback automático** via pipeline CI/CD e versionamento de contratos na **APIM**. | **Responsável:** DevOps / Tech Lead. <br> **Passo 1:** Confirmar falha pós-deploy; executar rollback automatizado; comunicar stakeholders técnicos. |
| **Interoperabilidade** | Integrações externas monitoradas pelo **APIM Analytics**. Se um parceiro falhar, o sistema isola o conector e reenvia as mensagens assim que o serviço remoto estabilizar. | **Responsável:** Arquiteto de Integrações. <br> **Passo 1:** Validar status do endpoint; ativar fila de retry e notificar o responsável externo. |
| **Auditabilidade / Transparência** | Dados de auditoria e linhagem são mantidos no **Purview** e **Log Analytics**, permitindo reconstrução de ações e justificativas em caso de falha. | **Responsável:** Auditor / Compliance. <br> **Passo 1:** Reconciliar diffs de dados com logs; gerar relatório KQL para análise de causa raiz. |
| **Manutenibilidade / Governança Técnica** | Pipelines e infraestrutura possuem **IaC** (Bicep/Terraform) com **drift detection**. Caso o ambiente seja comprometido, pode ser recriado do zero via script automatizado. | **Responsável:** DevOps / Infra. <br> **Passo 1:** Executar `terraform plan` para detectar drift; restaurar ambiente usando último estado válido. |
| **Segurança / Fraude** | Incidentes de segurança são tratados via **Microsoft Sentinel + SOAR**, com playbooks de resposta automática (bloqueio, MFA, isolamento). Logs e artefatos são preservados para forense. | **Responsável:** Analista de Segurança / SOC. <br> **Passo 1:** Confirmar alerta no Sentinel; validar escopo do incidente; acionar playbook de contenção e iniciar investigação. |

</div>

---

#### **Componentes-Chave de Continuidade**

- **Azure Monitor + App Insights:** monitora disponibilidade, métricas de desempenho e alertas automáticos.  
- **Service Bus (DLQ):** reprocessamento de mensagens falhas.  
- **Azure SQL / Dataverse (PITR + CDC):** restauração de dados e replay de eventos.  
- **Log Analytics + Purview:** auditoria e rastreabilidade pós-incidente.  
- **Microsoft Sentinel + Logic Apps (SOAR):** contenção e resposta automatizada.  
- **Terraform/Bicep:** reconstrução completa da infraestrutura e rollback de estado.  
- **CI/CD (GitHub Actions / Azure DevOps):** rollback automático de versões defeituosas.  
- **Redis / Autoscaling / Circuit-breaker:** sustentação de carga e resposta a degradação.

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

