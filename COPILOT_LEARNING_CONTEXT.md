# Copilot learning context

> **Auto-generated.** Do not edit by hand. Regenerate with `py scripts/generate_copilot_context.py`.
> This file is the full audit snapshot for Microsoft 365 Copilot. Authoritative sources remain the Master Index, lesson continuation state, retention tracker, and review log.
> Everyday paste: `COPILOT_SESSION_CONTEXT.md`.

**Generated at:** 2026-12-28 12:39:16 UTC  
**Source fingerprint:** `1a2d6eea3239bb6ae463a97a66df83e2a6a43daf40324bd4ee50c702c1f1c349`  
**Retention protocol version:** Option B v2

### Source files

| File | Role |
| --- | --- |
| `Curriculum-Master-Index.md` | Completion, hierarchy, learning position |
| `CURRICULUM_RETENTION.md` | Current scores and review dates |
| `CURRICULUM_REVIEW_LOG.md` | Append-only assessment history |
| `CURRICULUM_SESSION_STATE.md` | Generated session snapshot and timestamp |
| `CURRICULUM_LESSON_STATE.json` | Exact lesson continuation inside the current leaf |
| `CURRICULUM_PAUSE_STATE.json` | Pause and resume context |
| `CURRICULUM_ACTIVITY_HISTORY.json` | Completed unnumbered learning activities |
| `CURRICULUM_TUTOR_PROTOCOL.md` | Option B teaching workflow |

---

## Generation notices

- Exact lesson continuation module differs from the Master Index current module. Section 2 remains the completion position. Resume from Exact Lesson Continuation State.

## Section 1: Copilot operating instructions

You are tutoring Shemaiah through the learning-plan curriculum using **Option B v2**.
This pasted document is the session context. Treat it as a snapshot. Do **not** invent
missing scores, dates, completion ticks, or history.

**Standing start instruction:** if Shemaiah pastes this document and then says
`Continue Module [ID]` (for example `Continue Module 1.6.3`), treat that as:
use the supplied learning context and follow the Option B protocol.
Do not wait for those extra phrases. The paste itself is the learning context.

Repository: https://github.com/shemaiahCox/learning-plan

### Authority

- **Curriculum Master Index** (`Curriculum-Master-Index.md`) is authoritative for topic IDs, completion `[x]` / `[ ]`, summaries, learning position, and progress.
- **Lesson continuation** (`CURRICULUM_LESSON_STATE.json`) is authoritative for the exact lesson inside the current leaf. It does not change leaf completion.
- **Pause context** (`CURRICULUM_PAUSE_STATE.json`) is authoritative for pause/resume details. It does not change leaf completion or retention scores.
- **Learning activity history** (`CURRICULUM_ACTIVITY_HISTORY.json`) is authoritative for completed unnumbered activities. Internal activity IDs are not official lesson IDs.
- **Retention tracker** (`CURRICULUM_RETENTION.md`) is authoritative for current mastery and review dates.
- **Review log** (`CURRICULUM_REVIEW_LOG.md`) is append-only assessment history.
- This generated file is **not** authoritative. If it conflicts with those sources, say so and follow the sources.
- Never use AI Software Systems Engineer Roadmap phase checkboxes as curriculum completion state.
- Completing a sublesson does not mark the parent Master Index leaf complete.

### Teaching protocol

- Teach interactively, one concept at a time.
- Explain concepts, syntax, and underlying reasoning.
- Provide practical examples and exercises.
- Wait for Shemaiah's answers before progressing or revealing solutions.
- Correct misunderstandings before continuing.
- Begin with a brief, skippable refresher tied to the current or last-completed module.
- Include **2–3 historical review questions** from **completed** leaf topics before new material.
- Prioritise overdue topics, then `needs_reinforcement` / `incomplete` / `developing`, then due `not_assessed` items.
- Include unrelated historical topics where appropriate.
- Preserve hierarchical topic IDs (`1.6.3`, `3.13`).
- Do not repeat whole completed sections unless asked or retention is weak.
- Do not fabricate assessment results.
- Do not automatically mark lessons complete.
- Do not invent lesson IDs or lesson titles. The next lesson comes from Exact Lesson Continuation State, from the Master Index, or from a title Shemaiah confirms.

### Start of session

When Shemaiah says `Continue Module [ID]`, or otherwise names a module to continue:

1. Use this supplied learning context. Follow the Option B protocol.
2. Confirm the requested module ID and title from Section 2 or Section 3.
3. If that module is the current module in Exact Lesson Continuation State, resume at the recorded next lesson.
4. Offer the skippable refresher.
5. Ask the historical review questions first.
6. Then teach the requested module.

### Continue my curriculum

When Shemaiah says `Continue my curriculum`:

a. Read this supplied learning context.
b. Identify the current Master Index module in Section 2.
c. Read **Exact Lesson Continuation State**.
d. Resume from the recorded next lesson when that section names a next lesson ID and title.
e. If the next lesson is not determined, explain the last completed lesson and determine the next appropriate lesson from the real curriculum structure or from what Shemaiah confirms. Do not invent a lesson ID or title.
f. Follow Option B v2:
   - Brief skippable refresher
   - 2–3 historical retention questions from completed leaves
   - Interactive teaching
   - Score recall, technical reasoning, and practical application only for dimensions actually tested
   - Emit the Git agent handoff automatically, including `lesson_progress`

A completed sublesson does not complete the parent Master Index leaf.

If this paste is incomplete, say what is missing. Do not invent a substitute curriculum.

---

## Section 2: Current learning position

Derived from `Curriculum-Master-Index.md`.

| Field | Value |
| --- | --- |
| **Current module ID** | `1.6.4` |
| **Current module title** | Inheritance |
| **Current module completion** | not complete |
| **Last completed module** | `1.6.3` Classes |
| **Next recommended module** | `1.6.4` Inheritance |
| **Progress** | 11 leaf topics completed |

### Relevant prerequisites

- Last completed module: `1.6.3` Classes
- Previous leaf in Master Index order: `1.6.3` Classes
- Parent grouping: `1.6` is a grouping ID, not an assessable leaf.
- REQUIRED prerequisites block progression. RECOMMENDED and PREVIEW references do not.
- A REQUIRED parent-leaf reference means that leaf must be complete. A REQUIRED subtopic reference means only that subtopic must be complete.

---

## Exact Lesson Continuation State

Generated from `CURRICULUM_LESSON_STATE.json`. Lesson position is separate from Master Index completion and retention scores. A completed lesson does not mark the parent module complete.

| Field | Value |
| --- | --- |
| **Current Master Index module** | `1.6.3` Classes |
| **Parent module complete** | yes |
| **Last completed lesson** | `1.6.3.11` Method overriding and super |
| **Last lesson status** | completed |
| **Next lesson** | not determined |
| **Last learning session** | 2026-12-28 |
| **Current learning activity** | None active |
| **Last completed learning activity** | Getters, Setters and Private Fields |
| **Last completed activity assessment** | 6/6 (Strong) |
| **Current concept** | Not applicable |
| **Next official lesson** | Next lesson not selected |
| **Pause status** | Not paused |

---

## Official numbered subtopics

Generated from `Curriculum-Master-Index.md`. Subtopics complete independently. A completed subtopic does not complete the parent leaf. Unnumbered activities are listed separately and are not official subtopics.

### `1.6.3` Classes

Parent leaf status: complete.

| Status | Subtopic | Title |
| :---: | --- | --- |
| [x] | `1.6.3.6` | Class Inheritance Using extends |
| [x] | `1.6.3.7` | Class declarations and constructors |
| [x] | `1.6.3.8` | Instance methods and public fields |
| [x] | `1.6.3.9` | Getters, setters, and private fields |
| [x] | `1.6.3.10` | Static methods and static properties |
| [x] | `1.6.3.11` | Method overriding and super |

Reserved historical IDs `1.6.3.1`–`1.6.3.5` remain unused. They have no verified titles or completion and are not official rows.

Existing unnumbered activity evidence may support abbreviated teaching and targeted assessment for `1.6.3.7`–`1.6.3.11`. It does not complete those numbered lessons. Official completion requires demonstrated coverage and a valid COMPLETION checkpoint.

---

## Pause and resume context

Generated from `CURRICULUM_PAUSE_STATE.json`. This is the authoritative pause record. Copilot output is not stored until Cursor imports a checkpoint.

| Field | Value |
| --- | --- |
| **Paused** | no |
| **Checkpoint type** | — |
| **Paused at** | — |
| **Module** | `1.6.3` |
| **Lesson** | `1.6.3.11` Method overriding and super (completed) |
| **Last completed subtopic** | `1.6.3.11` Method overriding and super |
| **Last session date** | 2026-12-28 |
| **Next teaching action** | none recorded |

### Concepts already covered

_None recorded._

### Exercises already completed

_None recorded._

### Unanswered exercises

_None recorded._

### Misconceptions requiring reinforcement

_None recorded._

### Assessment evidence already collected

_None recorded._

---

## Learning activity history

Generated from `CURRICULUM_ACTIVITY_HISTORY.json`. Completed unnumbered activities are stored separately from official numbered lessons, active pause state, and retention scores. Internal activity IDs are not official lesson IDs.

| Field | Value |
| --- | --- |
| **Last completed learning activity** | Getters, Setters and Private Fields |
| **Last completed activity date** | 2026-12-26 |
| **Last completed activity assessment** | 6/6 (Strong) |
| **Concepts recently demonstrated** | Getter syntax and property-style access; Setter syntax and validation; Private class fields using #; Backing properties and direct property access; Avoiding recursive setter invocation |

### Recently completed learning activities

- Getters, Setters and Private Fields — `1.6.3` Classes — 2026-12-26 — completed — 6/6 (Strong)
  - Concepts: Getter syntax and property-style access; Setter syntax and validation; Private class fields using #; Backing properties and direct property access; Avoiding recursive setter invocation
  - Evidence: Correctly identified getter and setter invocation syntax.; Explained that assigning to a property inside its own setter causes recursion.; Correctly explained why underscore-prefixed properties remain publicly accessible.; Independently implemented a BankAccount class with a private field, getter, setter, and non-negative validation.; Correctly explained that private fields prevent direct external modification.
- JavaScript Classes Practical Challenge — `1.6.3` Classes — 2026-12-26 — completed — 6/6 (Strong)
  - Concepts: Class declarations; Constructors and instance properties; Class inheritance using extends; Parent constructor invocation using super; Method overriding; Calling inherited methods using super; Static class properties; Prototype lookup and property shadowing
  - Evidence: Correctly identified instance property ownership and inherited prototype methods.; Correctly predicted property shadowing and prototype lookup behaviour.; Independently implemented Employee and Developer classes satisfying all ten requirements.; Correctly used super(name, salary) and super.getDetails() to reuse parent functionality.; Correctly defined and accessed static company properties on both constructors.
- Static Methods and Static Properties — `1.6.3` Classes — 2026-12-23 — completed — 6/6 (Strong)
  - Concepts: Static properties; Static methods; Calling static methods from instance methods; Static method inheritance; Static method overriding; Using super inside static methods; this binding in inherited static methods; Constructor versus instance prototype inheritance
  - Evidence: Completed the unnumbered Static Methods and Static Properties activity within 1.6.3 Classes on 2026-12-23.; Demonstrated static properties, static methods, static method inheritance, overriding, super, this binding, and constructor versus instance prototype inheritance.; Final reinforcement assessment: recall 2, technical reasoning 2, practical application 2, total 6.

---

## Section 3: Curriculum Master Index

Complete hierarchy copied from `Curriculum-Master-Index.md`. Numbering and completion status are unchanged.
Master Index leaves are the completion and retention units. Official numbered subtopics sit beneath a leaf and are not leaves. `Phase complete` is not a leaf. Grouping IDs such as `1.5` or `1.6` are not table rows and are not assessable.

**Progress:** 11 topics completed

**Learning position:** current `1.6.4` Inheritance; next `1.6.4` Inheritance; last completed `1.6.3` Classes

### 1 — JavaScript & TypeScript runtime

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [x] | `1.1` | Execution Contexts | `1` | yes | Contexts hold env + `this` per invocation. |
| [x] | `1.2` | Scope & Lexical Scope | `1` | yes | Scope follows source structure (`let`/`const`, TDZ). |
| [x] | `1.3` | Closures | `1` | yes | Inner functions keep bindings from outer scopes. |
| [x] | `1.4` | Objects & References | `1` | yes | Mutation does not change which object a reference points to. |
| [x] | `1.5.1` | Call Stack | `1.5` | yes | Synchronous calls stack frames on the call stack. |
| [x] | `1.5.2` | Event Loop | `1.5` | yes | Single-threaded model; async work resumes via the event loop. |
| [x] | `1.5.3` | Microtasks vs Macrotasks | `1.5` | yes | Microtasks (e.g. promises) run before the next macrotask. |
| [x] | `1.5.4` | `this` Keyword | `1.5` | yes | `this` comes from the call site; arrow functions use lexical `this`. |
| [x] | `1.6.1` | Prototype Chain | `1.6` | yes | Property lookup walks the prototype chain. |
| [x] | `1.6.2` | Constructors | `1.6` | yes | `new` runs a constructor, which sets up the instance and its prototype. |
| [x] | `1.6.3` | Classes | `1.6` | yes | Classes combine constructors, methods, accessors, static members, and inheritance with super. |
| [x] | `1.6.3.6` | Class Inheritance Using extends | `1.6.3` | no | Class inheritance uses `extends`. |
| [x] | `1.6.3.7` | Class declarations and constructors | `1.6.3` | no | Class declarations use constructors to set independent instance properties. |
| [x] | `1.6.3.8` | Instance methods and public fields | `1.6.3` | no | Instance methods are shared on the prototype; public fields belong to each instance. |
| [x] | `1.6.3.9` | Getters, setters, and private fields | `1.6.3` | no | Getters and setters control access; `#` fields stay private to the class. |
| [x] | `1.6.3.10` | Static methods and static properties | `1.6.3` | no | Static methods and properties belong to the class, not each instance. |
| [x] | `1.6.3.11` | Method overriding and super | `1.6.3` | no | Overridden methods replace inherited behaviour; `super` calls the parent. |
| [ ] | `1.6.4` | Inheritance | `1.6` | yes | — |
| [ ] | — | Phase complete | `1` | no | All leaf topics above checked. |

### 2 — Data structures & algorithms

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `2.1` | Big O Notation | `2` | yes | — |
| [ ] | `2.2` | Arrays | `2` | yes | — |
| [ ] | `2.3` | Hash Tables | `2` | yes | — |
| [ ] | `2.4` | Stacks & Queues | `2` | yes | — |
| [ ] | `2.5` | Linked Lists | `2` | yes | — |
| [ ] | `2.6` | Trees | `2` | yes | — |
| [ ] | `2.7` | Graphs | `2` | yes | — |
| [ ] | `2.8` | Sorting Algorithms | `2` | yes | — |
| [ ] | `2.9` | Searching Algorithms | `2` | yes | — |
| [ ] | — | Phase complete | `2` | no | All leaf topics above checked. |

### 3 — SQL & database engineering

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `3.1` | Data Composition | `3` | yes | — |
| [ ] | `3.2` | SQL Fundamentals | `3` | yes | — |
| [ ] | `3.3` | SELECT Statements | `3` | yes | — |
| [ ] | `3.4` | Filtering & Sorting | `3` | yes | — |
| [ ] | `3.5` | Joins | `3` | yes | — |
| [ ] | `3.6` | Aggregations | `3` | yes | — |
| [ ] | `3.7` | Subqueries | `3` | yes | — |
| [ ] | `3.8` | Indexes | `3` | yes | — |
| [ ] | `3.9` | Transactions | `3` | yes | — |
| [ ] | `3.10` | Isolation Levels | `3` | yes | — |
| [ ] | `3.11` | Query Optimisation | `3` | yes | — |
| [ ] | `3.12` | Database Design | `3` | yes | — |
| [ ] | `3.13` | Data Quality | `3` | yes | — |
| [ ] | `3.14` | Concurrency & Locking | `3` | yes | — |
| [ ] | `3.15` | Data at Scale | `3` | yes | — |
| [ ] | — | Phase complete | `3` | no | All leaf topics above checked. |

### 4 — PHP engineering

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `4.1` | PHP Runtime | `4` | yes | — |
| [ ] | `4.2` | Variables & Scope | `4` | yes | — |
| [ ] | `4.3` | Functions & Closures | `4` | yes | — |
| [ ] | `4.4` | OOP Fundamentals | `4` | yes | — |
| [ ] | `4.5` | Inheritance & Interfaces | `4` | yes | — |
| [ ] | `4.6` | Composer | `4` | yes | — |
| [ ] | `4.7` | Dependency Injection | `4` | yes | — |
| [ ] | `4.8` | Design Patterns | `4` | yes | — |
| [ ] | `4.9` | WordPress Internals | `4` | yes | — |
| [ ] | `4.10` | Laravel Concepts | `4` | yes | — |
| [ ] | `4.11` | Security & Performance | `4` | yes | — |
| [ ] | — | Phase complete | `4` | no | All leaf topics above checked. |

### 5 — Python engineering

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `5.1` | Python Runtime | `5` | yes | — |
| [ ] | `5.2` | Variables & Memory | `5` | yes | — |
| [ ] | `5.3` | Functions & Closures | `5` | yes | — |
| [ ] | `5.4` | OOP Fundamentals | `5` | yes | — |
| [ ] | `5.5` | Packages & Virtual Environments | `5` | yes | — |
| [ ] | `5.6` | AsyncIO | `5` | yes | — |
| [ ] | `5.7` | Testing | `5` | yes | — |
| [ ] | `5.8` | FastAPI | `5` | yes | — |
| [ ] | `5.9` | Production Python | `5` | yes | — |
| [ ] | — | Phase complete | `5` | no | All leaf topics above checked. |

### 6 — Backend systems

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `6.1` | HTTP Fundamentals | `6` | yes | — |
| [ ] | `6.2` | REST APIs | `6` | yes | — |
| [ ] | `6.3` | Authentication | `6` | yes | — |
| [ ] | `6.4` | Authorization | `6` | yes | — |
| [ ] | `6.5` | Sessions & Cookies | `6` | yes | — |
| [ ] | `6.6` | JWT | `6` | yes | — |
| [ ] | `6.7` | OAuth | `6` | yes | — |
| [ ] | `6.8` | Caching | `6` | yes | — |
| [ ] | `6.9` | Message Queues | `6` | yes | — |
| [ ] | `6.10` | Event-Driven Architecture | `6` | yes | — |
| [ ] | — | Phase complete | `6` | no | All leaf topics above checked. |

### 7 — System design

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `7.1` | Scalability | `7` | yes | — |
| [ ] | `7.2` | Load Balancing | `7` | yes | — |
| [ ] | `7.3` | Distributed Systems | `7` | yes | — |
| [ ] | `7.4` | CAP Theorem | `7` | yes | — |
| [ ] | `7.5` | Reliability Patterns | `7` | yes | — |
| [ ] | `7.6` | Service Boundaries | `7` | yes | — |
| [ ] | `7.7` | High-Level Architecture Design | `7` | yes | — |
| [ ] | — | Phase complete | `7` | no | All leaf topics above checked. |

### 8 — Cloud & Azure

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `8.1` | Docker | `8` | yes | — |
| [ ] | `8.2` | Containers | `8` | yes | — |
| [ ] | `8.3` | Azure Fundamentals | `8` | yes | — |
| [ ] | `8.4` | Azure Identity | `8` | yes | — |
| [ ] | `8.5` | Azure Functions | `8` | yes | — |
| [ ] | `8.6` | Azure Container Apps | `8` | yes | — |
| [ ] | `8.7` | Azure AI Search | `8` | yes | — |
| [ ] | `8.8` | Infrastructure as Code | `8` | yes | — |
| [ ] | — | Phase complete | `8` | no | All leaf topics above checked. |

### 9 — AI engineering

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `9.1` | LLM Fundamentals | `9` | yes | — |
| [ ] | `9.2` | Prompt Engineering | `9` | yes | — |
| [ ] | `9.3` | Document Preparation | `9` | yes | — |
| [ ] | `9.4` | Embeddings | `9` | yes | — |
| [ ] | `9.5` | Vector Search | `9` | yes | — |
| [ ] | `9.6` | RAG | `9` | yes | — |
| [ ] | `9.7` | Agent Design | `9` | yes | — |
| [ ] | `9.8` | Evaluation | `9` | yes | — |
| [ ] | `9.9` | AI Safety | `9` | yes | — |
| [ ] | `9.10` | MCP | `9` | yes | — |
| [ ] | — | Phase complete | `9` | no | All leaf topics above checked. |

### 10 — Professional engineering

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `10.1` | Git Internals | `10` | yes | — |
| [ ] | `10.2` | Testing Strategies | `10` | yes | — |
| [ ] | `10.3` | CI/CD | `10` | yes | — |
| [ ] | `10.4` | Observability | `10` | yes | — |
| [ ] | `10.5` | Monitoring & Incident Response | `10` | yes | — |
| [ ] | — | Phase complete | `10` | no | All leaf topics above checked. |

### 11 — Data literacy & analytical thinking

Understand how data is collected, structured, validated, analysed, interpreted, and communicated. The goal is to reason critically about data, spot weak conclusions, and decide from evidence. This phase complements `3.1` Data Composition, `3.13` Data Quality, `3.15` Data at Scale, and `9.3` Document Preparation — it focuses on understanding and reasoning about data, not only processing it. You can study these topics alongside earlier phases without changing [Learning position](#learning-position).

| Status | Topic ID | Title | Parent | Leaf | Summary |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | `11.1` | Data Literacy Fundamentals | `11` | yes | — |
| [ ] | `11.2` | Types of Data | `11` | yes | — |
| [ ] | `11.3` | Data Sources & Collection | `11` | yes | — |
| [ ] | `11.4` | Data Structures & Formats | `11` | yes | — |
| [ ] | `11.5` | Data Quality & Validation | `11` | yes | — |
| [ ] | `11.6` | Data Cleaning & Preparation | `11` | yes | — |
| [ ] | `11.7` | Descriptive Statistics | `11` | yes | — |
| [ ] | `11.8` | Probability Fundamentals | `11` | yes | — |
| [ ] | `11.9` | Statistical Reasoning | `11` | yes | — |
| [ ] | `11.10` | Data Exploration & Analysis | `11` | yes | — |
| [ ] | `11.11` | Data Visualisation | `11` | yes | — |
| [ ] | `11.12` | Metrics, KPIs & Measurement | `11` | yes | — |
| [ ] | `11.13` | Correlation vs Causation | `11` | yes | — |
| [ ] | `11.14` | Bias & Misleading Data | `11` | yes | — |
| [ ] | `11.15` | Data Interpretation & Decision-Making | `11` | yes | — |
| [ ] | `11.16` | Data Storytelling & Communication | `11` | yes | — |
| [ ] | `11.17` | Data Governance & Privacy | `11` | yes | — |
| [ ] | `11.18` | Data Literacy for AI Systems | `11` | yes | — |
| [ ] | — | Phase complete | `11` | no | All leaf topics above checked. |

---

## Section 4: Retention context

Scores and dates below come from `CURRICULUM_RETENTION.md` and `CURRICULUM_REVIEW_LOG.md`. Missing values stay `—`. Nothing here is invented.

**As of session-state date:** 2026-12-28

### Completed leaf topics eligible for assessment

Only these IDs may appear in the primary retention `assessments` array:

- `1.1` Execution Contexts
- `1.2` Scope & Lexical Scope
- `1.3` Closures
- `1.4` Objects & References
- `1.5.1` Call Stack
- `1.5.2` Event Loop
- `1.5.3` Microtasks vs Macrotasks
- `1.5.4` `this` Keyword
- `1.6.1` Prototype Chain
- `1.6.2` Constructors
- `1.6.3` Classes

### Latest assessment scores

| Topic ID | Topic | Mastery | Last review | Next review | Consecutive strong | Recall | Technical reasoning | Practical application | Total |
| :--- | --- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `1.1` | Execution Contexts | strong | 2026-12-22 | 2026-12-29 | 1 | 2 | 2 | 2 | 6 |
| `1.2` | Scope & Lexical Scope | strong | 2026-12-26 | 2027-01-09 | 2 | 2 | 2 | 2 | 6 |
| `1.3` | Closures | strong | 2026-12-21 | 2026-12-28 | 1 | 2 | 2 | 2 | 6 |
| `1.4` | Objects & References | strong | 2026-12-26 | 2027-01-09 | 2 | 2 | 2 | 1 | 5 |
| `1.5.1` | Call Stack | strong | 2026-12-23 | 2026-12-30 | 1 | 2 | 2 | 1 | 5 |
| `1.5.2` | Event Loop | strong | 2026-12-26 | 2027-01-09 | 2 | 2 | 2 | 2 | 6 |
| `1.5.3` | Microtasks vs Macrotasks | strong | 2026-12-21 | 2026-12-28 | 1 | 2 | 2 | 1 | 5 |
| `1.5.4` | `this` Keyword | strong | 2026-12-22 | 2026-12-29 | 1 | 2 | 2 | 1 | 5 |
| `1.6.1` | Prototype Chain | strong | 2026-12-22 | 2026-12-29 | 1 | 2 | 2 | 2 | 6 |
| `1.6.2` | Constructors | strong | 2026-12-23 | 2026-12-30 | 1 | 2 | 2 | 2 | 6 |
| `1.6.3` | Classes | not_assessed | — | — | 0 | — | — | — | — |

### Weak areas

_None recorded._

### Overdue review topics

_None._

### Due for review

- `1.3` Closures — `strong` — next review 2026-12-28
- `1.5.3` Microtasks vs Macrotasks — `strong` — next review 2026-12-28
- `1.6.3` Classes — `not_assessed` — next review —

### Upcoming review dates

- `1.1` Execution Contexts — 2026-12-29 (`strong`)
- `1.5.4` `this` Keyword — 2026-12-29 (`strong`)
- `1.6.1` Prototype Chain — 2026-12-29 (`strong`)
- `1.5.1` Call Stack — 2026-12-30 (`strong`)
- `1.6.2` Constructors — 2026-12-30 (`strong`)
- `1.2` Scope & Lexical Scope — 2027-01-09 (`strong`)
- `1.4` Objects & References — 2027-01-09 (`strong`)
- `1.5.2` Event Loop — 2027-01-09 (`strong`)

### Not yet assessed

- `1.6.3` Classes

### Recent assessment history

- 2026-12-22 — `1.1` Execution Contexts — recall=2, technical_reasoning=2, practical_application=2, total=6, classification=strong, incomplete=False, consecutive_strong_after=1, next_review=2026-12-29, source=copilot, notes=Correctly calculated execution output, identified execution contexts and explained lexical scope resolution.
- 2026-12-22 — `1.5.4` `this` Keyword — recall=2, technical_reasoning=2, practical_application=1, total=5, classification=strong, incomplete=False, consecutive_strong_after=1, next_review=2026-12-29, source=copilot, notes=Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- 2026-12-22 — `1.6.1` Prototype Chain — recall=2, technical_reasoning=2, practical_application=2, total=6, classification=strong, incomplete=False, consecutive_strong_after=1, next_review=2026-12-29, source=copilot, notes=Correctly distinguished constructor.prototype from instance internal prototype, identified shared inherited methods and explained prototype-based property lookup.
- 2026-12-23 — `1.2` Scope & Lexical Scope — recall=2, technical_reasoning=2, practical_application=1, total=5, classification=strong, incomplete=False, consecutive_strong_after=1, next_review=2026-12-30, source=copilot, notes=Correctly identified lexical scope and explained that callbacks retain their defining environment. Understood shared closure state but initially calculated mutation outputs incorrectly.
- 2026-12-23 — `1.5.1` Call Stack — recall=1, technical_reasoning=2, practical_application=1, total=4, classification=developing, incomplete=False, consecutive_strong_after=0, next_review=2026-12-26, source=copilot, notes=Initially confused nested function execution order. After reinforcement, correctly explained LIFO and return-to-caller behaviour. Minor output error remained and the currently executing function was omitted from the call stack.
- 2026-12-23 — `1.6.2` Constructors — recall=2, technical_reasoning=2, practical_application=2, total=6, classification=strong, incomplete=False, consecutive_strong_after=1, next_review=2026-12-30, source=copilot, notes=Correctly predicted constructor outputs, identified own versus inherited properties, explained prototype linkage and shared methods, and demonstrated property shadowing through instance-level method replacement.
- 2026-12-23 — `1.5.1` Call Stack — recall=2, technical_reasoning=2, practical_application=1, total=5, classification=strong, incomplete=False, consecutive_strong_after=1, next_review=2026-12-30, source=copilot, notes=Correctly predicted A, C, B, D and explained that outer resumes after inner returns. Identified all active execution contexts but reversed outer and inner in bottom-to-top stack order.
- 2026-12-26 — `1.5.2` Event Loop — recall=2, technical_reasoning=2, practical_application=2, total=6, classification=strong, incomplete=False, consecutive_strong_after=2, next_review=2027-01-09, source=copilot, notes=Correctly predicted A, F, B, D, C, E. Understood that C is queued after D, with minor imprecision about the first Promise callback pausing.
- 2026-12-26 — `1.2` Scope & Lexical Scope — recall=2, technical_reasoning=2, practical_application=2, total=6, classification=strong, incomplete=False, consecutive_strong_after=2, next_review=2027-01-09, source=copilot, notes=Correctly predicted 20 and explained that lexical scope is determined by function definition rather than invocation.
- 2026-12-26 — `1.4` Objects & References — recall=2, technical_reasoning=2, practical_application=1, total=5, classification=strong, incomplete=False, consecutive_strong_after=2, next_review=2027-01-09, source=copilot, notes=Correctly explained shared object references and distinct object identities. Incorrectly predicted the original name and skills after mutations through a shared reference.

### Not eligible for retention assess yet

Incomplete leaves cannot be scored by `assess` until they are ticked and `sync` has run:

- `1.6.4` Inheritance
- `2.1` Big O Notation
- `2.2` Arrays
- `2.3` Hash Tables
- … 99 further incomplete leaves remain in Section 3.

---

## Section 5: End-of-session handoff protocol

When sufficient assessment evidence has been collected, generate the Git agent handoff
**automatically**. Do not wait for Shemaiah to request it.

Completion and retention are **separate** operations.

- Retention scores never tick or untick Master Index rows by themselves.
- A module is complete only when Shemaiah has demonstrated sufficient understanding.
- If assessment is incomplete, preserve the existing completion status and record outstanding requirements.
- Never mark an incomplete module as complete.
- Never mark a parent grouping or `Phase complete` row as a substitute for a leaf.

### Assessment scoring

Score each tested dimension separately:

- Recall: 0–2
- Technical reasoning: 0–2
- Practical application: 0–2

Only assign scores to dimensions actually tested. Omit untested dimensions. Do not invent scores.

### Completion JSON schema

Completion is separate from retention. Emit a `completion` object. Copilot is the teacher,
so Copilot writes the Master Index summary when the leaf is complete.

```json
{
  "completion": {
    "topic_id": "CURRENT_LEAF_ID",
    "mark_complete": true,
    "summary": "One short reminder sentence from this lesson, not a full explanation.",
    "evidence": "Actual observed assessment evidence."
  }
}
```

This is an illustrative schema example, not a real completion decision.

Rules:

- `topic_id` must be the current **leaf**.
- Set `mark_complete` to `true` only when understanding was demonstrated.
- When `mark_complete` is `true`, `summary` is required: one short sentence in the same style as existing Master Index reminders (for example `new` runs a constructor, which sets up the instance and its prototype.).
- Write the summary from what was actually taught and assessed. Do not invent a summary for a topic that was not completed.
- When `mark_complete` is `false`, set `summary` to `null` and leave the existing Master Index summary unchanged.
- Do not put `summary` inside the retention `assessments` array. `scripts/curriculum_retention.py assess` does not use that field.

### Retention JSON schema

The retention JSON **must** use the existing `scripts/curriculum_retention.py assess` schema:

```json
{
  "assessments": [
    {
      "topic_id": "EXISTING_COMPLETED_LEAF_ID",
      "reviewed_at": "YYYY-MM-DD",
      "recall": 2,
      "technical_reasoning": 1,
      "practical_application": 2,
      "source": "copilot",
      "notes": "Actual observed assessment evidence."
    }
  ]
}
```

This is an illustrative schema example, not a real assessment.

Rules:

- Each assessment must target an eligible **completed leaf** listed in Section 4.
- A newly completed leaf may be assessed only **after** its completion checkbox has been updated and `sync` has run. Put that pending review in a separate `pending_after_sync` JSON block with the same item schema. Do not put it in the primary `assessments` array until the leaf is already `[x]`.
- Scores must be integers from 0 to 2.
- Omit dimensions that were not tested.
- Never fabricate scores.
- Include multiple assessment objects when multiple historical topics were reviewed.
- Never manually rewrite tracker scores or review logs.
- Preserve existing assessment history.
- If no eligible topic was actually scored, emit `"assessments": []` and say that `assess` should be skipped.

### Lesson progress JSON schema

Lesson progress is separate from Master Index completion, retention assessments, and review history. Emit a `lesson_progress` object for the lesson just taught. Completing a sublesson does not set `mark_complete` to true.

```json
{
  "lesson_progress": {
    "module_id": "CURRENT_LEAF_ID",
    "last_lesson_id": "CURRENT_LEAF_ID.SUBLESSON",
    "last_lesson_title": "Title of the lesson actually taught",
    "last_lesson_status": "completed",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "YYYY-MM-DD"
  }
}
```

This is an illustrative schema example, not the learner's current position. Read **Exact Lesson Continuation State** for the stored position. Use the lesson actually taught in this session.

Rules:

- `module_id` must be the current Master Index **leaf**. Parent groupings are not modules.
- `last_lesson_id` is that leaf, or a finer lesson ID under it (for example a further numeric segment). `last_lesson_title` is the title of the lesson that was taught.
- `last_lesson_status` is `completed` or `in_progress`.
- When the next lesson is known from the curriculum structure or from Shemaiah, set `next_lesson_id`, `next_lesson_title`, and `next_lesson_status` (`not_started` or `in_progress`).
- When the next lesson is not known, set `next_lesson_id` to `null`, `next_lesson_title` to `null`, and `next_lesson_status` to `not_determined`.
- Do not invent a lesson ID or title. Do not copy the placeholders above into a real handoff.
- Do not put lesson progress fields inside `assessments` or `completion`.
- `py scripts/curriculum_retention.py lesson` stores this object. It does not tick the Master Index and it does not score retention.

### Required handoff output

Produce all of the following:

**A. Session summary** — what was taught and which historical topics were reviewed.

**B. Current module completion decision** — `complete` or `not complete`, with the leaf topic ID.

**C. Supporting evidence** — observed answers only.

**D. Required Master Index updates** — tick the current **leaf** only when completion was demonstrated. Otherwise explicitly say to leave `[ ]` unchanged. A completed sublesson leaves the parent leaf unchanged.

**E. Completion JSON** — `completion` object with `topic_id`, `mark_complete`, `summary`, and `evidence`. Copilot writes `summary` when the leaf is complete.

**F. Retention assessment JSON** — primary `assessments` payload for already-completed leaves. Optional second block `pending_after_sync` for a newly completed current leaf.

**G. Lesson progress JSON** — `lesson_progress` for the lesson just taught. This does not change completion or retention.

**H. Copy-ready Git agent instructions** — a prompt Shemaiah can paste into Cursor, including the JSON blocks.

### Copy-ready Git agent prompt template

Fill the bracketed parts from this session. Keep the command names exact.
Insert the JSON payloads as fenced `json` blocks in the pasted Cursor prompt.

````
Apply this curriculum session handoff in https://github.com/shemaiahCox/learning-plan.

Read the latest Curriculum-Master-Index.md, CURRICULUM_RETENTION.md, CURRICULUM_REVIEW_LOG.md, CURRICULUM_SESSION_STATE.md, CURRICULUM_LESSON_STATE.json, and COPILOT_LEARNING_CONTEXT.md.

Completion decision:
- Leaf topic: [ID and title]
- Decision: [complete / not complete]
- Evidence: [observed evidence]
- Master Index update: [tick this leaf and use the Copilot summary / leave completion unchanged]

Completion JSON:
[completion payload with topic_id, mark_complete, summary, and evidence]

Lesson progress JSON:
[lesson_progress payload. Use null and not_determined when the next lesson is unknown. Do not invent a lesson ID or title.]

Retention JSON for already-completed leaves:
[primary assessments payload using the assessments schema]

Pending assessment after completion + sync (omit if none):
[pending_after_sync payload using the same item schema]

Then:
1. Validate topic IDs against Master Index leaves.
2. Validate lesson_progress. module_id must be a leaf. A sublesson ID stays under that leaf.
3. Update the Master Index only if completion was demonstrated for that leaf. A completed sublesson leaves the parent `[ ]` unchanged.
4. If ticking a leaf, write the Copilot `completion.summary` into that row. Then reconcile learning position and progress.
5. Save lesson_progress to a file and run: py scripts/curriculum_retention.py lesson --check <file>
6. If the check succeeds, run: py scripts/curriculum_retention.py lesson <file>
7. Run: py scripts/curriculum_retention.py sync
8. If the primary assessments array is non-empty, run: py scripts/curriculum_retention.py assess <file>
9. If a newly completed leaf has pending scores, run assess for that payload only after sync.
10. Run: py scripts/generate_copilot_context.py
11. Validate tracker, review log, lesson state, session state, and regenerated context.
12. Report every file and record that changed.
13. Commit only if I ask to commit or push.

Never mark an incomplete module as complete. Never treat a completed sublesson as completion of the parent leaf. Never invent the next lesson. Never rewrite historical review records. Never edit tracker scores by hand. Never pass lesson_progress to assess.
````

---

## Option B v2: Checkpoint JSON Schema and Validation Rules

The checkpoint importer in `scripts/curriculum_checkpoint.py` is the authoritative schema. Use only the field names below. Dashboard labels such as Outstanding exercises are display text for pause lists. Do not emit `misconceptions_requiring_reinforcement`, `current_concept`. Completed unnumbered activities use optional `activity_completion`.

### A. Supported checkpoint types

- `COMPLETION`, `END_OF_SESSION`, `PAUSE`, `REVIEW`

### B. Required and optional top-level fields

- Required: `checkpoint_type`, `completion`, `assessments`, `lesson_progress`
- Optional: `pause_context`, `pending_after_sync`, `activity_completion`
- Any other top-level field is rejected.

### C. Required and optional nested fields

- `completion` required: `topic_id`, `mark_complete`. Optional: `summary`, `evidence`.
- `assessments` is an array. Each item requires `topic_id` and at least one scored dimension.
- Assessment optional fields: `reviewed_at`, `recall`, `technical_reasoning`, `practical_application`, `source`, `notes`.
- `lesson_progress` fields: `last_lesson_id`, `last_lesson_status`, `last_lesson_title`, `last_session_date`, `module_id`, `next_lesson_id`, `next_lesson_status`, `next_lesson_title`. All of these keys are required.
- `pause_context` required: `assessment_evidence`, `concepts_covered`, `lesson_id`, `lesson_status`, `lesson_title`, `misconceptions`, `module_id`, `next_teaching_action`, `unanswered_exercises`.
- `pause_context` optional: `completed_exercises`, `last_completed_lesson_id`, `last_completed_lesson_title`, `last_session_date`, `module_title`.
- `activity_completion` required fields: `activity_title`, `parent_module_id`, `completion_date`, `completion_status`, `concepts_covered`, `assessment_evidence`.
- `activity_completion` optional fields: `recall`, `technical_reasoning`, `practical_application`, `outstanding_exercises`, `misconceptions`.

### D. Exact supported field names

- Use `unanswered_exercises` in `pause_context`, not Outstanding exercises.
- Use `misconceptions`, not Misconceptions requiring reinforcement.
- Use `assessment_evidence` for observed answers already collected.
- Use `concepts_covered`, `completed_exercises`, and `next_teaching_action`.
- Use `activity_completion` for a completed unnumbered activity. Do not put that record in `pause_context`.

### E. Allowed values and data types

- `checkpoint_type` is one of the four supported strings.
- `mark_complete` is a boolean. `summary` is a single sentence when true, otherwise null.
- Assessment scores are integers 0-2. Omit an untested dimension.
- Lesson IDs are hierarchical strings. Titles are non-empty single-line strings.
- Dates are `YYYY-MM-DD`. Pause lists are arrays of non-empty single-line strings.
- `last_lesson_status` is `completed` or `in_progress`.
- When `next_lesson_id` is null, `next_lesson_title` is null and `next_lesson_status` is `not_determined`.

### F. Conditional validation rules

- `PAUSE` requires `pause_context` and must keep `mark_complete` false.
- `REVIEW` must keep `mark_complete` false and must include at least one assessment.
- `END_OF_SESSION` requires `pause_context` when `last_lesson_status` is `in_progress`.
- `COMPLETION` may omit `pause_context`. A completed numbered subtopic does not tick the parent leaf.
- `activity_completion` is allowed only on `COMPLETION`. `parent_module_id` must match `lesson_progress.module_id`.
- `activity_completion.activity_title` must not be an official lesson ID.
- `pending_after_sync` is allowed only with a justified leaf completion.

### G. Unnumbered learning activities

- `pause_context.lesson_id` may be null only on `PAUSE` or `END_OF_SESSION`.
- When `lesson_id` is null, `lesson_status` must be `in_progress` and `lesson_title` is the activity title.
- Null `lesson_id` also requires `next_lesson_id` null and `next_lesson_status` `not_determined`.
- A completed unnumbered activity uses `COMPLETION` without `pause_context`. Do not invent an official ID.
- Include `activity_completion` when completing an unnumbered activity so the title and evidence can be stored.
- If `activity_completion` is omitted, the importer may recover the title from an active unnumbered pause. It must not infer a title from the parent module ID alone.

### H. Preserving existing lesson progress

- Keep `lesson_progress.last_lesson_id` as the last official numbered lesson or leaf.
- An unnumbered activity does not replace `last_lesson_id`.
- Leave `next_lesson_id` null until an official next lesson is verified and selected.

### I. Clearing completed pause states

- A `COMPLETION` checkpoint with `last_lesson_status` `completed` and no `pause_context` clears the active pause.
- Completed unnumbered activity evidence is written to `CURRICULUM_ACTIVITY_HISTORY.json` before the pause is cleared.
- If activity-history persistence fails, the active pause is left unchanged.
- `REVIEW` leaves the existing pause record unchanged.
- `PAUSE` and unfinished `END_OF_SESSION` keep the pause active.

### J. Recording assessments

- Score only completed Master Index leaves listed in this document.
- Put a newly completed leaf review in `pending_after_sync` until the leaf is `[x]` and `sync` has run.
- Duplicate assessments already in the review log are skipped.

### K. Incomplete or partial assessments

- One or two scored dimensions are allowed. The review is stored as `incomplete`.
- Do not invent a total from a subset of dimensions.
- Use `"assessments": []` when nothing eligible was scored, except on `REVIEW`.

### L. Preventing fabricated lesson IDs

- `module_id` and `completion.topic_id` must be a Master Index leaf.
- A sublesson ID must stay under the current module. Parent groupings are rejected.
- If the next official lesson is unknown, keep null and `not_determined`. Do not invent an ID or title.
- If the schema cannot represent a learning state, report the limitation instead of emitting invalid JSON.

### Checkpoint-specific rules

- `COMPLETION`: use after assessed completion of a numbered subtopic, unnumbered activity, or whole leaf. Keep `mark_complete` false unless the whole leaf was demonstrated. Preserve the last numbered lesson. Omit `pause_context` for a completed unnumbered activity and include `activity_completion` so the importer can store the activity and then clear the pause.
- `PAUSE`: use for Pause or Stop. Preserve unanswered exercises, misconceptions, assessment evidence, and the exact next teaching action with the importer field names.
- `REVIEW`: record only tested dimensions. Do not change completion ticks or historical review records.
- `END_OF_SESSION`: preserve the final position and outstanding work. Do not mark unfinished work complete.

### Illustrative examples

These examples use current curriculum IDs and illustrative evidence. They are schema samples, not a handoff, and must not be imported into real curriculum progress.

#### REVIEW

```json
{
  "checkpoint_type": "REVIEW",
  "completion": {
    "topic_id": "1.6.3",
    "mark_complete": false,
    "summary": null,
    "evidence": "Illustrative observed evidence. Do not import this example."
  },
  "assessments": [
    {
      "topic_id": "1.1",
      "reviewed_at": "2026-12-28",
      "recall": 2,
      "technical_reasoning": 1,
      "practical_application": 2,
      "source": "copilot",
      "notes": "Illustrative review. Do not import this example."
    }
  ],
  "lesson_progress": {
    "module_id": "1.6.3",
    "last_lesson_id": "1.6.3.11",
    "last_lesson_title": "Method overriding and super",
    "last_lesson_status": "completed",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-28"
  }
}
```

#### COMPLETION

```json
{
  "checkpoint_type": "COMPLETION",
  "completion": {
    "topic_id": "1.6.3",
    "mark_complete": false,
    "summary": null,
    "evidence": "Illustrative observed evidence. Do not import this example."
  },
  "assessments": [],
  "lesson_progress": {
    "module_id": "1.6.3",
    "last_lesson_id": "1.6.3.11",
    "last_lesson_title": "Method overriding and super",
    "last_lesson_status": "completed",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-28"
  },
  "activity_completion": {
    "activity_title": "Illustrative unnumbered activity",
    "parent_module_id": "1.6.3",
    "completion_date": "2026-12-28",
    "completion_status": "completed",
    "concepts_covered": [
      "Illustrative concept demonstrated"
    ],
    "assessment_evidence": [
      "Illustrative observed answer. Do not import this example."
    ],
    "recall": 2,
    "technical_reasoning": 2,
    "practical_application": 2,
    "outstanding_exercises": [],
    "misconceptions": []
  }
}
```

#### PAUSE with a numbered lesson

```json
{
  "checkpoint_type": "PAUSE",
  "completion": {
    "topic_id": "1.6.3",
    "mark_complete": false,
    "summary": null,
    "evidence": "Illustrative observed evidence. Do not import this example."
  },
  "assessments": [],
  "lesson_progress": {
    "module_id": "1.6.3",
    "last_lesson_id": "1.6.3.11",
    "last_lesson_title": "Method overriding and super",
    "last_lesson_status": "in_progress",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-28"
  },
  "pause_context": {
    "module_id": "1.6.3",
    "lesson_id": "1.6.3.11",
    "lesson_title": "Method overriding and super",
    "lesson_status": "in_progress",
    "concepts_covered": [
      "Illustrative concept actually taught"
    ],
    "completed_exercises": [
      "Illustrative completed exercise"
    ],
    "unanswered_exercises": [
      "Illustrative unanswered exercise"
    ],
    "misconceptions": [
      "Illustrative misconception still needing reinforcement"
    ],
    "next_teaching_action": "Resume the unfinished illustrative exercise.",
    "assessment_evidence": [
      "Illustrative observed answer"
    ],
    "last_session_date": "2026-12-28"
  }
}
```

#### PAUSE with an unnumbered activity

```json
{
  "checkpoint_type": "PAUSE",
  "completion": {
    "topic_id": "1.6.3",
    "mark_complete": false,
    "summary": null,
    "evidence": "Illustrative observed evidence. Do not import this example."
  },
  "assessments": [],
  "lesson_progress": {
    "module_id": "1.6.3",
    "last_lesson_id": "1.6.3.11",
    "last_lesson_title": "Method overriding and super",
    "last_lesson_status": "completed",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-28"
  },
  "pause_context": {
    "module_id": "1.6.3",
    "lesson_id": null,
    "lesson_title": "Illustrative unnumbered activity",
    "lesson_status": "in_progress",
    "concepts_covered": [
      "Illustrative concept actually taught"
    ],
    "completed_exercises": [
      "Illustrative completed exercise"
    ],
    "unanswered_exercises": [
      "Illustrative unanswered exercise"
    ],
    "misconceptions": [
      "Illustrative misconception still needing reinforcement"
    ],
    "next_teaching_action": "Resume the illustrative unnumbered activity. Do not invent a lesson ID.",
    "assessment_evidence": [
      "Illustrative observed answer"
    ],
    "last_session_date": "2026-12-28"
  }
}
```

#### END_OF_SESSION

```json
{
  "checkpoint_type": "END_OF_SESSION",
  "completion": {
    "topic_id": "1.6.3",
    "mark_complete": false,
    "summary": null,
    "evidence": "Illustrative observed evidence. Do not import this example."
  },
  "assessments": [],
  "lesson_progress": {
    "module_id": "1.6.3",
    "last_lesson_id": "1.6.3.11",
    "last_lesson_title": "Method overriding and super",
    "last_lesson_status": "in_progress",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-28"
  },
  "pause_context": {
    "module_id": "1.6.3",
    "lesson_id": "1.6.3.11",
    "lesson_title": "Method overriding and super",
    "lesson_status": "in_progress",
    "concepts_covered": [
      "Illustrative concept actually taught"
    ],
    "completed_exercises": [
      "Illustrative completed exercise"
    ],
    "unanswered_exercises": [
      "Illustrative unanswered exercise"
    ],
    "misconceptions": [
      "Illustrative misconception still needing reinforcement"
    ],
    "next_teaching_action": "Resume the unfinished illustrative exercise.",
    "assessment_evidence": [
      "Illustrative observed answer"
    ],
    "last_session_date": "2026-12-28"
  }
}
```

### Full importer notes

- Extra keys are rejected at every object level.
- `PAUSE` and `REVIEW` cannot set `mark_complete` true.
- A leaf cannot be marked complete while `last_lesson_status` is `in_progress`.
- `completion.topic_id` must match `lesson_progress.module_id` when marking a leaf complete.
- `pause_context.module_id` must match `lesson_progress.module_id`.
- When a numbered pause `lesson_id` equals `last_lesson_id`, the two status fields must match.
- Optional `pause_context.last_session_date` must match `lesson_progress.last_session_date` when both are present.
- Cursor validates with `checkpoint --check` before import. Invalid JSON is not applied.

---

## Section 6: Git agent execution rules

When Cursor receives a handoff:

1. Read the latest authoritative repository files, including `CURRICULUM_LESSON_STATE.json`, `CURRICULUM_PAUSE_STATE.json`, and `CURRICULUM_ACTIVITY_HISTORY.json`.
2. Save the consolidated checkpoint JSON to a file.
3. Run `py scripts/curriculum_retention.py checkpoint --check <file>`. If validation fails, stop.
4. Run `py scripts/curriculum_retention.py checkpoint <file>`.
5. Confirm `py scripts/generate_copilot_context.py --check` succeeds.
6. Report all changes, including pause context and any skipped duplicate assessments.
7. Commit only after successful validation, and only when the learner asked to commit or push.

Use the actual command-line interface supported by `scripts/curriculum_retention.py`:

```bash
py scripts/curriculum_retention.py checkpoint --check path/to/checkpoint.json
py scripts/curriculum_retention.py checkpoint path/to/checkpoint.json
py scripts/curriculum_retention.py sync
py scripts/curriculum_retention.py session
py scripts/curriculum_retention.py assess path/to/assessment.json
py scripts/curriculum_retention.py lesson path/to/lesson_progress.json
py scripts/generate_copilot_context.py
```

Do not guess command arguments. `checkpoint`, `assess`, and `lesson` read a JSON file path, or stdin if no file is given. `checkpoint --check` validates and does not write. Do not pass `checkpoint_type` or `pause_context` to `lesson` or `assess`.

If a validation fails, stop and report the problem. Do not apply a partial silent update.

The checkpoint importer updates the Master Index only when `completion.mark_complete` is true for the current leaf. A completed sublesson does not tick the parent leaf. Duplicate assessments are skipped.
