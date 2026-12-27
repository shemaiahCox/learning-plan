# Curriculum session state

> **Auto-generated.** Regenerate with `py scripts/curriculum_retention.py session`. Do not edit by hand.

Copilot and tutors: start each lesson from this file. Teaching workflow: [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md).

**Retention protocol version:** Option B v2  
**Generated at:** 2026-12-27 18:31:07 UTC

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
| **Last completed lesson** | `1.6.3.7` Class declarations and constructors |
| **Last lesson status** | completed |
| **Next lesson** | `1.6.3.8` Instance methods and public fields (not_started) |
| **Last learning session** | 2026-12-26 |

---

## Official numbered subtopics

Generated from `Curriculum-Master-Index.md`. Subtopics complete independently. A completed subtopic does not complete the parent leaf. Unnumbered activities are listed separately and are not official subtopics.

### `1.6.3` Classes

Parent leaf status: incomplete.

| Status | Subtopic | Title |
| :---: | --- | --- |
| [x] | `1.6.3.6` | Class Inheritance Using extends |
| [x] | `1.6.3.7` | Class declarations and constructors |
| [ ] | `1.6.3.8` | Instance methods and public fields |
| [ ] | `1.6.3.9` | Getters, setters, and private fields |
| [ ] | `1.6.3.10` | Static methods and static properties |
| [ ] | `1.6.3.11` | Method overriding and super |

Reserved historical IDs `1.6.3.1`–`1.6.3.5` remain unused. They have no verified titles or completion and are not official rows.

Existing unnumbered activity evidence may support abbreviated teaching and targeted assessment for `1.6.3.7`–`1.6.3.11`. It does not complete those numbered lessons. Official completion requires demonstrated coverage and a valid COMPLETION checkpoint.

---

## Pause and resume context

Generated from `CURRICULUM_PAUSE_STATE.json`. This is the authoritative pause record. Copilot output is not stored until Cursor imports a checkpoint.

| Field | Value |
| --- | --- |
| **Paused** | no |
| **Checkpoint type** | — |
| **Paused at** | — |
| **Module** | `1.6.3` |
| **Lesson** | `1.6.3.7` Class declarations and constructors (completed) |
| **Last completed subtopic** | `1.6.3.7` Class declarations and constructors |
| **Last session date** | 2026-12-26 |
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

## Retention snapshot

| Metric | Count |
| --- | ---: |
| Tracked completed topics | 10 |
| Due for revision | 0 |
| Overdue for revision | 0 |
| Requiring reinforcement | 0 |
| Not yet assessed | 0 |
| **Last assessment date** | 2026-12-26 |

---

## Topics due for revision

Eligible today: `not_assessed`, no next-review date, or next review on or before today.

_None._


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

_None._


---

## Source files

| File | Role |
| --- | --- |
| [Curriculum-Master-Index.md](Curriculum-Master-Index.md) | Completion ticks and learning position |
| [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md) | Active retention tracker and scoring rules |
| [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md) | Append-only assessment history |
| [CURRICULUM_LESSON_STATE.json](CURRICULUM_LESSON_STATE.json) | Exact lesson continuation; does not change Master Index completion |
| [CURRICULUM_PAUSE_STATE.json](CURRICULUM_PAUSE_STATE.json) | Pause/resume context; does not change Master Index completion |
| [CURRICULUM_ACTIVITY_HISTORY.json](CURRICULUM_ACTIVITY_HISTORY.json) | Completed unnumbered learning activities; internal IDs are not official lesson IDs |
| [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md) | Option B tutor workflow for Copilot |
