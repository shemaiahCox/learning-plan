#!/usr/bin/env python3
"""Generate COPILOT_LEARNING_CONTEXT.md from authoritative curriculum files.

This document is a paste-ready tutor context. It is not an authoritative source
of completion state, scores, or review history.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

import curriculum_retention as cr

REPO_ROOT = Path(__file__).resolve().parent.parent
MASTER = REPO_ROOT / "Curriculum-Master-Index.md"
RETENTION = REPO_ROOT / "CURRICULUM_RETENTION.md"
REVIEW_LOG = REPO_ROOT / "CURRICULUM_REVIEW_LOG.md"
SESSION_STATE = REPO_ROOT / "CURRICULUM_SESSION_STATE.md"
PROTOCOL = REPO_ROOT / "CURRICULUM_TUTOR_PROTOCOL.md"
OUTPUT = REPO_ROOT / "COPILOT_LEARNING_CONTEXT.md"

DIMENSIONS = ("recall", "technical_reasoning", "practical_application")
PHASE_HEADING_RE = re.compile(r"^## (\d+) — (.+)$")
STATUS_ROW_RE = re.compile(
    r"^\|\s*\[(?P<mark>[ xX])\]\s*\|\s*(?P<topic_cell>[^|]+)\|(?P<rest>.*)$"
)
TOPIC_CELL_RE = re.compile(r"`([^`]+)`\s*(.*)$")
LOG_HEADING_RE = re.compile(
    r"^## (?P<reviewed_at>\d{4}-\d{2}-\d{2}) — `(?P<topic_id>[^`]+)` (?P<name>.+)$"
)
SESSION_GENERATED_RE = re.compile(
    r"\*\*Generated at:\*\*\s*(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} UTC)"
)
PROGRESS_RE = re.compile(r"\*\*Progress:\*\*\s*(\d+)\s*topics completed")

def source_files() -> tuple[Path, ...]:
    return (MASTER, RETENTION, REVIEW_LOG, SESSION_STATE, PROTOCOL, cr.LESSON_STATE)


class ContextGenerationError(RuntimeError):
    """Raised when authoritative sources are missing or malformed."""


@dataclass
class MasterTopic:
    topic_id: str | None
    name: str
    completed: bool
    summary: str
    phase_id: str
    phase_title: str
    is_phase_complete: bool = False

    @property
    def is_leaf(self) -> bool:
        return bool(self.topic_id) and not self.is_phase_complete


@dataclass
class MasterIndex:
    progress: int | None
    current_module: str
    next_module: str
    last_completed: str
    phases: list[tuple[str, str, str]] = field(default_factory=list)
    topics: list[MasterTopic] = field(default_factory=list)

    @property
    def leaves(self) -> list[MasterTopic]:
        return [t for t in self.topics if t.is_leaf]

    @property
    def completed_leaves(self) -> list[MasterTopic]:
        return [t for t in self.leaves if t.completed]

    @property
    def leaf_ids(self) -> set[str]:
        return {t.topic_id for t in self.leaves if t.topic_id}

    @property
    def completed_leaf_ids(self) -> set[str]:
        return {t.topic_id for t in self.completed_leaves if t.topic_id}


@dataclass
class ReviewLogEntry:
    reviewed_at: str
    topic_id: str
    name: str
    fields: dict[str, str]


def _read_required(path: Path) -> str:
    if not path.is_file():
        raise ContextGenerationError(f"Required source file is missing: {path.name}")
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ContextGenerationError(f"Could not read {path.name}: {exc}") from exc


def parent_grouping_id(topic_id: str) -> str:
    parts = topic_id.split(".")
    if len(parts) <= 2:
        return parts[0]
    return ".".join(parts[:-1])


def parse_master_index(text: str | None = None) -> MasterIndex:
    raw = text if text is not None else _read_required(MASTER)
    progress_match = PROGRESS_RE.search(raw)
    position = cr.parse_master_learning_position() if text is None else _parse_position(raw)
    index = MasterIndex(
        progress=int(progress_match.group(1)) if progress_match else None,
        current_module=position.get("Current module", "—"),
        next_module=position.get("Next module", "—"),
        last_completed=position.get("Last completed module", "—"),
    )

    current_phase_id = ""
    current_phase_title = ""
    phase_notes: list[str] = []
    in_phase = False

    for line in raw.splitlines():
        heading = PHASE_HEADING_RE.match(line)
        if heading:
            if current_phase_id:
                index.phases.append(
                    (current_phase_id, current_phase_title, "\n".join(phase_notes).strip())
                )
            current_phase_id = heading.group(1)
            current_phase_title = heading.group(2).strip()
            phase_notes = []
            in_phase = True
            continue
        if line.startswith("## ") and in_phase:
            if current_phase_id:
                index.phases.append(
                    (current_phase_id, current_phase_title, "\n".join(phase_notes).strip())
                )
            in_phase = False
            current_phase_id = ""
            continue
        if not in_phase:
            continue
        row = STATUS_ROW_RE.match(line)
        if not row:
            stripped = line.strip()
            if stripped and not stripped.startswith("|") and not stripped.startswith("---"):
                phase_notes.append(stripped)
            continue
        topic_cell = row.group("topic_cell").strip()
        rest_cells = [c.strip() for c in row.group("rest").split("|")]
        summary = rest_cells[0] if rest_cells else "—"
        completed = row.group("mark").lower() == "x"
        if topic_cell.lower() == "phase complete":
            index.topics.append(
                MasterTopic(
                    topic_id=None,
                    name="Phase complete",
                    completed=completed,
                    summary=summary or "—",
                    phase_id=current_phase_id,
                    phase_title=current_phase_title,
                    is_phase_complete=True,
                )
            )
            continue
        topic_match = TOPIC_CELL_RE.match(topic_cell)
        if not topic_match:
            raise ContextGenerationError(
                f"Malformed Master Index topic cell in phase {current_phase_id}: {topic_cell}"
            )
        topic_id = topic_match.group(1).strip()
        name = topic_match.group(2).strip()
        if not re.match(r"^\d+(\.\d+)*$", topic_id) or not name:
            raise ContextGenerationError(
                f"Malformed Master Index topic in phase {current_phase_id}: {topic_cell}"
            )
        index.topics.append(
            MasterTopic(
                topic_id=topic_id,
                name=name,
                completed=completed,
                summary=summary or "—",
                phase_id=current_phase_id,
                phase_title=current_phase_title,
            )
        )

    if current_phase_id:
        index.phases.append(
            (current_phase_id, current_phase_title, "\n".join(phase_notes).strip())
        )

    if not index.leaves:
        raise ContextGenerationError("Master Index contains no leaf topics.")
    return index


def _parse_position(text: str) -> dict[str, str]:
    fields = ("Current module", "Next module", "Last completed module")
    out: dict[str, str] = {}
    for label in fields:
        pat = rf"\*\*{re.escape(label)}\*\*\s*\|\s*`([^`]+)`\s*([^|\n]+)"
        match = re.search(pat, text)
        if match:
            out[label] = f"`{match.group(1).strip()}` {match.group(2).strip()}"
        else:
            out[label] = "—"
    return out


def parse_review_log(text: str | None = None) -> list[ReviewLogEntry]:
    raw = text if text is not None else _read_required(REVIEW_LOG)
    if "_No reviews recorded yet._" in raw and not LOG_HEADING_RE.search(raw):
        return []
    entries: list[ReviewLogEntry] = []
    current: ReviewLogEntry | None = None
    for line in raw.splitlines():
        heading = LOG_HEADING_RE.match(line)
        if heading:
            current = ReviewLogEntry(
                reviewed_at=heading.group("reviewed_at"),
                topic_id=heading.group("topic_id"),
                name=heading.group("name").strip(),
                fields={},
            )
            entries.append(current)
            continue
        if current is None:
            continue
        if line.startswith("|") and "|" in line[1:]:
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 2 and cells[0] not in ("Field", "---"):
                current.fields[cells[0]] = cells[1]
    return entries


def parse_session_generated_at(text: str | None = None) -> str:
    raw = text if text is not None else _read_required(SESSION_STATE)
    match = SESSION_GENERATED_RE.search(raw)
    if not match:
        raise ContextGenerationError(
            "CURRICULUM_SESSION_STATE.md is missing a Generated at timestamp."
        )
    return match.group(1)


def source_fingerprint(paths: tuple[Path, ...] | None = None) -> str:
    digest = hashlib.sha256()
    for path in paths or source_files():
        digest.update(path.name.encode("utf-8"))
        digest.update(b"\0")
        digest.update(_read_required(path).encode("utf-8"))
        digest.update(b"\0")
    return digest.hexdigest()


def generation_date(generated_at: str) -> date:
    return date.fromisoformat(generated_at[:10])


def md_cell(value: Any) -> str:
    if value is None or value == "":
        return "—"
    return str(value)


def extract_module_id(label: str) -> str | None:
    match = re.search(r"`([^`]+)`", label)
    return match.group(1) if match else None


def previous_leaf(index: MasterIndex, topic_id: str | None) -> MasterTopic | None:
    if not topic_id:
        return None
    leaves = index.leaves
    for i, topic in enumerate(leaves):
        if topic.topic_id == topic_id and i > 0:
            return leaves[i - 1]
    return None


def find_leaf(index: MasterIndex, topic_id: str | None) -> MasterTopic | None:
    if not topic_id:
        return None
    for topic in index.leaves:
        if topic.topic_id == topic_id:
            return topic
    return None


def validate_assessments_payload(
    payload: Any,
    completed_leaf_ids: set[str],
    leaf_ids: set[str] | None = None,
) -> list[str]:
    """Return validation errors for an assess payload. Empty list means valid."""
    errors: list[str] = []
    if isinstance(payload, list):
        items = payload
    elif isinstance(payload, dict):
        if "assessments" not in payload:
            return ["Payload must be a list or an object with an assessments array."]
        items = payload.get("assessments")
    else:
        return ["Payload must be JSON object or array."]

    if not isinstance(items, list) or not items:
        return ["No assessments in payload."]

    known_leaves = leaf_ids or completed_leaf_ids
    for i, item in enumerate(items):
        prefix = f"assessments[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object.")
            continue
        topic_id = item.get("topic_id")
        if not topic_id or not isinstance(topic_id, str):
            errors.append(f"{prefix} is missing topic_id.")
            continue
        if topic_id not in known_leaves:
            errors.append(
                f"{prefix} topic_id `{topic_id}` is not a Master Index leaf "
                "(parent groupings and Phase complete rows are not assessable)."
            )
        elif topic_id not in completed_leaf_ids:
            errors.append(
                f"{prefix} topic_id `{topic_id}` is not a completed leaf. "
                "Tick the Master Index and run sync before assessing a newly completed topic."
            )
        reviewed_at = item.get("reviewed_at")
        if reviewed_at is not None:
            try:
                date.fromisoformat(str(reviewed_at)[:10])
            except ValueError:
                errors.append(f"{prefix} reviewed_at must be YYYY-MM-DD.")
        present = 0
        for dim in DIMENSIONS:
            if dim not in item or item[dim] is None:
                continue
            present += 1
            value = item[dim]
            if not isinstance(value, int) or isinstance(value, bool) or value < 0 or value > 2:
                errors.append(f"{prefix} {dim} must be an integer 0–2.")
        if present == 0:
            errors.append(f"{prefix} has no scored dimensions.")
    return errors


def validate_completion_payload(
    payload: Any,
    leaf_ids: set[str],
) -> list[str]:
    """Return validation errors for a Copilot completion object."""
    errors: list[str] = []
    if not isinstance(payload, dict):
        return ["Completion payload must be a JSON object."]
    completion = payload.get("completion", payload)
    if not isinstance(completion, dict):
        return ["completion must be an object."]

    topic_id = completion.get("topic_id")
    if not topic_id or not isinstance(topic_id, str):
        errors.append("completion.topic_id is required.")
    elif topic_id not in leaf_ids:
        errors.append(
            f"completion.topic_id `{topic_id}` is not a Master Index leaf "
            "(parent groupings and Phase complete rows are not completable)."
        )

    mark_complete = completion.get("mark_complete")
    if not isinstance(mark_complete, bool):
        errors.append("completion.mark_complete must be true or false.")

    summary = completion.get("summary")
    if mark_complete is True:
        if not isinstance(summary, str) or not summary.strip() or summary.strip() == "—":
            errors.append(
                "completion.summary must be one short reminder sentence when mark_complete is true."
            )
        elif "\n" in summary.strip():
            errors.append("completion.summary must be a single sentence, not a lesson.")
    elif summary not in (None, "", "—"):
        errors.append(
            "completion.summary must be omitted or null when mark_complete is false."
        )
    return errors


def _operating_instructions() -> str:
    return """## Section 1: Copilot operating instructions

You are tutoring Shemaiah through the learning-plan curriculum using **Option B v2**.
This pasted document is the session context. Treat it as a snapshot. Do **not** invent
missing scores, dates, completion ticks, or history.

**Standing start instruction:** if Shemaiah pastes this document and then says
`Continue Module [ID]` (for example `Continue Module 1.6.3`), treat that as:
use the supplied learning context and follow the Option B protocol.
Do not wait for those extra phrases. The paste itself is the learning context.

Repository: https://github.com/shemaiahCox/learning-plan

### Authority

- **Curriculum Master Index** (`Curriculum-Master-Index.md`) is authoritative for topic IDs, completion `[x]` / `[ ]`, summaries, learning position, and progress.
- **Lesson continuation** (`CURRICULUM_LESSON_STATE.json`) is authoritative for the exact lesson inside the current leaf. It does not change leaf completion.
- **Retention tracker** (`CURRICULUM_RETENTION.md`) is authoritative for current mastery and review dates.
- **Review log** (`CURRICULUM_REVIEW_LOG.md`) is append-only assessment history.
- This generated file is **not** authoritative. If it conflicts with those sources, say so and follow the sources.
- Never use README roadmap phase checkboxes as curriculum completion state.
- Completing a sublesson does not mark the parent Master Index leaf complete.

### Teaching protocol

- Teach interactively, one concept at a time.
- Explain concepts, syntax, and underlying reasoning.
- Provide practical examples and exercises.
- Wait for Shemaiah's answers before progressing or revealing solutions.
- Correct misunderstandings before continuing.
- Begin with a brief, skippable refresher tied to the current or last-completed module.
- Include **2–3 historical review questions** from **completed** leaf topics before new material.
- Prioritise overdue topics, then `needs_reinforcement` / `incomplete` / `developing`, then due `not_assessed` items.
- Include unrelated historical topics where appropriate.
- Preserve hierarchical topic IDs (`1.6.3`, `3.13`).
- Do not repeat whole completed sections unless asked or retention is weak.
- Do not fabricate assessment results.
- Do not automatically mark lessons complete.
- Do not invent lesson IDs or lesson titles. The next lesson comes from Exact Lesson Continuation State, from the Master Index, or from a title Shemaiah confirms.

### Start of session

When Shemaiah says `Continue Module [ID]`, or otherwise names a module to continue:

1. Use this supplied learning context. Follow the Option B protocol.
2. Confirm the requested module ID and title from Section 2 or Section 3.
3. If that module is the current module in Exact Lesson Continuation State, resume at the recorded next lesson.
4. Offer the skippable refresher.
5. Ask the historical review questions first.
6. Then teach the requested module.

### Continue my curriculum

When Shemaiah says `Continue my curriculum`:

a. Read this supplied learning context.
b. Identify the current Master Index module in Section 2.
c. Read **Exact Lesson Continuation State**.
d. Resume from the recorded next lesson when that section names a next lesson ID and title.
e. If the next lesson is not determined, explain the last completed lesson and determine the next appropriate lesson from the real curriculum structure or from what Shemaiah confirms. Do not invent a lesson ID or title.
f. Follow Option B v2:
   - Brief skippable refresher
   - 2–3 historical retention questions from completed leaves
   - Interactive teaching
   - Score recall, technical reasoning, and practical application only for dimensions actually tested
   - Emit the Git agent handoff automatically, including `lesson_progress`

A completed sublesson does not complete the parent Master Index leaf.

If this paste is incomplete, say what is missing. Do not invent a substitute curriculum.
"""


def _handoff_protocol() -> str:
    return r'''## Section 5: End-of-session handoff protocol

When sufficient assessment evidence has been collected, generate the Git agent handoff
**automatically**. Do not wait for Shemaiah to request it.

Completion and retention are **separate** operations.

- Retention scores never tick or untick Master Index rows by themselves.
- A module is complete only when Shemaiah has demonstrated sufficient understanding.
- If assessment is incomplete, preserve the existing completion status and record outstanding requirements.
- Never mark an incomplete module as complete.
- Never mark a parent grouping or `Phase complete` row as a substitute for a leaf.

### Assessment scoring

Score each tested dimension separately:

- Recall: 0–2
- Technical reasoning: 0–2
- Practical application: 0–2

Only assign scores to dimensions actually tested. Omit untested dimensions. Do not invent scores.

### Completion JSON schema

Completion is separate from retention. Emit a `completion` object. Copilot is the teacher,
so Copilot writes the Master Index summary when the leaf is complete.

```json
{
  "completion": {
    "topic_id": "CURRENT_LEAF_ID",
    "mark_complete": true,
    "summary": "One short reminder sentence from this lesson, not a full explanation.",
    "evidence": "Actual observed assessment evidence."
  }
}
```

This is an illustrative schema example, not a real completion decision.

Rules:

- `topic_id` must be the current **leaf**.
- Set `mark_complete` to `true` only when understanding was demonstrated.
- When `mark_complete` is `true`, `summary` is required: one short sentence in the same style as existing Master Index reminders (for example `new` runs a constructor, which sets up the instance and its prototype.).
- Write the summary from what was actually taught and assessed. Do not invent a summary for a topic that was not completed.
- When `mark_complete` is `false`, set `summary` to `null` and leave the existing Master Index summary unchanged.
- Do not put `summary` inside the retention `assessments` array. `scripts/curriculum_retention.py assess` does not use that field.

### Retention JSON schema

The retention JSON **must** use the existing `scripts/curriculum_retention.py assess` schema:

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
      "notes": "Actual observed assessment evidence."
    }
  ]
}
```

This is an illustrative schema example, not a real assessment.

Rules:

- Each assessment must target an eligible **completed leaf** listed in Section 4.
- A newly completed leaf may be assessed only **after** its completion checkbox has been updated and `sync` has run. Put that pending review in a separate `pending_after_sync` JSON block with the same item schema. Do not put it in the primary `assessments` array until the leaf is already `[x]`.
- Scores must be integers from 0 to 2.
- Omit dimensions that were not tested.
- Never fabricate scores.
- Include multiple assessment objects when multiple historical topics were reviewed.
- Never manually rewrite tracker scores or review logs.
- Preserve existing assessment history.
- If no eligible topic was actually scored, emit `"assessments": []` and say that `assess` should be skipped.

### Lesson progress JSON schema

Lesson progress is separate from Master Index completion, retention assessments, and review history. Emit a `lesson_progress` object for the lesson just taught. Completing a sublesson does not set `mark_complete` to true.

```json
{
  "lesson_progress": {
    "module_id": "CURRENT_LEAF_ID",
    "last_lesson_id": "CURRENT_LEAF_ID.SUBLESSON",
    "last_lesson_title": "Title of the lesson actually taught",
    "last_lesson_status": "completed",
    "next_lesson_id": null,
    "next_lesson_title": null,
    "next_lesson_status": "not_determined",
    "last_session_date": "YYYY-MM-DD"
  }
}
```

This is an illustrative schema example, not the learner's current position. Read **Exact Lesson Continuation State** for the stored position. Use the lesson actually taught in this session.

Rules:

- `module_id` must be the current Master Index **leaf**. Parent groupings are not modules.
- `last_lesson_id` is that leaf, or a finer lesson ID under it (for example a further numeric segment). `last_lesson_title` is the title of the lesson that was taught.
- `last_lesson_status` is `completed` or `in_progress`.
- When the next lesson is known from the curriculum structure or from Shemaiah, set `next_lesson_id`, `next_lesson_title`, and `next_lesson_status` (`not_started` or `in_progress`).
- When the next lesson is not known, set `next_lesson_id` to `null`, `next_lesson_title` to `null`, and `next_lesson_status` to `not_determined`.
- Do not invent a lesson ID or title. Do not copy the placeholders above into a real handoff.
- Do not put lesson progress fields inside `assessments` or `completion`.
- `py scripts/curriculum_retention.py lesson` stores this object. It does not tick the Master Index and it does not score retention.

### Required handoff output

Produce all of the following:

**A. Session summary** — what was taught and which historical topics were reviewed.

**B. Current module completion decision** — `complete` or `not complete`, with the leaf topic ID.

**C. Supporting evidence** — observed answers only.

**D. Required Master Index updates** — tick the current **leaf** only when completion was demonstrated. Otherwise explicitly say to leave `[ ]` unchanged. A completed sublesson leaves the parent leaf unchanged.

**E. Completion JSON** — `completion` object with `topic_id`, `mark_complete`, `summary`, and `evidence`. Copilot writes `summary` when the leaf is complete.

**F. Retention assessment JSON** — primary `assessments` payload for already-completed leaves. Optional second block `pending_after_sync` for a newly completed current leaf.

**G. Lesson progress JSON** — `lesson_progress` for the lesson just taught. This does not change completion or retention.

**H. Copy-ready Git agent instructions** — a prompt Shemaiah can paste into Cursor, including the JSON blocks.

### Copy-ready Git agent prompt template

Fill the bracketed parts from this session. Keep the command names exact.
Insert the JSON payloads as fenced `json` blocks in the pasted Cursor prompt.

````
Apply this curriculum session handoff in https://github.com/shemaiahCox/learning-plan.

Read the latest Curriculum-Master-Index.md, CURRICULUM_RETENTION.md, CURRICULUM_REVIEW_LOG.md, CURRICULUM_SESSION_STATE.md, CURRICULUM_LESSON_STATE.json, and COPILOT_LEARNING_CONTEXT.md.

Completion decision:
- Leaf topic: [ID and title]
- Decision: [complete / not complete]
- Evidence: [observed evidence]
- Master Index update: [tick this leaf and use the Copilot summary / leave completion unchanged]

Completion JSON:
[completion payload with topic_id, mark_complete, summary, and evidence]

Lesson progress JSON:
[lesson_progress payload. Use null and not_determined when the next lesson is unknown. Do not invent a lesson ID or title.]

Retention JSON for already-completed leaves:
[primary assessments payload using the assessments schema]

Pending assessment after completion + sync (omit if none):
[pending_after_sync payload using the same item schema]

Then:
1. Validate topic IDs against Master Index leaves.
2. Validate lesson_progress. module_id must be a leaf. A sublesson ID stays under that leaf.
3. Update the Master Index only if completion was demonstrated for that leaf. A completed sublesson leaves the parent `[ ]` unchanged.
4. If ticking a leaf, write the Copilot `completion.summary` into that row. Then reconcile learning position and progress.
5. Save lesson_progress to a file and run: py scripts/curriculum_retention.py lesson --check <file>
6. If the check succeeds, run: py scripts/curriculum_retention.py lesson <file>
7. Run: py scripts/curriculum_retention.py sync
8. If the primary assessments array is non-empty, run: py scripts/curriculum_retention.py assess <file>
9. If a newly completed leaf has pending scores, run assess for that payload only after sync.
10. Run: py scripts/generate_copilot_context.py
11. Validate tracker, review log, lesson state, session state, and regenerated context.
12. Report every file and record that changed.
13. Commit only if I ask to commit or push.

Never mark an incomplete module as complete. Never treat a completed sublesson as completion of the parent leaf. Never invent the next lesson. Never rewrite historical review records. Never edit tracker scores by hand. Never pass lesson_progress to assess.
````
'''


def _git_agent_rules() -> str:
    return """## Section 6: Git agent execution rules

When Cursor receives a handoff:

1. Read the latest authoritative repository files, including `CURRICULUM_LESSON_STATE.json`.
2. Validate the requested topic IDs against Master Index **leaves**.
3. Validate the completion decision and evidence.
4. Confirm that any completion target is a leaf, not a parent grouping or `Phase complete` row.
5. Validate `lesson_progress` before writing. `module_id` must be a leaf. `last_lesson_id` is that leaf or a sublesson under it. When `next_lesson_id` is null, `next_lesson_title` is null and `next_lesson_status` is `not_determined`. Do not invent the next lesson.
6. Update the Master Index only where the completion assessment shows the **leaf** is complete. A completed sublesson does not tick the parent leaf.
7. When ticking a leaf, use Copilot's `completion.summary` as the Master Index reminder. Cursor writes a fallback summary only if that field is missing.
8. Preserve existing completion states and hierarchy. Do not renumber modules.
9. Store lesson continuation with `py scripts/curriculum_retention.py lesson --check <file>` and then `py scripts/curriculum_retention.py lesson <file>`. Skip this when the handoff has no `lesson_progress`. The lesson command does not change completion, scores, or review history.
10. Run `py scripts/curriculum_retention.py sync`.
11. Run `py scripts/curriculum_retention.py assess` using the supplied JSON when the `assessments` array is non-empty. On Linux/macOS use `python3` instead of `py`. Do not pass `lesson_progress` to `assess`.
12. Validate the generated tracker, review log, lesson state, and session state.
13. Run `py scripts/generate_copilot_context.py` (also happens automatically after `lesson`, `sync`, `assess`, and `session`).
14. Report all changes.
15. Commit only after successful validation, and only when the learner asked to commit or push.

Use the actual command-line interface supported by `scripts/curriculum_retention.py`:

```bash
py scripts/curriculum_retention.py sync
py scripts/curriculum_retention.py session
py scripts/curriculum_retention.py assess path/to/assessment.json
py scripts/curriculum_retention.py lesson path/to/lesson_progress.json
py scripts/generate_copilot_context.py
```

Do not guess command arguments. `assess` and `lesson` read a JSON file path, or stdin if no file is given. `lesson --check` validates and does not write.

If a validation fails, stop and report the problem. Do not apply a partial silent update.

Retention `assess` accepts only completed leaves. Order is: validate completion and lesson_progress → Master Index tick (if justified) → `lesson` → `sync` → `assess`.
"""


def _learning_position_section(index: MasterIndex) -> str:
    current_id = extract_module_id(index.current_module)
    current_leaf = find_leaf(index, current_id)
    prev = previous_leaf(index, current_id)
    grouping = parent_grouping_id(current_id) if current_id else "—"
    grouping_note = (
        f"`{grouping}` is a grouping ID, not an assessable leaf."
        if current_id and grouping != current_id
        else "The current topic ID is itself a leaf."
    )
    phase_notes = ""
    if current_leaf:
        for phase_id, _title, notes in index.phases:
            if phase_id == current_leaf.phase_id and notes:
                phase_notes = notes
                break
    prereq_lines = [
        f"- Last completed module: {index.last_completed}",
        (
            f"- Previous leaf in Master Index order: `{prev.topic_id}` {prev.name}"
            if prev
            else "- Previous leaf in Master Index order: —"
        ),
        f"- Parent grouping: {grouping_note}",
    ]
    if phase_notes:
        prereq_lines.append(f"- Phase notes from the Master Index: {phase_notes}")
    else:
        prereq_lines.append(
            "- The Master Index does not list a separate prerequisite graph; use file order and the last completed module."
        )
    completed_count = len(index.completed_leaves)
    progress = index.progress if index.progress is not None else completed_count
    current_title = current_leaf.name if current_leaf else "—"
    current_status = (
        "completed" if current_leaf and current_leaf.completed else "not complete"
    )
    return f"""## Section 2: Current learning position

Derived from `Curriculum-Master-Index.md`.

| Field | Value |
| --- | --- |
| **Current module ID** | `{current_id or "—"}` |
| **Current module title** | {current_title} |
| **Current module completion** | {current_status} |
| **Last completed module** | {index.last_completed} |
| **Next recommended module** | {index.next_module} |
| **Progress** | {progress} leaf topics completed |

### Relevant prerequisites

{chr(10).join(prereq_lines)}
"""


def _hierarchy_section(index: MasterIndex) -> str:
    lines = [
        "## Section 3: Curriculum Master Index",
        "",
        "Complete hierarchy copied from `Curriculum-Master-Index.md`. Numbering and completion status are unchanged.",
        "Only rows with a topic ID are leaves. `Phase complete` is not a leaf. Grouping IDs such as `1.5` or `1.6` are not table rows and are not assessable.",
        "",
        f"**Progress:** {index.progress if index.progress is not None else len(index.completed_leaves)} topics completed",
        "",
        f"**Learning position:** current {index.current_module}; next {index.next_module}; last completed {index.last_completed}",
        "",
    ]
    topics_by_phase: dict[str, list[MasterTopic]] = {}
    for topic in index.topics:
        topics_by_phase.setdefault(topic.phase_id, []).append(topic)

    for phase_id, phase_title, notes in index.phases:
        lines.append(f"### {phase_id} — {phase_title}")
        lines.append("")
        if notes:
            lines.append(notes)
            lines.append("")
        lines.append("| Status | Topic ID | Title | Parent | Leaf | Summary |")
        lines.append("| :---: | --- | --- | --- | :---: | --- |")
        last_parent = None
        for topic in topics_by_phase.get(phase_id, []):
            mark = "[x]" if topic.completed else "[ ]"
            if topic.is_phase_complete:
                lines.append(
                    f"| {mark} | — | Phase complete | `{phase_id}` | no | {topic.summary} |"
                )
                continue
            parent = parent_grouping_id(topic.topic_id or "")
            if parent != last_parent and parent != phase_id:
                last_parent = parent
            parent_cell = f"`{parent}`"
            lines.append(
                f"| {mark} | `{topic.topic_id}` | {topic.name} | {parent_cell} | yes | {topic.summary} |"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _retention_section(
    index: MasterIndex,
    states: dict[str, cr.TopicState],
    log_entries: list[ReviewLogEntry],
    as_of: date,
) -> str:
    due, overdue, reinforcement, not_assessed = cr.partition_revision_buckets(states, as_of)
    weak = [
        s
        for s in states.values()
        if s.mastery in ("needs_reinforcement", "developing", "incomplete")
    ]
    weak.sort(key=lambda s: cr.topic_sort_key(s.topic_id))
    upcoming = [
        s
        for s in states.values()
        if s.next_review
        and s.next_review not in ("—",)
        and _safe_date(s.next_review) is not None
        and _safe_date(s.next_review) > as_of
    ]
    upcoming.sort(key=lambda s: (s.next_review or "", cr.topic_sort_key(s.topic_id)))

    lines = [
        "## Section 4: Retention context",
        "",
        "Scores and dates below come from `CURRICULUM_RETENTION.md` and `CURRICULUM_REVIEW_LOG.md`. Missing values stay `—`. Nothing here is invented.",
        "",
        f"**As of session-state date:** {as_of.isoformat()}",
        "",
        "### Completed leaf topics eligible for assessment",
        "",
        "Only these IDs may appear in the primary retention `assessments` array:",
        "",
    ]
    for topic in index.completed_leaves:
        lines.append(f"- `{topic.topic_id}` {topic.name}")
    lines.extend(["", "### Latest assessment scores", ""])
    lines.append(
        "| Topic ID | Topic | Mastery | Last review | Next review | Consecutive strong | Recall | Technical reasoning | Practical application | Total |"
    )
    lines.append(
        "| :--- | --- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |"
    )
    for topic_id in sorted(states.keys(), key=cr.topic_sort_key):
        state = states[topic_id]
        lines.append(
            f"| `{state.topic_id}` | {state.name} | {state.mastery} | "
            f"{md_cell(state.last_review)} | {md_cell(state.next_review)} | "
            f"{state.consecutive_strong} | {md_cell(state.recall)} | "
            f"{md_cell(state.technical_reasoning)} | {md_cell(state.practical_application)} | "
            f"{md_cell(state.total)} |"
        )

    lines.extend(["", "### Weak areas", ""])
    if weak:
        for state in weak:
            lines.append(f"- `{state.topic_id}` {state.name} — `{state.mastery}`")
    else:
        lines.append("_None recorded._")

    lines.extend(["", "### Overdue review topics", ""])
    if overdue:
        for state in overdue:
            lines.append(
                f"- `{state.topic_id}` {state.name} — next review {md_cell(state.next_review)}"
            )
    else:
        lines.append("_None._")

    lines.extend(["", "### Due for review", ""])
    if due:
        for state in due:
            lines.append(
                f"- `{state.topic_id}` {state.name} — `{state.mastery}` — next review {md_cell(state.next_review)}"
            )
    else:
        lines.append("_None._")

    lines.extend(["", "### Upcoming review dates", ""])
    if upcoming:
        for state in upcoming:
            lines.append(
                f"- `{state.topic_id}` {state.name} — {state.next_review} (`{state.mastery}`)"
            )
    else:
        lines.append("_None scheduled after the session-state date._")

    lines.extend(["", "### Not yet assessed", ""])
    if not_assessed:
        for state in not_assessed:
            lines.append(f"- `{state.topic_id}` {state.name}")
    else:
        lines.append("_None._")

    lines.extend(["", "### Recent assessment history", ""])
    if not log_entries:
        lines.append("_No reviews recorded yet._")
    else:
        recent = log_entries[-10:]
        for entry in recent:
            detail = ", ".join(
                f"{key}={value}" for key, value in entry.fields.items() if value
            )
            suffix = f" — {detail}" if detail else ""
            lines.append(
                f"- {entry.reviewed_at} — `{entry.topic_id}` {entry.name}{suffix}"
            )

    incomplete_current = [
        t for t in index.leaves if not t.completed
    ]
    lines.extend(
        [
            "",
            "### Not eligible for retention assess yet",
            "",
            "Incomplete leaves cannot be scored by `assess` until they are ticked and `sync` has run:",
            "",
        ]
    )
    current_id = extract_module_id(index.current_module)
    shown = 0
    for topic in incomplete_current:
        if topic.topic_id == current_id or shown < 4:
            lines.append(f"- `{topic.topic_id}` {topic.name}")
            shown += 1
    if len(incomplete_current) > shown:
        lines.append(
            f"- … {len(incomplete_current) - shown} further incomplete leaves remain in Section 3."
        )
    return "\n".join(lines) + "\n"


def _safe_date(value: str) -> date | None:
    try:
        return date.fromisoformat(value[:10])
    except ValueError:
        return None


def build_context() -> str:
    for path in source_files():
        _read_required(path)

    master_text = _read_required(MASTER)
    retention_text = _read_required(RETENTION)
    log_text = _read_required(REVIEW_LOG)
    session_text = _read_required(SESSION_STATE)
    protocol_text = _read_required(PROTOCOL)

    if "Option B" not in protocol_text:
        raise ContextGenerationError(
            "CURRICULUM_TUTOR_PROTOCOL.md does not mention Option B."
        )
    if "## Tracker" not in retention_text:
        raise ContextGenerationError("CURRICULUM_RETENTION.md is missing the Tracker section.")

    index = parse_master_index(master_text)
    try:
        states = cr.parse_tracker()
    except Exception as exc:
        raise ContextGenerationError(f"Could not parse retention tracker: {exc}") from exc
    if not states:
        raise ContextGenerationError("Retention tracker contains no topic rows.")

    log_entries = parse_review_log(log_text)
    generated_at = parse_session_generated_at(session_text)
    as_of = generation_date(generated_at)
    fingerprint = source_fingerprint()
    try:
        lesson = cr.load_lesson_state()
    except cr.LessonStateError as exc:
        raise ContextGenerationError(str(exc)) from exc
    lesson_leaf = find_leaf(index, lesson.current_module_id)
    if lesson_leaf is None:
        raise ContextGenerationError(
            f"Lesson state module `{lesson.current_module_id}` is not a Master Index leaf."
        )
    if lesson.current_module_title != lesson_leaf.name:
        raise ContextGenerationError(
            "Lesson state module title does not match the Master Index leaf name."
        )
    lesson_section = cr.format_exact_lesson_section(
        lesson,
        lesson.current_module_id in index.completed_leaf_ids,
    )

    completed_ids = index.completed_leaf_ids
    tracker_ids = set(states)
    missing_in_tracker = sorted(completed_ids - tracker_ids, key=cr.topic_sort_key)
    extra_in_tracker = sorted(tracker_ids - completed_ids, key=cr.topic_sort_key)

    notices: list[str] = []
    if missing_in_tracker:
        notices.append(
            "Completed Master Index leaves missing from the tracker: "
            + ", ".join(f"`{tid}`" for tid in missing_in_tracker)
            + ". Run `py scripts/curriculum_retention.py sync`."
        )
    if extra_in_tracker:
        notices.append(
            "Tracker IDs that are not completed Master Index leaves: "
            + ", ".join(f"`{tid}`" for tid in extra_in_tracker)
            + "."
        )
    session_last = None
    session_match = re.search(
        r"\*\*Last completed module\*\*\s*\|\s*(.+?)\s*\|", session_text
    )
    if session_match:
        session_last = session_match.group(1).strip()
        if session_last != index.last_completed:
            notices.append(
                "Session state learning position does not match the Master Index. "
                "Master Index values in Section 2 are authoritative."
            )
    current_id = extract_module_id(index.current_module)
    if current_id and current_id != lesson.current_module_id:
        notices.append(
            "Exact lesson continuation module differs from the Master Index current module. "
            "Section 2 remains the completion position. Resume from Exact Lesson Continuation State."
        )

    notice_block = ""
    if notices:
        notice_block = (
            "## Generation notices\n\n"
            + "\n".join(f"- {item}" for item in notices)
            + "\n\n"
        )

    body = "\n".join(
        [
            "# Copilot learning context",
            "",
            "> **Auto-generated.** Do not edit by hand. Regenerate with `py scripts/generate_copilot_context.py`.",
            "> This file is a paste-ready snapshot for Microsoft 365 Copilot. Authoritative sources remain the Master Index, lesson continuation state, retention tracker, and review log.",
            "",
            f"**Generated at:** {generated_at}  ",
            f"**Source fingerprint:** `{fingerprint}`  ",
            "**Retention protocol version:** Option B v2",
            "",
            "### Source files",
            "",
            "| File | Role |",
            "| --- | --- |",
            "| `Curriculum-Master-Index.md` | Completion, hierarchy, learning position |",
            "| `CURRICULUM_RETENTION.md` | Current scores and review dates |",
            "| `CURRICULUM_REVIEW_LOG.md` | Append-only assessment history |",
            "| `CURRICULUM_SESSION_STATE.md` | Generated session snapshot and timestamp |",
            "| `CURRICULUM_LESSON_STATE.json` | Exact lesson continuation inside the current leaf |",
            "| `CURRICULUM_TUTOR_PROTOCOL.md` | Option B teaching workflow |",
            "",
            "---",
            "",
            notice_block + _operating_instructions().rstrip(),
            "",
            "---",
            "",
            _learning_position_section(index).rstrip(),
            "",
            "---",
            "",
            lesson_section.rstrip(),
            "",
            "---",
            "",
            _hierarchy_section(index).rstrip(),
            "",
            "---",
            "",
            _retention_section(index, states, log_entries, as_of).rstrip(),
            "",
            "---",
            "",
            _handoff_protocol().rstrip(),
            "",
            "---",
            "",
            _git_agent_rules().rstrip(),
            "",
        ]
    )
    return body if body.endswith("\n") else body + "\n"


def write_context(path: Path | None = None) -> Path:
    output = path or OUTPUT
    text = build_context()
    output.write_text(text, encoding="utf-8")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate COPILOT_LEARNING_CONTEXT.md from curriculum sources"
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=OUTPUT,
        help="Output Markdown path (default: COPILOT_LEARNING_CONTEXT.md)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if the output file is missing or differs from a fresh generation",
    )
    args = parser.parse_args()
    try:
        text = build_context()
    except ContextGenerationError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    output = args.output.resolve()
    if args.check:
        if not output.is_file():
            print(f"Missing generated file: {output}", file=sys.stderr)
            return 1
        existing = output.read_text(encoding="utf-8")
        if existing != text:
            print(f"{output.name} is stale; regenerate it.", file=sys.stderr)
            return 1
        print(f"{output.name} is up to date ({len(text.splitlines())} lines).")
        return 0

    output.write_text(text, encoding="utf-8")
    line_count = len(text.splitlines())
    byte_count = len(text.encode("utf-8"))
    print(f"Wrote {output}")
    print(f"Size: {line_count} lines, {byte_count} bytes")
    if byte_count > 100_000:
        print(
            "Note: context is large for a single paste. "
            "A lossless alternative is to keep this full snapshot and also publish it on GitHub Pages with a Copy button."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
