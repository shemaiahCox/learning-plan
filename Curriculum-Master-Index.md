# Curriculum Master Index

Knowledge companion to the [AI Software Systems Engineer Roadmap](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md). Study happens elsewhere; this file records **what you learned**, **what’s next**, and short **reminders**. It does **not** block roadmap checkboxes.

**Topic IDs:** `Phase.Module.Submodule` in the Topic column (e.g. `1.6.2` Constructors). Official numbered subtopics use one extra segment beneath a leaf (e.g. `1.6.3.6` Class Inheritance Using extends). **Roadmap** = optional [career roadmap](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md) build phase link; `—` = none.

**Progress:** 11 topics completed (count `x` in **Status** for Master Index leaves only, excluding official subtopics and phase-complete rows).

---

## Contents

- [Learning position](#learning-position)
- [How to update](#how-to-update)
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
- [11 — Data literacy & analytical thinking](#11--data-literacy--analytical-thinking)
- [12 — Go engineering](#12--go-engineering)

---

## Learning position

Update whenever you tick a topic (so you or an AI can resume exactly here).

| Field | Value |
| --- | --- |
| **Current module** | `1.6.4` Inheritance |
| **Next module** | `1.6.4` Inheritance |
| **Last completed module** | `1.6.3` Classes |

---

## How to update

1. Study the topic elsewhere (same chat as your lesson helps the agent write the summary).
2. Tick **Status** for that row (`[ ]` → `[x]`). Official numbered subtopics have their own rows and ticks. Completing a subtopic does not tick the parent leaf. On **GitHub.com**, commit to save clicks; local previews may not be interactive.
3. Say **commit and push** (or **commit**): the project agent rule writes **Summary** (from this chat when it has a specific point, otherwise a short reminder of the topic), plus [Learning position](#learning-position) and **Progress**, before the git commit.
4. Or edit **Summary** yourself (**Roadmap** is pre-filled where useful).
5. Add a future official subtopic only with a verified hierarchical ID and title. Do not invent missing historical subtopics.

---

## 1 — JavaScript & TypeScript runtime

| Status | Topic                            | Summary                                                              | Roadmap |
| :----: | -------------------------------- | -------------------------------------------------------------------- | ------- |
| [x]    | `1.1` Execution Contexts         | Contexts hold env + `this` per invocation.                           | —       |
| [x]    | `1.2` Scope & Lexical Scope      | Scope follows source structure (`let`/`const`, TDZ).                 | —       |
| [x]    | `1.3` Closures                   | Inner functions keep bindings from outer scopes.                     | —       |
| [x]    | `1.4` Objects & References       | Mutation does not change which object a reference points to.         | —       |
| [x]    | `1.5.1` Call Stack               | Synchronous calls stack frames on the call stack.                    | —       |
| [x]    | `1.5.2` Event Loop               | Single-threaded model; async work resumes via the event loop.        | —       |
| [x]    | `1.5.3` Microtasks vs Macrotasks | Microtasks (e.g. promises) run before the next macrotask.            | —       |
| [x]    | `1.5.4` `this` Keyword           | `this` comes from the call site; arrow functions use lexical `this`. | —       |
| [x]    | `1.6.1` Prototype Chain          | Property lookup walks the prototype chain.                           | —       |
| [x]    | `1.6.2` Constructors             | `new` runs a constructor, which sets up the instance and its prototype. | —       |
| [x]    | `1.6.3` Classes                  | Classes combine constructors, methods, accessors, static members, and inheritance with super.                                                                    | —       |
| [x]    | `1.6.3.6` Class Inheritance Using extends | Class inheritance uses `extends`.                             | —       |
| [x]    | `1.6.3.7` Class declarations and constructors | Class declarations use constructors to set independent instance properties. | —       |
| [x]    | `1.6.3.8` Instance methods and public fields | Instance methods are shared on the prototype; public fields belong to each instance. | —       |
| [x]    | `1.6.3.9` Getters, setters, and private fields | Getters and setters control access; `#` fields stay private to the class. | —       |
| [x]    | `1.6.3.10` Static methods and static properties | Static methods and properties belong to the class, not each instance. | —       |
| [x]    | `1.6.3.11` Method overriding and super | Overridden methods replace inherited behaviour; `super` calls the parent. | —       |
| [ ]    | `1.6.4` Inheritance              | —                                                                    | —       |
| [ ]    | `1.6.4.1` Inheritance models and composition | — | — |
| [ ]    | `1.6.4.2` Designing substitutable types | — | — |
| [ ]    | `1.6.4.3` Polymorphism in practice | — | — |
| [ ]    | Phase complete                   | All leaf topics above checked.                                       | —       |

---

## 2 — Data structures & algorithms

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `2.1` Big O Notation | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `2.1.1` Time and space complexity | — | — |
| [ ] | `2.1.2` Growth classes and practical analysis | — | — |
| [ ] | `2.2` Arrays | — | — |
| [ ] | `2.2.1` Array operations and cost | — | — |
| [ ] | `2.2.2` Iteration, search, and safe mutation | — | — |
| [ ] | `2.2.3` Two pointers and sliding windows | — | — |
| [ ] | `2.3` Hash Tables | — | — |
| [ ] | `2.3.1` Hashing, keys, and collisions | — | — |
| [ ] | `2.3.2` Maps, sets, and structure choice | — | — |
| [ ] | `2.4` Stacks & Queues | — | — |
| [ ] | `2.4.1` Stacks and LIFO applications | — | — |
| [ ] | `2.4.2` Queues and FIFO applications | — | — |
| [ ] | `2.4.3` Choosing stacks, queues, and deques | — | — |
| [ ] | `2.5` Linked Lists | — | — |
| [ ] | `2.5.1` Nodes and traversal | — | — |
| [ ] | `2.5.2` Insert, delete, and reverse | — | — |
| [ ] | `2.5.3` Lists versus arrays | — | — |
| [ ] | `2.6` Trees | — | — |
| [ ] | `2.6.1` Tree terms and traversals | — | — |
| [ ] | `2.6.2` Binary search trees | — | — |
| [ ] | `2.6.3` Balance and when trees matter | — | — |
| [ ] | `2.7` Graphs | — | — |
| [ ] | `2.7.1` Graph representations | — | — |
| [ ] | `2.7.2` BFS and DFS | — | — |
| [ ] | `2.7.3` Cycles and shortest unweighted paths | — | — |
| [ ] | `2.8` Sorting Algorithms | — | — |
| [ ] | `2.8.1` Comparison sorts and stability | — | — |
| [ ] | `2.8.2` Merge sort and quicksort | — | — |
| [ ] | `2.8.3` Choosing a sort in practice | — | — |
| [ ] | `2.9` Searching Algorithms | — | — |
| [ ] | `2.9.1` Linear and binary search | — | — |
| [ ] | `2.9.2` Search in structured ranges | — | — |
| [ ] | `2.9.3` Correctness and complexity of search | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 3 — SQL & database engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `3.1` Data Composition | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `3.1.1` Entities, attributes, and relationships | — | — |
| [ ] | `3.1.2` Choosing a store model | — | — |
| [ ] | `3.1.3` System of record versus secondary stores | — | — |
| [ ] | `3.2` SQL Fundamentals | — | — |
| [ ] | `3.2.1` Tables, rows, and keys | — | — |
| [ ] | `3.2.2` Types and constraints | — | — |
| [ ] | `3.2.3` Reading a schema | — | — |
| [ ] | `3.3` SELECT Statements | — | — |
| [ ] | `3.3.1` SELECT, expressions, and aliases | — | — |
| [ ] | `3.3.2` Limiting a result set | — | — |
| [ ] | `3.4` Filtering & Sorting | — | — |
| [ ] | `3.4.1` WHERE predicates | — | — |
| [ ] | `3.4.2` ORDER BY and deterministic sorting | — | — |
| [ ] | `3.4.3` Filter, sort, and page as one list query | — | — |
| [ ] | `3.5` Joins | — | — |
| [ ] | `3.5.1` Inner joins | — | — |
| [ ] | `3.5.2` Outer joins | — | — |
| [ ] | `3.5.3` Join pitfalls | — | — |
| [ ] | `3.6` Aggregations | — | — |
| [ ] | `3.6.1` Aggregate functions | — | — |
| [ ] | `3.6.2` GROUP BY | — | — |
| [ ] | `3.6.3` HAVING versus WHERE | — | — |
| [ ] | `3.7` Subqueries | — | — |
| [ ] | `3.7.1` Scalar and IN subqueries | — | — |
| [ ] | `3.7.2` Correlated subqueries | — | — |
| [ ] | `3.7.3` Subquery versus join | — | — |
| [ ] | `3.8` Indexes | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `3.8.1` What an index changes | — | — |
| [ ] | `3.8.2` Choosing indexed columns | — | — |
| [ ] | `3.8.3` Index trade-offs | — | — |
| [ ] | `3.9` Transactions | — | — |
| [ ] | `3.9.1` Transactions and atomicity | — | — |
| [ ] | `3.9.2` Commit, rollback, and failure | — | — |
| [ ] | `3.9.3` Transactions in application code | — | — |
| [ ] | `3.10` Isolation Levels | — | — |
| [ ] | `3.10.1` Read phenomena | — | — |
| [ ] | `3.10.2` Isolation levels | — | — |
| [ ] | `3.10.3` Isolation trade-offs | — | — |
| [ ] | `3.11` Query Optimisation | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `3.11.1` Reading a query plan | — | — |
| [ ] | `3.11.2` Rewriting a slow query | — | — |
| [ ] | `3.11.3` Measuring before and after | — | — |
| [ ] | `3.12` Database Design | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `3.12.1` Normalisation for update safety | — | — |
| [ ] | `3.12.2` Keys and relationships | — | — |
| [ ] | `3.12.3` When to denormalise | — | — |
| [ ] | `3.13` Data Quality | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `3.13.1` Constraints as quality gates | — | — |
| [ ] | `3.13.2` Request validation versus database rules | — | — |
| [ ] | `3.13.3` Handling bad imports | — | — |
| [ ] | `3.14` Concurrency & Locking | — | — |
| [ ] | `3.14.1` Locks and blocking | — | — |
| [ ] | `3.14.2` Deadlocks | — | — |
| [ ] | `3.14.3` Reducing lock contention | — | — |
| [ ] | `3.15` Data at Scale | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `3.15.1` OLTP versus analytical stores | — | — |
| [ ] | `3.15.2` When the app database is the wrong tool | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 4 — PHP engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `4.1` PHP Runtime | — | — |
| [ ] | `4.1.1` PHP request lifecycle | — | — |
| [ ] | `4.1.2` Configuration and the runtime | — | — |
| [ ] | `4.1.3` Errors versus exceptions | — | — |
| [ ] | `4.2` Variables & Scope | — | — |
| [ ] | `4.2.1` PHP variables and types | — | — |
| [ ] | `4.2.2` Scope in PHP | — | — |
| [ ] | `4.2.3` Arrays as maps and lists | — | — |
| [ ] | `4.3` Functions & Closures | — | — |
| [ ] | `4.3.1` Functions and return values | — | — |
| [ ] | `4.3.2` Closures, capture, and callable patterns | — | — |
| [ ] | `4.4` OOP Fundamentals | — | — |
| [ ] | `4.4.1` Classes and objects in PHP | — | — |
| [ ] | `4.4.2` Visibility and encapsulation | — | — |
| [ ] | `4.4.3` Constructors and invariants | — | — |
| [ ] | `4.5` Inheritance & Interfaces | — | — |
| [ ] | `4.5.1` Inheritance in PHP | — | — |
| [ ] | `4.5.2` Interfaces | — | — |
| [ ] | `4.5.3` Abstract classes versus interfaces | — | — |
| [ ] | `4.6` Composer | — | — |
| [ ] | `4.6.1` Composer packages and autoloading | — | — |
| [ ] | `4.6.2` Version constraints and project scripts | — | — |
| [ ] | `4.7` Dependency Injection | — | — |
| [ ] | `4.7.1` Dependency injection basics | — | — |
| [ ] | `4.7.2` Containers at a practical level | — | — |
| [ ] | `4.7.3` Testing with substitutes | — | — |
| [ ] | `4.8` Design Patterns | — | — |
| [ ] | `4.8.1` Recognising common patterns | — | — |
| [ ] | `4.8.2` Applying one pattern to a boundary | — | — |
| [ ] | `4.8.3` When not to add a pattern | — | — |
| [ ] | `4.9` WordPress Internals | — | — |
| [ ] | `4.9.1` WordPress request and hook model | — | — |
| [ ] | `4.9.2` Data access with WordPress APIs | — | — |
| [ ] | `4.9.3` Plugin boundaries and safety | — | — |
| [ ] | `4.10` Laravel Concepts | — | — |
| [ ] | `4.10.1` Laravel request lifecycle | — | — |
| [ ] | `4.10.2` Service container and providers | — | — |
| [ ] | `4.10.3` Eloquent and migrations at a survey level | — | — |
| [ ] | `4.11` Security & Performance | — | — |
| [ ] | `4.11.1` Injection, XSS, validation, and output encoding | — | — |
| [ ] | `4.11.2` Authentication and session safety in PHP apps | — | — |
| [ ] | `4.11.3` PHP performance basics | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 5 — Python engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `5.1` Python Runtime | — | — |
| [ ] | `5.1.1` Python execution model | — | — |
| [ ] | `5.1.2` Errors and tracebacks | — | — |
| [ ] | `5.2` Variables & Memory | — | — |
| [ ] | `5.2.1` Names, mutability, copying, and identity | — | — |
| [ ] | `5.2.2` Core collections | — | — |
| [ ] | `5.3` Functions & Closures | — | — |
| [ ] | `5.3.1` Functions, arguments, and returns | — | — |
| [ ] | `5.3.2` Scope and closures in Python | — | — |
| [ ] | `5.3.3` Iterators, generators, and functional tools | — | — |
| [ ] | `5.4` OOP Fundamentals | — | — |
| [ ] | `5.4.1` Python classes and instances | — | — |
| [ ] | `5.4.2` Encapsulation and properties | — | — |
| [ ] | `5.4.3` Inheritance and composition in Python | — | — |
| [ ] | `5.5` Packages & Virtual Environments | — | — |
| [ ] | `5.5.1` Interpreter version and virtual environments | — | — |
| [ ] | `5.5.2` Dependency files | — | — |
| [ ] | `5.5.3` Package layout | — | — |
| [ ] | `5.6` AsyncIO | — | — |
| [ ] | `5.6.1` Async versus sync I/O | — | — |
| [ ] | `5.6.2` Writing and awaiting coroutines | — | — |
| [ ] | `5.6.3` Async pitfalls | — | — |
| [ ] | `5.7` Testing | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `5.7.1` Unit tests with pytest | — | — |
| [ ] | `5.7.2` Fixtures and isolation | — | — |
| [ ] | `5.7.3` Integration tests for I/O boundaries | — | — |
| [ ] | `5.8` FastAPI | — | — |
| [ ] | `5.8.1` FastAPI routes and validation | — | — |
| [ ] | `5.8.2` Dependencies and boundaries | — | — |
| [ ] | `5.8.3` API tests for FastAPI | — | — |
| [ ] | `5.9` Production Python | — | — |
| [ ] | `5.9.1` Configuration and secrets | — | — |
| [ ] | `5.9.2` Logging and health | — | — |
| [ ] | `5.9.3` Packaging for deployment | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 6 — Backend systems

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `6.1` HTTP Fundamentals | — | — |
| [ ] | `6.1.1` HTTP messages | — | — |
| [ ] | `6.1.2` Methods, status codes, and safety | — | — |
| [ ] | `6.1.3` Headers, content types, and caching hints | — | — |
| [ ] | `6.2` REST APIs | — | — |
| [ ] | `6.2.1` Resource-oriented API design | — | — |
| [ ] | `6.2.2` Validation, errors, and pagination | — | — |
| [ ] | `6.2.3` Idempotency and versioning | — | — |
| [ ] | `6.3` Authentication | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `6.3.1` Authentication versus authorisation | — | — |
| [ ] | `6.3.2` Credential and token authentication | — | — |
| [ ] | `6.3.3` Password and secret handling | — | — |
| [ ] | `6.4` Authorization | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `6.4.1` Permissions and roles | — | — |
| [ ] | `6.4.2` Enforcing authorisation on each request | — | — |
| [ ] | `6.4.3` Authorisation failures and auditing | — | — |
| [ ] | `6.5` Sessions & Cookies | — | — |
| [ ] | `6.5.1` Server sessions | — | — |
| [ ] | `6.5.2` Cookie attributes | — | — |
| [ ] | `6.5.3` CSRF with cookie sessions | — | — |
| [ ] | `6.6` JWT | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `6.6.1` JWT structure and claims | — | — |
| [ ] | `6.6.2` Issuing and validating tokens | — | — |
| [ ] | `6.6.3` JWT trade-offs | — | — |
| [ ] | `6.7` OAuth | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `6.7.1` OAuth and OIDC roles | — | — |
| [ ] | `6.7.2` Authorisation code with PKCE | — | — |
| [ ] | `6.7.3` Scopes and consent | — | — |
| [ ] | `6.8` Caching | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `6.8.1` When to cache | — | — |
| [ ] | `6.8.2` Cache-aside and invalidation | — | — |
| [ ] | `6.8.3` HTTP cache and CDN | — | — |
| [ ] | `6.9` Message Queues | — | [Phase 6 — Integration](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-6-integration) |
| [ ] | `6.9.1` Why queues exist | — | — |
| [ ] | `6.9.2` Delivery, retry, and idempotent consumers | — | — |
| [ ] | `6.9.3` Dead letters and poison messages | — | — |
| [ ] | `6.10` Event-Driven Architecture | — | [Phase 6 — Integration](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-6-integration) |
| [ ] | `6.10.1` Events versus commands | — | — |
| [ ] | `6.10.2` Publish after commit | — | — |
| [ ] | `6.10.3` Event-driven failure handling | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 7 — System design

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `7.1` Scalability | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `7.1.1` Performance versus scalability | — | — |
| [ ] | `7.1.2` Bottlenecks and measurement | — | — |
| [ ] | `7.1.3` Vertical and horizontal scale | — | — |
| [ ] | `7.2` Load Balancing | — | — |
| [ ] | `7.2.1` Load balancer role | — | — |
| [ ] | `7.2.2` Health checks and draining | — | — |
| [ ] | `7.2.3` Session affinity trade-offs | — | — |
| [ ] | `7.3` Distributed Systems | — | — |
| [ ] | `7.3.1` What makes a system distributed | — | — |
| [ ] | `7.3.2` Time, clocks, and ordering | — | — |
| [ ] | `7.3.3` Consistency choices | — | — |
| [ ] | `7.4` CAP Theorem | — | — |
| [ ] | `7.4.1` CAP terms | — | — |
| [ ] | `7.4.2` CP, AP, and CAP limits | — | — |
| [ ] | `7.5` Reliability Patterns | — | — |
| [ ] | `7.5.1` Timeouts and retries | — | — |
| [ ] | `7.5.2` Circuit breaking and bulkheads | — | — |
| [ ] | `7.5.3` Backpressure and rate limits | — | — |
| [ ] | `7.6` Service Boundaries | — | — |
| [ ] | `7.6.1` Module and service boundaries | — | — |
| [ ] | `7.6.2` Sync versus async boundaries | — | — |
| [ ] | `7.6.3` When not to split services | — | — |
| [ ] | `7.7` High-Level Architecture Design | — | — |
| [ ] | `7.7.1` Requirements and constraints | — | — |
| [ ] | `7.7.2` High-level design and diagrams | — | — |
| [ ] | `7.7.3` Trade-offs and ADRs | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 8 — Cloud & Azure

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `8.1` Docker | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.1.1` Images and Dockerfiles | — | — |
| [ ] | `8.1.2` Build context and image hygiene | — | — |
| [ ] | `8.1.3` Running and inspecting containers | — | — |
| [ ] | `8.2` Containers | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.2.1` Containers versus virtual machines | — | — |
| [ ] | `8.2.2` Compose for local dependencies | — | — |
| [ ] | `8.2.3` Container networking and volumes | — | — |
| [ ] | `8.3` Azure Fundamentals | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.3.1` Cloud concepts | — | — |
| [ ] | `8.3.2` Azure resource hierarchy | — | — |
| [ ] | `8.3.3` Core Azure services map | — | — |
| [ ] | `8.4` Azure Identity | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.4.1` Entra ID and identities | — | — |
| [ ] | `8.4.2` RBAC and least privilege | — | — |
| [ ] | `8.4.3` Managed identity versus secrets | — | — |
| [ ] | `8.5` Azure Functions | — | — |
| [ ] | `8.5.1` When Functions fit, and their limits | — | — |
| [ ] | `8.5.2` Triggers, bindings, and state | — | — |
| [ ] | `8.6` Azure Container Apps | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.6.1` Container Apps hosting model | — | — |
| [ ] | `8.6.2` Deploying the API container | — | — |
| [ ] | `8.6.3` Configuration, secrets, and scale | — | — |
| [ ] | `8.7` Azure AI Search | — | — |
| [ ] | `8.7.1` Search versus database lookup | — | — |
| [ ] | `8.7.2` Azure AI Search index basics | — | — |
| [ ] | `8.7.3` Search in the application path | — | — |
| [ ] | `8.8` Infrastructure as Code | — | [Phase 4 — Delivery](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-4-delivery) |
| [ ] | `8.8.1` Why infrastructure as code | — | — |
| [ ] | `8.8.2` Terraform state and plan | — | — |
| [ ] | `8.8.3` Modules and environment split | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 9 — AI engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `9.1` LLM Fundamentals | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.1.1` What an LLM does | — | — |
| [ ] | `9.1.2` Prompts, tokens, and cost | — | — |
| [ ] | `9.1.3` Model hosting and quotas | — | — |
| [ ] | `9.2` Prompt Engineering | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.2.1` Instruction and context design | — | — |
| [ ] | `9.2.2` Few-shot and output constraints | — | — |
| [ ] | `9.2.3` Prompt failure modes | — | — |
| [ ] | `9.3` Document Preparation | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.3.1` Cleaning source documents | — | — |
| [ ] | `9.3.2` Chunking for retrieval | — | — |
| [ ] | `9.3.3` Permissions metadata | — | — |
| [ ] | `9.4` Embeddings | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.4.1` What an embedding represents | — | — |
| [ ] | `9.4.2` Creating and storing embeddings | — | — |
| [ ] | `9.4.3` Embedding limits | — | — |
| [ ] | `9.5` Vector Search | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.5.1` Similarity search | — | — |
| [ ] | `9.5.2` Keyword, vector, and hybrid search | — | — |
| [ ] | `9.5.3` Search technology choice | — | — |
| [ ] | `9.6` RAG | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.6.1` RAG pipeline | — | — |
| [ ] | `9.6.2` Grounding and refusal | — | — |
| [ ] | `9.6.3` Index refresh and stale answers | — | — |
| [ ] | `9.7` Agent Design | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.7.1` Agent loop and tools | — | — |
| [ ] | `9.7.2` Tool least privilege | — | — |
| [ ] | `9.7.3` State, checkpoints, and orchestration | — | — |
| [ ] | `9.8` Evaluation | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.8.1` Labelled evaluation sets | — | — |
| [ ] | `9.8.2` Quality, safety, latency, and cost metrics | — | — |
| [ ] | `9.8.3` CI evaluation gate | — | — |
| [ ] | `9.9` AI Safety | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.9.1` Prompt injection | — | — |
| [ ] | `9.9.2` Data leakage and secrets | — | — |
| [ ] | `9.9.3` Audit and trust boundaries | — | — |
| [ ] | `9.10` MCP | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.10.1` MCP purpose and roles | — | — |
| [ ] | `9.10.2` A read-only MCP tool | — | — |
| [ ] | `9.10.3` MCP boundaries | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 10 — Professional engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `10.1` Git Internals | — | — |
| [ ] | `10.1.1` Commits, trees, and history | — | — |
| [ ] | `10.1.2` Branches, merges, and rebases | — | — |
| [ ] | `10.1.3` Undoing and inspecting history | — | — |
| [ ] | `10.2` Testing Strategies | — | — |
| [ ] | `10.2.1` Testing pyramid | — | — |
| [ ] | `10.2.2` Debugging from evidence | — | — |
| [ ] | `10.2.3` Acceptance tests before agents | — | — |
| [ ] | `10.3` CI/CD | — | [Phase 4 — Delivery](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-4-delivery) |
| [ ] | `10.3.1` CI pipeline shape | — | — |
| [ ] | `10.3.2` OIDC, secrets, and secure deploy credentials | — | — |
| [ ] | `10.3.3` Staging, rollback, and migrations | — | — |
| [ ] | `10.4` Observability | — | [Phase 4 — Delivery](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-4-delivery) |
| [ ] | `10.4.1` Logs, metrics, and traces | — | — |
| [ ] | `10.4.2` Health probes versus telemetry | — | — |
| [ ] | `10.4.3` Instrumentation in the app | — | — |
| [ ] | `10.5` Monitoring & Incident Response | — | — |
| [ ] | `10.5.1` Alerts that mean something | — | — |
| [ ] | `10.5.2` Incident response steps | — | — |
| [ ] | `10.5.3` Runbooks and post-incident notes | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 11 — Data literacy & analytical thinking

Understand how data is collected, structured, validated, analysed, interpreted, and communicated. The goal is to reason critically about data, spot weak conclusions, and decide from evidence. This phase complements `3.1` Data Composition, `3.13` Data Quality, `3.15` Data at Scale, and `9.3` Document Preparation — it focuses on understanding and reasoning about data, not only processing it. You can study these topics alongside earlier phases without changing [Learning position](#learning-position).

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `11.1` Data Literacy Fundamentals | — | — |
| [ ] | `11.1.1` Data literacy as evidence-based reasoning | — | — |
| [ ] | `11.1.2` Turning questions into measurable questions | — | — |
| [ ] | `11.2` Types of Data | — | — |
| [ ] | `11.2.1` Structured, semi-structured, and unstructured data | — | — |
| [ ] | `11.2.2` Quantitative and qualitative data | — | — |
| [ ] | `11.3` Data Sources & Collection | — | — |
| [ ] | `11.3.1` Primary and secondary sources | — | — |
| [ ] | `11.3.2` Collection bias and consent | — | — |
| [ ] | `11.4` Data Structures & Formats | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `11.4.1` Tables, documents, and events | — | — |
| [ ] | `11.4.2` Schemas and identifiers | — | — |
| [ ] | `11.5` Data Quality & Validation | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `11.5.1` Quality dimensions | — | — |
| [ ] | `11.5.2` Validation rules | — | — |
| [ ] | `11.6` Data Cleaning & Preparation | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `11.6.1` Cleaning without destroying evidence | — | — |
| [ ] | `11.6.2` Preparation for analysis and RAG | — | — |
| [ ] | `11.7` Descriptive Statistics | — | — |
| [ ] | `11.7.1` Centre and spread | — | — |
| [ ] | `11.7.2` Distributions and outliers | — | — |
| [ ] | `11.8` Probability Fundamentals | — | — |
| [ ] | `11.8.1` Probability as uncertainty | — | — |
| [ ] | `11.8.2` Conditional probability | — | — |
| [ ] | `11.9` Statistical Reasoning | — | — |
| [ ] | `11.9.1` Samples and inference | — | — |
| [ ] | `11.9.2` Hypothesis and evidence strength | — | — |
| [ ] | `11.10` Data Exploration & Analysis | — | — |
| [ ] | `11.10.1` Exploratory questions | — | — |
| [ ] | `11.10.2` Comparing groups | — | — |
| [ ] | `11.11` Data Visualisation | — | — |
| [ ] | `11.11.1` Choosing a chart | — | — |
| [ ] | `11.11.2` Honest visual encoding | — | — |
| [ ] | `11.12` Metrics, KPIs & Measurement | — | [Phase 4 — Delivery](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-4-delivery) |
| [ ] | `11.12.1` Defining a metric | — | — |
| [ ] | `11.12.2` Vanity versus decision metrics | — | — |
| [ ] | `11.13` Correlation vs Causation | — | — |
| [ ] | `11.13.1` Correlation is not causation | — | — |
| [ ] | `11.13.2` Causal claims and experiments | — | — |
| [ ] | `11.14` Bias & Misleading Data | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `11.14.1` Sources of bias | — | — |
| [ ] | `11.14.2` Misleading presentations | — | — |
| [ ] | `11.15` Data Interpretation & Decision-Making | — | — |
| [ ] | `11.15.1` From result to decision | — | — |
| [ ] | `11.15.2` Communicating uncertainty | — | — |
| [ ] | `11.16` Data Storytelling & Communication | — | — |
| [ ] | `11.16.1` Narrative structure | — | — |
| [ ] | `11.16.2` Audience and action | — | — |
| [ ] | `11.17` Data Governance & Privacy | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `11.17.1` Privacy and minimisation | — | — |
| [ ] | `11.17.2` Access, retention, and deletion | — | — |
| [ ] | `11.18` Data Literacy for AI Systems | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `11.18.1` Data quality for AI systems | — | — |
| [ ] | `11.18.2` Evaluating AI claims with data | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 12 — Go engineering

Go as a compiled, statically typed language for backend and systems work. Study `12.1` through `12.16` in order. Shared ideas such as hash maps, HTTP, transactions, testing, containers, and Azure stay in their existing domains; this phase teaches Go's language model and standard-library application. Current stable toolchain referenced by this curriculum: Go 1.27. Study notes and examples live in [CURRICULUM_GO.md](CURRICULUM_GO.md). You can study this phase without changing [Learning position](#learning-position).

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `12.1` Go Foundations and Toolchain | — | — |
| [ ] | `12.1.1` Language philosophy and compilation | — | — |
| [ ] | `12.1.2` Installing Go and using the toolchain | — | — |
| [ ] | `12.1.3` Modules, go.mod, and go.sum | — | — |
| [ ] | `12.1.4` Packages, exports, and project layout | — | — |
| [ ] | `12.2` Types and Control Flow | — | — |
| [ ] | `12.2.1` Variables, constants, and zero values | — | — |
| [ ] | `12.2.2` Numeric types, strings, and conversions | — | — |
| [ ] | `12.2.3` Conditionals, loops, and range | — | — |
| [ ] | `12.2.4` Scope, shadowing, and input validation | — | — |
| [ ] | `12.3` Functions and Error Handling | — | — |
| [ ] | `12.3.1` Functions, multiple returns, and variadics | — | — |
| [ ] | `12.3.2` Closures, recursion, and defer | — | — |
| [ ] | `12.3.3` Error values, wrapping, Is, and As | — | — |
| [ ] | `12.3.4` Panic, recover, and idiomatic handling | — | — |
| [ ] | `12.4` Data Structures and Strings | — | — |
| [ ] | `12.4.1` Arrays, slices, length, and capacity | — | — |
| [ ] | `12.4.2` Append, copy, and slice aliasing | — | — |
| [ ] | `12.4.3` Maps and lookup | — | — |
| [ ] | `12.4.4` Structs, runes, UTF-8, and builders | — | — |
| [ ] | `12.5` Pointers, Methods and Interfaces | — | — |
| [ ] | `12.5.1` Pointers and address operations | — | — |
| [ ] | `12.5.2` Methods, receivers, and method sets | — | — |
| [ ] | `12.5.3` Interfaces, nil values, and type switches | — | — |
| [ ] | `12.5.4` Embedding, composition, and interface design | — | — |
| [ ] | `12.6` Packages and API Design | — | — |
| [ ] | `12.6.1` Package organisation and internal packages | — | — |
| [ ] | `12.6.2` Dependency direction and import cycles | — | — |
| [ ] | `12.6.3` Public APIs, errors, and compatibility | — | — |
| [ ] | `12.6.4` Documentation and layout trade-offs | — | — |
| [ ] | `12.7` Generics and Reflection | — | — |
| [ ] | `12.7.1` Type parameters, constraints, and inference | — | — |
| [ ] | `12.7.2` Generic functions and collections | — | — |
| [ ] | `12.7.3` Reflection and safety | — | — |
| [ ] | `12.7.4` Interfaces versus generics | — | — |
| [ ] | `12.8` Memory and Runtime | — | — |
| [ ] | `12.8.1` Stack, heap, and escape analysis | — | — |
| [ ] | `12.8.2` Allocations, garbage collection, and lifetime | — | — |
| [ ] | `12.8.3` Slice, map, and interface representation | — | — |
| [ ] | `12.8.4` Scheduler fundamentals and the memory model | — | — |
| [ ] | `12.9` Concurrency | — | — |
| [ ] | `12.9.1` Goroutines and lifecycle | — | — |
| [ ] | `12.9.2` Channels, select, and closing | — | — |
| [ ] | `12.9.3` WaitGroups, mutexes, and atomics | — | — |
| [ ] | `12.9.4` Context, cancellation, and timeouts | — | — |
| [ ] | `12.9.5` Races, deadlocks, leaks, and safe shutdown | — | — |
| [ ] | `12.9.6` Worker pools, pipelines, and backpressure | — | — |
| [ ] | `12.10` Standard Library and I/O | — | — |
| [ ] | `12.10.1` Readers, writers, files, and bufio | — | — |
| [ ] | `12.10.2` JSON, CSV, time, and configuration | — | — |
| [ ] | `12.10.3` Context, networking basics, and cleanup | — | — |
| [ ] | `12.10.4` Streaming structured files | — | — |
| [ ] | `12.11` HTTP and Backend Engineering | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `12.11.1` Handlers, routing, and middleware | — | — |
| [ ] | `12.11.2` JSON APIs, validation, and error responses | — | — |
| [ ] | `12.11.3` Clients, timeouts, and context propagation | — | — |
| [ ] | `12.11.4` Authentication, shutdown, versioning, and API tests | — | — |
| [ ] | `12.12` Database Engineering | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `12.12.1` database/sql, drivers, and pooling | — | — |
| [ ] | `12.12.2` Parameterized queries, contexts, and cleanup | — | — |
| [ ] | `12.12.3` Transactions and isolation | — | — |
| [ ] | `12.12.4` Migrations, repositories, and integration tests | — | — |
| [ ] | `12.13` Testing and Debugging | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `12.13.1` Unit tests, tables, and subtests | — | — |
| [ ] | `12.13.2` HTTP tests, doubles, and integration tests | — | — |
| [ ] | `12.13.3` Fuzzing, benchmarks, race detector, and coverage | — | — |
| [ ] | `12.13.4` Debugging, static analysis, and concurrent tests | — | — |
| [ ] | `12.14` Performance Engineering | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `12.14.1` Benchmark methodology | — | — |
| [ ] | `12.14.2` CPU, memory, pprof, and tracing | — | — |
| [ ] | `12.14.3` Contention, latency, and throughput | — | — |
| [ ] | `12.14.4` Measure-first optimisation | — | — |
| [ ] | `12.15` Production and Cloud-Native Go | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `12.15.1` Configuration, slog, health, and shutdown | — | — |
| [ ] | `12.15.2` Metrics, tracing, and OpenTelemetry | — | — |
| [ ] | `12.15.3` Docker, CI, secrets, TLS, and vulnerability checks | — | — |
| [ ] | `12.15.4` Azure containers and operational troubleshooting | — | — |
| [ ] | `12.16` Advanced Go and Capstones | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `12.16.1` Advanced packages, APIs, and libraries | — | — |
| [ ] | `12.16.2` Advanced concurrency and runtime trade-offs | — | — |
| [ ] | `12.16.3` Capstones A and B: CLI processing and REST with PostgreSQL | — | — |
| [ ] | `12.16.4` Capstones C to E: workers, observability, and a distributed component | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |
