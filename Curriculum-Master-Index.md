# Curriculum Master Index

Knowledge and competency companion to the [AI Software Systems Engineer Roadmap](README.md).

| Track | File | You use it for |
| --- | --- | --- |
| **Primary** | [README.md](README.md) | What you build, deploy, and prove (roadmap phases 1→6 in order) |
| **Secondary** | This file | What you understand, confidence, revision, interviews |

Study happens elsewhere. Curriculum does **not** block roadmap checkboxes.

**Numbering:** `Phase.Module.Submodule` (e.g. `1.6.2` = curriculum phase 1, section 6, item 2). Roadmap “Phase 1” is unrelated — see [optional cross-reference](#optional-cross-reference-to-roadmap).

---

## Contents

- [Learning position](#learning-position)
- [Curriculum overview](#curriculum-overview)
- [Curriculum numbering rules](#curriculum-numbering-rules)
- [Continuation rules](#continuation-rules)
- [Knowledge progress dashboard](#knowledge-progress-dashboard)
- [Technical competency matrix](#technical-competency-matrix)
- [Interview readiness matrix](#interview-readiness-matrix)
- [Revision backlog](#revision-backlog)
- [Learning journal](#learning-journal)
- [Common mistakes & interview traps](#common-mistakes--interview-traps)
- [Optional cross-reference to roadmap](#optional-cross-reference-to-roadmap)
- [1 — JavaScript & TypeScript runtime](#1--javascript--typescript-runtime)
- [2 — Data structures & algorithms](#2--data-structures--algorithms)
- [3 — SQL & database engineering](#3--sql--database-engineering)
- [4 — PHP engineering](#4--php-engineering)
- [5 — Python engineering](#5--python-engineering)
- [6 — Backend systems](#6--backend-systems)
- [7 — System design](#7--system-design)
- [8 — Cloud & Azure](#8--cloud--azure)
- [9 — AI engineering](#9--ai-engineering)
- [10 — Professional engineering](#10--professional-engineering)

---

## Learning position

Update this block whenever you tick a module so any reader (including an AI assistant) knows where to resume.

| Field | Value |
| --- | --- |
| **Current module** | `1.6.2` Constructors |
| **Next module** | `1.6.3` Classes |
| **Last completed module** | `1.6.1` Prototype Chain |

---

## Curriculum overview

### Parallel tracks

Follow the **roadmap** for builds. Work through **curriculum phases 1→10** when you have time.

### How to update

1. Study the module elsewhere.
2. Tick the item in the phase **Checklist** (`- [ ]` / `- [x]`). Clickable on **GitHub.com** (commit to save).
3. Fill the matching **Details** row: Conf, summary, concepts, revision notes, mistakes.
4. Update [Learning position](#learning-position) (current, next, last completed).
5. Recount the [dashboard](#knowledge-progress-dashboard).

### Confidence (1–5)

| Score | Meaning |
| --- | --- |
| 1 | Heard of it |
| 2 | Can define with notes |
| 3 | Can explain with an example |
| 4 | Can apply in problems / interviews |
| 5 | Can teach or debug others |

---

## Curriculum numbering rules

Every teachable leaf has a **unique ID**: `Phase.Module.Submodule`.

| Level | Meaning | Example |
| --- | --- | --- |
| Phase | Top-level curriculum area | `1` = JavaScript runtime |
| Module | Topic group | `1.5` = How JavaScript actually runs |
| Submodule | Tickable unit | `1.5.2` = Event Loop |

Section headers like **1.5** and **1.6** group submodules; only **numbered leaves** (e.g. `1.5.1`) appear in checklists.

---

## Continuation rules

At the end of **every** module:

1. Set checklist item to `[x]` and **Conf** in Details.
2. Update **Learning position** (last completed, current, next).
3. Add **revision notes** if Rev = Y or Conf &lt; 4.
4. Log **mistakes / traps** discovered in Details or [Learning journal](#learning-journal).
5. Recount dashboard totals.

---

## Knowledge progress dashboard

*Last counted: after restructure — update manually.*

| Phase | Title | Total | Learned | Not yet |
| --- | --- | ---: | ---: | ---: |
| 1 | JavaScript & TypeScript | 12 | 9 | 3 |
| 2 | Data structures & algorithms | 9 | 0 | 9 |
| 3 | SQL & database | 12 | 0 | 12 |
| 4 | PHP | 11 | 0 | 11 |
| 5 | Python | 9 | 0 | 9 |
| 6 | Backend systems | 10 | 0 | 10 |
| 7 | System design | 7 | 0 | 7 |
| 8 | Cloud & Azure | 8 | 0 | 8 |
| 9 | AI engineering | 9 | 0 | 9 |
| 10 | Professional engineering | 5 | 0 | 5 |
| **All** | — | **92** | **9** | **83** |

**Overall:** 9 / 92 ≈ **10%**

---

## Technical competency matrix

| Phase | Avg conf (learned) | Suggested next (ID) |
| --- | --- | --- |
| 1 | 4.0 | `1.6.2` Constructors (current) |
| 2 | — | `2.1` Big O Notation |
| 3 | — | `3.1` SQL Fundamentals |
| 4 | — | `4.1` PHP Runtime |
| 5 | — | `5.1` Python Runtime |
| 6 | — | `6.1` HTTP Fundamentals |
| 7 | — | `7.1` Scalability |
| 8 | — | `8.1` Docker |
| 9 | — | `9.1` LLM Fundamentals |
| 10 | — | `10.1` Git Internals |

---

## Interview readiness matrix

**Ready** = ticked + Conf ≥ 4 · **Review** = ticked + (Conf ≤ 3 or Rev Y) · **Not yet** = else

| Bucket | Phases | Ready | Not yet |
| --- | --- | ---: | ---: |
| Runtime & JS | 1 | 9 | 3 |
| DSA | 2 | 0 | 9 |
| Data & SQL | 3 | 0 | 12 |
| Languages | 4, 5 | 0 | 20 |
| Backend | 6 | 0 | 10 |
| Design | 7 | 0 | 7 |
| Cloud | 8 | 0 | 8 |
| AI | 9 | 0 | 9 |
| Professional | 10 | 0 | 5 |

---

## Revision backlog

| ID | Module | Conf | Reason |
| --- | --- | --- | --- |
| — | — | — | *Add when Rev = Y or Conf &lt; 3* |

---

## Learning journal

| Date | ID | What clicked | Still fuzzy | Next action |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

---

## Common mistakes & interview traps

**1 — JavaScript:** `==` vs `===`; microtasks before macrotasks; `this` at call site; stale closure in loops.

**2 — DSA:** Big O without constants; wrong structure for access pattern.

**3 — SQL:** non-sargable predicates; isolation vs locking.

**4 — PHP:** reference vs value; per-request isolation.

**5 — Python:** mutable defaults; GIL vs asyncio.

**6 — Backend:** 401 vs 403; JWT storage; cache invalidation.

**7 — Design:** CAP oversimplification; boundaries before microservices.

**8 — Cloud:** liveness vs readiness; secrets in state.

**9 — AI:** RAG without eval; unbounded tools.

**10 — Professional:** green CI without production signals.

---

## Optional cross-reference to roadmap

| Roadmap phase | Useful curriculum IDs (optional) |
| --- | --- |
| Roadmap 1 — Architecture | `6.3`–`6.7`, `3.11`, `5.7` |
| Roadmap 2 — Performance | `2.1`, `3.7`, `3.10`, `7.1` |
| Roadmap 3 — Azure | `8.1`–`8.4`, `8.6` |
| Roadmap 4 — Delivery | `8.8`, `10.3`, `10.4` |
| Roadmap 5 — AI | `9.1`–`9.9` |
| Roadmap 6 — Integration | `6.9`, `6.10` |

---

## 1 — JavaScript & TypeScript runtime

### Checklist

- [ ] **1** Phase complete (all leaves below checked)

- [x] **1.1** Execution Contexts
- [x] **1.2** Scope & Lexical Scope
- [x] **1.3** Closures
- [x] **1.4** Objects & References

**1.5** How JavaScript actually runs

- [x] **1.5.1** Call Stack
- [x] **1.5.2** Event Loop
- [x] **1.5.3** Microtasks vs Macrotasks
- [x] **1.5.4** `this` Keyword

**1.6** Prototypes & inheritance

- [x] **1.6.1** Prototype Chain
- [ ] **1.6.2** Constructors
- [ ] **1.6.3** Classes
- [ ] **1.6.4** Inheritance

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 1.1 | Execution Contexts | 4 | N | — | — | global vs function context | Contexts hold env + `this` per invocation. | — |
| 1.2 | Scope & Lexical Scope | 4 | N | — | — | `let`/`const`, TDZ | Scope follows source structure. | — |
| 1.3 | Closures | 4 | N | — | — | closed-over bindings | Inner fn keeps outer bindings. | — |
| 1.4 | Objects & References | 4 | N | — | — | reference vs reassign | Mutation ≠ new reference. | — |
| 1.5.1 | Call Stack | 4 | N | — | — | frames | Sync calls stack frames. | — |
| 1.5.2 | Event Loop | 4 | N | — | — | single thread | Async resumes via loop. | — |
| 1.5.3 | Microtasks vs Macrotasks | 4 | N | — | — | promise vs timer order | Microtasks before next macrotask. | — |
| 1.5.4 | `this` Keyword | 4 | N | — | — | call site, arrows | `this` from call; arrows lexical. | — |
| 1.6.1 | Prototype Chain | 4 | N | — | — | `[[Prototype]]` | Lookup walks prototype chain. | — |
| 1.6.2 | Constructors | — | N | — | — | `new` | Initialises instances. | — |
| 1.6.3 | Classes | — | N | — | — | — | — | — |
| 1.6.4 | Inheritance | — | N | — | — | — | — | — |

---

## 2 — Data structures & algorithms

### Checklist

- [ ] **2** Phase complete
- [ ] **2.1** Big O Notation
- [ ] **2.2** Arrays
- [ ] **2.3** Hash Tables
- [ ] **2.4** Stacks & Queues
- [ ] **2.5** Linked Lists
- [ ] **2.6** Trees
- [ ] **2.7** Graphs
- [ ] **2.8** Sorting Algorithms
- [ ] **2.9** Searching Algorithms

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 2.1 | Big O Notation | — | N | — | 2 | — | — | — |
| 2.2 | Arrays | — | N | — | — | — | — | — |
| 2.3 | Hash Tables | — | N | — | 2 | — | — | — |
| 2.4 | Stacks & Queues | — | N | — | — | — | — | — |
| 2.5 | Linked Lists | — | N | — | — | — | — | — |
| 2.6 | Trees | — | N | — | — | — | — | — |
| 2.7 | Graphs | — | N | — | — | — | — | — |
| 2.8 | Sorting Algorithms | — | N | — | — | — | — | — |
| 2.9 | Searching Algorithms | — | N | — | — | — | — | — |

---

## 3 — SQL & database engineering

### Checklist

- [ ] **3** Phase complete
- [ ] **3.1** SQL Fundamentals
- [ ] **3.2** SELECT Statements
- [ ] **3.3** Filtering & Sorting
- [ ] **3.4** Joins
- [ ] **3.5** Aggregations
- [ ] **3.6** Subqueries
- [ ] **3.7** Indexes
- [ ] **3.8** Transactions
- [ ] **3.9** Isolation Levels
- [ ] **3.10** Query Optimisation
- [ ] **3.11** Database Design
- [ ] **3.12** Concurrency & Locking

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 3.1 | SQL Fundamentals | — | N | — | — | — | — | — |
| 3.2 | SELECT Statements | — | N | — | — | — | — | — |
| 3.3 | Filtering & Sorting | — | N | — | — | — | — | — |
| 3.4 | Joins | — | N | — | — | — | — | — |
| 3.5 | Aggregations | — | N | — | — | — | — | — |
| 3.6 | Subqueries | — | N | — | — | — | — | — |
| 3.7 | Indexes | — | N | — | 2 | — | — | — |
| 3.8 | Transactions | — | N | — | 1 | — | — | — |
| 3.9 | Isolation Levels | — | N | — | — | — | — | — |
| 3.10 | Query Optimisation | — | N | — | 2 | — | — | — |
| 3.11 | Database Design | — | N | — | 1 | — | — | — |
| 3.12 | Concurrency & Locking | — | N | — | — | — | — | — |

---

## 4 — PHP engineering

### Checklist

- [ ] **4** Phase complete
- [ ] **4.1** PHP Runtime
- [ ] **4.2** Variables & Scope
- [ ] **4.3** Functions & Closures
- [ ] **4.4** OOP Fundamentals
- [ ] **4.5** Inheritance & Interfaces
- [ ] **4.6** Composer
- [ ] **4.7** Dependency Injection
- [ ] **4.8** Design Patterns
- [ ] **4.9** WordPress Internals
- [ ] **4.10** Laravel Concepts
- [ ] **4.11** Security & Performance

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 4.1 | PHP Runtime | — | N | — | — | — | — | — |
| 4.2 | Variables & Scope | — | N | — | — | — | — | — |
| 4.3 | Functions & Closures | — | N | — | — | — | — | — |
| 4.4 | OOP Fundamentals | — | N | — | — | — | — | — |
| 4.5 | Inheritance & Interfaces | — | N | — | — | — | — | — |
| 4.6 | Composer | — | N | — | — | — | — | — |
| 4.7 | Dependency Injection | — | N | — | — | — | — | — |
| 4.8 | Design Patterns | — | N | — | — | — | — | — |
| 4.9 | WordPress Internals | — | N | — | — | — | — | — |
| 4.10 | Laravel Concepts | — | N | — | — | — | — | — |
| 4.11 | Security & Performance | — | N | — | — | — | — | — |

---

## 5 — Python engineering

### Checklist

- [ ] **5** Phase complete
- [ ] **5.1** Python Runtime
- [ ] **5.2** Variables & Memory
- [ ] **5.3** Functions & Closures
- [ ] **5.4** OOP Fundamentals
- [ ] **5.5** Packages & Virtual Environments
- [ ] **5.6** AsyncIO
- [ ] **5.7** Testing
- [ ] **5.8** FastAPI
- [ ] **5.9** Production Python

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 5.1 | Python Runtime | — | N | — | 1 | — | — | — |
| 5.2 | Variables & Memory | — | N | — | — | — | — | — |
| 5.3 | Functions & Closures | — | N | — | — | — | — | — |
| 5.4 | OOP Fundamentals | — | N | — | — | — | — | — |
| 5.5 | Packages & Virtual Environments | — | N | — | 1 | — | — | — |
| 5.6 | AsyncIO | — | N | — | — | — | — | — |
| 5.7 | Testing | — | N | — | 1 | — | — | — |
| 5.8 | FastAPI | — | N | — | 1 | — | — | — |
| 5.9 | Production Python | — | N | — | — | — | — | — |

---

## 6 — Backend systems

### Checklist

- [ ] **6** Phase complete
- [ ] **6.1** HTTP Fundamentals
- [ ] **6.2** REST APIs
- [ ] **6.3** Authentication
- [ ] **6.4** Authorization
- [ ] **6.5** Sessions & Cookies
- [ ] **6.6** JWT
- [ ] **6.7** OAuth
- [ ] **6.8** Caching
- [ ] **6.9** Message Queues
- [ ] **6.10** Event-Driven Architecture

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 6.1 | HTTP Fundamentals | — | N | — | 1 | — | — | — |
| 6.2 | REST APIs | — | N | — | 1 | — | — | — |
| 6.3 | Authentication | — | N | — | 1 | — | — | — |
| 6.4 | Authorization | — | N | — | 1 | — | — | — |
| 6.5 | Sessions & Cookies | — | N | — | — | — | — | — |
| 6.6 | JWT | — | N | — | 1 | — | — | — |
| 6.7 | OAuth | — | N | — | 1 | — | — | — |
| 6.8 | Caching | — | N | — | 2 | — | — | — |
| 6.9 | Message Queues | — | N | — | 6 | — | — | — |
| 6.10 | Event-Driven Architecture | — | N | — | 6 | — | — | — |

---

## 7 — System design

### Checklist

- [ ] **7** Phase complete
- [ ] **7.1** Scalability
- [ ] **7.2** Load Balancing
- [ ] **7.3** Distributed Systems
- [ ] **7.4** CAP Theorem
- [ ] **7.5** Reliability Patterns
- [ ] **7.6** Service Boundaries
- [ ] **7.7** High-Level Architecture Design

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 7.1 | Scalability | — | N | — | — | — | — | — |
| 7.2 | Load Balancing | — | N | — | — | — | — | — |
| 7.3 | Distributed Systems | — | N | — | — | — | — | — |
| 7.4 | CAP Theorem | — | N | — | — | — | — | — |
| 7.5 | Reliability Patterns | — | N | — | — | — | — | — |
| 7.6 | Service Boundaries | — | N | — | 1 | — | — | — |
| 7.7 | High-Level Architecture Design | — | N | — | — | — | — | — |

---

## 8 — Cloud & Azure

### Checklist

- [ ] **8** Phase complete
- [ ] **8.1** Docker
- [ ] **8.2** Containers
- [ ] **8.3** Azure Fundamentals
- [ ] **8.4** Azure Identity
- [ ] **8.5** Azure Functions
- [ ] **8.6** Azure Container Apps
- [ ] **8.7** Azure AI Search
- [ ] **8.8** Infrastructure as Code

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 8.1 | Docker | — | N | — | 3 | — | — | — |
| 8.2 | Containers | — | N | — | 3 | — | — | — |
| 8.3 | Azure Fundamentals | — | N | — | 3 | — | — | — |
| 8.4 | Azure Identity | — | N | — | 3 | — | — | — |
| 8.5 | Azure Functions | — | N | — | — | — | — | — |
| 8.6 | Azure Container Apps | — | N | — | 3 | — | — | — |
| 8.7 | Azure AI Search | — | N | — | 5 | — | — | — |
| 8.8 | Infrastructure as Code | — | N | — | 4 | — | — | — |

---

## 9 — AI engineering

### Checklist

- [ ] **9** Phase complete
- [ ] **9.1** LLM Fundamentals
- [ ] **9.2** Prompt Engineering
- [ ] **9.3** Embeddings
- [ ] **9.4** Vector Search
- [ ] **9.5** RAG
- [ ] **9.6** Agent Design
- [ ] **9.7** Evaluation
- [ ] **9.8** AI Safety
- [ ] **9.9** MCP

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 9.1 | LLM Fundamentals | — | N | — | — | — | — | — |
| 9.2 | Prompt Engineering | — | N | — | 5 | — | — | — |
| 9.3 | Embeddings | — | N | — | 5 | — | — | — |
| 9.4 | Vector Search | — | N | — | 5 | — | — | — |
| 9.5 | RAG | — | N | — | 5 | — | — | — |
| 9.6 | Agent Design | — | N | — | 5 | — | — | — |
| 9.7 | Evaluation | — | N | — | 5 | — | — | — |
| 9.8 | AI Safety | — | N | — | 5 | — | — | — |
| 9.9 | MCP | — | N | — | 5 | — | — | — |

---

## 10 — Professional engineering

### Checklist

- [ ] **10** Phase complete
- [ ] **10.1** Git Internals
- [ ] **10.2** Testing Strategies
- [ ] **10.3** CI/CD
- [ ] **10.4** Observability
- [ ] **10.5** Monitoring & Incident Response

### Details

| ID | Module | Conf | Rev | Rev notes | Roadmap | Key concepts | Summary | Mistakes |
| --- | --- | :---: | :---: | --- | :---: | --- | --- | --- |
| 10.1 | Git Internals | — | N | — | — | — | — | — |
| 10.2 | Testing Strategies | — | N | — | — | — | — | — |
| 10.3 | CI/CD | — | N | — | 4 | — | — | — |
| 10.4 | Observability | — | N | — | 4 | — | — | — |
| 10.5 | Monitoring & Incident Response | — | N | — | — | — | — | — |