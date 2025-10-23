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

