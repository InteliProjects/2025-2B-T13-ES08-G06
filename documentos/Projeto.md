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
_(Insira aqui uma tabela com probabilidade × impacto dos riscos identificados.)_

### Riscos ligados ao sistema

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

