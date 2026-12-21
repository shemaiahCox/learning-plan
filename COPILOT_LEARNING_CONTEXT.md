# Copilot learning context

> **Auto-generated.** Do not edit by hand. Regenerate with `py scripts/generate_copilot_context.py`.
> This file is a paste-ready snapshot for Microsoft 365 Copilot. Authoritative sources remain the Master Index, retention tracker, and review log.

**Generated at:** 2026-12-21 18:36:27 UTC  
**Source fingerprint:** `805f351437387e36b5112de387a771e25bdf77737128db72af3b90ae7f33dde4`  
**Retention protocol version:** Option B v2

### Source files

| File | Role |
| --- | --- |
| `Curriculum-Master-Index.md` | Completion, hierarchy, learning position |
| `CURRICULUM_RETENTION.md` | Current scores and review dates |
| `CURRICULUM_REVIEW_LOG.md` | Append-only assessment history |
| `CURRICULUM_SESSION_STATE.md` | Generated session snapshot and timestamp |
| `CURRICULUM_TUTOR_PROTOCOL.md` | Option B teaching workflow |

---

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
- **Retention tracker** (`CURRICULUM_RETENTION.md`) is authoritative for current mastery and review dates.
- **Review log** (`CURRICULUM_REVIEW_LOG.md`) is append-only assessment history.
- This generated file is **not** authoritative. If it conflicts with those sources, say so and follow the sources.
- Never use README roadmap phase checkboxes as curriculum completion state.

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

### Start of session

When Shemaiah says `Continue Module [ID]`, or otherwise names a module to continue:

1. Use this supplied learning context. Follow the Option B protocol.
2. Confirm the requested module ID and title from Section 2 or Section 3.
3. Offer the skippable refresher.
4. Ask the historical review questions first.
5. Then teach the requested module.

If this paste is incomplete, say what is missing. Do not invent a substitute curriculum.

---

## Section 2: Current learning position

Derived from `Curriculum-Master-Index.md`.

| Field | Value |
| --- | --- |
| **Current module ID** | `1.6.3` |
| **Current module title** | Classes |
| **Current module completion** | not complete |
| **Last completed module** | `1.6.2` Constructors |
| **Next recommended module** | `1.6.3` Classes |
| **Progress** | 10 leaf topics completed |

### Relevant prerequisites

- Last completed module: `1.6.2` Constructors
- Previous leaf in Master Index order: `1.6.2` Constructors
- Parent grouping: `1.6` is a grouping ID, not an assessable leaf.
- The Master Index does not list a separate prerequisite graph; use file order and the last completed module.

---

## Section 3: Curriculum Master Index

Complete hierarchy copied from `Curriculum-Master-Index.md`. Numbering and completion status are unchanged.
Only rows with a topic ID are leaves. `Phase complete` is not a leaf. Grouping IDs such as `1.5` or `1.6` are not table rows and are not assessable.

**Progress:** 10 topics completed

**Learning position:** current `1.6.3` Classes; next `1.6.3` Classes; last completed `1.6.2` Constructors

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
| [ ] | `1.6.3` | Classes | `1.6` | yes | — |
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

**As of session-state date:** 2026-12-21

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

### Latest assessment scores

| Topic ID | Topic | Mastery | Last review | Next review | Consecutive strong | Recall | Technical reasoning | Practical application | Total |
| :--- | --- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `1.1` | Execution Contexts | not_assessed | — | — | 0 | — | — | — | — |
| `1.2` | Scope & Lexical Scope | not_assessed | — | — | 0 | — | — | — | — |
| `1.3` | Closures | not_assessed | — | — | 0 | — | — | — | — |
| `1.4` | Objects & References | not_assessed | — | — | 0 | — | — | — | — |
| `1.5.1` | Call Stack | not_assessed | — | — | 0 | — | — | — | — |
| `1.5.2` | Event Loop | not_assessed | — | — | 0 | — | — | — | — |
| `1.5.3` | Microtasks vs Macrotasks | not_assessed | — | — | 0 | — | — | — | — |
| `1.5.4` | `this` Keyword | not_assessed | — | — | 0 | — | — | — | — |
| `1.6.1` | Prototype Chain | not_assessed | — | — | 0 | — | — | — | — |
| `1.6.2` | Constructors | not_assessed | — | — | 0 | — | — | — | — |

### Weak areas

_None recorded._

### Overdue review topics

_None._

### Due for review

- `1.1` Execution Contexts — `not_assessed` — next review —
- `1.2` Scope & Lexical Scope — `not_assessed` — next review —
- `1.3` Closures — `not_assessed` — next review —
- `1.4` Objects & References — `not_assessed` — next review —
- `1.5.1` Call Stack — `not_assessed` — next review —
- `1.5.2` Event Loop — `not_assessed` — next review —
- `1.5.3` Microtasks vs Macrotasks — `not_assessed` — next review —
- `1.5.4` `this` Keyword — `not_assessed` — next review —
- `1.6.1` Prototype Chain — `not_assessed` — next review —
- `1.6.2` Constructors — `not_assessed` — next review —

### Upcoming review dates

_None scheduled after the session-state date._

### Not yet assessed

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

### Recent assessment history

_No reviews recorded yet._

### Not eligible for retention assess yet

Incomplete leaves cannot be scored by `assess` until they are ticked and `sync` has run:

- `1.6.3` Classes
- `1.6.4` Inheritance
- `2.1` Big O Notation
- `2.2` Arrays
- … 100 further incomplete leaves remain in Section 3.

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

### Required handoff output

Produce all of the following:

**A. Session summary** — what was taught and which historical topics were reviewed.

**B. Current module completion decision** — `complete` or `not complete`, with the leaf topic ID.

**C. Supporting evidence** — observed answers only.

**D. Required Master Index updates** — tick the current **leaf** only when completion was demonstrated. Otherwise explicitly say to leave `[ ]` unchanged.

**E. Completion JSON** — `completion` object with `topic_id`, `mark_complete`, `summary`, and `evidence`. Copilot writes `summary` when the leaf is complete.

**F. Retention assessment JSON** — primary `assessments` payload for already-completed leaves. Optional second block `pending_after_sync` for a newly completed current leaf.

**G. Copy-ready Git agent instructions** — a prompt Shemaiah can paste into Cursor, including both JSON blocks.

### Copy-ready Git agent prompt template

Fill the bracketed parts from this session. Keep the command names exact.
Insert the JSON payloads as fenced `json` blocks in the pasted Cursor prompt.

````
Apply this curriculum session handoff in https://github.com/shemaiahCox/learning-plan.

Read the latest Curriculum-Master-Index.md, CURRICULUM_RETENTION.md, CURRICULUM_REVIEW_LOG.md, CURRICULUM_SESSION_STATE.md, and COPILOT_LEARNING_CONTEXT.md.

Completion decision:
- Leaf topic: [ID and title]
- Decision: [complete / not complete]
- Evidence: [observed evidence]
- Master Index update: [tick this leaf and use the Copilot summary / leave completion unchanged]

Completion JSON:
[completion payload with topic_id, mark_complete, summary, and evidence]

Retention JSON for already-completed leaves:
[primary assessments payload using the assessments schema]

Pending assessment after completion + sync (omit if none):
[pending_after_sync payload using the same item schema]

Then:
1. Validate topic IDs against Master Index leaves.
2. Update the Master Index only if completion was demonstrated for a leaf.
3. If ticking a leaf, write the Copilot `completion.summary` into that row. Then reconcile learning position and progress.
4. Run: py scripts/curriculum_retention.py sync
5. If the primary assessments array is non-empty, run: py scripts/curriculum_retention.py assess <file>
6. If a newly completed leaf has pending scores, run assess for that payload only after sync.
7. Run: py scripts/generate_copilot_context.py
8. Validate tracker, review log, session state, and regenerated context.
9. Report every file and record that changed.
10. Commit only if I ask to commit or push.

Never mark an incomplete module as complete. Never rewrite historical review records. Never edit tracker scores by hand.
````

---

## Section 6: Git agent execution rules

When Cursor receives a handoff:

1. Read the latest authoritative repository files.
2. Validate the requested topic IDs against Master Index **leaves**.
3. Validate the completion decision and evidence.
4. Confirm that any completion target is a leaf, not a parent grouping or `Phase complete` row.
5. Update the Master Index only where justified by demonstrated understanding.
6. When ticking a leaf, use Copilot's `completion.summary` as the Master Index reminder. Cursor writes a fallback summary only if that field is missing.
7. Preserve existing completion states and hierarchy. Do not renumber modules.
8. Run `py scripts/curriculum_retention.py sync`.
9. Run `py scripts/curriculum_retention.py assess` using the supplied JSON when the `assessments` array is non-empty. On Linux/macOS use `python3` instead of `py`.
10. Validate the generated tracker, review log, and session state.
11. Run `py scripts/generate_copilot_context.py` (also happens automatically after `sync`, `assess`, and `session`).
12. Report all changes.
13. Commit only after successful validation, and only when the learner asked to commit or push.

Use the actual command-line interface supported by `scripts/curriculum_retention.py`:

```bash
py scripts/curriculum_retention.py sync
py scripts/curriculum_retention.py session
py scripts/curriculum_retention.py assess path/to/assessment.json
py scripts/generate_copilot_context.py
```

Do not guess command arguments. `assess` reads a JSON file path, or stdin if no file is given.

If a validation fails, stop and report the problem. Do not apply a partial silent update.

Retention `assess` accepts only completed leaves. Order is: Master Index tick (if justified) → `sync` → `assess`.
