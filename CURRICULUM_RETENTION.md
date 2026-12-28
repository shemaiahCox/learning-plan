# Curriculum Retention Tracker (v1)

Persistent knowledge-retention companion to [Curriculum-Master-Index.md](Curriculum-Master-Index.md). Tracks **recall** of completed leaf topics only. **Never** changes Master Index completion status (`[x]` / `[ ]`) or the [AI Software Systems Engineer Roadmap](AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md) checkboxes.

**Tracked topics:** 11 (completed leaf topics from Master Index)

**Master Index file:** `Curriculum-Master-Index.md` (this repo uses kebab-case on disk; topic IDs are identical).

---

## Instructions for Microsoft Copilot — Option B

Use this file alone to start a new tutoring conversation when raw URLs or session state are unavailable. The **Tracker** and **Due for review** sections below hold revision scheduling and scores.

**Authority:** The retention tracker is authoritative for revision history. The Curriculum Master Index remains authoritative for topic completion and learning position.

**Preferred paste:** copy [COPILOT_SESSION_CONTEXT.md](COPILOT_SESSION_CONTEXT.md) into Microsoft 365 Copilot for an everyday lesson. [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md) remains the full snapshot, including the whole curriculum and review history. Regenerate both with `py scripts/generate_copilot_context.py`.

### When Shemaiah asks to continue a software engineering curriculum module

- Follow the Option B retention protocol.
- Preserve existing hierarchical module numbering.
- Identify the requested module and learning position (ask for [CURRICULUM_SESSION_STATE.md](CURRICULUM_SESSION_STATE.md) or the [Learning position](Curriculum-Master-Index.md#learning-position) table in the Master Index if not stated).
- Provide a brief, skippable refresher of related concepts.
- Select **2–3 historical revision topics** from completed modules, including **unrelated** subjects.
- Prioritise **overdue** topics (see **Due for review**), **weak** areas (`needs_reinforcement`, `developing`), and **spaced repetition**.
- Teach step by step using practical examples.
- Allow Shemaiah to answer before revealing solutions.
- Correct misconceptions carefully.
- Do not repeat completed lesson sections unnecessarily.

### After assessments

- Score **recall** from 0–2.
- Score **technical reasoning** from 0–2.
- Score **practical application** from 0–2.
- Only score dimensions actually tested.
- Never invent assessment results.
- Generate JSON compatible with `scripts/curriculum_retention.py assess` (see **Structured assessment** below).
- Never change completed curriculum statuses in the Master Index.

### Fallback

If this tracker does not contain sufficient information (for example, current or next module ID), ask Shemaiah for [CURRICULUM_SESSION_STATE.md](CURRICULUM_SESSION_STATE.md) or the relevant section of [Curriculum-Master-Index.md](Curriculum-Master-Index.md).

---

## Assessment model

Each review scores three dimensions (0–2 each):

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| **Recall** | Cannot retrieve core facts | Partial / hesitant | Clear, accurate recall |
| **Technical reasoning** | Cannot explain why | Gaps or hand-waving | Sound causal explanation |
| **Practical application** | Cannot apply | Applies with heavy prompting | Applies correctly in a realistic scenario |

**Total:** 0–6 only when **all three** dimensions are scored in the same review. Do not infer a total from a subset.

| Total | Classification | Mastery label |
| ---: | --- | --- |
| 0–2 | Needs reinforcement | `needs_reinforcement` |
| 3–4 | Developing | `developing` |
| 5–6 | Strong | `strong` |

**Initial state** for each completed topic: `not_assessed`, last review `—`, next review `—`, consecutive strong `0`, all dimension scores `—`.

`not_assessed` and any topic with no next review date (or next review on or before today) is **eligible for revision**.

---

## Review intervals

Intervals start from the **review date** (`reviewed_at`), using the classification from that review:

| Classification | Next review |
| --- | --- |
| Needs reinforcement | Next lesson; schedule **1 day** after `reviewed_at` |
| Developing | **3 days** after `reviewed_at` |
| Strong (1st consecutive strong) | **7 days** |
| Strong (2nd consecutive strong) | **14 days** |
| Strong (3rd consecutive strong) | **30 days** |
| Strong (4th or later consecutive strong) | **60 days** |

**Consecutive strong** increments only on a **complete** review classified `strong` (total 5–6). Any complete review that is `needs_reinforcement` or `developing` resets consecutive strong to `0`.

**Incomplete review** (one or two dimensions only): append to [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md), update scored dimensions in the tracker, set mastery to `incomplete`, leave **total** as `—`, schedule next review **1 day** after `reviewed_at`, and do **not** change consecutive strong.

---

## How to update

1. After a lesson or spaced review, record scores in the structured JSON format below (Microsoft Copilot, Cursor, or manual commit).
2. Validate each `topic_id` against completed leaf rows in the Master Index.
3. Append one log block per review to `CURRICULUM_REVIEW_LOG.md` (never edit or delete prior entries).
4. Update this file’s **Tracker** and **Due for review** sections.
5. Commit through the normal Git workflow. Retention performance does **not** untick or retick curriculum topics.

**CLI (optional):** from repo root,

```bash
py scripts/curriculum_retention.py checkpoint --check path/to/checkpoint.json
py scripts/curriculum_retention.py checkpoint path/to/checkpoint.json
py scripts/curriculum_retention.py sync
py scripts/curriculum_retention.py session
py scripts/curriculum_retention.py assess path/to/assessment.json
py scripts/curriculum_retention.py lesson path/to/lesson_progress.json
py scripts/generate_copilot_context.py
```

On Linux/macOS, use `python3` instead of `py`.

`sync` adds rows for newly completed Master Index topics without removing existing tracker rows. `lesson` stores exact lesson continuation in [CURRICULUM_LESSON_STATE.json](CURRICULUM_LESSON_STATE.json). It does not change Master Index ticks, tracker scores, or this review history. `checkpoint` imports one consolidated Copilot JSON object, stores pause context in [CURRICULUM_PAUSE_STATE.json](CURRICULUM_PAUSE_STATE.json), and skips duplicate assessments.

---

## Tracker

| Topic ID | Topic | Mastery | Last review | Next review | Consecutive strong | Recall | Technical reasoning | Practical application | Total |
| :--- | --- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `1.1` | Execution Contexts | strong | 2026-12-22 | 2026-12-29 | 1 | 2 | 2 | 2 | 6 |
| `1.2` | Scope & Lexical Scope | strong | 2026-12-26 | 2027-01-09 | 2 | 2 | 2 | 2 | 6 |
| `1.3` | Closures | strong | 2026-12-21 | 2026-12-28 | 1 | 2 | 2 | 2 | 6 |
| `1.4` | Objects & References | strong | 2026-12-26 | 2027-01-09 | 2 | 2 | 2 | 1 | 5 |
| `1.5.1` | Call Stack | strong | 2026-12-23 | 2026-12-30 | 1 | 2 | 2 | 1 | 5 |
| `1.5.2` | Event Loop | strong | 2026-12-26 | 2027-01-09 | 2 | 2 | 2 | 2 | 6 |
| `1.5.3` | Microtasks vs Macrotasks | strong | 2026-12-21 | 2026-12-28 | 1 | 2 | 2 | 1 | 5 |
| `1.5.4` | `this` Keyword | strong | 2026-12-22 | 2026-12-29 | 1 | 2 | 2 | 1 | 5 |
| `1.6.1` | Prototype Chain | strong | 2026-12-22 | 2026-12-29 | 1 | 2 | 2 | 2 | 6 |
| `1.6.2` | Constructors | strong | 2026-12-23 | 2026-12-30 | 1 | 2 | 2 | 2 | 6 |
| `1.6.3` | Classes | not_assessed | — | — | 0 | — | — | — | — |

---

## Due for review

| Topic ID | Topic | Mastery | Next review |
| :--- | --- | :--- | :--- |
| `1.3` | Closures | strong | 2026-12-28 |
| `1.5.3` | Microtasks vs Macrotasks | strong | 2026-12-28 |
| `1.6.3` | Classes | not_assessed | — |


---

## Structured assessment (Copilot / agents)

Reject updates when `topic_id` is missing, unknown, or not a **completed** leaf in the Master Index. Each dimension must be an integer 0–2 when present.

```json
{
  "assessments": [
    {
      "topic_id": "1.6.2",
      "reviewed_at": "2026-12-20",
      "recall": 2,
      "technical_reasoning": 1,
      "practical_application": 2,
      "source": "copilot",
      "notes": "Explained `new` and prototype binding; stumbled on `Object.create` edge case."
    }
  ]
}
```

Omit a dimension key (or set it to `null`) only for intentional **partial** reviews. Example partial payload:

```json
{
  "assessments": [
    {
      "topic_id": "1.3",
      "reviewed_at": "2026-12-20",
      "recall": 1,
      "technical_reasoning": 2,
      "source": "copilot"
    }
  ]
}
```

After a valid update: append to the review log, recalculate **next review**, refresh **Due for review**, and leave Master Index `[x]` rows unchanged.

---

## Review log

Historical reviews: [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md) (append-only).