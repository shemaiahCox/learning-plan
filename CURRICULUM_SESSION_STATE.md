# Curriculum session state

> **Auto-generated.** Regenerate with `py scripts/curriculum_retention.py session`. Do not edit by hand.

Copilot and tutors: start each lesson from this file. Teaching workflow: [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md).

**Retention protocol version:** Option B v2  
**Generated at:** 2026-12-23 12:39:23 UTC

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
| **Last learning session** | 2026-12-23 |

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

## Retention snapshot

| Metric | Count |
| --- | ---: |
| Tracked completed topics | 10 |
| Due for revision | 0 |
| Overdue for revision | 0 |
| Requiring reinforcement | 0 |
| Not yet assessed | 0 |
| **Last assessment date** | 2026-12-23 |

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
| [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md) | Option B tutor workflow for Copilot |
