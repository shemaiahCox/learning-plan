# Learning Plan

<!-- BEGIN GENERATED LEARNING DASHBOARD -->

## My Learning Progress

This summary is generated from the Master Index, lesson state, pause state, and activity history. Do not edit it by hand. GitHub remains the source of truth.

| Field | Value |
| --- | --- |
| **Active learning path** | `legacy-master-index` Legacy Master Index Path |
| **Current module** | `1.6.4` Inheritance |
| **Current subtopic** | `1.6.4.1` Inheritance models and composition |
| **Current learning activity** | None active |
| **Last completed learning activity** | Getters, Setters and Private Fields |
| **Last completed activity date** | 2026-12-26 |
| **Last completed activity assessment** | 6/6 (Strong) |
| **Current concept** | Not applicable |
| **Next official lesson** | `1.6.4.1` Inheritance models and composition |
| **Last completed numbered lesson** | `1.6.3.11` Method overriding and super |
| **Last completed subtopic** | `1.6.3.11` Method overriding and super |
| **Pause status** | Not paused |
| **Last completed Master Index leaf** | `1.6.3` Classes |
| **Parent leaf** | Not complete |
| **Official subtopics** | `1.6.4.1` Inheritance models and composition (incomplete); `1.6.4.2` Designing substitutable types (incomplete); `1.6.4.3` Polymorphism in practice (incomplete) |
| **Current learning status** | Between subtopics |
| **Exact stopping point** | Stopped after `1.6.3.11` Method overriding and super (completed) on 2026-12-28. Next subtopic: `1.6.4.1` Inheritance models and composition. |
| **Last pause date** | Not paused |
| **Concepts already covered** | No detailed lesson notes recorded |
| **Outstanding exercises** | None recorded |
| **Misconceptions requiring reinforcement** | None recorded |
| **Next learning action** | Resume `1.6.4.1` Inheritance models and composition. |
| **Last recorded session date** | 2026-12-28 |

## Recently completed learning activities

- **Getters, Setters and Private Fields** — `1.6.3` Classes — 2026-12-26 — 6/6 (Strong). Concepts: Getter syntax and property-style access; Setter syntax and validation; Private class fields using #; Backing properties and direct property access; Avoiding recursive setter invocation
- **JavaScript Classes Practical Challenge** — `1.6.3` Classes — 2026-12-26 — 6/6 (Strong). Concepts: Class declarations; Constructors and instance properties; Class inheritance using extends; Parent constructor invocation using super; Method overriding; Calling inherited methods using super; Static class properties; Prototype lookup and property shadowing
- **Static Methods and Static Properties** — `1.6.3` Classes — 2026-12-23 — 6/6 (Strong). Concepts: Static properties; Static methods; Calling static methods from instance methods; Static method inheritance; Static method overriding; Using super inside static methods; this binding in inherited static methods; Constructor versus instance prototype inheritance

## Copilot Commands

These are **natural-language instructions to Microsoft 365 Copilot**. They are not terminal commands.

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
| Start roadmap phase N | Open the requested roadmap phase and explain sequential progression if earlier phases are incomplete. |
| Continue roadmap | Resume the selected roadmap activity, or the next outstanding activity if none is selected. |
| Roadmap recommendations | Show supporting curriculum for the current roadmap phase. |

`Complete a subtopic` still requires demonstrated understanding. It does not bypass assessment, and it does not complete the parent Master Index leaf.

## Quick Start

1. Open Microsoft 365 Copilot.
2. For a **new** Copilot conversation, copy the latest `COPILOT_SESSION_CONTEXT.md`, or use **Copy Copilot Context** on GitHub Pages.
3. Paste the session context and say `Continue`.
4. For an **existing** Copilot conversation that already has the latest context, use **Copy Resume Prompt**.
5. Say `Continue Module [ID]` to resume a named Master Index leaf.
6. Say `Pause` or `Stop` to save unfinished work. Pausing does not mark a lesson complete.
7. Resume later in a new conversation by pasting the updated session context. In the same conversation, paste the updated resume prompt.
8. Copy the single consolidated JSON checkpoint into Cursor.
9. Ask Cursor to validate and import it with `py scripts/curriculum_retention.py checkpoint --check path/to/checkpoint.json` and then `py scripts/curriculum_retention.py checkpoint path/to/checkpoint.json`.

Copilot teaches and generates checkpoints. Cursor validates and saves checkpoints. GitHub stores the authoritative learning records. GitHub Pages displays the latest published progress.

<!-- END GENERATED LEARNING DASHBOARD -->

Repository documentation for the software-engineering learning platform in [shemaiahCox/learning-plan](https://github.com/shemaiahCox/learning-plan).

This repository now holds two separate tracks:

- A structured **software-engineering curriculum**, with progress, retention, Copilot tutoring, and JSON checkpoints.
- A separate **career roadmap** for becoming an AI Software Systems Engineer.

The curriculum records what has been learned. The career roadmap records long-term build and portfolio goals. Neither track ticks the other.

| Document | Audience | Purpose |
| --- | --- | --- |
| [README.md](README.md) | Maintainers, developers, coding agents | Repository setup, architecture, scripts, workflows |
| [AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md) | The learner | Career roadmap and portfolio phases |
| [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md) | Microsoft Copilot | Portable paste for continuing a lesson |
| [My Learning Progress](#my-learning-progress) | Learner | Generated current position, pause state, and next action |
| [Microsoft 365 Copilot: Learning Commands](#microsoft-365-copilot-learning-commands) | Learner | Natural-language Copilot commands and checkpoint workflow |

Public learning pages: [https://shemaiahcox.github.io/learning-plan/](https://shemaiahcox.github.io/learning-plan/)

---

## 1. Project overview

The learning platform supports interactive software-engineering study with Microsoft 365 Copilot, then records the result in Git.

| Piece | Role |
| --- | --- |
| Curriculum | Hierarchical topics in [Curriculum-Master-Index.md](Curriculum-Master-Index.md). A **leaf** such as `1.6.3` is the completion and retention unit. An official **subtopic** such as `1.6.3.6` sits beneath that leaf and completes independently. |
| Career roadmap | [AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md). Portfolio phases, builds, and evidence. It does not store curriculum ticks. |
| Retention | Option B v2 spaced repetition in [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md) and [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md). |
| Copilot tutoring | Everyday paste: [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md). Full audit snapshot: [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md). |
| JSON checkpoints | Copilot emits one consolidated checkpoint. Cursor imports it with `curriculum_retention.py checkpoint`. |
| GitHub Pages | Read-only HTML for learning progress, Copilot commands, the session context, this Learning Guide, the Master Index, retention tracker, and career roadmap. |

GitHub is the source of truth. Generated Copilot files and Pages HTML are snapshots. Pushing to `main` can publish Pages; it does not apply lesson checkpoints by itself.

### Hierarchical curriculum

`Curriculum-Master-Index.md` is the authoritative curriculum hierarchy.

1. **Parent leaves versus official subtopics.** A leaf such as `1.6.3` Classes is the completion and retention unit. An official numbered subtopic such as `1.6.3.6` Class Inheritance Using extends sits beneath that leaf.
2. **Independent subtopic completion.** Each official subtopic has its own Master Index tick. Completing a subtopic does not tick the parent leaf.
3. **Parent-leaf completion.** A parent leaf may be marked complete only when every recorded official subtopic is complete, overall understanding has been demonstrated, supporting assessment evidence exists, and the completion checkpoint passes validation.
4. **Retention eligibility.** The primary tracker assesses completed Master Index leaves only. Nested subtopics are not added to the assessments array.
5. **Automatic next-lesson identification.** After a successful import, the next official lesson is the next incomplete official subtopic of the current leaf in numeric order, provided its REQUIRED prerequisites are satisfied. RECOMMENDED and PREVIEW references do not block. If the next incomplete lesson is blocked, the current position is preserved and the unmet REQUIRED prerequisite is reported. If none is recorded, `next_lesson_id` stays null and `next_lesson_status` stays `not_determined`.
6. **Unnumbered activity history.** Completed unnumbered activities stay in `CURRICULUM_ACTIVITY_HISTORY.json`. They are not converted into official numbered subtopics.
7. **Recent activity visibility.** Generated Copilot session context lists the three most recently completed unnumbered activities from activity history, newest first.
8. **Automatic context regeneration.** Checkpoint import, `sync`, `assess`, `lesson`, and `session` regenerate session state, both Copilot contexts, the dashboard, and the resume prompt.
9. **Pause and resume.** Pause records unfinished numbered or unnumbered work. Resume restores that exact stop point. Pause does not complete a subtopic or a parent leaf.
10. **Option B v2 compatibility.** Existing `COMPLETION`, `REVIEW`, `PAUSE`, and `END_OF_SESSION` checkpoints remain valid. No new external checkpoint fields were added.
11. **GitHub Pages.** The public dashboard shows the parent leaf, official subtopics, current position, next official lesson, and recent activities.
12. **Adding future official subtopics.** Add a verified hierarchical ID and title as a Master Index row beneath the parent leaf. Do not invent missing historical IDs.
13. **Unknown next lesson.** Leave the official next lesson null only when no official next lesson is determined. Copilot may propose a topic from verified material, but must not invent an ID or title.
14. **Generated Markdown.** Do not edit `COPILOT_SESSION_CONTEXT.md`, `COPILOT_LEARNING_CONTEXT.md`, `CURRICULUM_SESSION_STATE.md`, `LEARNING_PROGRESS.json`, or the README progress block by hand. Regenerate them from the authoritative records.

Historical records for `1.6.3` keep official IDs `1.6.3.6`–`1.6.3.11`. Titles and completion evidence for `1.6.3.1` through `1.6.3.5` are not present in the repository, so those IDs remain reserved and unused. Incomplete leaves now have official numbered subtopics, starting with `1.6.4`. Phase `12` is Go engineering: leaves `12.1`–`12.16` with official numbered subtopics, all starting incomplete. Study notes for those subtopics live in [CURRICULUM_GO.md](CURRICULUM_GO.md). Prerequisite edges live in `scripts/curriculum_prerequisite_spec.json`. Learning objectives, exercises, assessment criteria, and related concepts live in `scripts/curriculum_structure_spec.json`. The Master Index remains authoritative for official IDs, titles, and completion. Learning paths in [LEARNING_PATHS.md](LEARNING_PATHS.md) change teaching order only. Existing learners remain on the Legacy Master Index Path. New learners are recommended the Systems Engineering Path. The 25 reference-syllabus items under completed leaves `1.1`–`1.6.2` remain documentation-only and are not Master Index rows. Coverage is reported by `py scripts/curriculum_coverage.py report` and checked by `py scripts/curriculum_coverage.py validate`. Coverage measures structure, not learner completion. Go topics do not change the current learning position.

**Stored versus derived next lesson.** `CURRICULUM_LESSON_STATE.json` stores lesson continuation. After a checkpoint or lesson import, the supported refresh fills `next_lesson_id` from official Master Index subtopics when that next lesson is verified. If the current leaf is complete, the same refresh advances continuation to the next eligible leaf and its first incomplete official subtopic, provided REQUIRED prerequisites are satisfied. The last completed official lesson is preserved. If the next lesson is blocked, the current position is kept and the unmet REQUIRED prerequisite is reported. Generated session state, Copilot contexts, the learning-progress dashboard, and the resume prompt display that continuation. Do not invent a lesson ID or mark the next lesson complete.

---

## 2. Repository structure

There is no `CURRICULUM_SESSION_STATE.json`. Exact lesson position is stored in `CURRICULUM_LESSON_STATE.json`. Session state for tutors is the generated Markdown file `CURRICULUM_SESSION_STATE.md`.

### Authoritative source documents

| File | Responsibility |
| --- | --- |
| [Curriculum-Master-Index.md](Curriculum-Master-Index.md) | Topic IDs, completion `[x]` / `[ ]`, summaries, learning position, progress count |
| [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md) | Current mastery, scores, and next-review dates for completed leaves |
| [CURRICULUM_LESSON_STATE.json](CURRICULUM_LESSON_STATE.json) | Exact lesson inside the current leaf. Does not complete the parent leaf |
| [CURRICULUM_PATH_STATE.json](CURRICULUM_PATH_STATE.json) | Active learning path. Existing learners stay on the Legacy Master Index Path until they explicitly switch |
| [LEARNING_PATHS.md](LEARNING_PATHS.md) | Learning-path catalog, switching rules, and Legacy versus Systems/Go/AI/PHP order |
| [CURRICULUM_PAUSE_STATE.json](CURRICULUM_PAUSE_STATE.json) | Pause/resume context: concepts covered, unanswered exercises, misconceptions, next teaching action |
| [CURRICULUM_ACTIVITY_HISTORY.json](CURRICULUM_ACTIVITY_HISTORY.json) | Completed unnumbered learning activities. Internal activity IDs are not official lesson IDs |
| [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md) | Permanent Option B teaching workflow |
| [CURRICULUM_COVERAGE_REPORT.md](CURRICULUM_COVERAGE_REPORT.md) | Generated curriculum-structure coverage report. Not a learner-progress record |
| [AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md) | Career roadmap. Former repository `README.md`. Content was preserved on rename |

### Historical records

| File | Responsibility |
| --- | --- |
| [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md) | Append-only assessment history. Do not edit or delete past entries |

### Generated outputs

| File | Responsibility |
| --- | --- |
| [CURRICULUM_SESSION_STATE.md](CURRICULUM_SESSION_STATE.md) | Regenerated session snapshot. Do not edit by hand |
| [scripts/curriculum_structure_spec.json](scripts/curriculum_structure_spec.json) | Learning objectives, exercises, assessment criteria, and related concepts |
| [scripts/curriculum_coverage.py](scripts/curriculum_coverage.py) | Coverage report, structural validation, and integrity checks |
| [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md) | Compact Copilot paste. Portable snapshot, not the historical record |
| [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md) | Full Copilot snapshot, including curriculum and history |
| [LEARNING_PROGRESS.json](LEARNING_PROGRESS.json) | Generated dashboard snapshot. Not a source of truth |
| [RESUME_PROMPT.md](RESUME_PROMPT.md) | Generated short continuation prompt for an existing Copilot conversation |
| `pages_build/` | Local/CI HTML output. Ignored by Git |

### Automation, configuration, and supporting docs

| Path | Responsibility |
| --- | --- |
| `scripts/` | Retention CLI, context generator, Pages builder, tests |
| `pages/` | Pages CSS and copy-button JavaScript |
| `.github/workflows/pages.yml` | Build and deploy GitHub Pages |
| `.cursor/rules/` | Cursor rules for retention, handoff, and Master Index commit reconciliation |
| [LEARNING-PLAN-SCAN.md](LEARNING-PLAN-SCAN.md) | Monthly advisory audit brief for the career roadmap |
| [devpulse-agent.md](devpulse-agent.md) | Daily Slack refresher brief. Not published on Pages |
| [requirements-pages.txt](requirements-pages.txt) | Pages build dependency: `markdown>=3.5,<4` |
| `.markdownlint.jsonc` | Markdown lint settings |
| `.gitignore` | Local caches, virtualenvs, env files, and `pages_build/` |

`scripts/curriculum_retention.py` and `scripts/generate_copilot_context.py` use the Python standard library only. The Pages builder also needs the `markdown` package.

---

## 3. System architecture

```
Curriculum
    |
Interactive lesson
    |
Assessment
    |
JSON checkpoint
    |
Cursor / Python checkpoint processor
    |
Curriculum and retention updates
    |
Generated Copilot session context
    |
Next learning session
```

| Step | Automatic? | What actually happens |
| --- | --- | --- |
| Copilot lesson | Manual start | Learner pastes `COPILOT_SESSION_CONTEXT.md` and says `Continue` |
| Assessment and checkpoint JSON | Copilot, during the lesson | Copilot writes completion, pause, review, and `lesson_progress` JSON |
| Apply checkpoint | Manual | Learner pastes the handoff into Cursor. Cursor validates and runs the scripts |
| Master Index tick | Manual / Cursor, only when a **leaf** is complete | `curriculum_retention.py` does **not** tick Master Index rows |
| `sync`, `assess`, `lesson`, `session` | Scripted after Cursor starts them | Updates tracker, log, lesson JSON, and generated session files |
| Context regeneration | Scripted | `generate_copilot_context.py` rewrites both Copilot Markdown files, `LEARNING_PROGRESS.json`, and the README progress block |
| Git commit / push | Manual | Only when the learner asks |
| GitHub Pages | Automatic after a matching push to `main` | Workflow rebuilds and deploys the public site |

A completed sublesson never completes the parent Master Index leaf. Parent completion requires every recorded official subtopic to be complete, demonstrated understanding, supporting assessment evidence, and a valid completion checkpoint.

---

## 4. Getting started

### Prerequisites

- Git
- Python 3.12 or later. GitHub Pages CI uses 3.12. Local `py` on this Windows machine currently reports 3.14.
- For Pages builds: the `markdown` package from `requirements-pages.txt`

No application virtualenv is required. Retention and context generation use the standard library.

### Optional virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements-pages.txt
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-pages.txt
```

### Everyday commands

From the repository root.

Windows PowerShell:

```powershell
py scripts/curriculum_retention.py session
py scripts/curriculum_retention.py checkpoint --check path/to/checkpoint.json
py scripts/curriculum_retention.py checkpoint path/to/checkpoint.json
py scripts/generate_copilot_context.py
py scripts/generate_copilot_context.py --check
py scripts/curriculum_coverage.py report
py scripts/curriculum_coverage.py validate
py scripts/build_curriculum_site.py --output pages_build
```

Linux/macOS:

```bash
python3 scripts/curriculum_retention.py session
python3 scripts/curriculum_retention.py checkpoint --check path/to/checkpoint.json
python3 scripts/curriculum_retention.py checkpoint path/to/checkpoint.json
python3 scripts/generate_copilot_context.py
python3 scripts/generate_copilot_context.py --check
python3 scripts/curriculum_coverage.py report
python3 scripts/curriculum_coverage.py validate
python3 scripts/build_curriculum_site.py --output pages_build
```

`session`, `sync`, `assess`, `lesson`, and `checkpoint` also regenerate `CURRICULUM_SESSION_STATE.md`, `COPILOT_SESSION_CONTEXT.md`, `COPILOT_LEARNING_CONTEXT.md`, `LEARNING_PROGRESS.json`, and the README progress block.

There is no separate initial configuration file. The scripts read the Markdown and JSON records in the repository root.

---

## Microsoft 365 Copilot: Learning Commands

These are **natural-language instructions to Microsoft 365 Copilot**. They are not terminal commands, and they are not Git or Python commands.

For a **new** Copilot conversation, paste the latest [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md) first, or use **Copy Copilot Context** on GitHub Pages. That full context is required because a new conversation has no saved learning position, retention priorities, pause record, or teaching protocol.

For an **existing** conversation that already contains the latest context, use **Copy Resume Prompt**. The resume prompt is a short continuation instruction. It does not restore the complete learning history, so it is not enough to start a new conversation.

Then use one of these phrases:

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
| Start roadmap | Open the current incomplete roadmap phase. |
| Start roadmap phase N | Open the requested roadmap phase. |
| Continue roadmap | Resume the current roadmap activity. |
| Roadmap recommendations | Show supporting curriculum for the current roadmap phase. |

`Continue my curriculum` follows the same resume rules as `Continue`.

### Curriculum Learning Mode and Roadmap Learning Mode

Paste the latest `COPILOT_SESSION_CONTEXT.md` into a new Copilot conversation. That file is a generated snapshot. Copilot does not need live GitHub access during the session. The repository remains the source of truth.

Curriculum Learning Mode:

```text
Continue my curriculum
```

Roadmap Learning Mode:

```text
Start roadmap
Start roadmap phase 1
Continue roadmap
Roadmap recommendations
```

Roadmap commands do not change the current curriculum lesson or the active learning path. Curriculum completion does not tick roadmap items, and roadmap discussion does not tick Master Index leaves. Refresh the snapshot with `py scripts/generate_copilot_context.py` after repository progress changes. If the paste is missing **Roadmap learning state**, or the **Generated at** timestamp is old, generate a new snapshot before continuing.

Static Supporting Curriculum lists sit under each roadmap phase. Dynamic recommendations in the session context use the same Master Index IDs and then apply official completion, REQUIRED prerequisites, the active path, and due retention reviews.

### Manual Copilot checks

These transcripts describe expected Copilot behaviour from the pasted snapshot. They are not a record of an executed Copilot session.

1. Paste `COPILOT_SESSION_CONTEXT.md`, then say `Continue my curriculum`. Copilot should resume `1.6.4.1` Inheritance models and composition.
2. In a new conversation, paste the same snapshot and say `Start roadmap`. Copilot should open Phase 1 and name `Local setup scripts (shell)` as the next outstanding activity, without treating it as already in progress.
3. Say `Start roadmap phase 5`. Copilot should open Phase 5 and explain that earlier phases are still incomplete.
4. Say `Continue roadmap`. Copilot should resume the selected activity if one is recorded, otherwise the next outstanding activity.
5. Say `Roadmap recommendations`. Copilot should list Learn Now, Learn Alongside, and Learn Later lessons with Master Index IDs, completion, prerequisites, and whether each item is a new lesson or a retention review.
6. If the paste has no **Roadmap learning state** section, or **Generated at** is missing, Copilot should say the context is incomplete or stale and should not invent progress.

### Checkpoint workflow

1. Open Microsoft 365 Copilot.
2. In a new conversation, paste the latest `COPILOT_SESSION_CONTEXT.md`. In an existing conversation that already has that context, paste the resume prompt.
3. Say `Continue`.
4. Work through the interactive lesson.
5. Say `Pause` or `Stop` whenever needed.
6. Copy the single consolidated JSON checkpoint.
7. Paste the checkpoint into Cursor.
8. Ask Cursor to validate and import it.
9. Regenerate the Copilot context files.
10. Use the updated session context next time.

Cursor imports a checkpoint with:

```powershell
py scripts/curriculum_retention.py checkpoint --check path/to/checkpoint.json
py scripts/curriculum_retention.py checkpoint path/to/checkpoint.json
```

On Linux/macOS, use `python3` instead of `py`. After import, regenerate with `py scripts/generate_copilot_context.py` if Cursor did not already do so. Copy the new `COPILOT_SESSION_CONTEXT.md` for the next Copilot conversation.

### Checkpoint types

| Type | When Copilot generates it | What it records |
| --- | --- | --- |
| `REVIEW` | After spaced-repetition assessments | Scores for completed Master Index leaves only. |
| `COMPLETION` | After a numbered subtopic, unnumbered activity, or whole leaf is assessed complete | Completion evidence. Parent leaf ticks only when the whole leaf was demonstrated. |
| `PAUSE` | When the learner says Pause or Stop | Unfinished work, unanswered exercises, and the exact resume position. |
| `END_OF_SESSION` | When the session ends | Final learning position and outstanding work. |

Every checkpoint is one consolidated JSON object with `checkpoint_type`, `completion`, `assessments`, `lesson_progress`, and `pause_context` when applicable.

A **numbered lesson** has a hierarchical ID such as `1.6.3.6`. An **unnumbered learning activity** has a title and a null `lesson_id`. Completing an unnumbered activity does not create a numbered subtopic and does not complete the parent leaf.

`COMPLETION` may omit `pause_context`. When the last numbered lesson is `completed` and `pause_context` is omitted, Cursor clears the active pause. That is the correct handoff after a finished unnumbered activity. Include `activity_completion` so Cursor can store the completed activity title, concepts, and assessment evidence before the pause is cleared.

### Three progress types

The curriculum keeps three records separate:

1. **Official curriculum progress** lives in the Master Index and `CURRICULUM_LESSON_STATE.json`. It tracks leaf completion ticks and official numbered subtopics such as `1.6.3.6`.
2. **Learning activity progress** lives in `CURRICULUM_ACTIVITY_HISTORY.json`. It tracks completed unnumbered activities such as Getters, Setters and Private Fields.
3. **Knowledge retention** lives in `CURRICULUM_RETENTION.md` and `CURRICULUM_REVIEW_LOG.md`. It tracks assessment scores, weak areas, and spaced-repetition history for completed Master Index leaves.

Official numbered lessons and unnumbered activities are tracked separately. Completing an unnumbered activity does not create a numbered lesson and does not complete its parent Master Index leaf. The Master Index remains authoritative for official leaf completion.

An unnumbered activity is recorded when a `COMPLETION` checkpoint includes `activity_completion`, or when Cursor can recover the activity title from an active unnumbered pause. Cursor writes that history record before it clears the pause. If history persistence fails, the pause stays in place so the learning evidence is not lost.

Completed activities remain visible after the pause is cleared. Activity history is not the pause record: pause state describes unfinished work, while activity history describes finished unnumbered work. Activity history is also not retention history: a 6/6 activity assessment is stored with the activity, and a Master Index leaf review is stored only after that leaf is complete and `sync` has run.

Re-importing the same activity completion does not create a duplicate record. Cursor uses a stable internal `act-` identifier derived from the parent module and activity title. That identifier is never presented as an official lesson ID, and it is never added to the Master Index.

After a successful import, Cursor regenerates `CURRICULUM_SESSION_STATE.md`, both Copilot context files, `LEARNING_PROGRESS.json`, `RESUME_PROMPT.md`, and the README dashboard. Activity summaries in those files are generated automatically from `CURRICULUM_ACTIVITY_HISTORY.json`. `COPILOT_SESSION_CONTEXT.md` shows the three most recently completed unnumbered activities, including title, parent leaf, date, status, recorded scores, classification, and concepts. Copilot should consult that recent-activity list before teaching a new activity, so finished work is not repeated. GitHub Pages rebuilds from the published files after the Pages workflow succeeds and shows the current activity, the last completed activity, and the latest five completed activities. The workflow does not require manual edits to generated Markdown files.

`PAUSE` preserves unfinished work with importer field names: `unanswered_exercises`, `misconceptions`, `assessment_evidence`, and `next_teaching_action`. Dashboard labels such as Outstanding exercises are display text only.

Copilot obtains the JSON schema from the generated **Option B v2: Checkpoint JSON Schema and Validation Rules** section in `COPILOT_SESSION_CONTEXT.md`. That section is produced from the importer constants and validation rules. Cursor validates with `checkpoint --check`, then imports. After import, `generate_copilot_context.py` refreshes both Copilot files, the dashboard snapshot, and the resume prompt. Schema consistency is tested by validating the documented examples against the importer and by failing if required fields disappear or unsupported fields appear.

### Pause and resume

A `PAUSE` checkpoint preserves:

- Current module and subtopic.
- Completion status (`in_progress` or `completed`).
- Concepts already covered.
- Unanswered exercises.
- Misconceptions requiring reinforcement.
- Exact next teaching action.

A pause can happen during an unnumbered activity. In that case `pause_context.lesson_id` is null, `pause_context.lesson_title` stores the activity title, and `lesson_status` stays `in_progress`. The last completed official lesson stays in `lesson_progress.last_lesson_id`. The next official lesson stays null until it is verified and selected. The parent Master Index leaf stays incomplete until the whole leaf is assessed. Resume restores the unfinished activity. A checkpoint must not invent a lesson ID. `END_OF_SESSION` follows the same null-ID rule when an unnumbered activity is unfinished. Null `lesson_id` is valid only when the next official lesson is still undetermined. A numbered `lesson_id` must still be a real Master Index leaf or a hierarchical sublesson of the current module.

Pausing does **not** mark a lesson complete. An unfinished subtopic stays `in_progress`. If no subtopic has started, the last completed subtopic is preserved and the next subtopic stays undetermined. Cursor stores that pause record in [CURRICULUM_PAUSE_STATE.json](CURRICULUM_PAUSE_STATE.json). After Cursor imports the checkpoint, it regenerates `LEARNING_PROGRESS.json` and [RESUME_PROMPT.md](RESUME_PROMPT.md) from the saved lesson and pause records. The resume prompt then includes the current module, selected topic when one is recorded, lesson status, and exact stopping point. If no next topic is selected, the prompt stays generic and does not invent a lesson ID or title.

Cursor saves progress by validating the checkpoint, writing lesson state, pause state, retention records, and Master Index ticks only when justified, then regenerating the Copilot context files and the resume prompt. GitHub remains the source of truth after those files are committed.

Example: the recorded lesson is `1.6.3.6` Class Inheritance Using extends, completed, and the next subtopic is not determined. Saying `Pause` keeps that last completed subtopic, leaves the next subtopic undetermined, and does not tick `1.6.3` Classes. Saying `Continue` later resumes from that saved stop point. If a later pause happens mid-subtopic, the unfinished exercises stay in the pause record and `Continue` resumes those exercises instead of repeating completed material.

### Important rules

- GitHub is the source of truth. Generated Copilot files are snapshots.
- Copilot generates checkpoints. Cursor validates and applies them.
- Only assessed learning can be marked complete.
- Completed subtopics do not automatically complete their parent Master Index leaf.
- Retention assessments use separate completed-leaf topic IDs. They never tick or untick Master Index rows.

---

## 5. Copilot learning workflow

Option B v2 is the retention protocol. Copilot scores only completed Master Index leaves, using recall, technical reasoning, and practical application from 0 to 2. A total exists only when all three dimensions are scored. Completing a sublesson does not complete the parent leaf. Full teaching rules live in [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md) and are also embedded in the compact session context.

1. **Start a new conversation.** Open the latest [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md) from `main`, or use **Copy Copilot Context** on [GitHub Pages](https://shemaiahcox.github.io/learning-plan/) only after that workflow has published the same generated file. The Pages button prefixes the clipboard with `Continue`. A new conversation needs this full context.
2. **Copy** the complete generated session context. Do not paste a hand-edited copy or an outdated saved snapshot. Check **Generated at** if the pasted activity list looks stale.
3. **Paste** it into a new Microsoft 365 Copilot conversation.
4. **Say** `Continue` or `Continue my curriculum`. To continue an existing conversation that already has the latest context, use **Copy Resume Prompt** instead of pasting the full context again.
5. **Resume** the recorded subtopic from `CURRICULUM_LESSON_STATE.json`. If the next subtopic is unknown, Copilot must leave it `not_determined` and must not invent an ID.
6. **Complete assessments** from observed answers only.
7. **Generate completion JSON** at the end of a subtopic or leaf. `mark_complete` is true only when the whole leaf was demonstrated.
8. **Pause or stop** with a `PAUSE` checkpoint if the lesson stops early. Unfinished work stays `in_progress`. Record concepts covered, unanswered exercises, misconceptions, and the next teaching action in `pause_context`.
9. **End the session** with an `END_OF_SESSION` checkpoint. Unknown next lesson stays `null` / `not_determined`.
10. **Apply checkpoints through Cursor** by pasting Copilot’s consolidated JSON. Cursor runs `checkpoint --check`, then `checkpoint`. Copilot produces checkpoints; Cursor applies them.
11. **Regenerate** with `py scripts/generate_copilot_context.py`, then copy the new session context for the next lesson.

If the pasted snapshot conflicts with the repository files, GitHub wins.

---

## 6. JSON checkpoint processing

Microsoft 365 Copilot produces checkpoints. Cursor applies them. The preferred import command is:

```text
py scripts/curriculum_retention.py checkpoint --check path/to/checkpoint.json
py scripts/curriculum_retention.py checkpoint path/to/checkpoint.json
```

`checkpoint --check` validates and does not write. `checkpoint` accepts the consolidated JSON, extracts `completion`, `assessments`, and `lesson_progress`, persists `pause_context` when present, ticks the Master Index only when justified, skips duplicate assessments, and regenerates session files. Do not pass `checkpoint_type` or `pause_context` to `lesson` or `assess`.

The lower-level CLI remains:

```text
py scripts/curriculum_retention.py sync
py scripts/curriculum_retention.py session
py scripts/curriculum_retention.py assess [file]
py scripts/curriculum_retention.py lesson [file]
py scripts/curriculum_retention.py lesson --check [file]
```

`checkpoint`, `assess`, and `lesson` read stdin when no file is given.

Supported `checkpoint_type` values: `REVIEW`, `COMPLETION`, `PAUSE`, `END_OF_SESSION`.

### COMPLETION

Copilot emits a `completion` object. Cursor ticks the Master Index leaf only when `mark_complete` is true and understanding of that leaf was demonstrated. Then Cursor writes the summary, reconciles learning position, and runs `sync`.

```json
{
  "completion": {
    "topic_id": "1.6.3",
    "mark_complete": false,
    "summary": null,
    "evidence": "Observed assessment evidence"
  }
}
```

Required in practice: `topic_id`, `mark_complete`. When `mark_complete` is true, `summary` is one short sentence. When it is false, `summary` is null. The Python retention CLI does not apply this object.

### PAUSE

A pause uses `lesson_progress`. Validate first, then store:

```powershell
py scripts/curriculum_retention.py lesson --check path/to/lesson_progress.json
py scripts/curriculum_retention.py lesson path/to/lesson_progress.json
```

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

Required `lesson_progress` fields:

- `module_id`: a Master Index leaf
- `last_lesson_id`, `last_lesson_title`
- `last_lesson_status`: `completed` or `in_progress`
- `next_lesson_id`: a real ID, or `null`
- `next_lesson_title`: required when a next ID is named; must be `null` when the next ID is `null`
- `next_lesson_status`: `not_determined` when the next ID is `null`; otherwise `not_started` or `in_progress`
- `last_session_date`: `YYYY-MM-DD`

A bare object with `module_id` is also accepted. Parent groupings such as `1.6` are rejected. `lesson` does not change Master Index ticks, scores, or the review log.

### REVIEW

Pass only completed-leaf assessments to `assess`. Do not pass `lesson_progress` to `assess`. Skip `assess` when `assessments` is empty.

```json
{
  "assessments": [
    {
      "topic_id": "1.3",
      "reviewed_at": "2026-12-21",
      "recall": 2,
      "technical_reasoning": 2,
      "practical_application": 2,
      "source": "copilot",
      "notes": "Observed assessment evidence"
    }
  ]
}
```

| Field | Required | Notes |
| --- | --- | --- |
| `topic_id` | Yes | Must be a completed Master Index leaf |
| `reviewed_at` | No | Defaults to today if omitted. Uses the first 10 characters |
| `recall`, `technical_reasoning`, `practical_application` | At least one | Integers 0–2. Omit an untested dimension |
| `source` | No | Defaults to `copilot` |
| `notes` | No | Stored in the review log when present |

A payload may also be a JSON list of those assessment objects.

Scoring:

- All three dimensions present: total 0–6. `0–2` needs reinforcement, `3–4` developing, `5–6` strong.
- One or two dimensions: mastery `incomplete`, no total, next review in 1 day.
- Strong reviews increase consecutive strong and lengthen the interval: 7, 14, 30, then 60 days.

`assess` validates each `topic_id` against completed leaves, appends one review-log block per item, rewrites the tracker tables, then regenerates session state and both Copilot contexts.

A newly completed leaf can be assessed only after it is `[x]` and `sync` has run. Copilot puts that review in `pending_after_sync`. The `assess` command does not read `pending_after_sync`; Cursor must apply those items after `sync`.

### Duplicate checkpoints and errors

`checkpoint` and `assess` skip an assessment when the review log already contains the same topic, date, scores, source, and notes. Re-importing the same checkpoint does not append a second copy.

`lesson` overwrites `CURRICULUM_LESSON_STATE.json` with the new validated record. `checkpoint` also writes `CURRICULUM_PAUSE_STATE.json` when `pause_context` is present, and writes `CURRICULUM_ACTIVITY_HISTORY.json` when a completed unnumbered activity is identified. Duplicate activity imports are skipped.

Invalid `topic_id` values fail `assess` with a non-zero exit. Invalid lesson JSON fails `lesson --check` and does not write. `assess` currently lets invalid JSON raise `json.loads` errors rather than a custom message.

Do not hand-edit tracker scores or historical review-log entries.

---

## 7. Session context generation

`scripts/generate_copilot_context.py` writes both:

- `COPILOT_LEARNING_CONTEXT.md`
- `COPILOT_SESSION_CONTEXT.md`

Source files:

- `Curriculum-Master-Index.md`
- `CURRICULUM_RETENTION.md`
- `CURRICULUM_REVIEW_LOG.md`
- `CURRICULUM_SESSION_STATE.md`
- `CURRICULUM_TUTOR_PROTOCOL.md`
- `CURRICULUM_LESSON_STATE.json`
- `CURRICULUM_PAUSE_STATE.json`
- `CURRICULUM_ACTIVITY_HISTORY.json`

Learning position comes from the Master Index. Exact lesson position comes from the lesson JSON. Retention priorities come from the tracker and review log. The generator uses the session-state `Generated at` timestamp as the as-of date.

Assessments appear as latest results, weak areas, and recent evidence. Review selection prefers overdue, weak, incomplete, developing, due unassessed, other due, then upcoming reviews, with caps in the generator.

Regenerate after:

- Master Index completion changes, after `sync`
- `assess` or `lesson` if those commands did not already regenerate
- Tutor protocol or other fingerprint source edits
- `py scripts/generate_copilot_context.py --check` reporting a stale file

Verify:

```powershell
py scripts/generate_copilot_context.py --check
```

The session context is a portable snapshot. It is not the authoritative historical record. Outstanding exercises, concepts covered, misconceptions, and the next teaching action come from `CURRICULUM_PAUSE_STATE.json`. The last completed unnumbered activity comes from `CURRICULUM_ACTIVITY_HISTORY.json`. The compact session context includes only the latest relevant activity records. The full learning context may include more activity detail.

Optional generator flags:

```text
py scripts/generate_copilot_context.py --check
py scripts/generate_copilot_context.py --output path/to/COPILOT_LEARNING_CONTEXT.md
```

If `--output` is not the default full-context path, the compact file is written beside it as `COPILOT_SESSION_CONTEXT.md`.

---

## 8. GitHub Pages

Website: [https://shemaiahcox.github.io/learning-plan/index.html](https://shemaiahcox.github.io/learning-plan/index.html)

The homepage uses this order:

1. My Learning Progress
2. Copilot Commands
3. Copilot Session Context
4. Learning Guide (README)
5. Curriculum Master Index
6. Curriculum Retention Tracker
7. AI Software Systems Engineer Roadmap (`AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md`)

**Copy Copilot Context** is the action for a new conversation. It fetches the published `COPILOT_SESSION_CONTEXT.md`, prefixes the clipboard with `Continue`, and keeps the Markdown. That paste includes the saved learning position, retention priorities, pause context, recent completed activities, and next teaching action. If Pages still shows an older **Generated at** timestamp, copy `COPILOT_SESSION_CONTEXT.md` from `main` instead.

**Copy Resume Prompt** sits in My Learning Progress. It fetches the published [RESUME_PROMPT.md](RESUME_PROMPT.md) generated from the saved resume context. Use it only in an existing Copilot conversation that already has the latest learning context. The resume prompt alone cannot restore the complete learning history in a new conversation.

**Open Learning Guide** publishes this README through the same Markdown renderer used for the other documents. The Pages copy is generated from `README.md`; there is no second manually edited guide.

Progress on Pages comes from the same generated `LEARNING_PROGRESS.json` snapshot used by the README. The resume prompt is generated from the same lesson and pause records. Local edits are not visible on GitHub Pages until they are committed, pushed, and the Pages workflow finishes.

The career roadmap is published as its own page. Curriculum ticks and retention scores stay independent from roadmap checkboxes.

### Source files

- `scripts/build_curriculum_site.py`
- `pages/assets/site.css`
- `pages/assets/copy-context.js`
- `README.md`
- `LEARNING_PROGRESS.json`
- `RESUME_PROMPT.md`
- The curriculum Markdown sources above
- `requirements-pages.txt`

Other curriculum files remain in the repository. They are not linked from the public homepage.

### Local preview

```powershell
py -m pip install -r requirements-pages.txt
py scripts/generate_copilot_context.py --check
py scripts/build_curriculum_site.py --output pages_build
py -m http.server 8765 --directory pages_build
```

Then open `http://127.0.0.1:8765/index.html`.

Linux/macOS: use `python3` instead of `py`.

### Deployment

`.github/workflows/pages.yml` runs on pushes to `main` when watched curriculum, Pages, or script paths change, and on `workflow_dispatch`.

The workflow:

1. Checks out the repo
2. Sets up Python 3.12
3. Installs `requirements-pages.txt`
4. Runs `generate_copilot_context.py --check`
5. Builds `pages_build/`
6. Runs `python -m unittest discover -s scripts -p "test_*.py" -v`
7. Uploads and deploys the Pages artifact

A README, progress snapshot, Master Index, retention, session-context, roadmap, Pages asset, or listed script change can trigger this workflow.

### Pages troubleshooting

- Stale Copilot context: regenerate, commit, and push the generated files.
- Missing `markdown` package: install `requirements-pages.txt`.
- Copy button fails: confirm `COPILOT_SESSION_CONTEXT.md` and `RESUME_PROMPT.md` were published beside `index.html`.
- Old pages still visible: wait for the Pages workflow, then hard-refresh.

---

## 9. Testing

Run tests from the `scripts` directory so local imports resolve:

Windows PowerShell:

```powershell
cd scripts
py -m unittest test_copilot_context.py test_curriculum_retention.py test_curriculum_site.py test_session_context.py test_checkpoint.py test_checkpoint_schema.py -v
py -m unittest discover -p "test_*.py" -v
```

From the repository root, CI uses:

```powershell
py -m unittest discover -s scripts -p "test_*.py" -v
```

Linux/macOS: use `python3` instead of `py`.

| File | Covers |
| --- | --- |
| `test_curriculum_retention.py` | Session generation and Copilot instruction markers |
| `test_copilot_context.py` | Full context generation, assessment schema, lesson validation |
| `test_session_context.py` | Compact session context |
| `test_checkpoint.py` | Consolidated REVIEW, COMPLETION, PAUSE, and END_OF_SESSION imports |
| `test_activity_history.py` | Persistent unnumbered activity history, recent-three session context, and COMPLETION import regeneration |
| `test_checkpoint_schema.py` | Generated checkpoint schema docs, examples, and importer consistency |
| `test_learning_progress.py` | Dashboard data, README progress generation, and status labels |
| `test_curriculum_site.py` | Pages build, homepage section order, Learning Guide, copy buttons, roadmap page |

Expected result: `OK`. `test_curriculum_site.py` skips if `markdown` is not installed.

Some tests write generated session files or apply assessments against temporary copies. After a full test run, check `git status`. If `CURRICULUM_SESSION_STATE.md` only changed its generated timestamp, restore it unless you intended to regenerate session state.

These tests do not deploy Pages and do not talk to Microsoft Copilot.

---

## 10. Troubleshooting

**Python dependency errors.** Retention and context generation need only Python. Pages builds need `markdown`. Install with `py -m pip install -r requirements-pages.txt`. If `py` is missing on Linux/macOS, use `python3`.

**Invalid JSON checkpoints.** `lesson --check` reports validation errors. `assess` requires `topic_id` and at least the assessment object shape described above. Pretty-print the JSON and confirm it is not wrapped in extra commentary.

**Failed checkpoint validation.** Parent IDs such as `1.6`, incomplete leaves, invented next-lesson titles, and `module_id` / `assessment_scores` payloads are rejected. Use `assessments` with `topic_id`.

**Incorrect completion status.** Sublesson completion must not tick the parent leaf. Only a demonstrated leaf completion may change `[ ]` to `[x]`. Retention scores never change ticks.

**Missing retention history.** `sync` adds newly completed leaves. It does not recreate deleted review-log entries. Restore history from Git; do not invent scores.

**Outdated Copilot session context.** Run `py scripts/generate_copilot_context.py --check`. If it fails, regenerate and use the new file.

**Failed context generation.** The generator stops if a source file is missing, the tracker cannot be parsed, Option B is missing from the protocol, or lesson state does not match a Master Index leaf.

**GitHub Pages deployment failures.** Read the Actions log. Common causes: stale generated context, failing unit tests, or a missing Pages permission. The workflow must be allowed to deploy to the `github-pages` environment.

**Broken Markdown links.** After the roadmap rename, career-phase links should point at `AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md`, not the new technical README.

**Duplicate checkpoint submissions.** Re-importing the same consolidated checkpoint skips assessments already present in the review log. If history was duplicated before this change, restore from Git rather than editing the log by hand.

---

## 11. Maintenance

**Add curriculum topics** in `Curriculum-Master-Index.md` using the existing hierarchical IDs. Add an official numbered subtopic only with a verified ID and title, as a row beneath its parent leaf. Do not invent missing historical subtopics. After a new leaf is completed, run `sync`. Subtopic ticks do not enter the retention tracker.

**Preserve numbering.** Keep `Phase.Module.Submodule` IDs stable. Do not renumber completed topics.

**Update retention safely.** Use `assess`. Do not hand-edit tracker scores or past review-log sections.

**Modify tutor instructions** in `CURRICULUM_TUTOR_PROTOCOL.md`, then regenerate both Copilot contexts. Keep `COPILOT_SESSION_CONTEXT.md` focused on lesson continuity.

**Regenerate session context** with `py scripts/curriculum_retention.py session` or `py scripts/generate_copilot_context.py`.

**Modify scripts** in `scripts/`, then run the unit tests. Pages changes also need a local site build.

**Before committing,** run:

```powershell
py scripts/generate_copilot_context.py --check
cd scripts
py -m unittest discover -p "test_*.py" -v
```

Do not commit `pages_build/`, `.venv/`, or `__pycache__/`. Commit generated Copilot and session files when they change, because Copilot and Pages read them from Git.

Career-roadmap edits belong in [AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md). The monthly scan brief is [LEARNING-PLAN-SCAN.md](LEARNING-PLAN-SCAN.md).
