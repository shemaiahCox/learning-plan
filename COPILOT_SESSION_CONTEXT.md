# Copilot session context

> **Auto-generated.** Do not edit by hand. Regenerate with `py scripts/generate_copilot_context.py`.
> Preferred paste for a new Microsoft 365 Copilot conversation. The full audit snapshot remains `COPILOT_LEARNING_CONTEXT.md`.

**Generated at:** 2026-12-23 12:39:23 UTC  
**Source fingerprint:** `810d7472cb3c68e3a4ab0ef991da0e51a6bae04cf88ee4bb633b6d1a68110a19`  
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
- Mark the parent leaf complete only when the whole leaf has been demonstrated, not because one subtopic was completed.
- Do not add a Master Index row for a subtopic.
- If the next subtopic ID or title is not recorded, check verified curriculum records first. Use an existing recorded next lesson if one is present. Otherwise leave the official next lesson ID null. You may propose an appropriate next topic from verified material, or ask Shemaiah. Do not invent an ID or title. Persist the next lesson only after it is verified and selected.

### Pause and resume

- If Shemaiah says `Pause` or `Stop`, emit a PAUSE checkpoint and stop teaching.
- Preserve the current module and subtopic. Record whether the subtopic is `in_progress` or `completed`.
- Record concepts already covered, exercises already completed, unanswered exercises, misconceptions requiring reinforcement, the exact next teaching action, last session date, and assessment evidence already collected.
- If no subtopic has started, preserve the last completed subtopic and leave the next subtopic `not_determined`.
- An unnumbered activity may set `pause_context.lesson_id` to null and keep the activity title in `pause_context.lesson_title` with `lesson_status` `in_progress`. Do not invent an official ID for that activity.
- Keep `last_lesson_id` as the last completed official subtopic. Leave `next_lesson_id` null until an official next lesson is verified and selected.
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

### Continue my curriculum

`Continue my curriculum` uses the same rules as `Continue`. `Continue Module [ID]` starts that leaf. When the ID is the current module, resume at the recorded lesson position.

A completed sublesson does not complete the parent Master Index leaf.

---

## Current learning position

Derived from `Curriculum-Master-Index.md`, `CURRICULUM_LESSON_STATE.json`, and `CURRICULUM_PAUSE_STATE.json`. Outstanding exercises come from the pause record.

| Field | Value |
| --- | --- |
| **Current module** | `1.6.3` Classes |
| **Current Master Index leaf** | `1.6.3` Classes |
| **Leaf completion** | not complete |
| **Current subtopic** | Static Methods and Static Properties (in progress) |
| **Current learning activity** | Static Methods and Static Properties (in_progress; unnumbered) |
| **Current concept** | Static Methods and Inheritance |
| **Next official lesson** | Next lesson not selected |
| **Last completed subtopic** | `1.6.3.6` Class Inheritance Using extends |
| **Pause status** | Paused |
| **Last completed leaf** | `1.6.2` Constructors |
| **Completed leaves** | 10 |
| **Exact stop point** | Paused at Static Methods and Static Properties (in_progress; unnumbered). Next action: Resume Static Methods and Inheritance within 1.6.3 Classes. Present the existing Vehicle/Car Exercise 3 without revealing answers. Wait for responses to questions 3.1, 3.2 and 3.3. Assess understanding before completing the selected topic. Do not invent an official subtopic ID. |
| **Last pause date** | 2026-12-23 |
| **Last recorded session date** | 2026-12-23 |
| **Outstanding exercises** | Exercise 3.1: Predict outputs for Vehicle.describe(), Car.describe(), Object.getPrototypeOf(Car) === Vehicle, and car1.category.; Exercise 3.2: Explain what this refers to inside Vehicle.describe() when called through super.describe() from Car.; Exercise 3.3: Predict Car.describe() after removing Car's static category property and explain property lookup. |
| **Concepts already covered** | Static properties belong to the class constructor rather than instances.; Static methods are called through the class.; Instance methods can call static methods using the class name.; Missing properties return undefined; invoking a missing method throws TypeError.; Static methods are inherited through the constructor prototype chain.; Child classes can override inherited static methods.; super can invoke a parent static method. |
| **Exercises already completed** | Static Properties reinforcement: 6/6.; Static Methods reinforcement: 5/6. |
| **Misconceptions requiring reinforcement** | Previously confused missing property access with ReferenceError; corrected.; Previously confused static method property access with invocation; corrected.; Minor arithmetic error when calculating discounted total. |
| **Exact pause/resume position** | Paused at Static Methods and Static Properties (in_progress; unnumbered). |
| **Next learning action** | Resume Static Methods and Inheritance within 1.6.3 Classes. Present the existing Vehicle/Car Exercise 3 without revealing answers. Wait for responses to questions 3.1, 3.2 and 3.3. Assess understanding before completing the selected topic. Do not invent an official subtopic ID. |

### Relevant prerequisites

- Last completed module: `1.6.2` Constructors
- Previous leaf in Master Index order: `1.6.2` Constructors
- Parent grouping: `1.6` is a grouping ID, not an assessable leaf.
- The Master Index does not list a separate prerequisite graph; use file order and the last completed module.

---

## Exact lesson continuation

Stored record from `CURRICULUM_LESSON_STATE.json`. Do not invent a next lesson. When the next lesson is unknown, `next_lesson_id` and `next_lesson_title` are null and `next_lesson_status` is `not_determined`.

```json
{
  "current_module_id": "1.6.3",
  "current_module_title": "Classes",
  "last_lesson_id": "1.6.3.6",
  "last_lesson_title": "Class Inheritance Using extends",
  "last_lesson_status": "completed",
  "next_lesson_id": null,
  "next_lesson_title": null,
  "next_lesson_status": "not_determined",
  "last_session_date": "2026-12-23"
}
```

**Parent module complete:** no

---

## Pause and resume context

Generated from `CURRICULUM_PAUSE_STATE.json`. This is the authoritative pause record. Copilot output is not stored until Cursor imports a checkpoint.

| Field | Value |
| --- | --- |
| **Paused** | yes |
| **Checkpoint type** | PAUSE |
| **Paused at** | 2026-12-23 |
| **Module** | `1.6.3` |
| **Lesson** | Static Methods and Static Properties (in_progress; unnumbered) |
| **Last completed subtopic** | `1.6.3.6` Class Inheritance Using extends |
| **Last session date** | 2026-12-23 |
| **Next teaching action** | Resume Static Methods and Inheritance within 1.6.3 Classes. Present the existing Vehicle/Car Exercise 3 without revealing answers. Wait for responses to questions 3.1, 3.2 and 3.3. Assess understanding before completing the selected topic. Do not invent an official subtopic ID. |

### Concepts already covered

- Static properties belong to the class constructor rather than instances.
- Static methods are called through the class.
- Instance methods can call static methods using the class name.
- Missing properties return undefined; invoking a missing method throws TypeError.
- Static methods are inherited through the constructor prototype chain.
- Child classes can override inherited static methods.
- super can invoke a parent static method.

### Exercises already completed

- Static Properties reinforcement: 6/6.
- Static Methods reinforcement: 5/6.

### Unanswered exercises

- Exercise 3.1: Predict outputs for Vehicle.describe(), Car.describe(), Object.getPrototypeOf(Car) === Vehicle, and car1.category.
- Exercise 3.2: Explain what this refers to inside Vehicle.describe() when called through super.describe() from Car.
- Exercise 3.3: Predict Car.describe() after removing Car's static category property and explain property lookup.

### Misconceptions requiring reinforcement

- Previously confused missing property access with ReferenceError; corrected.
- Previously confused static method property access with invocation; corrected.
- Minor arithmetic error when calculating discounted total.

### Assessment evidence already collected

- Static Properties: recall 2, technical reasoning 2, practical application 2.
- Static Methods: recall 2, technical reasoning 2, practical application 1.
- Static inheritance concepts introduced but not yet assessed.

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

## Current incomplete leaf

- `1.6.3` Classes — not complete. This leaf is not eligible for `assess` until the Master Index row is `[x]` and `sync` has run.

## Next Master Index leaves

The next leaves in Master Index order, for orientation. These are not sublesson IDs.

- `1.6.4` Inheritance
- `2.1` Big O Notation
- `2.2` Arrays

---

## Retention priorities

Use this order when choosing 2–3 historical questions from **completed** leaves. Include an unrelated topic when the list allows. High-priority groups are complete. Capped groups report how many topics were omitted.

**As of:** 2026-12-23

### 1. Overdue reviews

_None._

### 2. needs_reinforcement

_None._

### 3. incomplete

_None._

### 4. developing

_None._

### 5. Due not_assessed topics

_None._

### 6. Other due topics

_None._

### 7. Upcoming reviews

- `1.3` Closures — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted independent closure counter outputs and explained lexical environments and retained bindings.
- `1.4` Objects & References — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted object reference equality and mutation behaviour, explaining shared references and distinct object identities.
- `1.5.2` Event Loop — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Initially confused timer callbacks with microtasks. After correction, accurately predicted execution order and explained microtask processing before subsequent tasks.
- `1.5.3` Microtasks vs Macrotasks — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.
- `1.1` Execution Contexts — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly calculated execution output, identified execution contexts and explained lexical scope resolution.

_Omitted 5 further topics in this group, after the ones above, in the same sort order._

---

## Assessment context

Latest results below come from the retention tracker and review log. Missing scores stay unassessed.

### Latest assessment results

- `1.6.2` Constructors — `strong` — last review 2026-12-23 — next review 2026-12-30 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted constructor outputs, identified own versus inherited properties, explained prototype linkage and shared methods, and demonstrated property shadowing through instance-level method replacement.
- `1.5.1` Call Stack — `strong` — last review 2026-12-23 — next review 2026-12-30 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly predicted A, C, B, D and explained that outer resumes after inner returns. Identified all active execution contexts but reversed outer and inner in bottom-to-top stack order.
- `1.2` Scope & Lexical Scope — `strong` — last review 2026-12-23 — next review 2026-12-30 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly identified lexical scope and explained that callbacks retain their defining environment. Understood shared closure state but initially calculated mutation outputs incorrectly.
- `1.6.1` Prototype Chain — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly distinguished constructor.prototype from instance internal prototype, identified shared inherited methods and explained prototype-based property lookup.
- `1.5.4` `this` Keyword — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 1. Evidence: Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- `1.1` Execution Contexts — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly calculated execution output, identified execution contexts and explained lexical scope resolution.
- `1.5.3` Microtasks vs Macrotasks — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.
- `1.5.2` Event Loop — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Initially confused timer callbacks with microtasks. After correction, accurately predicted execution order and explained microtask processing before subsequent tasks.
- `1.4` Objects & References — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted object reference equality and mutation behaviour, explaining shared references and distinct object identities.
- `1.3` Closures — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted independent closure counter outputs and explained lexical environments and retained bindings.

### Demonstrated understanding

- `1.6.2` Constructors: recall 2, technical reasoning 2, practical application 2.
- `1.5.1` Call Stack: recall 2, technical reasoning 2, practical application 1.
- `1.2` Scope & Lexical Scope: recall 2, technical reasoning 2, practical application 1.
- `1.6.1` Prototype Chain: recall 2, technical reasoning 2, practical application 2.
- `1.5.4` `this` Keyword: recall 2, technical reasoning 2, practical application 1.
- `1.1` Execution Contexts: recall 2, technical reasoning 2, practical application 2.
- `1.5.3` Microtasks vs Macrotasks: recall 2, technical reasoning 2, practical application 1.
- `1.5.2` Event Loop: recall 2, technical reasoning 2, practical application 1.
- `1.4` Objects & References: recall 2, technical reasoning 2, practical application 2.
- `1.3` Closures: recall 2, technical reasoning 2, practical application 2.

### Misconceptions and weak areas

- `1.5.1` Call Stack: practical application 1. Evidence: Correctly predicted A, C, B, D and explained that outer resumes after inner returns. Identified all active execution contexts but reversed outer and inner in bottom-to-top stack order.
- `1.2` Scope & Lexical Scope: practical application 1. Evidence: Correctly identified lexical scope and explained that callbacks retain their defining environment. Understood shared closure state but initially calculated mutation outputs incorrectly.
- `1.5.4` `this` Keyword: practical application 1. Evidence: Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- `1.5.3` Microtasks vs Macrotasks: practical application 1. Evidence: Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.
- `1.5.2` Event Loop: practical application 1. Evidence: Initially confused timer callbacks with microtasks. After correction, accurately predicted execution order and explained microtask processing before subsequent tasks.

### Incomplete assessments

_No incomplete scored reviews._

---

## Recent assessment evidence

A short selection from the review log. This is not the full append-only history.

- 2026-12-23 — `1.5.1` Call Stack — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Correctly predicted A, C, B, D and explained that outer resumes after inner returns. Identified all active execution contexts but reversed outer and inner in bottom-to-top stack order.
- 2026-12-23 — `1.5.1` Call Stack — recall=1; technical_reasoning=2; practical_application=1; total=4; classification=developing; notes=Initially confused nested function execution order. After reinforcement, correctly explained LIFO and return-to-caller behaviour. Minor output error remained and the currently executing function was omitted from the call stack.
- 2026-12-23 — `1.2` Scope & Lexical Scope — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Correctly identified lexical scope and explained that callbacks retain their defining environment. Understood shared closure state but initially calculated mutation outputs incorrectly.
- 2026-12-22 — `1.5.4` `this` Keyword — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- 2026-12-21 — `1.5.3` Microtasks vs Macrotasks — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.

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
- Include `pause_context` with concepts covered, unanswered exercises, misconceptions, next teaching action, and assessment evidence already collected.
- If the current activity has no verified official lesson ID, set `pause_context.lesson_id` to null, keep the activity title in `pause_context.lesson_title`, and set `lesson_status` to `in_progress`. Do not invent an ID.
- Keep `last_lesson_id` as the last completed official subtopic. Leave `next_lesson_id` null and `next_lesson_status` as `not_determined` until an official next lesson is verified.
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

### Consolidated checkpoint JSON

Every checkpoint is one JSON object. Keep the existing `completion`, `assessments`, and `lesson_progress` schemas. Include `pause_context` for `PAUSE`, and for `END_OF_SESSION` when a subtopic is unfinished.

```json
{
  "checkpoint_type": "PAUSE",
  "completion": {
    "topic_id": "CURRENT_LEAF_ID",
    "mark_complete": false,
    "summary": null,
    "evidence": "Observed assessment evidence"
  },
  "assessments": [],
  "lesson_progress": {
    "module_id": "CURRENT_LEAF_ID",
    "last_lesson_id": "CURRENT_LEAF_ID.SUBLESSON",
    "last_lesson_title": "Actual lesson title",
    "last_lesson_status": "in_progress",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "YYYY-MM-DD"
  },
  "pause_context": {
    "module_id": "CURRENT_LEAF_ID",
    "lesson_id": "CURRENT_LEAF_ID.SUBLESSON or null for an unnumbered activity",
    "lesson_title": "Actual lesson title",
    "lesson_status": "in_progress",
    "concepts_covered": ["Concept actually taught"],
    "completed_exercises": ["Exercise already completed"],
    "unanswered_exercises": ["Exercise still unanswered"],
    "misconceptions": ["Misconception that still needs reinforcement"],
    "next_teaching_action": "Exact next teaching action on resume",
    "assessment_evidence": ["Observed answer already collected"],
    "last_session_date": "YYYY-MM-DD"
  }
}
```

This is an illustrative schema example, not the learner's current position. Use empty arrays when a pause list has no items. Do not invent concepts, exercises, scores, lesson IDs, or titles.

Rules:

- `checkpoint_type` is `REVIEW`, `COMPLETION`, `PAUSE`, or `END_OF_SESSION`.
- `PAUSE` and `Stop` use `PAUSE`. Session end uses `END_OF_SESSION`.
- `completion.mark_complete` is true only when the whole current leaf was demonstrated.
- A completed subtopic does not set `mark_complete` to true.
- `PAUSE` and `REVIEW` must keep `mark_complete` false.
- Score only completed leaves in `assessments`. Omit untested dimensions.
- Put a newly completed leaf review in `pending_after_sync` until that leaf is `[x]` and `sync` has run.

### Completion JSON schema

Illustrative schema, not an actual completion decision. `mark_complete` is true only when the whole leaf was demonstrated. Then `summary` is one short reminder sentence. When `mark_complete` is false, `summary` is null.

```json
{
  "completion": {
    "topic_id": "CURRENT_LEAF_ID",
    "mark_complete": false,
    "summary": null,
    "evidence": "Observed assessment evidence"
  }
}
```

### Retention JSON schema

Illustrative schema, not an actual assessment. `topic_id` must be a completed leaf listed above. Scores are integers 0–2. Omit any dimension that was not tested. Do not invent scores or evidence.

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
      "notes": "Observed assessment evidence"
    }
  ]
}
```

### Lesson progress JSON schema

Illustrative schema, not the stored lesson position. Read the exact lesson continuation section for the current values. Use null and `not_determined` when the next lesson is unknown. Do not invent a lesson ID or title.

```json
{
  "lesson_progress": {
    "module_id": "CURRENT_LEAF_ID",
    "last_lesson_id": "CURRENT_LEAF_ID.SUBLESSON",
    "last_lesson_title": "Actual lesson title",
    "last_lesson_status": "completed",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "YYYY-MM-DD"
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
