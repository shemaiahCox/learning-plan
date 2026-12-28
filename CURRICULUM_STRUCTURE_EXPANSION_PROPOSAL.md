# Curriculum structure expansion proposal

**Status:** Review-first planning document. Not authoritative.
**Date:** 2026-12-28
**Scope:** Phases 1–13 only. Implementation waits for explicit approval.

This document does not change Master Index ticks, lesson state, pause state,
activity history, retention scores, or review-log history.
GitHub remains the source of truth.

A previous untracked planning file, `CURRICULUM_SUBTOPIC_EXPANSION_PROPOSAL.md`,
already exists. This proposal re-audits the live repository and replaces that
stale snapshot for the current decision. The older file is left unchanged.

---

## 1. Existing curriculum structure summary

Authoritative sources verified in this repository:

| File | Role |
| --- | --- |
| `Curriculum-Master-Index.md` | Hierarchy, ticks, summaries, learning position |
| `CURRICULUM_LESSON_STATE.json` | Exact lesson continuation |
| `CURRICULUM_PAUSE_STATE.json` | Pause and resume context |
| `CURRICULUM_ACTIVITY_HISTORY.json` | Unnumbered activity history |
| `CURRICULUM_RETENTION.md` | Leaf retention tracker |
| `CURRICULUM_REVIEW_LOG.md` | Append-only assessment history |
| `scripts/curriculum_checkpoint.py` | Checkpoint import |
| `scripts/curriculum_retention.py` | sync, assess, lesson, checkpoint, session |
| `scripts/curriculum_hierarchy.py` | Leaf and official subtopic parsing |
| `scripts/curriculum_prerequisites.py` | REQUIRED / RECOMMENDED / PREVIEW validation |
| `scripts/curriculum_prerequisite_spec.json` | Live prerequisite specification |
| `scripts/generate_copilot_context.py` | Copilot context generation |
| `CURRICULUM_TUTOR_PROTOCOL.md` | Option B v2 teaching workflow |

No `CURRICULUM_COVERAGE_REPORT.md` exists. Coverage reporting would be new.

Current live structure:

- Assessable Master Index leaves: **114**
- Completed leaves: **11** (`1.1`–`1.6.3`)
- Official numbered subtopics: **6**, all under `1.6.3`
- Leaves with complete official subtopic coverage: **1** (`1.6.3`)
- Leaves with partial official subtopic coverage: **0**
- Leaves without official subtopics: **113**
- Reserved unused historical IDs: `1.6.3.1`–`1.6.3.5`
- Documentation-only reference IDs already listed in the live spec: **25**
- Live prerequisite validation errors: **none**

The Master Index currently stores titles, ticks, and short summaries.
It does not store learning objectives, practical exercises, or assessment criteria.
Those teaching details exist only in the earlier untracked planning file.

## 2. Current coverage baseline

Coverage measures curriculum structure, not learner completion.
An incomplete lesson is not a structural error.

Proposed status rules, applied to the live repository:

- **FULLY STRUCTURED:** official or approved reference subtopics exist; every item has a title, learning objective, practical exercise, and assessment criteria; prerequisites are valid.
- **PARTIALLY STRUCTURED:** at least one required structural element is present, but the leaf is not fully structured.
- **MISSING STRUCTURE:** no official subtopics and no structure metadata.

| Measure | Live value |
| --- | ---: |
| Total assessable leaves | 114 |
| Fully structured leaves | 0 |
| Partially structured leaves | 1 |
| Leaves missing structure | 113 |
| Total official subtopics | 6 |
| Missing learning objectives | 114 leaves |
| Missing practical exercises | 114 leaves |
| Missing assessment criteria | 114 leaves |
| Invalid prerequisite references | 0 |
| Duplicate official IDs | 0 |
| Coverage percentage | 0.00% |

`1.6.3` is the only partially structured leaf because it has six official titled
subtopics and a live prerequisite spec. It still lacks an authoritative objectives,
exercises, and criteria catalog.

## 2a. Current per-leaf audit

Live status is learner progress. Coverage status is curriculum structure.

| Leaf ID | Title | Live status | Official subtopics | Current coverage |
| --- | --- | --- | ---: | --- |
| `1.1` | Execution Contexts | complete | 0 | MISSING STRUCTURE |
| `1.2` | Scope & Lexical Scope | complete | 0 | MISSING STRUCTURE |
| `1.3` | Closures | complete | 0 | MISSING STRUCTURE |
| `1.4` | Objects & References | complete | 0 | MISSING STRUCTURE |
| `1.5.1` | Call Stack | complete | 0 | MISSING STRUCTURE |
| `1.5.2` | Event Loop | complete | 0 | MISSING STRUCTURE |
| `1.5.3` | Microtasks vs Macrotasks | complete | 0 | MISSING STRUCTURE |
| `1.5.4` | `this` Keyword | complete | 0 | MISSING STRUCTURE |
| `1.6.1` | Prototype Chain | complete | 0 | MISSING STRUCTURE |
| `1.6.2` | Constructors | complete | 0 | MISSING STRUCTURE |
| `1.6.3` | Classes | complete | 6 | PARTIALLY STRUCTURED |
| `1.6.4` | Inheritance | incomplete | 0 | MISSING STRUCTURE |
| `2.1` | Big O Notation | incomplete | 0 | MISSING STRUCTURE |
| `2.2` | Arrays | incomplete | 0 | MISSING STRUCTURE |
| `2.3` | Hash Tables | incomplete | 0 | MISSING STRUCTURE |
| `2.4` | Stacks & Queues | incomplete | 0 | MISSING STRUCTURE |
| `2.5` | Linked Lists | incomplete | 0 | MISSING STRUCTURE |
| `2.6` | Trees | incomplete | 0 | MISSING STRUCTURE |
| `2.7` | Graphs | incomplete | 0 | MISSING STRUCTURE |
| `2.8` | Sorting Algorithms | incomplete | 0 | MISSING STRUCTURE |
| `2.9` | Searching Algorithms | incomplete | 0 | MISSING STRUCTURE |
| `3.1` | Data Composition | incomplete | 0 | MISSING STRUCTURE |
| `3.2` | SQL Fundamentals | incomplete | 0 | MISSING STRUCTURE |
| `3.3` | SELECT Statements | incomplete | 0 | MISSING STRUCTURE |
| `3.4` | Filtering & Sorting | incomplete | 0 | MISSING STRUCTURE |
| `3.5` | Joins | incomplete | 0 | MISSING STRUCTURE |
| `3.6` | Aggregations | incomplete | 0 | MISSING STRUCTURE |
| `3.7` | Subqueries | incomplete | 0 | MISSING STRUCTURE |
| `3.8` | Indexes | incomplete | 0 | MISSING STRUCTURE |
| `3.9` | Transactions | incomplete | 0 | MISSING STRUCTURE |
| `3.10` | Isolation Levels | incomplete | 0 | MISSING STRUCTURE |
| `3.11` | Query Optimisation | incomplete | 0 | MISSING STRUCTURE |
| `3.12` | Database Design | incomplete | 0 | MISSING STRUCTURE |
| `3.13` | Data Quality | incomplete | 0 | MISSING STRUCTURE |
| `3.14` | Concurrency & Locking | incomplete | 0 | MISSING STRUCTURE |
| `3.15` | Data at Scale | incomplete | 0 | MISSING STRUCTURE |
| `4.1` | PHP Runtime | incomplete | 0 | MISSING STRUCTURE |
| `4.2` | Variables & Scope | incomplete | 0 | MISSING STRUCTURE |
| `4.3` | Functions & Closures | incomplete | 0 | MISSING STRUCTURE |
| `4.4` | OOP Fundamentals | incomplete | 0 | MISSING STRUCTURE |
| `4.5` | Inheritance & Interfaces | incomplete | 0 | MISSING STRUCTURE |
| `4.6` | Composer | incomplete | 0 | MISSING STRUCTURE |
| `4.7` | Dependency Injection | incomplete | 0 | MISSING STRUCTURE |
| `4.8` | Design Patterns | incomplete | 0 | MISSING STRUCTURE |
| `4.9` | WordPress Internals | incomplete | 0 | MISSING STRUCTURE |
| `4.10` | Laravel Concepts | incomplete | 0 | MISSING STRUCTURE |
| `4.11` | Security & Performance | incomplete | 0 | MISSING STRUCTURE |
| `5.1` | Python Runtime | incomplete | 0 | MISSING STRUCTURE |
| `5.2` | Variables & Memory | incomplete | 0 | MISSING STRUCTURE |
| `5.3` | Functions & Closures | incomplete | 0 | MISSING STRUCTURE |
| `5.4` | OOP Fundamentals | incomplete | 0 | MISSING STRUCTURE |
| `5.5` | Packages & Virtual Environments | incomplete | 0 | MISSING STRUCTURE |
| `5.6` | AsyncIO | incomplete | 0 | MISSING STRUCTURE |
| `5.7` | Testing | incomplete | 0 | MISSING STRUCTURE |
| `5.8` | FastAPI | incomplete | 0 | MISSING STRUCTURE |
| `5.9` | Production Python | incomplete | 0 | MISSING STRUCTURE |
| `6.1` | HTTP Fundamentals | incomplete | 0 | MISSING STRUCTURE |
| `6.2` | REST APIs | incomplete | 0 | MISSING STRUCTURE |
| `6.3` | Authentication | incomplete | 0 | MISSING STRUCTURE |
| `6.4` | Authorization | incomplete | 0 | MISSING STRUCTURE |
| `6.5` | Sessions & Cookies | incomplete | 0 | MISSING STRUCTURE |
| `6.6` | JWT | incomplete | 0 | MISSING STRUCTURE |
| `6.7` | OAuth | incomplete | 0 | MISSING STRUCTURE |
| `6.8` | Caching | incomplete | 0 | MISSING STRUCTURE |
| `6.9` | Message Queues | incomplete | 0 | MISSING STRUCTURE |
| `6.10` | Event-Driven Architecture | incomplete | 0 | MISSING STRUCTURE |
| `7.1` | Scalability | incomplete | 0 | MISSING STRUCTURE |
| `7.2` | Load Balancing | incomplete | 0 | MISSING STRUCTURE |
| `7.3` | Distributed Systems | incomplete | 0 | MISSING STRUCTURE |
| `7.4` | CAP Theorem | incomplete | 0 | MISSING STRUCTURE |
| `7.5` | Reliability Patterns | incomplete | 0 | MISSING STRUCTURE |
| `7.6` | Service Boundaries | incomplete | 0 | MISSING STRUCTURE |
| `7.7` | High-Level Architecture Design | incomplete | 0 | MISSING STRUCTURE |
| `8.1` | Docker | incomplete | 0 | MISSING STRUCTURE |
| `8.2` | Containers | incomplete | 0 | MISSING STRUCTURE |
| `8.3` | Azure Fundamentals | incomplete | 0 | MISSING STRUCTURE |
| `8.4` | Azure Identity | incomplete | 0 | MISSING STRUCTURE |
| `8.5` | Azure Functions | incomplete | 0 | MISSING STRUCTURE |
| `8.6` | Azure Container Apps | incomplete | 0 | MISSING STRUCTURE |
| `8.7` | Azure AI Search | incomplete | 0 | MISSING STRUCTURE |
| `8.8` | Infrastructure as Code | incomplete | 0 | MISSING STRUCTURE |
| `9.1` | LLM Fundamentals | incomplete | 0 | MISSING STRUCTURE |
| `9.2` | Prompt Engineering | incomplete | 0 | MISSING STRUCTURE |
| `9.3` | Document Preparation | incomplete | 0 | MISSING STRUCTURE |
| `9.4` | Embeddings | incomplete | 0 | MISSING STRUCTURE |
| `9.5` | Vector Search | incomplete | 0 | MISSING STRUCTURE |
| `9.6` | RAG | incomplete | 0 | MISSING STRUCTURE |
| `9.7` | Agent Design | incomplete | 0 | MISSING STRUCTURE |
| `9.8` | Evaluation | incomplete | 0 | MISSING STRUCTURE |
| `9.9` | AI Safety | incomplete | 0 | MISSING STRUCTURE |
| `9.10` | MCP | incomplete | 0 | MISSING STRUCTURE |
| `10.1` | Git Internals | incomplete | 0 | MISSING STRUCTURE |
| `10.2` | Testing Strategies | incomplete | 0 | MISSING STRUCTURE |
| `10.3` | CI/CD | incomplete | 0 | MISSING STRUCTURE |
| `10.4` | Observability | incomplete | 0 | MISSING STRUCTURE |
| `10.5` | Monitoring & Incident Response | incomplete | 0 | MISSING STRUCTURE |
| `11.1` | Data Literacy Fundamentals | incomplete | 0 | MISSING STRUCTURE |
| `11.2` | Types of Data | incomplete | 0 | MISSING STRUCTURE |
| `11.3` | Data Sources & Collection | incomplete | 0 | MISSING STRUCTURE |
| `11.4` | Data Structures & Formats | incomplete | 0 | MISSING STRUCTURE |
| `11.5` | Data Quality & Validation | incomplete | 0 | MISSING STRUCTURE |
| `11.6` | Data Cleaning & Preparation | incomplete | 0 | MISSING STRUCTURE |
| `11.7` | Descriptive Statistics | incomplete | 0 | MISSING STRUCTURE |
| `11.8` | Probability Fundamentals | incomplete | 0 | MISSING STRUCTURE |
| `11.9` | Statistical Reasoning | incomplete | 0 | MISSING STRUCTURE |
| `11.10` | Data Exploration & Analysis | incomplete | 0 | MISSING STRUCTURE |
| `11.11` | Data Visualisation | incomplete | 0 | MISSING STRUCTURE |
| `11.12` | Metrics, KPIs & Measurement | incomplete | 0 | MISSING STRUCTURE |
| `11.13` | Correlation vs Causation | incomplete | 0 | MISSING STRUCTURE |
| `11.14` | Bias & Misleading Data | incomplete | 0 | MISSING STRUCTURE |
| `11.15` | Data Interpretation & Decision-Making | incomplete | 0 | MISSING STRUCTURE |
| `11.16` | Data Storytelling & Communication | incomplete | 0 | MISSING STRUCTURE |
| `11.17` | Data Governance & Privacy | incomplete | 0 | MISSING STRUCTURE |
| `11.18` | Data Literacy for AI Systems | incomplete | 0 | MISSING STRUCTURE |

## 3. Current learning position

The task snapshot mentioned `1.6.3.8`. The live repository is newer.

| Record | Live value |
| --- | --- |
| Master Index current / next leaf | `1.6.4` Inheritance |
| Last completed leaf | `1.6.3` Classes |
| Progress | 11 leaf topics completed |
| Lesson state module | `1.6.3` Classes |
| Last official lesson | `1.6.3.11` Method overriding and super (completed) |
| Next official lesson | null / `not_determined` |
| Pause | not paused |
| Retention tracker topics | 11; `1.6.3` is `not_assessed` |
| Review-log assessments | 14 |
| Unnumbered activities | 3 |

Implementation must preserve this live position.
Do not invent `1.6.4` subtopic IDs in lesson state before those IDs are approved and recorded.

## 4. Design principles

- Keep the existing 114-leaf hierarchy.
- Keep Master Index leaves as completion and retention units.
- Keep official subtopics independently completable.
- A completed subtopic does not complete its parent leaf.
- Do not add incomplete official children under already completed leaves.
- Keep completed-leaf teaching maps as documentation-only reference syllabus.
- Do not reuse or populate reserved IDs `1.6.3.1`–`1.6.3.5`.
- Do not renumber `1.6.3.6`–`1.6.3.11`.
- Prefer 2–4 subtopics per leaf unless the leaf is genuinely narrow.
- Keep Option B v2 checkpoint schemas unchanged.
- Do not add new Master Index leaves in this expansion unless separately approved.

## 5. Proposed coverage after approval

If this proposal is approved and implemented:

- Existing leaves reviewed: **114**
- `1.6.3` remains officially structured; metadata would be added without changing ticks
- Completed leaves `1.1`–`1.6.2` would receive **25** reference-syllabus items
- Incomplete leaves would receive **281** proposed official subtopics
- Proposed new leaves `1.7`, `6.11`, `6.12`, `8.9`, and `10.6` stay deferred
- Target coverage after implementation: **114 / 114 fully structured**, **100.00%**

Those after-expansion figures are targets, not current repository facts.

## 6. Overlap and progression

| Overlap | Distinct outcome |
| --- | --- |
| `1.6.3` Classes and `1.6.4` Inheritance | `1.6.3` teaches class syntax, fields, accessors, statics, `extends`, override, and `super`. `1.6.4` teaches when to inherit, composition, substitutability, and polymorphism. Do not reteach completed Classes lessons in full. |
| `1.6.2` Constructors and `1.6.3.7` | Constructors remain the `new` and prototype leaf. Classes apply that model in class syntax. |
| `1.6.1` Prototype Chain and class method lookup | Prototype lookup stays in `1.6.1`. Classes recall it. |
| `1.5.2` Event Loop and `1.5.3` Microtasks | Event loop first; microtask drain second. |
| JS / PHP / Python OOP | Phase 1 teaches mechanism. `4.4`, `4.5`, and `5.4` teach language application. |
| SQL and Phase 11 data literacy | Phase 3 queries data. Phase 11 reasons about evidence. |
| `6.3` Authentication and `6.4` Authorization | Identity first, permission second. |
| `8.1` Docker and `8.2` Containers | Images and build first; container model second. |
| `5.7` Testing and `10.2` Testing Strategies | pytest mechanics stay in Python. Strategy and the test pyramid stay in professional engineering. |
| `6.8` Caching and `7.1` Scalability | Cache mechanics first; system-level performance reasoning later. |

Where earlier evidence exists, teaching may use targeted verification.
Evidence does not complete a numbered subtopic or a parent leaf.

## 7. Practical engineering focus

Exercises stay inside existing leaf scope. Examples should use realistic work:
API request handling, query plans, state mutation, async ordering, auth failures,
cache invalidation, container startup, and data-quality checks.
The career roadmap remains a separate document.

## 8. Prerequisite model

Keep the live semantics:

- REQUIRED may block progression.
- RECOMMENDED guides study order.
- PREVIEW introduces later ideas.
- A REQUIRED parent leaf means that leaf must be complete.
- A REQUIRED subtopic means only that subtopic must be complete.
- No circular REQUIRED graph.
- No references to reserved, missing, or documentation-only IDs as official prerequisites.

Live official prerequisites currently exist only for `1.6.3.6`–`1.6.3.11`.
Proposed incomplete-leaf prerequisites are listed with each subtopic below.
`1.6.4.1` should require completed leaves `1.6.3` and `1.6.1`, not a reteach of `extends`.

## 9. Assessment design

Each proposed subtopic uses the existing dimensions:

- Recall: 0–2
- Technical reasoning: 0–2
- Practical application: 0–2

Completion requires demonstrated understanding of terminology, mechanism,
code interpretation or debugging, and a practical exercise.
This proposal assigns no scores and completes no lessons.
Retention reviews remain leaf-only.

## 10. Option B v2 compatibility

No checkpoint schema change is proposed.
Keep `COMPLETION`, `REVIEW`, `PAUSE`, and `END_OF_SESSION`.
Keep Cursor import through `py scripts/curriculum_retention.py checkpoint`.
Keep generated Copilot files generated, not hand-edited.
If a later parser change is needed to distinguish reference rows from official
subtopics, that change needs a separate approval, compatibility note, and tests.

## 11. Proposed coverage report

Create `CURRICULUM_COVERAGE_REPORT.md` after approval.
Generate it from repository content. Do not hand-edit the figures.

Summary fields:

- Total assessable leaves
- Fully structured leaves
- Partially structured leaves
- Missing structure
- Total official subtopics
- Missing learning objectives
- Missing practical exercises
- Missing assessment criteria
- Invalid prerequisite references
- Duplicate or conflicting IDs
- Potentially overlapping modules
- Coverage percentage = fully structured leaves / assessable leaves

Per-leaf fields: ID, title, coverage status, official subtopic count,
objectives present, exercises present, assessment criteria present,
prerequisites valid, outstanding structural work.

The report stays separate from progress ticks and retention scores.

## 12. Proposed validation architecture

Add `scripts/curriculum_coverage.py` and `scripts/curriculum_structure_spec.json`.
Extend existing tests rather than adding a new framework.

The validator should detect:

1. Duplicate curriculum IDs
2. Invalid hierarchical numbering
3. Missing official subtopic titles
4. Missing learning objectives
5. Missing assessment criteria
6. Missing practical exercises
7. Invalid prerequisite references
8. Circular REQUIRED dependencies
9. Invalid parent-child relationships
10. Accidental completion-status changes
11. Incompatible checkpoint schemas
12. Broken Copilot context generation
13. Changes to historical assessment records
14. Inconsistent coverage calculations

Severity:

- **Blocking structural errors:** duplicate IDs, invalid parents, cycles, missing official titles, checkpoint incompatibility, rewritten history
- **Structural warnings:** missing objectives, exercises, or criteria on a not-yet-approved leaf
- **Historical progress inconsistencies:** reported separately; incomplete lessons are not coverage failures

Proposed commands after implementation:

```text
py scripts/curriculum_coverage.py report
py scripts/curriculum_coverage.py validate
py scripts/generate_copilot_context.py --check
py -m unittest discover -s scripts
```

## 13. Maintenance workflow

After approval, adding a leaf or subtopic should:

1. Detect the new or incomplete structure
2. Require title, objective, exercise, criteria, and prerequisites
3. Validate hierarchical IDs
4. Validate prerequisites
5. Regenerate the coverage report
6. Report structural inconsistencies
7. Leave progress and retention history unchanged

Do not auto-activate proposed IDs.

## 14. Proposed subtopics grouped by leaf

IDs below are proposals unless marked official.
Completed leaves keep their ticks.

### `1.1` Execution Contexts

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.1.1` Execution contexts, environments, and invocation this

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Explain how a JavaScript execution context is created, then executed. Also: Identify the variable environment and `this` value created for one invocation.
- Practical exercise: Predict the output of a short script that mixes declarations and assignments, then explain which phase produced each binding. Then: Trace two calls of the same function and list the bindings and `this` for each context.
- Assessment criteria: Demonstrate recall of creation versus execution; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Global and function contexts; creation vs execution; hoisting of declarations.; Variable environment; outer reference; invocation `this`; arguments object.

#### `1.1.2` Nested contexts and context lifetime

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Trace nested function calls as stacked execution contexts and say when a context ends.
- Practical exercise: Draw the context stack for a three-function nest and mark which contexts still exist after each return.
- Assessment criteria: Demonstrate recall of nested context lifetime; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Context stack; return; lifetime; relationship to the call stack.

### `1.2` Scope & Lexical Scope

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.2.1` Lexical scope and the scope chain

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Resolve an identifier by walking the lexical scope chain from the definition site.
- Practical exercise: Predict logged values for nested functions defined in different scopes.
- Assessment criteria: Demonstrate recall of lexical lookup; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Lexical environment; scope chain; free variables.

#### `1.2.2` Block scope, let, const, and TDZ

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Use `let`/`const` correctly and explain the temporal dead zone.
- Practical exercise: Fix a snippet that reads a `let` binding before initialisation and explain the error.
- Assessment criteria: Demonstrate recall of block scope and TDZ; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `let`/`const`; block scope; TDZ; `const` reassignment vs mutation.

#### `1.2.3` Function scope, var, and shadowing

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Contrast `var` function scope with block scope and identify shadowed names.
- Practical exercise: Rewrite a `var` loop-with-timeout bug using `let`, and explain why the original printed the same value.
- Assessment criteria: Demonstrate recall of var versus block scope; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `var`; function scope; shadowing; loop-variable capture.

### `1.3` Closures

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.3.1` Closures retain outer bindings

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Explain how an inner function keeps access to outer variables after the outer call returns.
- Practical exercise: Implement a counter factory and predict successive return values.
- Assessment criteria: Demonstrate recall of retained bindings; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Closure; retained lexical environment; live bindings.

#### `1.3.2` Closure patterns and pitfalls

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Use closures for private state, partial application, or once-only initialisation. Also: Spot stale or shared closure state and choose a fix.
- Practical exercise: Write a small module that exposes increment/read methods over private state. Then: Diagnose a loop that logs the same index from delayed callbacks and repair it.
- Assessment criteria: Demonstrate recall of closure patterns; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Private state; partial application; module pattern.; Shared mutation; stale values; accidental retention.

### `1.4` Objects & References

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.4.1` Identity versus value

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Distinguish object identity from property values and predict `===` results.
- Practical exercise: Predict equality results for literals, aliases, and separately created objects.
- Assessment criteria: Demonstrate recall of object identity; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Reference identity; primitive vs object equality.

#### `1.4.2` Mutation through shared references

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Predict how mutation through one alias affects other aliases of the same object.
- Practical exercise: Trace a function that mutates a passed object and report the caller's view afterwards.
- Assessment criteria: Demonstrate recall of shared mutation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Aliasing; in-place mutation; nested objects.

#### `1.4.3` Copying nested objects

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Choose shallow vs deep copy and explain remaining shared nested references.
- Practical exercise: Copy a nested object, mutate the copy, and show which original fields changed.
- Assessment criteria: Demonstrate recall of copy depth; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Shallow copy; deep copy; structuredClone limits.

### `1.5.1` Call Stack

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.5.1.1` Stack frames, LIFO order, and nested returns

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Describe the call stack as last-in, first-out frames for active calls. Also: Predict output order for nested calls, including work after an inner return.
- Practical exercise: List stack frames bottom-to-top at a chosen breakpoint in a nested call. Then: Predict the print order of four labelled calls and explain each resume point.
- Assessment criteria: Demonstrate recall of LIFO frames; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Frame; push/pop; LIFO; currently executing function.; Resume after return; nested output order.

#### `1.5.1.2` Recursion and stack limits

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Explain unbounded recursion as stack growth until overflow.
- Practical exercise: Write a recursive countdown with a base case and explain what fails if the base case is missing.
- Assessment criteria: Demonstrate recall of recursion limits; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.5.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Base case; stack overflow; recursion vs iteration.

### `1.5.2` Event Loop

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.5.2.1` Single-threaded runtime model

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Explain that JavaScript runs one call stack and defers async work.
- Practical exercise: Explain why a long synchronous loop delays a timer callback.
- Assessment criteria: Demonstrate recall of single-threaded model; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Single thread; host APIs; callback later.

#### `1.5.2.2` Task queue and callback scheduling

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Describe how completed async work is queued and later run by the event loop.
- Practical exercise: Predict when a `setTimeout(..., 0)` callback runs relative to remaining synchronous code.
- Assessment criteria: Demonstrate recall of task scheduling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.5.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Task/macrotask queue; run-to-completion; timers.

#### `1.5.2.3` Predicting mixed sync and async order

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Predict output order for mixed synchronous calls, timers, and promises.
- Practical exercise: Predict a labelled A–F output that mixes logs, promises, and timers.
- Assessment criteria: Demonstrate recall of mixed execution order; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.5.2.2`, `1.5.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sync first; then microtasks; then next task.

### `1.5.3` Microtasks vs Macrotasks

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.5.3.1` Microtask versus macrotask queues

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Classify common callbacks as microtasks or macrotasks.
- Practical exercise: Label six callbacks as microtask or macrotask and justify each label.
- Assessment criteria: Demonstrate recall of queue classification; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Microtask queue; macrotask/task queue; classification.

#### `1.5.3.2` Microtask drain and ordering pitfalls

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Explain that newly queued microtasks run before the next macrotask. Also: Diagnose bugs caused by assuming timer order or mixing await with timers.
- Practical exercise: Predict order when a promise callback queues another promise before a timer. Then: Fix a test that asserted timer-before-promise order and explain the correct order.
- Assessment criteria: Demonstrate recall of microtask drain; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.5.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Drain until empty; nested promise reactions.; Starvation risk; await as microtask continuation; timer clamping is out of scope.

### `1.5.4` `this` Keyword

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.5.4.1` Call-site this rules

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Determine `this` from the call site for methods, plain calls, and constructors.
- Practical exercise: Predict `this` for four invocations of the same function.
- Assessment criteria: Demonstrate recall of call-site this; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Method call; standalone call; `new`; default vs strict mode at a high level.

#### `1.5.4.2` Explicit binding with call, apply, and bind

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Set `this` deliberately with `call`, `apply`, or `bind`.
- Practical exercise: Repair a detached method callback using `bind` or an arrow wrapper.
- Assessment criteria: Demonstrate recall of explicit binding; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.5.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `call`; `apply`; `bind`; argument passing.

#### `1.5.4.3` Arrow functions and lexical this

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Explain that arrows capture `this` from the enclosing lexical context.
- Practical exercise: Choose arrow vs method syntax for an object timer callback and justify the choice.
- Assessment criteria: Demonstrate recall of lexical this; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.5.4.2`, `1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Lexical `this`; no own `arguments`; not constructable.

### `1.6.1` Prototype Chain

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.6.1.1` Property lookup along the prototype chain

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Trace property and method lookup from an object up its prototype chain.
- Practical exercise: Predict which object supplies a method for a three-level prototype chain.
- Assessment criteria: Demonstrate recall of prototype lookup; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Own property; prototype; `Object.getPrototypeOf`; lookup stop at null.

#### `1.6.1.2` constructor.prototype versus instance prototype

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Distinguish a constructor's `prototype` property from an instance's internal prototype.
- Practical exercise: Draw the links for one constructor and two instances, then add a shared method.
- Assessment criteria: Demonstrate recall of prototype versus instance link; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `Constructor.prototype`; instance `[[Prototype]]`; `new` linkage.

#### `1.6.1.3` Shadowing and shared methods

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Explain property shadowing when an instance defines a name that also exists on the prototype.
- Practical exercise: Shadow a method on one instance and show that a sibling instance still uses the prototype method.
- Assessment criteria: Demonstrate recall of shadowing; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Shadowing; shared methods; deleting an own property to reveal the prototype.

### `1.6.2` Constructors

- Live leaf status: complete
- Live official subtopics: 0
- Proposed representation: documentation-only reference syllabus

#### `1.6.2.1` How new runs a constructor

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: List the steps `new` performs when invoking a constructor.
- Practical exercise: Predict the result of `new` for a constructor that sets fields and one that returns a different object.
- Assessment criteria: Demonstrate recall of new steps; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.1`, `1.5.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `new`; constructed object; constructor return override.

#### `1.6.2.2` Instance setup, prototype linkage, and constructor pitfalls

- Status: REFERENCE SYLLABUS / NOT AN OFFICIAL ROW — completed leaf stays complete
- Learning objective: Initialise instance state in a constructor and place shared methods on the prototype. Also: Spot missing `new`, forgotten prototype methods, and accidental global `this`.
- Practical exercise: Write a constructor plus one prototype method and show two instances sharing that method. Then: Repair a constructor call that omitted `new` and explain the original failure.
- Assessment criteria: Demonstrate recall of instance versus prototype members; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Instance fields; prototype methods; shared behaviour.; Missing `new`; enumerable pitfalls; returning primitives.

### `1.6.3` Classes

- Live leaf status: complete
- Live official subtopics: 6
- Proposed representation: keep official rows; add metadata only

#### `1.6.3.6` Class Inheritance Using extends

- Status: OFFICIAL / COMPLETE — preserve ID, title, and tick
- Learning objective: Use `extends` so a subclass inherits constructor-linked behaviour from a parent class.
- Practical exercise: Already demonstrated historically. Do not reteach as a new incomplete lesson.
- Assessment criteria: Historical completion is already recorded. This proposal does not reassess or rescore it.
- Required prerequisites: `1.6.2`, `1.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `extends`; subclass; parent prototype linkage.

#### `1.6.3.7` Class declarations and constructors

- Status: OFFICIAL / COMPLETE — preserve ID, title, and tick
- Learning objective: Declare a class, construct instances, and initialise instance state.
- Practical exercise: Implement a small class with a constructor and two instance fields, then create two independent instances.
- Assessment criteria: Demonstrate recall of class construction; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.2`, `1.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `class`; `constructor`; instance fields; `new` with classes.

#### `1.6.3.8` Instance methods and public fields

- Status: OFFICIAL / COMPLETE — preserve ID, title, and tick
- Learning objective: Add instance methods and public fields, and distinguish own fields from prototype methods.
- Practical exercise: Show that two instances share a method but own separate field values.
- Assessment criteria: Demonstrate recall of methods versus fields; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.3.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Prototype methods; public instance fields; method vs field lookup.

#### `1.6.3.9` Getters, setters, and private fields

- Status: OFFICIAL / COMPLETE — preserve ID, title, and tick
- Learning objective: Encapsulate state with `#` fields and accessors, including validation.
- Practical exercise: Implement a class with a private field, validated setter, and getter, then show that external writes fail.
- Assessment criteria: Demonstrate recall of encapsulation with accessors; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.3.8`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Getter; setter; `#` private fields; backing storage; recursion pitfall.

#### `1.6.3.10` Static methods and static properties

- Status: OFFICIAL / COMPLETE — preserve ID, title, and tick
- Learning objective: Define class-level static members and call them from instances and subclasses.
- Practical exercise: Add a static counter to a class and a subclass, then show where the value lives.
- Assessment criteria: Demonstrate recall of static members; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.3.7`, `1.6.3.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Static fields; static methods; `this` in static methods; inheritance of statics.

#### `1.6.3.11` Method overriding and super

- Status: OFFICIAL / COMPLETE — preserve ID, title, and tick
- Learning objective: Override an inherited method and call the parent implementation with `super`.
- Practical exercise: Create a subclass that overrides a method, calls `super`, and extends the returned result.
- Assessment criteria: Demonstrate recall of override and super; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.3.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Override; `super.method()`; `super()` in constructors.

### `1.6.4` Inheritance

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `1.6.4.1` Inheritance models and composition

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Compare prototype inheritance, class inheritance, and composition.
- Practical exercise: Refactor a deep subclass example into composition and explain the trade-off.
- Assessment criteria: Demonstrate recall of inheritance versus composition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.3`, `1.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: is-a vs has-a; composition; delegation.

#### `1.6.4.2` Designing substitutable types

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Design a parent type that subclasses can replace without breaking callers.
- Practical exercise: Identify one subclass that violates the parent contract and propose a safer design.
- Assessment criteria: Demonstrate recall of substitutability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Substitutability; contract; fragile base class.

#### `1.6.4.3` Polymorphism in practice

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Call a shared interface on different implementations without branching on concrete type.
- Practical exercise: Write two implementations of a `render` or `area` interface and a caller that uses either.
- Assessment criteria: Demonstrate recall of polymorphic dispatch; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `1.6.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Polymorphic call; shared method names; avoiding type switches.

### `2.1` Big O Notation

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `2.1.1` Time and space complexity

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe time and space cost as input size grows.
- Practical exercise: State the time and extra-space cost of a linear scan and a nested pair scan.
- Assessment criteria: Demonstrate recall of time and space cost; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Big O; time vs space; worst-case vs typical.

#### `2.1.2` Growth classes and practical analysis

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Recognise constant, logarithmic, linear, linearithmic, quadratic, and exponential growth. Also: Estimate complexity of a small function with loops, hashes, and nested work.
- Practical exercise: Match six short snippets to growth classes and justify each match. Then: Analyse a function that builds a map then scans a list, and state the overall cost.
- Assessment criteria: Demonstrate recall of growth classes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: O(1), O(log n), O(n), O(n log n), O(n^2), O(2^n).; Dominant term; sequential vs nested; hidden library costs.

### `2.2` Arrays

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `2.2.1` Array operations and cost

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose array operations with awareness of index access, insert, and delete cost.
- Practical exercise: Compare the cost of appending versus inserting at index 0 for a large array.
- Assessment criteria: Demonstrate recall of array operation cost; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Index; append; insert/delete shift cost.

#### `2.2.2` Iteration, search, and safe mutation

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Iterate and search arrays without skipping items during mutation.
- Practical exercise: Remove matching items from an array without skipping neighbours.
- Assessment criteria: Demonstrate recall of safe array mutation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: for/of; index loops; linear search; copy-then-mutate.

#### `2.2.3` Two pointers and sliding windows

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Solve a pair or window problem with two indices instead of nested scans where possible.
- Practical exercise: Find a pair with a target sum in a sorted array using two pointers.
- Assessment criteria: Demonstrate recall of two-pointer scan; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.2.2`, `2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Two pointers; window; invariant.

### `2.3` Hash Tables

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `2.3.1` Hashing, keys, and collisions

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain how a hash table maps keys to buckets and handles collisions.
- Practical exercise: Describe what happens when two keys collide and how lookup still finds the right value.
- Assessment criteria: Demonstrate recall of collisions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.1`, `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hash function; bucket; collision; load factor.

#### `2.3.2` Maps, sets, and structure choice

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use maps and sets for membership, counting, and de-duplication. Also: Decide when a hash table is better than an array or nested scan.
- Practical exercise: Count word frequencies and report the first duplicate in a list. Then: Pick a structure for an ID lookup and for an ordered top-10 list, and justify both.
- Assessment criteria: Demonstrate recall of map and set use; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Map; set; frequency count; membership.; Lookup vs order; memory; key constraints.

### `2.4` Stacks & Queues

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `2.4.1` Stacks and LIFO applications

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use a stack for nested or undo-style problems.
- Practical exercise: Validate balanced brackets with a stack.
- Assessment criteria: Demonstrate recall of stack use; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: push/pop; LIFO; matching brackets.

#### `2.4.2` Queues and FIFO applications

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use a queue for first-in, first-out processing.
- Practical exercise: Simulate a print queue and report processing order.
- Assessment criteria: Demonstrate recall of queue use; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: enqueue/dequeue; FIFO.

#### `2.4.3` Choosing stacks, queues, and deques

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose stack, queue, or deque for a traversal or buffering task.
- Practical exercise: State which structure BFS and DFS should use and why.
- Assessment criteria: Demonstrate recall of traversal structure choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: `2.7.2`
- Core concepts: Deque; BFS queue; DFS stack.

### `2.5` Linked Lists

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `2.5.1` Nodes and traversal

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Represent a singly linked list and traverse it safely.
- Practical exercise: Print all values and find a value in a short linked list.
- Assessment criteria: Demonstrate recall of list traversal; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Node; next pointer; head; traversal.

#### `2.5.2` Insert, delete, and reverse

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Insert, delete, and reverse a singly linked list without losing the chain.
- Practical exercise: Reverse a five-node list and show the new head.
- Assessment criteria: Demonstrate recall of pointer updates; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Insert after; delete next; reverse pointers.

#### `2.5.3` Lists versus arrays

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose a list or array for a stated access pattern.
- Practical exercise: Recommend a structure for a playlist that needs index access and one that needs frequent middle inserts.
- Assessment criteria: Demonstrate recall of list versus array; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.5.2`, `2.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Random access; insert cost; memory overhead.

### `2.6` Trees

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `2.6.1` Tree terms and traversals

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Name tree parts and perform preorder, inorder, and postorder walks.
- Practical exercise: Write the four traversal orders for a small binary tree.
- Assessment criteria: Demonstrate recall of tree traversal; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.4`, `2.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Root; child; leaf; depth; three DFS orders; BFS level order.

#### `2.6.2` Binary search trees

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Search and insert in a BST using the ordering invariant.
- Practical exercise: Insert a sequence of keys and show the resulting tree and a search path.
- Assessment criteria: Demonstrate recall of BST invariant; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: BST invariant; search; insert; height.

#### `2.6.3` Balance and when trees matter

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain why balanced trees keep operations logarithmic.
- Practical exercise: Compare search cost in a balanced tree versus a skewed tree of the same keys.
- Assessment criteria: Demonstrate recall of balanced height; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.6.2`, `2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Height; balance; degeneration to a list.

### `2.7` Graphs

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `2.7.1` Graph representations

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Represent a graph with an adjacency list or matrix and choose between them.
- Practical exercise: Convert a small edge list into an adjacency list and answer a neighbour query.
- Assessment criteria: Demonstrate recall of graph representation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.3`, `2.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Vertex; edge; directed/undirected; adjacency list vs matrix.

#### `2.7.2` BFS and DFS

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Traverse a graph with BFS and DFS and record visit order.
- Practical exercise: Run BFS and DFS from one start node on a small graph.
- Assessment criteria: Demonstrate recall of BFS and DFS; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.7.1`, `2.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Visited set; BFS queue; DFS stack/recursion.

#### `2.7.3` Cycles and shortest unweighted paths

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Detect a cycle and recover a shortest unweighted path from BFS parents.
- Practical exercise: Detect whether a graph has a cycle and print one shortest path between two nodes.
- Assessment criteria: Demonstrate recall of cycles and paths; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cycle; parent pointers; path reconstruction.

### `2.8` Sorting Algorithms

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `2.8.1` Comparison sorts and stability

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain comparison sorting, stability, and in-place trade-offs.
- Practical exercise: Show a stable vs unstable result for records that share a sort key.
- Assessment criteria: Demonstrate recall of stability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.1`, `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Comparison; stability; in-place.

#### `2.8.2` Merge sort and quicksort

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe merge sort and quicksort, including their typical costs.
- Practical exercise: Trace one merge-sort merge step and one quicksort partition on a short list.
- Assessment criteria: Demonstrate recall of divide-and-conquer sorts; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Divide; merge; pivot; average vs worst case.

#### `2.8.3` Choosing a sort in practice

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose a library sort or a specialised approach for a stated constraint.
- Practical exercise: Sort records by two keys and explain why a library sort is enough.
- Assessment criteria: Demonstrate recall of practical sort choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.8.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Library sort; already-sorted input; key functions.

### `2.9` Searching Algorithms

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `2.9.1` Linear and binary search

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Apply linear search on unsorted data and binary search on sorted data.
- Practical exercise: Implement binary search and show the mid indices for one successful and one missing key.
- Assessment criteria: Demonstrate recall of binary search; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.1`, `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Linear scan; binary search invariant; off-by-one.

#### `2.9.2` Search in structured ranges

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Adapt binary search to a rotated or otherwise structured range.
- Practical exercise: Find a target in a rotated sorted array and explain which half was discarded.
- Assessment criteria: Demonstrate recall of structured search; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.9.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Rotated sorted array; ordered half.

#### `2.9.3` Correctness and complexity of search

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Argue that a search is correct and state its complexity.
- Practical exercise: Review a buggy binary search and identify the update that can skip the target.
- Assessment criteria: Demonstrate recall of search correctness; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Loop invariant; termination; O(n) vs O(log n).

### `3.1` Data Composition

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.1.1` Entities, attributes, and relationships

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe a record as entities, attributes, and relationships.
- Practical exercise: Model a small orders domain as entities and relationships.
- Assessment criteria: Demonstrate recall of data composition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Entity; attribute; relationship; identifier.

#### `3.1.2` Choosing a store model

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Match relational, document, key-value, search, or file storage to a stated need.
- Practical exercise: Choose a store for transactional orders and for full-text document lookup, with reasons.
- Assessment criteria: Demonstrate recall of store choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Relational; document; key-value; search; file.

#### `3.1.3` System of record versus secondary stores

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Name one system of record and justify any secondary store.
- Practical exercise: Write a short decision note for keeping orders in one relational store.
- Assessment criteria: Demonstrate recall of system of record; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: System of record; secondary index/store; written reason.

### `3.2` SQL Fundamentals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.2.1` Tables, rows, and keys

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Create a table with a primary key and explain row identity.
- Practical exercise: Write `CREATE TABLE` for a simple entity with a primary key.
- Assessment criteria: Demonstrate recall of keys and tables; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Table; row; primary key; null vs missing.

#### `3.2.2` Types and constraints

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose column types and basic constraints that reject bad rows.
- Practical exercise: Add constraints that reject a negative price and a duplicate email.
- Assessment criteria: Demonstrate recall of basic constraints; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: `3.13`
- Core concepts: Types; NOT NULL; UNIQUE; CHECK.

#### `3.2.3` Reading a schema

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Read an existing schema and explain what each table is for.
- Practical exercise: Given a two-table schema, explain the purpose of each column and key.
- Assessment criteria: Demonstrate recall of schema reading; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Schema; foreign key preview; naming.

### `3.3` SELECT Statements

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.3.1` SELECT, expressions, and aliases

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write a SELECT that returns chosen columns with clear aliases. Also: Compute values in SELECT and explain null behaviour in expressions.
- Practical exercise: Write a query that lists customer names and emails with readable aliases. Then: Write a query that computes line total from quantity and price.
- Assessment criteria: Demonstrate recall of basic SELECT; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: SELECT; column list; alias; DISTINCT.; Arithmetic; concatenation; NULL in expressions.

#### `3.3.2` Limiting a result set

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Return a bounded page of rows and explain why unbounded SELECTs are unsafe.
- Practical exercise: Write a query that returns the second page of 20 ordered rows.
- Assessment criteria: Demonstrate recall of result paging; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.3.1`
- Recommended prerequisites: `3.4.2`
- Preview / cross-reference: none
- Core concepts: LIMIT/OFFSET or equivalent; stable order requirement.

### `3.4` Filtering & Sorting

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.4.1` WHERE predicates

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Filter rows with comparison, boolean, and NULL-safe predicates.
- Practical exercise: Write filters for active customers created after a date, including a NULL-safe check.
- Assessment criteria: Demonstrate recall of WHERE filters; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: WHERE; AND/OR; IN; IS NULL.

#### `3.4.2` ORDER BY and deterministic sorting

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Sort results with a stable, explicit ORDER BY.
- Practical exercise: Sort orders by date then id so paging stays stable.
- Assessment criteria: Demonstrate recall of deterministic order; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: ORDER BY; ASC/DESC; tie-breaker column.

#### `3.4.3` Filter, sort, and page as one list query

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write a list query that filters, sorts, and pages together.
- Practical exercise: Write one query for an orders list endpoint with status filter and paging.
- Assessment criteria: Demonstrate recall of list query shape; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.4.2`, `3.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Filter + sort + page as one query.

### `3.5` Joins

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.5.1` Inner joins

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Join related tables and explain which rows survive an inner join.
- Practical exercise: List orders with customer names using an inner join.
- Assessment criteria: Demonstrate recall of inner join; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.2`, `3.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: INNER JOIN; ON; join key.

#### `3.5.2` Outer joins

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use left/right outer joins to keep unmatched rows.
- Practical exercise: List all customers and their latest order, including customers with no orders.
- Assessment criteria: Demonstrate recall of outer join; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: LEFT JOIN; unmatched NULL columns.

#### `3.5.3` Join pitfalls

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Spot duplicate rows and accidental cross joins.
- Practical exercise: Diagnose a query whose totals doubled after a join and repair it.
- Assessment criteria: Demonstrate recall of join pitfalls; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cartesian product; duplicate join keys; filter placement.

### `3.6` Aggregations

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.6.1` Aggregate functions

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Compute COUNT, SUM, AVG, MIN, and MAX over a result set.
- Practical exercise: Write queries for order count and revenue.
- Assessment criteria: Demonstrate recall of aggregates; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: COUNT; SUM; AVG; NULL handling in aggregates.

#### `3.6.2` GROUP BY

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Group rows and aggregate within each group.
- Practical exercise: Report revenue per customer.
- Assessment criteria: Demonstrate recall of GROUP BY; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: GROUP BY; grouped columns; per-group totals.

#### `3.6.3` HAVING versus WHERE

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Filter groups with HAVING and rows with WHERE.
- Practical exercise: List customers whose order count is greater than 3.
- Assessment criteria: Demonstrate recall of HAVING; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: HAVING; WHERE vs HAVING.

### `3.7` Subqueries

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.7.1` Scalar and IN subqueries

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use a subquery to filter by a computed value or set.
- Practical exercise: Find customers who placed an order above the average order total.
- Assessment criteria: Demonstrate recall of filter subqueries; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.4`, `3.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Scalar subquery; IN subquery.

#### `3.7.2` Correlated subqueries

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write a correlated subquery that depends on the outer row.
- Practical exercise: List customers who have at least one unpaid order using EXISTS.
- Assessment criteria: Demonstrate recall of correlated subquery; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Correlation; EXISTS.

#### `3.7.3` Subquery versus join

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose a join or subquery for a stated question and justify the choice.
- Practical exercise: Rewrite one IN subquery as a join and compare the two forms.
- Assessment criteria: Demonstrate recall of subquery versus join; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.7.2`, `3.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Join rewrite; EXISTS vs JOIN.

### `3.8` Indexes

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.8.1` What an index changes

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain how an index speeds lookup and why it is not free.
- Practical exercise: Explain when a status filter would benefit from an index.
- Assessment criteria: Demonstrate recall of index purpose; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.2`, `2.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Index; lookup vs write cost; sequential scan.

#### `3.8.2` Choosing indexed columns

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Propose indexes for real filter, join, and sort columns.
- Practical exercise: Propose indexes for an orders list filtered by customer and date.
- Assessment criteria: Demonstrate recall of index choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.8.1`, `3.4`, `3.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Selectivity; composite index; join keys.

#### `3.8.3` Index trade-offs

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Identify over-indexing and unused indexes.
- Practical exercise: Review a table with five indexes and recommend which to keep for the stated queries.
- Assessment criteria: Demonstrate recall of index trade-offs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.8.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Write amplification; unused index; covering idea at a high level.

### `3.9` Transactions

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.9.1` Transactions and atomicity

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Group related writes so they commit or roll back together.
- Practical exercise: Write a transfer or order-plus-lines transaction and explain a rollback case.
- Assessment criteria: Demonstrate recall of atomicity; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: BEGIN; COMMIT; ROLLBACK; atomicity.

#### `3.9.2` Commit, rollback, and failure

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Decide when to commit and how a failure should undo work.
- Practical exercise: Describe the transaction boundary for creating an order and charging stock.
- Assessment criteria: Demonstrate recall of commit and rollback; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.9.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Error path; rollback; idempotent retry preview.

#### `3.9.3` Transactions in application code

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Place transaction boundaries around the unit of work, not around each statement.
- Practical exercise: Mark the start and end of a transaction in a short service method.
- Assessment criteria: Demonstrate recall of transaction boundary; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: `3.14`
- Core concepts: Unit of work; connection; short transactions.

### `3.10` Isolation Levels

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.10.1` Read phenomena

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe dirty read, non-repeatable read, and phantom read.
- Practical exercise: Match three concurrent scenarios to the anomaly they show.
- Assessment criteria: Demonstrate recall of read phenomena; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Dirty read; non-repeatable read; phantom.

#### `3.10.2` Isolation levels

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose an isolation level for a stated consistency need.
- Practical exercise: Recommend an isolation level for a balance read-then-write and justify it.
- Assessment criteria: Demonstrate recall of isolation choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.10.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Read committed; repeatable read; serializable at a practical level.

#### `3.10.3` Isolation trade-offs

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain the concurrency cost of stronger isolation.
- Practical exercise: Describe a lost-update race and one way to prevent it.
- Assessment criteria: Demonstrate recall of isolation trade-offs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.10.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Blocking; retries; lost update.

### `3.11` Query Optimisation

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.11.1` Reading a query plan

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Read a simple query plan and identify scans, joins, and estimated cost.
- Practical exercise: Interpret a plan that sequential-scans a large filtered table.
- Assessment criteria: Demonstrate recall of query plans; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.8`, `3.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: EXPLAIN; scan vs index lookup; join order.

#### `3.11.2` Rewriting a slow query

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Rewrite a query to reduce scanned rows or join work.
- Practical exercise: Rewrite a query that wraps an indexed column in a function.
- Assessment criteria: Demonstrate recall of query rewrite; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.11.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: SARGAble predicates; avoid SELECT *; filter early.

#### `3.11.3` Measuring before and after

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Compare latency or plan cost before and after a change.
- Practical exercise: Write a short before/after note for one query change.
- Assessment criteria: Demonstrate recall of measured optimisation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.11.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Baseline; after measurement; what was not changed.

### `3.12` Database Design

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.12.1` Normalisation for update safety

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Normalise a small schema to reduce update anomalies.
- Practical exercise: Split a denormalised order spreadsheet into related tables.
- Assessment criteria: Demonstrate recall of normalisation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.1`, `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: 1NF–3NF at a practical level; repeating groups.

#### `3.12.2` Keys and relationships

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose primary and foreign keys that enforce relationships.
- Practical exercise: Add foreign keys between customers, orders, and order lines.
- Assessment criteria: Demonstrate recall of relational keys; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.12.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Primary key; foreign key; cascading caution.

#### `3.12.3` When to denormalise

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Justify a deliberate denormalisation with a measured read need.
- Practical exercise: Decide whether an order-total cache column is justified and how it stays correct.
- Assessment criteria: Demonstrate recall of deliberate denormalisation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.12.2`, `3.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Read model; duplicated data; consistency cost.

### `3.13` Data Quality

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.13.1` Constraints as quality gates

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use database constraints to reject invalid writes.
- Practical exercise: Add constraints that reject a missing customer and a negative quantity.
- Assessment criteria: Demonstrate recall of constraint quality; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.2`, `3.12`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: NOT NULL; UNIQUE; CHECK; FK.

#### `3.13.2` Request validation versus database rules

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Place validation at the API and still keep database constraints.
- Practical exercise: Describe both the API error and the database rejection for the same bad write.
- Assessment criteria: Demonstrate recall of layered validation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.13.1`
- Recommended prerequisites: `6.2`
- Preview / cross-reference: none
- Core concepts: Request validation; constraint error; defence in depth.

#### `3.13.3` Handling bad imports

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Reject or quarantine incomplete import rows instead of silently coercing them.
- Practical exercise: Design an import rule for rows missing a required identifier.
- Assessment criteria: Demonstrate recall of import quality; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.13.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Reject; quarantine; recorded exception.

### `3.14` Concurrency & Locking

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.14.1` Locks and blocking

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain how row or table locks make one transaction wait for another.
- Practical exercise: Describe a two-transaction timeline where the second write waits.
- Assessment criteria: Demonstrate recall of blocking; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.9`, `3.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Lock; block; wait.

#### `3.14.2` Deadlocks

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Recognise a deadlock and describe how the database resolves it.
- Practical exercise: Show two transactions locking rows in opposite order and name the likely victim.
- Assessment criteria: Demonstrate recall of deadlocks; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.14.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Deadlock; victim; retry.

#### `3.14.3` Reducing lock contention

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Shorten transactions and access rows in a consistent order.
- Practical exercise: Propose two changes that reduce contention on a popular counter row.
- Assessment criteria: Demonstrate recall of contention reduction; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.14.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Lock order; short transactions; hot rows.

### `3.15` Data at Scale

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `3.15.1` OLTP versus analytical stores

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Distinguish the transactional app database from warehouse, lake, batch, and stream systems.
- Practical exercise: Classify four workloads as OLTP or analytical and justify each.
- Assessment criteria: Demonstrate recall of OLTP versus analytical; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.1`, `3.12`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: OLTP; warehouse; lake; batch; stream.

#### `3.15.2` When the app database is the wrong tool

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Name the point at which volume or history needs another system. Also: State what this curriculum will not build: Spark/warehouse pipelines unless a role requires them.
- Practical exercise: Write a short note on whether order history reporting should stay on the OLTP database. Then: List which data questions belong in phase 3/11 and which would be a separate data-engineering track.
- Assessment criteria: Demonstrate recall of scale boundary; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.15.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Growth signals; lag; operational cost.; Scope boundary; literacy vs platform engineering.

### `4.1` PHP Runtime

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.1.1` PHP request lifecycle

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe how a PHP request starts, runs, and ends.
- Practical exercise: Trace one HTTP request through a small PHP script and name what dies at the end.
- Assessment criteria: Demonstrate recall of request lifecycle; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Request; bootstrap; response; process lifetime.

#### `4.1.2` Configuration and the runtime

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Read runtime configuration and explain why secrets do not belong in source.
- Practical exercise: List three runtime settings that should differ between local and production.
- Assessment criteria: Demonstrate recall of runtime configuration; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: php.ini; environment; error display; extensions.

#### `4.1.3` Errors versus exceptions

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Distinguish PHP errors, warnings, and exceptions and handle them deliberately.
- Practical exercise: Convert a function that emits a warning on bad input into one that throws or returns a clear error.
- Assessment criteria: Demonstrate recall of error handling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Error; warning; exception; fail closed.

### `4.2` Variables & Scope

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.2.1` PHP variables and types

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use PHP variables, scalar types, and type juggling safely.
- Practical exercise: Predict `==` and `===` results for mixed string/number pairs.
- Assessment criteria: Demonstrate recall of types and comparison; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Variables; scalar types; `===`; type juggling.

#### `4.2.2` Scope in PHP

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain local, global, and static scope in PHP functions.
- Practical exercise: Fix a function that expected an outer variable to be visible automatically.
- Assessment criteria: Demonstrate recall of PHP scope; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.2.1`, `1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Local scope; `global`; `static`; `use` preview.

#### `4.2.3` Arrays as maps and lists

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use PHP arrays as both lists and dictionaries.
- Practical exercise: Build an associative array and show how `json_encode` represents it.
- Assessment criteria: Demonstrate recall of PHP arrays; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Indexed vs associative; foreach; JSON list vs object.

### `4.3` Functions & Closures

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.3.1` Functions and return values

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write PHP functions with typed parameters and explicit returns.
- Practical exercise: Write a typed function that validates input and returns a result or throws.
- Assessment criteria: Demonstrate recall of typed functions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Parameters; return types; default values.

#### `4.3.2` Closures, capture, and callable patterns

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use closures and `use` to capture outer variables. Also: Pass functions as values for map/filter style work.
- Practical exercise: Write a callback that captures a threshold with `use` and filters a list. Then: Transform a list of records with `array_map` and keep only valid rows.
- Assessment criteria: Demonstrate recall of PHP closures; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.3.1`, `1.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Closure; `use`; by-value vs by-reference capture.; Callable; `array_map`; `array_filter`.

### `4.4` OOP Fundamentals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.4.1` Classes and objects in PHP

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Declare a PHP class, construct objects, and call methods.
- Practical exercise: Implement a small PHP class with a constructor and one method.
- Assessment criteria: Demonstrate recall of PHP classes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.3`, `1.6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: class; constructor; `$this`; visibility preview.

#### `4.4.2` Visibility and encapsulation

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use public, protected, and private members deliberately.
- Practical exercise: Hide internal state behind private properties and a public method.
- Assessment criteria: Demonstrate recall of visibility; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: public; protected; private; getters when needed.

#### `4.4.3` Constructors and invariants

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Enforce object invariants in the constructor.
- Practical exercise: Reject construction of an account with a negative opening balance.
- Assessment criteria: Demonstrate recall of invariants; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Constructor validation; invariant.

### `4.5` Inheritance & Interfaces

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.5.1` Inheritance in PHP

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Extend a PHP class and override a method.
- Practical exercise: Create a subclass that overrides a method and calls the parent.
- Assessment criteria: Demonstrate recall of PHP inheritance; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.4`, `1.6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: extends; parent::; override.

#### `4.5.2` Interfaces

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Define an interface and implement it in more than one class.
- Practical exercise: Write two implementations of a `Logger` interface and a caller that accepts either.
- Assessment criteria: Demonstrate recall of interfaces; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: interface; implements; polymorphic call.

#### `4.5.3` Abstract classes versus interfaces

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose an abstract class or an interface for a stated design.
- Practical exercise: Decide which tool fits a payment-provider contract and justify the choice.
- Assessment criteria: Demonstrate recall of abstract versus interface; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: abstract class; shared code vs contract.

### `4.6` Composer

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.6.1` Composer packages and autoloading

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Install a package with Composer and autoload project classes.
- Practical exercise: Add a PSR-4 autoload rule and load a project class without a manual require.
- Assessment criteria: Demonstrate recall of Composer autoload; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.1`, `4.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: composer.json; vendor; PSR-4 autoload.

#### `4.6.2` Version constraints and project scripts

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Read and write Composer version constraints. Also: Run project scripts for lint or tests through Composer.
- Practical exercise: Explain the difference between `composer install` and `composer update`. Then: Add a Composer script that runs the project's test command.
- Assessment criteria: Demonstrate recall of version constraints; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Semantic versions; lock file; update vs install.; composer scripts; reproducible commands.

### `4.7` Dependency Injection

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.7.1` Dependency injection basics

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Pass collaborators into a class instead of constructing them inside it.
- Practical exercise: Refactor a class that constructs its own mailer so the mailer is injected.
- Assessment criteria: Demonstrate recall of constructor injection; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Constructor injection; collaborator; hard-coded new.

#### `4.7.2` Containers at a practical level

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain what a DI container resolves and why a class should not fetch everything from it.
- Practical exercise: Identify one service-locator call and rewrite it as constructor injection.
- Assessment criteria: Demonstrate recall of container versus locator; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Container; resolve; service locator smell.

#### `4.7.3` Testing with substitutes

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Replace an injected dependency with a test double.
- Practical exercise: Unit-test a service with a fake repository.
- Assessment criteria: Demonstrate recall of test doubles; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.7.2`
- Recommended prerequisites: `10.2`
- Preview / cross-reference: none
- Core concepts: Fake; stub; unit boundary.

### `4.8` Design Patterns

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.8.1` Recognising common patterns

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Identify factory, strategy, adapter, and decorator in existing code.
- Practical exercise: Label three short snippets with the pattern they use.
- Assessment criteria: Demonstrate recall of pattern recognition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.5`, `4.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Factory; strategy; adapter; decorator.

#### `4.8.2` Applying one pattern to a boundary

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Apply a single pattern to isolate an external dependency.
- Practical exercise: Wrap a third-party mail API behind an application interface.
- Assessment criteria: Demonstrate recall of pattern application; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Adapter boundary; strategy swap.

#### `4.8.3` When not to add a pattern

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Reject a pattern that adds indirection without a current need.
- Practical exercise: Review a tiny script that introduced three factories and simplify it.
- Assessment criteria: Demonstrate recall of pattern restraint; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.8.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: YAGNI; indirection cost.

### `4.9` WordPress Internals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.9.1` WordPress request and hook model

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain how WordPress loads plugins and fires actions and filters.
- Practical exercise: Register one action and one filter and describe when each runs.
- Assessment criteria: Demonstrate recall of hooks; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.4`, `4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Plugin load; action; filter; hook priority.

#### `4.9.2` Data access with WordPress APIs

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Read and write WordPress data through official APIs rather than raw SQL where possible.
- Practical exercise: Fetch published posts with an official query API and escape output.
- Assessment criteria: Demonstrate recall of WordPress data APIs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.9.1`, `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: WP_Query or equivalent; sanitise; escape.

#### `4.9.3` Plugin boundaries and safety

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Keep plugin code from leaking globals, unsanitised input, or unescaped output.
- Practical exercise: Review a short plugin snippet and mark missing sanitise/escape/capability checks.
- Assessment criteria: Demonstrate recall of plugin safety; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: `4.11`
- Core concepts: Nonce preview; sanitise; escape; capability check preview.

### `4.10` Laravel Concepts

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.10.1` Laravel request lifecycle

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe routing, middleware, controller, and response in Laravel.
- Practical exercise: Trace one request from route to controller to JSON response.
- Assessment criteria: Demonstrate recall of Laravel lifecycle; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.7`, `4.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Route; middleware; controller; response.

#### `4.10.2` Service container and providers

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Bind an interface in the container and resolve it in a controller.
- Practical exercise: Bind a repository interface and inject it into a controller.
- Assessment criteria: Demonstrate recall of Laravel container; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.10.1`, `4.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Binding; provider; constructor resolution.

#### `4.10.3` Eloquent and migrations at a survey level

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain Eloquent models and migrations as Laravel's data path.
- Practical exercise: Write a migration for one table and a model that reads it.
- Assessment criteria: Demonstrate recall of Eloquent survey; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.10.2`, `3.12`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Model; migration; mass assignment caution.

### `4.11` Security & Performance

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `4.11.1` Injection, XSS, validation, and output encoding

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Validate input and escape output for the destination context.
- Practical exercise: Fix a snippet that concatenates request input into SQL and HTML.
- Assessment criteria: Demonstrate recall of input and output safety; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.1`, `4.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Validate; sanitise; escape; SQL injection.

#### `4.11.2` Authentication and session safety in PHP apps

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Protect authenticated actions with sessions, CSRF tokens, and capability checks.
- Practical exercise: Add a CSRF check and a capability check to a state-changing form handler.
- Assessment criteria: Demonstrate recall of session safety; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.11.1`
- Recommended prerequisites: `6.3`
- Preview / cross-reference: none
- Core concepts: Session; CSRF; capability/authorisation.

#### `4.11.3` PHP performance basics

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Identify N+1 queries, missing caches, and expensive work in a request.
- Practical exercise: Find an N+1 loop in a short listing page and propose a fix.
- Assessment criteria: Demonstrate recall of PHP performance; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.11.2`, `3.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: N+1; opcode cache; request-time work.

### `5.1` Python Runtime

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `5.1.1` Python execution model

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe how Python runs a module, including import and `__name__`.
- Practical exercise: Split a script into importable functions and a main guard.
- Assessment criteria: Demonstrate recall of module execution; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Interpreter; module; import; `__name__ == '__main__'`.

#### `5.1.2` Errors and tracebacks

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Read a traceback and locate the failing frame.
- Practical exercise: Read a three-frame traceback and name the failing function and cause.
- Assessment criteria: Demonstrate recall of tracebacks; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.1.1`
- Recommended prerequisites: `5.5.1`
- Preview / cross-reference: none
- Core concepts: Exception; traceback; raise.

### `5.2` Variables & Memory

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `5.2.1` Names, mutability, copying, and identity

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Distinguish a name binding from the object it refers to, including mutable defaults. Also: Predict aliasing and choose shallow or deep copy.
- Practical exercise: Fix a function that uses a mutable default list. Then: Show that `b = a` aliases a list, then make an independent copy.
- Assessment criteria: Demonstrate recall of mutability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.1`, `1.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Binding; mutable vs immutable; default argument pitfall.; Alias; copy; deepcopy.

#### `5.2.2` Core collections

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose list, tuple, dict, or set for a stated task.
- Practical exercise: Pick a collection for ordered items, unique tags, and id lookup.
- Assessment criteria: Demonstrate recall of collection choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: list; tuple; dict; set.

### `5.3` Functions & Closures

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `5.3.1` Functions, arguments, and returns

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write Python functions with clear arguments, defaults, and returns.
- Practical exercise: Write a function with a keyword-only option and a documented return value.
- Assessment criteria: Demonstrate recall of Python functions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: def; positional/keyword; return; None.

#### `5.3.2` Scope and closures in Python

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use LEGB scope and closures, including the late-binding loop pitfall.
- Practical exercise: Fix a list of lambdas that all see the last loop value.
- Assessment criteria: Demonstrate recall of Python closures; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.3.1`, `1.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: LEGB; closure; late binding.

#### `5.3.3` Iterators, generators, and functional tools

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use comprehensions, generators, and map/filter style tools appropriately.
- Practical exercise: Write a generator that yields parsed rows from an iterable of lines.
- Assessment criteria: Demonstrate recall of iteration tools; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Comprehension; generator; yield; map/filter.

### `5.4` OOP Fundamentals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `5.4.1` Python classes and instances

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Define a class, initialise instance state, and call methods.
- Practical exercise: Implement a small class with initial state and one method.
- Assessment criteria: Demonstrate recall of Python classes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.3`, `1.6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: class; `__init__`; self; instance attributes.

#### `5.4.2` Encapsulation and properties

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Hide internal state and expose a property when validation is needed.
- Practical exercise: Add a property that rejects a negative quantity.
- Assessment criteria: Demonstrate recall of properties; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Underscore convention; property; validation.

#### `5.4.3` Inheritance and composition in Python

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose inheritance or composition for a Python design.
- Practical exercise: Implement two collaborators by composition rather than a deep subclass tree.
- Assessment criteria: Demonstrate recall of Python composition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.4.2`, `1.6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Inheritance; composition; duck typing.

### `5.5` Packages & Virtual Environments

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `5.5.1` Interpreter version and virtual environments

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Create a venv, install packages into it, and run the project interpreter. Also: Explain why a project pins a Python version and isolated environment.
- Practical exercise: Create a venv and show that `python -c` uses that environment. Then: Show which interpreter a project uses and why that matters for CI.
- Assessment criteria: Demonstrate recall of venv use; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: venv; activate; pip; interpreter path.; Interpreter version; venv preview; PATH.

#### `5.5.2` Dependency files

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Record direct dependencies and explain lock or pin files.
- Practical exercise: Write a minimal dependency file and install from it in a fresh venv.
- Assessment criteria: Demonstrate recall of dependency files; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: requirements or pyproject; pins; install from file.

#### `5.5.3` Package layout

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Lay out an importable package rather than a pile of scripts.
- Practical exercise: Move two modules into a package and import them from a test.
- Assessment criteria: Demonstrate recall of package layout; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Package; module; import path.

### `5.6` AsyncIO

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `5.6.1` Async versus sync I/O

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain when asyncio helps and when it does not.
- Practical exercise: Identify which of three tasks is I/O-bound and a candidate for async.
- Assessment criteria: Demonstrate recall of async suitability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.3`, `1.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Coroutine; event loop; await; blocking call.

#### `5.6.2` Writing and awaiting coroutines

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write async functions and await concurrent I/O.
- Practical exercise: Fetch two URLs concurrently with `asyncio.gather` or equivalent fakes.
- Assessment criteria: Demonstrate recall of await and gather; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: async def; await; gather.

#### `5.6.3` Async pitfalls

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Spot blocking calls inside async code and unbounded task creation.
- Practical exercise: Find a `time.sleep` inside async code and replace it with a non-blocking wait.
- Assessment criteria: Demonstrate recall of async pitfalls; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Blocking library; task leak; timeout.

### `5.7` Testing

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `5.7.1` Unit tests with pytest

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write a focused unit test for a pure function.
- Practical exercise: Write tests for a function, including one failing edge case that you then fix.
- Assessment criteria: Demonstrate recall of unit tests; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: pytest; arrange/act/assert; failure output.

#### `5.7.2` Fixtures and isolation

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use fixtures to set up isolated test data.
- Practical exercise: Replace duplicated setup with a fixture and keep tests independent.
- Assessment criteria: Demonstrate recall of fixtures; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Fixture; scope; isolation.

#### `5.7.3` Integration tests for I/O boundaries

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write an integration test that hits a real or local database/HTTP boundary.
- Practical exercise: Write one API or repository integration test and explain what it proves.
- Assessment criteria: Demonstrate recall of integration tests; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: `5.8`
- Core concepts: Integration test; test database; HTTP client.

### `5.8` FastAPI

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `5.8.1` FastAPI routes and validation

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Define a route with request and response models.
- Practical exercise: Create a POST endpoint that rejects a missing required field.
- Assessment criteria: Demonstrate recall of route validation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.5`, `5.7`
- Recommended prerequisites: `6.2`
- Preview / cross-reference: none
- Core concepts: Path operation; Pydantic model; status code.

#### `5.8.2` Dependencies and boundaries

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Inject database or auth dependencies into route handlers.
- Practical exercise: Move database access behind a dependency and keep the handler thin.
- Assessment criteria: Demonstrate recall of FastAPI dependencies; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.8.1`, `4.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Depends; repository boundary; settings.

#### `5.8.3` API tests for FastAPI

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Test a FastAPI app with the test client.
- Practical exercise: Write tests for one success path and one validation failure.
- Assessment criteria: Demonstrate recall of API tests; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.8.2`, `5.7.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: TestClient; status; JSON body.

### `5.9` Production Python

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `5.9.1` Configuration and secrets

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Load configuration from the environment and keep secrets out of source.
- Practical exercise: Load a required setting from the environment and fail if it is absent.
- Assessment criteria: Demonstrate recall of configuration; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.8`, `5.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Environment; settings object; missing secret.

#### `5.9.2` Logging and health

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Emit structured logs and a health endpoint.
- Practical exercise: Add a health route and a log line for one failed request.
- Assessment criteria: Demonstrate recall of logging and health; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.9.1`
- Recommended prerequisites: none
- Preview / cross-reference: `10.4`
- Core concepts: Logger; request id; health route.

#### `5.9.3` Packaging for deployment

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Prepare the app to run under a production server and container later.
- Practical exercise: Document the production start command and how it differs from local reload.
- Assessment criteria: Demonstrate recall of production start; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: `8.1`
- Core concepts: ASGI server; process; container preview.

### `6.1` HTTP Fundamentals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.1.1` HTTP messages

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Identify method, URL, headers, and body in a request and response.
- Practical exercise: Label the parts of a sample GET and POST exchange.
- Assessment criteria: Demonstrate recall of HTTP messages; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Request; response; headers; body.

#### `6.1.2` Methods, status codes, and safety

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose methods and status codes, including safe and idempotent methods.
- Practical exercise: Pick status codes for created, validation failure, missing resource, and server error.
- Assessment criteria: Demonstrate recall of methods and status; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: GET/POST/PUT/PATCH/DELETE; 2xx/4xx/5xx; idempotency.

#### `6.1.3` Headers, content types, and caching hints

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use content type, auth, and cache headers correctly.
- Practical exercise: Write request headers for a JSON POST and explain one cache header on a GET.
- Assessment criteria: Demonstrate recall of HTTP headers; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Content-Type; Authorization; Cache-Control preview.

### `6.2` REST APIs

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.2.1` Resource-oriented API design

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Model resources and URLs for a small domain.
- Practical exercise: Design URLs for customers and orders.
- Assessment criteria: Demonstrate recall of resource design; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Resource; collection; identifier; nested resource caution.

#### `6.2.2` Validation, errors, and pagination

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Return consistent validation errors and paginated lists.
- Practical exercise: Specify the JSON error body and list-page shape for one endpoint.
- Assessment criteria: Demonstrate recall of errors and pagination; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.2.1`, `3.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: 400 vs 422; error body; page/limit or cursor.

#### `6.2.3` Idempotency and versioning

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Make retried writes safe and evolve the API without breaking clients.
- Practical exercise: Design a create-order retry that does not insert twice.
- Assessment criteria: Demonstrate recall of idempotent writes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Idempotency key; PUT vs POST; versioning.

### `6.3` Authentication

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.3.1` Authentication versus authorisation

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Separate who the caller is from what the caller may do.
- Practical exercise: Give one example of failed authentication and one of failed authorisation.
- Assessment criteria: Demonstrate recall of authN versus authZ; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: AuthN; AuthZ; principal.

#### `6.3.2` Credential and token authentication

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Authenticate an API caller with a key, session, or token.
- Practical exercise: Protect one route and show the unauthenticated response.
- Assessment criteria: Demonstrate recall of API authentication; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: API key; bearer token; 401.

#### `6.3.3` Password and secret handling

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Store password hashes and keep secrets out of logs and source.
- Practical exercise: Review a login snippet and mark any plaintext password or logged secret.
- Assessment criteria: Demonstrate recall of credential handling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hash; salt; secret storage.

### `6.4` Authorization

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.4.1` Permissions and roles

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Model roles or permissions for a small API.
- Practical exercise: Define who may read and who may delete an order.
- Assessment criteria: Demonstrate recall of roles and permissions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Role; permission; least privilege.

#### `6.4.2` Enforcing authorisation on each request

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Check authorisation in the handler or middleware for every protected action.
- Practical exercise: Add an object-level check so a user cannot read another user's order.
- Assessment criteria: Demonstrate recall of request enforcement; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: 403; object-level check; deny by default.

#### `6.4.3` Authorisation failures and auditing

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Fail closed and record denied attempts.
- Practical exercise: Describe the response and log line for a denied delete.
- Assessment criteria: Demonstrate recall of fail closed; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Fail closed; audit log.

### `6.5` Sessions & Cookies

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.5.1` Server sessions

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Create a server session and associate it with a browser cookie.
- Practical exercise: Describe login, session create, and logout for a cookie session.
- Assessment criteria: Demonstrate recall of sessions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Session id; server store; expiry.

#### `6.5.2` Cookie attributes

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Set Secure, HttpOnly, SameSite, and expiry on session cookies.
- Practical exercise: Write the cookie attributes for a production session cookie and justify each.
- Assessment criteria: Demonstrate recall of cookie flags; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: HttpOnly; Secure; SameSite; expiry.

#### `6.5.3` CSRF with cookie sessions

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Protect cookie-authenticated writes against CSRF.
- Practical exercise: Add a CSRF token check to a cookie-authenticated POST.
- Assessment criteria: Demonstrate recall of CSRF; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: CSRF token; SameSite; unsafe methods.

### `6.6` JWT

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.6.1` JWT structure and claims

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Read a JWT header, payload, and signature and name standard claims.
- Practical exercise: Decode a sample JWT payload and identify expiry and subject.
- Assessment criteria: Demonstrate recall of JWT claims; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Header; payload; signature; exp; sub.

#### `6.6.2` Issuing and validating tokens

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Validate signature, expiry, and audience before trusting claims.
- Practical exercise: List the validation steps for an incoming bearer token.
- Assessment criteria: Demonstrate recall of token validation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Signature check; expiry; audience/issuer.

#### `6.6.3` JWT trade-offs

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain revocation, storage, and size trade-offs versus server sessions.
- Practical exercise: Choose session or JWT for a browser app and an API client, with reasons.
- Assessment criteria: Demonstrate recall of JWT trade-offs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.6.2`, `6.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Revocation; storage; XSS/CSRF differences.

### `6.7` OAuth

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.7.1` OAuth and OIDC roles

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Name the resource owner, client, authorisation server, and resource server.
- Practical exercise: Label the four roles in a 'login with Entra' diagram.
- Assessment criteria: Demonstrate recall of OAuth roles; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.3`, `6.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Roles; authorisation code; client credentials overview.

#### `6.7.2` Authorisation code with PKCE

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe the authorisation-code flow with PKCE for a public client.
- Practical exercise: Order the PKCE steps from login redirect to API call.
- Assessment criteria: Demonstrate recall of PKCE flow; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Code; PKCE; redirect URI; token exchange.

#### `6.7.3` Scopes and consent

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Request the minimum scopes and explain consent.
- Practical exercise: Choose scopes for a read-only calendar client.
- Assessment criteria: Demonstrate recall of scopes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Scope; consent; least privilege.

### `6.8` Caching

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.8.1` When to cache

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Decide to cache only after a measured read bottleneck.
- Practical exercise: Given a profile, decide whether a cache is justified.
- Assessment criteria: Demonstrate recall of cache justification; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.2`, `3.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hit/miss; TTL; measured need.

#### `6.8.2` Cache-aside and invalidation

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Implement cache-aside and explain invalidation on write.
- Practical exercise: Describe read and write paths for a cached product lookup.
- Assessment criteria: Demonstrate recall of cache-aside; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cache-aside; TTL; invalidate on write.

#### `6.8.3` HTTP cache and CDN

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use HTTP cache headers or a CDN for public static content.
- Practical exercise: Choose application cache vs CDN for a public image and a private order list.
- Assessment criteria: Demonstrate recall of HTTP cache; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.8.2`, `6.1.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cache-Control; ETag; CDN.

### `6.9` Message Queues

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.9.1` Why queues exist

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain when work should leave the request path and enter a queue.
- Practical exercise: Pick three tasks that belong on a queue and one that should stay synchronous.
- Assessment criteria: Demonstrate recall of queue purpose; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Producer; queue; consumer; async boundary.

#### `6.9.2` Delivery, retry, and idempotent consumers

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Design a consumer that can see the same message twice.
- Practical exercise: Write the consumer rule for processing an order-created message twice.
- Assessment criteria: Demonstrate recall of idempotent consume; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.9.1`, `6.2.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Ack; retry; idempotent handler.

#### `6.9.3` Dead letters and poison messages

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Move repeatedly failing messages to a dead-letter path and monitor it.
- Practical exercise: Describe what happens after N failed deliveries and how an operator reprocesses.
- Assessment criteria: Demonstrate recall of dead letters; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Dead letter; poison; reprocess runbook.

### `6.10` Event-Driven Architecture

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `6.10.1` Events versus commands

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Distinguish an event that happened from a command that requests work.
- Practical exercise: Classify four messages as events or commands.
- Assessment criteria: Demonstrate recall of events versus commands; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Event; command; publisher; subscriber.

#### `6.10.2` Publish after commit

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Publish an event only after the database write commits, or use an outbox.
- Practical exercise: Describe the failure if an event is published before commit, and the outbox fix.
- Assessment criteria: Demonstrate recall of outbox; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.10.1`, `3.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Transactional outbox; publish-after-commit.

#### `6.10.3` Event-driven failure handling

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Handle duplicate, late, and out-of-order events.
- Practical exercise: Design a subscriber that ignores a duplicate event id.
- Assessment criteria: Demonstrate recall of event failure handling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.10.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Duplicate; ordering; compensating action.

### `7.1` Scalability

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `7.1.1` Performance versus scalability

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Distinguish making one request faster from handling more concurrent load.
- Practical exercise: Classify three changes as performance or scalability work.
- Assessment criteria: Demonstrate recall of performance versus scale; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `2.1`, `6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Latency; throughput; scalability.

#### `7.1.2` Bottlenecks and measurement

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Find the limiting resource before adding components.
- Practical exercise: Given a simple profile, name the bottleneck and one matching fix.
- Assessment criteria: Demonstrate recall of bottleneck identification; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: CPU; I/O; database; queue; profile.

#### `7.1.3` Vertical and horizontal scale

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose scale-up or scale-out and name the state constraint.
- Practical exercise: Explain why sticky in-memory sessions block horizontal scale.
- Assessment criteria: Demonstrate recall of scale-out constraint; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.1.2`, `6.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Vertical; horizontal; stateless instance.

### `7.2` Load Balancing

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `7.2.1` Load balancer role

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain how a load balancer distributes requests across instances.
- Practical exercise: Draw client → balancer → two app instances and mark a failed instance.
- Assessment criteria: Demonstrate recall of balancer role; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Listener; backend pool; health check.

#### `7.2.2` Health checks and draining

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use health checks and connection draining during deploy or failure.
- Practical exercise: Describe what happens to in-flight requests when an instance is removed.
- Assessment criteria: Demonstrate recall of health and drain; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Liveness; readiness; drain.

#### `7.2.3` Session affinity trade-offs

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain sticky sessions and why external session state is preferred.
- Practical exercise: Recommend affinity or shared session store for a stated app and justify it.
- Assessment criteria: Demonstrate recall of affinity trade-off; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.2.2`, `6.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sticky session; external store.

### `7.3` Distributed Systems

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `7.3.1` What makes a system distributed

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Identify independent processes that communicate over a network.
- Practical exercise: List three failure modes that a single process does not have.
- Assessment criteria: Demonstrate recall of distributed failure; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.1`, `6.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Node; network; partial failure.

#### `7.3.2` Time, clocks, and ordering

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain why wall clocks are unreliable for ordering events across nodes.
- Practical exercise: Describe a retry that creates a duplicate write and one defence.
- Assessment criteria: Demonstrate recall of time and retries; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Timeout; clock skew; duplicate request.

#### `7.3.3` Consistency choices

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose stronger or eventual consistency for a stated operation.
- Practical exercise: Pick a consistency need for account balance and for a like counter.
- Assessment criteria: Demonstrate recall of consistency choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.3.2`, `3.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Strong consistency; eventual consistency; read-your-writes.

### `7.4` CAP Theorem

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `7.4.1` CAP terms

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Define consistency, availability, and partition tolerance in CAP.
- Practical exercise: Explain why a partitioned system must choose C or A for a given operation.
- Assessment criteria: Demonstrate recall of CAP terms; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: C; A; P; partition.

#### `7.4.2` CP, AP, and CAP limits

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Classify a design as preferring consistency or availability during a partition. Also: State what CAP does not say about latency or normal operation.
- Practical exercise: Classify a payment ledger and a social feed during a partition. Then: Correct a claim that 'we chose CA' for a networked system.
- Assessment criteria: Demonstrate recall of CP versus AP; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: CP; AP; rejected writes vs stale reads.; Normal operation; latency; PACELC mention.

### `7.5` Reliability Patterns

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `7.5.1` Timeouts and retries

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Set timeouts and retry only idempotent operations.
- Practical exercise: Write a retry policy for a GET and explain why a non-idempotent POST is different.
- Assessment criteria: Demonstrate recall of timeouts and retries; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `6.1.2`, `7.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Timeout; retry; backoff; idempotency.

#### `7.5.2` Circuit breaking and bulkheads

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Stop calling a failing dependency and isolate resource pools.
- Practical exercise: Describe open/half-open/closed behaviour for one downstream API.
- Assessment criteria: Demonstrate recall of circuit breaker; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Circuit breaker; bulkhead; fallback.

#### `7.5.3` Backpressure and rate limits

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Shed or slow load when a system is saturated.
- Practical exercise: Choose a response when an API exceeds its rate limit.
- Assessment criteria: Demonstrate recall of backpressure; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.5.2`, `6.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: 429; Retry-After; queue bound.

### `7.6` Service Boundaries

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `7.6.1` Module and service boundaries

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Draw a boundary around a cohesive capability.
- Practical exercise: Split a small app into modules and name what each owns.
- Assessment criteria: Demonstrate recall of boundaries; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `4.7`, `7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cohesion; coupling; modular monolith.

#### `7.6.2` Sync versus async boundaries

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose a synchronous call or an event at a boundary.
- Practical exercise: Decide whether checkout should call billing synchronously or emit an event.
- Assessment criteria: Demonstrate recall of boundary communication; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.6.1`, `6.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sync call; event; ownership of data.

#### `7.6.3` When not to split services

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Keep a modular monolith until independent deployability is worth the cost.
- Practical exercise: Write a short ADR note for staying one deployable application.
- Assessment criteria: Demonstrate recall of monolith decision; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Modular monolith; premature split; ADR.

### `7.7` High-Level Architecture Design

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `7.7.1` Requirements and constraints

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Turn a problem statement into functional needs, quality needs, and constraints.
- Practical exercise: Write requirements for a small order API, including latency and auth constraints.
- Assessment criteria: Demonstrate recall of requirements; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Functional; quality attribute; constraint.

#### `7.7.2` High-level design and diagrams

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Produce a context diagram and name the main components.
- Practical exercise: Draw a C4-style context for the portfolio app and its users.
- Assessment criteria: Demonstrate recall of context diagram; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.7.1`, `7.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Context diagram; component; data store.

#### `7.7.3` Trade-offs and ADRs

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Record one architecture decision with context, choice, and consequences.
- Practical exercise: Write an ADR for one real choice, such as modular monolith or store selection.
- Assessment criteria: Demonstrate recall of ADR; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `7.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: ADR; trade-off; consequence.

### `8.1` Docker

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `8.1.1` Images and Dockerfiles

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write a Dockerfile that builds a runnable application image.
- Practical exercise: Write a Dockerfile for the Python API and explain each instruction.
- Assessment criteria: Demonstrate recall of Dockerfile; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Dockerfile; layer; image; tag.

#### `8.1.2` Build context and image hygiene

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Keep secrets and junk out of the image and use a small base where practical.
- Practical exercise: Add a dockerignore and show that `.env` is not copied into the image.
- Assessment criteria: Demonstrate recall of image hygiene; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: .dockerignore; secret; non-root preview.

#### `8.1.3` Running and inspecting containers

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Run a container, map a port, and read logs.
- Practical exercise: Run the image, hit the health endpoint, and show the container logs.
- Assessment criteria: Demonstrate recall of container run; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: docker run; port; logs; exec.

### `8.2` Containers

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `8.2.1` Containers versus virtual machines

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain what a container isolates and what it shares with the host.
- Practical exercise: Compare a VM and a container for isolation and startup.
- Assessment criteria: Demonstrate recall of container isolation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Namespace; cgroup; shared kernel.

#### `8.2.2` Compose for local dependencies

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Run the app plus database with Compose.
- Practical exercise: Write a Compose file for API + database and start it.
- Assessment criteria: Demonstrate recall of Compose; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.2.1`, `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Compose file; service; network; volume.

#### `8.2.3` Container networking and volumes

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Connect containers and persist data outside the container filesystem.
- Practical exercise: Show that database data survives container recreation when a volume is used.
- Assessment criteria: Demonstrate recall of volumes and networks; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Service DNS; volume; ephemeral filesystem.

### `8.3` Azure Fundamentals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `8.3.1` Cloud concepts

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain regions, availability, shared responsibility, and consumption billing.
- Practical exercise: Assign three duties to the customer and three to the cloud provider.
- Assessment criteria: Demonstrate recall of cloud concepts; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Region; AZ; shared responsibility; OpEx.

#### `8.3.2` Azure resource hierarchy

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Place resources in subscription, resource group, and region.
- Practical exercise: Propose a resource-group and tag scheme for a lab environment.
- Assessment criteria: Demonstrate recall of resource hierarchy; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Subscription; resource group; region; tag.

#### `8.3.3` Core Azure services map

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Name the Azure services this roadmap uses and what each is for.
- Practical exercise: Match five roadmap needs to Azure services.
- Assessment criteria: Demonstrate recall of service map; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Container Apps; Key Vault; managed DB; Monitor; identity.

### `8.4` Azure Identity

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `8.4.1` Entra ID and identities

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Distinguish user, app, and managed identities.
- Practical exercise: Identify which identity a Container App should use to read Key Vault.
- Assessment criteria: Demonstrate recall of identity types; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.3`, `6.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Entra ID; app registration; managed identity.

#### `8.4.2` RBAC and least privilege

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Assign the minimum role on the minimum scope.
- Practical exercise: Choose a role and scope for an app that only reads one Key Vault secret.
- Assessment criteria: Demonstrate recall of RBAC; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Role; scope; least privilege.

#### `8.4.3` Managed identity versus secrets

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Prefer managed identity over stored connection secrets where the service supports it.
- Practical exercise: Replace a stored storage key with managed identity in a design note.
- Assessment criteria: Demonstrate recall of managed identity; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Managed identity; Key Vault; secret rotation.

### `8.5` Azure Functions

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `8.5.1` When Functions fit, and their limits

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain when a small event-triggered function is appropriate. Also: Name cold start, timeout, and local-dev limits.
- Practical exercise: Choose Function vs API for a webhook that writes one queue message. Then: Reject Functions for a long-running API and justify Container Apps instead.
- Assessment criteria: Demonstrate recall of function fit; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.3`, `6.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Trigger; binding; short-lived compute.; Cold start; timeout; local tooling.

#### `8.5.2` Triggers, bindings, and state

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Configure a trigger and keep durable state outside the function instance.
- Practical exercise: Describe a queue-triggered function that writes to the system of record.
- Assessment criteria: Demonstrate recall of triggers and state; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: HTTP/queue trigger; output binding; external state.

### `8.6` Azure Container Apps

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `8.6.1` Container Apps hosting model

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain revisions, ingress, and scale for Container Apps.
- Practical exercise: Describe how a new image becomes a new revision.
- Assessment criteria: Demonstrate recall of Container Apps model; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.2`, `8.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Environment; revision; ingress; replica.

#### `8.6.2` Deploying the API container

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Deploy the existing image and reach its health endpoint.
- Practical exercise: Write the deploy steps from image build to a reachable URL.
- Assessment criteria: Demonstrate recall of container deploy; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.6.1`, `8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Registry; deploy; health.

#### `8.6.3` Configuration, secrets, and scale

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Inject configuration and secrets without baking them into the image.
- Practical exercise: Show where the database connection is configured for Container Apps.
- Assessment criteria: Demonstrate recall of runtime config; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.6.2`, `8.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Env; secret ref; min/max replicas.

### `8.7` Azure AI Search

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `8.7.1` Search versus database lookup

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain when a search index is needed instead of SQL equality lookup.
- Practical exercise: Choose SQL vs search for 'order by id' and 'documents about refunds'.
- Assessment criteria: Demonstrate recall of search versus SQL; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `3.1`
- Recommended prerequisites: none
- Preview / cross-reference: `9.5`
- Core concepts: Inverted index; relevance; filter.

#### `8.7.2` Azure AI Search index basics

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe documents, fields, and a query against an index.
- Practical exercise: Design fields for a document index with source and permission metadata.
- Assessment criteria: Demonstrate recall of index shape; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Index; field; query; filter.

#### `8.7.3` Search in the application path

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Place search behind the API and keep the system of record elsewhere.
- Practical exercise: Describe how a document update reaches the search index.
- Assessment criteria: Demonstrate recall of search refresh; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.7.2`, `3.1.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Indexer/refresh; system of record; stale index.

### `8.8` Infrastructure as Code

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `8.8.1` Why infrastructure as code

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain why environments should be declared, not clicked, after the first manual deploy.
- Practical exercise: List three resources that should be in code rather than portal-only.
- Assessment criteria: Demonstrate recall of IaC purpose; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Declarative; drift; repeatable environment.

#### `8.8.2` Terraform state and plan

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Read a plan and explain state as the record of managed resources.
- Practical exercise: Interpret a plan that creates two resources and changes one.
- Assessment criteria: Demonstrate recall of plan and state; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: State; plan; apply; destroy caution.

#### `8.8.3` Modules and environment split

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Separate lab and later environments without copying untracked portal changes.
- Practical exercise: Propose variables for resource group name and replica count.
- Assessment criteria: Demonstrate recall of environment split; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `8.8.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Variable; environment; module.

### `9.1` LLM Fundamentals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.1.1` What an LLM does

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe an LLM as a next-token model with a context window, not a database.
- Practical exercise: Explain why a model can invent a policy number that is not in the prompt.
- Assessment criteria: Demonstrate recall of LLM limits; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Token; context window; completion; hallucination.

#### `9.1.2` Prompts, tokens, and cost

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Estimate how prompt and completion length affect latency and cost.
- Practical exercise: Compare two prompts and say which is likely cheaper and why.
- Assessment criteria: Demonstrate recall of token cost; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Input tokens; output tokens; latency; cost.

#### `9.1.3` Model hosting and quotas

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Name where the model runs and which quota or identity limits apply.
- Practical exercise: List the hosting choice, identity method, and one quota risk for this system.
- Assessment criteria: Demonstrate recall of model hosting; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.1.2`, `8.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hosted model; quota; managed identity.

### `9.2` Prompt Engineering

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.2.1` Instruction and context design

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write a prompt that separates system instructions, user input, and retrieved context.
- Practical exercise: Rewrite a prompt so retrieved documents cannot override the system rules.
- Assessment criteria: Demonstrate recall of prompt structure; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: System prompt; user content; context block.

#### `9.2.2` Few-shot and output constraints

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Constrain output format and use examples when the task needs a stable shape.
- Practical exercise: Write a prompt that requires a JSON object with two named fields.
- Assessment criteria: Demonstrate recall of output constraints; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Few-shot; JSON/schema; refusal.

#### `9.2.3` Prompt failure modes

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Diagnose vague instructions, missing context, and over-long prompts.
- Practical exercise: Take a failing prompt and name the missing constraint or evidence.
- Assessment criteria: Demonstrate recall of prompt failures; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Ambiguity; missing evidence; context overflow.

### `9.3` Document Preparation

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.3.1` Cleaning source documents

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Drop empty and duplicate documents and keep source metadata.
- Practical exercise: Clean a small document set and list what was dropped and why.
- Assessment criteria: Demonstrate recall of document cleaning; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.1`, `3.13`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Empty; duplicate; source metadata.

#### `9.3.2` Chunking for retrieval

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Chunk text so each piece fits the model and still means something.
- Practical exercise: Chunk one document two ways and compare which chunks would retrieve better.
- Assessment criteria: Demonstrate recall of chunking; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Chunk size; overlap; semantic boundary.

#### `9.3.3` Permissions metadata

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Carry document-level permission metadata into the prepared corpus.
- Practical exercise: Add permission fields to prepared chunks and describe the retrieval filter.
- Assessment criteria: Demonstrate recall of permission metadata; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.3.2`, `6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: ACL metadata; caller identity; filter at retrieval.

### `9.4` Embeddings

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.4.1` What an embedding represents

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain an embedding as a vector that places similar text nearby.
- Practical exercise: Explain why two paraphrases can be near each other in embedding space.
- Assessment criteria: Demonstrate recall of embeddings; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Vector; similarity; dimension.

#### `9.4.2` Creating and storing embeddings

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Embed chunks and store vectors with their source ids.
- Practical exercise: Describe the record stored for one chunk: id, text, vector, metadata.
- Assessment criteria: Demonstrate recall of embedding records; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Embedding model; store; source id.

#### `9.4.3` Embedding limits

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Name domain, language, and model-mismatch limits.
- Practical exercise: Explain what happens if the query uses a different embedding model from the index.
- Assessment criteria: Demonstrate recall of embedding limits; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Model mismatch; domain shift; re-embed on model change.

### `9.5` Vector Search

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.5.1` Similarity search

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Retrieve top-k chunks by vector similarity and apply filters.
- Practical exercise: Run or simulate a top-3 retrieval and explain why a filter removed one hit.
- Assessment criteria: Demonstrate recall of top-k search; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Top-k; cosine/similarity; metadata filter.

#### `9.5.2` Keyword, vector, and hybrid search

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose keyword, vector, or hybrid retrieval for a stated query type.
- Practical exercise: Pick a retrieval mode for an order-id lookup and for a policy paraphrase.
- Assessment criteria: Demonstrate recall of retrieval mode; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.5.1`, `8.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Keyword; vector; hybrid.

#### `9.5.3` Search technology choice

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Compare Azure AI Search and PGVector at the decision level and record an ADR.
- Practical exercise: Write a short ADR choosing one search path for the portfolio app.
- Assessment criteria: Demonstrate recall of search ADR; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Managed search; in-database vectors; operational trade-off.

### `9.6` RAG

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.6.1` RAG pipeline

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe retrieve-then-generate and cite sources in the answer.
- Practical exercise: Trace one question through retrieval, prompt assembly, and a cited answer.
- Assessment criteria: Demonstrate recall of RAG pipeline; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.5`, `9.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Retrieve; augment prompt; generate; cite.

#### `9.6.2` Grounding and refusal

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Refuse or qualify an answer when retrieval does not support it.
- Practical exercise: Given empty retrieval, write the answer policy the system should follow.
- Assessment criteria: Demonstrate recall of grounded refusal; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Groundedness; citation; refusal.

#### `9.6.3` Index refresh and stale answers

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain how source updates reach the index and how stale citations happen.
- Practical exercise: Describe the path from a document edit to an updated cited answer.
- Assessment criteria: Demonstrate recall of index freshness; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.6.2`, `8.7.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Refresh; stale chunk; reindex.

### `9.7` Agent Design

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.7.1` Agent loop and tools

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe an agent that plans, calls tools, and observes results.
- Practical exercise: Trace one user request that needs a read-only tool call.
- Assessment criteria: Demonstrate recall of agent loop; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.6`, `5.8`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Plan; tool call; observation; stop condition.

#### `9.7.2` Tool least privilege

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Restrict tools to the minimum operations and require approval before writes.
- Practical exercise: Classify three tools as read or write and mark which need human approval.
- Assessment criteria: Demonstrate recall of tool privilege; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.7.1`, `6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Read-only tool; write interrupt; scope.

#### `9.7.3` State, checkpoints, and orchestration

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Keep agent state in a checkpoint store and distinguish agent orchestration from workflow tools such as n8n.
- Practical exercise: Name where conversation/agent state lives and what n8n should not replace.
- Assessment criteria: Demonstrate recall of agent state; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.7.2`, `6.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Checkpoint; state; LangGraph; workflow vs agent.

### `9.8` Evaluation

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.8.1` Labelled evaluation sets

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Build a small labelled set with expected sources or answer traits.
- Practical exercise: Write three labelled questions with expected sources.
- Assessment criteria: Demonstrate recall of labelled eval; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Label; expected source; pass/fail trait.

#### `9.8.2` Quality, safety, latency, and cost metrics

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Record retrieval hit, groundedness, safety, latency, tokens, and cost per question.
- Practical exercise: Design the output record for one eval question.
- Assessment criteria: Demonstrate recall of eval metrics; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Groundedness; safety case; p95; tokens; cost.

#### `9.8.3` CI evaluation gate

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Fail CI when eval thresholds are not met.
- Practical exercise: Specify the eval command and one threshold that would fail the pipeline.
- Assessment criteria: Demonstrate recall of eval gate; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.8.2`
- Recommended prerequisites: `10.3`
- Preview / cross-reference: none
- Core concepts: Threshold; CI command; regression.

### `9.9` AI Safety

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.9.1` Prompt injection

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Recognise direct and indirect prompt injection and apply a mitigation.
- Practical exercise: Write one injection attempt and the expected safe behaviour.
- Assessment criteria: Demonstrate recall of prompt injection; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.2`, `9.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Direct injection; indirect injection; delimiter/policy.

#### `9.9.2` Data leakage and secrets

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Keep secrets and other users' documents out of prompts and answers.
- Practical exercise: Review a prompt log and mark any secret or cross-user document.
- Assessment criteria: Demonstrate recall of data leakage; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.9.1`, `9.3.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Secret in prompt; cross-user retrieval; redaction.

#### `9.9.3` Audit and trust boundaries

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Log tool calls and document the trust boundary between user content and system prompts.
- Practical exercise: Write the security note: what an attacker could not do via the agent.
- Assessment criteria: Demonstrate recall of AI trust boundary; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.9.2`, `9.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Audit log; trust boundary; tool invocation.

### `9.10` MCP

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `9.10.1` MCP purpose and roles

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain MCP as a protocol for exposing tools and context to a model host.
- Practical exercise: Label host, MCP server, and one read-only tool in a small diagram.
- Assessment criteria: Demonstrate recall of MCP roles; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Host; server; tool; resource.

#### `9.10.2` A read-only MCP tool

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Expose one read-only tool and document its auth and scope.
- Practical exercise: Specify a tool that fetches document metadata and cannot write.
- Assessment criteria: Demonstrate recall of read-only MCP tool; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.10.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Read-only; auth; scope.

#### `9.10.3` MCP boundaries

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Keep write-capable operations off the MCP surface unless separately approved.
- Practical exercise: Reject an MCP tool that can delete documents and propose a safer alternative.
- Assessment criteria: Demonstrate recall of MCP write boundary; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `9.10.2`, `9.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Write surface; approval; least privilege.

### `10.1` Git Internals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `10.1.1` Commits, trees, and history

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain commits as snapshots and history as a graph of those snapshots.
- Practical exercise: Draw three commits on a branch and name what a commit points to.
- Assessment criteria: Demonstrate recall of commit graph; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Commit; tree; blob; parent.

#### `10.1.2` Branches, merges, and rebases

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose merge or rebase for a stated collaboration need.
- Practical exercise: Describe when you would merge a feature branch and when you would not rebase main.
- Assessment criteria: Demonstrate recall of merge versus rebase; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Branch; merge; rebase; published history.

#### `10.1.3` Undoing and inspecting history

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Use status, diff, log, and a safe undo for a local mistake.
- Practical exercise: Choose revert or reset for a bad commit that is already on main.
- Assessment criteria: Demonstrate recall of safe undo; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: diff; log; restore; revert vs reset.

### `10.2` Testing Strategies

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `10.2.1` Testing pyramid

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Place unit, integration, and contract tests at the right layer.
- Practical exercise: Assign three behaviours to the correct test layer.
- Assessment criteria: Demonstrate recall of test pyramid; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Unit; integration; contract; end-to-end caution.

#### `10.2.2` Debugging from evidence

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Reproduce a defect, read the failure, and change one thing at a time.
- Practical exercise: Take a failing test and write the debug steps to the root cause.
- Assessment criteria: Demonstrate recall of debug method; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Reproduce; isolate; verify fix.

#### `10.2.3` Acceptance tests before agents

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write acceptance or contract tests before asking a coding agent to implement a change.
- Practical exercise: Write one acceptance test for a feature and list one agent suggestion you would reject.
- Assessment criteria: Demonstrate recall of acceptance before agents; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Acceptance test; review diff; reject unsafe suggestion.

### `10.3` CI/CD

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `10.3.1` CI pipeline shape

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe build, test, and deploy stages on every change.
- Practical exercise: Sketch a pipeline that tests on pull request and deploys from main.
- Assessment criteria: Demonstrate recall of pipeline shape; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.2`, `10.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Workflow; job; trigger; artefact.

#### `10.3.2` OIDC, secrets, and secure deploy credentials

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Deploy to Azure with federated identity rather than a stored client secret.
- Practical exercise: Explain why a stored Azure client secret in GitHub is the weaker option.
- Assessment criteria: Demonstrate recall of OIDC deploy; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.3.1`, `8.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: OIDC; federated credential; no long-lived pipeline secret.

#### `10.3.3` Staging, rollback, and migrations

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Deploy to staging, smoke test, then production, with a rollback path.
- Practical exercise: Write the rollback step for a bad revision and where migrations run.
- Assessment criteria: Demonstrate recall of rollback; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.3.2`, `3.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Staging; smoke; rollback; migration step.

### `10.4` Observability

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `10.4.1` Logs, metrics, and traces

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Distinguish logs, metrics, and traces and say when each is used.
- Practical exercise: Choose the signal for 'error rate rose' versus 'this request was slow'.
- Assessment criteria: Demonstrate recall of three signals; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `5.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Log; metric; trace; correlation id.

#### `10.4.2` Health probes versus telemetry

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Separate platform health probes from Application Insights telemetry.
- Practical exercise: Explain why a healthy probe does not replace an error-rate alert.
- Assessment criteria: Demonstrate recall of probes versus telemetry; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.4.1`, `7.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Liveness; readiness; telemetry.

#### `10.4.3` Instrumentation in the app

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Add request logging and one metric or trace to the API.
- Practical exercise: Add a structured log line with request id for one endpoint.
- Assessment criteria: Demonstrate recall of instrumentation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Structured log; metric; trace span.

### `10.5` Monitoring & Incident Response

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `10.5.1` Alerts that mean something

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Create an alert on a user-facing symptom, not on every log line.
- Practical exercise: Propose one alert for API error rate and one signal that should not page.
- Assessment criteria: Demonstrate recall of useful alerts; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Symptom; threshold; noise.

#### `10.5.2` Incident response steps

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Follow detect, mitigate, diagnose, and recover for one broken dependency.
- Practical exercise: Write a short recovery note for a down database or search dependency.
- Assessment criteria: Demonstrate recall of incident steps; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Detect; mitigate; diagnose; recover.

#### `10.5.3` Runbooks and post-incident notes

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Leave a runbook and a short note of what changed after the incident.
- Practical exercise: Write a one-page runbook for the dependency you broke in `10.5.2`.
- Assessment criteria: Demonstrate recall of runbook; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `10.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Runbook; timeline; follow-up.

### `11.1` Data Literacy Fundamentals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.1.1` Data literacy as evidence-based reasoning

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain data literacy as reasoning about evidence, not only processing files.
- Practical exercise: Take a vague operational claim and list the data needed to support or reject it.
- Assessment criteria: Recall what data literacy is for; explain why a chart without a question is weak evidence; complete the exercise with only light prompting.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: `3.1` Data Composition; `11.15` Data Interpretation & Decision-Making
- Core concepts: Question; evidence; decision; limits of decorative charts.

#### `11.1.2` Turning questions into measurable questions

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Turn a business or engineering question into a measurable question with a population and time window.
- Practical exercise: Rewrite 'Are customers happy?' and 'Is the API slow?' as measurable questions.
- Assessment criteria: Recall the parts of a measurable question; explain why an unscoped question cannot be answered; complete the exercise with only light prompting.
- Required prerequisites: `11.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: `11.12` Metrics, KPIs & Measurement
- Core concepts: Metric; population; time window; answerable versus unanswerable questions.

### `11.2` Types of Data

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.2.1` Structured, semi-structured, and unstructured data

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Classify data by structure and say what operations fit each.
- Practical exercise: Classify five sample records and name a suitable store or tool.
- Assessment criteria: Demonstrate recall of data structure; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.1`, `3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Table; JSON; text/document.

#### `11.2.2` Quantitative and qualitative data

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Distinguish counts and measures from categories and narratives.
- Practical exercise: Choose a summary method for ticket counts and for free-text complaints.
- Assessment criteria: Demonstrate recall of data kind; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Quantitative; qualitative; categorical.

### `11.3` Data Sources & Collection

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.3.1` Primary and secondary sources

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Identify where data came from and whether it was collected for this question.
- Practical exercise: Evaluate whether a public dataset can answer an internal product question.
- Assessment criteria: Demonstrate recall of source fitness; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Primary; secondary; collection purpose.

#### `11.3.2` Collection bias and consent

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Spot collection methods that systematically miss people or events.
- Practical exercise: Name who is missing from an opt-in survey and how that skews the result.
- Assessment criteria: Demonstrate recall of collection bias; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sampling; missing population; consent.

### `11.4` Data Structures & Formats

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.4.1` Tables, documents, and events

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose a format for a dataset: table, document, or event stream.
- Practical exercise: Pick a format for daily sales, a product catalogue, and click events.
- Assessment criteria: Demonstrate recall of format choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.2`, `3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: CSV/table; JSON document; event.

#### `11.4.2` Schemas and identifiers

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Define fields, types, and stable identifiers.
- Practical exercise: Write a small schema for an orders extract.
- Assessment criteria: Demonstrate recall of schema; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Schema; id; type.

### `11.5` Data Quality & Validation

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.5.1` Quality dimensions

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Assess completeness, accuracy, consistency, and timeliness.
- Practical exercise: Score a sample extract on the four dimensions and name the worst gap.
- Assessment criteria: Demonstrate recall of quality dimensions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.4`, `3.13`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Completeness; accuracy; consistency; timeliness.

#### `11.5.2` Validation rules

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Write validation rules that reject or flag bad rows.
- Practical exercise: Write three validation rules for an orders extract.
- Assessment criteria: Demonstrate recall of validation rules; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Required field; range; referential check.

### `11.6` Data Cleaning & Preparation

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.6.1` Cleaning without destroying evidence

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Clean data while recording what was changed or dropped.
- Practical exercise: Clean a small dirty table and keep a change log.
- Assessment criteria: Demonstrate recall of audited cleaning; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Deduplicate; standardise; audit of changes.

#### `11.6.2` Preparation for analysis and RAG

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Prepare fields and text so later analysis or document chunking can use them.
- Practical exercise: Prepare one messy text field for later chunking without losing the source id.
- Assessment criteria: Demonstrate recall of preparation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.6.1`
- Recommended prerequisites: `9.3`
- Preview / cross-reference: none
- Core concepts: Normalise; parse dates; retain source text.

### `11.7` Descriptive Statistics

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.7.1` Centre and spread

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Compute and interpret mean, median, and a simple spread measure.
- Practical exercise: Compare mean and median for a skewed response-time sample.
- Assessment criteria: Demonstrate recall of centre and spread; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Mean; median; range or IQR.

#### `11.7.2` Distributions and outliers

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Describe a distribution and decide whether an outlier is error or signal.
- Practical exercise: Inspect a small sample, identify an outlier, and decide whether to keep it.
- Assessment criteria: Demonstrate recall of outliers; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Skew; outlier; histogram idea.

### `11.8` Probability Fundamentals

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.8.1` Probability as uncertainty

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Express uncertainty as a probability and interpret it in context.
- Practical exercise: Interpret a 0.2 failure probability for a daily job.
- Assessment criteria: Demonstrate recall of probability meaning; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Probability; complement; independence preview.

#### `11.8.2` Conditional probability

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Update a probability when new evidence arrives.
- Practical exercise: Explain why a positive test for a rare fault is not automatically a confirmed fault.
- Assessment criteria: Demonstrate recall of conditional probability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Conditional; base rate.

### `11.9` Statistical Reasoning

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.9.1` Samples and inference

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Distinguish a sample result from a claim about the whole population.
- Practical exercise: State what a 50-user sample can and cannot support.
- Assessment criteria: Demonstrate recall of sample versus population; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.8`, `11.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sample; population; uncertainty.

#### `11.9.2` Hypothesis and evidence strength

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: State a hypothesis and say what evidence would weaken it.
- Practical exercise: Write a hypothesis for a latency change and one result that would not support it.
- Assessment criteria: Demonstrate recall of evidence strength; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.9.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hypothesis; alternative explanation; effect size preview.

### `11.10` Data Exploration & Analysis

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.10.1` Exploratory questions

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explore a dataset with a few targeted questions before modelling.
- Practical exercise: Profile a small table: row count, missing values, and one distribution.
- Assessment criteria: Demonstrate recall of exploration; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.7`, `11.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Profile; missingness; distribution.

#### `11.10.2` Comparing groups

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Compare two groups without over-claiming.
- Practical exercise: Compare two groups' medians and list one alternative explanation.
- Assessment criteria: Demonstrate recall of group comparison; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.10.1`
- Recommended prerequisites: none
- Preview / cross-reference: `11.13`
- Core concepts: Group comparison; sample size; confounder preview.

### `11.11` Data Visualisation

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.11.1` Choosing a chart

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Choose a chart that matches the question and data type.
- Practical exercise: Pick a chart for trend over time and for a distribution.
- Assessment criteria: Demonstrate recall of chart choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Bar; line; histogram; scatter.

#### `11.11.2` Honest visual encoding

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Avoid truncated axes, 3D decoration, and missing baselines that mislead.
- Practical exercise: Critique a misleading chart and redraw the comparison honestly.
- Assessment criteria: Demonstrate recall of honest charts; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.11.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Baseline; scale; labelling.

### `11.12` Metrics, KPIs & Measurement

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.12.1` Defining a metric

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Define a metric with formula, population, and time window.
- Practical exercise: Define 'activation rate' so two people would compute the same number.
- Assessment criteria: Demonstrate recall of metric definition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Formula; denominator; window.

#### `11.12.2` Vanity versus decision metrics

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Separate metrics that look good from metrics that change a decision.
- Practical exercise: Replace one vanity metric with a decision metric for the portfolio app.
- Assessment criteria: Demonstrate recall of decision metrics; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.12.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Vanity metric; decision metric; leading/lagging.

### `11.13` Correlation vs Causation

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.13.1` Correlation is not causation

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Explain why two series moving together does not prove one caused the other.
- Practical exercise: Give a correlated pair and a third factor that could explain both.
- Assessment criteria: Demonstrate recall of correlation versus causation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Correlation; causation; confounder.

#### `11.13.2` Causal claims and experiments

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: State what would be needed to support a causal claim.
- Practical exercise: Design a simple comparison that could test whether a UI change improved completion.
- Assessment criteria: Demonstrate recall of causal evidence; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.13.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Experiment; control; confounder control.

### `11.14` Bias & Misleading Data

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.14.1` Sources of bias

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Identify selection, measurement, and confirmation bias in a dataset or analysis.
- Practical exercise: Find the bias in a short analysis write-up.
- Assessment criteria: Demonstrate recall of bias sources; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Selection; measurement; confirmation.

#### `11.14.2` Misleading presentations

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Spot cherry-picked windows, omitted baselines, and dual axes that mislead.
- Practical exercise: Rewrite a misleading one-paragraph result so the limitation is visible.
- Assessment criteria: Demonstrate recall of misleading presentation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.14.1`, `11.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cherry-pick; omitted baseline; dual axis.

### `11.15` Data Interpretation & Decision-Making

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.15.1` From result to decision

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Turn an analysis result into a decision with residual uncertainty.
- Practical exercise: Given a metric change, recommend act, wait, or collect more data.
- Assessment criteria: Demonstrate recall of decision from evidence; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.12`, `11.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Decision; uncertainty; next action.

#### `11.15.2` Communicating uncertainty

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: State confidence and limitations without hiding the recommendation.
- Practical exercise: Write a three-sentence recommendation that includes one limitation.
- Assessment criteria: Demonstrate recall of uncertainty; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.15.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Limitation; range; assumption.

### `11.16` Data Storytelling & Communication

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.16.1` Narrative structure

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Tell a data story with question, evidence, limitation, and recommendation.
- Practical exercise: Write a short story for one portfolio metric.
- Assessment criteria: Demonstrate recall of data story; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.15`, `11.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Question; evidence; limitation; ask.

#### `11.16.2` Audience and action

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Adapt the story to the audience and the decision they must make.
- Practical exercise: Rewrite the same finding for an engineer and for a product owner.
- Assessment criteria: Demonstrate recall of audience; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.16.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Audience; action; appendix detail.

### `11.17` Data Governance & Privacy

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.17.1` Privacy and minimisation

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Collect and keep only the personal data a purpose needs.
- Practical exercise: Review a form and mark fields that are not needed for the stated purpose.
- Assessment criteria: Demonstrate recall of minimisation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Purpose; minimisation; retention.

#### `11.17.2` Access, retention, and deletion

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Define who may see data and when it is deleted.
- Practical exercise: Write access and retention rules for support tickets that contain emails.
- Assessment criteria: Demonstrate recall of retention and access; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.17.1`, `6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Access control; retention; deletion.

### `11.18` Data Literacy for AI Systems

- Live leaf status: incomplete
- Live official subtopics: 0
- Proposed representation: official subtopics after approval

#### `11.18.1` Data quality for AI systems

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Connect source quality, labels, and retrieval data to AI behaviour.
- Practical exercise: Review a five-question eval set and mark one biased or unanswerable item.
- Assessment criteria: Demonstrate recall of AI data quality; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.5`
- Recommended prerequisites: `9.3`, `9.8`
- Preview / cross-reference: none
- Core concepts: Label quality; document quality; eval-set bias.

#### `11.18.2` Evaluating AI claims with data

- Status: NEW PROPOSED / NOT OFFICIAL UNTIL APPROVED
- Learning objective: Judge an AI feature claim using labelled results, cost, and failure cases.
- Practical exercise: Write the evidence you would require before calling a RAG answer path production-ready.
- Assessment criteria: Demonstrate recall of AI evidence; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
- Required prerequisites: `11.18.1`
- Recommended prerequisites: `9.8`
- Preview / cross-reference: none
- Core concepts: Labelled result; failure case; cost.

## 15. Expected file changes after approval

Authoritative files that would change only after approval:

- `Curriculum-Master-Index.md` — add approved incomplete-leaf subtopic rows as `[ ]`
- `scripts/curriculum_prerequisite_spec.json` — add approved prerequisite edges
- `scripts/curriculum_structure_spec.json` — new structure metadata
- `scripts/curriculum_coverage.py` — report and validation
- `scripts/test_curriculum_coverage.py` — regression tests
- `CURRICULUM_COVERAGE_REPORT.md` — generated report
- `README.md` — document the new commands
- `.github/workflows/pages.yml` — run coverage validation if Pages should enforce it

Files that must remain unchanged by expansion:

- Completion ticks already `[x]`
- `CURRICULUM_LESSON_STATE.json`
- `CURRICULUM_PAUSE_STATE.json`
- `CURRICULUM_ACTIVITY_HISTORY.json`
- Existing `CURRICULUM_RETENTION.md` scores and dates
- `CURRICULUM_REVIEW_LOG.md` historical entries
- Checkpoint JSON schema

## 16. Compatibility risks

- The current parser treats every nested Master Index ID as an official subtopic.
  Adding `[ ]` reference rows under completed leaves would contradict completed parents.
- `next_incomplete_subtopic` uses numeric order. Filling reserved `1.6.3.1`–`1.6.3.5` would jump backward.
- Live tests currently encode the post-`1.6.3` learning position.
- Lesson continuation still names `1.6.3` while the Master Index current leaf is `1.6.4`.
  Expansion must not invent `1.6.4` lesson IDs to hide that gap.
- Proposed new leaves remain outside the Master Index.
- README still contains some Stage 1 wording that `1.6.3.7`–`1.6.3.11` are incomplete; live ticks are complete.

## 17. Decisions requiring approval

1. Approve, edit, or reject this syllabus for the existing 114 leaves.
2. Keep completed leaves `1.1`–`1.6.2` as documentation-only reference syllabus.
3. Keep `1.6.3` official IDs and ticks unchanged; add metadata only.
4. Keep `1.6.3.1`–`1.6.3.5` reserved.
5. Approve proposed official subtopics for incomplete leaves, starting with `1.6.4`.
6. Approve the `11.1` split into two teaching steps.
7. Defer new leaves `1.7`, `6.11`, `6.12`, `8.9`, and `10.6`.
8. Approve the coverage-status rules and report format.
9. Approve the validator, generated report, and maintenance commands.
10. Authorise implementation only after that approval.
11. Do not commit or push until separately asked.

## 18. Stop point

Phases 1–13 are complete in this proposal.
Phase 14 implementation has not started.
Authoritative curriculum files were not modified by this proposal.

