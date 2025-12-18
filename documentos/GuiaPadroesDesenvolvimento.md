<Table>
  <tr>
    <td><a href= "https://www.metro.sp.gov.br/"><img src="img/logo-metrosp.png" alt="Centro Paula Souza" border="0" width="200"></td>
    <td>
      <a href= "https://www.inteli.edu.br/"><img src="img/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
    </td>
  </tr>
</table>

# Nome do Projeto: Arquitetura para Agente de IA – Portfólio de Projetos do Metrô

## Nome do Grupo: Estação JCPB 

## Integrantes:

- <a href="https://www.linkedin.com/in/felipezillo/">Felipe Zillo</a>
- <a href="https://www.linkedin.com/in/fernandobertholdo/">Fernando Bertholdo</a>
- <a href="https://www.linkedin.com/in/giacomo-zema-matizonkas-7ab9072b2/">Giacomo Zema</a>
- <a href="https://www.linkedin.com/in/henrique-botti-6272571a0/">Henrique Botti</a>
- <a href="https://www.linkedin.com/in/joao-guilherme-salomao/">João Guilherme Salomão</a>
- <a href="https://www.linkedin.com/in/lucca-henrique-pereira/">Lucca Henrique Pereira</a>
- <a href="https://www.linkedin.com/in/vinicius-maciel-flor/">Vinícius Maciel Flor</a>

# Sumário



# 1. Introdução

O projeto **Arquitetura – Portfólio de Projetos do Metrô** tem como foco modernizar o ambiente de gestão de portfólio do PMO Corporativo do Metrô-SP, reduzindo tarefas manuais, aumentando a rastreabilidade e preparando a companhia para integrações futuras com agentes inteligentes.  
Para sustentar essa visão, é essencial que todo o código desenvolvido siga padrões consistentes, seguros e alinhados aos requisitos não funcionais priorizados (disponibilidade, desempenho, rastreabilidade e usabilidade).

Este guia consolida as diretrizes de desenvolvimento que devem ser adotadas pela equipe ao implementar uma arquitetura para serviços, APIs, componentes de frontend e integrações, garantindo qualidade técnica, padronização entre repositórios e facilidade de manutenção ao longo da evolução arquitetural do sistema.

## 1.1 Objetivo do Documento

Este documento tem como objetivo estabelecer **padrões de codificação**, **padrões de projeto** e **práticas de desenvolvimento** para o sistema de gestão de portfólio do Metrô-SP, garantindo qualidade, segurança, rastreabilidade e consistência em todo o ciclo de desenvolvimento.

Ao seguir estas diretrizes, a equipe reduz ambiguidades, facilita o trabalho colaborativo, melhora a legibilidade do código e aumenta a previsibilidade de comportamento dos serviços, o que é fundamental em um contexto de alta criticidade operacional e requisitos rígidos de auditoria e conformidade.

# 2. Padrões de Codificação

Os padrões descritos nesta seção devem ser aplicados a todos os módulos do sistema — APIs, serviços de backend, clientes de mensageria, testes automatizados e componentes de frontend.  
São priorizadas convenções de nomenclatura, formatação, comentários e documentação que favoreçam clareza, simplicidade e aderência às boas práticas de desenvolvimento com TypeScript.

## 2.1 Naming Conventions

- Variáveis e Funções: Utilize camelCase
  - Exemplos:
    - ```let userName = "John";``` 
    - ```function calculateTotal() { ... } 

- Classes e Interfaces: Utilize PascalCase
  - Exemplos:
    - ```class UserProfile { ... }``` 
    - ```interface PaymentGateway { ... }```  

- Constantes: Utilize UPPER_CASE com underscores
  - Exemplo:
    - const MAX_USERS = 100; 

## 2.2 Formatação de Código

- Indentação: Utilize 2 espaços para indentação.
- Linhas: Mantenha o comprimento das linhas em até 80 caracteres.
- Chaves: Coloque chaves de abertura na mesma linha.
  - Exemplo:
    ```
    if (condition) {
        // código
    }
    ```

## 2.3 Comentários e Documentação

- Comentários de Linha: Use para explicar lógica complexa.
  - Exemplo: // Calcula o total com desconto

- Comentários de Bloco: Use para documentar funções e classes com JSDoc.
  - Exemplo: 
    ```
    /**
    * Calcula o total de um pedido.
    * @param {number} price - Preço do item.
    * @param {number} quantity - Quantidade do item.
    * @returns {number} Total calculado.
    */
    function calculateTotal(price, quantity) {
        return price * quantity;
    }
    ```

- Documentação da API
  - Utilizar SWAGGER para documentação da API a partir dos comentários do código.
  - Configure uma rota, como /api-docs, para que a documentação gerada pelo Swagger seja facilmente acessível aos desenvolvedores e stakeholders.

# 3. Padrões de Projeto

Os padrões de projeto adotados visam garantir **baixa acoplamento**, **alta coesão** e **extensibilidade** dos serviços que compõem a arquitetura (Audit Service, Search Service, Document Service, Monitor Service, entre outros).  
Sempre que possível, devem ser utilizados padrões reconhecidos para organizar o código, evitar duplicação de lógica e facilitar a evolução incremental do sistema.

## 3.1 Design Patterns

Para este projeto, os seguintes **design patterns** serão priorizados:

- **Repository**: para encapsular o acesso aos dados em PostgreSQL/Azure SQL, Storage de documentos e Redis, isolando a camada de domínio de detalhes de persistência.
- **Service Layer**: para concentrar regras de negócio em serviços de aplicação (por exemplo, serviços de auditoria, busca e documentos), evitando lógica complexa em controladores ou handlers de filas.
- **Adapter**: para integração com serviços externos e de infraestrutura (Azure Service Bus, Azure Cognitive Search, APIs internas do Metrô, SharePoint), traduzindo modelos e contratos externos para objetos internos.
- **Circuit Breaker e Retry** (padrões de resiliência): para chamadas entre serviços e a recursos externos, respeitando as estratégias definidas para disponibilidade e tolerância a falhas.

O uso desses padrões deve ser documentado nos principais serviços, de forma que novos membros da equipe consigam compreender rapidamente a organização do código e os pontos de extensão planejados.

## 3.2 Arquitetura de Software

- A arquitetura adotada segue uma **estrutura em camadas**, alinhada à visão definida no documento de projeto:
  - **Camada de Apresentação**: portal e interface web (ex.: frontend em Angular/SharePoint) responsáveis pela experiência do usuário do PMO e pela exposição de dashboards e funcionalidades de busca.
  - **Camada de Negócios/Serviços**: composta por microserviços e APIs (por exemplo, Audit Service, Search Service, Document Service e Monitor Service), implementados em Node.js com TypeScript, onde residem as regras de negócio, validações e orquestração de fluxos.
  - **Camada de Dados e Infraestrutura**: engloba bancos relacionais (PostgreSQL/Azure SQL), Storage de documentos, Redis (cache), filas/mensageria (Azure Service Bus), além de componentes de observabilidade e telemetria.

Cada camada deve se comunicar apenas por interfaces bem definidas (APIs, mensagens, DTOs), mantendo baixo acoplamento e permitindo que o sistema evolua de forma incremental, com substituição ou escalonamento de serviços de maneira isolada.

# 4. Práticas de Desenvolvimento

As práticas descritas nesta seção orientam como o time deve organizar o trabalho diário de desenvolvimento, incluindo estratégia de testes, revisão de código, uso de ferramentas de qualidade e integração com o pipeline de CI/CD.  
O objetivo é garantir que as entregas sejam frequentes, testáveis e rastreáveis, reduzindo riscos de regressão e problemas em produção.

## 4.1 Testes Automatizados

- Testes Unitários: Utilize Jest para criar testes unitários
  - Exemplo:
    ```
    test('adiciona 1 + 2 para igualar 3', () => {
      expect(1 + 2).toBe(3);
    });
    ```

- Testes de Integração: Como sugestão, utilizar o Cypress para testes de integração.
  - Exemplo: Testar a interação entre componentes de frontend e backend.

- Testes end-to-end: Como sugestão, utilizar o Cypress para testes end-to-end. 
  - Exemplo: Testar um RF de ponta a ponta.

## 4.2 Controle de Qualidade

- Revisão de Código: Todos os commits devem ser revisados por pelo menos um outro desenvolvedor.

- Sugestão: Utilizar ESLint para análise estática de código JavaScript/TypeScript.

## 4.3 Gestão de Qualidade Contínua

### 4.3.1 Cobertura de Testes
- **Meta de Cobertura:** Mínimo 80% para código de produção
- **Ferramentas:** PyTest para backend, Jest para frontend (se aplicável)
- **Comando de Verificação:**
  ```bash
  pytest --cov=architecture --cov=src --cov-report=html
  ```
- **Exceções:** Código de infraestrutura (Dockerfiles, docker-compose.yml) e scripts de automação podem ter cobertura menor

### 4.3.2 Revisão de PRs
- **Checklist de Revisão:**
  - [ ] Código segue padrões de nomenclatura (camelCase, PascalCase, UPPER_CASE)
  - [ ] Funções e classes possuem docstrings (JSDoc/Python docstring)
  - [ ] Testes automatizados incluídos (quando aplicável)
  - [ ] Documentação atualizada (README, Projeto.md, etc.)
  - [ ] Sem duplicação de código
  - [ ] Sem hardcoded credentials ou segredos
  - [ ] CI/CD verde (lint, testes, security scan)

### 4.3.3 Dailies e Comunicação
- **Formato de Daily:**
  - Breve (15-20 min máximo)
  - Foco em bloqueios e alinhamento
  - Sem discussões técnicas aprofundadas (agendar separadamente)

- **Canais de Comunicação:**
  - **Slack/Discord:** Comunicação assíncrona, dúvidas rápidas
  - **Dailies:** Alinhamento síncrono 3x/semana
  - **PRs/Issues:** Discussões técnicas documentadas
  - **Notion/Trello:** Gestão de tarefas e conhecimento

# 5. Ferramentas e Tecnologias

## 5.1 Ferramentas de Desenvolvimento

- Editor de Código: Utilize Visual Studio Code como editor padrão.

- Plugins recomendados: ESLint, Prettier, GitLens.

## 5.2 Tecnologias e Frameworks

- Backend: Utilize Node.js com TypeScript.

- Frontend: Utilize Angular com TypeScript.

