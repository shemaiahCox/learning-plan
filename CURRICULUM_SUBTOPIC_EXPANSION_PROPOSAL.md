# Curriculum subtopic expansion proposal

**Revision:** Option C — Balanced Curriculum, technical correction pass

This is a **planning document**. It is not an authoritative curriculum source.
`Curriculum-Master-Index.md` stays unchanged until Shemaiah reviews and approves this revised proposal.

Status labels:

- **VERIFIED HISTORICAL** — supported by repository records
- **NEW PROPOSED** — designed here; not started; not official until approved
- **UNRESOLVED HISTORICAL** — reserved ID with no verified title or completion
- **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED** — intended coverage for an already completed leaf; does not reopen that leaf

---

## Section A — Executive summary

Repository audit confirms **114** Master Index leaves, **10** completed leaves, **1** verified historical numbered subtopic (`1.6.3.6`), and **326** previously proposed new subtopics.

This Option C revision keeps the 114 leaves, preserves historical IDs, and replaces the earlier uniform three-lessons-per-leaf draft with a balanced syllabus.
- Reference syllabus items under completed leaves: **25**
- New proposed official subtopics: **305**
- Verified historical numbered subtopics: **1**

Completed leaves stay completed. Their reference items describe intended coverage without creating mandatory incomplete children.
Current official position remains `1.6.3` Classes, last lesson `1.6.3.6` completed, next lesson not determined.

This technical correction pass keeps the Option C syllabus and IDs. It corrects REQUIRED prerequisite relationships that became circular once parent-leaf completion is modelled, and it records the integration-readiness findings in Sections Y–AI.

---

## Section B — Design principles

Option C requires thorough fundamentals, syntax plus mechanism, technical reasoning, practical exercises, and engineering trade-offs.
Lesson count is not fixed per leaf. Subtopics must be independently assessable and not trivial syntax drills.
Master Index leaves remain retention units. Subtopics are not added to primary retention arrays.
Unnumbered activities stay unnumbered. Evidence may shorten teaching; it does not complete a numbered lesson.
Until approval, `next_lesson_id` stays null and `next_lesson_status` stays `not_determined`.

---

## Section C — Verified curriculum hierarchy

| Leaf ID | Title | Status | Official subtopics now |
| --- | --- | --- | --- |
| `1.1` | Execution Contexts | complete | none |
| `1.2` | Scope & Lexical Scope | complete | none |
| `1.3` | Closures | complete | none |
| `1.4` | Objects & References | complete | none |
| `1.5.1` | Call Stack | complete | none |
| `1.5.2` | Event Loop | complete | none |
| `1.5.3` | Microtasks vs Macrotasks | complete | none |
| `1.5.4` | `this` Keyword | complete | none |
| `1.6.1` | Prototype Chain | complete | none |
| `1.6.2` | Constructors | complete | none |
| `1.6.3` | Classes | incomplete | `1.6.3.6` Class Inheritance Using extends |
| `1.6.4` | Inheritance | incomplete | none |
| `2.1` | Big O Notation | incomplete | none |
| `2.2` | Arrays | incomplete | none |
| `2.3` | Hash Tables | incomplete | none |
| `2.4` | Stacks & Queues | incomplete | none |
| `2.5` | Linked Lists | incomplete | none |
| `2.6` | Trees | incomplete | none |
| `2.7` | Graphs | incomplete | none |
| `2.8` | Sorting Algorithms | incomplete | none |
| `2.9` | Searching Algorithms | incomplete | none |
| `3.1` | Data Composition | incomplete | none |
| `3.2` | SQL Fundamentals | incomplete | none |
| `3.3` | SELECT Statements | incomplete | none |
| `3.4` | Filtering & Sorting | incomplete | none |
| `3.5` | Joins | incomplete | none |
| `3.6` | Aggregations | incomplete | none |
| `3.7` | Subqueries | incomplete | none |
| `3.8` | Indexes | incomplete | none |
| `3.9` | Transactions | incomplete | none |
| `3.10` | Isolation Levels | incomplete | none |
| `3.11` | Query Optimisation | incomplete | none |
| `3.12` | Database Design | incomplete | none |
| `3.13` | Data Quality | incomplete | none |
| `3.14` | Concurrency & Locking | incomplete | none |
| `3.15` | Data at Scale | incomplete | none |
| `4.1` | PHP Runtime | incomplete | none |
| `4.2` | Variables & Scope | incomplete | none |
| `4.3` | Functions & Closures | incomplete | none |
| `4.4` | OOP Fundamentals | incomplete | none |
| `4.5` | Inheritance & Interfaces | incomplete | none |
| `4.6` | Composer | incomplete | none |
| `4.7` | Dependency Injection | incomplete | none |
| `4.8` | Design Patterns | incomplete | none |
| `4.9` | WordPress Internals | incomplete | none |
| `4.10` | Laravel Concepts | incomplete | none |
| `4.11` | Security & Performance | incomplete | none |
| `5.1` | Python Runtime | incomplete | none |
| `5.2` | Variables & Memory | incomplete | none |
| `5.3` | Functions & Closures | incomplete | none |
| `5.4` | OOP Fundamentals | incomplete | none |
| `5.5` | Packages & Virtual Environments | incomplete | none |
| `5.6` | AsyncIO | incomplete | none |
| `5.7` | Testing | incomplete | none |
| `5.8` | FastAPI | incomplete | none |
| `5.9` | Production Python | incomplete | none |
| `6.1` | HTTP Fundamentals | incomplete | none |
| `6.2` | REST APIs | incomplete | none |
| `6.3` | Authentication | incomplete | none |
| `6.4` | Authorization | incomplete | none |
| `6.5` | Sessions & Cookies | incomplete | none |
| `6.6` | JWT | incomplete | none |
| `6.7` | OAuth | incomplete | none |
| `6.8` | Caching | incomplete | none |
| `6.9` | Message Queues | incomplete | none |
| `6.10` | Event-Driven Architecture | incomplete | none |
| `7.1` | Scalability | incomplete | none |
| `7.2` | Load Balancing | incomplete | none |
| `7.3` | Distributed Systems | incomplete | none |
| `7.4` | CAP Theorem | incomplete | none |
| `7.5` | Reliability Patterns | incomplete | none |
| `7.6` | Service Boundaries | incomplete | none |
| `7.7` | High-Level Architecture Design | incomplete | none |
| `8.1` | Docker | incomplete | none |
| `8.2` | Containers | incomplete | none |
| `8.3` | Azure Fundamentals | incomplete | none |
| `8.4` | Azure Identity | incomplete | none |
| `8.5` | Azure Functions | incomplete | none |
| `8.6` | Azure Container Apps | incomplete | none |
| `8.7` | Azure AI Search | incomplete | none |
| `8.8` | Infrastructure as Code | incomplete | none |
| `9.1` | LLM Fundamentals | incomplete | none |
| `9.2` | Prompt Engineering | incomplete | none |
| `9.3` | Document Preparation | incomplete | none |
| `9.4` | Embeddings | incomplete | none |
| `9.5` | Vector Search | incomplete | none |
| `9.6` | RAG | incomplete | none |
| `9.7` | Agent Design | incomplete | none |
| `9.8` | Evaluation | incomplete | none |
| `9.9` | AI Safety | incomplete | none |
| `9.10` | MCP | incomplete | none |
| `10.1` | Git Internals | incomplete | none |
| `10.2` | Testing Strategies | incomplete | none |
| `10.3` | CI/CD | incomplete | none |
| `10.4` | Observability | incomplete | none |
| `10.5` | Monitoring & Incident Response | incomplete | none |
| `11.1` | Data Literacy Fundamentals | incomplete | none |
| `11.2` | Types of Data | incomplete | none |
| `11.3` | Data Sources & Collection | incomplete | none |
| `11.4` | Data Structures & Formats | incomplete | none |
| `11.5` | Data Quality & Validation | incomplete | none |
| `11.6` | Data Cleaning & Preparation | incomplete | none |
| `11.7` | Descriptive Statistics | incomplete | none |
| `11.8` | Probability Fundamentals | incomplete | none |
| `11.9` | Statistical Reasoning | incomplete | none |
| `11.10` | Data Exploration & Analysis | incomplete | none |
| `11.11` | Data Visualisation | incomplete | none |
| `11.12` | Metrics, KPIs & Measurement | incomplete | none |
| `11.13` | Correlation vs Causation | incomplete | none |
| `11.14` | Bias & Misleading Data | incomplete | none |
| `11.15` | Data Interpretation & Decision-Making | incomplete | none |
| `11.16` | Data Storytelling & Communication | incomplete | none |
| `11.17` | Data Governance & Privacy | incomplete | none |
| `11.18` | Data Literacy for AI Systems | incomplete | none |

Verified numbered lesson: `1.6.3.6` Class Inheritance Using extends, completed.
Verified unnumbered activities, all 6/6 Strong: Static Methods and Static Properties (2026-12-23); JavaScript Classes Practical Challenge (2026-12-26); Getters, Setters and Private Fields (2026-12-26).
Retention tracker still holds the 10 completed leaves only. Review log remains append-only.

---

## Section D — Historical gaps

| ID | Status | Finding |
| --- | --- | --- |
| `1.6.3.1` | UNRESOLVED HISTORICAL / RESERVED | No verified title or completion. |
| `1.6.3.2` | UNRESOLVED HISTORICAL / RESERVED | No verified title or completion. |
| `1.6.3.3` | UNRESOLVED HISTORICAL / RESERVED | No verified title or completion. |
| `1.6.3.4` | UNRESOLVED HISTORICAL / RESERVED | No verified title or completion. Test fixture `Supplied Lesson Title` is not a real lesson. |
| `1.6.3.5` | UNRESOLVED HISTORICAL / RESERVED | No verified title or completion. |
| `1.6.3.6` | VERIFIED HISTORICAL / COMPLETED | Title and completion verified. |

Completed leaves `1.1`–`1.6.2` have leaf-level completion and retention history only. Subtopic completion is not inferred.

---

## Section E — Revised complete syllabus

### Change decisions from the previous proposal

| Decision | Count |
| --- | ---: |
| KEEP | 282 |
| REFINE | 13 |
| MERGE surviving lessons | 16 |
| MERGE absorbed lessons | 16 |
| ADD | 20 |
| MOVE to a different parent | 0 |
| REMOVE without merge | 0 |

Absorbed lessons and survivors are listed in the old-to-new mapping in Section T.

#### `1.1` Execution Contexts

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.1.1` Execution contexts, environments, and invocation this

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.1` Execution Contexts
- Decision: MERGE
- Merged from: `1.1.2`
- Learning objective: Explain how a JavaScript execution context is created, then executed. Also: Identify the variable environment and `this` value created for one invocation.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Global and function contexts; creation vs execution; hoisting of declarations.; Variable environment; outer reference; invocation `this`; arguments object.
- Technical reasoning objective: Hoisting and `this` setup happen before statements run, so output depends on both phases. Each call gets its own context, so the same function can see different `this` and locals.
- Practical exercise: Predict the output of a short script that mixes declarations and assignments, then explain which phase produced each binding. Then: Trace two calls of the same function and list the bindings and `this` for each context.
- Completion criteria: Demonstrate recall of creation versus execution; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.1.2` Nested contexts and context lifetime

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.1` Execution Contexts
- Decision: REFINE
- Previous proposal ID: `1.1.3`
- Learning objective: Trace nested function calls as stacked execution contexts and say when a context ends.
- Required prerequisites: `1.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Context stack; return; lifetime; relationship to the call stack.
- Technical reasoning objective: Returned values and leftover closures only make sense if context lifetime is clear.
- Practical exercise: Draw the context stack for a three-function nest and mark which contexts still exist after each return.
- Completion criteria: Demonstrate recall of nested context lifetime; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.2` Scope & Lexical Scope

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.2.1` Lexical scope and the scope chain

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.2` Scope & Lexical Scope
- Decision: KEEP
- Learning objective: Resolve an identifier by walking the lexical scope chain from the definition site.
- Required prerequisites: `1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Lexical environment; scope chain; free variables.
- Technical reasoning objective: JavaScript looks up names where the function was written, not where it was called.
- Practical exercise: Predict logged values for nested functions defined in different scopes.
- Completion criteria: Demonstrate recall of lexical lookup; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.2.2` Block scope, let, const, and TDZ

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.2` Scope & Lexical Scope
- Decision: KEEP
- Learning objective: Use `let`/`const` correctly and explain the temporal dead zone.
- Required prerequisites: `1.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `let`/`const`; block scope; TDZ; `const` reassignment vs mutation.
- Technical reasoning objective: Block scope prevents accidental reuse of loop and branch bindings.
- Practical exercise: Fix a snippet that reads a `let` binding before initialisation and explain the error.
- Completion criteria: Demonstrate recall of block scope and TDZ; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.2.3` Function scope, var, and shadowing

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.2` Scope & Lexical Scope
- Decision: KEEP
- Learning objective: Contrast `var` function scope with block scope and identify shadowed names.
- Required prerequisites: `1.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `var`; function scope; shadowing; loop-variable capture.
- Technical reasoning objective: Legacy `var` still appears in older code and changes loop and closure behaviour.
- Practical exercise: Rewrite a `var` loop-with-timeout bug using `let`, and explain why the original printed the same value.
- Completion criteria: Demonstrate recall of var versus block scope; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.3` Closures

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.3.1` Closures retain outer bindings

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.3` Closures
- Decision: KEEP
- Learning objective: Explain how an inner function keeps access to outer variables after the outer call returns.
- Required prerequisites: `1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Closure; retained lexical environment; live bindings.
- Technical reasoning objective: Closures are the mechanism behind private state, callbacks, and module patterns.
- Practical exercise: Implement a counter factory and predict successive return values.
- Completion criteria: Demonstrate recall of retained bindings; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.3.2` Closure patterns and pitfalls

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.3` Closures
- Decision: MERGE
- Merged from: `1.3.3`
- Learning objective: Use closures for private state, partial application, or once-only initialisation. Also: Spot stale or shared closure state and choose a fix.
- Required prerequisites: `1.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Private state; partial application; module pattern.; Shared mutation; stale values; accidental retention.
- Technical reasoning objective: These patterns appear in event handlers, memoisation, and module wrappers. Shared mutable bindings are a common source of off-by-one and loop bugs.
- Practical exercise: Write a small module that exposes increment/read methods over private state. Then: Diagnose a loop that logs the same index from delayed callbacks and repair it.
- Completion criteria: Demonstrate recall of closure patterns; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.4` Objects & References

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.4.1` Identity versus value

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.4` Objects & References
- Decision: KEEP
- Learning objective: Distinguish object identity from property values and predict `===` results.
- Required prerequisites: `1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Reference identity; primitive vs object equality.
- Technical reasoning objective: Two objects with the same fields are still different references.
- Practical exercise: Predict equality results for literals, aliases, and separately created objects.
- Completion criteria: Demonstrate recall of object identity; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.4.2` Mutation through shared references

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.4` Objects & References
- Decision: KEEP
- Learning objective: Predict how mutation through one alias affects other aliases of the same object.
- Required prerequisites: `1.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Aliasing; in-place mutation; nested objects.
- Technical reasoning objective: Shared mutation is the usual cause of unexpected UI or cache updates.
- Practical exercise: Trace a function that mutates a passed object and report the caller's view afterwards.
- Completion criteria: Demonstrate recall of shared mutation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.4.3` Copying nested objects

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.4` Objects & References
- Decision: KEEP
- Learning objective: Choose shallow vs deep copy and explain remaining shared nested references.
- Required prerequisites: `1.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Shallow copy; deep copy; structuredClone limits.
- Technical reasoning objective: A shallow copy still shares nested objects, which surprises people who expected isolation.
- Practical exercise: Copy a nested object, mutate the copy, and show which original fields changed.
- Completion criteria: Demonstrate recall of copy depth; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.5.1` Call Stack

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.5.1.1` Stack frames, LIFO order, and nested returns

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.1` Call Stack
- Decision: MERGE
- Merged from: `1.5.1.2`
- Learning objective: Describe the call stack as last-in, first-out frames for active calls. Also: Predict output order for nested calls, including work after an inner return.
- Required prerequisites: `1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Frame; push/pop; LIFO; currently executing function.; Resume after return; nested output order.
- Technical reasoning objective: The currently running function is the top frame; callers wait underneath. Callers resume at the next statement after the callee returns.
- Practical exercise: List stack frames bottom-to-top at a chosen breakpoint in a nested call. Then: Predict the print order of four labelled calls and explain each resume point.
- Completion criteria: Demonstrate recall of LIFO frames; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.5.1.2` Recursion and stack limits

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.1` Call Stack
- Decision: REFINE
- Previous proposal ID: `1.5.1.3`
- Learning objective: Explain unbounded recursion as stack growth until overflow.
- Required prerequisites: `1.5.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Base case; stack overflow; recursion vs iteration.
- Technical reasoning objective: Recursive solutions need a base case or they exhaust the stack.
- Practical exercise: Write a recursive countdown with a base case and explain what fails if the base case is missing.
- Completion criteria: Demonstrate recall of recursion limits; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.5.2` Event Loop

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.5.2.1` Single-threaded runtime model

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.2` Event Loop
- Decision: KEEP
- Learning objective: Explain that JavaScript runs one call stack and defers async work.
- Required prerequisites: `1.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Single thread; host APIs; callback later.
- Technical reasoning objective: Async APIs do not create extra JavaScript threads for ordinary callbacks.
- Practical exercise: Explain why a long synchronous loop delays a timer callback.
- Completion criteria: Demonstrate recall of single-threaded model; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.5.2.2` Task queue and callback scheduling

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.2` Event Loop
- Decision: KEEP
- Learning objective: Describe how completed async work is queued and later run by the event loop.
- Required prerequisites: `1.5.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Task/macrotask queue; run-to-completion; timers.
- Technical reasoning objective: The loop runs a queued task only after the current stack is empty.
- Practical exercise: Predict when a `setTimeout(..., 0)` callback runs relative to remaining synchronous code.
- Completion criteria: Demonstrate recall of task scheduling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.5.2.3` Predicting mixed sync and async order

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.2` Event Loop
- Decision: KEEP
- Learning objective: Predict output order for mixed synchronous calls, timers, and promises.
- Required prerequisites: `1.5.2.2`, `1.5.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sync first; then microtasks; then next task.
- Technical reasoning objective: This is the practical skill used when debugging racey UI or test timing.
- Practical exercise: Predict a labelled A–F output that mixes logs, promises, and timers.
- Completion criteria: Demonstrate recall of mixed execution order; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.5.3` Microtasks vs Macrotasks

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.5.3.1` Microtask versus macrotask queues

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.3` Microtasks vs Macrotasks
- Decision: KEEP
- Learning objective: Classify common callbacks as microtasks or macrotasks.
- Required prerequisites: `1.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Microtask queue; macrotask/task queue; classification.
- Technical reasoning objective: Promise reactions and `queueMicrotask` run before the next timer or I/O task.
- Practical exercise: Label six callbacks as microtask or macrotask and justify each label.
- Completion criteria: Demonstrate recall of queue classification; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.5.3.2` Microtask drain and ordering pitfalls

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.3` Microtasks vs Macrotasks
- Decision: MERGE
- Merged from: `1.5.3.3`
- Learning objective: Explain that newly queued microtasks run before the next macrotask. Also: Diagnose bugs caused by assuming timer order or mixing await with timers.
- Required prerequisites: `1.5.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Drain until empty; nested promise reactions.; Starvation risk; await as microtask continuation; timer clamping is out of scope.
- Technical reasoning objective: A promise chain can delay timers even when the timer delay is 0. Incorrect queue assumptions produce flaky tests and surprising UI updates.
- Practical exercise: Predict order when a promise callback queues another promise before a timer. Then: Fix a test that asserted timer-before-promise order and explain the correct order.
- Completion criteria: Demonstrate recall of microtask drain; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.5.4` `this` Keyword

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.5.4.1` Call-site this rules

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.4` `this` Keyword
- Decision: KEEP
- Learning objective: Determine `this` from the call site for methods, plain calls, and constructors.
- Required prerequisites: `1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Method call; standalone call; `new`; default vs strict mode at a high level.
- Technical reasoning objective: `this` is set by how a function is invoked, except for arrows.
- Practical exercise: Predict `this` for four invocations of the same function.
- Completion criteria: Demonstrate recall of call-site this; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.5.4.2` Explicit binding with call, apply, and bind

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.4` `this` Keyword
- Decision: KEEP
- Learning objective: Set `this` deliberately with `call`, `apply`, or `bind`.
- Required prerequisites: `1.5.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `call`; `apply`; `bind`; argument passing.
- Technical reasoning objective: Borrowed methods and callbacks often lose the original receiver without explicit binding.
- Practical exercise: Repair a detached method callback using `bind` or an arrow wrapper.
- Completion criteria: Demonstrate recall of explicit binding; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.5.4.3` Arrow functions and lexical this

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.5.4` `this` Keyword
- Decision: KEEP
- Learning objective: Explain that arrows capture `this` from the enclosing lexical context.
- Required prerequisites: `1.5.4.2`, `1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Lexical `this`; no own `arguments`; not constructable.
- Technical reasoning objective: Arrows are useful in callbacks and wrong as object methods that need dynamic `this`.
- Practical exercise: Choose arrow vs method syntax for an object timer callback and justify the choice.
- Completion criteria: Demonstrate recall of lexical this; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.6.1` Prototype Chain

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.6.1.1` Property lookup along the prototype chain

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.6.1` Prototype Chain
- Decision: KEEP
- Learning objective: Trace property and method lookup from an object up its prototype chain.
- Required prerequisites: `1.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Own property; prototype; `Object.getPrototypeOf`; lookup stop at null.
- Technical reasoning objective: Missing own properties are resolved on prototypes, which is how shared methods work.
- Practical exercise: Predict which object supplies a method for a three-level prototype chain.
- Completion criteria: Demonstrate recall of prototype lookup; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.6.1.2` constructor.prototype versus instance prototype

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.6.1` Prototype Chain
- Decision: KEEP
- Learning objective: Distinguish a constructor's `prototype` property from an instance's internal prototype.
- Required prerequisites: `1.6.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `Constructor.prototype`; instance `[[Prototype]]`; `new` linkage.
- Technical reasoning objective: Confusing these two is a common source of failed method sharing.
- Practical exercise: Draw the links for one constructor and two instances, then add a shared method.
- Completion criteria: Demonstrate recall of prototype versus instance link; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.6.1.3` Shadowing and shared methods

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.6.1` Prototype Chain
- Decision: KEEP
- Learning objective: Explain property shadowing when an instance defines a name that also exists on the prototype.
- Required prerequisites: `1.6.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Shadowing; shared methods; deleting an own property to reveal the prototype.
- Technical reasoning objective: Shadowing hides the shared method for that instance only.
- Practical exercise: Shadow a method on one instance and show that a sibling instance still uses the prototype method.
- Completion criteria: Demonstrate recall of shadowing; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.6.2` Constructors

Parent leaf status: **complete**. Items below are reference syllabus only.

##### `1.6.2.1` How new runs a constructor

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.6.2` Constructors
- Decision: KEEP
- Learning objective: List the steps `new` performs when invoking a constructor.
- Required prerequisites: `1.6.1`, `1.5.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `new`; constructed object; constructor return override.
- Technical reasoning objective: `new` creates the instance, binds `this`, links the prototype, and returns the instance unless the constructor returns an object.
- Practical exercise: Predict the result of `new` for a constructor that sets fields and one that returns a different object.
- Completion criteria: Demonstrate recall of new steps; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.6.2.2` Instance setup, prototype linkage, and constructor pitfalls

- Status: **REFERENCE SYLLABUS / HISTORICAL COVERAGE UNVERIFIED**
- Parent: `1.6.2` Constructors
- Decision: MERGE
- Merged from: `1.6.2.3`
- Learning objective: Initialise instance state in a constructor and place shared methods on the prototype. Also: Spot missing `new`, forgotten prototype methods, and accidental global `this`.
- Required prerequisites: `1.6.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Instance fields; prototype methods; shared behaviour.; Missing `new`; enumerable pitfalls; returning primitives.
- Technical reasoning objective: Per-instance methods waste memory; prototype methods stay shared. Calling a constructor without `new` can leak globals or throw in strict mode.
- Practical exercise: Write a constructor plus one prototype method and show two instances sharing that method. Then: Repair a constructor call that omitted `new` and explain the original failure.
- Completion criteria: Demonstrate recall of instance versus prototype members; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.6.3` Classes

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

Reserved unresolved IDs: `1.6.3.1`–`1.6.3.5`. Do not add placeholder rows.

##### `1.6.3.6` Class Inheritance Using extends

- Status: **VERIFIED HISTORICAL / COMPLETED**
- Parent: `1.6.3` Classes
- Decision: KEEP
- Learning objective: Use `extends` so a subclass inherits constructor-linked behaviour from a parent class.
- Required prerequisites: `1.6.2`, `1.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `extends`; subclass; parent prototype linkage.
- Technical reasoning objective: Class inheritance reuses a parent prototype chain; `extends` is the recorded historical lesson for that mechanism.
- Practical exercise: Already demonstrated historically. Do not reteach as a new incomplete lesson.
- Completion criteria: Historical completion is already recorded. This proposal does not reassess or rescore it.

##### `1.6.3.7` Class declarations and constructors

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.6.3` Classes
- Decision: KEEP
- Learning objective: Declare a class, construct instances, and initialise instance state.
- Required prerequisites: `1.6.2`, `1.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: `class`; `constructor`; instance fields; `new` with classes.
- Technical reasoning objective: Class syntax is the usual way to define constructor-plus-prototype types in modern JavaScript.
- Practical exercise: Implement a small class with a constructor and two instance fields, then create two independent instances.
- Completion criteria: Demonstrate recall of class construction; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.6.3.8` Instance methods and public fields

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.6.3` Classes
- Decision: KEEP
- Learning objective: Add instance methods and public fields, and distinguish own fields from prototype methods.
- Required prerequisites: `1.6.3.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Prototype methods; public instance fields; method vs field lookup.
- Technical reasoning objective: Methods on the class body live on the prototype; public fields live on the instance.
- Practical exercise: Show that two instances share a method but own separate field values.
- Completion criteria: Demonstrate recall of methods versus fields; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.6.3.9` Getters, setters, and private fields

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.6.3` Classes
- Decision: KEEP
- Learning objective: Encapsulate state with `#` fields and accessors, including validation.
- Required prerequisites: `1.6.3.8`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Getter; setter; `#` private fields; backing storage; recursion pitfall.
- Technical reasoning objective: Private fields block external writes; setters must not assign to themselves or they recurse.
- Practical exercise: Implement a class with a private field, validated setter, and getter, then show that external writes fail.
- Completion criteria: Demonstrate recall of encapsulation with accessors; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.6.3.10` Static methods and static properties

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.6.3` Classes
- Decision: KEEP
- Learning objective: Define class-level static members and call them from instances and subclasses.
- Required prerequisites: `1.6.3.7`, `1.6.3.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Static fields; static methods; `this` in static methods; inheritance of statics.
- Technical reasoning objective: Static members belong to the constructor function, not to instances.
- Practical exercise: Add a static counter to a class and a subclass, then show where the value lives.
- Completion criteria: Demonstrate recall of static members; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.6.3.11` Method overriding and super

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.6.3` Classes
- Decision: KEEP
- Learning objective: Override an inherited method and call the parent implementation with `super`.
- Required prerequisites: `1.6.3.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Override; `super.method()`; `super()` in constructors.
- Technical reasoning objective: `extends` without `super` leaves parent setup or behaviour unused.
- Practical exercise: Create a subclass that overrides a method, calls `super`, and extends the returned result.
- Completion criteria: Demonstrate recall of override and super; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `1.6.4` Inheritance

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `1.6.4.1` Inheritance models and composition

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.6.4` Inheritance
- Decision: KEEP
- Learning objective: Compare prototype inheritance, class inheritance, and composition.
- Required prerequisites: `1.6.3`, `1.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: is-a vs has-a; composition; delegation.
- Technical reasoning objective: `1.6.3.6` already taught class `extends`; this leaf covers when inheritance is the wrong tool.
- Practical exercise: Refactor a deep subclass example into composition and explain the trade-off.
- Completion criteria: Demonstrate recall of inheritance versus composition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.6.4.2` Designing substitutable types

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.6.4` Inheritance
- Decision: KEEP
- Learning objective: Design a parent type that subclasses can replace without breaking callers.
- Required prerequisites: `1.6.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Substitutability; contract; fragile base class.
- Technical reasoning objective: Inheritance is useful only when the child honours the parent's contract.
- Practical exercise: Identify one subclass that violates the parent contract and propose a safer design.
- Completion criteria: Demonstrate recall of substitutability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.6.4.3` Polymorphism in practice

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.6.4` Inheritance
- Decision: KEEP
- Learning objective: Call a shared interface on different implementations without branching on concrete type.
- Required prerequisites: `1.6.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Polymorphic call; shared method names; avoiding type switches.
- Technical reasoning objective: Polymorphism keeps callers stable when new variants appear.
- Practical exercise: Write two implementations of a `render` or `area` interface and a caller that uses either.
- Completion criteria: Demonstrate recall of polymorphic dispatch; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `2.1` Big O Notation

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `2.1.1` Time and space complexity

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.1` Big O Notation
- Decision: KEEP
- Learning objective: Describe time and space cost as input size grows.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Big O; time vs space; worst-case vs typical.
- Technical reasoning objective: Complexity predicts which solutions stay usable as data grows.
- Practical exercise: State the time and extra-space cost of a linear scan and a nested pair scan.
- Completion criteria: Demonstrate recall of time and space cost; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.1.2` Growth classes and practical analysis

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.1` Big O Notation
- Decision: MERGE
- Merged from: `2.1.3`
- Learning objective: Recognise constant, logarithmic, linear, linearithmic, quadratic, and exponential growth. Also: Estimate complexity of a small function with loops, hashes, and nested work.
- Required prerequisites: `2.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: O(1), O(log n), O(n), O(n log n), O(n^2), O(2^n).; Dominant term; sequential vs nested; hidden library costs.
- Technical reasoning objective: These classes are the vocabulary for later algorithm choices. Engineering choices need a reasoned estimate, not a memorised label.
- Practical exercise: Match six short snippets to growth classes and justify each match. Then: Analyse a function that builds a map then scans a list, and state the overall cost.
- Completion criteria: Demonstrate recall of growth classes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `2.2` Arrays

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `2.2.1` Array operations and cost

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.2` Arrays
- Decision: KEEP
- Learning objective: Choose array operations with awareness of index access, insert, and delete cost.
- Required prerequisites: `2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Index; append; insert/delete shift cost.
- Technical reasoning objective: Index access is cheap; inserting at the front is not.
- Practical exercise: Compare the cost of appending versus inserting at index 0 for a large array.
- Completion criteria: Demonstrate recall of array operation cost; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.2.2` Iteration, search, and safe mutation

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.2` Arrays
- Decision: KEEP
- Learning objective: Iterate and search arrays without skipping items during mutation.
- Required prerequisites: `2.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: for/of; index loops; linear search; copy-then-mutate.
- Technical reasoning objective: Mutating while iterating is a frequent source of skipped elements.
- Practical exercise: Remove matching items from an array without skipping neighbours.
- Completion criteria: Demonstrate recall of safe array mutation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.2.3` Two pointers and sliding windows

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.2` Arrays
- Decision: KEEP
- Learning objective: Solve a pair or window problem with two indices instead of nested scans where possible.
- Required prerequisites: `2.2.2`, `2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Two pointers; window; invariant.
- Technical reasoning objective: These patterns turn some quadratic scans into linear ones.
- Practical exercise: Find a pair with a target sum in a sorted array using two pointers.
- Completion criteria: Demonstrate recall of two-pointer scan; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `2.3` Hash Tables

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `2.3.1` Hashing, keys, and collisions

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.3` Hash Tables
- Decision: KEEP
- Learning objective: Explain how a hash table maps keys to buckets and handles collisions.
- Required prerequisites: `2.1`, `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hash function; bucket; collision; load factor.
- Technical reasoning objective: Average O(1) lookup depends on a decent hash and controlled collisions.
- Practical exercise: Describe what happens when two keys collide and how lookup still finds the right value.
- Completion criteria: Demonstrate recall of collisions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.3.2` Maps, sets, and structure choice

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.3` Hash Tables
- Decision: MERGE
- Merged from: `2.3.3`
- Learning objective: Use maps and sets for membership, counting, and de-duplication. Also: Decide when a hash table is better than an array or nested scan.
- Required prerequisites: `2.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Map; set; frequency count; membership.; Lookup vs order; memory; key constraints.
- Technical reasoning objective: These structures replace many nested searches in application code. Hashes trade order and memory for fast lookup.
- Practical exercise: Count word frequencies and report the first duplicate in a list. Then: Pick a structure for an ID lookup and for an ordered top-10 list, and justify both.
- Completion criteria: Demonstrate recall of map and set use; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `2.4` Stacks & Queues

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `2.4.1` Stacks and LIFO applications

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.4` Stacks & Queues
- Decision: KEEP
- Learning objective: Use a stack for nested or undo-style problems.
- Required prerequisites: `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: push/pop; LIFO; matching brackets.
- Technical reasoning objective: Parsing, DFS, and undo all need last-in, first-out access.
- Practical exercise: Validate balanced brackets with a stack.
- Completion criteria: Demonstrate recall of stack use; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.4.2` Queues and FIFO applications

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.4` Stacks & Queues
- Decision: KEEP
- Learning objective: Use a queue for first-in, first-out processing.
- Required prerequisites: `2.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: enqueue/dequeue; FIFO.
- Technical reasoning objective: Scheduling, BFS, and buffering need arrival order.
- Practical exercise: Simulate a print queue and report processing order.
- Completion criteria: Demonstrate recall of queue use; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.4.3` Choosing stacks, queues, and deques

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.4` Stacks & Queues
- Decision: REFINE
- Learning objective: Choose stack, queue, or deque for a traversal or buffering task.
- Required prerequisites: `2.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: `2.7.2`
- Core concepts: Deque; BFS queue; DFS stack.
- Technical reasoning objective: The access pattern, not the data values, decides the structure.
- Practical exercise: State which structure BFS and DFS should use and why.
- Completion criteria: Demonstrate recall of traversal structure choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `2.5` Linked Lists

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `2.5.1` Nodes and traversal

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.5` Linked Lists
- Decision: KEEP
- Learning objective: Represent a singly linked list and traverse it safely.
- Required prerequisites: `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Node; next pointer; head; traversal.
- Technical reasoning objective: Lists trade index access for cheap insert/delete at a known node.
- Practical exercise: Print all values and find a value in a short linked list.
- Completion criteria: Demonstrate recall of list traversal; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.5.2` Insert, delete, and reverse

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.5` Linked Lists
- Decision: KEEP
- Learning objective: Insert, delete, and reverse a singly linked list without losing the chain.
- Required prerequisites: `2.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Insert after; delete next; reverse pointers.
- Technical reasoning objective: Pointer updates must happen in an order that preserves the remaining nodes.
- Practical exercise: Reverse a five-node list and show the new head.
- Completion criteria: Demonstrate recall of pointer updates; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.5.3` Lists versus arrays

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.5` Linked Lists
- Decision: KEEP
- Learning objective: Choose a list or array for a stated access pattern.
- Required prerequisites: `2.5.2`, `2.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Random access; insert cost; memory overhead.
- Technical reasoning objective: The wrong structure makes simple operations expensive.
- Practical exercise: Recommend a structure for a playlist that needs index access and one that needs frequent middle inserts.
- Completion criteria: Demonstrate recall of list versus array; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `2.6` Trees

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `2.6.1` Tree terms and traversals

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.6` Trees
- Decision: KEEP
- Learning objective: Name tree parts and perform preorder, inorder, and postorder walks.
- Required prerequisites: `2.4`, `2.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Root; child; leaf; depth; three DFS orders; BFS level order.
- Technical reasoning objective: Traversal order decides when a node is processed relative to its children.
- Practical exercise: Write the four traversal orders for a small binary tree.
- Completion criteria: Demonstrate recall of tree traversal; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.6.2` Binary search trees

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.6` Trees
- Decision: KEEP
- Learning objective: Search and insert in a BST using the ordering invariant.
- Required prerequisites: `2.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: BST invariant; search; insert; height.
- Technical reasoning objective: BST cost depends on height, so unbalanced trees degrade toward lists.
- Practical exercise: Insert a sequence of keys and show the resulting tree and a search path.
- Completion criteria: Demonstrate recall of BST invariant; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.6.3` Balance and when trees matter

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.6` Trees
- Decision: KEEP
- Learning objective: Explain why balanced trees keep operations logarithmic.
- Required prerequisites: `2.6.2`, `2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Height; balance; degeneration to a list.
- Technical reasoning objective: Indexes and ordered maps rely on height staying small.
- Practical exercise: Compare search cost in a balanced tree versus a skewed tree of the same keys.
- Completion criteria: Demonstrate recall of balanced height; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `2.7` Graphs

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `2.7.1` Graph representations

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.7` Graphs
- Decision: KEEP
- Learning objective: Represent a graph with an adjacency list or matrix and choose between them.
- Required prerequisites: `2.3`, `2.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Vertex; edge; directed/undirected; adjacency list vs matrix.
- Technical reasoning objective: Representation affects memory and neighbour lookup cost.
- Practical exercise: Convert a small edge list into an adjacency list and answer a neighbour query.
- Completion criteria: Demonstrate recall of graph representation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.7.2` BFS and DFS

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.7` Graphs
- Decision: KEEP
- Learning objective: Traverse a graph with BFS and DFS and record visit order.
- Required prerequisites: `2.7.1`, `2.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Visited set; BFS queue; DFS stack/recursion.
- Technical reasoning objective: BFS finds shortest unweighted paths; DFS explores depth first.
- Practical exercise: Run BFS and DFS from one start node on a small graph.
- Completion criteria: Demonstrate recall of BFS and DFS; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.7.3` Cycles and shortest unweighted paths

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.7` Graphs
- Decision: KEEP
- Learning objective: Detect a cycle and recover a shortest unweighted path from BFS parents.
- Required prerequisites: `2.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cycle; parent pointers; path reconstruction.
- Technical reasoning objective: These two checks appear in dependency and routing problems.
- Practical exercise: Detect whether a graph has a cycle and print one shortest path between two nodes.
- Completion criteria: Demonstrate recall of cycles and paths; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `2.8` Sorting Algorithms

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `2.8.1` Comparison sorts and stability

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.8` Sorting Algorithms
- Decision: KEEP
- Learning objective: Explain comparison sorting, stability, and in-place trade-offs.
- Required prerequisites: `2.1`, `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Comparison; stability; in-place.
- Technical reasoning objective: Stability matters when equal keys must keep their original order.
- Practical exercise: Show a stable vs unstable result for records that share a sort key.
- Completion criteria: Demonstrate recall of stability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.8.2` Merge sort and quicksort

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.8` Sorting Algorithms
- Decision: KEEP
- Learning objective: Describe merge sort and quicksort, including their typical costs.
- Required prerequisites: `2.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Divide; merge; pivot; average vs worst case.
- Technical reasoning objective: These are the standard divide-and-conquer sorts behind library implementations.
- Practical exercise: Trace one merge-sort merge step and one quicksort partition on a short list.
- Completion criteria: Demonstrate recall of divide-and-conquer sorts; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.8.3` Choosing a sort in practice

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.8` Sorting Algorithms
- Decision: KEEP
- Learning objective: Choose a library sort or a specialised approach for a stated constraint.
- Required prerequisites: `2.8.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Library sort; already-sorted input; key functions.
- Technical reasoning objective: Most application code should use a proven library sort unless constraints demand otherwise.
- Practical exercise: Sort records by two keys and explain why a library sort is enough.
- Completion criteria: Demonstrate recall of practical sort choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `2.9` Searching Algorithms

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `2.9.1` Linear and binary search

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.9` Searching Algorithms
- Decision: KEEP
- Learning objective: Apply linear search on unsorted data and binary search on sorted data.
- Required prerequisites: `2.1`, `2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Linear scan; binary search invariant; off-by-one.
- Technical reasoning objective: Binary search needs a sorted range and a correct mid/update rule.
- Practical exercise: Implement binary search and show the mid indices for one successful and one missing key.
- Completion criteria: Demonstrate recall of binary search; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.9.2` Search in structured ranges

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.9` Searching Algorithms
- Decision: KEEP
- Learning objective: Adapt binary search to a rotated or otherwise structured range.
- Required prerequisites: `2.9.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Rotated sorted array; ordered half.
- Technical reasoning objective: The same halving idea works when one half remains ordered.
- Practical exercise: Find a target in a rotated sorted array and explain which half was discarded.
- Completion criteria: Demonstrate recall of structured search; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `2.9.3` Correctness and complexity of search

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `2.9` Searching Algorithms
- Decision: KEEP
- Learning objective: Argue that a search is correct and state its complexity.
- Required prerequisites: `2.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Loop invariant; termination; O(n) vs O(log n).
- Technical reasoning objective: A fast search that can miss a present key is not acceptable.
- Practical exercise: Review a buggy binary search and identify the update that can skip the target.
- Completion criteria: Demonstrate recall of search correctness; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.1` Data Composition

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.1.1` Entities, attributes, and relationships

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.1` Data Composition
- Decision: KEEP
- Learning objective: Describe a record as entities, attributes, and relationships.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Entity; attribute; relationship; identifier.
- Technical reasoning objective: Schema design starts from what a record is, not from a chosen database product.
- Practical exercise: Model a small orders domain as entities and relationships.
- Completion criteria: Demonstrate recall of data composition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.1.2` Choosing a store model

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.1` Data Composition
- Decision: KEEP
- Learning objective: Match relational, document, key-value, search, or file storage to a stated need.
- Required prerequisites: `3.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Relational; document; key-value; search; file.
- Technical reasoning objective: The roadmap treats store choice as a written decision, not a default.
- Practical exercise: Choose a store for transactional orders and for full-text document lookup, with reasons.
- Completion criteria: Demonstrate recall of store choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.1.3` System of record versus secondary stores

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.1` Data Composition
- Decision: KEEP
- Learning objective: Name one system of record and justify any secondary store.
- Required prerequisites: `3.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: System of record; secondary index/store; written reason.
- Technical reasoning objective: Extra stores add lag and consistency work.
- Practical exercise: Write a short decision note for keeping orders in one relational store.
- Completion criteria: Demonstrate recall of system of record; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.2` SQL Fundamentals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.2.1` Tables, rows, and keys

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.2` SQL Fundamentals
- Decision: KEEP
- Learning objective: Create a table with a primary key and explain row identity.
- Required prerequisites: `3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Table; row; primary key; null vs missing.
- Technical reasoning objective: Without a stable key, updates and joins become ambiguous.
- Practical exercise: Write `CREATE TABLE` for a simple entity with a primary key.
- Completion criteria: Demonstrate recall of keys and tables; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.2.2` Types and constraints

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.2` SQL Fundamentals
- Decision: KEEP
- Learning objective: Choose column types and basic constraints that reject bad rows.
- Required prerequisites: `3.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: `3.13`
- Core concepts: Types; NOT NULL; UNIQUE; CHECK.
- Technical reasoning objective: The database should refuse incomplete or contradictory data.
- Practical exercise: Add constraints that reject a negative price and a duplicate email.
- Completion criteria: Demonstrate recall of basic constraints; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.2.3` Reading a schema

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.2` SQL Fundamentals
- Decision: KEEP
- Learning objective: Read an existing schema and explain what each table is for.
- Required prerequisites: `3.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Schema; foreign key preview; naming.
- Technical reasoning objective: Later SQL work depends on understanding the current shape of the data.
- Practical exercise: Given a two-table schema, explain the purpose of each column and key.
- Completion criteria: Demonstrate recall of schema reading; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.3` SELECT Statements

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.3.1` SELECT, expressions, and aliases

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.3` SELECT Statements
- Decision: MERGE
- Merged from: `3.3.2`
- Learning objective: Write a SELECT that returns chosen columns with clear aliases. Also: Compute values in SELECT and explain null behaviour in expressions.
- Required prerequisites: `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: SELECT; column list; alias; DISTINCT.; Arithmetic; concatenation; NULL in expressions.
- Technical reasoning objective: Queries should return only the fields the caller needs. Calculated columns keep presentation logic out of application code when appropriate.
- Practical exercise: Write a query that lists customer names and emails with readable aliases. Then: Write a query that computes line total from quantity and price.
- Completion criteria: Demonstrate recall of basic SELECT; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.3.2` Limiting a result set

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.3` SELECT Statements
- Decision: REFINE
- Previous proposal ID: `3.3.3`
- Learning objective: Return a bounded page of rows and explain why unbounded SELECTs are unsafe.
- Required prerequisites: `3.3.1`
- Recommended prerequisites: `3.4.2`
- Preview / cross-reference: none
- Core concepts: LIMIT/OFFSET or equivalent; stable order requirement.
- Technical reasoning objective: APIs and reports need limits to stay predictable.
- Practical exercise: Write a query that returns the second page of 20 ordered rows.
- Completion criteria: Demonstrate recall of result paging; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.4` Filtering & Sorting

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.4.1` WHERE predicates

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.4` Filtering & Sorting
- Decision: KEEP
- Learning objective: Filter rows with comparison, boolean, and NULL-safe predicates.
- Required prerequisites: `3.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: WHERE; AND/OR; IN; IS NULL.
- Technical reasoning objective: Incorrect NULL handling silently drops or keeps the wrong rows.
- Practical exercise: Write filters for active customers created after a date, including a NULL-safe check.
- Completion criteria: Demonstrate recall of WHERE filters; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.4.2` ORDER BY and deterministic sorting

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.4` Filtering & Sorting
- Decision: KEEP
- Learning objective: Sort results with a stable, explicit ORDER BY.
- Required prerequisites: `3.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: ORDER BY; ASC/DESC; tie-breaker column.
- Technical reasoning objective: Without ORDER BY, row order is not guaranteed.
- Practical exercise: Sort orders by date then id so paging stays stable.
- Completion criteria: Demonstrate recall of deterministic order; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.4.3` Filter, sort, and page as one list query

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.4` Filtering & Sorting
- Decision: REFINE
- Learning objective: Write a list query that filters, sorts, and pages together.
- Required prerequisites: `3.4.2`, `3.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Filter + sort + page as one query.
- Technical reasoning objective: This is the usual shape of a backend list endpoint.
- Practical exercise: Write one query for an orders list endpoint with status filter and paging.
- Completion criteria: Demonstrate recall of list query shape; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.5` Joins

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.5.1` Inner joins

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.5` Joins
- Decision: KEEP
- Learning objective: Join related tables and explain which rows survive an inner join.
- Required prerequisites: `3.2`, `3.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: INNER JOIN; ON; join key.
- Technical reasoning objective: Inner joins keep only matching keys on both sides.
- Practical exercise: List orders with customer names using an inner join.
- Completion criteria: Demonstrate recall of inner join; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.5.2` Outer joins

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.5` Joins
- Decision: KEEP
- Learning objective: Use left/right outer joins to keep unmatched rows.
- Required prerequisites: `3.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: LEFT JOIN; unmatched NULL columns.
- Technical reasoning objective: Reports often need parents even when children are missing.
- Practical exercise: List all customers and their latest order, including customers with no orders.
- Completion criteria: Demonstrate recall of outer join; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.5.3` Join pitfalls

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.5` Joins
- Decision: KEEP
- Learning objective: Spot duplicate rows and accidental cross joins.
- Required prerequisites: `3.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cartesian product; duplicate join keys; filter placement.
- Technical reasoning objective: A missing join condition multiplies rows and corrupts totals.
- Practical exercise: Diagnose a query whose totals doubled after a join and repair it.
- Completion criteria: Demonstrate recall of join pitfalls; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.6` Aggregations

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.6.1` Aggregate functions

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.6` Aggregations
- Decision: KEEP
- Learning objective: Compute COUNT, SUM, AVG, MIN, and MAX over a result set.
- Required prerequisites: `3.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: COUNT; SUM; AVG; NULL handling in aggregates.
- Technical reasoning objective: Aggregates answer reporting questions without exporting every row.
- Practical exercise: Write queries for order count and revenue.
- Completion criteria: Demonstrate recall of aggregates; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.6.2` GROUP BY

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.6` Aggregations
- Decision: KEEP
- Learning objective: Group rows and aggregate within each group.
- Required prerequisites: `3.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: GROUP BY; grouped columns; per-group totals.
- Technical reasoning objective: Every selected non-aggregate column must be grouped or aggregated.
- Practical exercise: Report revenue per customer.
- Completion criteria: Demonstrate recall of GROUP BY; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.6.3` HAVING versus WHERE

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.6` Aggregations
- Decision: KEEP
- Learning objective: Filter groups with HAVING and rows with WHERE.
- Required prerequisites: `3.6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: HAVING; WHERE vs HAVING.
- Technical reasoning objective: WHERE runs before grouping; HAVING filters aggregated groups.
- Practical exercise: List customers whose order count is greater than 3.
- Completion criteria: Demonstrate recall of HAVING; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.7` Subqueries

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.7.1` Scalar and IN subqueries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.7` Subqueries
- Decision: KEEP
- Learning objective: Use a subquery to filter by a computed value or set.
- Required prerequisites: `3.4`, `3.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Scalar subquery; IN subquery.
- Technical reasoning objective: Subqueries express 'rows whose key is in this other result'.
- Practical exercise: Find customers who placed an order above the average order total.
- Completion criteria: Demonstrate recall of filter subqueries; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.7.2` Correlated subqueries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.7` Subqueries
- Decision: KEEP
- Learning objective: Write a correlated subquery that depends on the outer row.
- Required prerequisites: `3.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Correlation; EXISTS.
- Technical reasoning objective: Correlation re-evaluates the inner query per outer row.
- Practical exercise: List customers who have at least one unpaid order using EXISTS.
- Completion criteria: Demonstrate recall of correlated subquery; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.7.3` Subquery versus join

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.7` Subqueries
- Decision: KEEP
- Learning objective: Choose a join or subquery for a stated question and justify the choice.
- Required prerequisites: `3.7.2`, `3.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Join rewrite; EXISTS vs JOIN.
- Technical reasoning objective: Both can be correct; readability and duplication risk differ.
- Practical exercise: Rewrite one IN subquery as a join and compare the two forms.
- Completion criteria: Demonstrate recall of subquery versus join; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.8` Indexes

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.8.1` What an index changes

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.8` Indexes
- Decision: KEEP
- Learning objective: Explain how an index speeds lookup and why it is not free.
- Required prerequisites: `3.2`, `2.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Index; lookup vs write cost; sequential scan.
- Technical reasoning objective: Indexes help reads and cost writes plus storage.
- Practical exercise: Explain when a status filter would benefit from an index.
- Completion criteria: Demonstrate recall of index purpose; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.8.2` Choosing indexed columns

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.8` Indexes
- Decision: KEEP
- Learning objective: Propose indexes for real filter, join, and sort columns.
- Required prerequisites: `3.8.1`, `3.4`, `3.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Selectivity; composite index; join keys.
- Technical reasoning objective: Index the queries the application actually runs.
- Practical exercise: Propose indexes for an orders list filtered by customer and date.
- Completion criteria: Demonstrate recall of index choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.8.3` Index trade-offs

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.8` Indexes
- Decision: KEEP
- Learning objective: Identify over-indexing and unused indexes.
- Required prerequisites: `3.8.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Write amplification; unused index; covering idea at a high level.
- Technical reasoning objective: Too many indexes slow writes and confuse the planner.
- Practical exercise: Review a table with five indexes and recommend which to keep for the stated queries.
- Completion criteria: Demonstrate recall of index trade-offs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.9` Transactions

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.9.1` Transactions and atomicity

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.9` Transactions
- Decision: KEEP
- Learning objective: Group related writes so they commit or roll back together.
- Required prerequisites: `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: BEGIN; COMMIT; ROLLBACK; atomicity.
- Technical reasoning objective: Partial updates leave the system of record inconsistent.
- Practical exercise: Write a transfer or order-plus-lines transaction and explain a rollback case.
- Completion criteria: Demonstrate recall of atomicity; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.9.2` Commit, rollback, and failure

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.9` Transactions
- Decision: KEEP
- Learning objective: Decide when to commit and how a failure should undo work.
- Required prerequisites: `3.9.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Error path; rollback; idempotent retry preview.
- Technical reasoning objective: Application errors must not leave half-applied writes.
- Practical exercise: Describe the transaction boundary for creating an order and charging stock.
- Completion criteria: Demonstrate recall of commit and rollback; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.9.3` Transactions in application code

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.9` Transactions
- Decision: KEEP
- Learning objective: Place transaction boundaries around the unit of work, not around each statement.
- Required prerequisites: `3.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: `3.14`
- Core concepts: Unit of work; connection; short transactions.
- Technical reasoning objective: Too-small transactions lose atomicity; too-large ones hold locks too long.
- Practical exercise: Mark the start and end of a transaction in a short service method.
- Completion criteria: Demonstrate recall of transaction boundary; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.10` Isolation Levels

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.10.1` Read phenomena

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.10` Isolation Levels
- Decision: KEEP
- Learning objective: Describe dirty read, non-repeatable read, and phantom read.
- Required prerequisites: `3.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Dirty read; non-repeatable read; phantom.
- Technical reasoning objective: Isolation levels exist to prevent specific concurrent anomalies.
- Practical exercise: Match three concurrent scenarios to the anomaly they show.
- Completion criteria: Demonstrate recall of read phenomena; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.10.2` Isolation levels

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.10` Isolation Levels
- Decision: KEEP
- Learning objective: Choose an isolation level for a stated consistency need.
- Required prerequisites: `3.10.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Read committed; repeatable read; serializable at a practical level.
- Technical reasoning objective: Stronger isolation reduces anomalies and can reduce concurrency.
- Practical exercise: Recommend an isolation level for a balance read-then-write and justify it.
- Completion criteria: Demonstrate recall of isolation choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.10.3` Isolation trade-offs

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.10` Isolation Levels
- Decision: KEEP
- Learning objective: Explain the concurrency cost of stronger isolation.
- Required prerequisites: `3.10.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Blocking; retries; lost update.
- Technical reasoning objective: Default levels are a compromise; critical money paths may need more.
- Practical exercise: Describe a lost-update race and one way to prevent it.
- Completion criteria: Demonstrate recall of isolation trade-offs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.11` Query Optimisation

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.11.1` Reading a query plan

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.11` Query Optimisation
- Decision: KEEP
- Learning objective: Read a simple query plan and identify scans, joins, and estimated cost.
- Required prerequisites: `3.8`, `3.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: EXPLAIN; scan vs index lookup; join order.
- Technical reasoning objective: Optimisation starts from measurement, not guesswork.
- Practical exercise: Interpret a plan that sequential-scans a large filtered table.
- Completion criteria: Demonstrate recall of query plans; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.11.2` Rewriting a slow query

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.11` Query Optimisation
- Decision: KEEP
- Learning objective: Rewrite a query to reduce scanned rows or join work.
- Required prerequisites: `3.11.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: SARGAble predicates; avoid SELECT *; filter early.
- Technical reasoning objective: A better predicate or join often beats adding hardware.
- Practical exercise: Rewrite a query that wraps an indexed column in a function.
- Completion criteria: Demonstrate recall of query rewrite; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.11.3` Measuring before and after

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.11` Query Optimisation
- Decision: KEEP
- Learning objective: Compare latency or plan cost before and after a change.
- Required prerequisites: `3.11.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Baseline; after measurement; what was not changed.
- Technical reasoning objective: The roadmap requires evidence, not an assumed speed-up.
- Practical exercise: Write a short before/after note for one query change.
- Completion criteria: Demonstrate recall of measured optimisation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.12` Database Design

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.12.1` Normalisation for update safety

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.12` Database Design
- Decision: KEEP
- Learning objective: Normalise a small schema to reduce update anomalies.
- Required prerequisites: `3.1`, `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: 1NF–3NF at a practical level; repeating groups.
- Technical reasoning objective: Duplicated facts drift apart when only one copy is updated.
- Practical exercise: Split a denormalised order spreadsheet into related tables.
- Completion criteria: Demonstrate recall of normalisation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.12.2` Keys and relationships

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.12` Database Design
- Decision: KEEP
- Learning objective: Choose primary and foreign keys that enforce relationships.
- Required prerequisites: `3.12.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Primary key; foreign key; cascading caution.
- Technical reasoning objective: Foreign keys keep child rows attached to real parents.
- Practical exercise: Add foreign keys between customers, orders, and order lines.
- Completion criteria: Demonstrate recall of relational keys; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.12.3` When to denormalise

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.12` Database Design
- Decision: KEEP
- Learning objective: Justify a deliberate denormalisation with a measured read need.
- Required prerequisites: `3.12.2`, `3.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Read model; duplicated data; consistency cost.
- Technical reasoning objective: Denormalisation is a trade-off, not a starting design.
- Practical exercise: Decide whether an order-total cache column is justified and how it stays correct.
- Completion criteria: Demonstrate recall of deliberate denormalisation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.13` Data Quality

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.13.1` Constraints as quality gates

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.13` Data Quality
- Decision: KEEP
- Learning objective: Use database constraints to reject invalid writes.
- Required prerequisites: `3.2`, `3.12`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: NOT NULL; UNIQUE; CHECK; FK.
- Technical reasoning objective: Quality starts when bad data cannot enter the store.
- Practical exercise: Add constraints that reject a missing customer and a negative quantity.
- Completion criteria: Demonstrate recall of constraint quality; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.13.2` Request validation versus database rules

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.13` Data Quality
- Decision: KEEP
- Learning objective: Place validation at the API and still keep database constraints.
- Required prerequisites: `3.13.1`
- Recommended prerequisites: `6.2`
- Preview / cross-reference: none
- Core concepts: Request validation; constraint error; defence in depth.
- Technical reasoning objective: API checks improve errors; database rules remain the last line of defence.
- Practical exercise: Describe both the API error and the database rejection for the same bad write.
- Completion criteria: Demonstrate recall of layered validation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.13.3` Handling bad imports

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.13` Data Quality
- Decision: KEEP
- Learning objective: Reject or quarantine incomplete import rows instead of silently coercing them.
- Required prerequisites: `3.13.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Reject; quarantine; recorded exception.
- Technical reasoning objective: Silent coercion creates later retrieval and reporting errors.
- Practical exercise: Design an import rule for rows missing a required identifier.
- Completion criteria: Demonstrate recall of import quality; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.14` Concurrency & Locking

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.14.1` Locks and blocking

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.14` Concurrency & Locking
- Decision: KEEP
- Learning objective: Explain how row or table locks make one transaction wait for another.
- Required prerequisites: `3.9`, `3.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Lock; block; wait.
- Technical reasoning objective: Blocking is the usual cause of sudden latency spikes under write load.
- Practical exercise: Describe a two-transaction timeline where the second write waits.
- Completion criteria: Demonstrate recall of blocking; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.14.2` Deadlocks

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.14` Concurrency & Locking
- Decision: KEEP
- Learning objective: Recognise a deadlock and describe how the database resolves it.
- Required prerequisites: `3.14.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Deadlock; victim; retry.
- Technical reasoning objective: Deadlocks abort one transaction; the application must retry safely.
- Practical exercise: Show two transactions locking rows in opposite order and name the likely victim.
- Completion criteria: Demonstrate recall of deadlocks; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.14.3` Reducing lock contention

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.14` Concurrency & Locking
- Decision: KEEP
- Learning objective: Shorten transactions and access rows in a consistent order.
- Required prerequisites: `3.14.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Lock order; short transactions; hot rows.
- Technical reasoning objective: Most contention fixes are design fixes, not bigger servers.
- Practical exercise: Propose two changes that reduce contention on a popular counter row.
- Completion criteria: Demonstrate recall of contention reduction; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `3.15` Data at Scale

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `3.15.1` OLTP versus analytical stores

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.15` Data at Scale
- Decision: KEEP
- Learning objective: Distinguish the transactional app database from warehouse, lake, batch, and stream systems.
- Required prerequisites: `3.1`, `3.12`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: OLTP; warehouse; lake; batch; stream.
- Technical reasoning objective: The app database is for current state, not unbounded history.
- Practical exercise: Classify four workloads as OLTP or analytical and justify each.
- Completion criteria: Demonstrate recall of OLTP versus analytical; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `3.15.2` When the app database is the wrong tool

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `3.15` Data at Scale
- Decision: MERGE
- Merged from: `3.15.3`
- Learning objective: Name the point at which volume or history needs another system. Also: State what this curriculum will not build: Spark/warehouse pipelines unless a role requires them.
- Required prerequisites: `3.15.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Growth signals; lag; operational cost.; Scope boundary; literacy vs platform engineering.
- Technical reasoning objective: A second store is added only with a written reason. The roadmap keeps data-for-the-application in scope and warehouse engineering out.
- Practical exercise: Write a short note on whether order history reporting should stay on the OLTP database. Then: List which data questions belong in phase 3/11 and which would be a separate data-engineering track.
- Completion criteria: Demonstrate recall of scale boundary; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.1` PHP Runtime

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.1.1` PHP request lifecycle

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.1` PHP Runtime
- Decision: KEEP
- Learning objective: Describe how a PHP request starts, runs, and ends.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Request; bootstrap; response; process lifetime.
- Technical reasoning objective: PHP is typically request-scoped, which changes how state and resources are handled.
- Practical exercise: Trace one HTTP request through a small PHP script and name what dies at the end.
- Completion criteria: Demonstrate recall of request lifecycle; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.1.2` Configuration and the runtime

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.1` PHP Runtime
- Decision: KEEP
- Learning objective: Read runtime configuration and explain why secrets do not belong in source.
- Required prerequisites: `4.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: php.ini; environment; error display; extensions.
- Technical reasoning objective: php.ini and environment settings change error display, limits, and extensions.
- Practical exercise: List three runtime settings that should differ between local and production.
- Completion criteria: Demonstrate recall of runtime configuration; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.1.3` Errors versus exceptions

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.1` PHP Runtime
- Decision: KEEP
- Learning objective: Distinguish PHP errors, warnings, and exceptions and handle them deliberately.
- Required prerequisites: `4.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Error; warning; exception; fail closed.
- Technical reasoning objective: Silent warnings become production defects.
- Practical exercise: Convert a function that emits a warning on bad input into one that throws or returns a clear error.
- Completion criteria: Demonstrate recall of error handling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.2` Variables & Scope

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.2.1` PHP variables and types

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.2` Variables & Scope
- Decision: KEEP
- Learning objective: Use PHP variables, scalar types, and type juggling safely.
- Required prerequisites: `4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Variables; scalar types; `===`; type juggling.
- Technical reasoning objective: Loose comparison hides bugs that strict comparison would catch.
- Practical exercise: Predict `==` and `===` results for mixed string/number pairs.
- Completion criteria: Demonstrate recall of types and comparison; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.2.2` Scope in PHP

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.2` Variables & Scope
- Decision: KEEP
- Learning objective: Explain local, global, and static scope in PHP functions.
- Required prerequisites: `4.2.1`, `1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Local scope; `global`; `static`; `use` preview.
- Technical reasoning objective: PHP functions do not close over outer locals unless `use` is declared.
- Practical exercise: Fix a function that expected an outer variable to be visible automatically.
- Completion criteria: Demonstrate recall of PHP scope; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.2.3` Arrays as maps and lists

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.2` Variables & Scope
- Decision: KEEP
- Learning objective: Use PHP arrays as both lists and dictionaries.
- Required prerequisites: `4.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Indexed vs associative; foreach; JSON list vs object.
- Technical reasoning objective: PHP arrays are ordered maps, which affects iteration and JSON encoding.
- Practical exercise: Build an associative array and show how `json_encode` represents it.
- Completion criteria: Demonstrate recall of PHP arrays; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.3` Functions & Closures

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.3.1` Functions and return values

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.3` Functions & Closures
- Decision: KEEP
- Learning objective: Write PHP functions with typed parameters and explicit returns.
- Required prerequisites: `4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Parameters; return types; default values.
- Technical reasoning objective: Typed signatures make WordPress and Laravel code easier to reason about.
- Practical exercise: Write a typed function that validates input and returns a result or throws.
- Completion criteria: Demonstrate recall of typed functions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.3.2` Closures, capture, and callable patterns

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.3` Functions & Closures
- Decision: MERGE
- Merged from: `4.3.3`
- Learning objective: Use closures and `use` to capture outer variables. Also: Pass functions as values for map/filter style work.
- Required prerequisites: `4.3.1`, `1.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Closure; `use`; by-value vs by-reference capture.; Callable; `array_map`; `array_filter`.
- Technical reasoning objective: Callbacks in PHP need an explicit capture list. Functional callbacks appear throughout PHP frameworks.
- Practical exercise: Write a callback that captures a threshold with `use` and filters a list. Then: Transform a list of records with `array_map` and keep only valid rows.
- Completion criteria: Demonstrate recall of PHP closures; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.4` OOP Fundamentals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.4.1` Classes and objects in PHP

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.4` OOP Fundamentals
- Decision: KEEP
- Learning objective: Declare a PHP class, construct objects, and call methods.
- Required prerequisites: `4.3`, `1.6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: class; constructor; `$this`; visibility preview.
- Technical reasoning objective: PHP OOP is the base for WordPress plugins and Laravel services.
- Practical exercise: Implement a small PHP class with a constructor and one method.
- Completion criteria: Demonstrate recall of PHP classes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.4.2` Visibility and encapsulation

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.4` OOP Fundamentals
- Decision: KEEP
- Learning objective: Use public, protected, and private members deliberately.
- Required prerequisites: `4.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: public; protected; private; getters when needed.
- Technical reasoning objective: Visibility is PHP's main encapsulation tool.
- Practical exercise: Hide internal state behind private properties and a public method.
- Completion criteria: Demonstrate recall of visibility; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.4.3` Constructors and invariants

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.4` OOP Fundamentals
- Decision: KEEP
- Learning objective: Enforce object invariants in the constructor.
- Required prerequisites: `4.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Constructor validation; invariant.
- Technical reasoning objective: An object should not exist in an invalid state.
- Practical exercise: Reject construction of an account with a negative opening balance.
- Completion criteria: Demonstrate recall of invariants; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.5` Inheritance & Interfaces

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.5.1` Inheritance in PHP

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.5` Inheritance & Interfaces
- Decision: KEEP
- Learning objective: Extend a PHP class and override a method.
- Required prerequisites: `4.4`, `1.6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: extends; parent::; override.
- Technical reasoning objective: Inheritance is common in frameworks; it still needs a stable parent contract.
- Practical exercise: Create a subclass that overrides a method and calls the parent.
- Completion criteria: Demonstrate recall of PHP inheritance; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.5.2` Interfaces

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.5` Inheritance & Interfaces
- Decision: KEEP
- Learning objective: Define an interface and implement it in more than one class.
- Required prerequisites: `4.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: interface; implements; polymorphic call.
- Technical reasoning objective: Interfaces let callers depend on a contract rather than a concrete class.
- Practical exercise: Write two implementations of a `Logger` interface and a caller that accepts either.
- Completion criteria: Demonstrate recall of interfaces; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.5.3` Abstract classes versus interfaces

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.5` Inheritance & Interfaces
- Decision: KEEP
- Learning objective: Choose an abstract class or an interface for a stated design.
- Required prerequisites: `4.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: abstract class; shared code vs contract.
- Technical reasoning objective: Abstract classes share implementation; interfaces share only the contract.
- Practical exercise: Decide which tool fits a payment-provider contract and justify the choice.
- Completion criteria: Demonstrate recall of abstract versus interface; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.6` Composer

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.6.1` Composer packages and autoloading

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.6` Composer
- Decision: KEEP
- Learning objective: Install a package with Composer and autoload project classes.
- Required prerequisites: `4.1`, `4.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: composer.json; vendor; PSR-4 autoload.
- Technical reasoning objective: Modern PHP projects depend on Composer rather than manual requires.
- Practical exercise: Add a PSR-4 autoload rule and load a project class without a manual require.
- Completion criteria: Demonstrate recall of Composer autoload; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.6.2` Version constraints and project scripts

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.6` Composer
- Decision: MERGE
- Merged from: `4.6.3`
- Learning objective: Read and write Composer version constraints. Also: Run project scripts for lint or tests through Composer.
- Required prerequisites: `4.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Semantic versions; lock file; update vs install.; composer scripts; reproducible commands.
- Technical reasoning objective: Unbounded constraints make builds unreproducible. A shared script keeps local and CI commands the same.
- Practical exercise: Explain the difference between `composer install` and `composer update`. Then: Add a Composer script that runs the project's test command.
- Completion criteria: Demonstrate recall of version constraints; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.7` Dependency Injection

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.7.1` Dependency injection basics

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.7` Dependency Injection
- Decision: KEEP
- Learning objective: Pass collaborators into a class instead of constructing them inside it.
- Required prerequisites: `4.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Constructor injection; collaborator; hard-coded new.
- Technical reasoning objective: Injection keeps boundaries replaceable and testable.
- Practical exercise: Refactor a class that constructs its own mailer so the mailer is injected.
- Completion criteria: Demonstrate recall of constructor injection; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.7.2` Containers at a practical level

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.7` Dependency Injection
- Decision: KEEP
- Learning objective: Explain what a DI container resolves and why a class should not fetch everything from it.
- Required prerequisites: `4.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Container; resolve; service locator smell.
- Technical reasoning objective: Service location hides dependencies; constructor injection keeps them visible.
- Practical exercise: Identify one service-locator call and rewrite it as constructor injection.
- Completion criteria: Demonstrate recall of container versus locator; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.7.3` Testing with substitutes

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.7` Dependency Injection
- Decision: KEEP
- Learning objective: Replace an injected dependency with a test double.
- Required prerequisites: `4.7.2`
- Recommended prerequisites: `10.2`
- Preview / cross-reference: none
- Core concepts: Fake; stub; unit boundary.
- Technical reasoning objective: DI is what makes unit tests possible without the real network or database.
- Practical exercise: Unit-test a service with a fake repository.
- Completion criteria: Demonstrate recall of test doubles; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.8` Design Patterns

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.8.1` Recognising common patterns

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.8` Design Patterns
- Decision: KEEP
- Learning objective: Identify factory, strategy, adapter, and decorator in existing code.
- Required prerequisites: `4.5`, `4.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Factory; strategy; adapter; decorator.
- Technical reasoning objective: Patterns are shared names for recurring designs, not goals in themselves.
- Practical exercise: Label three short snippets with the pattern they use.
- Completion criteria: Demonstrate recall of pattern recognition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.8.2` Applying one pattern to a boundary

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.8` Design Patterns
- Decision: KEEP
- Learning objective: Apply a single pattern to isolate an external dependency.
- Required prerequisites: `4.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Adapter boundary; strategy swap.
- Technical reasoning objective: Adapters keep vendor APIs from leaking through the application.
- Practical exercise: Wrap a third-party mail API behind an application interface.
- Completion criteria: Demonstrate recall of pattern application; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.8.3` When not to add a pattern

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.8` Design Patterns
- Decision: KEEP
- Learning objective: Reject a pattern that adds indirection without a current need.
- Required prerequisites: `4.8.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: YAGNI; indirection cost.
- Technical reasoning objective: Premature patterns make small code harder to follow.
- Practical exercise: Review a tiny script that introduced three factories and simplify it.
- Completion criteria: Demonstrate recall of pattern restraint; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.9` WordPress Internals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.9.1` WordPress request and hook model

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.9` WordPress Internals
- Decision: KEEP
- Learning objective: Explain how WordPress loads plugins and fires actions and filters.
- Required prerequisites: `4.4`, `4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Plugin load; action; filter; hook priority.
- Technical reasoning objective: Plugin behaviour is hook-driven rather than a standalone main().
- Practical exercise: Register one action and one filter and describe when each runs.
- Completion criteria: Demonstrate recall of hooks; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.9.2` Data access with WordPress APIs

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.9` WordPress Internals
- Decision: KEEP
- Learning objective: Read and write WordPress data through official APIs rather than raw SQL where possible.
- Required prerequisites: `4.9.1`, `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: WP_Query or equivalent; sanitise; escape.
- Technical reasoning objective: APIs preserve caches, sanitisation, and compatibility.
- Practical exercise: Fetch published posts with an official query API and escape output.
- Completion criteria: Demonstrate recall of WordPress data APIs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.9.3` Plugin boundaries and safety

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.9` WordPress Internals
- Decision: KEEP
- Learning objective: Keep plugin code from leaking globals, unsanitised input, or unescaped output.
- Required prerequisites: `4.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: `4.11`
- Core concepts: Nonce preview; sanitise; escape; capability check preview.
- Technical reasoning objective: Most WordPress security issues start at input and output boundaries.
- Practical exercise: Review a short plugin snippet and mark missing sanitise/escape/capability checks.
- Completion criteria: Demonstrate recall of plugin safety; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.10` Laravel Concepts

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.10.1` Laravel request lifecycle

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.10` Laravel Concepts
- Decision: KEEP
- Learning objective: Describe routing, middleware, controller, and response in Laravel.
- Required prerequisites: `4.7`, `4.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Route; middleware; controller; response.
- Technical reasoning objective: Laravel is the structured PHP application path after raw PHP and WordPress.
- Practical exercise: Trace one request from route to controller to JSON response.
- Completion criteria: Demonstrate recall of Laravel lifecycle; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.10.2` Service container and providers

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.10` Laravel Concepts
- Decision: KEEP
- Learning objective: Bind an interface in the container and resolve it in a controller.
- Required prerequisites: `4.10.1`, `4.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Binding; provider; constructor resolution.
- Technical reasoning objective: Laravel's container is the framework form of dependency injection.
- Practical exercise: Bind a repository interface and inject it into a controller.
- Completion criteria: Demonstrate recall of Laravel container; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.10.3` Eloquent and migrations at a survey level

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.10` Laravel Concepts
- Decision: KEEP
- Learning objective: Explain Eloquent models and migrations as Laravel's data path.
- Required prerequisites: `4.10.2`, `3.12`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Model; migration; mass assignment caution.
- Technical reasoning objective: This is a survey; SQL depth stays in phase 3.
- Practical exercise: Write a migration for one table and a model that reads it.
- Completion criteria: Demonstrate recall of Eloquent survey; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `4.11` Security & Performance

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `4.11.1` Injection, XSS, validation, and output encoding

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.11` Security & Performance
- Decision: REFINE
- Learning objective: Validate input and escape output for the destination context.
- Required prerequisites: `4.1`, `4.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Validate; sanitise; escape; SQL injection.
- Technical reasoning objective: Injection and XSS start when untrusted data is trusted.
- Practical exercise: Fix a snippet that concatenates request input into SQL and HTML.
- Completion criteria: Demonstrate recall of input and output safety; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.11.2` Authentication and session safety in PHP apps

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.11` Security & Performance
- Decision: KEEP
- Learning objective: Protect authenticated actions with sessions, CSRF tokens, and capability checks.
- Required prerequisites: `4.11.1`
- Recommended prerequisites: `6.3`
- Preview / cross-reference: none
- Core concepts: Session; CSRF; capability/authorisation.
- Technical reasoning objective: A logged-in cookie is not enough if any site can trigger the action.
- Practical exercise: Add a CSRF check and a capability check to a state-changing form handler.
- Completion criteria: Demonstrate recall of session safety; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `4.11.3` PHP performance basics

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `4.11` Security & Performance
- Decision: KEEP
- Learning objective: Identify N+1 queries, missing caches, and expensive work in a request.
- Required prerequisites: `4.11.2`, `3.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: N+1; opcode cache; request-time work.
- Technical reasoning objective: PHP performance problems are usually I/O and query shape, not micro-optimised syntax.
- Practical exercise: Find an N+1 loop in a short listing page and propose a fix.
- Completion criteria: Demonstrate recall of PHP performance; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `5.1` Python Runtime

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `5.1.1` Python execution model

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.1` Python Runtime
- Decision: KEEP
- Learning objective: Describe how Python runs a module, including import and `__name__`.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Interpreter; module; import; `__name__ == '__main__'`.
- Technical reasoning objective: Scripts and libraries share files; the entry-point guard keeps import side effects safe.
- Practical exercise: Split a script into importable functions and a main guard.
- Completion criteria: Demonstrate recall of module execution; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.1.2` Errors and tracebacks

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.1` Python Runtime
- Decision: REFINE
- Previous proposal ID: `5.1.3`
- Learning objective: Read a traceback and locate the failing frame.
- Required prerequisites: `5.1.1`
- Recommended prerequisites: `5.5.1`
- Preview / cross-reference: none
- Core concepts: Exception; traceback; raise.
- Technical reasoning objective: Debugging starts from the traceback, not from random prints.
- Practical exercise: Read a three-frame traceback and name the failing function and cause.
- Completion criteria: Demonstrate recall of tracebacks; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `5.2` Variables & Memory

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `5.2.1` Names, mutability, copying, and identity

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.2` Variables & Memory
- Decision: MERGE
- Merged from: `5.2.3`
- Learning objective: Distinguish a name binding from the object it refers to, including mutable defaults. Also: Predict aliasing and choose shallow or deep copy.
- Required prerequisites: `5.1`, `1.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Binding; mutable vs immutable; default argument pitfall.; Alias; copy; deepcopy.
- Technical reasoning objective: Python variables are names bound to objects, similar to JavaScript references. Assignment never copies a list or dict.
- Practical exercise: Fix a function that uses a mutable default list. Then: Show that `b = a` aliases a list, then make an independent copy.
- Completion criteria: Demonstrate recall of mutability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.2.2` Core collections

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.2` Variables & Memory
- Decision: KEEP
- Learning objective: Choose list, tuple, dict, or set for a stated task.
- Required prerequisites: `5.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: list; tuple; dict; set.
- Technical reasoning objective: The collection type encodes whether order, uniqueness, or lookup matters.
- Practical exercise: Pick a collection for ordered items, unique tags, and id lookup.
- Completion criteria: Demonstrate recall of collection choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `5.3` Functions & Closures

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `5.3.1` Functions, arguments, and returns

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.3` Functions & Closures
- Decision: KEEP
- Learning objective: Write Python functions with clear arguments, defaults, and returns.
- Required prerequisites: `5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: def; positional/keyword; return; None.
- Technical reasoning objective: Keyword arguments and explicit returns keep call sites readable.
- Practical exercise: Write a function with a keyword-only option and a documented return value.
- Completion criteria: Demonstrate recall of Python functions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.3.2` Scope and closures in Python

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.3` Functions & Closures
- Decision: KEEP
- Learning objective: Use LEGB scope and closures, including the late-binding loop pitfall.
- Required prerequisites: `5.3.1`, `1.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: LEGB; closure; late binding.
- Technical reasoning objective: Python closures capture names, so loop variables can surprise callbacks.
- Practical exercise: Fix a list of lambdas that all see the last loop value.
- Completion criteria: Demonstrate recall of Python closures; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.3.3` Iterators, generators, and functional tools

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.3` Functions & Closures
- Decision: KEEP
- Learning objective: Use comprehensions, generators, and map/filter style tools appropriately.
- Required prerequisites: `5.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Comprehension; generator; yield; map/filter.
- Technical reasoning objective: Lazy iteration matters for large inputs; comprehensions stay readable for small ones.
- Practical exercise: Write a generator that yields parsed rows from an iterable of lines.
- Completion criteria: Demonstrate recall of iteration tools; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `5.4` OOP Fundamentals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `5.4.1` Python classes and instances

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.4` OOP Fundamentals
- Decision: KEEP
- Learning objective: Define a class, initialise instance state, and call methods.
- Required prerequisites: `5.3`, `1.6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: class; `__init__`; self; instance attributes.
- Technical reasoning objective: Python OOP is the base for FastAPI services and domain models.
- Practical exercise: Implement a small class with initial state and one method.
- Completion criteria: Demonstrate recall of Python classes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.4.2` Encapsulation and properties

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.4` OOP Fundamentals
- Decision: KEEP
- Learning objective: Hide internal state and expose a property when validation is needed.
- Required prerequisites: `5.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Underscore convention; property; validation.
- Technical reasoning objective: Python uses convention plus properties rather than private-field syntax.
- Practical exercise: Add a property that rejects a negative quantity.
- Completion criteria: Demonstrate recall of properties; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.4.3` Inheritance and composition in Python

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.4` OOP Fundamentals
- Decision: KEEP
- Learning objective: Choose inheritance or composition for a Python design.
- Required prerequisites: `5.4.2`, `1.6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Inheritance; composition; duck typing.
- Technical reasoning objective: The same substitutability rules from `1.6.4` apply here.
- Practical exercise: Implement two collaborators by composition rather than a deep subclass tree.
- Completion criteria: Demonstrate recall of Python composition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `5.5` Packages & Virtual Environments

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `5.5.1` Interpreter version and virtual environments

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.5` Packages & Virtual Environments
- Decision: MERGE
- Merged from: `5.1.2`
- Learning objective: Create a venv, install packages into it, and run the project interpreter. Also: Explain why a project pins a Python version and isolated environment.
- Required prerequisites: `5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: venv; activate; pip; interpreter path.; Interpreter version; venv preview; PATH.
- Technical reasoning objective: Isolation keeps project dependencies off the global interpreter. Global site-packages make builds unreproducible.
- Practical exercise: Create a venv and show that `python -c` uses that environment. Then: Show which interpreter a project uses and why that matters for CI.
- Completion criteria: Demonstrate recall of venv use; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.5.2` Dependency files

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.5` Packages & Virtual Environments
- Decision: KEEP
- Learning objective: Record direct dependencies and explain lock or pin files.
- Required prerequisites: `5.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: requirements or pyproject; pins; install from file.
- Technical reasoning objective: Unpinned installs drift between machines and CI.
- Practical exercise: Write a minimal dependency file and install from it in a fresh venv.
- Completion criteria: Demonstrate recall of dependency files; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.5.3` Package layout

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.5` Packages & Virtual Environments
- Decision: KEEP
- Learning objective: Lay out an importable package rather than a pile of scripts.
- Required prerequisites: `5.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Package; module; import path.
- Technical reasoning objective: FastAPI and tests need a stable import path.
- Practical exercise: Move two modules into a package and import them from a test.
- Completion criteria: Demonstrate recall of package layout; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `5.6` AsyncIO

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `5.6.1` Async versus sync I/O

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.6` AsyncIO
- Decision: KEEP
- Learning objective: Explain when asyncio helps and when it does not.
- Required prerequisites: `5.3`, `1.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Coroutine; event loop; await; blocking call.
- Technical reasoning objective: Async concurrency helps waiting on I/O; it does not speed CPU-bound work.
- Practical exercise: Identify which of three tasks is I/O-bound and a candidate for async.
- Completion criteria: Demonstrate recall of async suitability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.6.2` Writing and awaiting coroutines

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.6` AsyncIO
- Decision: KEEP
- Learning objective: Write async functions and await concurrent I/O.
- Required prerequisites: `5.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: async def; await; gather.
- Technical reasoning objective: Forgetting await returns a coroutine object instead of a result.
- Practical exercise: Fetch two URLs concurrently with `asyncio.gather` or equivalent fakes.
- Completion criteria: Demonstrate recall of await and gather; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.6.3` Async pitfalls

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.6` AsyncIO
- Decision: KEEP
- Learning objective: Spot blocking calls inside async code and unbounded task creation.
- Required prerequisites: `5.6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Blocking library; task leak; timeout.
- Technical reasoning objective: One blocking call can stall the whole event loop.
- Practical exercise: Find a `time.sleep` inside async code and replace it with a non-blocking wait.
- Completion criteria: Demonstrate recall of async pitfalls; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `5.7` Testing

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `5.7.1` Unit tests with pytest

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.7` Testing
- Decision: KEEP
- Learning objective: Write a focused unit test for a pure function.
- Required prerequisites: `5.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: pytest; arrange/act/assert; failure output.
- Technical reasoning objective: The testing pyramid starts with fast unit tests.
- Practical exercise: Write tests for a function, including one failing edge case that you then fix.
- Completion criteria: Demonstrate recall of unit tests; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.7.2` Fixtures and isolation

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.7` Testing
- Decision: KEEP
- Learning objective: Use fixtures to set up isolated test data.
- Required prerequisites: `5.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Fixture; scope; isolation.
- Technical reasoning objective: Shared mutable fixtures make tests order-dependent.
- Practical exercise: Replace duplicated setup with a fixture and keep tests independent.
- Completion criteria: Demonstrate recall of fixtures; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.7.3` Integration tests for I/O boundaries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.7` Testing
- Decision: KEEP
- Learning objective: Write an integration test that hits a real or local database/HTTP boundary.
- Required prerequisites: `5.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: `5.8`
- Core concepts: Integration test; test database; HTTP client.
- Technical reasoning objective: Unit tests cannot prove SQL or HTTP wiring.
- Practical exercise: Write one API or repository integration test and explain what it proves.
- Completion criteria: Demonstrate recall of integration tests; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `5.8` FastAPI

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `5.8.1` FastAPI routes and validation

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.8` FastAPI
- Decision: KEEP
- Learning objective: Define a route with request and response models.
- Required prerequisites: `5.5`, `5.7`
- Recommended prerequisites: `6.2`
- Preview / cross-reference: none
- Core concepts: Path operation; Pydantic model; status code.
- Technical reasoning objective: The API contract starts with typed request validation.
- Practical exercise: Create a POST endpoint that rejects a missing required field.
- Completion criteria: Demonstrate recall of route validation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.8.2` Dependencies and boundaries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.8` FastAPI
- Decision: KEEP
- Learning objective: Inject database or auth dependencies into route handlers.
- Required prerequisites: `5.8.1`, `4.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Depends; repository boundary; settings.
- Technical reasoning objective: Handlers should not construct infrastructure inline.
- Practical exercise: Move database access behind a dependency and keep the handler thin.
- Completion criteria: Demonstrate recall of FastAPI dependencies; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.8.3` API tests for FastAPI

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.8` FastAPI
- Decision: KEEP
- Learning objective: Test a FastAPI app with the test client.
- Required prerequisites: `5.8.2`, `5.7.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: TestClient; status; JSON body.
- Technical reasoning objective: Contract tests lock status codes and response shape.
- Practical exercise: Write tests for one success path and one validation failure.
- Completion criteria: Demonstrate recall of API tests; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `5.9` Production Python

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `5.9.1` Configuration and secrets

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.9` Production Python
- Decision: KEEP
- Learning objective: Load configuration from the environment and keep secrets out of source.
- Required prerequisites: `5.8`, `5.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Environment; settings object; missing secret.
- Technical reasoning objective: Production Python fails closed when required settings are missing.
- Practical exercise: Load a required setting from the environment and fail if it is absent.
- Completion criteria: Demonstrate recall of configuration; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.9.2` Logging and health

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.9` Production Python
- Decision: KEEP
- Learning objective: Emit structured logs and a health endpoint.
- Required prerequisites: `5.9.1`
- Recommended prerequisites: none
- Preview / cross-reference: `10.4`
- Core concepts: Logger; request id; health route.
- Technical reasoning objective: Production diagnosis needs logs and a cheap liveness check.
- Practical exercise: Add a health route and a log line for one failed request.
- Completion criteria: Demonstrate recall of logging and health; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `5.9.3` Packaging for deployment

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `5.9` Production Python
- Decision: KEEP
- Learning objective: Prepare the app to run under a production server and container later.
- Required prerequisites: `5.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: `8.1`
- Core concepts: ASGI server; process; container preview.
- Technical reasoning objective: The development reload server is not the production process.
- Practical exercise: Document the production start command and how it differs from local reload.
- Completion criteria: Demonstrate recall of production start; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.1` HTTP Fundamentals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.1.1` HTTP messages

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.1` HTTP Fundamentals
- Decision: REFINE
- Learning objective: Identify method, URL, headers, and body in a request and response.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Request; response; headers; body.
- Technical reasoning objective: Every API and integration starts from the HTTP message shape.
- Practical exercise: Label the parts of a sample GET and POST exchange.
- Completion criteria: Demonstrate recall of HTTP messages; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.1.2` Methods, status codes, and safety

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.1` HTTP Fundamentals
- Decision: KEEP
- Learning objective: Choose methods and status codes, including safe and idempotent methods.
- Required prerequisites: `6.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: GET/POST/PUT/PATCH/DELETE; 2xx/4xx/5xx; idempotency.
- Technical reasoning objective: Retries are only safe when the method and handler allow them.
- Practical exercise: Pick status codes for created, validation failure, missing resource, and server error.
- Completion criteria: Demonstrate recall of methods and status; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.1.3` Headers, content types, and caching hints

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.1` HTTP Fundamentals
- Decision: KEEP
- Learning objective: Use content type, auth, and cache headers correctly.
- Required prerequisites: `6.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Content-Type; Authorization; Cache-Control preview.
- Technical reasoning objective: Wrong content types and missing cache headers cause client and proxy bugs.
- Practical exercise: Write request headers for a JSON POST and explain one cache header on a GET.
- Completion criteria: Demonstrate recall of HTTP headers; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.2` REST APIs

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.2.1` Resource-oriented API design

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.2` REST APIs
- Decision: KEEP
- Learning objective: Model resources and URLs for a small domain.
- Required prerequisites: `6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Resource; collection; identifier; nested resource caution.
- Technical reasoning objective: REST APIs stay predictable when URLs name resources, not actions, unless an action is truly needed.
- Practical exercise: Design URLs for customers and orders.
- Completion criteria: Demonstrate recall of resource design; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.2.2` Validation, errors, and pagination

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.2` REST APIs
- Decision: KEEP
- Learning objective: Return consistent validation errors and paginated lists.
- Required prerequisites: `6.2.1`, `3.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: 400 vs 422; error body; page/limit or cursor.
- Technical reasoning objective: Clients and later n8n/APIM integrations depend on stable error and page shapes.
- Practical exercise: Specify the JSON error body and list-page shape for one endpoint.
- Completion criteria: Demonstrate recall of errors and pagination; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.2.3` Idempotency and versioning

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.2` REST APIs
- Decision: KEEP
- Learning objective: Make retried writes safe and evolve the API without breaking clients.
- Required prerequisites: `6.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Idempotency key; PUT vs POST; versioning.
- Technical reasoning objective: Integrators retry; breaking changes need a version or compatibility rule.
- Practical exercise: Design a create-order retry that does not insert twice.
- Completion criteria: Demonstrate recall of idempotent writes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.3` Authentication

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.3.1` Authentication versus authorisation

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.3` Authentication
- Decision: KEEP
- Learning objective: Separate who the caller is from what the caller may do.
- Required prerequisites: `6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: AuthN; AuthZ; principal.
- Technical reasoning objective: A valid login does not grant every action.
- Practical exercise: Give one example of failed authentication and one of failed authorisation.
- Completion criteria: Demonstrate recall of authN versus authZ; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.3.2` Credential and token authentication

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.3` Authentication
- Decision: KEEP
- Learning objective: Authenticate an API caller with a key, session, or token.
- Required prerequisites: `6.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: API key; bearer token; 401.
- Technical reasoning objective: Protected routes must reject missing or invalid credentials.
- Practical exercise: Protect one route and show the unauthenticated response.
- Completion criteria: Demonstrate recall of API authentication; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.3.3` Password and secret handling

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.3` Authentication
- Decision: KEEP
- Learning objective: Store password hashes and keep secrets out of logs and source.
- Required prerequisites: `6.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hash; salt; secret storage.
- Technical reasoning objective: Plaintext credentials are a production incident waiting to happen.
- Practical exercise: Review a login snippet and mark any plaintext password or logged secret.
- Completion criteria: Demonstrate recall of credential handling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.4` Authorization

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.4.1` Permissions and roles

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.4` Authorization
- Decision: KEEP
- Learning objective: Model roles or permissions for a small API.
- Required prerequisites: `6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Role; permission; least privilege.
- Technical reasoning objective: Authorisation needs an explicit policy, not scattered if-checks alone.
- Practical exercise: Define who may read and who may delete an order.
- Completion criteria: Demonstrate recall of roles and permissions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.4.2` Enforcing authorisation on each request

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.4` Authorization
- Decision: KEEP
- Learning objective: Check authorisation in the handler or middleware for every protected action.
- Required prerequisites: `6.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: 403; object-level check; deny by default.
- Technical reasoning objective: Hidden UI buttons are not access control.
- Practical exercise: Add an object-level check so a user cannot read another user's order.
- Completion criteria: Demonstrate recall of request enforcement; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.4.3` Authorisation failures and auditing

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.4` Authorization
- Decision: KEEP
- Learning objective: Fail closed and record denied attempts.
- Required prerequisites: `6.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Fail closed; audit log.
- Technical reasoning objective: Silent allow-on-error is an authorisation bug.
- Practical exercise: Describe the response and log line for a denied delete.
- Completion criteria: Demonstrate recall of fail closed; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.5` Sessions & Cookies

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.5.1` Server sessions

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.5` Sessions & Cookies
- Decision: KEEP
- Learning objective: Create a server session and associate it with a browser cookie.
- Required prerequisites: `6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Session id; server store; expiry.
- Technical reasoning objective: Sessions keep server-side state while the cookie only carries an identifier.
- Practical exercise: Describe login, session create, and logout for a cookie session.
- Completion criteria: Demonstrate recall of sessions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.5.2` Cookie attributes

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.5` Sessions & Cookies
- Decision: KEEP
- Learning objective: Set Secure, HttpOnly, SameSite, and expiry on session cookies.
- Required prerequisites: `6.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: HttpOnly; Secure; SameSite; expiry.
- Technical reasoning objective: Cookie flags reduce theft and cross-site sending.
- Practical exercise: Write the cookie attributes for a production session cookie and justify each.
- Completion criteria: Demonstrate recall of cookie flags; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.5.3` CSRF with cookie sessions

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.5` Sessions & Cookies
- Decision: KEEP
- Learning objective: Protect cookie-authenticated writes against CSRF.
- Required prerequisites: `6.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: CSRF token; SameSite; unsafe methods.
- Technical reasoning objective: Browsers send cookies automatically, so state-changing requests need an extra check.
- Practical exercise: Add a CSRF token check to a cookie-authenticated POST.
- Completion criteria: Demonstrate recall of CSRF; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.6` JWT

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.6.1` JWT structure and claims

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.6` JWT
- Decision: KEEP
- Learning objective: Read a JWT header, payload, and signature and name standard claims.
- Required prerequisites: `6.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Header; payload; signature; exp; sub.
- Technical reasoning objective: A JWT is a signed token, not an encrypted secret store.
- Practical exercise: Decode a sample JWT payload and identify expiry and subject.
- Completion criteria: Demonstrate recall of JWT claims; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.6.2` Issuing and validating tokens

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.6` JWT
- Decision: KEEP
- Learning objective: Validate signature, expiry, and audience before trusting claims.
- Required prerequisites: `6.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Signature check; expiry; audience/issuer.
- Technical reasoning objective: An unsigned or expired token must be rejected.
- Practical exercise: List the validation steps for an incoming bearer token.
- Completion criteria: Demonstrate recall of token validation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.6.3` JWT trade-offs

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.6` JWT
- Decision: KEEP
- Learning objective: Explain revocation, storage, and size trade-offs versus server sessions.
- Required prerequisites: `6.6.2`, `6.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Revocation; storage; XSS/CSRF differences.
- Technical reasoning objective: JWTs simplify some APIs and complicate logout and revocation.
- Practical exercise: Choose session or JWT for a browser app and an API client, with reasons.
- Completion criteria: Demonstrate recall of JWT trade-offs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.7` OAuth

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.7.1` OAuth and OIDC roles

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.7` OAuth
- Decision: REFINE
- Learning objective: Name the resource owner, client, authorisation server, and resource server.
- Required prerequisites: `6.3`, `6.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Roles; authorisation code; client credentials overview.
- Technical reasoning objective: OAuth delegates access without sharing the user's password with the client.
- Practical exercise: Label the four roles in a 'login with Entra' diagram.
- Completion criteria: Demonstrate recall of OAuth roles; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.7.2` Authorisation code with PKCE

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.7` OAuth
- Decision: KEEP
- Learning objective: Describe the authorisation-code flow with PKCE for a public client.
- Required prerequisites: `6.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Code; PKCE; redirect URI; token exchange.
- Technical reasoning objective: PKCE protects public clients that cannot keep a client secret.
- Practical exercise: Order the PKCE steps from login redirect to API call.
- Completion criteria: Demonstrate recall of PKCE flow; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.7.3` Scopes and consent

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.7` OAuth
- Decision: KEEP
- Learning objective: Request the minimum scopes and explain consent.
- Required prerequisites: `6.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Scope; consent; least privilege.
- Technical reasoning objective: Over-broad scopes increase blast radius if a token leaks.
- Practical exercise: Choose scopes for a read-only calendar client.
- Completion criteria: Demonstrate recall of scopes; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.8` Caching

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.8.1` When to cache

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.8` Caching
- Decision: KEEP
- Learning objective: Decide to cache only after a measured read bottleneck.
- Required prerequisites: `6.2`, `3.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hit/miss; TTL; measured need.
- Technical reasoning objective: The roadmap adds cache after measurement, not by habit.
- Practical exercise: Given a profile, decide whether a cache is justified.
- Completion criteria: Demonstrate recall of cache justification; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.8.2` Cache-aside and invalidation

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.8` Caching
- Decision: KEEP
- Learning objective: Implement cache-aside and explain invalidation on write.
- Required prerequisites: `6.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cache-aside; TTL; invalidate on write.
- Technical reasoning objective: Stale cache is the usual cache bug.
- Practical exercise: Describe read and write paths for a cached product lookup.
- Completion criteria: Demonstrate recall of cache-aside; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.8.3` HTTP cache and CDN

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.8` Caching
- Decision: KEEP
- Learning objective: Use HTTP cache headers or a CDN for public static content.
- Required prerequisites: `6.8.2`, `6.1.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cache-Control; ETag; CDN.
- Technical reasoning objective: Not every cache belongs in the application process.
- Practical exercise: Choose application cache vs CDN for a public image and a private order list.
- Completion criteria: Demonstrate recall of HTTP cache; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.9` Message Queues

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.9.1` Why queues exist

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.9` Message Queues
- Decision: KEEP
- Learning objective: Explain when work should leave the request path and enter a queue.
- Required prerequisites: `6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Producer; queue; consumer; async boundary.
- Technical reasoning objective: Slow or unreliable work should not block the caller.
- Practical exercise: Pick three tasks that belong on a queue and one that should stay synchronous.
- Completion criteria: Demonstrate recall of queue purpose; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.9.2` Delivery, retry, and idempotent consumers

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.9` Message Queues
- Decision: KEEP
- Learning objective: Design a consumer that can see the same message twice.
- Required prerequisites: `6.9.1`, `6.2.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Ack; retry; idempotent handler.
- Technical reasoning objective: At-least-once delivery is common; handlers must be idempotent.
- Practical exercise: Write the consumer rule for processing an order-created message twice.
- Completion criteria: Demonstrate recall of idempotent consume; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.9.3` Dead letters and poison messages

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.9` Message Queues
- Decision: KEEP
- Learning objective: Move repeatedly failing messages to a dead-letter path and monitor it.
- Required prerequisites: `6.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Dead letter; poison; reprocess runbook.
- Technical reasoning objective: Infinite retry hides poison messages and stalls the queue.
- Practical exercise: Describe what happens after N failed deliveries and how an operator reprocesses.
- Completion criteria: Demonstrate recall of dead letters; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `6.10` Event-Driven Architecture

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `6.10.1` Events versus commands

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.10` Event-Driven Architecture
- Decision: KEEP
- Learning objective: Distinguish an event that happened from a command that requests work.
- Required prerequisites: `6.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Event; command; publisher; subscriber.
- Technical reasoning objective: Event-driven systems stay clearer when those two message kinds are not mixed.
- Practical exercise: Classify four messages as events or commands.
- Completion criteria: Demonstrate recall of events versus commands; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.10.2` Publish after commit

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.10` Event-Driven Architecture
- Decision: KEEP
- Learning objective: Publish an event only after the database write commits, or use an outbox.
- Required prerequisites: `6.10.1`, `3.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Transactional outbox; publish-after-commit.
- Technical reasoning objective: Publishing first can announce work that later rolls back.
- Practical exercise: Describe the failure if an event is published before commit, and the outbox fix.
- Completion criteria: Demonstrate recall of outbox; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.10.3` Event-driven failure handling

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.10` Event-Driven Architecture
- Decision: KEEP
- Learning objective: Handle duplicate, late, and out-of-order events.
- Required prerequisites: `6.10.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Duplicate; ordering; compensating action.
- Technical reasoning objective: Subscribers cannot assume perfect once-only, in-order delivery.
- Practical exercise: Design a subscriber that ignores a duplicate event id.
- Completion criteria: Demonstrate recall of event failure handling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `7.1` Scalability

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `7.1.1` Performance versus scalability

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.1` Scalability
- Decision: KEEP
- Learning objective: Distinguish making one request faster from handling more concurrent load.
- Required prerequisites: `2.1`, `6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Latency; throughput; scalability.
- Technical reasoning objective: A faster function is not the same as a system that scales out.
- Practical exercise: Classify three changes as performance or scalability work.
- Completion criteria: Demonstrate recall of performance versus scale; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.1.2` Bottlenecks and measurement

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.1` Scalability
- Decision: KEEP
- Learning objective: Find the limiting resource before adding components.
- Required prerequisites: `7.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: CPU; I/O; database; queue; profile.
- Technical reasoning objective: The roadmap requires a profile, not extra infrastructure by habit.
- Practical exercise: Given a simple profile, name the bottleneck and one matching fix.
- Completion criteria: Demonstrate recall of bottleneck identification; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.1.3` Vertical and horizontal scale

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.1` Scalability
- Decision: KEEP
- Learning objective: Choose scale-up or scale-out and name the state constraint.
- Required prerequisites: `7.1.2`, `6.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Vertical; horizontal; stateless instance.
- Technical reasoning objective: Scale-out needs externalised session and shared data.
- Practical exercise: Explain why sticky in-memory sessions block horizontal scale.
- Completion criteria: Demonstrate recall of scale-out constraint; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `7.2` Load Balancing

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `7.2.1` Load balancer role

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.2` Load Balancing
- Decision: REFINE
- Learning objective: Explain how a load balancer distributes requests across instances.
- Required prerequisites: `7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Listener; backend pool; health check.
- Technical reasoning objective: Clients should not need to know which instance is healthy.
- Practical exercise: Draw client → balancer → two app instances and mark a failed instance.
- Completion criteria: Demonstrate recall of balancer role; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.2.2` Health checks and draining

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.2` Load Balancing
- Decision: KEEP
- Learning objective: Use health checks and connection draining during deploy or failure.
- Required prerequisites: `7.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Liveness; readiness; drain.
- Technical reasoning objective: Traffic must leave an instance before it is stopped.
- Practical exercise: Describe what happens to in-flight requests when an instance is removed.
- Completion criteria: Demonstrate recall of health and drain; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.2.3` Session affinity trade-offs

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.2` Load Balancing
- Decision: KEEP
- Learning objective: Explain sticky sessions and why external session state is preferred.
- Required prerequisites: `7.2.2`, `6.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sticky session; external store.
- Technical reasoning objective: Affinity hides state problems until an instance dies.
- Practical exercise: Recommend affinity or shared session store for a stated app and justify it.
- Completion criteria: Demonstrate recall of affinity trade-off; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `7.3` Distributed Systems

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `7.3.1` What makes a system distributed

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.3` Distributed Systems
- Decision: KEEP
- Learning objective: Identify independent processes that communicate over a network.
- Required prerequisites: `7.1`, `6.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Node; network; partial failure.
- Technical reasoning objective: Distribution adds partial failure, latency, and consistency choices.
- Practical exercise: List three failure modes that a single process does not have.
- Completion criteria: Demonstrate recall of distributed failure; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.3.2` Time, clocks, and ordering

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.3` Distributed Systems
- Decision: KEEP
- Learning objective: Explain why wall clocks are unreliable for ordering events across nodes.
- Required prerequisites: `7.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Timeout; clock skew; duplicate request.
- Technical reasoning objective: Timeouts and retries need a clear notion of time and duplication.
- Practical exercise: Describe a retry that creates a duplicate write and one defence.
- Completion criteria: Demonstrate recall of time and retries; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.3.3` Consistency choices

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.3` Distributed Systems
- Decision: KEEP
- Learning objective: Choose stronger or eventual consistency for a stated operation.
- Required prerequisites: `7.3.2`, `3.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Strong consistency; eventual consistency; read-your-writes.
- Technical reasoning objective: Not every read needs the latest write; some money paths do.
- Practical exercise: Pick a consistency need for account balance and for a like counter.
- Completion criteria: Demonstrate recall of consistency choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `7.4` CAP Theorem

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `7.4.1` CAP terms

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.4` CAP Theorem
- Decision: KEEP
- Learning objective: Define consistency, availability, and partition tolerance in CAP.
- Required prerequisites: `7.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: C; A; P; partition.
- Technical reasoning objective: CAP is about behaviour during a network partition, not a slogan.
- Practical exercise: Explain why a partitioned system must choose C or A for a given operation.
- Completion criteria: Demonstrate recall of CAP terms; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.4.2` CP, AP, and CAP limits

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.4` CAP Theorem
- Decision: MERGE
- Merged from: `7.4.3`
- Learning objective: Classify a design as preferring consistency or availability during a partition. Also: State what CAP does not say about latency or normal operation.
- Required prerequisites: `7.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: CP; AP; rejected writes vs stale reads.; Normal operation; latency; PACELC mention.
- Technical reasoning objective: The choice depends on the business operation. CAP is often over-applied to everyday single-region systems.
- Practical exercise: Classify a payment ledger and a social feed during a partition. Then: Correct a claim that 'we chose CA' for a networked system.
- Completion criteria: Demonstrate recall of CP versus AP; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `7.5` Reliability Patterns

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `7.5.1` Timeouts and retries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.5` Reliability Patterns
- Decision: KEEP
- Learning objective: Set timeouts and retry only idempotent operations.
- Required prerequisites: `6.1.2`, `7.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Timeout; retry; backoff; idempotency.
- Technical reasoning objective: Retries without timeouts or idempotency amplify outages.
- Practical exercise: Write a retry policy for a GET and explain why a non-idempotent POST is different.
- Completion criteria: Demonstrate recall of timeouts and retries; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.5.2` Circuit breaking and bulkheads

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.5` Reliability Patterns
- Decision: KEEP
- Learning objective: Stop calling a failing dependency and isolate resource pools.
- Required prerequisites: `7.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Circuit breaker; bulkhead; fallback.
- Technical reasoning objective: A slow dependency can exhaust threads or connections for the whole app.
- Practical exercise: Describe open/half-open/closed behaviour for one downstream API.
- Completion criteria: Demonstrate recall of circuit breaker; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.5.3` Backpressure and rate limits

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.5` Reliability Patterns
- Decision: KEEP
- Learning objective: Shed or slow load when a system is saturated.
- Required prerequisites: `7.5.2`, `6.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: 429; Retry-After; queue bound.
- Technical reasoning objective: Unbounded queues turn overload into collapse.
- Practical exercise: Choose a response when an API exceeds its rate limit.
- Completion criteria: Demonstrate recall of backpressure; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `7.6` Service Boundaries

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `7.6.1` Module and service boundaries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.6` Service Boundaries
- Decision: KEEP
- Learning objective: Draw a boundary around a cohesive capability.
- Required prerequisites: `4.7`, `7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cohesion; coupling; modular monolith.
- Technical reasoning objective: Boundaries exist so a change in one area does not rewrite the others.
- Practical exercise: Split a small app into modules and name what each owns.
- Completion criteria: Demonstrate recall of boundaries; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.6.2` Sync versus async boundaries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.6` Service Boundaries
- Decision: KEEP
- Learning objective: Choose a synchronous call or an event at a boundary.
- Required prerequisites: `7.6.1`, `6.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sync call; event; ownership of data.
- Technical reasoning objective: The wrong coupling makes failures cascade.
- Practical exercise: Decide whether checkout should call billing synchronously or emit an event.
- Completion criteria: Demonstrate recall of boundary communication; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.6.3` When not to split services

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.6` Service Boundaries
- Decision: KEEP
- Learning objective: Keep a modular monolith until independent deployability is worth the cost.
- Required prerequisites: `7.6.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Modular monolith; premature split; ADR.
- Technical reasoning objective: The roadmap stays one deployable app until Phase 6 evidence says otherwise.
- Practical exercise: Write a short ADR note for staying one deployable application.
- Completion criteria: Demonstrate recall of monolith decision; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `7.7` High-Level Architecture Design

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `7.7.1` Requirements and constraints

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.7` High-Level Architecture Design
- Decision: KEEP
- Learning objective: Turn a problem statement into functional needs, quality needs, and constraints.
- Required prerequisites: `7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Functional; quality attribute; constraint.
- Technical reasoning objective: Architecture without constraints is decoration.
- Practical exercise: Write requirements for a small order API, including latency and auth constraints.
- Completion criteria: Demonstrate recall of requirements; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.7.2` High-level design and diagrams

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.7` High-Level Architecture Design
- Decision: KEEP
- Learning objective: Produce a context diagram and name the main components.
- Required prerequisites: `7.7.1`, `7.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Context diagram; component; data store.
- Technical reasoning objective: A shared picture is how design is reviewed.
- Practical exercise: Draw a C4-style context for the portfolio app and its users.
- Completion criteria: Demonstrate recall of context diagram; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `7.7.3` Trade-offs and ADRs

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `7.7` High-Level Architecture Design
- Decision: KEEP
- Learning objective: Record one architecture decision with context, choice, and consequences.
- Required prerequisites: `7.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: ADR; trade-off; consequence.
- Technical reasoning objective: Unwritten decisions get re-litigated and forgotten.
- Practical exercise: Write an ADR for one real choice, such as modular monolith or store selection.
- Completion criteria: Demonstrate recall of ADR; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `8.1` Docker

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `8.1.1` Images and Dockerfiles

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.1` Docker
- Decision: KEEP
- Learning objective: Write a Dockerfile that builds a runnable application image.
- Required prerequisites: `5.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Dockerfile; layer; image; tag.
- Technical reasoning objective: The image is the artefact that later runs locally and in Azure.
- Practical exercise: Write a Dockerfile for the Python API and explain each instruction.
- Completion criteria: Demonstrate recall of Dockerfile; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.1.2` Build context and image hygiene

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.1` Docker
- Decision: KEEP
- Learning objective: Keep secrets and junk out of the image and use a small base where practical.
- Required prerequisites: `8.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: .dockerignore; secret; non-root preview.
- Technical reasoning objective: Bloated or leaky images are a security and deploy problem.
- Practical exercise: Add a dockerignore and show that `.env` is not copied into the image.
- Completion criteria: Demonstrate recall of image hygiene; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.1.3` Running and inspecting containers

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.1` Docker
- Decision: KEEP
- Learning objective: Run a container, map a port, and read logs.
- Required prerequisites: `8.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: docker run; port; logs; exec.
- Technical reasoning objective: Local container runs are the first proof the image works.
- Practical exercise: Run the image, hit the health endpoint, and show the container logs.
- Completion criteria: Demonstrate recall of container run; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `8.2` Containers

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `8.2.1` Containers versus virtual machines

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.2` Containers
- Decision: KEEP
- Learning objective: Explain what a container isolates and what it shares with the host.
- Required prerequisites: `8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Namespace; cgroup; shared kernel.
- Technical reasoning objective: Containers package processes; they are not lightweight VMs in the same sense.
- Practical exercise: Compare a VM and a container for isolation and startup.
- Completion criteria: Demonstrate recall of container isolation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.2.2` Compose for local dependencies

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.2` Containers
- Decision: KEEP
- Learning objective: Run the app plus database with Compose.
- Required prerequisites: `8.2.1`, `3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Compose file; service; network; volume.
- Technical reasoning objective: Compose is the local multi-container tool; production host comes later.
- Practical exercise: Write a Compose file for API + database and start it.
- Completion criteria: Demonstrate recall of Compose; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.2.3` Container networking and volumes

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.2` Containers
- Decision: REFINE
- Learning objective: Connect containers and persist data outside the container filesystem.
- Required prerequisites: `8.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Service DNS; volume; ephemeral filesystem.
- Technical reasoning objective: Container filesystems are ephemeral unless a volume is used.
- Practical exercise: Show that database data survives container recreation when a volume is used.
- Completion criteria: Demonstrate recall of volumes and networks; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `8.3` Azure Fundamentals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `8.3.1` Cloud concepts

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.3` Azure Fundamentals
- Decision: KEEP
- Learning objective: Explain regions, availability, shared responsibility, and consumption billing.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Region; AZ; shared responsibility; OpEx.
- Technical reasoning objective: Azure work starts from these shared cloud ideas.
- Practical exercise: Assign three duties to the customer and three to the cloud provider.
- Completion criteria: Demonstrate recall of cloud concepts; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.3.2` Azure resource hierarchy

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.3` Azure Fundamentals
- Decision: KEEP
- Learning objective: Place resources in subscription, resource group, and region.
- Required prerequisites: `8.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Subscription; resource group; region; tag.
- Technical reasoning objective: Tags, RBAC, and teardown all hang off this hierarchy.
- Practical exercise: Propose a resource-group and tag scheme for a lab environment.
- Completion criteria: Demonstrate recall of resource hierarchy; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.3.3` Core Azure services map

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.3` Azure Fundamentals
- Decision: KEEP
- Learning objective: Name the Azure services this roadmap uses and what each is for.
- Required prerequisites: `8.3.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Container Apps; Key Vault; managed DB; Monitor; identity.
- Technical reasoning objective: A map prevents treating every Azure product as in-scope.
- Practical exercise: Match five roadmap needs to Azure services.
- Completion criteria: Demonstrate recall of service map; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `8.4` Azure Identity

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `8.4.1` Entra ID and identities

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.4` Azure Identity
- Decision: KEEP
- Learning objective: Distinguish user, app, and managed identities.
- Required prerequisites: `8.3`, `6.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Entra ID; app registration; managed identity.
- Technical reasoning objective: Workloads should not use long-lived user passwords.
- Practical exercise: Identify which identity a Container App should use to read Key Vault.
- Completion criteria: Demonstrate recall of identity types; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.4.2` RBAC and least privilege

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.4` Azure Identity
- Decision: KEEP
- Learning objective: Assign the minimum role on the minimum scope.
- Required prerequisites: `8.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Role; scope; least privilege.
- Technical reasoning objective: Owner-on-subscription is not an application identity.
- Practical exercise: Choose a role and scope for an app that only reads one Key Vault secret.
- Completion criteria: Demonstrate recall of RBAC; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.4.3` Managed identity versus secrets

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.4` Azure Identity
- Decision: KEEP
- Learning objective: Prefer managed identity over stored connection secrets where the service supports it.
- Required prerequisites: `8.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Managed identity; Key Vault; secret rotation.
- Technical reasoning objective: The roadmap's done-when is no long-lived secrets in config.
- Practical exercise: Replace a stored storage key with managed identity in a design note.
- Completion criteria: Demonstrate recall of managed identity; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `8.5` Azure Functions

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `8.5.1` When Functions fit, and their limits

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.5` Azure Functions
- Decision: MERGE
- Merged from: `8.5.3`
- Learning objective: Explain when a small event-triggered function is appropriate. Also: Name cold start, timeout, and local-dev limits.
- Required prerequisites: `8.3`, `6.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Trigger; binding; short-lived compute.; Cold start; timeout; local tooling.
- Technical reasoning objective: Functions fit short handlers; they are not a replacement for the main API. These limits decide whether a workload belongs in Functions or Container Apps.
- Practical exercise: Choose Function vs API for a webhook that writes one queue message. Then: Reject Functions for a long-running API and justify Container Apps instead.
- Completion criteria: Demonstrate recall of function fit; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.5.2` Triggers, bindings, and state

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.5` Azure Functions
- Decision: KEEP
- Learning objective: Configure a trigger and keep durable state outside the function instance.
- Required prerequisites: `8.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: HTTP/queue trigger; output binding; external state.
- Technical reasoning objective: Function instances are ephemeral.
- Practical exercise: Describe a queue-triggered function that writes to the system of record.
- Completion criteria: Demonstrate recall of triggers and state; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `8.6` Azure Container Apps

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `8.6.1` Container Apps hosting model

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.6` Azure Container Apps
- Decision: KEEP
- Learning objective: Explain revisions, ingress, and scale for Container Apps.
- Required prerequisites: `8.2`, `8.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Environment; revision; ingress; replica.
- Technical reasoning objective: This is the roadmap's production host for the container image.
- Practical exercise: Describe how a new image becomes a new revision.
- Completion criteria: Demonstrate recall of Container Apps model; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.6.2` Deploying the API container

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.6` Azure Container Apps
- Decision: KEEP
- Learning objective: Deploy the existing image and reach its health endpoint.
- Required prerequisites: `8.6.1`, `8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Registry; deploy; health.
- Technical reasoning objective: The same artefact from Docker should run here.
- Practical exercise: Write the deploy steps from image build to a reachable URL.
- Completion criteria: Demonstrate recall of container deploy; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.6.3` Configuration, secrets, and scale

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.6` Azure Container Apps
- Decision: KEEP
- Learning objective: Inject configuration and secrets without baking them into the image.
- Required prerequisites: `8.6.2`, `8.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Env; secret ref; min/max replicas.
- Technical reasoning objective: Scale and config must change without rebuilding for every secret rotation.
- Practical exercise: Show where the database connection is configured for Container Apps.
- Completion criteria: Demonstrate recall of runtime config; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `8.7` Azure AI Search

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `8.7.1` Search versus database lookup

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.7` Azure AI Search
- Decision: KEEP
- Learning objective: Explain when a search index is needed instead of SQL equality lookup.
- Required prerequisites: `3.1`
- Recommended prerequisites: none
- Preview / cross-reference: `9.5`
- Core concepts: Inverted index; relevance; filter.
- Technical reasoning objective: Full-text and vector retrieval are different from primary-key reads.
- Practical exercise: Choose SQL vs search for 'order by id' and 'documents about refunds'.
- Completion criteria: Demonstrate recall of search versus SQL; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.7.2` Azure AI Search index basics

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.7` Azure AI Search
- Decision: KEEP
- Learning objective: Describe documents, fields, and a query against an index.
- Required prerequisites: `8.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Index; field; query; filter.
- Technical reasoning objective: RAG later depends on a well-shaped index.
- Practical exercise: Design fields for a document index with source and permission metadata.
- Completion criteria: Demonstrate recall of index shape; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.7.3` Search in the application path

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.7` Azure AI Search
- Decision: KEEP
- Learning objective: Place search behind the API and keep the system of record elsewhere.
- Required prerequisites: `8.7.2`, `3.1.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Indexer/refresh; system of record; stale index.
- Technical reasoning objective: The search index is a secondary store.
- Practical exercise: Describe how a document update reaches the search index.
- Completion criteria: Demonstrate recall of search refresh; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `8.8` Infrastructure as Code

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `8.8.1` Why infrastructure as code

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.8` Infrastructure as Code
- Decision: KEEP
- Learning objective: Explain why environments should be declared, not clicked, after the first manual deploy.
- Required prerequisites: `8.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Declarative; drift; repeatable environment.
- Technical reasoning objective: The roadmap deploys once manually, then recreates with Terraform.
- Practical exercise: List three resources that should be in code rather than portal-only.
- Completion criteria: Demonstrate recall of IaC purpose; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.8.2` Terraform state and plan

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.8` Infrastructure as Code
- Decision: KEEP
- Learning objective: Read a plan and explain state as the record of managed resources.
- Required prerequisites: `8.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: State; plan; apply; destroy caution.
- Technical reasoning objective: Applying without reading the plan is how environments get destroyed.
- Practical exercise: Interpret a plan that creates two resources and changes one.
- Completion criteria: Demonstrate recall of plan and state; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.8.3` Modules and environment split

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.8` Infrastructure as Code
- Decision: KEEP
- Learning objective: Separate lab and later environments without copying untracked portal changes.
- Required prerequisites: `8.8.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Variable; environment; module.
- Technical reasoning objective: One module set can serve more than one environment with different variables.
- Practical exercise: Propose variables for resource group name and replica count.
- Completion criteria: Demonstrate recall of environment split; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.1` LLM Fundamentals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.1.1` What an LLM does

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.1` LLM Fundamentals
- Decision: KEEP
- Learning objective: Describe an LLM as a next-token model with a context window, not a database.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Token; context window; completion; hallucination.
- Technical reasoning objective: Grounding and retrieval exist because the model does not reliably know private or current facts.
- Practical exercise: Explain why a model can invent a policy number that is not in the prompt.
- Completion criteria: Demonstrate recall of LLM limits; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.1.2` Prompts, tokens, and cost

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.1` LLM Fundamentals
- Decision: KEEP
- Learning objective: Estimate how prompt and completion length affect latency and cost.
- Required prerequisites: `9.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Input tokens; output tokens; latency; cost.
- Technical reasoning objective: Production AI needs a cost and latency budget, not only a demo answer.
- Practical exercise: Compare two prompts and say which is likely cheaper and why.
- Completion criteria: Demonstrate recall of token cost; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.1.3` Model hosting and quotas

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.1` LLM Fundamentals
- Decision: KEEP
- Learning objective: Name where the model runs and which quota or identity limits apply.
- Required prerequisites: `9.1.2`, `8.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hosted model; quota; managed identity.
- Technical reasoning objective: The roadmap uses Azure OpenAI and managed identity, not keys in settings.
- Practical exercise: List the hosting choice, identity method, and one quota risk for this system.
- Completion criteria: Demonstrate recall of model hosting; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.2` Prompt Engineering

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.2.1` Instruction and context design

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.2` Prompt Engineering
- Decision: KEEP
- Learning objective: Write a prompt that separates system instructions, user input, and retrieved context.
- Required prerequisites: `9.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: System prompt; user content; context block.
- Technical reasoning objective: Mixed instructions and untrusted text are how injection and drift start.
- Practical exercise: Rewrite a prompt so retrieved documents cannot override the system rules.
- Completion criteria: Demonstrate recall of prompt structure; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.2.2` Few-shot and output constraints

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.2` Prompt Engineering
- Decision: KEEP
- Learning objective: Constrain output format and use examples when the task needs a stable shape.
- Required prerequisites: `9.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Few-shot; JSON/schema; refusal.
- Technical reasoning objective: Downstream code needs parseable answers.
- Practical exercise: Write a prompt that requires a JSON object with two named fields.
- Completion criteria: Demonstrate recall of output constraints; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.2.3` Prompt failure modes

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.2` Prompt Engineering
- Decision: KEEP
- Learning objective: Diagnose vague instructions, missing context, and over-long prompts.
- Required prerequisites: `9.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Ambiguity; missing evidence; context overflow.
- Technical reasoning objective: Most prompt bugs are missing constraints or missing evidence.
- Practical exercise: Take a failing prompt and name the missing constraint or evidence.
- Completion criteria: Demonstrate recall of prompt failures; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.3` Document Preparation

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.3.1` Cleaning source documents

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.3` Document Preparation
- Decision: KEEP
- Learning objective: Drop empty and duplicate documents and keep source metadata.
- Required prerequisites: `9.1`, `3.13`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Empty; duplicate; source metadata.
- Technical reasoning objective: Retrieval quality follows what was indexed.
- Practical exercise: Clean a small document set and list what was dropped and why.
- Completion criteria: Demonstrate recall of document cleaning; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.3.2` Chunking for retrieval

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.3` Document Preparation
- Decision: KEEP
- Learning objective: Chunk text so each piece fits the model and still means something.
- Required prerequisites: `9.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Chunk size; overlap; semantic boundary.
- Technical reasoning objective: Oversized chunks dilute search; tiny chunks lose context.
- Practical exercise: Chunk one document two ways and compare which chunks would retrieve better.
- Completion criteria: Demonstrate recall of chunking; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.3.3` Permissions metadata

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.3` Document Preparation
- Decision: KEEP
- Learning objective: Carry document-level permission metadata into the prepared corpus.
- Required prerequisites: `9.3.2`, `6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: ACL metadata; caller identity; filter at retrieval.
- Technical reasoning objective: RAG must not retrieve documents the caller cannot see.
- Practical exercise: Add permission fields to prepared chunks and describe the retrieval filter.
- Completion criteria: Demonstrate recall of permission metadata; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.4` Embeddings

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.4.1` What an embedding represents

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.4` Embeddings
- Decision: KEEP
- Learning objective: Explain an embedding as a vector that places similar text nearby.
- Required prerequisites: `9.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Vector; similarity; dimension.
- Technical reasoning objective: Vector search ranks by similarity, not by exact keyword match.
- Practical exercise: Explain why two paraphrases can be near each other in embedding space.
- Completion criteria: Demonstrate recall of embeddings; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.4.2` Creating and storing embeddings

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.4` Embeddings
- Decision: KEEP
- Learning objective: Embed chunks and store vectors with their source ids.
- Required prerequisites: `9.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Embedding model; store; source id.
- Technical reasoning objective: A vector without a source id cannot be cited.
- Practical exercise: Describe the record stored for one chunk: id, text, vector, metadata.
- Completion criteria: Demonstrate recall of embedding records; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.4.3` Embedding limits

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.4` Embeddings
- Decision: KEEP
- Learning objective: Name domain, language, and model-mismatch limits.
- Required prerequisites: `9.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Model mismatch; domain shift; re-embed on model change.
- Technical reasoning objective: Query and document embeddings must come from compatible models.
- Practical exercise: Explain what happens if the query uses a different embedding model from the index.
- Completion criteria: Demonstrate recall of embedding limits; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.5` Vector Search

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.5.1` Similarity search

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.5` Vector Search
- Decision: KEEP
- Learning objective: Retrieve top-k chunks by vector similarity and apply filters.
- Required prerequisites: `9.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Top-k; cosine/similarity; metadata filter.
- Technical reasoning objective: k and filters decide recall versus noise.
- Practical exercise: Run or simulate a top-3 retrieval and explain why a filter removed one hit.
- Completion criteria: Demonstrate recall of top-k search; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.5.2` Keyword, vector, and hybrid search

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.5` Vector Search
- Decision: KEEP
- Learning objective: Choose keyword, vector, or hybrid retrieval for a stated query type.
- Required prerequisites: `9.5.1`, `8.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Keyword; vector; hybrid.
- Technical reasoning objective: Exact ids and rare tokens often need keyword search; paraphrases need vectors.
- Practical exercise: Pick a retrieval mode for an order-id lookup and for a policy paraphrase.
- Completion criteria: Demonstrate recall of retrieval mode; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.5.3` Search technology choice

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.5` Vector Search
- Decision: KEEP
- Learning objective: Compare Azure AI Search and PGVector at the decision level and record an ADR.
- Required prerequisites: `9.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Managed search; in-database vectors; operational trade-off.
- Technical reasoning objective: The roadmap requires a written search-technology choice.
- Practical exercise: Write a short ADR choosing one search path for the portfolio app.
- Completion criteria: Demonstrate recall of search ADR; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.6` RAG

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.6.1` RAG pipeline

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.6` RAG
- Decision: KEEP
- Learning objective: Describe retrieve-then-generate and cite sources in the answer.
- Required prerequisites: `9.5`, `9.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Retrieve; augment prompt; generate; cite.
- Technical reasoning objective: RAG grounds the model in retrieved evidence.
- Practical exercise: Trace one question through retrieval, prompt assembly, and a cited answer.
- Completion criteria: Demonstrate recall of RAG pipeline; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.6.2` Grounding and refusal

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.6` RAG
- Decision: KEEP
- Learning objective: Refuse or qualify an answer when retrieval does not support it.
- Required prerequisites: `9.6.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Groundedness; citation; refusal.
- Technical reasoning objective: A fluent ungrounded answer is a product defect.
- Practical exercise: Given empty retrieval, write the answer policy the system should follow.
- Completion criteria: Demonstrate recall of grounded refusal; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.6.3` Index refresh and stale answers

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.6` RAG
- Decision: KEEP
- Learning objective: Explain how source updates reach the index and how stale citations happen.
- Required prerequisites: `9.6.2`, `8.7.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Refresh; stale chunk; reindex.
- Technical reasoning objective: RAG is only as current as the last successful refresh.
- Practical exercise: Describe the path from a document edit to an updated cited answer.
- Completion criteria: Demonstrate recall of index freshness; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.7` Agent Design

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.7.1` Agent loop and tools

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.7` Agent Design
- Decision: KEEP
- Learning objective: Describe an agent that plans, calls tools, and observes results.
- Required prerequisites: `9.6`, `5.8`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Plan; tool call; observation; stop condition.
- Technical reasoning objective: Agents add actions; they need a visible loop and limited tools.
- Practical exercise: Trace one user request that needs a read-only tool call.
- Completion criteria: Demonstrate recall of agent loop; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.7.2` Tool least privilege

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.7` Agent Design
- Decision: KEEP
- Learning objective: Restrict tools to the minimum operations and require approval before writes.
- Required prerequisites: `9.7.1`, `6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Read-only tool; write interrupt; scope.
- Technical reasoning objective: A write-capable tool is a production control, not a convenience.
- Practical exercise: Classify three tools as read or write and mark which need human approval.
- Completion criteria: Demonstrate recall of tool privilege; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.7.3` State, checkpoints, and orchestration

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.7` Agent Design
- Decision: KEEP
- Learning objective: Keep agent state in a checkpoint store and distinguish agent orchestration from workflow tools such as n8n.
- Required prerequisites: `9.7.2`, `6.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Checkpoint; state; LangGraph; workflow vs agent.
- Technical reasoning objective: The HTTP layer stays stateless; agent state lives in a store. n8n orchestrates workflows later.
- Practical exercise: Name where conversation/agent state lives and what n8n should not replace.
- Completion criteria: Demonstrate recall of agent state; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.8` Evaluation

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.8.1` Labelled evaluation sets

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.8` Evaluation
- Decision: KEEP
- Learning objective: Build a small labelled set with expected sources or answer traits.
- Required prerequisites: `9.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Label; expected source; pass/fail trait.
- Technical reasoning objective: Evaluation needs cases, not a single demo question.
- Practical exercise: Write three labelled questions with expected sources.
- Completion criteria: Demonstrate recall of labelled eval; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.8.2` Quality, safety, latency, and cost metrics

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.8` Evaluation
- Decision: KEEP
- Learning objective: Record retrieval hit, groundedness, safety, latency, tokens, and cost per question.
- Required prerequisites: `9.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Groundedness; safety case; p95; tokens; cost.
- Technical reasoning objective: The roadmap treats eval as a regression gate, not a one-off score.
- Practical exercise: Design the output record for one eval question.
- Completion criteria: Demonstrate recall of eval metrics; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.8.3` CI evaluation gate

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.8` Evaluation
- Decision: KEEP
- Learning objective: Fail CI when eval thresholds are not met.
- Required prerequisites: `9.8.2`
- Recommended prerequisites: `10.3`
- Preview / cross-reference: none
- Core concepts: Threshold; CI command; regression.
- Technical reasoning objective: A green demo is not a production gate.
- Practical exercise: Specify the eval command and one threshold that would fail the pipeline.
- Completion criteria: Demonstrate recall of eval gate; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.9` AI Safety

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.9.1` Prompt injection

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.9` AI Safety
- Decision: REFINE
- Learning objective: Recognise direct and indirect prompt injection and apply a mitigation.
- Required prerequisites: `9.2`, `9.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Direct injection; indirect injection; delimiter/policy.
- Technical reasoning objective: Retrieved or user content can try to override system instructions.
- Practical exercise: Write one injection attempt and the expected safe behaviour.
- Completion criteria: Demonstrate recall of prompt injection; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.9.2` Data leakage and secrets

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.9` AI Safety
- Decision: KEEP
- Learning objective: Keep secrets and other users' documents out of prompts and answers.
- Required prerequisites: `9.9.1`, `9.3.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Secret in prompt; cross-user retrieval; redaction.
- Technical reasoning objective: The model will repeat whatever it is given.
- Practical exercise: Review a prompt log and mark any secret or cross-user document.
- Completion criteria: Demonstrate recall of data leakage; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.9.3` Audit and trust boundaries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.9` AI Safety
- Decision: KEEP
- Learning objective: Log tool calls and document the trust boundary between user content and system prompts.
- Required prerequisites: `9.9.2`, `9.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Audit log; trust boundary; tool invocation.
- Technical reasoning objective: Production AI needs an inspectable record of what the agent did.
- Practical exercise: Write the security note: what an attacker could not do via the agent.
- Completion criteria: Demonstrate recall of AI trust boundary; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `9.10` MCP

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `9.10.1` MCP purpose and roles

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.10` MCP
- Decision: KEEP
- Learning objective: Explain MCP as a protocol for exposing tools and context to a model host.
- Required prerequisites: `9.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Host; server; tool; resource.
- Technical reasoning objective: MCP keeps tool access inspectable and scoped.
- Practical exercise: Label host, MCP server, and one read-only tool in a small diagram.
- Completion criteria: Demonstrate recall of MCP roles; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.10.2` A read-only MCP tool

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.10` MCP
- Decision: KEEP
- Learning objective: Expose one read-only tool and document its auth and scope.
- Required prerequisites: `9.10.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Read-only; auth; scope.
- Technical reasoning objective: The roadmap requires at least one read-only MCP tool.
- Practical exercise: Specify a tool that fetches document metadata and cannot write.
- Completion criteria: Demonstrate recall of read-only MCP tool; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `9.10.3` MCP boundaries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `9.10` MCP
- Decision: KEEP
- Learning objective: Keep write-capable operations off the MCP surface unless separately approved.
- Required prerequisites: `9.10.2`, `9.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Write surface; approval; least privilege.
- Technical reasoning objective: Widening MCP writes widens the agent blast radius.
- Practical exercise: Reject an MCP tool that can delete documents and propose a safer alternative.
- Completion criteria: Demonstrate recall of MCP write boundary; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `10.1` Git Internals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `10.1.1` Commits, trees, and history

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.1` Git Internals
- Decision: KEEP
- Learning objective: Explain commits as snapshots and history as a graph of those snapshots.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Commit; tree; blob; parent.
- Technical reasoning objective: Git internals make branch, merge, and reset behaviour predictable.
- Practical exercise: Draw three commits on a branch and name what a commit points to.
- Completion criteria: Demonstrate recall of commit graph; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.1.2` Branches, merges, and rebases

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.1` Git Internals
- Decision: KEEP
- Learning objective: Choose merge or rebase for a stated collaboration need.
- Required prerequisites: `10.1.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Branch; merge; rebase; published history.
- Technical reasoning objective: Rewriting published history is a different risk from cleaning a local branch.
- Practical exercise: Describe when you would merge a feature branch and when you would not rebase main.
- Completion criteria: Demonstrate recall of merge versus rebase; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.1.3` Undoing and inspecting history

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.1` Git Internals
- Decision: KEEP
- Learning objective: Use status, diff, log, and a safe undo for a local mistake.
- Required prerequisites: `10.1.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: diff; log; restore; revert vs reset.
- Technical reasoning objective: Most Git emergencies are recoverable if history was not force-pushed.
- Practical exercise: Choose revert or reset for a bad commit that is already on main.
- Completion criteria: Demonstrate recall of safe undo; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `10.2` Testing Strategies

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `10.2.1` Testing pyramid

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.2` Testing Strategies
- Decision: KEEP
- Learning objective: Place unit, integration, and contract tests at the right layer.
- Required prerequisites: `5.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Unit; integration; contract; end-to-end caution.
- Technical reasoning objective: The roadmap requires all three for the Phase 1 app.
- Practical exercise: Assign three behaviours to the correct test layer.
- Completion criteria: Demonstrate recall of test pyramid; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.2.2` Debugging from evidence

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.2` Testing Strategies
- Decision: KEEP
- Learning objective: Reproduce a defect, read the failure, and change one thing at a time.
- Required prerequisites: `10.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Reproduce; isolate; verify fix.
- Technical reasoning objective: Debugging is a method, not a guess.
- Practical exercise: Take a failing test and write the debug steps to the root cause.
- Completion criteria: Demonstrate recall of debug method; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.2.3` Acceptance tests before agents

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.2` Testing Strategies
- Decision: KEEP
- Learning objective: Write acceptance or contract tests before asking a coding agent to implement a change.
- Required prerequisites: `10.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Acceptance test; review diff; reject unsafe suggestion.
- Technical reasoning objective: The roadmap uses tests as the definition of done for AI-assisted work.
- Practical exercise: Write one acceptance test for a feature and list one agent suggestion you would reject.
- Completion criteria: Demonstrate recall of acceptance before agents; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `10.3` CI/CD

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `10.3.1` CI pipeline shape

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.3` CI/CD
- Decision: KEEP
- Learning objective: Describe build, test, and deploy stages on every change.
- Required prerequisites: `10.2`, `10.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Workflow; job; trigger; artefact.
- Technical reasoning objective: CI is the shared gate; local success is not enough.
- Practical exercise: Sketch a pipeline that tests on pull request and deploys from main.
- Completion criteria: Demonstrate recall of pipeline shape; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.3.2` OIDC, secrets, and secure deploy credentials

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.3` CI/CD
- Decision: REFINE
- Learning objective: Deploy to Azure with federated identity rather than a stored client secret.
- Required prerequisites: `10.3.1`, `8.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: OIDC; federated credential; no long-lived pipeline secret.
- Technical reasoning objective: The roadmap standardises on GitHub Actions plus OIDC.
- Practical exercise: Explain why a stored Azure client secret in GitHub is the weaker option.
- Completion criteria: Demonstrate recall of OIDC deploy; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.3.3` Staging, rollback, and migrations

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.3` CI/CD
- Decision: KEEP
- Learning objective: Deploy to staging, smoke test, then production, with a rollback path.
- Required prerequisites: `10.3.2`, `3.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Staging; smoke; rollback; migration step.
- Technical reasoning objective: A pipeline without rollback is only half a delivery system.
- Practical exercise: Write the rollback step for a bad revision and where migrations run.
- Completion criteria: Demonstrate recall of rollback; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `10.4` Observability

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `10.4.1` Logs, metrics, and traces

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.4` Observability
- Decision: KEEP
- Learning objective: Distinguish logs, metrics, and traces and say when each is used.
- Required prerequisites: `5.9.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Log; metric; trace; correlation id.
- Technical reasoning objective: Observability is more than printing errors.
- Practical exercise: Choose the signal for 'error rate rose' versus 'this request was slow'.
- Completion criteria: Demonstrate recall of three signals; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.4.2` Health probes versus telemetry

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.4` Observability
- Decision: KEEP
- Learning objective: Separate platform health probes from Application Insights telemetry.
- Required prerequisites: `10.4.1`, `7.2.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Liveness; readiness; telemetry.
- Technical reasoning objective: Probes route traffic; telemetry explains what happened.
- Practical exercise: Explain why a healthy probe does not replace an error-rate alert.
- Completion criteria: Demonstrate recall of probes versus telemetry; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.4.3` Instrumentation in the app

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.4` Observability
- Decision: KEEP
- Learning objective: Add request logging and one metric or trace to the API.
- Required prerequisites: `10.4.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Structured log; metric; trace span.
- Technical reasoning objective: Uninstrumented services cannot be operated.
- Practical exercise: Add a structured log line with request id for one endpoint.
- Completion criteria: Demonstrate recall of instrumentation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `10.5` Monitoring & Incident Response

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `10.5.1` Alerts that mean something

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.5` Monitoring & Incident Response
- Decision: KEEP
- Learning objective: Create an alert on a user-facing symptom, not on every log line.
- Required prerequisites: `10.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Symptom; threshold; noise.
- Technical reasoning objective: Noisy alerts train people to ignore them.
- Practical exercise: Propose one alert for API error rate and one signal that should not page.
- Completion criteria: Demonstrate recall of useful alerts; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.5.2` Incident response steps

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.5` Monitoring & Incident Response
- Decision: KEEP
- Learning objective: Follow detect, mitigate, diagnose, and recover for one broken dependency.
- Required prerequisites: `10.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Detect; mitigate; diagnose; recover.
- Technical reasoning objective: The roadmap requires a written recovery for one broken dependency.
- Practical exercise: Write a short recovery note for a down database or search dependency.
- Completion criteria: Demonstrate recall of incident steps; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.5.3` Runbooks and post-incident notes

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.5` Monitoring & Incident Response
- Decision: KEEP
- Learning objective: Leave a runbook and a short note of what changed after the incident.
- Required prerequisites: `10.5.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Runbook; timeline; follow-up.
- Technical reasoning objective: The next failure should be cheaper than the first.
- Practical exercise: Write a one-page runbook for the dependency you broke in `10.5.2`.
- Completion criteria: Demonstrate recall of runbook; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.1` Data Literacy Fundamentals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.1.1` Data literacy and answerable questions

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.1` Data Literacy Fundamentals
- Decision: MERGE
- Merged from: `11.1.2`
- Learning objective: Explain data literacy as reasoning about evidence, not only processing files. Also: Turn a business question into a measurable question.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Question; evidence; decision.; Metric; population; time window.
- Technical reasoning objective: Phase 11 complements SQL and RAG document prep; it does not replace them. Unanswerable questions produce decorative charts.
- Practical exercise: Take a vague claim and list the data needed to support or reject it. Then: Rewrite 'Are customers happy?' as a measurable question.
- Completion criteria: Demonstrate recall of literacy purpose; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.2` Types of Data

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.2.1` Structured, semi-structured, and unstructured data

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.2` Types of Data
- Decision: KEEP
- Learning objective: Classify data by structure and say what operations fit each.
- Required prerequisites: `11.1`, `3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Table; JSON; text/document.
- Technical reasoning objective: Store and analysis choices depend on structure.
- Practical exercise: Classify five sample records and name a suitable store or tool.
- Completion criteria: Demonstrate recall of data structure; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.2.2` Quantitative and qualitative data

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.2` Types of Data
- Decision: KEEP
- Learning objective: Distinguish counts and measures from categories and narratives.
- Required prerequisites: `11.2.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Quantitative; qualitative; categorical.
- Technical reasoning objective: The analysis method follows the data type.
- Practical exercise: Choose a summary method for ticket counts and for free-text complaints.
- Completion criteria: Demonstrate recall of data kind; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.3` Data Sources & Collection

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.3.1` Primary and secondary sources

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.3` Data Sources & Collection
- Decision: KEEP
- Learning objective: Identify where data came from and whether it was collected for this question.
- Required prerequisites: `11.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Primary; secondary; collection purpose.
- Technical reasoning objective: Secondary data can be convenient and still unfit for the decision.
- Practical exercise: Evaluate whether a public dataset can answer an internal product question.
- Completion criteria: Demonstrate recall of source fitness; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.3.2` Collection bias and consent

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.3` Data Sources & Collection
- Decision: KEEP
- Learning objective: Spot collection methods that systematically miss people or events.
- Required prerequisites: `11.3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sampling; missing population; consent.
- Technical reasoning objective: A biased sample cannot be rescued by a nicer chart.
- Practical exercise: Name who is missing from an opt-in survey and how that skews the result.
- Completion criteria: Demonstrate recall of collection bias; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.4` Data Structures & Formats

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.4.1` Tables, documents, and events

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.4` Data Structures & Formats
- Decision: KEEP
- Learning objective: Choose a format for a dataset: table, document, or event stream.
- Required prerequisites: `11.2`, `3.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: CSV/table; JSON document; event.
- Technical reasoning objective: Format affects validation and later analysis.
- Practical exercise: Pick a format for daily sales, a product catalogue, and click events.
- Completion criteria: Demonstrate recall of format choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.4.2` Schemas and identifiers

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.4` Data Structures & Formats
- Decision: KEEP
- Learning objective: Define fields, types, and stable identifiers.
- Required prerequisites: `11.4.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Schema; id; type.
- Technical reasoning objective: Analysis breaks when ids change meaning or types are mixed.
- Practical exercise: Write a small schema for an orders extract.
- Completion criteria: Demonstrate recall of schema; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.5` Data Quality & Validation

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.5.1` Quality dimensions

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.5` Data Quality & Validation
- Decision: KEEP
- Learning objective: Assess completeness, accuracy, consistency, and timeliness.
- Required prerequisites: `11.4`, `3.13`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Completeness; accuracy; consistency; timeliness.
- Technical reasoning objective: A precise average of incomplete data is still misleading.
- Practical exercise: Score a sample extract on the four dimensions and name the worst gap.
- Completion criteria: Demonstrate recall of quality dimensions; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.5.2` Validation rules

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.5` Data Quality & Validation
- Decision: KEEP
- Learning objective: Write validation rules that reject or flag bad rows.
- Required prerequisites: `11.5.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Required field; range; referential check.
- Technical reasoning objective: Quality checks should be explicit and repeatable.
- Practical exercise: Write three validation rules for an orders extract.
- Completion criteria: Demonstrate recall of validation rules; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.6` Data Cleaning & Preparation

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.6.1` Cleaning without destroying evidence

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.6` Data Cleaning & Preparation
- Decision: KEEP
- Learning objective: Clean data while recording what was changed or dropped.
- Required prerequisites: `11.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Deduplicate; standardise; audit of changes.
- Technical reasoning objective: Silent cleaning makes results unreproducible.
- Practical exercise: Clean a small dirty table and keep a change log.
- Completion criteria: Demonstrate recall of audited cleaning; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.6.2` Preparation for analysis and RAG

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.6` Data Cleaning & Preparation
- Decision: KEEP
- Learning objective: Prepare fields and text so later analysis or document chunking can use them.
- Required prerequisites: `11.6.1`
- Recommended prerequisites: `9.3`
- Preview / cross-reference: none
- Core concepts: Normalise; parse dates; retain source text.
- Technical reasoning objective: Phase 11 cleaning supports both decisions and `9.3` document prep.
- Practical exercise: Prepare one messy text field for later chunking without losing the source id.
- Completion criteria: Demonstrate recall of preparation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.7` Descriptive Statistics

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.7.1` Centre and spread

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.7` Descriptive Statistics
- Decision: KEEP
- Learning objective: Compute and interpret mean, median, and a simple spread measure.
- Required prerequisites: `11.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Mean; median; range or IQR.
- Technical reasoning objective: The mean alone hides skew and outliers.
- Practical exercise: Compare mean and median for a skewed response-time sample.
- Completion criteria: Demonstrate recall of centre and spread; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.7.2` Distributions and outliers

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.7` Descriptive Statistics
- Decision: KEEP
- Learning objective: Describe a distribution and decide whether an outlier is error or signal.
- Required prerequisites: `11.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Skew; outlier; histogram idea.
- Technical reasoning objective: Deleting outliers without a reason changes the question.
- Practical exercise: Inspect a small sample, identify an outlier, and decide whether to keep it.
- Completion criteria: Demonstrate recall of outliers; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.8` Probability Fundamentals

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.8.1` Probability as uncertainty

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.8` Probability Fundamentals
- Decision: KEEP
- Learning objective: Express uncertainty as a probability and interpret it in context.
- Required prerequisites: `11.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Probability; complement; independence preview.
- Technical reasoning objective: Decisions are rarely certain; probability is the language for that.
- Practical exercise: Interpret a 0.2 failure probability for a daily job.
- Completion criteria: Demonstrate recall of probability meaning; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.8.2` Conditional probability

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.8` Probability Fundamentals
- Decision: KEEP
- Learning objective: Update a probability when new evidence arrives.
- Required prerequisites: `11.8.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Conditional; base rate.
- Technical reasoning objective: Base rates matter; a rare event stays rare even after a noisy signal.
- Practical exercise: Explain why a positive test for a rare fault is not automatically a confirmed fault.
- Completion criteria: Demonstrate recall of conditional probability; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.9` Statistical Reasoning

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.9.1` Samples and inference

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.9` Statistical Reasoning
- Decision: KEEP
- Learning objective: Distinguish a sample result from a claim about the whole population.
- Required prerequisites: `11.8`, `11.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Sample; population; uncertainty.
- Technical reasoning objective: A dashboard of last week's users is not automatically 'all users'.
- Practical exercise: State what a 50-user sample can and cannot support.
- Completion criteria: Demonstrate recall of sample versus population; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.9.2` Hypothesis and evidence strength

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.9` Statistical Reasoning
- Decision: KEEP
- Learning objective: State a hypothesis and say what evidence would weaken it.
- Required prerequisites: `11.9.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Hypothesis; alternative explanation; effect size preview.
- Technical reasoning objective: Statistical reasoning is about how strongly the data support a claim.
- Practical exercise: Write a hypothesis for a latency change and one result that would not support it.
- Completion criteria: Demonstrate recall of evidence strength; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.10` Data Exploration & Analysis

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.10.1` Exploratory questions

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.10` Data Exploration & Analysis
- Decision: KEEP
- Learning objective: Explore a dataset with a few targeted questions before modelling.
- Required prerequisites: `11.7`, `11.5`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Profile; missingness; distribution.
- Technical reasoning objective: Exploration finds quality issues and unexpected patterns.
- Practical exercise: Profile a small table: row count, missing values, and one distribution.
- Completion criteria: Demonstrate recall of exploration; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.10.2` Comparing groups

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.10` Data Exploration & Analysis
- Decision: KEEP
- Learning objective: Compare two groups without over-claiming.
- Required prerequisites: `11.10.1`
- Recommended prerequisites: none
- Preview / cross-reference: `11.13`
- Core concepts: Group comparison; sample size; confounder preview.
- Technical reasoning objective: A difference in averages is not automatically a cause.
- Practical exercise: Compare two groups' medians and list one alternative explanation.
- Completion criteria: Demonstrate recall of group comparison; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.11` Data Visualisation

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.11.1` Choosing a chart

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.11` Data Visualisation
- Decision: KEEP
- Learning objective: Choose a chart that matches the question and data type.
- Required prerequisites: `11.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Bar; line; histogram; scatter.
- Technical reasoning objective: The wrong chart hides the comparison the decision needs.
- Practical exercise: Pick a chart for trend over time and for a distribution.
- Completion criteria: Demonstrate recall of chart choice; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.11.2` Honest visual encoding

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.11` Data Visualisation
- Decision: KEEP
- Learning objective: Avoid truncated axes, 3D decoration, and missing baselines that mislead.
- Required prerequisites: `11.11.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Baseline; scale; labelling.
- Technical reasoning objective: A chart can be accurate in the data and still dishonest in the picture.
- Practical exercise: Critique a misleading chart and redraw the comparison honestly.
- Completion criteria: Demonstrate recall of honest charts; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.12` Metrics, KPIs & Measurement

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.12.1` Defining a metric

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.12` Metrics, KPIs & Measurement
- Decision: KEEP
- Learning objective: Define a metric with formula, population, and time window.
- Required prerequisites: `11.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Formula; denominator; window.
- Technical reasoning objective: Undefined KPIs cannot be compared across weeks.
- Practical exercise: Define 'activation rate' so two people would compute the same number.
- Completion criteria: Demonstrate recall of metric definition; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.12.2` Vanity versus decision metrics

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.12` Metrics, KPIs & Measurement
- Decision: KEEP
- Learning objective: Separate metrics that look good from metrics that change a decision.
- Required prerequisites: `11.12.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Vanity metric; decision metric; leading/lagging.
- Technical reasoning objective: A rising page-view count can hide a falling success rate.
- Practical exercise: Replace one vanity metric with a decision metric for the portfolio app.
- Completion criteria: Demonstrate recall of decision metrics; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.13` Correlation vs Causation

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.13.1` Correlation is not causation

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.13` Correlation vs Causation
- Decision: KEEP
- Learning objective: Explain why two series moving together does not prove one caused the other.
- Required prerequisites: `11.10`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Correlation; causation; confounder.
- Technical reasoning objective: Most dashboard stories fail at this step.
- Practical exercise: Give a correlated pair and a third factor that could explain both.
- Completion criteria: Demonstrate recall of correlation versus causation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.13.2` Causal claims and experiments

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.13` Correlation vs Causation
- Decision: KEEP
- Learning objective: State what would be needed to support a causal claim.
- Required prerequisites: `11.13.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Experiment; control; confounder control.
- Technical reasoning objective: A/B tests and controlled changes are stronger than observational stories.
- Practical exercise: Design a simple comparison that could test whether a UI change improved completion.
- Completion criteria: Demonstrate recall of causal evidence; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.14` Bias & Misleading Data

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.14.1` Sources of bias

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.14` Bias & Misleading Data
- Decision: KEEP
- Learning objective: Identify selection, measurement, and confirmation bias in a dataset or analysis.
- Required prerequisites: `11.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Selection; measurement; confirmation.
- Technical reasoning objective: Bias changes the conclusion even when the arithmetic is correct.
- Practical exercise: Find the bias in a short analysis write-up.
- Completion criteria: Demonstrate recall of bias sources; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.14.2` Misleading presentations

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.14` Bias & Misleading Data
- Decision: KEEP
- Learning objective: Spot cherry-picked windows, omitted baselines, and dual axes that mislead.
- Required prerequisites: `11.14.1`, `11.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Cherry-pick; omitted baseline; dual axis.
- Technical reasoning objective: A true number can still support a false story.
- Practical exercise: Rewrite a misleading one-paragraph result so the limitation is visible.
- Completion criteria: Demonstrate recall of misleading presentation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.15` Data Interpretation & Decision-Making

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.15.1` From result to decision

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.15` Data Interpretation & Decision-Making
- Decision: KEEP
- Learning objective: Turn an analysis result into a decision with residual uncertainty.
- Required prerequisites: `11.12`, `11.9`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Decision; uncertainty; next action.
- Technical reasoning objective: The point of analysis is a better decision, not a finished notebook.
- Practical exercise: Given a metric change, recommend act, wait, or collect more data.
- Completion criteria: Demonstrate recall of decision from evidence; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.15.2` Communicating uncertainty

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.15` Data Interpretation & Decision-Making
- Decision: KEEP
- Learning objective: State confidence and limitations without hiding the recommendation.
- Required prerequisites: `11.15.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Limitation; range; assumption.
- Technical reasoning objective: False precision is a decision risk.
- Practical exercise: Write a three-sentence recommendation that includes one limitation.
- Completion criteria: Demonstrate recall of uncertainty; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.16` Data Storytelling & Communication

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.16.1` Narrative structure

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.16` Data Storytelling & Communication
- Decision: KEEP
- Learning objective: Tell a data story with question, evidence, limitation, and recommendation.
- Required prerequisites: `11.15`, `11.11`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Question; evidence; limitation; ask.
- Technical reasoning objective: A pile of charts is not a story.
- Practical exercise: Write a short story for one portfolio metric.
- Completion criteria: Demonstrate recall of data story; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.16.2` Audience and action

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.16` Data Storytelling & Communication
- Decision: KEEP
- Learning objective: Adapt the story to the audience and the decision they must make.
- Required prerequisites: `11.16.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Audience; action; appendix detail.
- Technical reasoning objective: Executives and engineers need different detail, not different facts.
- Practical exercise: Rewrite the same finding for an engineer and for a product owner.
- Completion criteria: Demonstrate recall of audience; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.17` Data Governance & Privacy

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.17.1` Privacy and minimisation

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.17` Data Governance & Privacy
- Decision: KEEP
- Learning objective: Collect and keep only the personal data a purpose needs.
- Required prerequisites: `11.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Purpose; minimisation; retention.
- Technical reasoning objective: Unused personal data is risk without benefit.
- Practical exercise: Review a form and mark fields that are not needed for the stated purpose.
- Completion criteria: Demonstrate recall of minimisation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.17.2` Access, retention, and deletion

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.17` Data Governance & Privacy
- Decision: KEEP
- Learning objective: Define who may see data and when it is deleted.
- Required prerequisites: `11.17.1`, `6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Access control; retention; deletion.
- Technical reasoning objective: Governance is operational, not only a policy PDF.
- Practical exercise: Write access and retention rules for support tickets that contain emails.
- Completion criteria: Demonstrate recall of retention and access; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### `11.18` Data Literacy for AI Systems

Parent leaf status: **incomplete**. Proposed items remain NOT STARTED.

##### `11.18.1` Data quality for AI systems

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.18` Data Literacy for AI Systems
- Decision: KEEP
- Learning objective: Connect source quality, labels, and retrieval data to AI behaviour.
- Required prerequisites: `11.5`
- Recommended prerequisites: `9.3`, `9.8`
- Preview / cross-reference: none
- Core concepts: Label quality; document quality; eval-set bias.
- Technical reasoning objective: A RAG or eval set inherits the defects of its documents and labels.
- Practical exercise: Review a five-question eval set and mark one biased or unanswerable item.
- Completion criteria: Demonstrate recall of AI data quality; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `11.18.2` Evaluating AI claims with data

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `11.18` Data Literacy for AI Systems
- Decision: KEEP
- Learning objective: Judge an AI feature claim using labelled results, cost, and failure cases.
- Required prerequisites: `11.18.1`
- Recommended prerequisites: `9.8`
- Preview / cross-reference: none
- Core concepts: Labelled result; failure case; cost.
- Technical reasoning objective: A single good answer is not evidence the system works.
- Practical exercise: Write the evidence you would require before calling a RAG answer path production-ready.
- Completion criteria: Demonstrate recall of AI evidence; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### Proposed new leaves, not yet in the Master Index

These IDs do not conflict with current Master Index rows. They are recommendations only.

#### Proposed leaf `1.7` TypeScript

##### `1.7.1` Annotations, inference, and structural typing

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.7` TypeScript
- Decision: ADD
- Learning objective: Add types to values, read inferred types, and explain structural compatibility.
- Required prerequisites: `1.4`
- Recommended prerequisites: `1.6.3`
- Preview / cross-reference: none
- Core concepts: annotation; inference; structural typing; excess-property checks
- Technical reasoning objective: Explain why a wider object is assignable to a narrower parameter type, and when excess-property checks still fail.
- Practical exercise: Annotate a small module, then remove redundant annotations that inference already supplies.
- Completion criteria: Show annotated and inferred types, explain structural compatibility, and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.7.2` Interfaces, aliases, unions, and intersections

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.7` TypeScript
- Decision: ADD
- Learning objective: Model domain shapes with interfaces or aliases, including unions and intersections.
- Required prerequisites: `1.7.1`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: interface; type alias; union; intersection; discriminant preview
- Technical reasoning objective: Choose interface vs alias for a public API shape, and union vs intersection for a request that is either a draft or a published record.
- Practical exercise: Type an API payload with a union and an intersection, then reject an invalid combination.
- Completion criteria: Define the types, explain the choice, and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.7.3` Type narrowing

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.7` TypeScript
- Decision: ADD
- Learning objective: Narrow unions with typeof, in, equality, and custom predicates.
- Required prerequisites: `1.7.2`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: typeof; in; equality narrowing; type predicate; exhaustiveness
- Technical reasoning objective: Show how a missing exhaustiveness check lets a new union member slip through.
- Practical exercise: Write a function that narrows a union and handles every member.
- Completion criteria: Narrow correctly, explain each guard, and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.7.4` Generics and utility types

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.7` TypeScript
- Decision: ADD
- Learning objective: Write a generic function or type and use common utility types.
- Required prerequisites: `1.7.3`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: generic parameter; constraint; Partial; Pick; Omit; Record
- Technical reasoning objective: Explain why `any` destroys the benefit of a generic repository or API helper.
- Practical exercise: Implement a generic `pluck` or API result type using at least one utility type.
- Completion criteria: Use a generic and a utility type correctly and explain the constraint. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.7.5` Strict mode and tsconfig

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.7` TypeScript
- Decision: ADD
- Learning objective: Configure strict TypeScript and explain the main compiler options that catch defects.
- Required prerequisites: `1.7.1`
- Recommended prerequisites: `1.7.4`
- Preview / cross-reference: none
- Core concepts: strict; noImplicitAny; strictNullChecks; tsconfig include/exclude
- Technical reasoning objective: Show one bug that `strictNullChecks` catches and one that a missing `strict` flag would hide.
- Practical exercise: Create a tsconfig with strict mode and fix the errors it reports in a small file.
- Completion criteria: Enable strict mode, explain the key flags, and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `1.7.6` TypeScript with APIs and runtime validation

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `1.7` TypeScript
- Decision: ADD
- Learning objective: Use TypeScript at API boundaries and still validate untrusted runtime input.
- Required prerequisites: `1.7.5`
- Recommended prerequisites: `5.8`, `6.2`
- Preview / cross-reference: `6.2`
- Core concepts: DTO types; runtime schema; trust boundary; parse don't assume
- Technical reasoning objective: Explain why a typed request body is not proof that the incoming JSON is valid.
- Practical exercise: Add a runtime validator in front of a typed handler and reject a malformed payload.
- Completion criteria: Keep compile-time types and runtime validation distinct, and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### Proposed leaf `6.11` Networking Fundamentals

##### `6.11.1` TCP/IP, addressing, ports, and DNS

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.11` Networking Fundamentals
- Decision: ADD
- Learning objective: Explain how a client finds a service by name and connects to an IP and port.
- Required prerequisites: none
- Recommended prerequisites: none
- Preview / cross-reference: `6.1`
- Core concepts: IP address; port; DNS; TCP vs UDP at a practical level
- Technical reasoning objective: Trace a browser request from hostname lookup to a listening port.
- Practical exercise: Resolve a hostname, identify the destination port, and explain what DNS returned.
- Completion criteria: Explain naming, addressing, and ports, and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.11.2` Connections, timeouts, and latency

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.11` Networking Fundamentals
- Decision: ADD
- Learning objective: Describe TCP connection establishment and why timeouts and latency matter.
- Required prerequisites: `6.11.1`
- Recommended prerequisites: `7.5`
- Preview / cross-reference: none
- Core concepts: handshake; timeout; latency vs throughput; connection reuse
- Technical reasoning objective: Explain why a missing timeout can exhaust a connection pool.
- Practical exercise: Add a timeout to a client call and describe the failure the caller should see.
- Completion criteria: Explain connection and timeout behaviour and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.11.3` TLS, routing, firewalls, and reverse proxies

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.11` Networking Fundamentals
- Decision: ADD
- Learning objective: Explain HTTPS/TLS, packet path, firewall allow rules, and reverse-proxy termination.
- Required prerequisites: `6.11.2`
- Recommended prerequisites: `6.1`, `8.6`
- Preview / cross-reference: `6.1`
- Core concepts: TLS; certificate; route; firewall; reverse proxy
- Technical reasoning objective: Distinguish encrypting the hop to the proxy from encrypting the hop to the app.
- Practical exercise: Draw client → TLS → reverse proxy → app and mark where certificates and firewall rules apply.
- Completion criteria: Explain the secure path and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.11.4` Network troubleshooting

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.11` Networking Fundamentals
- Decision: ADD
- Learning objective: Diagnose a failed service call with name, route, port, TLS, and timeout checks.
- Required prerequisites: `6.11.3`
- Recommended prerequisites: `10.2`
- Preview / cross-reference: none
- Core concepts: DNS check; connect check; TLS check; timeout; status vs connection failure
- Technical reasoning objective: Separate 'connection refused' from 'HTTP 500' and say which layer failed.
- Practical exercise: Write a short troubleshooting note for one failed API call.
- Completion criteria: Identify the failing layer and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### Proposed leaf `6.12` Enterprise Integration

##### `6.12.1` API integration, webhooks, and gateways

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.12` Enterprise Integration
- Decision: ADD
- Learning objective: Choose request/response, webhook, or gateway-mediated integration for a partner.
- Required prerequisites: `6.2`, `6.3`
- Recommended prerequisites: `6.11`
- Preview / cross-reference: none
- Core concepts: sync API; webhook; API gateway; APIM as example
- Technical reasoning objective: Explain why a public partner should call a gateway rather than an ungoverned app URL.
- Practical exercise: Design one inbound webhook and one outbound API call for the portfolio app.
- Completion criteria: Choose the integration style and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.12.2` Transformation, retries, and integration errors

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.12` Enterprise Integration
- Decision: ADD
- Learning objective: Transform partner payloads and handle retryable versus permanent integration failures.
- Required prerequisites: `6.12.1`, `6.2.3`, `6.9.2`
- Recommended prerequisites: `6.10`
- Preview / cross-reference: none
- Core concepts: mapping; idempotency; retryable error; dead letter; correlation id
- Technical reasoning objective: Classify three partner failures as retry, reject, or dead-letter.
- Practical exercise: Write the retry and error-handling rules for one inbound integration.
- Completion criteria: Handle transformation and failure correctly and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `6.12.3` Enterprise platforms as examples

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `6.12` Enterprise Integration
- Decision: ADD
- Learning objective: Apply the same integration principles to Azure APIM, Boomi, and Business Central examples.
- Required prerequisites: `6.12.2`, `6.7`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: APIM policy; Boomi process; Business Central API; transferable controls
- Technical reasoning objective: Map one portfolio integration onto APIM and name the equivalent Boomi or Business Central concern.
- Practical exercise: Write a short comparison of one flow on APIM versus an iPaaS, using principles rather than product trivia.
- Completion criteria: Transfer the principles to a vendor example and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### Proposed leaf `8.9` Kubernetes Fundamentals

##### `8.9.1` Pods, deployments, and services

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.9` Kubernetes Fundamentals
- Decision: ADD
- Learning objective: Explain how a container becomes a Pod, is managed by a Deployment, and is reached through a Service.
- Required prerequisites: `8.2`, `8.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: Pod; Deployment; Service; replica
- Technical reasoning objective: Explain why a Pod IP is not a stable client address.
- Practical exercise: Describe the objects needed to run two replicas of the API and expose them inside the cluster.
- Completion criteria: Name the objects and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.9.2` Config, secrets, ingress, probes, and scaling

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.9` Kubernetes Fundamentals
- Decision: ADD
- Learning objective: Supply config and secrets, expose HTTP, and use probes and replica scaling.
- Required prerequisites: `8.9.1`, `8.6.3`
- Recommended prerequisites: `7.2.2`
- Preview / cross-reference: none
- Core concepts: ConfigMap; Secret; Ingress; liveness/readiness; HPA idea
- Technical reasoning objective: Explain why a failing readiness probe should remove traffic without necessarily killing the process.
- Practical exercise: Write the application-level Kubernetes checklist for config, probe, and ingress.
- Completion criteria: Cover the application controls and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `8.9.3` Kubernetes versus Container Apps and AKS

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `8.9` Kubernetes Fundamentals
- Decision: ADD
- Learning objective: Decide when Container Apps remains enough and what AKS adds.
- Required prerequisites: `8.9.2`, `8.6`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: managed host vs cluster; AKS control plane; operational cost
- Technical reasoning objective: Give one reason to stay on Container Apps and one reason a second independently deployed service might need AKS.
- Practical exercise: Write a short ADR: Container Apps versus AKS for the current portfolio app.
- Completion criteria: Make the hosting decision and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

#### Proposed leaf `10.6` Security Engineering

##### `10.6.1` Threat modelling and trust boundaries

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.6` Security Engineering
- Decision: ADD
- Learning objective: Draw trust boundaries and list threats for a small API and AI path.
- Required prerequisites: `6.3`, `7.7`
- Recommended prerequisites: `9.9`
- Preview / cross-reference: none
- Core concepts: asset; threat; trust boundary; attacker goal
- Technical reasoning objective: Mark the boundary between browser, API, database, and model host.
- Practical exercise: Write a short threat model for login plus one RAG query.
- Completion criteria: Identify boundaries and threats and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.6.2` OWASP Top 10 and API Security Top 10

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.6` Security Engineering
- Decision: ADD
- Learning objective: Recognise the main web and API risk categories and map them to existing controls.
- Required prerequisites: `10.6.1`, `4.11`, `6.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: injection; broken auth; XSS; CSRF; BOLA; unrestricted resource consumption
- Technical reasoning objective: Map three OWASP API risks onto controls already taught in Phases 4 and 6.
- Practical exercise: Review a short API and mark the top three applicable OWASP risks.
- Completion criteria: Map risks to controls and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.6.3` Encryption, secrets, and least privilege

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.6` Security Engineering
- Decision: ADD
- Learning objective: Distinguish hashing, encryption, secret storage, and least-privilege access.
- Required prerequisites: `10.6.2`, `6.3.3`, `8.4`
- Recommended prerequisites: none
- Preview / cross-reference: none
- Core concepts: hash vs encrypt; TLS; secret store; least privilege
- Technical reasoning objective: Explain why hashing a password is not the same as encrypting a database field.
- Practical exercise: Review a config sample and move secrets plus one over-broad permission.
- Completion criteria: Apply the controls and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

##### `10.6.4` Dependency security, secure CI/CD, and security logging

- Status: **NEW PROPOSED / NOT STARTED**
- Parent: `10.6` Security Engineering
- Decision: ADD
- Learning objective: Scan dependencies, protect the pipeline, and log security-relevant events.
- Required prerequisites: `10.6.3`, `10.3`
- Recommended prerequisites: `10.4`
- Preview / cross-reference: none
- Core concepts: dependency scan; pipeline identity; audit log; alert
- Technical reasoning objective: Explain why a green unit-test pipeline can still be an insecure release path.
- Practical exercise: Add a dependency-scan step and one security log event to a pipeline design.
- Completion criteria: Cover supply-chain and logging controls and complete the exercise. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

---

## Section F — Learning objectives

Every retained or added lesson in Section E has a learning objective and a technical reasoning objective.
No assessment scores are assigned in this proposal.

---

## Section G — Completion criteria

A NEW PROPOSED lesson may be completed only after demonstrated coverage and a valid COMPLETION checkpoint.
REFERENCE syllabus items are not completion targets and do not reopen a completed parent.
Parent-leaf completion still requires recorded official subtopics, demonstrated understanding, evidence, and validation.
Option B v2 dimensions remain recall, technical reasoning, and practical application, scored 0–2 only when tested.

---

## Section H — Required prerequisites

Only REQUIRED prerequisites block progression. RECOMMENDED and PREVIEW relationships do not block. A REQUIRED reference to a parent leaf means that parent leaf must be complete. A REQUIRED reference to a subtopic means only that subtopic must be complete. The two meanings are not interchangeable. Full semantics, the parent-aware audit, and the corrected graph are in Sections Y–AB.

| Lesson | Required |
| --- | --- |
| `1.1.1` | none |
| `1.1.2` | `1.1.1` |
| `1.2.1` | `1.1` |
| `1.2.2` | `1.2.1` |
| `1.2.3` | `1.2.2` |
| `1.3.1` | `1.2` |
| `1.3.2` | `1.3.1` |
| `1.4.1` | `1.1` |
| `1.4.2` | `1.4.1` |
| `1.4.3` | `1.4.2` |
| `1.5.1.1` | `1.1` |
| `1.5.1.2` | `1.5.1.1` |
| `1.5.2.1` | `1.5.1` |
| `1.5.2.2` | `1.5.2.1` |
| `1.5.2.3` | `1.5.2.2`, `1.5.3` |
| `1.5.3.1` | `1.5.2` |
| `1.5.3.2` | `1.5.3.1` |
| `1.5.4.1` | `1.1` |
| `1.5.4.2` | `1.5.4.1` |
| `1.5.4.3` | `1.5.4.2`, `1.2` |
| `1.6.1.1` | `1.4` |
| `1.6.1.2` | `1.6.1.1` |
| `1.6.1.3` | `1.6.1.2` |
| `1.6.2.1` | `1.6.1`, `1.5.4` |
| `1.6.2.2` | `1.6.2.1` |
| `1.6.3.6` | `1.6.2`, `1.6.1` |
| `1.6.3.7` | `1.6.2`, `1.6.1` |
| `1.6.3.8` | `1.6.3.7` |
| `1.6.3.9` | `1.6.3.8` |
| `1.6.3.10` | `1.6.3.7`, `1.6.3.6` |
| `1.6.3.11` | `1.6.3.6` |
| `1.6.4.1` | `1.6.3`, `1.6.1` |
| `1.6.4.2` | `1.6.4.1` |
| `1.6.4.3` | `1.6.4.2` |
| `2.1.1` | none |
| `2.1.2` | `2.1.1` |
| `2.2.1` | `2.1` |
| `2.2.2` | `2.2.1` |
| `2.2.3` | `2.2.2`, `2.1` |
| `2.3.1` | `2.1`, `2.2` |
| `2.3.2` | `2.3.1` |
| `2.4.1` | `2.2` |
| `2.4.2` | `2.4.1` |
| `2.4.3` | `2.4.2` |
| `2.5.1` | `2.2` |
| `2.5.2` | `2.5.1` |
| `2.5.3` | `2.5.2`, `2.2.1` |
| `2.6.1` | `2.4`, `2.5` |
| `2.6.2` | `2.6.1` |
| `2.6.3` | `2.6.2`, `2.1` |
| `2.7.1` | `2.3`, `2.4` |
| `2.7.2` | `2.7.1`, `2.4.2` |
| `2.7.3` | `2.7.2` |
| `2.8.1` | `2.1`, `2.2` |
| `2.8.2` | `2.8.1` |
| `2.8.3` | `2.8.2` |
| `2.9.1` | `2.1`, `2.2` |
| `2.9.2` | `2.9.1` |
| `2.9.3` | `2.9.2` |
| `3.1.1` | none |
| `3.1.2` | `3.1.1` |
| `3.1.3` | `3.1.2` |
| `3.2.1` | `3.1` |
| `3.2.2` | `3.2.1` |
| `3.2.3` | `3.2.2` |
| `3.3.1` | `3.2` |
| `3.3.2` | `3.3.1` |
| `3.4.1` | `3.3` |
| `3.4.2` | `3.4.1` |
| `3.4.3` | `3.4.2`, `3.3.2` |
| `3.5.1` | `3.2`, `3.3` |
| `3.5.2` | `3.5.1` |
| `3.5.3` | `3.5.2` |
| `3.6.1` | `3.3` |
| `3.6.2` | `3.6.1` |
| `3.6.3` | `3.6.2` |
| `3.7.1` | `3.4`, `3.6` |
| `3.7.2` | `3.7.1` |
| `3.7.3` | `3.7.2`, `3.5` |
| `3.8.1` | `3.2`, `2.6` |
| `3.8.2` | `3.8.1`, `3.4`, `3.5` |
| `3.8.3` | `3.8.2` |
| `3.9.1` | `3.2` |
| `3.9.2` | `3.9.1` |
| `3.9.3` | `3.9.2` |
| `3.10.1` | `3.9` |
| `3.10.2` | `3.10.1` |
| `3.10.3` | `3.10.2` |
| `3.11.1` | `3.8`, `3.5` |
| `3.11.2` | `3.11.1` |
| `3.11.3` | `3.11.2` |
| `3.12.1` | `3.1`, `3.2` |
| `3.12.2` | `3.12.1` |
| `3.12.3` | `3.12.2`, `3.11` |
| `3.13.1` | `3.2`, `3.12` |
| `3.13.2` | `3.13.1` |
| `3.13.3` | `3.13.2` |
| `3.14.1` | `3.9`, `3.10` |
| `3.14.2` | `3.14.1` |
| `3.14.3` | `3.14.2` |
| `3.15.1` | `3.1`, `3.12` |
| `3.15.2` | `3.15.1` |
| `4.1.1` | none |
| `4.1.2` | `4.1.1` |
| `4.1.3` | `4.1.2` |
| `4.2.1` | `4.1` |
| `4.2.2` | `4.2.1`, `1.2` |
| `4.2.3` | `4.2.2` |
| `4.3.1` | `4.2` |
| `4.3.2` | `4.3.1`, `1.3` |
| `4.4.1` | `4.3`, `1.6.3` |
| `4.4.2` | `4.4.1` |
| `4.4.3` | `4.4.2` |
| `4.5.1` | `4.4`, `1.6.4` |
| `4.5.2` | `4.5.1` |
| `4.5.3` | `4.5.2` |
| `4.6.1` | `4.1`, `4.4` |
| `4.6.2` | `4.6.1` |
| `4.7.1` | `4.5` |
| `4.7.2` | `4.7.1` |
| `4.7.3` | `4.7.2` |
| `4.8.1` | `4.5`, `4.7` |
| `4.8.2` | `4.8.1` |
| `4.8.3` | `4.8.2` |
| `4.9.1` | `4.4`, `4.1` |
| `4.9.2` | `4.9.1`, `3.2` |
| `4.9.3` | `4.9.2` |
| `4.10.1` | `4.7`, `4.9` |
| `4.10.2` | `4.10.1`, `4.7` |
| `4.10.3` | `4.10.2`, `3.12` |
| `4.11.1` | `4.1`, `4.9` |
| `4.11.2` | `4.11.1` |
| `4.11.3` | `4.11.2`, `3.11` |
| `5.1.1` | none |
| `5.1.2` | `5.1.1` |
| `5.2.1` | `5.1`, `1.4` |
| `5.2.2` | `5.2.1` |
| `5.3.1` | `5.2` |
| `5.3.2` | `5.3.1`, `1.3` |
| `5.3.3` | `5.3.2` |
| `5.4.1` | `5.3`, `1.6.3` |
| `5.4.2` | `5.4.1` |
| `5.4.3` | `5.4.2`, `1.6.4` |
| `5.5.1` | `5.1` |
| `5.5.2` | `5.5.1` |
| `5.5.3` | `5.5.2` |
| `5.6.1` | `5.3`, `1.5.2` |
| `5.6.2` | `5.6.1` |
| `5.6.3` | `5.6.2` |
| `5.7.1` | `5.3` |
| `5.7.2` | `5.7.1` |
| `5.7.3` | `5.7.2` |
| `5.8.1` | `5.5`, `5.7` |
| `5.8.2` | `5.8.1`, `4.7` |
| `5.8.3` | `5.8.2`, `5.7.3` |
| `5.9.1` | `5.8`, `5.5` |
| `5.9.2` | `5.9.1` |
| `5.9.3` | `5.9.2` |
| `6.1.1` | none |
| `6.1.2` | `6.1.1` |
| `6.1.3` | `6.1.2` |
| `6.2.1` | `6.1` |
| `6.2.2` | `6.2.1`, `3.3.2` |
| `6.2.3` | `6.2.2` |
| `6.3.1` | `6.1` |
| `6.3.2` | `6.3.1` |
| `6.3.3` | `6.3.2` |
| `6.4.1` | `6.3` |
| `6.4.2` | `6.4.1` |
| `6.4.3` | `6.4.2` |
| `6.5.1` | `6.3` |
| `6.5.2` | `6.5.1` |
| `6.5.3` | `6.5.2` |
| `6.6.1` | `6.3` |
| `6.6.2` | `6.6.1` |
| `6.6.3` | `6.6.2`, `6.5` |
| `6.7.1` | `6.3`, `6.6` |
| `6.7.2` | `6.7.1` |
| `6.7.3` | `6.7.2` |
| `6.8.1` | `6.2`, `3.11` |
| `6.8.2` | `6.8.1` |
| `6.8.3` | `6.8.2`, `6.1.3` |
| `6.9.1` | `6.2` |
| `6.9.2` | `6.9.1`, `6.2.3` |
| `6.9.3` | `6.9.2` |
| `6.10.1` | `6.9` |
| `6.10.2` | `6.10.1`, `3.9` |
| `6.10.3` | `6.10.2` |
| `7.1.1` | `2.1`, `6.2` |
| `7.1.2` | `7.1.1` |
| `7.1.3` | `7.1.2`, `6.5` |
| `7.2.1` | `7.1` |
| `7.2.2` | `7.2.1` |
| `7.2.3` | `7.2.2`, `6.5` |
| `7.3.1` | `7.1`, `6.9` |
| `7.3.2` | `7.3.1` |
| `7.3.3` | `7.3.2`, `3.10` |
| `7.4.1` | `7.3` |
| `7.4.2` | `7.4.1` |
| `7.5.1` | `6.1.2`, `7.3` |
| `7.5.2` | `7.5.1` |
| `7.5.3` | `7.5.2`, `6.9` |
| `7.6.1` | `4.7`, `7.1` |
| `7.6.2` | `7.6.1`, `6.10` |
| `7.6.3` | `7.6.2` |
| `7.7.1` | `7.1` |
| `7.7.2` | `7.7.1`, `7.6` |
| `7.7.3` | `7.7.2` |
| `8.1.1` | `5.9` |
| `8.1.2` | `8.1.1` |
| `8.1.3` | `8.1.2` |
| `8.2.1` | `8.1` |
| `8.2.2` | `8.2.1`, `3.2` |
| `8.2.3` | `8.2.2` |
| `8.3.1` | none |
| `8.3.2` | `8.3.1` |
| `8.3.3` | `8.3.2` |
| `8.4.1` | `8.3`, `6.7` |
| `8.4.2` | `8.4.1` |
| `8.4.3` | `8.4.2` |
| `8.5.1` | `8.3`, `6.10` |
| `8.5.2` | `8.5.1` |
| `8.6.1` | `8.2`, `8.3` |
| `8.6.2` | `8.6.1`, `8.1` |
| `8.6.3` | `8.6.2`, `8.4` |
| `8.7.1` | `3.1` |
| `8.7.2` | `8.7.1` |
| `8.7.3` | `8.7.2`, `3.1.3` |
| `8.8.1` | `8.3` |
| `8.8.2` | `8.8.1` |
| `8.8.3` | `8.8.2` |
| `9.1.1` | none |
| `9.1.2` | `9.1.1` |
| `9.1.3` | `9.1.2`, `8.4` |
| `9.2.1` | `9.1` |
| `9.2.2` | `9.2.1` |
| `9.2.3` | `9.2.2` |
| `9.3.1` | `9.1`, `3.13` |
| `9.3.2` | `9.3.1` |
| `9.3.3` | `9.3.2`, `6.4` |
| `9.4.1` | `9.3` |
| `9.4.2` | `9.4.1` |
| `9.4.3` | `9.4.2` |
| `9.5.1` | `9.4` |
| `9.5.2` | `9.5.1`, `8.7` |
| `9.5.3` | `9.5.2` |
| `9.6.1` | `9.5`, `9.2` |
| `9.6.2` | `9.6.1` |
| `9.6.3` | `9.6.2`, `8.7.3` |
| `9.7.1` | `9.6`, `5.8` |
| `9.7.2` | `9.7.1`, `6.4` |
| `9.7.3` | `9.7.2`, `6.10` |
| `9.8.1` | `9.6` |
| `9.8.2` | `9.8.1` |
| `9.8.3` | `9.8.2` |
| `9.9.1` | `9.2`, `9.6` |
| `9.9.2` | `9.9.1`, `9.3.3` |
| `9.9.3` | `9.9.2`, `9.7.2` |
| `9.10.1` | `9.7` |
| `9.10.2` | `9.10.1` |
| `9.10.3` | `9.10.2`, `9.7.2` |
| `10.1.1` | none |
| `10.1.2` | `10.1.1` |
| `10.1.3` | `10.1.2` |
| `10.2.1` | `5.7` |
| `10.2.2` | `10.2.1` |
| `10.2.3` | `10.2.2` |
| `10.3.1` | `10.2`, `10.1` |
| `10.3.2` | `10.3.1`, `8.4` |
| `10.3.3` | `10.3.2`, `3.9` |
| `10.4.1` | `5.9.2` |
| `10.4.2` | `10.4.1`, `7.2.2` |
| `10.4.3` | `10.4.2` |
| `10.5.1` | `10.4` |
| `10.5.2` | `10.5.1` |
| `10.5.3` | `10.5.2` |
| `11.1.1` | none |
| `11.2.1` | `11.1`, `3.1` |
| `11.2.2` | `11.2.1` |
| `11.3.1` | `11.1` |
| `11.3.2` | `11.3.1` |
| `11.4.1` | `11.2`, `3.1` |
| `11.4.2` | `11.4.1` |
| `11.5.1` | `11.4`, `3.13` |
| `11.5.2` | `11.5.1` |
| `11.6.1` | `11.5` |
| `11.6.2` | `11.6.1` |
| `11.7.1` | `11.2` |
| `11.7.2` | `11.7.1` |
| `11.8.1` | `11.7` |
| `11.8.2` | `11.8.1` |
| `11.9.1` | `11.8`, `11.3` |
| `11.9.2` | `11.9.1` |
| `11.10.1` | `11.7`, `11.5` |
| `11.10.2` | `11.10.1` |
| `11.11.1` | `11.7` |
| `11.11.2` | `11.11.1` |
| `11.12.1` | `11.1` |
| `11.12.2` | `11.12.1` |
| `11.13.1` | `11.10` |
| `11.13.2` | `11.13.1` |
| `11.14.1` | `11.3` |
| `11.14.2` | `11.14.1`, `11.11` |
| `11.15.1` | `11.12`, `11.9` |
| `11.15.2` | `11.15.1` |
| `11.16.1` | `11.15`, `11.11` |
| `11.16.2` | `11.16.1` |
| `11.17.1` | `11.3` |
| `11.17.2` | `11.17.1`, `6.4` |
| `11.18.1` | `11.5` |
| `11.18.2` | `11.18.1` |
| `1.7.1` | `1.4` |
| `1.7.2` | `1.7.1` |
| `1.7.3` | `1.7.2` |
| `1.7.4` | `1.7.3` |
| `1.7.5` | `1.7.1` |
| `1.7.6` | `1.7.5` |
| `6.11.1` | none |
| `6.11.2` | `6.11.1` |
| `6.11.3` | `6.11.2` |
| `6.11.4` | `6.11.3` |
| `6.12.1` | `6.2`, `6.3` |
| `6.12.2` | `6.12.1`, `6.2.3`, `6.9.2` |
| `6.12.3` | `6.12.2`, `6.7` |
| `8.9.1` | `8.2`, `8.6` |
| `8.9.2` | `8.9.1`, `8.6.3` |
| `8.9.3` | `8.9.2`, `8.6` |
| `10.6.1` | `6.3`, `7.7` |
| `10.6.2` | `10.6.1`, `4.11`, `6.4` |
| `10.6.3` | `10.6.2`, `6.3.3`, `8.4` |
| `10.6.4` | `10.6.3`, `10.3` |

---

## Section I — Recommended prerequisites

| Lesson | Recommended |
| --- | --- |
| `3.3.2` | `3.4.2` |
| `3.13.2` | `6.2` |
| `4.7.3` | `10.2` |
| `4.11.2` | `6.3` |
| `5.1.2` | `5.5.1` |
| `5.8.1` | `6.2` |
| `9.8.3` | `10.3` |
| `11.6.2` | `9.3` |
| `11.18.1` | `9.3`, `9.8` |
| `11.18.2` | `9.8` |
| `1.7.1` | `1.6.3` |
| `1.7.5` | `1.7.4` |
| `1.7.6` | `5.8`, `6.2` |
| `6.11.2` | `7.5` |
| `6.11.3` | `6.1`, `8.6` |
| `6.11.4` | `10.2` |
| `6.12.1` | `6.11` |
| `6.12.2` | `6.10` |
| `8.9.2` | `7.2.2` |
| `10.6.1` | `9.9` |
| `10.6.4` | `10.4` |

---

## Section J — Preview and cross-references

| Lesson | Preview / cross-reference |
| --- | --- |
| `2.4.3` | `2.7.2` |
| `3.2.2` | `3.13` |
| `3.9.3` | `3.14` |
| `4.9.3` | `4.11` |
| `5.7.3` | `5.8` |
| `5.9.2` | `10.4` |
| `5.9.3` | `8.1` |
| `8.7.1` | `9.5` |
| `11.10.2` | `11.13` |
| `1.7.6` | `6.2` |
| `6.11.1` | `6.1` |
| `6.11.3` | `6.1` |

Significant prerequisite corrections:

- Revised `3.3.2` (previously `3.3.3`) no longer requires later leaf `3.4`. Stable `ORDER BY` is recommended, then applied in `3.4.3`.
- `3.4.3` requires revised paging lesson `3.3.2` plus filter/sort, after both exist.
- `2.4.3` no longer requires later leaf `2.7`. Graph traversal `2.7.2` is a preview.
- `2.7.2` requires queue lesson `2.4.2`, not the later choice lesson `2.4.3`.
- Forward `overview` references from earlier Phase 1 lessons were removed or reclassified as preview.
- `2.4.3` recommended grouping `2.7` was replaced with a preview of leaf lesson `2.7.2`.
- This technical correction pass reclassified later-leaf REQUIRED references that created parent/subtopic cycles or impossible forward blockers. See Section AA.

---

## Section K — Topic overlap review

| Overlap | Primary location | Cross-reference |
| --- | --- | --- |
| Classes vs Inheritance | `1.6.3.6` and remaining Classes lessons; broader design in `1.6.4` | `1.6.4` does not reteach completed `extends` |
| Constructors vs class constructors | `1.6.2` then `1.6.3.7` | Compare `new`; keep both leaves |
| Prototype chain vs method lookup | `1.6.1` | Classes lessons recall lookup |
| Event loop vs microtasks | `1.5.2` then `1.5.3` | Mixed-order drills may mention both |
| JS / PHP / Python OOP | Phase 1 for mechanism; `4.4`/`4.5` and `5.4` for language application | Later languages cross-reference Phase 1 |
| SQL vs data literacy | Phase 3 for queries; Phase 11 for evidence | `11.4`–`11.6` complement `3.1`/`3.13`/`9.3` |
| APIs vs distributed systems | Phase 6 contracts; Phase 7 failure and consistency | `7.3` does not reteach REST |
| Docker vs containers | `8.1` images; `8.2` container model | Kubernetes is proposed `8.9` |
| AuthN vs AuthZ | `6.3` then `6.4` | Sessions, JWT, OAuth, Azure identity stay in their leaves |
| AI agents vs architecture | `9.7` agent loop; `7.6`/`7.7` system design | Do not merge the leaves |
| Testing across languages | `5.7` pytest; `10.2` pyramid and debugging | Language mechanics stay local |
| Caching vs performance | `6.8` cache mechanics; `7.1` measurement | Cache only after a profile |
| HTTP vs networking | `6.1` HTTP messages; proposed `6.11` TCP/DNS/TLS | `6.1` does not become a full networking course |
| Load balancing vs networking | `7.2` balancer role; `6.11` path and proxies | Cross-reference only |

---

## Section L — TypeScript coverage

Phase 1 is named JavaScript & TypeScript runtime, but current leaves teach JavaScript runtime behaviour.
Recommended dedicated area: proposed leaf `1.7` TypeScript, with `1.7.1`–`1.7.6`.
Coverage includes annotations, inference, interfaces, aliases, unions, intersections, narrowing, generics, utility types, structural typing, strict mode, tsconfig, API use, and runtime validation versus compile-time types.
`1.7` does not exist in the Master Index. Do not integrate it without approval.
`1.7.6` keeps API-boundary and runtime-validation objectives. `6.2` is recommended background and a preview, not a blocking prerequisite. TypeScript can be learned before REST APIs.

---

## Section M — Networking coverage

Recommended placement: proposed leaf `6.11` Networking Fundamentals, before or alongside HTTP study, and before Docker networking, Azure hosting, and distributed systems.
`6.1` remains the HTTP message leaf. `7.2` remains load balancing. `6.11` covers TCP/IP, DNS, addressing, ports, TLS, routing, firewalls, reverse proxies, connections, timeouts, latency, and troubleshooting.

---

## Section N — Security coverage

Security stays integrated: `4.11` injection/XSS/encoding; `6.3`–`6.7` authN/authZ/OAuth/OIDC; `6.5.3` CSRF; `8.4` identity; `9.9` AI safety; `10.3` pipeline credentials.
A dedicated leaf is justified for threat modelling, OWASP review, encryption, dependency security, secure CI/CD, and security logging. Proposed leaf: `10.6` Security Engineering.

---

## Section O — Kubernetes coverage

Docker and Azure Container Apps stay in `8.1`, `8.2`, and `8.6`.
Proposed leaf `8.9` covers Pods, Deployments, Services, ConfigMaps, Secrets, Ingress, scaling, probes, and Kubernetes versus Container Apps / AKS.
Priority is application deployment and architecture. Advanced cluster administration and CKA-style operations stay optional and out of the core syllabus.
Roadmap position remains: Kubernetes only when a real workload needs a cluster.

---

## Section P — Enterprise integration coverage

Existing leaves already cover APIs, queues, events, retries, and idempotency.
Proposed leaf `6.12` adds integration style, webhooks, gateways, transformation, enterprise auth, and vendor examples: Azure APIM, Boomi, and Business Central.
Teaching stays on transferable principles. Vendor products are examples, not a second career roadmap.

---

## Section Q — Optional future technologies

| Technology | Career relevance | Existing coverage | Gap | Priority | Placement | Dedicated leaf now? |
| --- | --- | --- | --- | --- | --- | --- |
| Go | Useful, not required by the current roadmap | None | Language and concurrency model | Low | Future language leaf if a role needs it | No |
| n8n | High for roadmap Phase 6 | Roadmap only | Workflow tool practice | Medium | Optional practice under proposed `6.12` | No |
| Advanced Kubernetes | Only if AKS is required | Proposed `8.9` fundamentals | Cluster administration | Low | Optional after `8.9` | No |
| Advanced data engineering | Out of scope unless a role requires it | `3.15`, Phase 11 | Warehouse/Spark | Low | Separate track | No |
| Additional AI orchestration frameworks | LangGraph is the roadmap path | `9.7` | Other frameworks | Low | Cross-reference in `9.7` | No |

---

## Section R — Existing activity evidence mapping

| Lesson | Already demonstrated | Supporting evidence |
| --- | --- | --- |
| `1.6.3.7` | Class declarations; constructors; instance properties | Practical Challenge, 2026-12-26, 6/6 |
| `1.6.3.8` | Instance property ownership; prototype methods; shadowing | Practical Challenge evidence on ownership, lookup, and shadowing |
| `1.6.3.9` | Getters, setters, `#` fields, validation, recursion pitfall | Getters activity, 2026-12-26, 6/6 |
| `1.6.3.10` | Static properties and methods; static inheritance and `this` | Static Methods activity 6/6; Practical Challenge static properties |
| `1.6.3.11` | `super()`; override; `super.method()` | Practical Challenge; Static Methods `super` in static methods |

---

## Section S — Evidence-based fast-tracking

Do not mark `1.6.3.7`–`1.6.3.11` complete from activity history.

### `1.6.3.7`
- Gaps: class fields versus constructor assignment; `new` failure modes; independent instance state under targeted questioning.
- Targeted assessment: declare a class, construct two instances, and explain own versus shared state.
- Completion: targeted assessment passed and COMPLETION checkpoint imported.

### `1.6.3.8`
- Gaps: public field syntax versus prototype methods as a dedicated class-body distinction.
- Targeted assessment: show shared method, separate fields, and one shadowing case.
- Completion: targeted assessment passed and checkpoint imported.

### `1.6.3.9`
- Gaps: little remaining if the BankAccount exercise is reconfirmed; check private-field brand check and setter recursion once.
- Targeted assessment: short reconfirm of getter/setter/`#` and one invalid write.
- Completion: reconfirm passed and checkpoint imported. Abbreviated teaching is allowed.

### `1.6.3.10`
- Gaps: static `this` in a subclass call; instance method calling a static member.
- Targeted assessment: static field plus subclass override or `super` in a static method.
- Completion: targeted assessment passed and checkpoint imported. Abbreviated teaching is allowed.

### `1.6.3.11`
- Gaps: distinguish constructor `super()` from method `super.method()` under a new example.
- Targeted assessment: subclass override that calls `super` and extends the result.
- Completion: targeted assessment passed and checkpoint imported.

---

## Section T — Curriculum change-control policy

Once official lesson IDs are approved:

1. Never silently reuse an ID.
2. Never renumber a completed lesson.
3. Never overwrite a historical title without an explicit migration decision.
4. Preserve completion evidence.
5. Record curriculum revisions in the proposal or a later approved changelog.
6. Document newly introduced lessons.
7. Document deprecated or replaced lessons.
8. Keep Option B v2 compatibility.

Reserved IDs `1.6.3.1`–`1.6.3.5` must not be reused for new lessons.

### Old-to-new mapping for this revision

| Previous proposal ID | Revised ID | Notes |
| --- | --- | --- |
| `1.1.1` | `1.1.1` | unchanged |
| `1.1.2` | `1.1.1` | absorbed by merge |
| `1.1.3` | `1.1.2` | compacted after merge |
| `1.2.1` | `1.2.1` | unchanged |
| `1.2.2` | `1.2.2` | unchanged |
| `1.2.3` | `1.2.3` | unchanged |
| `1.3.1` | `1.3.1` | unchanged |
| `1.3.2` | `1.3.2` | unchanged |
| `1.3.3` | `1.3.2` | absorbed by merge |
| `1.4.1` | `1.4.1` | unchanged |
| `1.4.2` | `1.4.2` | unchanged |
| `1.4.3` | `1.4.3` | unchanged |
| `1.5.1.1` | `1.5.1.1` | unchanged |
| `1.5.1.2` | `1.5.1.1` | absorbed by merge |
| `1.5.1.3` | `1.5.1.2` | compacted after merge |
| `1.5.2.1` | `1.5.2.1` | unchanged |
| `1.5.2.2` | `1.5.2.2` | unchanged |
| `1.5.2.3` | `1.5.2.3` | unchanged |
| `1.5.3.1` | `1.5.3.1` | unchanged |
| `1.5.3.2` | `1.5.3.2` | unchanged |
| `1.5.3.3` | `1.5.3.2` | absorbed by merge |
| `1.5.4.1` | `1.5.4.1` | unchanged |
| `1.5.4.2` | `1.5.4.2` | unchanged |
| `1.5.4.3` | `1.5.4.3` | unchanged |
| `1.6.1.1` | `1.6.1.1` | unchanged |
| `1.6.1.2` | `1.6.1.2` | unchanged |
| `1.6.1.3` | `1.6.1.3` | unchanged |
| `1.6.2.1` | `1.6.2.1` | unchanged |
| `1.6.2.2` | `1.6.2.2` | unchanged |
| `1.6.2.3` | `1.6.2.2` | absorbed by merge |
| `1.6.3.6` | `1.6.3.6` | unchanged |
| `1.6.3.7` | `1.6.3.7` | unchanged |
| `1.6.3.8` | `1.6.3.8` | unchanged |
| `1.6.3.9` | `1.6.3.9` | unchanged |
| `1.6.3.10` | `1.6.3.10` | unchanged |
| `1.6.3.11` | `1.6.3.11` | unchanged |
| `1.6.4.1` | `1.6.4.1` | unchanged |
| `1.6.4.2` | `1.6.4.2` | unchanged |
| `1.6.4.3` | `1.6.4.3` | unchanged |
| `2.1.1` | `2.1.1` | unchanged |
| `2.1.2` | `2.1.2` | unchanged |
| `2.1.3` | `2.1.2` | absorbed by merge |
| `2.2.1` | `2.2.1` | unchanged |
| `2.2.2` | `2.2.2` | unchanged |
| `2.2.3` | `2.2.3` | unchanged |
| `2.3.1` | `2.3.1` | unchanged |
| `2.3.2` | `2.3.2` | unchanged |
| `2.3.3` | `2.3.2` | absorbed by merge |
| `2.4.1` | `2.4.1` | unchanged |
| `2.4.2` | `2.4.2` | unchanged |
| `2.4.3` | `2.4.3` | unchanged |
| `2.5.1` | `2.5.1` | unchanged |
| `2.5.2` | `2.5.2` | unchanged |
| `2.5.3` | `2.5.3` | unchanged |
| `2.6.1` | `2.6.1` | unchanged |
| `2.6.2` | `2.6.2` | unchanged |
| `2.6.3` | `2.6.3` | unchanged |
| `2.7.1` | `2.7.1` | unchanged |
| `2.7.2` | `2.7.2` | unchanged |
| `2.7.3` | `2.7.3` | unchanged |
| `2.8.1` | `2.8.1` | unchanged |
| `2.8.2` | `2.8.2` | unchanged |
| `2.8.3` | `2.8.3` | unchanged |
| `2.9.1` | `2.9.1` | unchanged |
| `2.9.2` | `2.9.2` | unchanged |
| `2.9.3` | `2.9.3` | unchanged |
| `3.1.1` | `3.1.1` | unchanged |
| `3.1.2` | `3.1.2` | unchanged |
| `3.1.3` | `3.1.3` | unchanged |
| `3.2.1` | `3.2.1` | unchanged |
| `3.2.2` | `3.2.2` | unchanged |
| `3.2.3` | `3.2.3` | unchanged |
| `3.3.1` | `3.3.1` | unchanged |
| `3.3.2` | `3.3.1` | absorbed by merge |
| `3.3.3` | `3.3.2` | compacted after merge |
| `3.4.1` | `3.4.1` | unchanged |
| `3.4.2` | `3.4.2` | unchanged |
| `3.4.3` | `3.4.3` | unchanged |
| `3.5.1` | `3.5.1` | unchanged |
| `3.5.2` | `3.5.2` | unchanged |
| `3.5.3` | `3.5.3` | unchanged |
| `3.6.1` | `3.6.1` | unchanged |
| `3.6.2` | `3.6.2` | unchanged |
| `3.6.3` | `3.6.3` | unchanged |
| `3.7.1` | `3.7.1` | unchanged |
| `3.7.2` | `3.7.2` | unchanged |
| `3.7.3` | `3.7.3` | unchanged |
| `3.8.1` | `3.8.1` | unchanged |
| `3.8.2` | `3.8.2` | unchanged |
| `3.8.3` | `3.8.3` | unchanged |
| `3.9.1` | `3.9.1` | unchanged |
| `3.9.2` | `3.9.2` | unchanged |
| `3.9.3` | `3.9.3` | unchanged |
| `3.10.1` | `3.10.1` | unchanged |
| `3.10.2` | `3.10.2` | unchanged |
| `3.10.3` | `3.10.3` | unchanged |
| `3.11.1` | `3.11.1` | unchanged |
| `3.11.2` | `3.11.2` | unchanged |
| `3.11.3` | `3.11.3` | unchanged |
| `3.12.1` | `3.12.1` | unchanged |
| `3.12.2` | `3.12.2` | unchanged |
| `3.12.3` | `3.12.3` | unchanged |
| `3.13.1` | `3.13.1` | unchanged |
| `3.13.2` | `3.13.2` | unchanged |
| `3.13.3` | `3.13.3` | unchanged |
| `3.14.1` | `3.14.1` | unchanged |
| `3.14.2` | `3.14.2` | unchanged |
| `3.14.3` | `3.14.3` | unchanged |
| `3.15.1` | `3.15.1` | unchanged |
| `3.15.2` | `3.15.2` | unchanged |
| `3.15.3` | `3.15.2` | absorbed by merge |
| `4.1.1` | `4.1.1` | unchanged |
| `4.1.2` | `4.1.2` | unchanged |
| `4.1.3` | `4.1.3` | unchanged |
| `4.2.1` | `4.2.1` | unchanged |
| `4.2.2` | `4.2.2` | unchanged |
| `4.2.3` | `4.2.3` | unchanged |
| `4.3.1` | `4.3.1` | unchanged |
| `4.3.2` | `4.3.2` | unchanged |
| `4.3.3` | `4.3.2` | absorbed by merge |
| `4.4.1` | `4.4.1` | unchanged |
| `4.4.2` | `4.4.2` | unchanged |
| `4.4.3` | `4.4.3` | unchanged |
| `4.5.1` | `4.5.1` | unchanged |
| `4.5.2` | `4.5.2` | unchanged |
| `4.5.3` | `4.5.3` | unchanged |
| `4.6.1` | `4.6.1` | unchanged |
| `4.6.2` | `4.6.2` | unchanged |
| `4.6.3` | `4.6.2` | absorbed by merge |
| `4.7.1` | `4.7.1` | unchanged |
| `4.7.2` | `4.7.2` | unchanged |
| `4.7.3` | `4.7.3` | unchanged |
| `4.8.1` | `4.8.1` | unchanged |
| `4.8.2` | `4.8.2` | unchanged |
| `4.8.3` | `4.8.3` | unchanged |
| `4.9.1` | `4.9.1` | unchanged |
| `4.9.2` | `4.9.2` | unchanged |
| `4.9.3` | `4.9.3` | unchanged |
| `4.10.1` | `4.10.1` | unchanged |
| `4.10.2` | `4.10.2` | unchanged |
| `4.10.3` | `4.10.3` | unchanged |
| `4.11.1` | `4.11.1` | unchanged |
| `4.11.2` | `4.11.2` | unchanged |
| `4.11.3` | `4.11.3` | unchanged |
| `5.1.1` | `5.1.1` | unchanged |
| `5.1.2` | `5.5.1` | absorbed by merge |
| `5.1.3` | `5.1.2` | compacted after merge |
| `5.2.1` | `5.2.1` | unchanged |
| `5.2.2` | `5.2.2` | unchanged |
| `5.2.3` | `5.2.1` | absorbed by merge |
| `5.3.1` | `5.3.1` | unchanged |
| `5.3.2` | `5.3.2` | unchanged |
| `5.3.3` | `5.3.3` | unchanged |
| `5.4.1` | `5.4.1` | unchanged |
| `5.4.2` | `5.4.2` | unchanged |
| `5.4.3` | `5.4.3` | unchanged |
| `5.5.1` | `5.5.1` | unchanged |
| `5.5.2` | `5.5.2` | unchanged |
| `5.5.3` | `5.5.3` | unchanged |
| `5.6.1` | `5.6.1` | unchanged |
| `5.6.2` | `5.6.2` | unchanged |
| `5.6.3` | `5.6.3` | unchanged |
| `5.7.1` | `5.7.1` | unchanged |
| `5.7.2` | `5.7.2` | unchanged |
| `5.7.3` | `5.7.3` | unchanged |
| `5.8.1` | `5.8.1` | unchanged |
| `5.8.2` | `5.8.2` | unchanged |
| `5.8.3` | `5.8.3` | unchanged |
| `5.9.1` | `5.9.1` | unchanged |
| `5.9.2` | `5.9.2` | unchanged |
| `5.9.3` | `5.9.3` | unchanged |
| `6.1.1` | `6.1.1` | unchanged |
| `6.1.2` | `6.1.2` | unchanged |
| `6.1.3` | `6.1.3` | unchanged |
| `6.2.1` | `6.2.1` | unchanged |
| `6.2.2` | `6.2.2` | unchanged |
| `6.2.3` | `6.2.3` | unchanged |
| `6.3.1` | `6.3.1` | unchanged |
| `6.3.2` | `6.3.2` | unchanged |
| `6.3.3` | `6.3.3` | unchanged |
| `6.4.1` | `6.4.1` | unchanged |
| `6.4.2` | `6.4.2` | unchanged |
| `6.4.3` | `6.4.3` | unchanged |
| `6.5.1` | `6.5.1` | unchanged |
| `6.5.2` | `6.5.2` | unchanged |
| `6.5.3` | `6.5.3` | unchanged |
| `6.6.1` | `6.6.1` | unchanged |
| `6.6.2` | `6.6.2` | unchanged |
| `6.6.3` | `6.6.3` | unchanged |
| `6.7.1` | `6.7.1` | unchanged |
| `6.7.2` | `6.7.2` | unchanged |
| `6.7.3` | `6.7.3` | unchanged |
| `6.8.1` | `6.8.1` | unchanged |
| `6.8.2` | `6.8.2` | unchanged |
| `6.8.3` | `6.8.3` | unchanged |
| `6.9.1` | `6.9.1` | unchanged |
| `6.9.2` | `6.9.2` | unchanged |
| `6.9.3` | `6.9.3` | unchanged |
| `6.10.1` | `6.10.1` | unchanged |
| `6.10.2` | `6.10.2` | unchanged |
| `6.10.3` | `6.10.3` | unchanged |
| `7.1.1` | `7.1.1` | unchanged |
| `7.1.2` | `7.1.2` | unchanged |
| `7.1.3` | `7.1.3` | unchanged |
| `7.2.1` | `7.2.1` | unchanged |
| `7.2.2` | `7.2.2` | unchanged |
| `7.2.3` | `7.2.3` | unchanged |
| `7.3.1` | `7.3.1` | unchanged |
| `7.3.2` | `7.3.2` | unchanged |
| `7.3.3` | `7.3.3` | unchanged |
| `7.4.1` | `7.4.1` | unchanged |
| `7.4.2` | `7.4.2` | unchanged |
| `7.4.3` | `7.4.2` | absorbed by merge |
| `7.5.1` | `7.5.1` | unchanged |
| `7.5.2` | `7.5.2` | unchanged |
| `7.5.3` | `7.5.3` | unchanged |
| `7.6.1` | `7.6.1` | unchanged |
| `7.6.2` | `7.6.2` | unchanged |
| `7.6.3` | `7.6.3` | unchanged |
| `7.7.1` | `7.7.1` | unchanged |
| `7.7.2` | `7.7.2` | unchanged |
| `7.7.3` | `7.7.3` | unchanged |
| `8.1.1` | `8.1.1` | unchanged |
| `8.1.2` | `8.1.2` | unchanged |
| `8.1.3` | `8.1.3` | unchanged |
| `8.2.1` | `8.2.1` | unchanged |
| `8.2.2` | `8.2.2` | unchanged |
| `8.2.3` | `8.2.3` | unchanged |
| `8.3.1` | `8.3.1` | unchanged |
| `8.3.2` | `8.3.2` | unchanged |
| `8.3.3` | `8.3.3` | unchanged |
| `8.4.1` | `8.4.1` | unchanged |
| `8.4.2` | `8.4.2` | unchanged |
| `8.4.3` | `8.4.3` | unchanged |
| `8.5.1` | `8.5.1` | unchanged |
| `8.5.2` | `8.5.2` | unchanged |
| `8.5.3` | `8.5.1` | absorbed by merge |
| `8.6.1` | `8.6.1` | unchanged |
| `8.6.2` | `8.6.2` | unchanged |
| `8.6.3` | `8.6.3` | unchanged |
| `8.7.1` | `8.7.1` | unchanged |
| `8.7.2` | `8.7.2` | unchanged |
| `8.7.3` | `8.7.3` | unchanged |
| `8.8.1` | `8.8.1` | unchanged |
| `8.8.2` | `8.8.2` | unchanged |
| `8.8.3` | `8.8.3` | unchanged |
| `9.1.1` | `9.1.1` | unchanged |
| `9.1.2` | `9.1.2` | unchanged |
| `9.1.3` | `9.1.3` | unchanged |
| `9.2.1` | `9.2.1` | unchanged |
| `9.2.2` | `9.2.2` | unchanged |
| `9.2.3` | `9.2.3` | unchanged |
| `9.3.1` | `9.3.1` | unchanged |
| `9.3.2` | `9.3.2` | unchanged |
| `9.3.3` | `9.3.3` | unchanged |
| `9.4.1` | `9.4.1` | unchanged |
| `9.4.2` | `9.4.2` | unchanged |
| `9.4.3` | `9.4.3` | unchanged |
| `9.5.1` | `9.5.1` | unchanged |
| `9.5.2` | `9.5.2` | unchanged |
| `9.5.3` | `9.5.3` | unchanged |
| `9.6.1` | `9.6.1` | unchanged |
| `9.6.2` | `9.6.2` | unchanged |
| `9.6.3` | `9.6.3` | unchanged |
| `9.7.1` | `9.7.1` | unchanged |
| `9.7.2` | `9.7.2` | unchanged |
| `9.7.3` | `9.7.3` | unchanged |
| `9.8.1` | `9.8.1` | unchanged |
| `9.8.2` | `9.8.2` | unchanged |
| `9.8.3` | `9.8.3` | unchanged |
| `9.9.1` | `9.9.1` | unchanged |
| `9.9.2` | `9.9.2` | unchanged |
| `9.9.3` | `9.9.3` | unchanged |
| `9.10.1` | `9.10.1` | unchanged |
| `9.10.2` | `9.10.2` | unchanged |
| `9.10.3` | `9.10.3` | unchanged |
| `10.1.1` | `10.1.1` | unchanged |
| `10.1.2` | `10.1.2` | unchanged |
| `10.1.3` | `10.1.3` | unchanged |
| `10.2.1` | `10.2.1` | unchanged |
| `10.2.2` | `10.2.2` | unchanged |
| `10.2.3` | `10.2.3` | unchanged |
| `10.3.1` | `10.3.1` | unchanged |
| `10.3.2` | `10.3.2` | unchanged |
| `10.3.3` | `10.3.3` | unchanged |
| `10.4.1` | `10.4.1` | unchanged |
| `10.4.2` | `10.4.2` | unchanged |
| `10.4.3` | `10.4.3` | unchanged |
| `10.5.1` | `10.5.1` | unchanged |
| `10.5.2` | `10.5.2` | unchanged |
| `10.5.3` | `10.5.3` | unchanged |
| `11.1.1` | `11.1.1` | unchanged |
| `11.1.2` | `11.1.1` | absorbed by merge |
| `11.2.1` | `11.2.1` | unchanged |
| `11.2.2` | `11.2.2` | unchanged |
| `11.3.1` | `11.3.1` | unchanged |
| `11.3.2` | `11.3.2` | unchanged |
| `11.4.1` | `11.4.1` | unchanged |
| `11.4.2` | `11.4.2` | unchanged |
| `11.5.1` | `11.5.1` | unchanged |
| `11.5.2` | `11.5.2` | unchanged |
| `11.6.1` | `11.6.1` | unchanged |
| `11.6.2` | `11.6.2` | unchanged |
| `11.7.1` | `11.7.1` | unchanged |
| `11.7.2` | `11.7.2` | unchanged |
| `11.8.1` | `11.8.1` | unchanged |
| `11.8.2` | `11.8.2` | unchanged |
| `11.9.1` | `11.9.1` | unchanged |
| `11.9.2` | `11.9.2` | unchanged |
| `11.10.1` | `11.10.1` | unchanged |
| `11.10.2` | `11.10.2` | unchanged |
| `11.11.1` | `11.11.1` | unchanged |
| `11.11.2` | `11.11.2` | unchanged |
| `11.12.1` | `11.12.1` | unchanged |
| `11.12.2` | `11.12.2` | unchanged |
| `11.13.1` | `11.13.1` | unchanged |
| `11.13.2` | `11.13.2` | unchanged |
| `11.14.1` | `11.14.1` | unchanged |
| `11.14.2` | `11.14.2` | unchanged |
| `11.15.1` | `11.15.1` | unchanged |
| `11.15.2` | `11.15.2` | unchanged |
| `11.16.1` | `11.16.1` | unchanged |
| `11.16.2` | `11.16.2` | unchanged |
| `11.17.1` | `11.17.1` | unchanged |
| `11.17.2` | `11.17.2` | unchanged |
| `11.18.1` | `11.18.1` | unchanged |
| `11.18.2` | `11.18.2` | unchanged |
| — | `1.7.1` | newly added |
| — | `1.7.2` | newly added |
| — | `1.7.3` | newly added |
| — | `1.7.4` | newly added |
| — | `1.7.5` | newly added |
| — | `1.7.6` | newly added |
| — | `6.11.1` | newly added |
| — | `6.11.2` | newly added |
| — | `6.11.3` | newly added |
| — | `6.11.4` | newly added |
| — | `6.12.1` | newly added |
| — | `6.12.2` | newly added |
| — | `6.12.3` | newly added |
| — | `8.9.1` | newly added |
| — | `8.9.2` | newly added |
| — | `8.9.3` | newly added |
| — | `10.6.1` | newly added |
| — | `10.6.2` | newly added |
| — | `10.6.3` | newly added |
| — | `10.6.4` | newly added |

---

## Section U — Integration and migration plan

Do not execute until approval.

STAGE 1: Integrate approved remaining `1.6.3` Classes subtopics as incomplete official rows.
STAGE 2: Use existing activity evidence for targeted gap assessments.
STAGE 3: Complete remaining Classes requirements with checkpoints.
STAGE 4: Assess parent leaf `1.6.3`.
STAGE 5: Continue to `1.6.4` Inheritance.
STAGE 6: Integrate approved future incomplete leaves.
STAGE 7: Integrate approved TypeScript, networking, security, Kubernetes, and enterprise-integration coverage.
STAGE 8: Regenerate Copilot contexts and GitHub Pages.

Reference syllabus for completed leaves should **not** be inserted as incomplete Master Index children. The current parser treats any nested ID as an official subtopic. If reference rows were added as `[ ]`, parent-completion and next-lesson logic could contradict a completed parent. Future integration needs either documentation-only reference maps, or a parser distinction for non-progress reference rows. This task does not change the parser.

---

## Section V — Backward-compatibility risks

- Current parser cannot represent REFERENCE SYLLABUS rows separately from official incomplete subtopics.
- `next_incomplete_subtopic` uses numeric ID order. Recovered `1.6.3.1`–`1.6.3.5` would jump backward.
- Tests currently assert that `1.6.3.7` is absent from the live Master Index.
- Proposed new leaves `1.7`, `6.11`, `6.12`, `8.9`, and `10.6` need Master Index rows before they can become official.
- Checkpoint schemas do not need new fields.
- Retention remains leaf-only.

---

## Section W — Decisions requiring approval

1. Approve, edit, or reject this Option C syllabus.
2. Keep `1.6.3.1`–`1.6.3.5` reserved.
3. Keep new Classes lessons at `1.6.3.7`–`1.6.3.11`.
4. Keep completed-leaf coverage as reference syllabus only.
5. Approve evidence-based fast-tracking without automatic numbered completion.
6. Approve or defer proposed leaves `1.7`, `6.11`, `6.12`, `8.9`, and `10.6`.
7. Approve the staged integration plan.
8. Authorise Master Index edits only after that approval.
9. Final-approval decisions from this technical correction pass are listed in Section AI.

---

## Section X — Validation results

- Existing Master Index leaves preserved: yes, 114
- Historical IDs unchanged: yes, 1.6.3.1–1.6.3.6 reserved or verified
- Duplicate lesson IDs: none
- Valid parents: yes
- Required graph acyclic among lesson IDs only: previously reported yes
- Parent-aware REQUIRED graph: see Section AB. The earlier lesson-only check missed parent-leaf completion cycles.
- Completed leaves remain completed: yes, proposal does not edit Master Index
- Reference items under completed leaves: 25
- New proposed official subtopics: 305
- Every lesson has objective and criteria: yes
- TypeScript coverage: proposed leaf 1.7 with 1.7.1–1.7.6
- Networking coverage: proposed leaf 6.11 with 6.11.1–6.11.4
- Security coverage: integrated plus proposed leaf 10.6
- Kubernetes recommendations: proposed leaf 8.9, application-focused
- Enterprise integration: strengthened and proposed leaf 6.12
- Option B v2: unchanged; no importer edits
- Authoritative progress: not modified by this revision

---

## Section Y — Dependency semantics

This proposal uses three prerequisite classes. Only REQUIRED relationships block progression.

| Class | Meaning | Blocks next-lesson selection? | Blocks parent completion? |
| --- | --- | --- | --- |
| REQUIRED | The referenced unit must already be complete | Yes | Yes, if the parent cannot finish until the child can start |
| RECOMMENDED | Useful background; teaching may continue without it | No | No |
| PREVIEW / CROSS-REFERENCE | Later or related material named for orientation | No | No |

A REQUIRED dependency is one of:

1. **Subtopic-to-subtopic.** Example: `1.6.3.8` requires `1.6.3.7`. Only that earlier lesson must be complete.
2. **Subtopic-to-parent-leaf.** Example: `3.3.1` requires `3.2`. The parent leaf `3.2` must be complete.
3. **Parent-leaf completion.** A parent leaf is complete only when every applicable official subtopic is complete and the parent assessment evidence exists.

These meanings are not interchangeable. Requiring `3.2` is stronger than requiring `3.2.1`. Requiring `3.2.1` does not complete `3.2`.

Completed Master Index leaves `1.1`–`1.6.2` are already complete. Their 25 reference-syllabus items are documentation only. They are not official incomplete children and they are not new completion requirements.

Unresolved historical IDs `1.6.3.1`–`1.6.3.5` are not valid REQUIRED targets.

The current production parser does not store prerequisite edges. `next_incomplete_subtopic` uses numeric ID order under the current parent. Integration-time validation should adopt the two-level REQUIRED model in Section AB before any official prerequisite field is added.

---

## Section Z — Parent-leaf versus subtopic prerequisites

Intended meaning of each parent-leaf REQUIRED reference in this proposal:

- If the referenced ID is a Master Index leaf, the learner must complete that leaf, including its official subtopics and parent assessment.
- If the referenced ID is a numbered subtopic, the learner must complete only that lesson.
- If the referenced leaf is already complete, the requirement is already satisfied. Reference-syllabus rows under that leaf do not reopen it.

Ambiguity found in the pre-correction proposal:

- Several lessons named a later parent leaf as REQUIRED while a child of that later leaf named the earlier parent as REQUIRED. Under parent-completion semantics those pairs are circular.
- `1.5.2.3` requires completed leaf `1.5.3`. That is satisfiable and does not reopen `1.5.3`.
- `4.4.1` and `5.4.1` require incomplete leaf `1.6.3`. That is a sequential later-phase requirement, not a cycle. It becomes satisfiable after Classes is completed. It does not change the current learning position.
- `1.6.4.1` requires `1.6.3`. Same sequential meaning.
- Phase 11 may be studied alongside earlier phases. Later-phase REQUIRED references from `11.6.2`, `11.18.1`, and `11.18.2` would have blocked that alongside study, so they are now RECOMMENDED.

No remaining REQUIRED parent-leaf reference is treated as “any child of that leaf”.

---

## Section AA — Corrected prerequisite relationships

No lesson IDs changed. The old-to-new mapping in Section T remains valid.

### Known cases A–F

| Case | Before | Classification | Cycle? | After |
| --- | --- | --- | --- | --- |
| A | `3.2.2` REQUIRED `3.13`; `3.13.1` REQUIRED `3.2` | Both REQUIRED parent-leaf | Yes, once `3.2` completion includes `3.2.2` and `3.13` completion includes `3.13.1` | `3.2.2` REQUIRED `3.2.1`; PREVIEW `3.13`. `3.13.1` still REQUIRED `3.2` |
| B | `5.7.3` REQUIRED `5.8`; `5.8.1` REQUIRED `5.7` | Both REQUIRED parent-leaf | Yes | `5.7.3` REQUIRED `5.7.2`; PREVIEW `5.8`. `5.8.1` still REQUIRED `5.7` |
| C | `5.9.3` REQUIRED `8.1`; `8.1.1` REQUIRED `5.9` | Both REQUIRED parent-leaf | Yes | `5.9.3` REQUIRED `5.9.2`; PREVIEW `8.1`. `8.1.1` still REQUIRED `5.9` |
| D | `10.4.1` REQUIRED `5.9.2`; `5.9.2` REQUIRED `10.4` | Subtopic plus parent-leaf REQUIRED | Yes | `5.9.2` REQUIRED `5.9.1`; PREVIEW `10.4`. `10.4.1` still REQUIRED `5.9.2` |
| E | `8.7.1` REQUIRED `9.5`; `9.5.2` REQUIRED `8.7` | Both REQUIRED parent-leaf | Yes | `8.7.1` REQUIRED `3.1`; PREVIEW `9.5`. `9.5.2` still REQUIRED `8.7` |
| F | `11.10.2` REQUIRED `11.13`; `11.13.1` REQUIRED `11.10` | Both REQUIRED parent-leaf | Yes | `11.10.2` REQUIRED `11.10.1`; PREVIEW `11.13`. `11.13.1` still REQUIRED `11.10` |

The later or forward side was reclassified. The earlier foundational side stayed REQUIRED. The later concept remains available as preview or recommended background.

### Additional parent-aware cycles found by the full audit

| Before | Cycle | After |
| --- | --- | --- |
| `3.9.3` REQUIRED `3.14`; `3.14.1` REQUIRED `3.9` | Parent/subtopic cycle | `3.9.3` REQUIRED `3.9.2`; PREVIEW `3.14` |
| `4.9.3` REQUIRED `4.11`; `4.11.1` REQUIRED `4.9` | Parent/subtopic cycle | `4.9.3` REQUIRED `4.9.2`; PREVIEW `4.11` |
| `5.1.2` REQUIRED `5.5.1`; `5.5.1` REQUIRED `5.1` | Subtopic-to-later-subtopic plus parent completion | `5.1.2` REQUIRED `5.1.1`; RECOMMENDED `5.5.1` |
| `4.7.3` REQUIRED `10.2`; `10.2.1` REQUIRED `5.7`; `5.7.3` REQUIRED `5.8`; `5.8.2` REQUIRED `4.7` | Indirect cycle through later testing leaf | `4.7.3` REQUIRED `4.7.2`; RECOMMENDED `10.2` |

### Forward REQUIRED references that were not strict blockers

| Lesson | Before | After | Reason |
| --- | --- | --- | --- |
| `3.13.2` | REQUIRED `6.2` | RECOMMENDED `6.2` | Layered validation can be taught before the REST leaf |
| `4.11.2` | REQUIRED `6.3` | RECOMMENDED `6.3` | PHP session safety can be taught before the Authentication leaf |
| `5.8.1` | REQUIRED `6.2` | RECOMMENDED `6.2` | FastAPI can be learned before the REST APIs leaf |
| `9.8.3` | REQUIRED `10.3` | RECOMMENDED `10.3` | An eval gate can be specified before the CI/CD leaf |
| `1.7.6` | REQUIRED `6.2` | RECOMMENDED and PREVIEW `6.2` | TypeScript runtime validation can be taught before REST APIs |
| `6.11.3` | REQUIRED `6.1` | RECOMMENDED and PREVIEW `6.1` | Networking is proposed before or alongside HTTP |
| `11.6.2` | REQUIRED `9.3` | RECOMMENDED `9.3` | Phase 11 may be studied alongside earlier phases |
| `11.18.1` | REQUIRED `9.3`, `9.8` | RECOMMENDED `9.3`, `9.8` | Same alongside-study rule |
| `11.18.2` | REQUIRED `9.8` | RECOMMENDED `9.8` | Same alongside-study rule |

Kept REQUIRED because they are earlier, satisfiable, and educationally necessary:

- `3.13.1` requires `3.2` and `3.12`
- `5.8.1` requires `5.5` and `5.7`
- `5.8.3` requires `5.7.3`
- `8.1.1` requires `5.9`
- `9.5.2` requires `8.7`
- `10.4.1` requires `5.9.2`
- `11.13.1` requires `11.10`
- `4.4.1` and `5.4.1` require `1.6.3`
- `11.17.2` requires earlier leaf `6.4`

---

## Section AB — Full dependency audit results

Validation model used for this proposal, not yet implemented in production:

1. Nodes are official lessons, existing Master Index leaves, and the five proposed leaves.
2. A REQUIRED subtopic edge means that subtopic must be complete.
3. A REQUIRED parent-leaf edge means that parent leaf must be complete.
4. An incomplete or proposed parent is complete only after its official proposed or verified subtopics are complete.
5. Already completed leaves `1.1`–`1.6.2` are complete with no new child requirements.
6. Reference-syllabus items are excluded from the official graph.
7. RECOMMENDED and PREVIEW edges are ignored for cycle and blocking checks.
8. The validator reports direct cycles, indirect cycles, parent/subtopic cycles, self-dependencies, missing references, unresolved historical targets, and remaining forward REQUIRED parent-leaf references.

Pre-correction parent-aware result: 16 cycle paths, including cases A–F and the additional cycles in Section AA. Missing references: none. Unresolved historical REQUIRED targets: none. Self-dependencies: none.

Post-correction parent-aware result from the temporary non-production validator:

- lessons parsed: 331
- official or verified lessons: 306, of which 305 are NEW PROPOSED and 1 is verified `1.6.3.6`
- reference-syllabus items: 25
- missing REQUIRED references: none
- unresolved historical REQUIRED targets: none
- self-dependencies: none
- unknown parents: none
- ID conflicts with existing Master Index leaves: none
- REQUIRED cycles, including parent/subtopic cycles: 0
- remaining forward REQUIRED references to a later incomplete leaf: 0

Production `scripts/curriculum_hierarchy.py` still has no prerequisite graph. Integration should add a two-level REQUIRED validator rather than treating every nested ID as an unordered official child.

Difference from the current repository model:

- Current code selects the next incomplete official subtopic by numeric ID under the current parent.
- Current code treats any nested Master Index ID as an official subtopic.
- Current code does not evaluate REQUIRED, RECOMMENDED, or PREVIEW edges.
- Recommended integration-time implementation: keep numeric next-lesson selection for approved official rows, and add a separate REQUIRED-graph check that understands parent-leaf completion.

---

## Section AC — Reference-syllabus compatibility

The 25 reference-syllabus items sit under already completed leaves `1.1`–`1.6.2`. They describe intended coverage. They do not reopen those leaves.

Current parser risk: `is_subtopic_id` treats any nested ID whose parent is in the catalog as an official subtopic. If those 25 items were inserted as Master Index `[ ]` rows:

- completed parents could look incomplete
- `next_incomplete_subtopic` could select a reference item
- parent-completion checks could demand new lessons under a completed leaf
- retention and Copilot context could treat completed leaves as unfinished

Safe rule until the parser can distinguish reference rows:

- Keep the 25 items out of `Curriculum-Master-Index.md`
- Keep them out of official next-lesson selection
- Keep them out of primary retention assessments
- Keep them out of completion checkpoints
- Do not rewrite historical activity evidence from them
- Do not change parent completion because they exist

---

## Section AD — Recommended reference-only representation

OPTION A: keep reference-syllabus content outside the machine-readable official subtopic hierarchy.
OPTION B: add explicit reference-only metadata in a future backward-compatible parser extension.
OPTION C: maintain reference coverage in a separate document.

Recommended default for the current architecture: **OPTION A**, with the reference text remaining in this proposal or a later approved documentation section. OPTION C is an acceptable later packaging of the same rule. OPTION B is the only path that would let reference rows live in the Master Index, and it must not be attempted until parser, next-lesson, parent-completion, retention, and Copilot generation all ignore `reference_only` rows.

Required future tests before any OPTION B work: Tests 8, 9, and 10 in Section AF.

This task does not change the parser.

---

## Section AE — Option B v2 compatibility

Checkpoint schemas stay unchanged. This proposal does not create or import checkpoints.

| Concern | Finding |
| --- | --- |
| COMPLETION checkpoints | Proposed lessons stay NOT STARTED until a valid COMPLETION checkpoint is imported for an approved official ID |
| REVIEW checkpoints | Parent-level retention remains leaf-only; proposed subtopics are not added to primary retention arrays |
| PAUSE / END_OF_SESSION | Existing pause fields remain valid; pause still records the current official lesson, currently `1.6.3.6` |
| `lesson_progress` | Still stores exact official position; next lesson remains `null` / `not_determined` until approval and a determined official next row |
| `activity_completion` | Unnumbered activities stay in activity history and do not complete numbered lessons |
| Parent-level retention | Master Index leaves remain the retention units |
| Spaced repetition | Tracker rows remain the 10 completed leaves until new leaves are completed |
| Automatic lesson progression | After integration, progression may use approved official rows only |
| Generated Copilot contexts | Must continue to reflect authoritative Master Index, lesson, pause, activity, and retention state |

Confirmed:

1. Proposed lessons do not create false completion.
2. Existing activity evidence remains unchanged by this proposal.
3. Historical numbered IDs remain stable.
4. Reference-only items cannot become official lessons under the recommended representation.
5. Next-lesson selection must use approved official rows only.
6. Existing pause/resume behaviour remains valid.

`1.6.3.7`–`1.6.3.11` stay NOT STARTED. Evidence may shorten teaching. It does not complete those lessons.

---

## Section AF — Regression-test specifications

Do not add these tests until integration is approved. Each test is implementation-ready.

**TEST 1 — Direct subtopic cycle.** Fixture: official `9.1.1` REQUIRED `9.1.2` and `9.1.2` REQUIRED `9.1.1`. Expect validator failure naming both IDs. Do not write this fixture into the live Master Index.

**TEST 2 — Indirect subtopic cycle.** Fixture: `3.2.1` REQUIRED `3.2.2`, `3.2.2` REQUIRED `3.2.3`, `3.2.3` REQUIRED `3.2.1`. Expect failure with the three-node path.

**TEST 3 — Parent/child cycle.** Fixture: `3.2.2` REQUIRED parent `3.13`, and `3.13.1` REQUIRED parent `3.2`. Model parent completion as requiring official children. Expect failure. The corrected proposal must pass this test.

**TEST 4 — Missing REQUIRED reference.** Fixture: official lesson REQUIRED `3.99.1`. Expect rejection. Missing IDs must not be ignored.

**TEST 5 — Unresolved historical ID.** Fixture: official lesson REQUIRED `1.6.3.1` or `1.6.3.5`. Expect rejection. Reserved IDs are not completable prerequisites.

**TEST 6 — RECOMMENDED forward reference.** Fixture: earlier lesson RECOMMENDED later leaf `6.2`. Expect the graph to remain valid and next-lesson selection to ignore the recommended edge.

**TEST 7 — PREVIEW without blocking.** Fixture: `5.7.3` PREVIEW `5.8`. Expect `5.7.3` to remain startable after `5.7.2` even if `5.8` is incomplete.

**TEST 8 — Completed leaves stay completed.** Fixture: completed leaf `1.5.2` plus documentation-only reference items. Expect parent status `[x]`, progress count unchanged, and no parent-completion error.

**TEST 9 — Reference items excluded from next lesson.** Fixture: completed `1.5.2` with reference children present only as documentation. Expect `next_incomplete_subtopic("1.5.2")` to return none, and current next official lesson selection to ignore those items.

**TEST 10 — Reference items excluded from retention.** Fixture: assess payload using a reference-syllabus ID under a completed leaf. Expect rejection. Primary retention `topic_id` values remain completed Master Index leaves only.

**TEST 11 — Preserve `1.6.3.6`.** Live or fixture state must keep `last_lesson_id` `1.6.3.6`, title `Class Inheritance Using extends`, status completed.

**TEST 12 — Preserve unresolved IDs.** `1.6.3.1`–`1.6.3.5` remain reserved. They must not appear as official Master Index rows or as new lesson titles.

**TEST 13 — Proposed Classes lessons stay NOT STARTED.** After any approved insertion of `1.6.3.7`–`1.6.3.11`, those rows remain `[ ]` until valid COMPLETION checkpoints are imported.

**TEST 14 — Unnumbered evidence does not complete numbered lessons.** Activity history for Static Methods, Practical Challenge, and Getters/Setters must not tick `1.6.3.7`–`1.6.3.11`.

**TEST 15 — New leaves do not collide.** Proposed IDs `1.7`, `6.11`, `6.12`, `8.9`, and `10.6` must be absent from the current Master Index and must not reuse an existing leaf or subtopic ID.

**TEST 16 — Pause/resume with official subtopics.** A PAUSE checkpoint on an official numbered lesson must restore that lesson. Introducing later official siblings must not clear pause state or invent a next lesson.

**TEST 17 — Copilot contexts stay authoritative.** `generate_copilot_context.py --check` must pass. Generated contexts must show current module `1.6.3`, last lesson `1.6.3.6`, and must not list proposal-only lessons as official until integration.

**TEST 18 — Retention history unchanged.** `CURRICULUM_RETENTION.md` scores and `CURRICULUM_REVIEW_LOG.md` historical sections must remain byte-identical unless a real assessment is imported.

---

## Section AG — Remaining technical risks

- Production code still cannot store or enforce REQUIRED / RECOMMENDED / PREVIEW edges.
- Production parser still cannot represent reference-syllabus rows.
- `next_incomplete_subtopic` still uses numeric order, so recovered unresolved IDs would jump backward if they were ever inserted.
- Tests currently assert that `1.6.3.7` is absent from the live Master Index.
- Proposed leaves need Master Index rows before they can become official.
- Parent-leaf REQUIRED semantics must be implemented explicitly at integration time.
- Phase 11 alongside study still depends on later integration not converting recommended AI/API background back into blockers.
- This proposal remains untracked planning text until Shemaiah approves it.

No remaining REQUIRED cycle is accepted as unresolved.

---

## Section AH — Integration readiness

This document can be READY FOR FINAL APPROVAL only as a planning proposal.

READY FOR FINAL APPROVAL does not authorise integration.

Do not edit `Curriculum-Master-Index.md` from this pass.
Do not insert proposed subtopics.
Do not change learning progress.
Do not import checkpoints.
Wait for explicit approval before any authoritative curriculum integration.

Recommended next step after approval: implement the staged plan in Section U, starting with remaining Classes official rows, and add the Section AF tests before any reference-syllabus parser work.

---

## Section AI — Decisions requiring final approval

1. Approve, edit, or reject the corrected Option C syllabus.
2. Approve the parent-leaf versus subtopic REQUIRED semantics in Sections Y and Z.
3. Approve the prerequisite reclassifications in Section AA.
4. Keep `1.6.3.1`–`1.6.3.5` reserved and keep `1.6.3.7`–`1.6.3.11` as the proposed remaining Classes sequence.
5. Keep completed-leaf coverage as documentation-only reference syllabus, using OPTION A until a parser extension exists.
6. Approve evidence-based fast-tracking without automatic numbered completion.
7. Approve or defer proposed leaves `1.7`, `6.11`, `6.12`, `8.9`, and `10.6`.
8. Approve the Section AF regression tests as integration gates.
9. Authorise Master Index edits only after that approval.

