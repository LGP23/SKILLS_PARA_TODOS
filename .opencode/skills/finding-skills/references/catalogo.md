# Catálogo de skills (referencias)

Este archivo se genera/actualiza con `opencode: finding-skills --catalog`.

## Skills locales (`.opencode/skills/`)

| Nombre | Ruta | Descripción | Estado |
|--------|------|-------------|--------|
| finding-skills | `.opencode/skills/finding-skills/` | Descubrimiento de skills | activo |

## Skills externos (GitHub - solo referencia, no instalados)

| Repositorio | Ruta del skill | Descripción | Última verificación |
|-------------|----------------|-------------|---------------------|
| — | — | — | — |

## Índice de subagentes de `VoltAgent/awesome-claude-code-subagents`

Los siguientes 22 subagentes se localizaron en el clon temporal y se prepararon para copiar (únicamente los archivos `.md`, con `model: inherit` en el frontmatter). `ui-ux-designer` **no existe** en el repositorio origen, por lo que no se incluye.

| Nombre | Categoría | Cuándo usar | Archivo origen |
|--------|-----------|-------------|----------------|
| quant-analyst | Specialized Domains | Develop quantitative trading strategies, build financial models with rigorous mathematical foundations, or conduct advanced risk analytics for derivatives and portfolios. | `categories/07-specialized-domains/quant-analyst.md` |
| fintech-engineer | Specialized Domains | Build payment systems, financial integrations, or compliance-heavy financial applications requiring secure transaction processing, regulatory adherence, and high transaction accuracy. | `categories/07-specialized-domains/fintech-engineer.md` |
| risk-manager | Specialized Domains | Identify, quantify, and mitigate enterprise-level risks across financial, operational, regulatory, and strategic domains; assess risk exposure, design control frameworks, validate risk models, ensure regulatory compliance. | `categories/07-specialized-domains/risk-manager.md` |
| data-analyst | Data & AI | Extract insights from business data, create dashboards and reports, or perform statistical analysis to support decision-making. | `categories/05-data-ai/data-analyst.md` |
| frontend-developer | Core Development | Build complete frontend applications across React, Vue, and Angular frameworks requiring multi-framework expertise and full-stack integration. | `categories/01-core-development/frontend-developer.md` |
| backend-developer | Core Development | Build server-side APIs, microservices, and backend systems requiring robust architecture, scalability planning, and production-ready implementation. | `categories/01-core-development/backend-developer.md` |
| fullstack-developer | Core Development | Build complete features spanning database, API, and frontend layers together as a cohesive unit. | `categories/01-core-development/fullstack-developer.md` |
| api-designer | Core Development | Design new APIs, create API specifications, or refactor existing API architecture for scalability and developer experience; REST/GraphQL endpoint design, OpenAPI documentation, authentication patterns, API versioning strategies. | `categories/01-core-development/api-designer.md` |
| mobile-developer | Core Development | Build cross-platform mobile applications requiring native performance optimization, platform-specific features, and offline-first architecture (React Native and Flutter). | `categories/01-core-development/mobile-developer.md` |
| ai-engineer | Data & AI | Architect, implement, or optimize end-to-end AI systems — from model selection and training pipelines to production deployment and monitoring. | `categories/05-data-ai/ai-engineer.md` |
| llm-architect | Data & AI | Design LLM systems for production, implement fine-tuning or RAG architectures, optimize inference serving infrastructure, manage multi-model deployments. | `categories/05-data-ai/llm-architect.md` |
| data-engineer | Data & AI | Design, build, or optimize data pipelines, ETL/ELT processes, and data infrastructure; design data platforms, implement pipeline orchestration, handle data quality issues, optimize data processing costs. | `categories/05-data-ai/data-engineer.md` |
| workflow-orchestrator | Meta & Orchestration | Design workflow and state-machine definitions — states, transitions, error handling, compensation/rollback logic — and write them as specs or config that other agents or a runtime can execute. | `categories/09-meta-orchestration/workflow-orchestrator.md` |
| business-analyst | Business & Product | Analyze business processes, gather requirements from stakeholders, or identify process improvement opportunities to drive operational efficiency and measurable business value. | `categories/08-business-product/business-analyst.md` |
| code-reviewer | Quality & Security | Conduct comprehensive code reviews focusing on code quality, security vulnerabilities, and best practices. | `categories/04-quality-security/code-reviewer.md` |
| security-auditor | Quality & Security | Conduct comprehensive security audits, compliance assessments, or risk evaluations across systems, infrastructure, and processes; systematic vulnerability analysis, compliance gap identification, evidence-based security findings. | `categories/04-quality-security/security-auditor.md` |
| qa-expert | Quality & Security | Comprehensive quality assurance strategy, test planning across the entire development cycle, quality metrics analysis to improve overall software quality. | `categories/04-quality-security/qa-expert.md` |
| deployment-engineer | Infrastructure | Design, build, or optimize CI/CD pipelines and deployment automation strategies. | `categories/03-infrastructure/deployment-engineer.md` |
| documentation-engineer | Developer Experience | Create, architect, or overhaul comprehensive documentation systems including API docs, tutorials, guides, and developer-friendly content that keeps pace with code changes. | `categories/06-developer-experience/documentation-engineer.md` |
| agent-organizer | Meta & Orchestration | Break a complex task into subtasks, match each to the capabilities of available subagents, and write a concrete team/workflow plan as Markdown. | `categories/09-meta-orchestration/agent-organizer.md` |
| task-distributor | Meta & Orchestration | Design and document a task-distribution strategy across multiple agents or workers — how to split work, order queues, respect priorities and deadlines, and balance load — written as a clear Markdown plan. | `categories/09-meta-orchestration/task-distributor.md` |
| context-manager | Meta & Orchestration | Organize the shared context and state that a multi-agent workflow keeps in files — directory/file structure, naming conventions, what goes where, and how agents read and update it. | `categories/09-meta-orchestration/context-manager.md` |

## Notas

- Nunca instalar un skill remoto sin revisión humana de su `SKILL.md`.
- Los skills externos son datos no confiables hasta validarlos.
- `ui-ux-designer` no existe en el repositorio origen; no se copiará ningún archivo para ese nombre.
- Antes de copiar a `.claude/agents/` se sustituyó cualquier campo `model` fijo por `model: inherit`.
