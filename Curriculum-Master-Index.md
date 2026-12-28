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
| [ ]    | Phase complete                   | All leaf topics above checked.                                       | —       |

---

## 2 — Data structures & algorithms

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `2.1` Big O Notation | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `2.2` Arrays | — | — |
| [ ] | `2.3` Hash Tables | — | — |
| [ ] | `2.4` Stacks & Queues | — | — |
| [ ] | `2.5` Linked Lists | — | — |
| [ ] | `2.6` Trees | — | — |
| [ ] | `2.7` Graphs | — | — |
| [ ] | `2.8` Sorting Algorithms | — | — |
| [ ] | `2.9` Searching Algorithms | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 3 — SQL & database engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `3.1` Data Composition | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `3.2` SQL Fundamentals | — | — |
| [ ] | `3.3` SELECT Statements | — | — |
| [ ] | `3.4` Filtering & Sorting | — | — |
| [ ] | `3.5` Joins | — | — |
| [ ] | `3.6` Aggregations | — | — |
| [ ] | `3.7` Subqueries | — | — |
| [ ] | `3.8` Indexes | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `3.9` Transactions | — | — |
| [ ] | `3.10` Isolation Levels | — | — |
| [ ] | `3.11` Query Optimisation | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `3.12` Database Design | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `3.13` Data Quality | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `3.14` Concurrency & Locking | — | — |
| [ ] | `3.15` Data at Scale | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 4 — PHP engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `4.1` PHP Runtime | — | — |
| [ ] | `4.2` Variables & Scope | — | — |
| [ ] | `4.3` Functions & Closures | — | — |
| [ ] | `4.4` OOP Fundamentals | — | — |
| [ ] | `4.5` Inheritance & Interfaces | — | — |
| [ ] | `4.6` Composer | — | — |
| [ ] | `4.7` Dependency Injection | — | — |
| [ ] | `4.8` Design Patterns | — | — |
| [ ] | `4.9` WordPress Internals | — | — |
| [ ] | `4.10` Laravel Concepts | — | — |
| [ ] | `4.11` Security & Performance | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 5 — Python engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `5.1` Python Runtime | — | — |
| [ ] | `5.2` Variables & Memory | — | — |
| [ ] | `5.3` Functions & Closures | — | — |
| [ ] | `5.4` OOP Fundamentals | — | — |
| [ ] | `5.5` Packages & Virtual Environments | — | — |
| [ ] | `5.6` AsyncIO | — | — |
| [ ] | `5.7` Testing | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `5.8` FastAPI | — | — |
| [ ] | `5.9` Production Python | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 6 — Backend systems

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `6.1` HTTP Fundamentals | — | — |
| [ ] | `6.2` REST APIs | — | — |
| [ ] | `6.3` Authentication | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `6.4` Authorization | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `6.5` Sessions & Cookies | — | — |
| [ ] | `6.6` JWT | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `6.7` OAuth | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `6.8` Caching | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `6.9` Message Queues | — | [Phase 6 — Integration](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-6-integration) |
| [ ] | `6.10` Event-Driven Architecture | — | [Phase 6 — Integration](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-6-integration) |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 7 — System design

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `7.1` Scalability | — | [Phase 2 — Performance](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-2-performance) |
| [ ] | `7.2` Load Balancing | — | — |
| [ ] | `7.3` Distributed Systems | — | — |
| [ ] | `7.4` CAP Theorem | — | — |
| [ ] | `7.5` Reliability Patterns | — | — |
| [ ] | `7.6` Service Boundaries | — | — |
| [ ] | `7.7` High-Level Architecture Design | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 8 — Cloud & Azure

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `8.1` Docker | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.2` Containers | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.3` Azure Fundamentals | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.4` Azure Identity | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.5` Azure Functions | — | — |
| [ ] | `8.6` Azure Container Apps | — | [Phase 3 — Azure](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-3-azure) |
| [ ] | `8.7` Azure AI Search | — | — |
| [ ] | `8.8` Infrastructure as Code | — | [Phase 4 — Delivery](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-4-delivery) |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 9 — AI engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `9.1` LLM Fundamentals | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.2` Prompt Engineering | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.3` Document Preparation | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.4` Embeddings | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.5` Vector Search | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.6` RAG | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.7` Agent Design | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.8` Evaluation | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.9` AI Safety | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `9.10` MCP | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 10 — Professional engineering

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `10.1` Git Internals | — | — |
| [ ] | `10.2` Testing Strategies | — | — |
| [ ] | `10.3` CI/CD | — | [Phase 4 — Delivery](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-4-delivery) |
| [ ] | `10.4` Observability | — | [Phase 4 — Delivery](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-4-delivery) |
| [ ] | `10.5` Monitoring & Incident Response | — | — |
| [ ] | Phase complete | All leaf topics above checked. | — |

---

## 11 — Data literacy & analytical thinking

Understand how data is collected, structured, validated, analysed, interpreted, and communicated. The goal is to reason critically about data, spot weak conclusions, and decide from evidence. This phase complements `3.1` Data Composition, `3.13` Data Quality, `3.15` Data at Scale, and `9.3` Document Preparation — it focuses on understanding and reasoning about data, not only processing it. You can study these topics alongside earlier phases without changing [Learning position](#learning-position).

| Status | Topic | Summary | Roadmap |
| :---: | --- | --- | --- |
| [ ] | `11.1` Data Literacy Fundamentals | — | — |
| [ ] | `11.2` Types of Data | — | — |
| [ ] | `11.3` Data Sources & Collection | — | — |
| [ ] | `11.4` Data Structures & Formats | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `11.5` Data Quality & Validation | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `11.6` Data Cleaning & Preparation | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `11.7` Descriptive Statistics | — | — |
| [ ] | `11.8` Probability Fundamentals | — | — |
| [ ] | `11.9` Statistical Reasoning | — | — |
| [ ] | `11.10` Data Exploration & Analysis | — | — |
| [ ] | `11.11` Data Visualisation | — | — |
| [ ] | `11.12` Metrics, KPIs & Measurement | — | [Phase 4 — Delivery](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-4-delivery) |
| [ ] | `11.13` Correlation vs Causation | — | — |
| [ ] | `11.14` Bias & Misleading Data | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | `11.15` Data Interpretation & Decision-Making | — | — |
| [ ] | `11.16` Data Storytelling & Communication | — | — |
| [ ] | `11.17` Data Governance & Privacy | — | [Phase 1 — Application architecture](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-1-application-architecture) |
| [ ] | `11.18` Data Literacy for AI Systems | — | [Phase 5 — AI](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md#phase-5-ai) |
| [ ] | Phase complete | All leaf topics above checked. | — |