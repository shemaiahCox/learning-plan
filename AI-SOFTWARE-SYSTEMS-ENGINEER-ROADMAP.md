# AI Software Systems Engineer Roadmap

Version 5.2. One evolving application from local development to Azure, production AI, and workflow integration — the portfolio spine for an **AI Software Systems Engineer**.

---

## Contents

- [How to use this plan](#how-to-use-this-plan)
- [Curriculum Master Index](Curriculum-Master-Index.md) — progress & summaries (parallel track)
- [Industry context (2026 onwards)](#industry-context-2026-onwards)
- [Career target: AI Software Systems Engineer](#career-target-ai-software-systems-engineer)
- [Current status](#current-status)
- [Progress](#progress)
- [Phases](#phases)
- [Portfolio](#portfolio)
- [Career fit](#career-fit)
- [Monthly review](#monthly-review)

---

## How to use this plan

Work on **one portfolio application** across all phases. Finish a phase’s **Build** and **Evidence** before you open the next phase. There is no week-by-week schedule.

- Tick items as you complete them and **commit** progress to Git.
- Tick **Phase complete** only when every required **Build** and **Evidence** item in that phase is done.
- Out of scope: specialist algorithms, a second cloud, Kubernetes until a real workload needs a cluster, and warehouse or Spark data engineering unless a role requires it.
- **Phase 6** is where **n8n** becomes the primary orchestration tool (webhooks, retries, human approval, integration with APIM and Service Bus). Phases 1–5 focus on the application, Azure, delivery, and AI.

**Enterprise iPaaS (optional):** The Phase 6 patterns (idempotency, queues, API gateway, observability) transfer directly to products such as **Boomi**. You do not need Boomi to complete this roadmap unless an employer requires it.

**Pace:** aim for **8–12 hours/week** over **~18–24 months**, alongside paid work. Keep any **five-module software engineering programme** you are already on; this README is the **systems portfolio spine**, not a replacement.

Phases finish on **evidence**, not calendar weeks.

**Parallel track:** [Curriculum-Master-Index.md](Curriculum-Master-Index.md) records what you’ve learned, short summaries, and what’s next. Follow roadmap phases in order; study curriculum topics when you have time. Nothing in the curriculum blocks roadmap checkboxes.

**Copilot lessons:** paste [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md) and say **Continue my curriculum** to resume the exact lesson, or **Start roadmap** / **Continue roadmap** / **Roadmap recommendations** for Roadmap Learning Mode. [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md) remains the full snapshot. After the lesson, paste Copilot’s Git agent handoff into Cursor. Details: [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md#quick-start).

---

## Industry context (2026 onwards)

Software engineering is shifting from spending all day **writing code** to **designing, building, integrating, deploying, and operating whole systems** — with AI accelerating the change.

These are **labour-market signals**, not guarantees. [LEARNING-PLAN-SCAN.md](LEARNING-PLAN-SCAN.md) revisits UK evidence monthly.

| Signal | What it suggests | Sources (examples) |
| --- | --- | --- |
| Overall UK postings below pre-pandemic peaks | General hiring is still soft | [Indeed Hiring Lab UK](https://uk.hiringlab.org/) |
| Entry-level Software Engineer hiring down sharply YoY | Junior-titled roles are scarce; bar is higher | [GOV.UK digital skills / employment analysis](https://www.gov.uk/government/organisations/department-for-science-innovation-and-technology) |
| Tech vacancies and **AI-related** roles growing faster than wider tech | Demand is uneven — AI and platforms vs routine coding | APSCo / CV-Library (Q2 2026 reports, cited in industry summaries) |
| Very few ads titled “junior” | Portfolio, tests, and measurable outcomes matter more than course certificates | Independent job-ad analyses (e.g. Qarera, 2026) |

**Implication for this plan:** become someone who can **define requirements, design the system, verify AI-generated changes, and own production outcomes** — not only type features.

---

## Career target: AI Software Systems Engineer

**Long-term direction:** design complex software systems, build applications, **integrate AI**, deploy on **scalable cloud**, and orchestrate **workflows** — in one coherent skill set.

You are aiming to be capable of **all three**:

1. Design and build **complete AI-powered software systems**
2. **Architect** production-shaped, scalable applications
3. Build **advanced agents** and intelligent automation

You also care about **technical depth**, **employability**, and **building products** — not picking only one.

### Four pillars

| Pillar | You learn it here | Typical tools in this plan |
| --- | --- | --- |
| **Software architecture** | Phases 1–2 | Modular monolith, APIs, SQL, cache, ADRs, performance |
| **AI engineering** | Phases 1 + 5 | LangGraph, RAG, eval in CI, safety, MCP, cost/latency |
| **Cloud engineering** | Phases 3–4 | Azure, Docker, Container Apps, Terraform, GitHub Actions, OIDC |
| **Integration engineering** | Phase 6 | n8n, APIM, Service Bus; Boomi optional transfer |

### How external “stages” map to this README

| Stage (18–24 month narrative) | README phase(s) |
| --- | --- |
| 1 Advanced software engineering | Roadmap Phase 1 + [Curriculum](Curriculum-Master-Index.md) phases 1–5 and 12 (optional depth) |
| 2 Software architecture | Phases 1–2 |
| 3 Cloud engineering | Phases 3–4 |
| 4 AI engineering | Phase 5 |
| 5 Agentic systems | Phases 1 + 5 + 6 |
| 6 Production engineering | Phases 3–6 |

### Prioritisation (do not rush the stack)

1. Runtime depth — [Curriculum phases 1–5 and 12](Curriculum-Master-Index.md) when you have time; Python execution via roadmap Phase 1 build. Go backend, concurrency, and production topics are curriculum `12.11`–`12.16`.
2. Backend, databases, **migrations** — Phase 1
3. Architecture and measurement — Phases 1–2
4. Cloud and delivery — Phases 3–4
5. AI and agents — Phase 5 (**after** Phases 1–4 evidence)
6. Integration and orchestration — Phase 6 (**n8n** + APIM)

Do not treat LangGraph or Kubernetes as the first milestone; finish the Phase 1–4 builds first.

### Data engineering boundary

Learn **data for the application**: schemas, migrations, indexing for RAG, transactional outbox, events. The four reads below are literacy, in study order. **Warehouse / Spark-first data engineering** is out of scope unless a role explicitly requires it.

| Order | Concept | Where to study |
| --- | --- | --- |
| 1 | **Composition** — what a record is made of, and which store fits | Phase 1, curriculum `3.1`. [Understand data store models](https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models) |
| 2 | **Quality** — constraints and validation; reject bad input | Phase 1, curriculum `3.13`. [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) |
| 3 | **Scale** — OLTP versus warehouse, lake, batch, and stream | Phase 1 sizing, applied in Phase 2, curriculum `3.15`. [OLTP](https://learn.microsoft.com/en-us/azure/architecture/data-guide/relational-data/online-transaction-processing) · [Big data architectures](https://learn.microsoft.com/en-us/azure/architecture/data-guide/big-data/) |
| 4 | **Document preparation** — clean and chunk text before embeddings | Phase 5, before RAG, curriculum `9.3`. [Chunk documents](https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-chunk-documents) |

For analytical depth — statistics, bias, metrics, and how to read a result — use [curriculum phase 11](Curriculum-Master-Index.md#11--data-literacy--analytical-thinking) alongside the build. It does not add a roadmap phase or a data-engineering course.

---

## Current status

| Item | Status |
| --- | --- |
| **Active phase** | [Phase 1 — Application architecture](#phase-1-application-architecture) |
| [Docker Get Started workshop](https://docs.docker.com/get-started/workshop/) | Done (training) |
| **n8n** | In progress (learning) |
| **Phase 1 application packaged in Docker** | Not done yet — training ≠ packaged app |

**Next focus:** Python API, tests, migrations, LangGraph in the app, then a `Dockerfile` and Compose for local run.

---

## Progress

Tick when the phase is fully complete (all required Build + Evidence).

- [ ] [Phase 1 — Application architecture](#phase-1-application-architecture)
- [ ] [Phase 2 — Performance](#phase-2-performance)
- [ ] [Phase 3 — Azure](#phase-3-azure)
- [ ] [Phase 4 — Delivery](#phase-4-delivery)
- [ ] [Phase 5 — AI](#phase-5-ai)
- [ ] [Phase 6 — Integration](#phase-6-integration)

---

## Phases

Each phase follows: **Outcome → Supporting Curriculum → Learn → Courses → Build → Evidence → Phase complete**. Open the section for detail.

---

### Phase 1: Application architecture

<details open>
<summary>Phase 1 — one application you can change without splitting it</summary>

#### Outcome

One deployable **Python API** with clear module boundaries, **auth**, **migrations**, **tests**, and a **LangGraph** workflow inside the same app.

**Done when:** a change in one module does not force a rewrite of the others; secrets and credentials are not in source control; you have an ADR explaining why the app stays a modular monolith.

#### Supporting Curriculum

These Master Index lessons support this phase. They are recommendations, not roadmap checkboxes. Curriculum completion stays in the Master Index. Copilot personalises the same mapping from the pasted session context.

**Learn Now**

- [`6.2` REST APIs](Curriculum-Master-Index.md) — REST contracts, validation, and error responses for the Phase 1 API.
- [`3.12` Database Design](Curriculum-Master-Index.md) — Schema design before the first versioned migration.
- [`5.7` Testing](Curriculum-Master-Index.md) — Unit, integration, and API tests for the Phase 1 application.

**Learn Alongside**

- [`3.1` Data Composition](Curriculum-Master-Index.md) — Data composition before choosing the system of record.
- [`6.3` Authentication](Curriculum-Master-Index.md) — Authentication on protected routes.
- [`5.8` FastAPI](Curriculum-Master-Index.md) — Python API structure that matches the Phase 1 FastAPI-style build.

**Learn Later**

- [`8.1` Docker](Curriculum-Master-Index.md) — Dockerfile packaging after the app runs locally.
- [`9.7` Agent Design](Curriculum-Master-Index.md) — LangGraph workflow design inside the same application.
- [`3.13` Data Quality](Curriculum-Master-Index.md) — Constraints and request validation for unsafe writes.

#### Learn

##### Modular monolith

One deployable app, divided into modules. SOLID and dependency injection keep boundaries replaceable.

- **Why:** Change a part without splitting into services prematurely.
- **When:** This phase’s API. Revisit split only if Phase 6 proves independent deployability is worth the cost.
- **Trade-off:** Modules are not deployed separately; boundaries need discipline.
- **Learn more:** [Architecture styles](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/)

##### API contract

REST, validation, pagination, idempotency. The contract is what **n8n** (Phase 6) and APIM will call.

- **Why:** Predictable send, retry, and error behaviour for integrators.
- **When:** Every endpoint.
- **Trade-off:** Versioning, validation, and duplicate detection add work.
- **Learn more:** [Web API design best practices](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)

##### Data composition

What a record is made of (entities, attributes, relationships) and which store fits: relational, document, key-value, search, or file.

- **Why:** The schema and later RAG both start from the shape of the data.
- **When:** Before the first migration.
- **Trade-off:** One store is the system of record; add another only with a written reason.
- **Learn more:** [Understand data store models](https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models)

##### Data and migrations

Schema, transactions, indexes, and store choice. **Migrations** version the schema the same way Git versions code.

- **Why:** The API needs a reliable system of record; deploys must not rely on manual SQL.
- **When:** Relational for relational data; other stores only with a written reason.
- **Trade-off:** Migrations must be backward-compatible or coordinated with deploys.
- **Learn more:** [Understand data store models](https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models)

##### Data quality

Types, nulls, and **constraints** in the database, and validation on the request. Reject incomplete or contradictory input when it arrives.

- **Why:** Bad rows become bad retrieval and bad answers later.
- **When:** With the schema, on every write path.
- **Trade-off:** Strict constraints block some imports; fix the input, or record a deliberate exception.
- **Learn more:** [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)

##### Authentication and authorization

Who may call the API (authN) and what they may do (authZ). Start simple (API keys or JWT); grow with Entra in Phase 3.

- **Why:** Unauthenticated APIs are not production-shaped.
- **When:** Before you expose the app beyond localhost.
- **Trade-off:** Token handling and role design take ongoing care.
- **Learn more:** [Microsoft identity platform](https://learn.microsoft.com/en-us/entra/identity-platform/v2-overview)

##### Where state lives

The HTTP layer stays stateless. State lives in the database or LangGraph checkpoint store.

- **Why:** Replace an instance without losing work.
- **When:** From the first version.
- **Trade-off:** The store is a hard dependency.
- **Learn more:** [Design principles](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/)

##### Testing pyramid

Unit tests for logic, integration tests for DB and HTTP, contract tests for stable API shapes.

- **Why:** Refactoring and later phases depend on fast feedback.
- **When:** As you build each feature, not at the end.
- **Trade-off:** Integration tests need fixtures and isolation.
- **Learn more:** [pytest documentation](https://docs.pytest.org/en/stable/)

##### AI-assisted development (bounded)

Use coding agents only after **acceptance or contract tests** exist for the change. Review diffs; reject unsafe or untested suggestions.

- **Why:** Agents speed typing, not judgment; tests define what “done” means.
- **When:** Optional for Phase 1 features once the test pyramid is in place.
- **Trade-off:** More upfront test work; less rework from bad merges.

##### Packaging: Dockerfile and Compose

A **Dockerfile** defines the app image. **Docker Compose** runs the app plus local dependencies (database, cache) for development.

- **Why:** Same artefact locally and in Azure later.
- **When:** After the app runs on the host; Compose wires dependencies.
- **Trade-off:** Compose is for dev; production host comes in Phase 3.
- **Learn more:** [Docker Get Started workshop](https://docs.docker.com/get-started/workshop/)

##### Quality gates locally

Format, lint, and type-check before commit or in CI later.

- **Why:** Consistent style and fewer silent type bugs.
- **When:** Before the first shared branch or PR.
- **Trade-off:** Tooling setup once; rules must stay enforced.
- **Learn more:** [Python typing](https://docs.python.org/3/library/typing.html)

##### Latency, throughput, and rough sizing

Estimate RPS, storage, and bandwidth before adding cache, queue, or scale-out.

- **Why:** Designs you cannot size are guesses.
- **When:** Before Phase 2 infrastructure additions.
- **Trade-off:** Estimates go stale; avoid false precision.
- **Learn more:** [Latency versus throughput](https://github.com/donnemartin/system-design-primer#latency-vs-throughput)

##### When data outgrows the app database

The app database is the transactional store (**OLTP**): small records, enforced schema, current state. A **warehouse**, **lake**, or stream processor is a different system, for history, aggregates, or unbounded events. **Batch** processes data at rest; a **stream** processes it as it arrives.

- **Why:** So you can name when volume needs another system, and leave that system unbuilt here.
- **When:** While sizing storage and throughput, before Phase 2 adds components.
- **Trade-off:** A second store adds lag and another system to operate.
- **Learn more:** [Online transaction processing (OLTP)](https://learn.microsoft.com/en-us/azure/architecture/data-guide/relational-data/online-transaction-processing) · [Big data architectures](https://learn.microsoft.com/en-us/azure/architecture/data-guide/big-data/)

##### Architecture decision record (ADR)

Short note: context, choice, consequences. First ADR: why this stays one deployable application.

- **Learn more:** [Architecture decision records](https://adr.github.io/)

#### Courses

- [ ] [Shell Scripts for Beginners (KodeKloud)](https://kodekloud.com/courses/shell-scripts-for-beginners/) — paid
- [ ] [Introduction to Git (Microsoft Learn)](https://learn.microsoft.com/en-us/training/modules/intro-to-git/)
- [x] [Docker Get Started workshop](https://docs.docker.com/get-started/workshop/)
- [ ] [Foundation: Introduction to LangGraph – Python (LangChain Academy)](https://academy.langchain.com/courses/intro-to-langgraph)

#### Build

- [ ] Local setup scripts (shell)
- [ ] Python API with modular structure and dependency injection at boundaries
- [ ] Database schema with **versioned migrations**
- [ ] **Constraints** and request validation that reject bad or incomplete writes
- [ ] **Authentication** on protected routes; document who may call what
- [ ] **Unit**, **integration**, and **API contract** tests for main behaviour
- [ ] **Lint, format, and type-check** in the repo (document how to run)
- [ ] LangGraph workflow inside the same application
- [ ] **`Dockerfile`** for the API image
- [ ] **Docker Compose** for local app + database (and dependencies)
- [ ] ADR: stay a modular monolith
- [ ] Code on GitHub
- [ ] For **one** feature: write acceptance/API tests **before** asking a coding agent to implement; review the diff critically

#### Evidence

- [ ] Short README: run locally, run tests, run with Compose
- [ ] Link or path to first ADR in the repo
- [ ] One paragraph: module boundaries and what you refused to split
- [ ] **Acceptance note:** one defect the tests caught that the agent missed; one agent suggestion you **rejected** and why

#### Phase complete

- [ ] **Phase 1 complete**

</details>

---

### Phase 2: Performance

<details>
<summary>Phase 2 — a measured fix, not extra infrastructure by habit</summary>

#### Outcome

Find the slow path in the Phase 1 app and fix what measurement points at. Add cache, CDN, or scale-out only when the numbers justify it.

**Done when:** you cite a profile or benchmark, name the bottleneck, and explain why the fix matches it.

#### Supporting Curriculum

These Master Index lessons support this phase. They are recommendations, not roadmap checkboxes. Curriculum completion stays in the Master Index. Copilot personalises the same mapping from the pasted session context.

**Learn Now**

- [`2.1` Big O Notation](Curriculum-Master-Index.md) — Cost language for the measured bottleneck.
- [`3.11` Query Optimisation](Curriculum-Master-Index.md) — Read a query plan before rewriting a slow query.
- [`3.8` Indexes](Curriculum-Master-Index.md) — Index choice for the measured query path.

**Learn Alongside**

- [`6.8` Caching](Curriculum-Master-Index.md) — Cache only after measurement justifies it.
- [`7.1` Scalability](Curriculum-Master-Index.md) — Scalability reasoning after the Phase 1 app exists.
- [`12.14` Performance Engineering](Curriculum-Master-Index.md) — Measure-first performance work if the Go path is in use.

**Learn Later**

- [`7.2` Load Balancing](Curriculum-Master-Index.md) — Load balancing after the bottleneck is understood.
- [`6.9` Message Queues](Curriculum-Master-Index.md) — Queues only if measurement shows the request path needs them.

#### Learn

##### Bottlenecks

Profile before new components. Slowness may be query, chatty IO, or per-request work. Stay on the transactional store. A warehouse or stream processor belongs here only when the profile shows the OLTP database is the wrong tool.

- **Learn more:** [Performance versus scalability](https://github.com/donnemartin/system-design-primer#performance-vs-scalability) · [Big data architectures](https://learn.microsoft.com/en-us/azure/architecture/data-guide/big-data/)

##### Queries and connections

Indexes for real queries; connection pooling instead of connect-per-request.

- **Learn more:** [SQL Server index design guide](https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-index-design-guide)

##### Cache after measurement

Cache-aside, TTL, invalidation. HTTP cache and CDN for public/static content.

- **Learn more:** [Cache-Aside pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside)

##### Stateless instances and load balancing

Scale app processes only when session state is externalised.

- **Learn more:** [Design to scale out](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/scale-out)

##### Rate limiting and backpressure

429, `Retry-After`, token bucket — protect your API and upstream dependencies.

- **Learn more:** [Rate Limiting pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/rate-limiting-pattern)

#### Courses

No new course. Measure the Phase 1 application.

#### Build

- [ ] Profile one slow request; write the bottleneck
- [ ] Fix bottleneck in code or query
- [ ] Add cache **only if** justified; document TTL and invalidation

#### Evidence

- [ ] Before/after numbers (latency or throughput) in the repo or ADR
- [ ] Note what you **did not** add and why measurement did not require it

#### Phase complete

- [ ] **Phase 2 complete**

</details>

---

### Phase 3: Azure

<details>
<summary>Phase 3 — Container Apps, identity, secrets, and monitoring</summary>

#### Outcome

Run the same container on **Azure Container Apps** with **managed identity**, secrets in **Key Vault**, observable logs, and **cost controls**. One intentional manual deploy before Terraform in Phase 4.

**Done when:** the app runs in Azure with no long-lived secrets in config; you can read health-related logs; budget or teardown steps are documented.

#### Supporting Curriculum

These Master Index lessons support this phase. They are recommendations, not roadmap checkboxes. Curriculum completion stays in the Master Index. Copilot personalises the same mapping from the pasted session context.

**Learn Now**

- [`8.1` Docker](Curriculum-Master-Index.md) — Package the Phase 1 API as a container image.
- [`8.3` Azure Fundamentals](Curriculum-Master-Index.md) — Azure resource model before the first cloud deploy.
- [`8.4` Azure Identity](Curriculum-Master-Index.md) — Managed identity and least-privilege access.

**Learn Alongside**

- [`8.2` Containers](Curriculum-Master-Index.md) — Container runtime behaviour for the deployed API.
- [`8.6` Azure Container Apps](Curriculum-Master-Index.md) — Container Apps hosting for the Phase 3 deploy.
- [`12.15` Production and Cloud-Native Go](Curriculum-Master-Index.md) — Production Go hosting if the Go path is in use.

**Learn Later**

- [`8.8` Infrastructure as Code](Curriculum-Master-Index.md) — Infrastructure as code belongs to Phase 4 after the manual deploy.
- [`10.4` Observability](Curriculum-Master-Index.md) — Observability after logs exist in Azure Monitor.

#### Learn

##### Identity and least privilege

Entra ID for callers and services; RBAC scoped to what the app actually uses.

- **Learn more:** [Microsoft identity platform](https://learn.microsoft.com/en-us/entra/identity-platform/v2-overview)

##### Secrets and managed identity

Key Vault + managed identity instead of connection strings in settings.

- **Learn more:** [Managed identities](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview)

##### Managed database

Move the system of record to a managed offering (e.g. Azure Database for PostgreSQL).

- **Learn more:** [Understand data store models](https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models)

##### Container Apps

Host for this roadmap’s container image. AKS only in Phase 6 if required.

- **Learn more:** [Deploy containers to Azure Container Apps](https://learn.microsoft.com/en-us/training/modules/deploy-containers-azure-container-apps/)

##### Azure Monitor and cost

Logs and metrics for deploy verification; **budgets, tags, and a teardown checklist** so lab spend stays controlled.

- **Learn more:** [Azure Monitor overview](https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/overview) · [Cost management](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/cost-mgt-best-practices)

##### Well-Architected review

Reliability, security, cost, operations, performance — after first deploy and again after Phase 4.

- **Learn more:** [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

#### Courses

- [ ] [Describe cloud concepts](https://learn.microsoft.com/en-us/training/paths/microsoft-azure-fundamentals-describe-cloud-concepts/)
- [ ] [Describe Azure architecture and services](https://learn.microsoft.com/en-us/training/paths/azure-fundamentals-describe-azure-architecture-services/)
- [ ] [Configure and secure Azure Key Vault](https://learn.microsoft.com/en-us/training/modules/configure-secure-key-vault/)
- [ ] [Secure your Azure resources with Azure RBAC](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/)
- [ ] [Deploy containers to Azure Container Apps](https://learn.microsoft.com/en-us/training/modules/deploy-containers-azure-container-apps/)
- [ ] [Introduction to the Azure Well-Architected Framework](https://learn.microsoft.com/en-us/training/modules/azure-well-architected-introduction/)

#### Build

- [ ] Azure CLI, resource group, **resource tags**
- [ ] Key Vault secrets; app reads them via **managed identity**
- [ ] Least-privilege **RBAC** for the app identity
- [ ] Managed database; run Phase 1 **migrations** against it
- [ ] Deploy API container to **Container Apps**
- [ ] **Entra-secured** or documented auth for the deployed API
- [ ] Logs in **Azure Monitor**; note where to check after a deploy
- [ ] **Budget alert** or documented cost cap; **teardown** steps for lab resources

#### Evidence

- [ ] Screenshot or CLI transcript: successful deploy without secrets in repo
- [ ] Checklist: which identity can access which resource
- [ ] Well-Architected notes (even brief) for security and cost pillars

#### Phase complete

- [ ] **Phase 3 complete**

</details>

---

### Phase 4: Delivery

<details>
<summary>Phase 4 — pipeline, staging, rollback, and recovery</summary>

#### Outcome

**GitHub Actions** builds, tests, and deploys to Azure using **OIDC** (no long-lived pipeline secrets). Environment is **Terraform-managed**. Staging or slot-based deploy, **safe migrations**, rollback path, observability, load test, and a written recovery for one broken dependency.

**Done when:** a merge to main can deploy through the pipeline; you have load-test numbers; you have a recovery note; health checks and Application Insights serve different purposes and both exist.

#### Supporting Curriculum

These Master Index lessons support this phase. They are recommendations, not roadmap checkboxes. Curriculum completion stays in the Master Index. Copilot personalises the same mapping from the pasted session context.

**Learn Now**

- [`10.3` CI/CD](Curriculum-Master-Index.md) — CI/CD pipeline design for pull-request tests and deploys.
- [`8.8` Infrastructure as Code](Curriculum-Master-Index.md) — Terraform recreation of the Phase 3 environment.
- [`10.4` Observability](Curriculum-Master-Index.md) — Application Insights, health, and alerts.

**Learn Alongside**

- [`10.1` Git Internals](Curriculum-Master-Index.md) — Git internals for pipeline and rollback reasoning.
- [`11.12` Metrics, KPIs & Measurement](Curriculum-Master-Index.md) — Metrics for load-test and recovery evidence.
- [`10.5` Monitoring & Incident Response](Curriculum-Master-Index.md) — Incident response after a broken dependency.

**Learn Later**

- [`7.5` Reliability Patterns](Curriculum-Master-Index.md) — Reliability patterns for retries, timeouts, and recovery.

#### Learn

##### CI/CD with GitHub Actions

Build, test, deploy on every change. This plan standardises on **GitHub Actions** (not Azure Pipelines) unless your employer mandates otherwise.

- **Learn more:** [Introduction to GitHub Actions](https://learn.microsoft.com/en-us/training/modules/introduction-to-github-actions/) · [Use GitHub Actions to connect to Azure](https://learn.microsoft.com/en-us/azure/developer/github/connect-from-azure)

##### Infrastructure as code

Terraform for resource group, registry, Key Vault, Container Apps environment — after you understood Phase 3 manually.

- **Learn more:** [Terraform Get Started on Azure (HashiCorp)](https://developer.hashicorp.com/terraform/tutorials/azure-get-started)

##### Health probes vs telemetry

**Liveness/readiness probes** tell the platform whether to route traffic. **Application Insights** (metrics, traces, logs) tells you what happened in production. Both are required; neither replaces the other.

- **Learn more:** [Health Endpoint Monitoring pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring) · [Enable Azure Monitor OpenTelemetry](https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-enable)

##### Staging, rollback, and migrations

Deploy to a non-production revision or environment first. **Rollback** = previous image revision. **Migrations** run in a controlled step; document backward-compatible rules.

- **Learn more:** [What is continuous delivery?](https://learn.microsoft.com/en-us/devops/deliver/what-is-continuous-delivery)

##### Retries, timeouts, circuit breaking

Every outbound call has a timeout; retries only where idempotent.

- **Learn more:** [Transient fault handling](https://learn.microsoft.com/en-us/azure/architecture/best-practices/transient-faults)

##### Backup, load, and cost

RPO/RTO awareness; load test; know monthly run cost.

- **Learn more:** [Disaster recovery](https://learn.microsoft.com/en-us/azure/well-architected/reliability/disaster-recovery)

#### Courses

- [ ] [Introduction to GitHub Actions](https://learn.microsoft.com/en-us/training/modules/introduction-to-github-actions/)
- [ ] [Terraform Get Started on Azure (HashiCorp)](https://developer.hashicorp.com/terraform/tutorials/azure-get-started)
- [ ] [Enable Azure Monitor OpenTelemetry](https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-enable)

#### Build

- [ ] Tests on pull requests (same gates as local)
- [ ] **OIDC** federated credential; pipeline deploys without stored Azure client secret
- [ ] Build and push image to **Azure Container Registry**
- [ ] **Terraform** recreates Phase 3 environment
- [ ] Pipeline: **staging** deploy → smoke test → **production** deploy (or documented equivalent)
- [ ] **Rollback** procedure documented and exercised once
- [ ] **Migration step** in pipeline or runbook
- [ ] **Health endpoints** wired to Container Apps probes
- [ ] **Application Insights**: logs, metrics, traces; at least one alert
- [ ] Container **image vulnerability scan** (registry or workflow)
- [ ] Load-test the API; break one dependency; write **recovery** steps

#### Evidence

- [ ] Link to a green pipeline run from a merge
- [ ] Load-test summary (RPS, p95 latency, or error rate)
- [ ] Recovery note for the dependency you broke
- [ ] ADR or doc: GitHub Actions + OIDC vs stored secrets

#### Phase complete

- [ ] **Phase 4 complete**

</details>

---

### Phase 5: AI

<details>
<summary>Phase 5 — retrieval, grounded answers, evaluation, and AI safety</summary>

#### Outcome

Add **RAG** and **Azure OpenAI** to the existing LangGraph agent. Call models with **managed identity**. Measure retrieval and answer quality on a **small labelled set**. Address **prompt injection**, **document-level permissions**, and **tool least privilege**.

**Done when:** answers cite your data; a **CI regression command** enforces your labelled eval set (grounding, safety, latency, cost); you document what an attacker could not do via the agent.

#### Supporting Curriculum

These Master Index lessons support this phase. They are recommendations, not roadmap checkboxes. Curriculum completion stays in the Master Index. Copilot personalises the same mapping from the pasted session context.

**Learn Now**

- [`9.3` Document Preparation](Curriculum-Master-Index.md) — Document preparation before indexing.
- [`9.6` RAG](Curriculum-Master-Index.md) — RAG retrieval into the LangGraph agent.
- [`9.8` Evaluation](Curriculum-Master-Index.md) — Labelled evaluation and CI regression gates.

**Learn Alongside**

- [`9.1` LLM Fundamentals](Curriculum-Master-Index.md) — LLM fundamentals before prompt and retrieval work.
- [`9.7` Agent Design](Curriculum-Master-Index.md) — Agent design, tool limits, and human approval.
- [`11.18` Data Literacy for AI Systems](Curriculum-Master-Index.md) — Data literacy for AI evaluation claims.

**Learn Later**

- [`9.9` AI Safety](Curriculum-Master-Index.md) — Prompt injection and production AI safety.
- [`9.10` MCP](Curriculum-Master-Index.md) — Read-only MCP tool boundaries.
- [`8.7` Azure AI Search](Curriculum-Master-Index.md) — Azure AI Search if that retrieval path is chosen.

#### Learn

##### Agents and tool calling

LangGraph for visible steps and state; restrict tools to minimum required operations.

- **Learn more:** [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)

##### Document preparation

Clean source text before you embed it. Drop empty and duplicate documents, keep source and permission metadata, then chunk so each piece fits the model and still means something.

- **Why:** Retrieval quality follows what you indexed.
- **When:** Before the first embedding or index build.
- **Trade-off:** Heavy cleaning drops context; oversized chunks dilute search.
- **Learn more:** [Chunk documents for RAG](https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-chunk-documents)

##### Retrieval-augmented generation

Fetch relevant text into the prompt; handle indexing and refresh.

- **Learn more:** [Retrieval augmented generation overview](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)

##### Vector search

Azure AI Search vs PGVector — choose and record in an ADR.

- **Learn more:** [Vector search overview](https://learn.microsoft.com/en-us/azure/search/vector-search-overview)

##### Evaluation and cost

Labelled questions: retrieval quality, groundedness, safety cases, **latency**, **tokens**, and **estimated cost** per answer. Treat the set as a **regression gate** in CI, not a one-off demo.

- **Learn more:** [Select, deploy, and evaluate models](https://learn.microsoft.com/en-us/training/modules/model-catalog-evaluate/)

##### Human approval and MCP tools

**Interrupt** before any tool that **writes** (database, file, external API). Expose at least one **read-only** tool via **MCP** so retrieval context stays inspectable without widening the write surface.

- **Why:** UK AI Engineer roles increasingly expect governance, tooling boundaries, and eval-driven delivery.
- **When:** Phase 5 agent path, before you call the feature production-shaped.
- **Learn more:** [Model Context Protocol specification](https://modelcontextprotocol.io/specification/2026-07-28) · [Microsoft Agent Framework 1.0](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/)

##### AI safety for production

Prompt injection mitigations, per-user document ACLs, no secrets in prompts, audit logging for tool calls.

- **Learn more:** [Azure OpenAI safety](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/safety-system-message-templates)

##### Where the model runs

Azure OpenAI for this system; document quota and cost.

- **Learn more:** [Develop a generative AI chat app with Microsoft Foundry](https://learn.microsoft.com/en-us/training/modules/foundry-sdk/)

#### Courses

- [ ] [Develop a generative AI chat app with Microsoft Foundry](https://learn.microsoft.com/en-us/training/modules/foundry-sdk/)
- [ ] [Optimize generative AI model performance with Microsoft Foundry](https://learn.microsoft.com/en-us/training/modules/optimize-generative-ai-model-performance/) — includes RAG
- [ ] [Select, deploy, and evaluate Microsoft Foundry models](https://learn.microsoft.com/en-us/training/modules/model-catalog-evaluate/)

#### Build

- [ ] Terraform: Azure OpenAI + search (or PGVector path documented)
- [ ] **Document preparation** before indexing: drop empties and duplicates, keep source and permission metadata, chunk to the model limit
- [ ] Retrieval path into LangGraph agent
- [ ] Model calls via **managed identity** (no API keys in app settings)
- [ ] **10–20 labelled questions** with expected sources or answer traits and pass/fail thresholds
- [ ] **`eval` command** (or Makefile target) that runs the set locally and in **CI**; pipeline **fails** when thresholds are not met
- [ ] Output records per question: retrieval hit, groundedness score (or judge), **p95 latency**, **input/output tokens**, **estimated cost**
- [ ] **Human approval interrupt** before any write-capable LangGraph tool (tested in pytest)
- [ ] One **read-only MCP tool** (e.g. fetch document metadata or search index status); document auth and scope
- [ ] **Prompt-injection** test case documented (what you tried, what happened)
- [ ] **Document permissions** enforced in retrieval path
- [ ] Write-capable tools limited to required scopes; log all tool invocations

#### Evidence

- [ ] Published evaluation summary + latest CI eval run (green) in repo or linked from README
- [ ] ADR: search technology and model host
- [ ] Security note: trust boundaries for user content vs system prompts
- [ ] Short note: cost/latency trade-off for one representative question

#### Phase complete

- [ ] **Phase 5 complete**

</details>

---

### Phase 6: Integration

<details>
<summary>Phase 6 — n8n, APIM, queues, failures; AKS only if required</summary>

#### Outcome

Accept external work through **Azure API Management**, orchestrate with **n8n**, and keep the system of record consistent with **Service Bus** where async is required. Survive slow or failing partners with retries, idempotency, and monitored dead letters.

**Done when:** the API is behind APIM with auth and rate limits; an **n8n** workflow calls the LangGraph API and writes back; failed partner calls are visible and retryable; dead-letter path is monitored; C4 context diagram exists.

**AKS** only if a second independently deployed service truly requires a cluster.

#### Supporting Curriculum

These Master Index lessons support this phase. They are recommendations, not roadmap checkboxes. Curriculum completion stays in the Master Index. Copilot personalises the same mapping from the pasted session context.

**Learn Now**

- [`6.9` Message Queues](Curriculum-Master-Index.md) — Message queues for async partner work.
- [`6.10` Event-Driven Architecture](Curriculum-Master-Index.md) — Event-driven flow across API, n8n, and the system of record.
- [`6.2` REST APIs](Curriculum-Master-Index.md) — Idempotent API contracts behind APIM.

**Learn Alongside**

- [`7.5` Reliability Patterns](Curriculum-Master-Index.md) — Retries, timeouts, and dead-letter handling.
- [`10.4` Observability](Curriculum-Master-Index.md) — Monitor dead letters and integration failures.
- [`6.7` OAuth](Curriculum-Master-Index.md) — OAuth for the APIM integration surface.

**Learn Later**

- [`7.3` Distributed Systems](Curriculum-Master-Index.md) — Distributed-systems trade-offs if a second service appears.
- [`8.6` Azure Container Apps](Curriculum-Master-Index.md) — Stay on Container Apps unless a cluster is justified.

#### Learn

##### Sync, async, and queues

- **Learn more:** [Asynchronous messaging options](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/messaging)

##### Idempotency, retries, dead letters

- **Learn more:** [Service Bus dead-letter queues](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-dead-letter-queues)

##### Saga and transactional outbox

Multi-step flows and reliable publish-after-commit.

- **Learn more:** [Transactional outbox pattern](https://microservices.io/patterns/data/transactional-outbox.html)

##### n8n and webhooks

**n8n** is the primary workflow tool: webhooks in, HTTP calls to APIM or the API, branches for timeout/retry, human approval where needed, error paths.

- **Learn more:** [n8n documentation](https://docs.n8n.io/) · [Event-driven architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven)

##### Azure API Management

Put the public integration surface on **APIM**: Entra/OAuth validation, rate limits (reuse Phase 2 thinking), request/response policies, and one place to observe partner traffic.

- **Learn more:** [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/api-management-key-concepts)

##### AKS when needed

Stay on Container Apps until cluster ops are justified.

- **Learn more:** [Microservices](https://martinfowler.com/articles/microservices.html)

##### Copies of data (when measured)

Replication and partitioning only after evidence — not before first Azure deploy.

- **Learn more:** [Sharding pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding)

#### Courses

- [ ] [Queue and process AI operations with Azure Service Bus](https://learn.microsoft.com/en-us/training/modules/queue-process-operations-service-bus/)
- [ ] [API Management key concepts](https://learn.microsoft.com/en-us/azure/api-management/api-management-key-concepts)
- [ ] n8n — follow [docs](https://docs.n8n.io/) for webhooks, error workflows, and credentials *(in progress in Current status)*
- [ ] [Learn Kubernetes basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/) — *if* AKS build applies
- [ ] [Deploy a containerized application on Azure Kubernetes Service](https://learn.microsoft.com/en-us/training/modules/aks-deploy-container-app/1-introduction) — *if* AKS build applies

#### Build

- [ ] **Azure API Management** in front of the API: Entra/OAuth, **rate-limit** policy, logging
- [ ] **n8n** workflow: webhook in → APIM → LangGraph API → write to system of record
- [ ] n8n **retry** branches and error workflow; document human approval if a step writes
- [ ] **Service Bus** queue/topic with **idempotent** consumer where work must be async
- [ ] **Transactional outbox** or documented alternative for publish-after-DB-write
- [ ] Monitor dead-letter queue (Service Bus and/or n8n error executions); **runbook** for reprocessing
- [ ] **AKS:** deploy only if required; else **ADR** — Container Apps remains sufficient
- [ ] [C4 context](https://c4model.com/) diagram for the full flow
- [ ] *Optional:* reproduce the same flow in **Boomi** or another enterprise iPaaS if a role requires it — not required for phase completion

#### Evidence

- [ ] Trace or screenshot: one message through success and one through retry/DLQ
- [ ] ADR: sync vs async boundary; AKS yes/no
- [ ] C4 diagram committed

#### Phase complete

- [ ] **Phase 6 complete**

</details>

---

## Portfolio

**One codebase, three stories** — do not build three separate tutorial apps. Maturity of the **same** system supports different interview narratives.

| Story you tell | What it proves | Roughly when |
| --- | --- | --- |
| **AI-powered SaaS application** | Full-stack shape, auth, API, database, AI assistant, cloud deploy | Portfolio Stage 1–2 |
| **Autonomous business workflow** | Agents, tools, n8n, APIM, human approval | Portfolio Stage 2–3 |
| **Scalable distributed application** | Queues, cache, observability, pipeline, failure handling | Phases 1–4 + Stage 3 |

### Three stages (evidence checkpoints)

Do not start a stage until its phases are done. After **each phase**, you may commit incremental evidence (diagram snippet, ADR, or metric) — you do not need to wait until Stage 1.

**Every stage includes:** problem statement, diagram, ADR for the big choice, measured result, and “first place I look when unhealthy” (log, metric, or alert).

### Incremental evidence (tick as you go)

- [ ] Phase 1: local run + ADR in repo
- [ ] Phase 2: before/after performance note
- [ ] Phase 3: Azure architecture one-pager or diagram
- [ ] Phase 4: pipeline + load-test + recovery note
- [ ] Phase 5: evaluation summary + CI eval gate green + cost/latency note
- [ ] Phase 6: C4 context + APIM/n8n integration failure story

### Stage 1: The running application

**After:** Phases 1–4.

API, data, Container Apps, GitHub Actions pipeline, load test, recovery note.

- [ ] **Stage 1 portfolio complete**

### Stage 2: Retrieval and agents

**After:** Phase 5.

Same system plus RAG, Azure OpenAI, managed identity, **CI eval gate**, cost/latency evidence, human approval and MCP boundaries.

- [ ] **Stage 2 portfolio complete**

### Stage 3: The integration

**After:** Phase 6.

APIM, **n8n** workflow, Service Bus where needed, handled failure, AKS or stay-on-Container-Apps ADR.

- [ ] **Stage 3 portfolio complete**

---

## Career fit

This plan targets **[AI Software Systems Engineer](#career-target-ai-software-systems-engineer)**. Job titles that commonly match the same evidence:

- **AI Engineer** / **Applied AI Engineer**
- **Software Engineer** / **Full-stack Engineer** (Azure, APIs, tests, CI/CD)
- **Cloud Engineer** / **Platform-leaning engineer**
- **Integration or Solutions Engineer** (APIM, events, n8n)
- **Application-focused Forward Deployed Engineer** — same delivery pattern without a separate travel-heavy track

**Out of scope unless you pivot:** ML infrastructure roles (training/serving at GPU scale), warehouse or Spark data engineering, pure **Boomi-only** iPaaS admin.

### Interview artefacts (optional)

Useful across Stages 1–3; not required to tick a phase:

- [ ] Discovery brief: problem, user/workflow, acceptance criteria
- [ ] Demo: end-to-end through APIM/n8n to the agent
- [ ] Measured outcome (latency, cost, errors, time saved)
- [ ] Runbook + reusable pattern you would repeat on the next deployment

See [Industry context](#industry-context-2026-onwards) for why portfolio evidence matters in a tight junior market.

---

## Monthly review

Industry and roadmap audits are **advisory only**. They do not edit this file automatically.

Point your automation at **[LEARNING-PLAN-SCAN.md](LEARNING-PLAN-SCAN.md)**. It reads this `README.md`, posts a short Slack summary with numbered recommendations, and waits for you to approve changes via a PR.

[Curriculum-Master-Index.md](Curriculum-Master-Index.md) is a separate knowledge tracker — not part of the monthly roadmap audit.