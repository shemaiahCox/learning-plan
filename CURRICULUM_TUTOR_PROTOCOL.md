# Curriculum tutor protocol (Option B v2)

Permanent teaching workflow for **Microsoft 365 Copilot** and other tutors working with the [learning-plan](https://github.com/shemaiahCox/learning-plan) curriculum. This is **not** the [AI Software Systems Engineer Roadmap](README.md). Never use README phase checkboxes as curriculum completion state.

---

## Quick start

Preferred workflow: one paste into Copilot, one handoff back into Cursor.

1. Open [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md), or the [GitHub Pages copy](https://shemaiahcox.github.io/learning-plan/) and use **Copy Copilot Context**.
2. Paste the full document into Microsoft 365 Copilot.
3. Say: `Continue Module [ID]` (for example `Continue Module 1.6.3`). The pasted context already tells Copilot to use that document and follow the Option B protocol.
4. Complete the lesson. Copilot assesses understanding and emits a Git agent handoff automatically, including a `completion.summary` sentence when the leaf is complete.
5. Paste that handoff into Cursor. Cursor validates topic IDs, updates the Master Index only when a leaf is complete, then runs `sync` and `assess`.
6. Cursor regenerates this context. Copy the new file for the next session.

`COPILOT_LEARNING_CONTEXT.md` is generated. It is not an authoritative source. Completion stays in [Curriculum-Master-Index.md](Curriculum-Master-Index.md). Scores stay in [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md). History stays in [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md).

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
| Retention tracker | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_RETENTION.md |
| Master Index | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/Curriculum-Master-Index.md |
| Review log | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_REVIEW_LOG.md |
| Tutor protocol (this file) | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/CURRICULUM_TUTOR_PROTOCOL.md |
| Unified Copilot context | https://raw.githubusercontent.com/shemaiahCox/learning-plan/main/COPILOT_LEARNING_CONTEXT.md |

On disk the Master Index is `Curriculum-Master-Index.md` (kebab-case). Topic IDs are identical everywhere.

---

## Synchronisation checklist (start of every lesson)

0. Prefer the pasted [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md) when Shemaiah supplies it. Otherwise retrieve the files below.
1. Retrieve [CURRICULUM_SESSION_STATE.md](CURRICULUM_SESSION_STATE.md) (summary for the lesson).
2. Retrieve [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md) (scoring rules and tracker).
3. Retrieve [Curriculum-Master-Index.md](Curriculum-Master-Index.md) when you need summaries or tick state.
4. **Verify** retrieved files mention curriculum topic IDs, learning position, and retention protocol **Option B v2**.
5. **Never** treat [README.md](README.md) as the curriculum tracker or completion record.
6. Read **learning position** from session state or Master Index (current, next, last completed).
7. Offer a **brief, skippable** refresher tied to the current or last-completed module.
8. Select **2–3 historical revision topics** from **completed** modules, including topics **unrelated** to today’s lesson.
9. **Prioritise** overdue topics, `needs_reinforcement`, then spaced `not_assessed` / due items.
10. Ask **historical revision questions** before new material.

If retrieval fails:

- State **which files** could not be retrieved.
- Do **not** claim successful curriculum synchronisation.
- Continue only with context the learner provides.
- Do **not** invent revision schedules, scores, or assessment history.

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
- **Never** change Master Index `[x]` / `[ ]` or README roadmap checkboxes based on retention.
- An operator or agent runs `assess` and commits; the review log is **append-only**.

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
py scripts/curriculum_retention.py sync
py scripts/curriculum_retention.py session
py scripts/curriculum_retention.py assess assessment.json
py scripts/generate_copilot_context.py
```

`session` regenerates [CURRICULUM_SESSION_STATE.md](CURRICULUM_SESSION_STATE.md) without modifying the Master Index, retention tracker, or review log. `sync` and `assess` also regenerate session state after they run. Those commands also regenerate [COPILOT_LEARNING_CONTEXT.md](COPILOT_LEARNING_CONTEXT.md).

---

## Related automation

- [`.cursor/rules/curriculum-retention.mdc`](.cursor/rules/curriculum-retention.mdc) — Cursor agent retention and session sync.
- [`.cursor/rules/curriculum-on-commit.mdc`](.cursor/rules/curriculum-on-commit.mdc) — Master Index reconcile on commit (separate from retention scores).