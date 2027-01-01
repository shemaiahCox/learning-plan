# Learning paths

The [Curriculum Master Index](Curriculum-Master-Index.md) is the authoritative catalog of topic IDs and completion ticks. Learning paths change teaching order only. They do not duplicate topics, completion records, retention history, or assessments.

## Catalog versus paths

| Concern | Source of truth |
| --- | --- |
| Topic identity, titles, ticks | `Curriculum-Master-Index.md` |
| Official numbered subtopics | Master Index rows beneath a leaf |
| Global REQUIRED / RECOMMENDED / PREVIEW edges | `scripts/curriculum_prerequisite_spec.json` |
| Teaching order | `scripts/curriculum_learning_paths.json` |
| Active path | `CURRICULUM_PATH_STATE.json` |
| Exact lesson continuation | `CURRICULUM_LESSON_STATE.json` |
| Retention and assessments | `CURRICULUM_RETENTION.md`, `CURRICULUM_REVIEW_LOG.md` |
| Roadmap checkboxes | `AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md` |

A topic keeps one permanent ID. The same leaf may appear in more than one path. Completing it once completes it everywhere.

## Path schema

Each path has:

- `path_id` — stable identifier
- `title` and `description`
- `sequence` — ordered Master Index leaf IDs used for progression
- `stages` — organizational labels, not new topic IDs
- `optional_topic_ids` — specialization topics that are not required to finish the path core
- `roadmap_milestones` — references only; roadmap completion stays independent

Progression units remain official leaves and their numbered subtopics. Path stages are not lessons.

## Available paths

| Path ID | Title | Role |
| --- | --- | --- |
| `legacy-master-index` | Legacy Master Index Path | Reproduces Master Index file order. Default for existing learners. |
| `systems-engineering` | Systems Engineering Path | Recommended default for new learners. Systems-first order. |
| `go-engineering` | Go Engineering Path | Go `12.x` first, then shared systems topics. |
| `ai-engineering` | AI Engineering Path | Python, data literacy, and existing AI leaves, plus REQUIRED supporting topics. |
| `php-engineering` | PHP Engineering Specialization | PHP `4.x` plus shared backend, SQL, architecture, testing, and cloud topics. |

New learners are recommended `systems-engineering`. Existing learners stay on `legacy-master-index` until they explicitly switch.

## Legacy progression

The Legacy Master Index Path walks domains `1` through `12` in file order. Current next-lesson behaviour for this repository remains:

- current leaf `1.6.4` Inheritance
- next official lesson `1.6.4.1` Inheritance models and composition

Missing path metadata is treated as Legacy.

## Systems Engineering Path

Conceptual stages:

1. Programming Foundations
2. Data Structures and Algorithms
3. Backend Engineering
4. Database Engineering
5. Software Architecture and Testing
6. Operating Systems and Networking
7. Distributed Systems
8. Cloud Engineering and DevOps
9. Data Literacy and Analytical Thinking
10. AI Engineering
11. Advanced System Design

Professional engineering is integrated through `10.x`. DSA starts after core JavaScript runtime topics (`1.1`–`1.6.2`) and does not wait for `1.6.3` Classes or `1.6.4` Inheritance.

The path does not include every PHP, Python, or Go leaf. It includes `4.1`–`4.5`, `4.7`, and `5.1`–`5.3`, `5.5`, `5.7`–`5.9` because later systems topics have global REQUIRED edges onto those leaves. Remaining language leaves stay optional specializations.

The Master Index has no dedicated operating-systems or computer-networking leaves. The closest existing topics are Docker, containers, and HTTP.

## Go Engineering Path

Go leaves `12.1`–`12.16` stay in official REQUIRED order. Shared topics from `2.x`, `3.x`, `6.x`, `7.x`, `8.x`, and `10.x` follow as recommended supporting work. PHP is not required to start Go lessons.

## AI Engineering Path

The path uses existing Python, data-literacy, SQL, backend, Azure, system-design, professional, and AI leaves. It does not invent missing classical machine-learning lessons. Closest existing coverage is statistics, probability, embeddings, and evaluation.

`9.1` LLM Fundamentals still requires `8.4` Azure Identity. Agent design still requires FastAPI and the PHP dependency-injection leaf demanded by the global REQUIRED graph.

## PHP specialization

`php-engineering` uses existing `4.x` leaves plus shared SQL, backend, architecture, testing, cloud, and professional topics. Go and AI paths do not require this specialization.

## Prerequisites

Global REQUIRED edges remain authoritative. Path order is a recommendation, not a new global blocker. A learner cannot bypass an unsatisfied REQUIRED prerequisite. RECOMMENDED and PREVIEW edges do not block.

If the next path topic is blocked, the current position is kept and the unmet prerequisites are reported. If a prerequisite leaf is outside the active path, the selector names that leaf and the safe route is to complete it. Prerequisites are never auto-completed.

## Active path and switching

Show status:

```bash
py scripts/curriculum_learning_paths.py status
```

Switch explicitly:

```bash
py scripts/curriculum_learning_paths.py switch systems-engineering
```

On switch:

1. Completion ticks stay unchanged.
2. Retention and assessment history stay unchanged.
3. Activity history stays unchanged.
4. If the current incomplete leaf belongs to the new path and is eligible, it is retained.
5. Otherwise the first eligible incomplete leaf on the new path is selected.
6. Completed topics are skipped.
7. Nothing is marked complete.
8. The active path is stored in `CURRICULUM_PATH_STATE.json`.

If no eligible lesson exists, the command reports that instead of inventing an ID.

## Option B v2 compatibility

Checkpoint type, assessment schema, retention scoring, pause handling, and lesson_progress fields are unchanged. Older checkpoints omit path metadata and keep the stored active path, which defaults to Legacy.

## Adding a future path

1. Add a new object to `scripts/curriculum_learning_paths.json` with a new `path_id`.
2. Reference existing Master Index leaf IDs only.
3. Keep `sequence` consistent with global REQUIRED order for leaves that appear on the path.
4. Run `py scripts/curriculum_learning_paths.py validate`.

Do not renumber Master Index topics to create a path.

## Rollback

1. Restore `CURRICULUM_PATH_STATE.json` to `legacy-master-index`.
2. Restore `CURRICULUM_LESSON_STATE.json` if a switch changed continuation.
3. Remove path catalog files only if reverting the whole feature.
4. Regenerate session context with `py scripts/curriculum_retention.py session`.

Do not reset Master Index ticks or rewrite retention history as part of rollback.
