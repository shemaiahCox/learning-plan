# Copilot session context

> **Auto-generated.** Do not edit by hand. Regenerate with `py scripts/generate_copilot_context.py`.
> Preferred paste for a new Microsoft 365 Copilot conversation. The full audit snapshot remains `COPILOT_LEARNING_CONTEXT.md`.

**Generated at:** 2026-12-22 14:24:17 UTC  
**Source fingerprint:** `e2a070f38756ad409b3577223305f4f4cfb43a826cbbda3afd42458bb2faefa9`  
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
- If the next subtopic ID or title is not recorded, leave it unknown. Ask Shemaiah or choose the next lesson from verified material in this document. Do not invent an ID or title.

### Pause and resume

- If Shemaiah says pause, stop, or the session ends before the current subtopic is finished, emit a PAUSE checkpoint and stop teaching.
- On resume, continue the unfinished subtopic when `last_lesson_status` is `in_progress`.
- When the last subtopic is `completed` and the next subtopic is `not_determined`, state where learning stopped and determine the next action without inventing an ID.
- After each subtopic, emit a JSON checkpoint automatically. Do not wait to be asked.

### Continue my curriculum

`Continue my curriculum` uses the same rules as `Continue`. `Continue Module [ID]` starts that leaf. When the ID is the current module, resume at the recorded lesson position.

A completed sublesson does not complete the parent Master Index leaf.

---

## Current learning position

Derived from `Curriculum-Master-Index.md` and `CURRICULUM_LESSON_STATE.json`. Outstanding exercises are included only when the repository records them.

| Field | Value |
| --- | --- |
| **Current module** | `1.6.3` Classes |
| **Current Master Index leaf** | `1.6.3` Classes |
| **Leaf completion** | not complete |
| **Current subtopic** | not determined |
| **Last completed subtopic** | `1.6.3.6` Class Inheritance Using extends |
| **Last completed leaf** | `1.6.2` Constructors |
| **Completed leaves** | 10 |
| **Exact stop point** | Stopped after `1.6.3.6` Class Inheritance Using extends (completed) on 2026-12-22. Next subtopic: not determined. |
| **Outstanding exercises** | None recorded in the repository. |
| **Next learning action** | The last recorded subtopic `1.6.3.6` Class Inheritance Using extends is completed, and the next subtopic is not determined. Stay inside `1.6.3` Classes. Ask Shemaiah for the next lesson, or choose the next appropriate lesson from verified material. Do not invent a lesson ID or title, and do not start the next Master Index leaf while this leaf is incomplete. |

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
  "last_session_date": "2026-12-22"
}
```

**Parent module complete:** no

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

**As of:** 2026-12-22

### 1. Overdue reviews

_None._

### 2. needs_reinforcement

_None._

### 3. incomplete

_None._

### 4. developing

_None._

### 5. Due not_assessed topics

- `1.2` Scope & Lexical Scope — `not_assessed` — last review — — next review — — no dimension scores.
- `1.5.1` Call Stack — `not_assessed` — last review — — next review — — no dimension scores.
- `1.6.2` Constructors — `not_assessed` — last review — — next review — — no dimension scores.

### 6. Other due topics

_None._

### 7. Upcoming reviews

- `1.3` Closures — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted independent closure counter outputs and explained lexical environments and retained bindings.
- `1.4` Objects & References — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted object reference equality and mutation behaviour, explaining shared references and distinct object identities.
- `1.5.2` Event Loop — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Initially confused timer callbacks with microtasks. After correction, accurately predicted execution order and explained microtask processing before subsequent tasks.
- `1.5.3` Microtasks vs Macrotasks — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.
- `1.1` Execution Contexts — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly calculated execution output, identified execution contexts and explained lexical scope resolution.

_Omitted 2 further topics in this group, after the ones above, in the same sort order._

---

## Assessment context

Latest results below come from the retention tracker and review log. Missing scores stay unassessed.

### Latest assessment results

- `1.6.1` Prototype Chain — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly distinguished constructor.prototype from instance internal prototype, identified shared inherited methods and explained prototype-based property lookup.
- `1.5.4` `this` Keyword — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 1. Evidence: Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- `1.1` Execution Contexts — `strong` — last review 2026-12-22 — next review 2026-12-29 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly calculated execution output, identified execution contexts and explained lexical scope resolution.
- `1.5.3` Microtasks vs Macrotasks — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.
- `1.5.2` Event Loop — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 1. Evidence: Initially confused timer callbacks with microtasks. After correction, accurately predicted execution order and explained microtask processing before subsequent tasks.
- `1.4` Objects & References — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted object reference equality and mutation behaviour, explaining shared references and distinct object identities.
- `1.3` Closures — `strong` — last review 2026-12-21 — next review 2026-12-28 — recall 2, technical reasoning 2, practical application 2. Evidence: Correctly predicted independent closure counter outputs and explained lexical environments and retained bindings.

### Demonstrated understanding

- `1.6.1` Prototype Chain: recall 2, technical reasoning 2, practical application 2.
- `1.5.4` `this` Keyword: recall 2, technical reasoning 2, practical application 1.
- `1.1` Execution Contexts: recall 2, technical reasoning 2, practical application 2.
- `1.5.3` Microtasks vs Macrotasks: recall 2, technical reasoning 2, practical application 1.
- `1.5.2` Event Loop: recall 2, technical reasoning 2, practical application 1.
- `1.4` Objects & References: recall 2, technical reasoning 2, practical application 2.
- `1.3` Closures: recall 2, technical reasoning 2, practical application 2.

### Misconceptions and weak areas

- `1.5.4` `this` Keyword: practical application 1. Evidence: Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- `1.5.3` Microtasks vs Macrotasks: practical application 1. Evidence: Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.
- `1.5.2` Event Loop: practical application 1. Evidence: Initially confused timer callbacks with microtasks. After correction, accurately predicted execution order and explained microtask processing before subsequent tasks.

### Incomplete assessments

_No incomplete scored reviews._

Not yet assessed:
- `1.2` Scope & Lexical Scope
- `1.5.1` Call Stack
- `1.6.2` Constructors

---

## Recent assessment evidence

A short selection from the review log. This is not the full append-only history.

- 2026-12-22 — `1.6.1` Prototype Chain — recall=2; technical_reasoning=2; practical_application=2; total=6; classification=strong; notes=Correctly distinguished constructor.prototype from instance internal prototype, identified shared inherited methods and explained prototype-based property lookup.
- 2026-12-22 — `1.5.4` `this` Keyword — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application.
- 2026-12-22 — `1.1` Execution Contexts — recall=2; technical_reasoning=2; practical_application=2; total=6; classification=strong; notes=Correctly calculated execution output, identified execution contexts and explained lexical scope resolution.
- 2026-12-21 — `1.5.3` Microtasks vs Macrotasks — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task.
- 2026-12-21 — `1.5.2` Event Loop — recall=2; technical_reasoning=2; practical_application=1; total=5; classification=strong; notes=Initially confused timer callbacks with microtasks. After correction, accurately predicted execution order and explained microtask processing before subsequent tasks.

---

## Checkpoint instructions

GitHub remains the source of truth. These checkpoints are the portable handoff Cursor applies to the repository. They use the existing `scripts/curriculum_retention.py` schemas. Do not invent a different JSON shape.

Emit a checkpoint automatically after each subtopic, and again when the session pauses or ends.

### COMPLETION checkpoint

Use this when a subtopic or the parent leaf has been assessed.

- Subtopic complete: set `lesson_progress.last_lesson_status` to `completed`. Keep `completion.mark_complete` false unless the whole parent leaf was demonstrated.
- Parent leaf complete: set `completion.mark_complete` to true and write one short `summary` sentence. Then Cursor may tick that leaf.
- Parent leaf not complete: set `mark_complete` to false and `summary` to null. Leave the Master Index row unchanged.

### PAUSE checkpoint

Use this when Shemaiah pauses, stops, or the session ends mid-subtopic.

- Set `last_lesson_status` to `in_progress` if the current subtopic is unfinished, or `completed` if that subtopic was finished.
- Keep `completion.mark_complete` false unless the whole parent leaf was demonstrated.
- If the next subtopic is unknown, set `next_lesson_id` and `next_lesson_title` to null and `next_lesson_status` to `not_determined`.
- If no retention question was scored, use `"assessments": []`.

### REVIEW checkpoint

Use this after spaced-repetition questions.

- Each `topic_id` must be a completed leaf listed in this document.
- Score recall, technical reasoning, and practical application only when tested. Omit an untested dimension.
- Scores are integers 0–2. Do not invent scores or evidence.
- A newly completed leaf may be assessed only after its checkbox is `[x]` and `sync` has run. Put that review in `pending_after_sync`.

## End-of-session handoff

When assessment evidence is sufficient, generate the Git agent handoff automatically.
Completion, retention, and lesson progress are separate. A completed sublesson does not set `mark_complete` to true.

Produce all of the following:

1. Session summary.
2. Completion decision for the current **leaf** (`complete` or `not complete`).
3. Supporting assessment evidence from observed answers only.
4. Master Index update instructions. Tick the leaf only when that leaf's understanding was demonstrated. Otherwise leave `[ ]` unchanged.
5. Completion JSON.
6. Retention assessment JSON for leaves that are already complete. If none were scored, use `"assessments": []`.
7. Lesson progress JSON for the lesson just taught.
8. Copy-ready Cursor agent instructions containing those JSON blocks and the commands below.

A newly completed leaf may be assessed only after its checkbox is `[x]` and `sync` has run. Put that review in `pending_after_sync` with the same item fields as `assessments`. Do not put it in the primary `assessments` array until the leaf is already complete.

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

Shemaiah pastes the checkpoint handoff into Cursor. Cursor reads the repository files, validates the JSON, and applies it with the commands below. A PAUSE or subtopic COMPLETION checkpoint updates lesson progress only. It does not tick the parent leaf. A REVIEW checkpoint is passed to `assess` only for completed leaves. Cursor regenerates this snapshot afterwards. Commit or push only when Shemaiah asks.

### Cursor commands

On Linux/macOS, use `python3` instead of `py`. Do not pass `lesson_progress` to `assess`. Do not rewrite historical assessment records. Commit or push only when Shemaiah asks.

```bash
py scripts/curriculum_retention.py lesson --check <file>
py scripts/curriculum_retention.py lesson <file>
py scripts/curriculum_retention.py sync
py scripts/curriculum_retention.py assess <file>
py scripts/generate_copilot_context.py
```

`generate_copilot_context.py` regenerates `COPILOT_LEARNING_CONTEXT.md` and `COPILOT_SESSION_CONTEXT.md`.

Cursor then reads the authoritative repository files, validates completion and lesson progress, updates the Master Index only when the completion decision justifies it, stores lesson progress, syncs, applies eligible assessments, validates both generated contexts, and reports the changed files and assessment records.
