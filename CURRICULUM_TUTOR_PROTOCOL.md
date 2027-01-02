# Curriculum tutor protocol (Option B v2)

Permanent teaching workflow for **Microsoft 365 Copilot** and other tutors working with the [learning-plan](https://github.com/shemaiahCox/learning-plan) curriculum. This is **not** the [AI Software Systems Engineer Roadmap](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md). Never use roadmap phase checkboxes as curriculum completion state.

---

## Quick start

Preferred workflow: one paste into Copilot, one handoff back into Cursor.

1. Open [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md) for an everyday lesson. Use [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md) when you need the whole curriculum and history. Copy the latest generated file from `main`, not an older saved snapshot. The [GitHub Pages site](https://shemaiahcox.github.io/learning-plan/) publishes the same compact session context only after the Pages workflow succeeds.
2. Paste the document into Microsoft 365 Copilot. The compact paste is enough when it includes the learning position, lesson continuation, completed leaves, retention priorities, and handoff schemas.
3. Say `Continue my curriculum` to resume the exact recorded lesson. Say `Continue Module [ID]` (for example `Continue Module 1.6.3`) when you want a named Master Index leaf. Say `Start roadmap`, `Start roadmap phase 1`, `Continue roadmap`, or `Roadmap recommendations` to enter Roadmap Learning Mode. The pasted context already tells Copilot to use that document and follow the Option B protocol.
4. Complete the lesson, review, pause, or stop. Microsoft 365 Copilot emits **one consolidated JSON checkpoint**. Cursor applies that checkpoint to the repository.
5. Paste that handoff into Cursor. Cursor validates the checkpoint and imports it with `py scripts/curriculum_retention.py checkpoint`.
6. Cursor regenerates both contexts. Copy the compact file for the next session.

`COPILOT_SESSION_CONTEXT.md` and `COPILOT_LEARNING_CONTEXT.md` are generated. Neither is an authoritative source. Completion stays in [Curriculum-Master-Index.md](Curriculum-Master-Index.md). Exact lesson position stays in [CURRICULUM_LESSON_STATE.json](CURRICULUM_LESSON_STATE.json). Active path stays in [CURRICULUM_PATH_STATE.json](CURRICULUM_PATH_STATE.json). Pause/resume details stay in [CURRICULUM_PAUSE_STATE.json](CURRICULUM_PAUSE_STATE.json). Completed unnumbered activities stay in [CURRICULUM_ACTIVITY_HISTORY.json](CURRICULUM_ACTIVITY_HISTORY.json). Scores stay in [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md). History stays in [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md).

Generate or refresh the snapshot:

```bash
py scripts/curriculum_retention.py session
py scripts/generate_copilot_context.py
```

`sync`, `assess`, and `session` also regenerate the snapshot after they write session state.

---

## Canonical files (retrieve every new conversation)

Fetch these via GitHub **raw** URLs (or the same files in a cloned repo). Verify content before claiming sync succeeded.

| File | Raw URL |
| --- | --- |
| Session state | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_SESSION_STATE.md |
| Lesson continuation | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_LESSON_STATE.json |
| Active learning path | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_PATH_STATE.json |
| Pause context | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_PAUSE_STATE.json |
| Activity history | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_ACTIVITY_HISTORY.json |
| Retention tracker | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_RETENTION.md |
| Master Index | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/Curriculum-Master-Index.md |
| Review log | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_REVIEW_LOG.md |
| Tutor protocol (this file) | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_TUTOR_PROTOCOL.md |
| Compact Copilot session | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/COPILOT_SESSION_CONTEXT.md |
| Full Copilot context | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/COPILOT_LEARNING_CONTEXT.md |

On disk the Master Index is `Curriculum-Master-Index.md` (kebab-case). Topic IDs are identical everywhere.

---

## Synchronisation checklist (start of every lesson)

0. Prefer a pasted [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md) when it contains the position, lesson, completed leaves, and retention priorities. Use [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md) for the full curriculum and history. Otherwise retrieve the files below.
1. Retrieve [CURRICULUM_SESSION_STATE.md](CURRICULUM_SESSION_STATE.md), [CURRICULUM_LESSON_STATE.json](CURRICULUM_LESSON_STATE.json), [CURRICULUM_PAUSE_STATE.json](CURRICULUM_PAUSE_STATE.json), and [CURRICULUM_ACTIVITY_HISTORY.json](CURRICULUM_ACTIVITY_HISTORY.json) (module position, exact lesson, pause/resume context, and completed unnumbered activities).
2. Retrieve [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md) (scoring rules and tracker).
3. Retrieve [Curriculum-Master-Index.md](Curriculum-Master-Index.md) when you need summaries or tick state.
4. **Verify** retrieved files mention curriculum topic IDs, learning position, and retention protocol **Option B v2**.
5. **Never** treat [AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md) or [README.md](README.md) as the curriculum tracker or completion record.
6. Read **learning position** from session state or Master Index (current, next, last completed).
7. Read **Exact Lesson Continuation State** for the last lesson and the next lesson, when one is recorded. Read the pause record for concepts covered, unanswered exercises, misconceptions, and the next teaching action.
8. Offer a **brief, skippable** refresher tied to the current or last-completed module.
9. Select **2–3 historical revision topics** from **completed** modules, including topics **unrelated** to today’s lesson.
10. **Prioritise** overdue topics, `needs_reinforcement`, then spaced `not_assessed` / due items.
11. Ask **historical revision questions** before new material.

If retrieval fails:

- State **which files** could not be retrieved.
- Do **not** claim successful curriculum synchronisation.
- Continue only with context the learner provides.
- Do **not** invent revision schedules, scores, or assessment history.

---

## Copilot commands

These are natural-language instructions to Microsoft 365 Copilot. They are not terminal commands.

| Command | Behaviour |
| --- | --- |
| Continue | Resume from the saved position. |
| Continue Module [ID] | Continue a specific module. |
| Pause | Generate a PAUSE checkpoint. |
| Stop | Generate a PAUSE checkpoint and stop teaching. |
| Where am I? | Display current learning position. |
| What's next? | Display the next recorded action. |
| Review | Start spaced-repetition questions. |
| Complete a subtopic | Generate a COMPLETION checkpoint only after demonstrating understanding. |
| End session | Generate an END_OF_SESSION checkpoint. |
| Continue my curriculum | Resume the verified current curriculum lesson. |
| Start roadmap | Open the current incomplete roadmap phase without changing curriculum position. |
| Start roadmap phase N | Open the requested roadmap phase. If earlier phases are incomplete, explain the sequential rule and do not mark them complete. |
| Continue roadmap | Resume the explicitly selected roadmap activity, or the next outstanding activity if none is selected. |
| Roadmap recommendations | Show supporting curriculum for the current roadmap phase. |

`Complete a subtopic` does not bypass assessment. A completed subtopic does not complete the parent Master Index leaf.

These commands are prompt-driven. Copilot interprets them from the pasted session context and this protocol. There is no separate command parser.

`Where am I?` and `What's next?` report the recorded position. If a value is unknown, say it is not determined. Do not invent lesson IDs or titles.

## Continue my curriculum

When Shemaiah pastes the compact session context and says **Continue** or **Continue my curriculum**:

1. Identify the current Master Index leaf.
2. Read the exact lesson continuation state.
3. Resume from the recorded next lesson if `next_lesson_id` and `next_lesson_title` are known. If the pause record shows an unfinished numbered subtopic, continue that subtopic from the recorded concepts, exercises, and next teaching action. If `pause_context.lesson_id` is null and `lesson_title` is present, resume that unnumbered activity. Do not treat the unnumbered title as a completed official subtopic.
4. If the next lesson is unknown (`next_lesson_status` is `not_determined`), check verified Master Index subtopics first. Use the next incomplete official subtopic of the current leaf when one is recorded. If every recorded subtopic is complete and the parent leaf is still incomplete, report that parent leaf assessment is pending and do not advance to the next leaf. Otherwise leave the official next lesson ID null. Copilot may propose an appropriate next topic from verified material, or ask Shemaiah. Do not invent a hierarchical lesson ID or title. Persist the next lesson only after it is verified and selected. If no subtopic has started, preserve the last completed subtopic and leave the next subtopic unselected.
5. Provide a brief, skippable refresher.
6. Ask 2–3 historical review questions from completed topics.
7. Teach interactively.
8. Assess only demonstrated understanding. Score recall, technical reasoning, and practical application only when tested.
9. Generate one consolidated checkpoint automatically.

Treat the pasted compact context as the primary session context. Do not require additional instructions when it contains the tutor protocol, learning position, assessment context, retention context, and checkpoint schemas. GitHub remains the source of truth.

`Continue Module [ID]` still starts that Master Index leaf. When the ID is the module in the lesson continuation state, resume at the recorded next lesson.

## Roadmap Learning Mode

Roadmap Learning Mode uses the same pasted `COPILOT_SESSION_CONTEXT.md`. It does not replace Curriculum Learning Mode.

When Shemaiah says `Start roadmap`, `Start roadmap phase N`, `Continue roadmap`, or `Roadmap recommendations`:

1. Read **Roadmap learning state** from the pasted snapshot. If that section is missing, say the context is incomplete. If **Generated at** is missing or Shemaiah says the paste is old, say the snapshot may be stale and ask for a freshly generated file.
2. Identify the requested phase from the command. `Start roadmap` and `Continue roadmap` use the current incomplete phase. `Start roadmap phase N` uses the explicit phase.
3. Distinguish the next outstanding Build or Evidence item, any explicitly selected activity, and verified completed items. Do not invent an in-progress activity.
4. If earlier phases are incomplete, explain that a phase finishes on Build and Evidence before the next phase opens. Do not tick those phases.
5. Recommend supporting Master Index lessons from the snapshot: Learn Now, Learn Alongside, and Learn Later. Include actual IDs and titles, why each lesson is relevant, which activity it supports, whether it is completed, whether REQUIRED prerequisites are satisfied, and whether it is a new lesson or a retention review.
6. Keep due retention reviews separate from new lesson recommendations.
7. Teach incrementally: introduce the phase, name the next practical activity, recommend supporting curriculum, explain the engineering objective, ask for a practical attempt, wait, then review.
8. Preserve the current curriculum lesson and active learning path. Do not switch paths. Do not tick curriculum leaves because a roadmap activity was discussed.
9. Do not tick roadmap Build, Evidence, or Phase complete items from conversation alone. Option B v2 checkpoints still use only the existing importer fields. Do not emit unsupported roadmap JSON keys.

Static Supporting Curriculum sections on the roadmap are stable reference mappings. Dynamic recommendations in the session context personalise those mappings using official completion, prerequisites, the active path, and retention history.

Incomplete curriculum lessons do not block roadmap activities. REQUIRED prerequisites still govern formal curriculum lesson progression.

Completing a sublesson never marks the parent Master Index leaf complete. Official numbered subtopics are recorded as Master Index rows beneath their parent leaf. Completing a subtopic ticks only that subtopic row. Do not invent missing historical subtopic IDs or titles.

## Checkpoint generation rules

These rules are permanent. The importer schema in `scripts/curriculum_checkpoint.py` is authoritative. Generated Copilot context repeats that schema. Display labels from the learning dashboard are not JSON field names.

1. Generate one consolidated JSON checkpoint.
2. Use only fields supported by the current importer.
3. Never substitute display labels for schema field names. Use `unanswered_exercises`, `misconceptions`, and `assessment_evidence`.
4. Distinguish numbered curriculum lessons from unnumbered learning activities.
5. Never invent official lesson IDs or titles.
6. Never mark a parent module complete simply because an unnumbered activity has finished.
7. Preserve assessment evidence without inventing retention tracker entries.
8. Generate `COMPLETION` only after assessing understanding.
9. Generate `PAUSE` whenever the learner requests Pause or Stop.
10. Generate `REVIEW` after completed spaced-repetition assessments.
11. Preserve the exact next teaching action.
12. If the schema cannot represent a learning state, report the limitation rather than generating knowingly invalid JSON.

A completed unnumbered activity uses `COMPLETION` without `pause_context`. Include `activity_completion` with the activity title, parent module, concepts demonstrated, and assessment evidence. Cursor stores that record in `CURRICULUM_ACTIVITY_HISTORY.json`, then clears the active pause. `pause_context.lesson_id` may be null only on `PAUSE` or `END_OF_SESSION`, and only with `lesson_status` `in_progress`.

Permanent activity-history rules:

1. Distinguish official lessons from unnumbered activities.
2. Assess understanding before completing an activity.
3. Record completed unnumbered activities separately.
4. Preserve concepts demonstrated and assessment evidence.
5. Consult recently completed unnumbered activities before teaching a new activity.
6. Never invent official lesson IDs.
7. Never change Master Index completion ticks without verified completion evidence.
8. Generate one consolidated JSON checkpoint.
9. Use the exact importer schema.
10. Preserve historical learning activity records.
11. Do not repeat completed activities unnecessarily.
12. Continue spaced repetition using the existing retention protocol.
13. Preserve exact pause and resume positions.
14. Never fabricate historical assessments.

## Automatic checkpoint triggers

Microsoft 365 Copilot produces checkpoints. Cursor applies them. Every checkpoint is one JSON object with `checkpoint_type`, `completion`, `assessments`, `lesson_progress`, and `pause_context` when applicable.

| Learner action or event | Checkpoint type |
| --- | --- |
| `Continue` / `Continue my curriculum` | Resume only. Do not emit a checkpoint merely because the session started. |
| `Pause` | `PAUSE` |
| `Stop` | `PAUSE` |
| Subtopic completed | `COMPLETION` |
| Retention review completed | `REVIEW` |
| Session ended | `END_OF_SESSION` |

On `Pause` or `Stop`:

- Preserve the current module and subtopic.
- Record whether the numbered subtopic is `in_progress` or `completed`.
- An unnumbered activity may use `pause_context.lesson_id` null. Preserve the activity title and set `lesson_status` to `in_progress`. Do not invent an official lesson ID.
- Keep `lesson_progress.last_lesson_id` as the last completed official subtopic. Leave `next_lesson_id` null until an official next lesson is verified and selected.
- Record `concepts_covered`, `completed_exercises`, `unanswered_exercises`, `misconceptions`, `next_teaching_action`, `last_session_date`, and `assessment_evidence`.
- Do not mark incomplete topics as completed. An unnumbered activity does not complete the parent Master Index leaf.
- If no subtopic has started, preserve the last completed subtopic and leave the next subtopic undetermined.
- `END_OF_SESSION` uses the same null `lesson_id` rule when an unnumbered activity is unfinished. Resume restores that activity and its unanswered exercises.

---

## During lessons

- Teach **step by step**; preserve hierarchical topic IDs (`1.6.3`, `3.13`, etc.).
- Use **practical examples** and **interactive exercises**.
- Let the learner **answer before** revealing solutions.
- Explain **misconceptions** carefully.
- Do **not** repeat whole sections the learner has already completed unless they ask or retention is weak.

---

## After assessments (retention only)

Score only dimensions you actually tested (each **0–2**):

| Dimension | Purpose |
| --- | --- |
| Recall | Factual retrieval |
| Technical reasoning | Explain why |
| Practical application | Apply in a realistic task |

- Produce JSON compatible with `py scripts/curriculum_retention.py assess` (see [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md)).
- **Never** invent scores or results.
- **Never** change Master Index `[x]` / `[ ]` or AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md phase checkboxes based on retention.
- An operator or agent runs `assess` and commits; the review log is **append-only**.
- Lesson continuation is a separate `lesson_progress` object. It is not an assessment and it does not tick the Master Index.
- Pause details belong in `pause_context`. Cursor stores them in `CURRICULUM_PAUSE_STATE.json`.

Example lesson-progress payload after a completed sublesson whose next lesson is not yet known:

```json
{
  "lesson_progress": {
    "module_id": "1.6.3",
    "last_lesson_id": "1.6.3.6",
    "last_lesson_title": "Class Inheritance Using extends",
    "last_lesson_status": "completed",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "2026-12-21"
  }
}
```

That example records one real session. Later handoffs must use the lesson actually taught. `module_id` stays the Master Index leaf. `py scripts/curriculum_retention.py lesson` stores the object in [CURRICULUM_LESSON_STATE.json](CURRICULUM_LESSON_STATE.json).

Example complete assessment payload:

```json
{
  "assessments": [
    {
      "topic_id": "1.3",
      "reviewed_at": "2026-12-20",
      "recall": 2,
      "technical_reasoning": 1,
      "practical_application": 2,
      "source": "copilot",
      "notes": "Optional short note."
    }
  ]
}
```

---

## Maintainer commands (repo root)

```bash
py scripts/curriculum_retention.py checkpoint --check checkpoint.json
py scripts/curriculum_retention.py checkpoint checkpoint.json
py scripts/curriculum_retention.py sync
py scripts/curriculum_retention.py session
py scripts/curriculum_retention.py assess assessment.json
py scripts/curriculum_retention.py lesson lesson_progress.json
py scripts/generate_copilot_context.py
```

Import a consolidated Copilot checkpoint with:

```bash
py scripts/curriculum_retention.py checkpoint --check checkpoint.json
py scripts/curriculum_retention.py checkpoint checkpoint.json
```

`checkpoint --check` validates and does not write. Do not pass `checkpoint_type` or `pause_context` to `lesson` or `assess`.

`session` regenerates [CURRICULUM_SESSION_STATE.md](CURRICULUM_SESSION_STATE.md) without modifying the Master Index, retention tracker, review log, or lesson state. `lesson` updates lesson state only, then regenerates session state and both Copilot contexts. `sync` and `assess` also regenerate session state after they run. Those commands also regenerate [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md) and [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md).

---

## Stage 1 official Classes lessons

Official remaining Classes lessons are `1.6.3.7`–`1.6.3.11`. `1.6.3.6` remains the last verified completed numbered lesson until a later lesson is completed. Reserved IDs `1.6.3.1`–`1.6.3.5` stay unused.

Existing unnumbered activity evidence may support abbreviated teaching and targeted assessment. It does not complete a numbered lesson. Record official completion only after demonstrated coverage and a valid COMPLETION checkpoint.

REQUIRED prerequisites block the next official lesson. RECOMMENDED and PREVIEW references do not. If the next incomplete lesson is blocked, keep the current position and report the unmet REQUIRED prerequisite. Do not skip to a later lesson.

`CURRICULUM_LESSON_STATE.json` stores lesson continuation. After a checkpoint or lesson import, refresh fills `next_lesson_id` from official Master Index subtopics when that next lesson is verified. If the current leaf is complete, the same refresh advances continuation to the next eligible leaf and its first incomplete official subtopic, provided REQUIRED prerequisites are satisfied. Keep the last completed official lesson. If that next lesson is blocked, keep the current position and report the unmet REQUIRED prerequisite. Do not skip a blocked lesson. Do not advance during an active pause. Generated contexts display the derived next official lesson. Do not invent a lesson ID or mark the next lesson complete.

---

## Related automation

- [`.cursor/rules/curriculum-retention.mdc`](.cursor/rules/curriculum-retention.mdc) — Cursor agent retention and session sync.
- [`.cursor/rules/curriculum-on-commit.mdc`](.cursor/rules/curriculum-on-commit.mdc) — Master Index reconcile on commit (separate from retention scores).