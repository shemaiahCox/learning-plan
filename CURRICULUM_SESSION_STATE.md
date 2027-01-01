# Curriculum session state

> **Auto-generated.** Regenerate with `py scripts/curriculum_retention.py session`. Do not edit by hand.

Copilot and tutors: start each lesson from this file. Teaching workflow: [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md).

**Retention protocol version:** Option B v2  
**Generated at:** 2027-01-01 20:49:26 UTC

---

## Learning position

| Field | Value |
| --- | --- |
| **Current module** | `1.6.4` Inheritance |
| **Next module** | `1.6.4` Inheritance |
| **Last completed module** | `1.6.3` Classes |
| **Total completed leaf topics** | 11 |

---

## Exact Lesson Continuation State

Generated from `CURRICULUM_LESSON_STATE.json`. Lesson position is separate from Master Index completion and retention scores. A completed lesson does not mark the parent module complete.

| Field | Value |
| --- | --- |
| **Current Master Index module** | `1.6.4` Inheritance |
| **Parent module complete** | no |
| **Last completed lesson** | `1.6.3.11` Method overriding and super |
| **Last lesson status** | completed |
| **Next lesson** | `1.6.4.1` Inheritance models and composition (not_started) |
| **Last learning session** | 2026-12-28 |

---

## Learning path

Generated from `CURRICULUM_PATH_STATE.json` and `scripts/curriculum_learning_paths.json`. The Master Index remains authoritative for topic identity and completion. Existing learners stay on the Legacy Master Index Path unless they explicitly switch.

| Field | Value |
| --- | --- |
| **Active path** | `legacy-master-index` Legacy Master Index Path |
| **Recommended path for new learners** | `systems-engineering` |
| **Explicitly selected** | no |
| **Path selection reason** | retain_current |
| **Path-aware next lesson** | `1.6.4.1` Inheritance models and composition |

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

## Retention snapshot

| Metric | Count |
| --- | ---: |
| Tracked completed topics | 11 |
| Due for revision | 8 |
| Overdue for revision | 7 |
| Requiring reinforcement | 0 |
| Not yet assessed | 1 |
| **Last assessment date** | 2026-12-26 |

---

## Topics due for revision

Eligible today: `not_assessed`, no next-review date, or next review on or before today.

| Topic ID | Topic | Mastery | Next review |
| :--- | --- | :--- | :--- |
| `1.1` | Execution Contexts | strong | 2026-12-29 |
| `1.3` | Closures | strong | 2026-12-28 |
| `1.5.1` | Call Stack | strong | 2026-12-30 |
| `1.5.3` | Microtasks vs Macrotasks | strong | 2026-12-28 |
| `1.5.4` | `this` Keyword | strong | 2026-12-29 |
| `1.6.1` | Prototype Chain | strong | 2026-12-29 |
| `1.6.2` | Constructors | strong | 2026-12-30 |
| `1.6.3` | Classes | not_assessed | — |


---

## Topics overdue for revision

Scheduled next review **before** today (excludes never-scheduled `not_assessed`).

| Topic ID | Topic | Mastery | Next review |
| :--- | --- | :--- | :--- |
| `1.1` | Execution Contexts | strong | 2026-12-29 |
| `1.3` | Closures | strong | 2026-12-28 |
| `1.5.1` | Call Stack | strong | 2026-12-30 |
| `1.5.3` | Microtasks vs Macrotasks | strong | 2026-12-28 |
| `1.5.4` | `this` Keyword | strong | 2026-12-29 |
| `1.6.1` | Prototype Chain | strong | 2026-12-29 |
| `1.6.2` | Constructors | strong | 2026-12-30 |


---

## Topics requiring reinforcement

Mastery `needs_reinforcement` from the latest complete assessment.

_None._


---

## Topics not yet assessed

Mastery `not_assessed` (retention not yet measured).

| Topic ID | Topic | Mastery | Next review |
| :--- | --- | :--- | :--- |
| `1.6.3` | Classes | not_assessed | — |


---

## Source files

| File | Role |
| --- | --- |
| [Curriculum-Master-Index.md](Curriculum-Master-Index.md) | Completion ticks and learning position |
| [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md) | Active retention tracker and scoring rules |
| [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md) | Append-only assessment history |
| [CURRICULUM_LESSON_STATE.json](CURRICULUM_LESSON_STATE.json) | Exact lesson continuation; does not change Master Index completion |
| [CURRICULUM_PATH_STATE.json](CURRICULUM_PATH_STATE.json) | Active learning path; does not change Master Index completion |
| [CURRICULUM_PAUSE_STATE.json](CURRICULUM_PAUSE_STATE.json) | Pause/resume context; does not change Master Index completion |
| [CURRICULUM_ACTIVITY_HISTORY.json](CURRICULUM_ACTIVITY_HISTORY.json) | Completed unnumbered learning activities; internal IDs are not official lesson IDs |
| [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md) | Option B tutor workflow for Copilot |
