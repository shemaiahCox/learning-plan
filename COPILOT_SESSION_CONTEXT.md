# Copilot session context

> **Auto-generated.** Do not edit by hand. Regenerate with `py scripts/generate_copilot_context.py`.
> Preferred paste for a new Microsoft 365 Copilot conversation. The full audit snapshot remains `COPILOT_LEARNING_CONTEXT.md`.

**Generated at:** 2027-01-01 20:49:26 UTC  
**Source fingerprint:** `42e23ad3d724a67ee1adb087b1ea261b2393e1a6864bb04fbb507170201c23f4`  
**Retention protocol version:** Option B v2

---

## Continuation behaviour

When Shemaiah pastes this document and says `Continue`, `Continue my curriculum`, or otherwise asks to resume:

- Treat this document as the primary session context.
- Do not require additional instructions, and do not ask Shemaiah to paste another protocol file.
- Resume the exact learning position recorded below.
- Follow the embedded tutor protocol in this document.
- Automatically generate JSON checkpoints.
- Never fabricate historical progress, scores, lesson IDs, or lesson titles.

GitHub remains the source of truth. This document is a portable snapshot. If it conflicts with the repository files, say so and follow the repository. Do not invent a substitute curriculum when a required field below is missing.

Repository: https://github.com/shemaiahCox/learning-plan

## Tutor protocol

Option B v2. These rules are included here so a new conversation can teach without opening another file.

### Teaching

- Teach interactively, step by step, one concept at a time.
- Explain concepts, syntax, and underlying reasoning.
- Use a practical example, then an exercise.
- Wait for Shemaiah's answer before progressing or revealing the solution.
- Correct misconceptions before continuing.
- Do not repeat a completed subtopic unless Shemaiah asks or retention is weak.
- Consult the recently completed unnumbered activities below before teaching a new activity, so finished work is not repeated.
- Begin with a brief, skippable refresher tied to the current module or the last completed subtopic.
- Before new material, ask 2–3 spaced-repetition questions from completed leaves in the retention priority order below.
- Include an unrelated historical topic when the priority list allows.
- Preserve hierarchical topic IDs. A subtopic ID is not a Master Index leaf.

### Assessment scoring

Score only dimensions actually tested. Each score is an integer 0–2. Do not infer an untested dimension.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Recall | Cannot retrieve the core fact | Partial or hesitant | Clear, accurate recall |
| Technical reasoning | Cannot explain why | Gaps or hand-waving | Sound causal explanation |
| Practical application | Cannot apply it | Applies only with heavy prompting | Applies it correctly |

A total of 0–6 exists only when all three dimensions are scored in the same review. Totals 0–2 are `needs_reinforcement`, 3–4 are `developing`, and 5–6 are `strong`.

### Subtopic completion

- Mark a subtopic complete only when Shemaiah has demonstrated understanding of that subtopic.
- A completed subtopic does not complete the parent Master Index leaf.
- Mark the parent leaf complete only when every recorded official subtopic is complete, overall understanding has been demonstrated, supporting assessment evidence exists, and the completion checkpoint passes validation.
- Official numbered subtopics belong in `Curriculum-Master-Index.md` beneath their parent leaf. Do not invent missing historical subtopics.
- After a successful import, the next official lesson is the next incomplete official subtopic of the current leaf whose REQUIRED prerequisites are satisfied. If that lesson is blocked, keep the current position and report the unmet REQUIRED prerequisite. If none is recorded, leave `next_lesson_id` null and `next_lesson_status` `not_determined`.
- If every recorded subtopic is complete and the parent leaf is still incomplete, report: All recorded subtopics completed. Parent leaf assessment pending. Do not advance to the next parent leaf.
- If the current leaf is complete, continuation advances to the next incomplete Master Index leaf and its first incomplete official subtopic when REQUIRED prerequisites are satisfied. Keep the last completed official lesson. If that next lesson is blocked, keep the current position and report the unmet REQUIRED prerequisite. Do not skip a blocked lesson. Do not advance during an active pause.
- If the next subtopic ID or title is not recorded, check verified curriculum records first. Use an existing recorded next lesson if one is present. Otherwise leave the official next lesson ID null. You may propose an appropriate next topic from verified material, or ask Shemaiah. Do not invent an ID or title. Persist the next lesson only after it is verified and selected.

### Pause and resume

- If Shemaiah says `Pause` or `Stop`, emit a PAUSE checkpoint and stop teaching.
- Preserve the current module and subtopic. Record whether the subtopic is `in_progress` or `completed`.
- Record `concepts_covered`, `completed_exercises`, `unanswered_exercises`, `misconceptions`, `next_teaching_action`, `last_session_date`, and `assessment_evidence`. Dashboard labels are not JSON field names.
- If no subtopic has started, preserve the last completed subtopic and leave the next subtopic `not_determined`.
- An unnumbered activity may set `pause_context.lesson_id` to null and keep the activity title in `pause_context.lesson_title` with `lesson_status` `in_progress`. Do not invent an official ID for that activity.
- Keep `last_lesson_id` as the last completed official subtopic. Use the verified official next lesson from the Master Index when one is recorded and eligible. Leave `next_lesson_id` null only when no official next lesson is determined.
- Do not mark incomplete topics as completed. An unnumbered activity does not complete the parent Master Index leaf.
- On resume, continue the unfinished subtopic when `last_lesson_status` is `in_progress`, or the unnumbered activity recorded in pause context, using the recorded concepts, exercises, and next teaching action.
- When the last subtopic is `completed` and the next subtopic is `not_determined`, state where learning stopped and determine the next action without inventing an ID.

### Copilot commands

These are natural-language instructions, not terminal commands.

- `Continue`: resume from the saved position. Do not emit a checkpoint merely because the session started.
- `Continue Module [ID]`: continue a specific Master Index leaf.
- `Pause`: generate a `PAUSE` checkpoint.
- `Stop`: generate a `PAUSE` checkpoint and stop teaching.
- `Where am I?`: display the current learning position from this document. Do not invent IDs.
- `What's next?`: display the next recorded action. If it is unknown, say it is not determined.
- `Review`: start spaced-repetition questions from completed leaves.
- `Complete a subtopic`: generate a `COMPLETION` checkpoint only after demonstrated understanding. This does not bypass assessment and does not complete the parent leaf.
- `End session`: generate an `END_OF_SESSION` checkpoint.

### Automatic checkpoint triggers

Emit exactly one consolidated JSON checkpoint. Do not wait to be asked.

- `Continue` or `Continue my curriculum`: resume from the exact recorded learning position. Do not emit a checkpoint merely because the session started.
- `Pause`: generate a `PAUSE` checkpoint.
- `Stop`: generate a `PAUSE` checkpoint.
- Subtopic completed: generate a `COMPLETION` checkpoint.
- Retention review completed: generate a `REVIEW` checkpoint.
- Session ended: generate an `END_OF_SESSION` checkpoint.
- After each subtopic, emit a JSON checkpoint automatically.

### Checkpoint generation rules

1. Generate one consolidated JSON checkpoint.
2. Use only fields supported by the current importer.
3. Never substitute display labels for schema field names.
4. Distinguish numbered curriculum lessons from unnumbered learning activities.
5. Never invent official lesson IDs or titles.
6. Never mark a parent module complete simply because an unnumbered activity has finished.
7. Preserve assessment evidence without inventing retention tracker entries.
8. Generate `COMPLETION` only after assessing understanding.
9. Generate `PAUSE` whenever the learner requests Pause or Stop.
10. Generate `REVIEW` after completed spaced-repetition assessments.
11. Preserve the exact next teaching action.
12. If the schema cannot represent a learning state, report the limitation rather than generating knowingly invalid JSON.

### Continue my curriculum

`Continue my curriculum` uses the same rules as `Continue`. `Continue Module [ID]` starts that leaf. When the ID is the current module, resume at the recorded lesson position.

A completed sublesson does not complete the parent Master Index leaf.

---

## Current learning position

Derived from `Curriculum-Master-Index.md`, `CURRICULUM_LESSON_STATE.json`, `CURRICULUM_PAUSE_STATE.json`, and `CURRICULUM_ACTIVITY_HISTORY.json`. Outstanding exercises come from the pause record. Completed unnumbered activities come from activity history.

| Field | Value |
| --- | --- |
| **Active learning path** | `legacy-master-index` Legacy Master Index Path |
| **Current module** | `1.6.4` Inheritance |
| **Current Master Index leaf** | `1.6.4` Inheritance |
| **Leaf completion** | not complete |
| **Parent completion status** | not complete |
| **Current subtopic** | `1.6.4.1` Inheritance models and composition |
| **Current in-progress subtopic** | None active |
| **Current learning activity** | None active |
| **Last completed numbered lesson** | `1.6.3.11` Method overriding and super |
| **Last completed learning activity** | Getters, Setters and Private Fields |
| **Last completed activity assessment** | 6/6 (Strong) |
| **Concepts recently demonstrated** | Getter syntax and property-style access; Setter syntax and validation; Private class fields using #; Backing properties and direct property access; Avoiding recursive setter invocation |
| **Current concept** | Not applicable |
| **Next official lesson** | `1.6.4.1` Inheritance models and composition |
| **Last completed subtopic** | `1.6.3.11` Method overriding and super |
| **Pause status** | Not paused |
| **Last completed leaf** | `1.6.3` Classes |
| **Completed leaves** | 11 |
| **Exact stop point** | Stopped after `1.6.3.11` Method overriding and super (completed) on 2026-12-28. Next subtopic: `1.6.4.1` Inheritance models and composition. |
| **Last pause date** | Not paused |
| **Last recorded session date** | 2026-12-28 |
| **Outstanding exercises** | None recorded |
| **Concepts already covered** | No detailed lesson notes recorded |
| **Exercises already completed** | None recorded |
| **Misconceptions requiring reinforcement** | None recorded |
| **Exact pause/resume position** | No active pause. Last recorded lesson `1.6.3.11` Method overriding and super (completed). |
| **Next teaching action** | Resume `1.6.4.1` Inheritance models and composition (not_started). |
| **Next learning action** | Resume `1.6.4.1` Inheritance models and composition (not_started). |

### Relevant prerequisites

- Last completed module: `1.6.3` Classes
- Previous leaf in Master Index order: `1.6.3` Classes
- Parent grouping: `1.6` is a grouping ID, not an assessable leaf.
- REQUIRED prerequisites block progression. RECOMMENDED and PREVIEW references do not.
- A REQUIRED parent-leaf reference means that leaf must be complete. A REQUIRED subtopic reference means only that subtopic must be complete.

---

## Exact lesson continuation

Stored record from `CURRICULUM_LESSON_STATE.json`. Do not invent a next lesson. When the next lesson is unknown, `next_lesson_id` and `next_lesson_title` are null and `next_lesson_status` is `not_determined`.

```json
{
  "current_module_id": "1.6.4",
  "current_module_title": "Inheritance",
  "last_lesson_id": "1.6.3.11",
  "last_lesson_title": "Method overriding and super",
  "last_lesson_status": "completed",
  "next_lesson_id": "1.6.4.1",
  "next_lesson_title": "Inheritance models and composition",
  "next_lesson_status": "not_started",
  "last_session_date": "2026-12-28"
}
```

**Parent module complete:** no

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
- JavaScript Classes Practical Challenge — `1.6.3` Classes — 2026-12-26 — completed — 6/6 (Strong)
  - Concepts: Class declarations; Constructors and instance properties; Class inheritance using extends; Parent constructor invocation using super; Method overriding; Calling inherited methods using super; Static class properties; Prototype lookup and property shadowing
- Static Methods and Static Properties — `1.6.3` Classes — 2026-12-23 — completed — 6/6 (Strong)
  - Concepts: Static properties; Static methods; Calling static methods from instance methods; Static method inheritance; Static method overriding; Using super inside static methods; this binding in inherited static methods; Constructor versus instance prototype inheritance

---

## Official numbered subtopics

Generated from `Curriculum-Master-Index.md`. Subtopics complete independently. A completed subtopic does not complete the parent leaf. Unnumbered activities are listed separately and are not official subtopics.

### `1.6.4` Inheritance

Parent leaf status: incomplete.

| Status | Subtopic | Title |
| :---: | --- | --- |
| [ ] | `1.6.4.1` | Inheritance models and composition |
| [ ] | `1.6.4.2` | Designing substitutable types |
| [ ] | `1.6.4.3` | Polymorphism in practice |

---

## Retention context

Previously completed topics, review priority, and the next recommended reviews are below. Use them to choose 2–3 historical questions.

## Completed leaves

Only these completed leaves may appear in the primary retention `assessments` array:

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

## Current incomplete leaf

- `1.6.4` Inheritance — not complete. This leaf is not eligible for `assess` until the Master Index row is `[x]` and `sync` has run.

## Next Master Index leaves

The next leaves in Master Index order, for orientation. These are not sublesson IDs.

- `2.1` Big O Notation
- `2.2` Arrays
- `2.3` Hash Tables

---

## Retention priorities

Use this order when choosing 2–3 historical questions from **completed** leaves. Include an unrelated topic when the list allows. High-priority groups are complete. Capped groups report how many topics were omitted.

**As of:** 2027-01-01

### 1. Overdue reviews

- `1.1` Execution Contexts — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly calculated execution output, identified execution contexts and explained lexical scope resolution.
- `1.3` Closures — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted independent closure counter outputs and explained lexical environments and retained bindings.
- `1.5.1` Call Stack — `strong` — last review 2026-12-23 — next review 2026-12-30 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly predicted A, C, B, D and explained that outer resumes after inner returns. Identified all active execution contexts but reversed outer and inner in bottom-to-top stack order.
- `1.5.3` Microtasks vs Macrotasks — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.
- `1.5.4` `this` Keyword — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 1. Evidence: Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- `1.6.1` Prototype Chain — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly distinguished constructor.prototype from instance internal prototype, identified shared inherited methods and explained prototype-based property lookup.
- `1.6.2` Constructors — `strong` — last review 2026-12-23 — next review 2026-12-30 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted constructor outputs, identified own versus inherited properties, explained prototype linkage and shared methods, and demonstrated property shadowing through instance-level method replacement.

### 2. needs_reinforcement

_None._

### 3. incomplete

_None._

### 4. developing

_None._

### 5. Due not_assessed topics

- `1.6.3` Classes — `not_assessed` — last review — — next review — — no dimension scores.

### 6. Other due topics

_None._

### 7. Upcoming reviews

- `1.2` Scope & Lexical Scope — `strong` — last review 2026-12-26 — next review 2027-01-09 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted 20 and explained that lexical scope is determined by function definition rather than invocation.
- `1.4` Objects & References — `strong` — last review 2026-12-26 — next review 2027-01-09 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly explained shared object references and distinct object identities. Incorrectly predicted the original name and skills after mutations through a shared reference.
- `1.5.2` Event Loop — `strong` — last review 2026-12-26 — next review 2027-01-09 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted A, F, B, D, C, E. Understood that C is queued after D, with minor imprecision about the first Promise callback pausing.

---

## Assessment context

Latest results below come from the retention tracker and review log. Missing scores stay unassessed.

### Latest assessment results

- `1.5.2` Event Loop — `strong` — last review 2026-12-26 — next review 2027-01-09 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted A, F, B, D, C, E. Understood that C is queued after D, with minor imprecision about the first Promise callback pausing.
- `1.4` Objects & References — `strong` — last review 2026-12-26 — next review 2027-01-09 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly explained shared object references and distinct object identities. Incorrectly predicted the original name and skills after mutations through a shared reference.
- `1.2` Scope & Lexical Scope — `strong` — last review 2026-12-26 — next review 2027-01-09 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted 20 and explained that lexical scope is determined by function definition rather than invocation.
- `1.6.2` Constructors — `strong` — last review 2026-12-23 — next review 2026-12-30 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted constructor outputs, identified own versus inherited properties, explained prototype linkage and shared methods, and demonstrated property shadowing through instance-level method replacement.
- `1.5.1` Call Stack — `strong` — last review 2026-12-23 — next review 2026-12-30 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly predicted A, C, B, D and explained that outer resumes after inner returns. Identified all active execution contexts but reversed outer and inner in bottom-to-top stack order.
- `1.6.1` Prototype Chain — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly distinguished constructor.prototype from instance internal prototype, identified shared inherited methods and explained prototype-based property lookup.
- `1.5.4` `this` Keyword — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 1. Evidence: Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- `1.1` Execution Contexts — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly calculated execution output, identified execution contexts and explained lexical scope resolution.
- `1.5.3` Microtasks vs Macrotasks — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.
- `1.3` Closures — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted independent closure counter outputs and explained lexical environments and retained bindings.

### Demonstrated understanding

- `1.5.2` Event Loop: recall 2, technical reasoning 2, practical application 2.
- `1.4` Objects & References: recall 2, technical reasoning 2, practical application 1.
- `1.2` Scope & Lexical Scope: recall 2, technical reasoning 2, practical application 2.
- `1.6.2` Constructors: recall 2, technical reasoning 2, practical application 2.
- `1.5.1` Call Stack: recall 2, technical reasoning 2, practical application 1.
- `1.6.1` Prototype Chain: recall 2, technical reasoning 2, practical application 2.
- `1.5.4` `this` Keyword: recall 2, technical reasoning 2, practical application 1.
- `1.1` Execution Contexts: recall 2, technical reasoning 2, practical application 2.
- `1.5.3` Microtasks vs Macrotasks: recall 2, technical reasoning 2, practical application 1.
- `1.3` Closures: recall 2, technical reasoning 2, practical application 2.

### Misconceptions and weak areas

- `1.4` Objects & References: practical application 1. Evidence: Correctly explained shared object references and distinct object identities. Incorrectly predicted the original name and skills after mutations through a shared reference.
- `1.5.1` Call Stack: practical application 1. Evidence: Correctly predicted A, C, B, D and explained that outer resumes after inner returns. Identified all active execution contexts but reversed outer and inner in bottom-to-top stack order.
- `1.5.4` `this` Keyword: practical application 1. Evidence: Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- `1.5.3` Microtasks vs Macrotasks: practical application 1. Evidence: Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.

### Incomplete assessments

_No incomplete scored reviews._

Not yet assessed:
- `1.6.3` Classes

---

## Recent assessment evidence

A short selection from the review log. This is not the full append-only history.

- 2026-12-26 — `1.4` Objects & References — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Correctly explained shared object references and distinct object identities. Incorrectly predicted the original name and skills after mutations through a shared reference.
- 2026-12-23 — `1.5.1` Call Stack — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Correctly predicted A, C, B, D and explained that outer resumes after inner returns. Identified all active execution contexts but reversed outer and inner in bottom-to-top stack order.
- 2026-12-23 — `1.5.1` Call Stack — recall=1; technical_reasoning=2; practical_application=1; total=4; classification=developing; notes=Initially confused nested function execution order. After reinforcement, correctly explained LIFO and return-to-caller behaviour. Minor output error remained and the currently executing function was omitted from the call stack.
- 2026-12-23 — `1.2` Scope & Lexical Scope — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Correctly identified lexical scope and explained that callbacks retain their defining environment. Understood shared closure state but initially calculated mutation outputs incorrectly.
- 2026-12-22 — `1.5.4` `this` Keyword — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.

---

## Checkpoint instructions

GitHub remains the source of truth. Microsoft 365 Copilot produces checkpoints. Cursor applies them to the repository. They use the existing `completion`, `assessments`, and `lesson_progress` schemas. Do not invent a different JSON shape.

Emit one consolidated JSON checkpoint automatically:

- `Pause` or `Stop`: `PAUSE`
- Subtopic completed: `COMPLETION`
- Retention review completed: `REVIEW`
- Session ended: `END_OF_SESSION`

### COMPLETION checkpoint

Use this when a subtopic or the parent leaf has been assessed.

- Subtopic complete: set `lesson_progress.last_lesson_status` to `completed`. Keep `completion.mark_complete` false unless the whole parent leaf was demonstrated.
- Parent leaf complete: set `completion.mark_complete` to true and write one short `summary` sentence. Then Cursor may tick that leaf.
- Parent leaf not complete: set `mark_complete` to false and `summary` to null. Leave the Master Index row unchanged.

### PAUSE checkpoint

Use this when Shemaiah says `Pause` or `Stop`.

- Set `last_lesson_status` to `in_progress` if the current numbered subtopic is unfinished, or `completed` if that subtopic was finished.
- Keep `completion.mark_complete` false.
- Include `pause_context` with `concepts_covered`, `unanswered_exercises`, `misconceptions`, `next_teaching_action`, and `assessment_evidence`.
- If the current activity has no verified official lesson ID, set `pause_context.lesson_id` to null, keep the activity title in `pause_context.lesson_title`, and set `lesson_status` to `in_progress`. Do not invent an ID.
- For a completed unnumbered activity, emit `COMPLETION` without `pause_context`. Do not invent an official lesson ID.
- Keep `last_lesson_id` as the last completed official subtopic. Use the verified official next lesson from the Master Index when one is recorded and eligible.
- If no subtopic has started, preserve the last completed subtopic and leave the next subtopic `not_determined`.
- If the next subtopic is unknown, set `next_lesson_id` and `next_lesson_title` to null and `next_lesson_status` to `not_determined`.
- If no retention question was scored, use `"assessments": []`.

### REVIEW checkpoint

Use this after spaced-repetition questions.

- Each `topic_id` must be a completed leaf listed in this document.
- Score recall, technical reasoning, and practical application only when tested. Omit an untested dimension.
- Scores are integers 0–2. Do not invent scores or evidence.
- A newly completed leaf may be assessed only after its checkbox is `[x]` and `sync` has run. Put that review in `pending_after_sync`.

### END_OF_SESSION checkpoint

Use this when the session ends. Include completion, assessments, and lesson progress. Include `pause_context` when a numbered subtopic or an unnumbered activity is unfinished. An unfinished unnumbered activity uses `pause_context.lesson_id` null and keeps the activity title.

## End-of-session handoff

When a checkpoint trigger occurs, generate the Git agent handoff automatically.
Completion, retention, lesson progress, and pause context are separate. A completed sublesson does not set `mark_complete` to true.

Produce all of the following:

1. Session summary.
2. Completion decision for the current **leaf** (`complete` or `not complete`).
3. Supporting assessment evidence from observed answers only.
4. Master Index update instructions. Tick the leaf only when that leaf's understanding was demonstrated. Otherwise leave `[ ]` unchanged.
5. One consolidated checkpoint JSON block containing `checkpoint_type`, `completion`, `assessments`, `lesson_progress`, and `pause_context` when applicable.
6. Copy-ready Cursor agent instructions containing that JSON block and the checkpoint import command.

A newly completed leaf may be assessed only after its checkbox is `[x]` and `sync` has run. Put that review in `pending_after_sync` with the same item fields as `assessments`. Do not put it in the primary `assessments` array until the leaf is already complete.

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
    "topic_id": "1.6.4",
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
    "module_id": "1.6.4",
    "last_lesson_id": "1.6.4.1",
    "last_lesson_title": "Inheritance models and composition",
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
    "topic_id": "1.6.4",
    "mark_complete": false,
    "summary": null,
    "evidence": "Illustrative observed evidence. Do not import this example."
  },
  "assessments": [],
  "lesson_progress": {
    "module_id": "1.6.4",
    "last_lesson_id": "1.6.4.1",
    "last_lesson_title": "Inheritance models and composition",
    "last_lesson_status": "completed",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-28"
  },
  "activity_completion": {
    "activity_title": "Illustrative unnumbered activity",
    "parent_module_id": "1.6.4",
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
    "topic_id": "1.6.4",
    "mark_complete": false,
    "summary": null,
    "evidence": "Illustrative observed evidence. Do not import this example."
  },
  "assessments": [],
  "lesson_progress": {
    "module_id": "1.6.4",
    "last_lesson_id": "1.6.4.1",
    "last_lesson_title": "Inheritance models and composition",
    "last_lesson_status": "in_progress",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-28"
  },
  "pause_context": {
    "module_id": "1.6.4",
    "lesson_id": "1.6.4.1",
    "lesson_title": "Inheritance models and composition",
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
    "topic_id": "1.6.4",
    "mark_complete": false,
    "summary": null,
    "evidence": "Illustrative observed evidence. Do not import this example."
  },
  "assessments": [],
  "lesson_progress": {
    "module_id": "1.6.4",
    "last_lesson_id": "1.6.4.1",
    "last_lesson_title": "Inheritance models and composition",
    "last_lesson_status": "completed",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-28"
  },
  "pause_context": {
    "module_id": "1.6.4",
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
    "topic_id": "1.6.4",
    "mark_complete": false,
    "summary": null,
    "evidence": "Illustrative observed evidence. Do not import this example."
  },
  "assessments": [],
  "lesson_progress": {
    "module_id": "1.6.4",
    "last_lesson_id": "1.6.4.1",
    "last_lesson_title": "Inheritance models and composition",
    "last_lesson_status": "in_progress",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-28"
  },
  "pause_context": {
    "module_id": "1.6.4",
    "lesson_id": "1.6.4.1",
    "lesson_title": "Inheritance models and composition",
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

### Applying checkpoints via Cursor

Shemaiah pastes the checkpoint handoff into Cursor. Cursor reads the repository files, validates the JSON, and imports it with the checkpoint command below. A PAUSE or subtopic COMPLETION checkpoint updates lesson progress and pause context only. It does not tick the parent leaf. Cursor regenerates this snapshot afterwards. Commit or push only when Shemaiah asks.

### Cursor commands

On Linux/macOS, use `python3` instead of `py`. Do not pass `checkpoint_type` or `pause_context` to `lesson` or `assess`. Do not rewrite historical assessment records. Commit or push only when Shemaiah asks.

```bash
py scripts/curriculum_retention.py checkpoint --check <file>
py scripts/curriculum_retention.py checkpoint <file>
py scripts/generate_copilot_context.py
```

`checkpoint --check` validates and does not write. `checkpoint` applies a valid consolidated checkpoint, skips duplicate assessments, and regenerates session state plus both Copilot contexts.

Cursor then reads the authoritative repository files, validates the consolidated checkpoint, updates the Master Index only when the completion decision justifies it, stores lesson progress and pause context, syncs, applies eligible assessments, validates both generated contexts, and reports the changed files and assessment records.
