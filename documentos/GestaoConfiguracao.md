<Table>
  <tr>
    <td><a href="https://www.metro.sp.gov.br/"><img src="img/logo-metrosp.png" alt="Metrô SP" border="0" width="200"></a></td>
    <td>
      <a href="https://www.inteli.edu.br/"><img src="img/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
    </td>
  </tr>
</Table>

# Nome do Projeto: Arquitetura para Agente de IA – Portfólio de Projetos do Metrô

## Nome do Grupo: Estação JCPB (Grupo 6)

## Integrantes:

- <a href="https://www.linkedin.com/in/felipezillo/">Felipe Zillo</a>
- <a href="https://www.linkedin.com/in/fernandobertholdo/">Fernando Bertholdo</a>
- <a href="https://www.linkedin.com/in/giacomo-zema-matizonkas-7ab9072b2/">Giacomo Zema</a>
- <a href="https://www.linkedin.com/in/henrique-botti-6272571a0/">Henrique Botti</a>
- <a href="https://www.linkedin.com/in/joao-guilherme-salomao/">João Guilherme Salomão</a>
- <a href="https://www.linkedin.com/in/lucca-henrique-pereira/">Lucca Henrique Pereira</a>
- <a href="https://www.linkedin.com/in/vinicius-maciel-flor/">Vinícius Maciel Flor</a>

---

# Sumário
- [1. Introdução](#1-introdução)
  - [1.1 Objetivo do Documento](#11-objetivo-do-documento)
- [2. Política de Branches](#2-política-de-branches)
  - [2.1 Visão Geral do Gitflow](#21-visão-geral-do-gitflow)
  - [2.2 Estrutura e Nomenclatura das Branches](#22-estrutura-e-nomenclatura-das-branches)
  - [2.3 Diretrizes de Uso das Branches](#23-diretrizes-de-uso-das-branches)
- [3. Políticas de Commit](#3-políticas-de-commit)
  - [3.1 Política de Commits e Push](#31-política-de-commits-e-push)
- [4. Política de Push e Pull Requests](#4-política-de-push-e-pull-requests)
  - [4.1 Políticas de Push](#41-políticas-de-push)
  - [4.2 Pull Requests](#42-pull-requests)
  - [4.3 Critérios de Revisão](#43-critérios-de-revisão)
- [5. Infraestrutura como Código](#5-infraestrutura-como-código)
- [6. Gestão de Arquivos Sensíveis](#6-gestão-de-arquivos-sensíveis)
  - [6.1 Gestão de Segredos](#61-gestão-de-segredos)
- [7. Política de Rollback](#7-política-de-rollback)
- [8. Registro de Variáveis de Ambiente](#8-registro-de-variáveis-de-ambiente)
- [9. Versionamento e Releases](#9-versionamento-e-releases)
- [10. CI/CD (GitHub Actions)](#10-cicd-github-actions)
- [11. Auditoria e Rastreabilidade](#11-auditoria-e-rastreabilidade)
- [12. Organização do Repositório](#12-organização-do-repositório)
- [13. Ferramentas e Padrões](#13-ferramentas-e-padrões)
- [14. Anexos — templates](#14-anexos--templates)
  - [14.1 Template de título/descrição de PR](#141-template-de-títulodescrição-de-pr)
  - [14.2 Template de commit (corpo opcional)](#142-template-de-commit-corpo-opcional)
  - [14.3 Padrões de nomenclatura (resumo)](#143-padrões-de-nomenclatura-resumo)
- [15. Referências](#15-referências)

---

# 1. Introdução
Este documento consolida as políticas e práticas de gestão de configuração do projeto, garantindo rastreabilidade, auditabilidade, segurança e qualidade ao longo das sprints. Ele complementa o `GestaoProjeto.md` (processos e avaliação por sprint) e o `Projeto.md` (documentação técnica do sistema).

**Escopo**
- Gestão de versionamento (branches, tags), mensagens de commit, Pull Requests (PRs), revisão de código e estratégias de merge.
- Garantia de qualidade automatizada (lint, testes, verificação de segurança) via CI/CD.
- Gestão de segredos e variáveis de ambiente; política de rollback; Infraestrutura como Código (IaC).
- Organização do repositório e evidências de rastreabilidade (Trello ↔ GitHub).

**Público-alvo**
- Todo o time (devs, PO/SM), orientadores e stakeholders do PMO para auditorias de práticas.

## 1.1 Objetivo do Documento
Estabelecer diretrizes claras e acionáveis de gestão de configuração para que o time mantenha consistência, qualidade e conformidade com os requisitos do parceiro e do módulo.

# 2. Política de Branches
Adotamos um fluxo baseado no **Gitflow** para isolar trabalho em andamento, preservar uma linha principal estável e permitir releases auditáveis.

## 2.1 Visão Geral do Gitflow
O Gitflow organiza o trabalho de desenvolvimento em ramos paralelos e controlados. `main` guarda o código preparado para produção, enquanto `develop` centraliza integrações contínuas. Branches temáticas (`feature/*`, `release/*`, `hotfix/*`) sustentam a entrega incremental e correções emergenciais mantendo rastreabilidade.

## 2.2 Estrutura e Nomenclatura das Branches
Branches principais:
- **`main`**: linha de base estável; recebe apenas merges de `release/*` e `hotfix/*` via *merge commit*.
- **`develop`**: integração contínua; recebe merges de `feature/*` e prepara `release/*` (preferir *squash merge*).
- **`feature/<slug>`**: incremento atômico por card/issue; nasce de `develop` e retorna para `develop`.
- **`release/<versao-semver>`**: estabiliza uma entrega; nasce de `develop`, fecha em `main` e sofre *back-merge* para `develop`.
- **`hotfix/<slug>`**: correção urgente; nasce de `main`, fecha em `main` e sofre *back-merge* para `develop`.

Padrão de nomenclatura (minúsculas, hífens como separadores):

Tipo | Padrão | Exemplo
--|--|--
feature | `feature/<slug-descritivo>` | `feature/avaliacao-riscos-sprint1`
release | `release/<versao-semver>` | `release/0.2.0`
hotfix | `hotfix/<slug-descritivo>` | `hotfix/ajuste-matriz-risco`
chore | `chore/<slug>` | `chore/atualiza-ci`
docs | `docs/<slug>` | `docs/atualiza-projeto-rnfs`

## 2.3 Diretrizes de Uso das Branches
- Cada funcionalidade nasce em `feature/*` criada a partir de `develop`; mantenha branches curtas e focadas.
- Merges de `feature/*` para `develop` devem ocorrer via PR com *squash* para preservar histórico limpo.
- Branches `release/*` iniciam em `develop` e encerram em `main` com *merge commit*; faça *back-merge* imediato para `develop`.
- Branches `hotfix/*` sempre iniciam em `main`; após aprovação, faça merge em `main` e *back-merge* para `develop`.
- Commits diretos em `main` e `develop` são proibidos; configure Proteções de Branch no GitHub para reforçar a regra.
- Apague branches remotas após o merge para evitar acúmulo de trabalho obsoleto.

## 2.4 Proteções de Branch no GitHub (obrigatórias)
Configure em Settings → Branches → Branch protection rules:

`main`
- Exigir Pull Request (sem push direto).
- Aprovações: mínimo de 2 revisores; descartar aprovações obsoletas após novos commits.
- Status checks obrigatórios antes do merge: lint, testes, verificação de links e security scan (nomes devem coincidir com os workflows do repositório).
- Exigir que a branch esteja atualizada com a base antes do merge.
- Exigir resolução de conversas/comentários pendentes.
- Exigir commits assinados (se possível).
- Estratégia de merge permitida: somente Merge commit.
- Bloquear force push e deleção.

`develop`
- Exigir Pull Request (sem push direto).
- Aprovações: pelo menos 1 revisor.
- Status checks obrigatórios: mesmos de `main`.
- Exigir resolução de conversas/comentários pendentes.
- Estratégia de merge permitida: somente Squash merge.
- Bloquear force push e deleção.

`release/*` e `hotfix/*` (regras por padrão de nome)
- Exigir Pull Request para merges direcionados a `main`.
- Aprovações: 2 para `release/*` → `main`; 2 para `hotfix/*` → `main` (pode ser reduzido para 1 em incidentes, mediante anuência do time).
- Status checks obrigatórios e resolução de conversas.

Configurações adicionais no repositório
- Habilitar “Automatically delete head branches” após merge.
- Opcional: habilitar Merge Queue em `main` para filas de merges com checks consistentes.

## 2.5 Estratégias de Merge permitidas (GitHub)
- `main`: permitir apenas Merge commit.
- `develop`: permitir apenas Squash merge.
- Desabilitar Rebase merge no repositório para evitar reescrita indevida de histórico em PRs.

## 2.6 Guia rápido — criação de branches (CLI)
Criação de feature a partir de `develop`:
```
git switch develop
git pull origin develop
git switch -c feature/<slug-descritivo>
git push -u origin feature/<slug-descritivo>
```
Abrir PR no GitHub: base = `develop`, compare = `feature/<slug...>`.

Criação de hotfix a partir de `main`:
```
git switch main
git pull origin main
git switch -c hotfix/<slug-descritivo>
git push -u origin hotfix/<slug-descritivo>
```
Abrir PR no GitHub: base = `main`, compare = `hotfix/<slug...>`. Após merge em `main`, faça back-merge para `develop`.

# 3. Políticas de Commit
Adote **Conventional Commits** para padronizar o histórico e facilitar automações (changelogs, versionamento semântico).

Formato recomendado:
```
<tipo>(<escopo opcional>): <resumo no imperativo>

<corpo opcional explicando motivação/decisões/impactos>
<footer opcional com refs a issues, PRs ou BREAKING CHANGE>
```

Tipos suportados e quando usar:
- **feat** — nova funcionalidade para o usuário ou sistema.
- **fix** — correção de bug.
- **docs** — atualizações de documentação.
- **style** — ajustes que não alteram comportamento (formatação, espaçamento).
- **refactor** — melhoria estrutural sem alterar comportamento observável.
- **test** — criação ou ajuste de testes automatizados.
- **chore** — tarefas de build, dependências ou housekeeping.
- **build** — mudanças em pipelines de build ou dependências que afetam empacotamento.
- **ci** — atualizações em scripts/pipelines de CI/CD.

**Proibido**
- Mensagens vagas como “melhorias”, “ajustes” ou “update”.
- Uso de emojis ou prefixos não padronizados.
- Commits que misturam múltiplos assuntos sem relação clara.

Inclua referências a PRs e, quando aplicável, ao card do Trello (ex.: `Refs #42 / Trello ABC-123`).

## 3.1 Política de Commits e Push
- Realize commits pequenos, frequentes e coerentes; evite acumular trabalho amplo em um único commit.
- Preferir *rebase* local antes de abrir PR para manter histórico limpo.
- Não execute *force push* em branches compartilhadas; só use em `feature/*` sem PR aberto e com alinhamento prévio.
- Assine commits via GPG sempre que possível para garantir não repúdio.

# 4. Política de Push e Pull Requests
## 4.1 Políticas de Push
- É proibido fazer `push` diretamente para `main` ou `develop`; toda contribuição passa por branch dedicada + PR.
- Garanta que a branch local esteja atualizada com `develop` antes de enviar novos commits.
- Configure o repositório com Proteção de Branches para bloquear merges sem revisão e status checks aprovados.
- Habilite no repositório: “Automatically delete head branches” após merge para manter a higiene.
- Estratégias de merge alinhadas às regras: `main` somente Merge commit; `develop` somente Squash merge (desabilitar rebase no repositório).

## 4.2 Pull Requests
- Título seguindo Conventional Commits simplificado (ex.: `docs: atualiza política de rollback`).
- Descrição contendo contexto, decisão, links para cards Trello/issues e evidências (prints, logs, artefatos).
- Checklist mínimo: lint/CI verde, testes executados, documentação atualizada quando necessário, DoR/DoD atendidos.
- Mantenha PRs pequenos (< 300 linhas líquidas sempre que possível) para facilitar revisão.

## 4.3 Critérios de Revisão
- `feature/*` → `develop`: pelo menos **1 aprovação**; `release/*`/`hotfix/*` → `main`: **2 aprovações**.
- Revisores verificam funcionalidade, impacto, testes automatizados, cobertura mínima de 60%, padrões de código e ausência de duplicidade.
- Utilize **CODEOWNERS** para áreas sensíveis (segurança, dados, infraestrutura).
- Solicite alterações com comentários objetivos e sugestões aplicáveis.
- Após aprovação e merge em `develop`, o Scrum Master da sprint conduz o merge das releases aprovadas para `main` ao final da iteração.

# 5. Infraestrutura como Código
- Uso obrigatório de Docker para padronizar ambientes de desenvolvimento e produção.
- Na raiz do repositório manter: `Dockerfile`(s), `.dockerignore` e `docker-compose.yml` capazes de subir toda a stack com um único comando (`docker compose up`).
- Cada serviço/contêiner deve possuir `Dockerfile` próprio quando houver customizações específicas.
- Versionar artefatos de IaC (ex.: Terraform, Ansible) em `/infra`, documentando procedimentos de *provisioning* e *teardown*.
- Manter paridade entre ambientes (desenvolvimento, homologação, produção), registrando diferenças em arquivos `.tfvars` ou `.env` específicos.

# 6. Gestão de Arquivos Sensíveis
- Manter `.gitignore` robusto bloqueando senhas, chaves privadas, dumps e arquivos de configuração locais (`.env`, `.env.local`, `.env.dev`, `.env.prod`).
- Documentar as diferenças esperadas entre arquivos de configuração por ambiente para evitar usos incorretos.
- Nunca versionar dados sensíveis ou credenciais diretamente no repositório.
- Auditar periodicamente o histórico em busca de segredos expostos e remover qualquer ocorrência identificada.

## 6.1 Gestão de Segredos
- Utilizar GitHub Secrets ou cofre corporativo para armazenar credenciais utilizadas por pipelines e ambientes.
- Fornecer apenas placeholders em `.env.example`; nunca expor valores reais.
- Definir políticas de rotação periódica e princípio do menor privilégio para acesso a segredos.
- Habilitar varredura automática de segredos (secret scanning) e bloquear `push` que contenham credenciais acidentalmente.

# 7. Política de Rollback
- Documentar o fluxo de rollback no repositório (`docs/rollback.md`) com responsável e contatos.
- Passos mínimos:
  1. Identificar a tag/commit estável anterior e validar seu estado.
  2. Criar branch de restauração ou selecionar a tag para redeploy.
  3. Executar o deploy da versão estável seguindo o procedimento padrão.
  4. Abrir `hotfix/*` com a correção definitiva quando aplicável.
  5. Comunicar o time e stakeholders (PMO) sobre o incidente, impacto, causa e ações de mitigação registrando em `GestaoProjeto.md`.

# 8. Registro de Variáveis de Ambiente
- Manter um `.env.example` atualizado com todas as variáveis exigidas pela aplicação, sem valores sensíveis.
- Descrever brevemente cada variável para orientar time e revisores.
- Alinhar a criação de arquivos `.env` locais com base no `.env.example` e evitar divergências entre ambientes.

Exemplo:
```
PMO_API_BASE_URL= # Endpoint base para integração com o PMO
POWERBI_WORKSPACE_ID= # Identificador do workspace do Power BI utilizado no projeto
SHAREPOINT_SITE_URL= # URL do site SharePoint com insumos do portfólio
LOG_LEVEL=info # Nível padrão de logs (info, warn, error)
```

# 9. Versionamento e Releases
- Adotar **SemVer** (`MAJOR.MINOR.PATCH`) para releases.
- Criar tags anotadas no merge de `release/*` para `main` (ex.: `v0.2.0`).
- Manter `CHANGELOG.md` atualizado a cada release.
- Hotfixes incrementam a porção `PATCH` (ex.: `v0.2.1`).

# 10. CI/CD (GitHub Actions)
- Pipelines de CI em PRs (`feature/*`, `develop`) devem executar lint, testes automatizados, verificação de links e *security scan* básico.
- Gerar artefatos (PDFs, diagramas, relatórios) quando o processo exigir e disponibilizar nos PRs.
- Configurar *status checks* obrigatórios em `develop` e `main` antes de permitir merges.
- Em fluxos de CD, exigir aprovação manual para promover artefatos a ambientes de homologação/produção, registrando responsáveis.
- Utilizar `pre-commit` (markdownlint, yamllint, hadolint etc.) para garantir qualidade local antes do push.

# 11. Auditoria e Rastreabilidade
- Aplicar branch protection em `main` e `develop`, exigindo revisões e *status checks* aprovados.
- Assinar commits quando aplicável e vincular PRs a cards do Trello para rastrear requisitos.
- Utilizar `CODEOWNERS` para áreas sensíveis, garantindo revisão por responsáveis.
- Preservar logs do CI/CD como evidências de auditoria e conformidade.

# 12. Organização do Repositório
Estrutura sugerida (ajuste conforme crescimento do projeto):
```
/documentos     # Documentação principal (Projeto.md, GestaoProjeto.md, GestaoConfiguracao.md, anexos)
/scripts        # Utilitários de automação (lint, build de PDFs, etc.)
/infra          # Infraestrutura como Código (Terraform, Docker, Ansible)
/.github        # Workflows de Actions, templates de PR/issue, CODEOWNERS
```

# 13. Ferramentas e Padrões
- Git/GitHub, GitHub Actions e `pre-commit` para padronização local.
- Linters e verificação de links/ortografia para Markdown.
- SAST opcional (CodeQL ou equivalente) caso código executável seja incorporado.
- Monitorar métricas de cobertura de testes para garantir o mínimo estabelecido (≥ 60%).

# 14. Anexos — templates
## 14.1 Template de título/descrição de PR
```
Título: <tipo>(<escopo>): <resumo claro>

Contexto
- O que motivou a mudança? Quais decisões arquiteturais/processuais?
- Links: card Trello, issues, documentos relacionados.

Entregas
- [ ] Lint/CI verde
- [ ] Docs atualizadas (se necessário)
- [ ] Evidências (prints/artefatos)
- [ ] DoR/DoD atendidos

Riscos e impactos
- Possíveis efeitos colaterais, mitigação e plano de rollback (se aplicável).
```

## 14.2 Template de commit (corpo opcional)
```
<tipo>(<escopo>): <resumo no imperativo>

- Motivação/decisão
- Evidência/print/link
- Refs: #<issue> / Trello <card>
```

## 14.3 Padrões de nomenclatura (resumo)
Tipo | Padrão | Exemplo
--|--|--
branch | `feature/<slug>` | `feature/avaliacao-riscos-sprint1`
tag | `v<semver>` | `v0.2.0`
arquivo env | `.env.example` | (apenas chaves esperadas, sem valores)

# 15. Referências
- `GestaoProjeto.md` — critérios e avaliações por sprint.
- `Projeto.md` — documento técnico (RNFs, simulações, riscos).
- Board Trello do grupo — planejamento e rastreabilidade das entregas.
- Conventional Commits: https://www.conventionalcommits.org/en/v1.0.0/
- GitFlow: https://nvie.com/posts/a-successful-git-branching-model/
- Padrões de commits (iuricode): https://github.com/iuricode/padroes-de-commits
- Docker — documentação oficial: https://docs.docker.com/
- Best Practices for Writing Dockerfiles: https://docs.docker.com/develop/develop-images/dockerfile_best-practices/
