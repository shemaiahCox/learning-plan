# Curriculum session state

> **Auto-generated.** Regenerate with `py scripts/curriculum_retention.py session`. Do not edit by hand.

Copilot and tutors: start each lesson from this file. Teaching workflow: [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md).

**Retention protocol version:** Option B v2  
**Generated at:** 2026-12-22 14:38:18 UTC

---

## Learning position

| Field | Value |
| --- | --- |
| **Current module** | `1.6.3` Classes |
| **Next module** | `1.6.3` Classes |
| **Last completed module** | `1.6.2` Constructors |
| **Total completed leaf topics** | 10 |

---

## Exact Lesson Continuation State

Generated from `CURRICULUM_LESSON_STATE.json`. Lesson position is separate from Master Index completion and retention scores. A completed lesson does not mark the parent module complete.

| Field | Value |
| --- | --- |
| **Current Master Index module** | `1.6.3` Classes |
| **Parent module complete** | no |
| **Last completed lesson** | `1.6.3.6` Class Inheritance Using extends |
| **Last lesson status** | completed |
| **Next lesson** | not determined |
| **Last learning session** | 2026-12-22 |

---

## Pause and resume context

Generated from `CURRICULUM_PAUSE_STATE.json`. This is the authoritative pause record. Copilot output is not stored until Cursor imports a checkpoint.

| Field | Value |
| --- | --- |
| **Paused** | no |
| **Checkpoint type** | — |
| **Paused at** | — |
| **Module** | `1.6.3` |
| **Lesson** | `1.6.3.6` Class Inheritance Using extends (completed) |
| **Last completed subtopic** | `1.6.3.6` Class Inheritance Using extends |
| **Last session date** | 2026-12-22 |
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

## Retention snapshot

| Metric | Count |
| --- | ---: |
| Tracked completed topics | 10 |
| Due for revision | 3 |
| Overdue for revision | 0 |
| Requiring reinforcement | 0 |
| Not yet assessed | 3 |
| **Last assessment date** | 2026-12-22 |

---

## Topics due for revision

Eligible today: `not_assessed`, no next-review date, or next review on or before today.

| Topic ID | Topic | Mastery | Next review |
| :--- | --- | :--- | :--- |
| `1.2` | Scope & Lexical Scope | not_assessed | — |
| `1.5.1` | Call Stack | not_assessed | — |
| `1.6.2` | Constructors | not_assessed | — |


---

## Topics overdue for revision

Scheduled next review **before** today (excludes never-scheduled `not_assessed`).

_None._


---

## Topics requiring reinforcement

Mastery `needs_reinforcement` from the latest complete assessment.

_None._


---

## Topics not yet assessed

Mastery `not_assessed` (retention not yet measured).

| Topic ID | Topic | Mastery | Next review |
| :--- | --- | :--- | :--- |
| `1.2` | Scope & Lexical Scope | not_assessed | — |
| `1.5.1` | Call Stack | not_assessed | — |
| `1.6.2` | Constructors | not_assessed | — |


---

## Source files

| File | Role |
| --- | --- |
| [Curriculum-Master-Index.md](Curriculum-Master-Index.md) | Completion ticks and learning position |
| [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md) | Active retention tracker and scoring rules |
| [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md) | Append-only assessment history |
| [CURRICULUM_LESSON_STATE.json](CURRICULUM_LESSON_STATE.json) | Exact lesson continuation; does not change Master Index completion |
| [CURRICULUM_PAUSE_STATE.json](CURRICULUM_PAUSE_STATE.json) | Pause/resume context; does not change Master Index completion |
| [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md) | Option B tutor workflow for Copilot |
