<table>
  <tr>
    <td><a href= "https://www.metro.sp.gov.br/"><img src="img/logo-metrosp.png" alt="Metrô de São Paulo" border="0" width="200"></a></td>
    <td>
      <a href= "https://www.inteli.edu.br/"><img src="img/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0" width="200"></a>
    </td>
  </tr>
</table>

# Arquitetura Final

## Nome do Grupo: Estação JCPB

## Integrantes:

- <a href="https://www.linkedin.com/in/felipe-zillo/">Felipe Zillo</a>
- <a href="https://www.linkedin.com/in/fernandobertholdo/">Fernando Bertholdo</a>
- <a href="https://www.linkedin.com/in/giacomo-zema-matizonkas-7ab9072b2/">Giacomo Zema</a>
- <a href="https://www.linkedin.com/in/henrique-botti-6272571a0/">Henrique Botti</a>
- <a href="https://www.linkedin.com/in/joao-guilherme-salomao/">João Guilherme Salomão</a>
- <a href="https://www.linkedin.com/in/lucca-henrique-pereira/">Lucca Henrique Pereira</a>
- <a href="https://www.linkedin.com/in/vinicius-maciel-flor/">Vinícius Maciel Flor</a>

# Sumário

1. [Business Drivers](#1-business-drivers)
2. [Riscos e Oportunidades como Requisitos Não Funcionais](#2-riscos-e-oportunidades-como-requisitos-não-funcionais)
3. [Seleção e Foco dos RNFs](#3-seleção-e-foco-dos-rnfs)
4. [Simulação do Sistema Atual](#4-simulação-do-sistema-atual)
5. [Decisões Arquiteturais e Simulação do Novo Sistema](#5-decisões-arquiteturais-e-simulação-do-novo-sistema)
6. [Medições Finais](#6-medições-finais)
7. [Conclusão – Avaliação dos Resultados](#7-conclusão--avaliação-dos-resultados)

# Storytelling de Dados da Arquitetura do Sistema Novo

Este documento consolida a **evolução arquitetural do sistema**, narrando como o projeto evoluiu ao longo das sprints — das motivações iniciais até os resultados medidos.
O foco é evidenciar o **racional de decisões**, os **Requisitos Não Funcionais (RNFs)** controlados e os **impactos observados** com a nova arquitetura.

> _As evidências podem incluir imagens, vídeos, gráficos, simulações, slides ou outros artefatos multimídia, sempre considerando a audiência técnica e executiva (Inteli e parceiro externo)._

---

## 1. Business Drivers

- **Cenário do sistema atual:** O Metrô de São Paulo gerencia seu vasto portfólio de projetos estratégicos com uma governança robusta, porém a operação é **fortemente dependente de processos manuais**, planilhas e múltiplas plataformas não integradas (SharePoint, Power BI). Este modelo atingiu seu limite de escalabilidade, gerando ineficiência, inconsistências e falta de agilidade.

- **Evidências:**

  <img src="./img/arquitetura_final/current_architecture.png" alt="Arquitetura Atual do Sistema" width="700"/>

- **Pitch:** A transformação digital não é mais uma opção, mas uma **necessidade estratégica**. Para que o Metrô-SP continue a inovar, é imperativo modernizar a arquitetura que suporta sua gestão de projetos, preparando-a para a era da automação e da inteligência artificial. O custo operacional oculto, manifestado em uma taxa de erros de **15-25%** e milhares de horas gastas em trabalho manual, justifica o investimento em uma plataforma integrada e resiliente.

---

## 2. Riscos e Oportunidades como Requisitos Não Funcionais

- **Principais riscos e oportunidades:** A análise do ambiente atual revelou riscos que ameaçam a eficiência e a segurança, mas também apontou para oportunidades claras de otimização. Cada risco foi transformado em um Requisito Não Funcional (RNF) para guiar a nova arquitetura.

- **Evidências:**

| Risco Atual | Oportunidade Estratégica (RNF) | Impacto no Negócio |
| :--- | :--- | :--- |
| **Fragmentação de Dados** | **Rastreabilidade e Integridade:** Garantir uma fonte única da verdade. | Redução de **15-25%** nos erros de dados. |
| **Processos Manuais** | **Eficiência e Desempenho:** Automatizar tarefas repetitivas. | Economia de **2.400-4.000 horas/mês** em trabalho administrativo. |
| **Indisponibilidade** | **Disponibilidade e Confiabilidade:** Assegurar operação contínua. | SLA de disponibilidade superior a **99.5%**. |
| **Baixa Rastreabilidade** | **Segurança e Auditabilidade:** Criar trilhas de auditoria imutáveis. | Conformidade com regulações e mitigação de riscos legais. |

- **Pitch:** Ao tratar riscos como **direcionadores estratégicos**, a nova arquitetura se torna um investimento com retorno claro e mensurável. A proposta não é apenas mitigar problemas, mas **transformar vulnerabilidades em vantagens competitivas**, alinhando a tecnologia aos objetivos de longo prazo do Metrô-SP.

---

## 3. Seleção e Foco dos RNFs

- **RNFs selecionados:** Para maximizar o impacto, foram selecionados **quatro RNFs críticos**: Disponibilidade (99,9%), Escalabilidade e Desempenho, Rastreabilidade e Auditabilidade, e Usabilidade com Busca Inteligente.

- **Critérios de seleção:** A priorização foi baseada no valor de negócio, risco operacional e alinhamento com a estratégia de automação do Metrô-SP. A seleção foi guiada pela pergunta: "O que é essencial para construir uma base sólida para o futuro da gestão de portfólio no Metrô-SP?"

- **Evidências e pitch:**

  <img src="../documentos/img/arquitetura_final/rnfs_diagram.png" alt="Comparativo de RNFs AS-IS vs TO-BE" width="800"/>
  *Figura 2: Comparativo dos RNFs críticos, mostrando a evolução do estado atual (AS-IS) para o proposto (TO-BE).*

  O foco nestes quatro pilares garante uma fundação para um sistema **resiliente, auditável, performático e centrado no usuário**.

---

## 4. Simulação do Sistema Atual

- **Cenários simulados:** Para quantificar as vulnerabilidades, o sistema "AS-IS" foi submetido a cenários de carga e falha. Os experimentos simularam picos de acesso e falhas de infraestrutura para medir o comportamento do sistema sob pressão.

- **Evidências:**

  <img src="./img/arquitetura_final/graphics_rnfs.png" alt="Gráficos de RNFs" width="800"/>

  Os resultados da simulação comprovaram as limitações:
  - **Disponibilidade:** Tempo de recuperação de até **3 dias** em caso de falha.
  - **Desempenho:** Latência para geração de relatórios atingindo **dezenas de segundos**.
  - **Rastreabilidade:** Impossibilidade de rastrear **8-12% das ações**.

- **Pitch:** A simulação não é apenas um exercício técnico; é a **prova irrefutável** de que a arquitetura atual é um gargalo para o crescimento. Os dados coletados representam **risco operacional, perda de produtividade e decisões estratégicas baseadas em informações imprecisas**.

---

## 5. Decisões Arquiteturais e Simulação do Novo Sistema

- **Táticas e decisões aplicadas:** A nova arquitetura "TO-BE" foi desenhada para endereçar diretamente as vulnerabilidades identificadas. As principais táticas incluem:
  - **Disponibilidade:** Arquitetura **multi-AZ** com balanceamento de carga, health checks e circuit breakers.
  - **Desempenho:** **Filas assíncronas (Azure Service Bus)**, cache distribuído (Redis) e CDN.
  - **Rastreabilidade:** **Serviço de auditoria append-only** com hash (SHA-256).

- **Evidências:**

  <img src="./img/arquitetura_final/architecture_proposal.png" alt="Arquitetura Proposta do Sistema" width="700"/>

- **Pitch:** A nova arquitetura é uma **reimaginação completa** de como a tecnologia pode servir ao negócio. As simulações da arquitetura "TO-BE" demonstram o impacto positivo: tempo de recuperação reduzido para **menos de 4 horas**, latência p95 **abaixo de 300ms** e **100% de rastreabilidade** dos eventos críticos.

---

## 6. Medições Finais

- **Medição estrutural (estática) e comportamental (dinâmica):** Os resultados da nova arquitetura, validados por simulações e testes, demonstram uma melhoria significativa em todos os RNFs críticos. As medições comprovam o sucesso da evolução arquitetural.

- **Evidências e pitch:**

  <img src="./img/arquitetura_final/operational_impact.png" alt="Gráfico de Impacto Operacional" width="800"/>

| Indicador | Sistema Atual (AS-IS) | Novo Sistema (TO-BE) | Melhoria | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Disponibilidade do Sistema** | ~95% | >99,5% | +4,5% | ✅ Superado |
| **Tempo de Recuperação (MTTR)** | Até 3 dias | <4 horas | Redução de 95% | ✅ Superado |
| **Taxa de Erros em Dados** | 10-25% | <5% | Redução de 50-80% | ✅ Superado |
| **Latência p95** | Segundos/Minutos | <300ms | Redução >95% | ✅ Superado |
| **Rastreabilidade de Ações** | 88-92% | 100% | +8-12% | ✅ Superado |
| **Tempo de Geração de Relatórios** | Dias | Minutos | Redução de 99% | ✅ Superado |

  Os números não mentem. A nova arquitetura não apenas cumpre as metas, mas as supera, entregando um sistema mais rápido, confiável e seguro.

---

## 7. Conclusão – Avaliação dos Resultados

- **Síntese dos resultados:** A evolução arquitetural representa um marco na jornada de transformação digital do Metrô-SP. Os resultados obtidos validam as decisões tomadas e demonstram o potencial de uma arquitetura moderna para impulsionar a eficiência, a segurança e a inovação.

- **Tradeoffs e lições aprendidas:** A principal concessão foi a complexidade introduzida pela arquitetura de microsserviços, que exige uma curva de aprendizado e novas ferramentas de monitoramento. A lição aprendida é que a **observabilidade** (logs, métricas e traces) não é um luxo, mas uma necessidade para gerenciar sistemas distribuídos com eficácia.

- **Pitch final:** O projeto entregou mais do que uma nova arquitetura; entregou uma **plataforma para o futuro**. A transição de um sistema fragmentado para uma arquitetura integrada, automatizada e inteligente eleva o PMO Corporativo a um novo patamar de excelência. A evolução arquitetural não é o fim da jornada, mas o **começo de uma nova era** para a gestão de portfólio no Metrô-SP, marcada pela inteligência, agilidade e excelência operacional.

  <img src="./img/arquitetura_final/sprint_timeline.png" alt="Timeline de Sprints" width="800"/>

