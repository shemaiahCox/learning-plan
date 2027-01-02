#!/usr/bin/env python3
"""Generate COPILOT_LEARNING_CONTEXT.md from authoritative curriculum files.

This document is a paste-ready tutor context. It is not an authoritative source
of completion state, scores, or review history.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

import curriculum_activity as activity
import curriculum_checkpoint as checkpoint
import curriculum_retention as cr
import learning_progress as progress

REPO_ROOT = Path(__file__).resolve().parent.parent
MASTER = REPO_ROOT / "Curriculum-Master-Index.md"
RETENTION = REPO_ROOT / "CURRICULUM_RETENTION.md"
REVIEW_LOG = REPO_ROOT / "CURRICULUM_REVIEW_LOG.md"
SESSION_STATE = REPO_ROOT / "CURRICULUM_SESSION_STATE.md"
PROTOCOL = REPO_ROOT / "CURRICULUM_TUTOR_PROTOCOL.md"
OUTPUT = REPO_ROOT / "COPILOT_LEARNING_CONTEXT.md"
SESSION_OUTPUT = REPO_ROOT / "COPILOT_SESSION_CONTEXT.md"
DUE_NOT_ASSESSED_CAP = 12
OTHER_DUE_CAP = 8
UPCOMING_CAP = 5
RECENT_ASSESSMENT_LIMIT = 5
ORIENTATION_LEAF_COUNT = 3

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
    return (
        MASTER,
        RETENTION,
        REVIEW_LOG,
        SESSION_STATE,
        PROTOCOL,
        cr.LESSON_STATE,
        checkpoint.pause_state_path(),
        activity.activity_history_path(),
        Path(__file__).resolve().parent / "curriculum_prerequisite_spec.json",
        REPO_ROOT / "CURRICULUM_PATH_STATE.json",
        Path(__file__).resolve().parent / "curriculum_learning_paths.json",
        REPO_ROOT / "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md",
        REPO_ROOT / "CURRICULUM_ROADMAP_STATE.json",
        Path(__file__).resolve().parent / "curriculum_roadmap_mapping.json",
    )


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
    is_subtopic: bool = False
    parent_id: str | None = None

    @property
    def is_leaf(self) -> bool:
        return bool(self.topic_id) and not self.is_phase_complete and not self.is_subtopic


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

    catalog_ids = {topic.topic_id for topic in index.topics if topic.topic_id}
    for topic in index.topics:
        if not topic.topic_id:
            continue
        parent = parent_grouping_id(topic.topic_id)
        topic.parent_id = parent
        topic.is_subtopic = parent in catalog_ids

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
- **Pause context** (`CURRICULUM_PAUSE_STATE.json`) is authoritative for pause/resume details. It does not change leaf completion or retention scores.
- **Learning activity history** (`CURRICULUM_ACTIVITY_HISTORY.json`) is authoritative for completed unnumbered activities. Internal activity IDs are not official lesson IDs.
- **Retention tracker** (`CURRICULUM_RETENTION.md`) is authoritative for current mastery and review dates.
- **Review log** (`CURRICULUM_REVIEW_LOG.md`) is append-only assessment history.
- This generated file is **not** authoritative. If it conflicts with those sources, say so and follow the sources.
- Never use AI Software Systems Engineer Roadmap phase checkboxes as curriculum completion state.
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

""" + __import__("curriculum_roadmap").format_mode_instructions()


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

1. Read the latest authoritative repository files, including `CURRICULUM_LESSON_STATE.json`, `CURRICULUM_PAUSE_STATE.json`, and `CURRICULUM_ACTIVITY_HISTORY.json`.
2. Save the consolidated checkpoint JSON to a file.
3. Run `py scripts/curriculum_retention.py checkpoint --check <file>`. If validation fails, stop.
4. Run `py scripts/curriculum_retention.py checkpoint <file>`.
5. Confirm `py scripts/generate_copilot_context.py --check` succeeds.
6. Report all changes, including pause context and any skipped duplicate assessments.
7. Commit only after successful validation, and only when the learner asked to commit or push.

Use the actual command-line interface supported by `scripts/curriculum_retention.py`:

```bash
py scripts/curriculum_retention.py checkpoint --check path/to/checkpoint.json
py scripts/curriculum_retention.py checkpoint path/to/checkpoint.json
py scripts/curriculum_retention.py sync
py scripts/curriculum_retention.py session
py scripts/curriculum_retention.py assess path/to/assessment.json
py scripts/curriculum_retention.py lesson path/to/lesson_progress.json
py scripts/generate_copilot_context.py
```

Do not guess command arguments. `checkpoint`, `assess`, and `lesson` read a JSON file path, or stdin if no file is given. `checkpoint --check` validates and does not write. Do not pass `checkpoint_type` or `pause_context` to `lesson` or `assess`.

If a validation fails, stop and report the problem. Do not apply a partial silent update.

The checkpoint importer updates the Master Index only when `completion.mark_complete` is true for the current leaf. A completed sublesson does not tick the parent leaf. Duplicate assessments are skipped.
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
            "- REQUIRED prerequisites block progression. RECOMMENDED and PREVIEW references do not."
        )
        prereq_lines.append(
            "- A REQUIRED parent-leaf reference means that leaf must be complete. A REQUIRED subtopic reference means only that subtopic must be complete."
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
        "Master Index leaves are the completion and retention units. Official numbered subtopics sit beneath a leaf and are not leaves. `Phase complete` is not a leaf. Grouping IDs such as `1.5` or `1.6` are not table rows and are not assessable.",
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
            parent = topic.parent_id or parent_grouping_id(topic.topic_id or "")
            if parent != last_parent and parent != phase_id:
                last_parent = parent
            parent_cell = f"`{parent}`"
            leaf_cell = "no" if topic.is_subtopic else "yes"
            lines.append(
                f"| {mark} | `{topic.topic_id}` | {topic.name} | {parent_cell} | {leaf_cell} | {topic.summary} |"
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


def _current_activity_cell(lesson: cr.LessonState, pause: dict[str, Any]) -> str:
    activity_id, activity_title, activity_status = progress.current_activity(lesson, pause)
    if activity_id and activity_title:
        return f"`{activity_id}` {activity_title} ({activity_status})"
    if activity_title:
        return f"{activity_title} ({activity_status}; unnumbered)"
    return progress.NONE_ACTIVE


def _current_in_progress_cell(
    lesson: cr.LessonState,
    pause: dict[str, Any],
    current_subtopic: str,
) -> str:
    _activity_id, _activity_title, activity_status = progress.current_activity(lesson, pause)
    if activity_status == "in_progress":
        return current_subtopic
    return progress.NONE_ACTIVE


@dataclass
class LoadedCurriculum:
    index: MasterIndex
    states: dict[str, cr.TopicState]
    log_entries: list[ReviewLogEntry]
    lesson: cr.LessonState
    pause: dict[str, Any]
    activity_history: dict[str, Any]
    generated_at: str
    as_of: date
    fingerprint: str
    notices: list[str]
    lesson_section: str


def load_curriculum() -> LoadedCurriculum:
    """Load authoritative curriculum state once for both generated contexts."""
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
    import curriculum_prerequisites as prereq

    spec_errors = prereq.validate_live(master_text)
    if spec_errors:
        raise ContextGenerationError(
            "Prerequisite specification is invalid: " + "; ".join(spec_errors)
        )
    import curriculum_roadmap as roadmap

    roadmap_errors = roadmap.validate_mapping(master_text=master_text)
    if roadmap_errors:
        raise ContextGenerationError(
            "Roadmap mapping is invalid: " + "; ".join(roadmap_errors)
        )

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
    try:
        pause = checkpoint.load_pause_state()
    except checkpoint.PauseStateError as exc:
        raise ContextGenerationError(str(exc)) from exc
    try:
        activity_history = activity.load_history()
    except activity.ActivityHistoryError as exc:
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
    activity_cell = _current_activity_cell(lesson, pause)
    last_activity = activity.last_completed(activity_history)
    lesson_section = lesson_section.rstrip() + (
        "\n"
        f"| **Current learning activity** | {activity_cell} |\n"
        f"| **Last completed learning activity** | {last_activity['activity_title'] if last_activity else activity.NO_COMPLETED_ACTIVITY} |\n"
        f"| **Last completed activity assessment** | {activity.assessment_display(last_activity)} |\n"
        f"| **Current concept** | {progress.current_concept_display(pause)} |\n"
        f"| **Next official lesson** | {progress.next_official_lesson_display(lesson)} |\n"
        f"| **Pause status** | {'Paused' if pause.get('paused') else progress.NOT_PAUSED} |\n"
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

    return LoadedCurriculum(
        index=index,
        states=states,
        log_entries=log_entries,
        lesson=lesson,
        pause=pause,
        activity_history=activity_history,
        generated_at=generated_at,
        as_of=as_of,
        fingerprint=fingerprint,
        notices=notices,
        lesson_section=lesson_section,
    )


def build_context() -> str:
    return _render_full_context(load_curriculum())


def _render_full_context(data: LoadedCurriculum) -> str:
    index = data.index
    states = data.states
    log_entries = data.log_entries
    generated_at = data.generated_at
    as_of = data.as_of
    fingerprint = data.fingerprint
    lesson_section = data.lesson_section
    notices = data.notices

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
            "> This file is the full audit snapshot for Microsoft 365 Copilot. Authoritative sources remain the Master Index, lesson continuation state, retention tracker, and review log.",
            "> Everyday paste: `COPILOT_SESSION_CONTEXT.md`.",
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
            "| `CURRICULUM_PAUSE_STATE.json` | Pause and resume context |",
            "| `CURRICULUM_ACTIVITY_HISTORY.json` | Completed unnumbered learning activities |",
            "| `CURRICULUM_TUTOR_PROTOCOL.md` | Option B teaching workflow |",
            "| `AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md` | Roadmap phase, Build, and Evidence progress |",
            "| `CURRICULUM_ROADMAP_STATE.json` | Explicitly selected roadmap activity, if any |",
            "| `scripts/curriculum_roadmap_mapping.json` | Roadmap-to-curriculum recommendation mapping |",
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
            __import__("curriculum_roadmap").format_session_section(
                master_text=MASTER.read_text(encoding="utf-8"),
                states=states,
                today=as_of,
            ).rstrip(),
            "",
            "---",
            "",
            lesson_section.rstrip(),
            "",
            "---",
            "",
            __import__("curriculum_hierarchy").format_subtopic_section(
                data.lesson.current_module_id
            ).rstrip(),
            "",
            "---",
            "",
            checkpoint.format_pause_section(data.pause).rstrip(),
            "",
            "---",
            "",
            activity.format_activity_section(data.activity_history, compact=False).rstrip(),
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
            checkpoint.format_checkpoint_schema_section(compact=False).rstrip(),
            "",
            "---",
            "",
            _git_agent_rules().rstrip(),
            "",
        ]
    )
    return body if body.endswith("\n") else body + "\n"


def _cap_topics(
    topics: list[cr.TopicState],
    cap: int | None,
) -> tuple[list[cr.TopicState], int]:
    if cap is None or len(topics) <= cap:
        return topics, 0
    return topics[:cap], len(topics) - cap


def retention_priority_groups(
    states: dict[str, cr.TopicState],
    as_of: date,
) -> list[tuple[str, list[cr.TopicState], int]]:
    """Return priority groups as (heading, shown topics, omitted count).

    Overdue and weak topics are never capped. Later groups are capped in
    topic order, or by review date for upcoming reviews.
    """
    due, overdue, _reinforcement, _not_assessed = cr.partition_revision_buckets(states, as_of)

    def by_mastery(mastery: str) -> list[cr.TopicState]:
        items = [state for state in states.values() if state.mastery == mastery]
        items.sort(key=lambda state: cr.topic_sort_key(state.topic_id))
        return items

    overdue_ids = {state.topic_id for state in overdue}
    weak_mastery = {"needs_reinforcement", "incomplete", "developing"}
    due_not_assessed = [state for state in due if state.mastery == "not_assessed"]
    other_due = [
        state
        for state in due
        if state.topic_id not in overdue_ids and state.mastery not in weak_mastery | {"not_assessed"}
    ]
    excluded = overdue_ids | {state.topic_id for state in due} | {
        state.topic_id for state in states.values() if state.mastery in weak_mastery
    }
    upcoming = []
    for state in states.values():
        if state.topic_id in excluded or not state.next_review:
            continue
        reviewed_on = _safe_date(state.next_review)
        if reviewed_on is not None and reviewed_on > as_of:
            upcoming.append(state)
    upcoming.sort(key=lambda state: (state.next_review or "", cr.topic_sort_key(state.topic_id)))

    groups = (
        ("1. Overdue reviews", overdue, None),
        ("2. needs_reinforcement", by_mastery("needs_reinforcement"), None),
        ("3. incomplete", by_mastery("incomplete"), None),
        ("4. developing", by_mastery("developing"), None),
        ("5. Due not_assessed topics", due_not_assessed, DUE_NOT_ASSESSED_CAP),
        ("6. Other due topics", other_due, OTHER_DUE_CAP),
        ("7. Upcoming reviews", upcoming, UPCOMING_CAP),
    )
    result: list[tuple[str, list[cr.TopicState], int]] = []
    for heading, topics, cap in groups:
        shown, omitted = _cap_topics(topics, cap)
        result.append((heading, shown, omitted))
    return result


def _latest_review_notes(entries: list[ReviewLogEntry], topic_id: str) -> str | None:
    notes = None
    for entry in entries:
        if entry.topic_id == topic_id and entry.fields.get("notes"):
            notes = entry.fields["notes"]
    return notes


def _assessment_relevance(entry: ReviewLogEntry, index: int) -> tuple[int, int]:
    fields = entry.fields
    score = 0
    classification = fields.get("classification", "")
    if classification in {"needs_reinforcement", "incomplete"}:
        score += 3
    elif classification == "developing":
        score += 2
    for dim in DIMENSIONS:
        raw = fields.get(dim)
        if raw is not None and str(raw).isdigit() and int(raw) <= 1:
            score += 2
            break
    if fields.get("notes"):
        score += 1
    return score, index


def select_recent_assessments(
    entries: list[ReviewLogEntry],
    limit: int = RECENT_ASSESSMENT_LIMIT,
) -> list[ReviewLogEntry]:
    """Choose up to `limit` reviews, keeping the newest and preferring weak evidence."""
    if not entries or limit <= 0:
        return []
    chosen = {len(entries) - 1}
    ranked = sorted(
        range(len(entries)),
        key=lambda index: _assessment_relevance(entries[index], index),
        reverse=True,
    )
    for index in ranked:
        if len(chosen) >= limit:
            break
        chosen.add(index)
    return [entries[index] for index in sorted(chosen, reverse=True)]


def _topic_retention_line(state: cr.TopicState, notes: str | None) -> str:
    scores: list[str] = []
    if state.recall is not None:
        scores.append(f"recall {state.recall}")
    if state.technical_reasoning is not None:
        scores.append(f"technical reasoning {state.technical_reasoning}")
    if state.practical_application is not None:
        scores.append(f"practical application {state.practical_application}")
    score_text = ", ".join(scores) if scores else "no dimension scores"
    evidence = f" Evidence: {notes}" if notes else ""
    return (
        f"- `{state.topic_id}` {state.name} — `{state.mastery}` — "
        f"last review {md_cell(state.last_review)} — "
        f"next review {md_cell(state.next_review)} — {score_text}.{evidence}"
    )


def format_retention_priorities(
    states: dict[str, cr.TopicState],
    entries: list[ReviewLogEntry],
    as_of: date,
) -> str:
    lines = [
        "## Retention priorities",
        "",
        "Use this order when choosing 2–3 historical questions from **completed** leaves. "
        "Include an unrelated topic when the list allows. "
        "High-priority groups are complete. Capped groups report how many topics were omitted.",
        "",
        f"**As of:** {as_of.isoformat()}",
        "",
    ]
    for heading, shown, omitted in retention_priority_groups(states, as_of):
        lines.append(f"### {heading}")
        lines.append("")
        if not shown:
            lines.append("_None._")
        else:
            for state in shown:
                lines.append(_topic_retention_line(state, _latest_review_notes(entries, state.topic_id)))
        if omitted:
            lines.append("")
            lines.append(
                f"_Omitted {omitted} further topics in this group, after the ones above, "
                "in the same sort order._"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def format_recent_assessments(entries: list[ReviewLogEntry]) -> str:
    selected = select_recent_assessments(entries)
    lines = [
        "## Recent assessment evidence",
        "",
        "A short selection from the review log. This is not the full append-only history.",
        "",
    ]
    if not selected:
        lines.append("_No reviews recorded yet._")
        lines.append("")
        return "\n".join(lines)
    for entry in selected:
        fields = entry.fields
        detail_parts = []
        for key in (
            "recall",
            "technical_reasoning",
            "practical_application",
            "total",
            "classification",
            "notes",
        ):
            value = fields.get(key)
            if value:
                detail_parts.append(f"{key}={value}")
        detail = "; ".join(detail_parts)
        suffix = f" — {detail}" if detail else ""
        lines.append(f"- {entry.reviewed_at} — `{entry.topic_id}` {entry.name}{suffix}")
    lines.append("")
    return "\n".join(lines)


def lesson_continuation_payload(lesson: cr.LessonState) -> dict[str, Any]:
    return {
        "current_module_id": lesson.current_module_id,
        "current_module_title": lesson.current_module_title,
        "last_lesson_id": lesson.last_lesson_id,
        "last_lesson_title": lesson.last_lesson_title,
        "last_lesson_status": lesson.last_lesson_status,
        "next_lesson_id": lesson.next_lesson_id,
        "next_lesson_title": lesson.next_lesson_title,
        "next_lesson_status": lesson.next_lesson_status,
        "last_session_date": lesson.last_session_date,
    }


def orientation_leaves(index: MasterIndex, current_id: str | None) -> list[MasterTopic]:
    if not current_id:
        return []
    leaves = index.leaves
    for index_pos, topic in enumerate(leaves):
        if topic.topic_id == current_id:
            return leaves[index_pos + 1 : index_pos + 1 + ORIENTATION_LEAF_COUNT]
    return []


def _session_operating_instructions() -> str:
    return """## Continuation behaviour

When Shemaiah pastes this document and says `Continue`, `Continue my curriculum`, or otherwise asks to resume:

- Treat this document as the primary session context.
- Do not require additional instructions, and do not ask Shemaiah to paste another protocol file.
- Resume the exact learning position recorded below.
- Follow the embedded tutor protocol in this document.
- Automatically generate JSON checkpoints.
- Never fabricate historical progress, scores, lesson IDs, or lesson titles.

GitHub remains the source of truth. This document is a portable snapshot. If it conflicts with the repository files, say so and follow the repository. Do not invent a substitute curriculum when a required field below is missing.

Repository: https://github.com/shemaiahCox/learning-plan

## Tutor protocol

Option B v2. These rules are included here so a new conversation can teach without opening another file.

### Teaching

- Teach interactively, step by step, one concept at a time.
- Explain concepts, syntax, and underlying reasoning.
- Use a practical example, then an exercise.
- Wait for Shemaiah's answer before progressing or revealing the solution.
- Correct misconceptions before continuing.
- Do not repeat a completed subtopic unless Shemaiah asks or retention is weak.
- Consult the recently completed unnumbered activities below before teaching a new activity, so finished work is not repeated.
- Begin with a brief, skippable refresher tied to the current module or the last completed subtopic.
- Before new material, ask 2–3 spaced-repetition questions from completed leaves in the retention priority order below.
- Include an unrelated historical topic when the priority list allows.
- Preserve hierarchical topic IDs. A subtopic ID is not a Master Index leaf.

### Assessment scoring

Score only dimensions actually tested. Each score is an integer 0–2. Do not infer an untested dimension.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Recall | Cannot retrieve the core fact | Partial or hesitant | Clear, accurate recall |
| Technical reasoning | Cannot explain why | Gaps or hand-waving | Sound causal explanation |
| Practical application | Cannot apply it | Applies only with heavy prompting | Applies it correctly |

A total of 0–6 exists only when all three dimensions are scored in the same review. Totals 0–2 are `needs_reinforcement`, 3–4 are `developing`, and 5–6 are `strong`.

### Subtopic completion

- Mark a subtopic complete only when Shemaiah has demonstrated understanding of that subtopic.
- A completed subtopic does not complete the parent Master Index leaf.
- Mark the parent leaf complete only when every recorded official subtopic is complete, overall understanding has been demonstrated, supporting assessment evidence exists, and the completion checkpoint passes validation.
- Official numbered subtopics belong in `Curriculum-Master-Index.md` beneath their parent leaf. Do not invent missing historical subtopics.
- After a successful import, the next official lesson is the next incomplete official subtopic of the current leaf whose REQUIRED prerequisites are satisfied. If that lesson is blocked, keep the current position and report the unmet REQUIRED prerequisite. If none is recorded, leave `next_lesson_id` null and `next_lesson_status` `not_determined`.
- If every recorded subtopic is complete and the parent leaf is still incomplete, report: All recorded subtopics completed. Parent leaf assessment pending. Do not advance to the next parent leaf.
- If the current leaf is complete, continuation advances to the next incomplete Master Index leaf and its first incomplete official subtopic when REQUIRED prerequisites are satisfied. Keep the last completed official lesson. If that next lesson is blocked, keep the current position and report the unmet REQUIRED prerequisite. Do not skip a blocked lesson. Do not advance during an active pause.
- If the next subtopic ID or title is not recorded, check verified curriculum records first. Use an existing recorded next lesson if one is present. Otherwise leave the official next lesson ID null. You may propose an appropriate next topic from verified material, or ask Shemaiah. Do not invent an ID or title. Persist the next lesson only after it is verified and selected.

### Pause and resume

- If Shemaiah says `Pause` or `Stop`, emit a PAUSE checkpoint and stop teaching.
- Preserve the current module and subtopic. Record whether the subtopic is `in_progress` or `completed`.
- Record `concepts_covered`, `completed_exercises`, `unanswered_exercises`, `misconceptions`, `next_teaching_action`, `last_session_date`, and `assessment_evidence`. Dashboard labels are not JSON field names.
- If no subtopic has started, preserve the last completed subtopic and leave the next subtopic `not_determined`.
- An unnumbered activity may set `pause_context.lesson_id` to null and keep the activity title in `pause_context.lesson_title` with `lesson_status` `in_progress`. Do not invent an official ID for that activity.
- Keep `last_lesson_id` as the last completed official subtopic. Use the verified official next lesson from the Master Index when one is recorded and eligible. Leave `next_lesson_id` null only when no official next lesson is determined.
- Do not mark incomplete topics as completed. An unnumbered activity does not complete the parent Master Index leaf.
- On resume, continue the unfinished subtopic when `last_lesson_status` is `in_progress`, or the unnumbered activity recorded in pause context, using the recorded concepts, exercises, and next teaching action.
- When the last subtopic is `completed` and the next subtopic is `not_determined`, state where learning stopped and determine the next action without inventing an ID.

### Copilot commands

These are natural-language instructions, not terminal commands.

- `Continue`: resume from the saved position. Do not emit a checkpoint merely because the session started.
- `Continue Module [ID]`: continue a specific Master Index leaf.
- `Pause`: generate a `PAUSE` checkpoint.
- `Stop`: generate a `PAUSE` checkpoint and stop teaching.
- `Where am I?`: display the current learning position from this document. Do not invent IDs.
- `What's next?`: display the next recorded action. If it is unknown, say it is not determined.
- `Review`: start spaced-repetition questions from completed leaves.
- `Complete a subtopic`: generate a `COMPLETION` checkpoint only after demonstrated understanding. This does not bypass assessment and does not complete the parent leaf.
- `End session`: generate an `END_OF_SESSION` checkpoint.

### Automatic checkpoint triggers

Emit exactly one consolidated JSON checkpoint. Do not wait to be asked.

- `Continue` or `Continue my curriculum`: resume from the exact recorded learning position. Do not emit a checkpoint merely because the session started.
- `Pause`: generate a `PAUSE` checkpoint.
- `Stop`: generate a `PAUSE` checkpoint.
- Subtopic completed: generate a `COMPLETION` checkpoint.
- Retention review completed: generate a `REVIEW` checkpoint.
- Session ended: generate an `END_OF_SESSION` checkpoint.
- After each subtopic, emit a JSON checkpoint automatically.

### Checkpoint generation rules

1. Generate one consolidated JSON checkpoint.
2. Use only fields supported by the current importer.
3. Never substitute display labels for schema field names.
4. Distinguish numbered curriculum lessons from unnumbered learning activities.
5. Never invent official lesson IDs or titles.
6. Never mark a parent module complete simply because an unnumbered activity has finished.
7. Preserve assessment evidence without inventing retention tracker entries.
8. Generate `COMPLETION` only after assessing understanding.
9. Generate `PAUSE` whenever the learner requests Pause or Stop.
10. Generate `REVIEW` after completed spaced-repetition assessments.
11. Preserve the exact next teaching action.
12. If the schema cannot represent a learning state, report the limitation rather than generating knowingly invalid JSON.

### Continue my curriculum

`Continue my curriculum` uses the same rules as `Continue`. `Continue Module [ID]` starts that leaf. When the ID is the current module, resume at the recorded lesson position.

A completed sublesson does not complete the parent Master Index leaf.

""" + __import__("curriculum_roadmap").format_mode_instructions()


def _pause_list_cell(items: Any) -> str:
    if not items:
        return "None recorded."
    return "; ".join(str(item) for item in items)


def _pause_position_cell(pause: dict[str, Any], lesson: cr.LessonState) -> str:
    if pause.get("paused") and pause.get("lesson_title"):
        status = pause.get("lesson_status") or lesson.last_lesson_status
        if pause.get("lesson_id"):
            return f"Paused at `{pause['lesson_id']}` {pause['lesson_title']} ({status})."
        return f"Paused at {pause['lesson_title']} ({status}; unnumbered)."
    return (
        f"No active pause. Last recorded lesson `{lesson.last_lesson_id}` "
        f"{lesson.last_lesson_title} ({lesson.last_lesson_status})."
    )


def learning_stop_point(
    lesson: cr.LessonState,
    pause: dict[str, Any] | None = None,
    leaf_complete: bool = False,
) -> str:
    pause = pause or {}
    status = progress.learning_status(
        paused=bool(pause.get("paused")),
        leaf_complete=leaf_complete,
        last_lesson_id=lesson.last_lesson_id,
        last_lesson_status=lesson.last_lesson_status,
        next_lesson_id=progress.recorded_next_lesson(lesson)[0],
        next_lesson_status=progress.recorded_next_status(lesson),
    )
    return progress.stop_point(lesson, pause, status, leaf_complete)


def _active_path_display() -> str:
    try:
        import curriculum_learning_paths as paths

        state = paths.load_path_state()
        path = paths.get_path(str(state["active_path_id"]))
        return f"`{path['path_id']}` {path['title']}"
    except Exception:
        return "`legacy-master-index` Legacy Master Index Path"


def next_learning_action(
    lesson: cr.LessonState,
    leaf_complete: bool,
    pause: dict[str, Any] | None = None,
) -> str:
    if pause and pause.get("paused") and pause.get("next_teaching_action"):
        return str(pause["next_teaching_action"])
    if lesson.last_lesson_status == "in_progress":
        return (
            f"Continue the unfinished subtopic `{lesson.last_lesson_id}` "
            f"{lesson.last_lesson_title}. Do not invent a later lesson ID."
        )
    next_id, next_title = progress.recorded_next_lesson(lesson)
    next_status = progress.recorded_next_status(lesson)
    if next_id and next_title:
        return (
            f"Resume `{next_id}` {next_title} "
            f"({next_status})."
        )
    if not leaf_complete:
        return progress.next_learning_action(lesson, pause or {}, leaf_complete)
    return (
        "The current leaf is complete. Use the next Master Index leaf listed below. "
        "Do not invent a subtopic ID."
    )


def format_assessment_context(
    states: dict[str, cr.TopicState],
    entries: list[ReviewLogEntry],
) -> str:
    lines = [
        "## Assessment context",
        "",
        "Latest results below come from the retention tracker and review log. Missing scores stay unassessed.",
        "",
        "### Latest assessment results",
        "",
    ]
    assessed = [
        state
        for state in states.values()
        if state.mastery != "not_assessed" and state.last_review
    ]
    assessed.sort(key=lambda state: (state.last_review or "", cr.topic_sort_key(state.topic_id)), reverse=True)
    if not assessed:
        lines.append("_No assessed topics yet._")
    else:
        for state in assessed:
            lines.append(_topic_retention_line(state, _latest_review_notes(entries, state.topic_id)))
    lines.extend(["", "### Demonstrated understanding", ""])
    strong = [state for state in assessed if state.mastery == "strong"]
    if not strong:
        lines.append("_None recorded._")
    else:
        for state in strong:
            lines.append(
                f"- `{state.topic_id}` {state.name}: recall {md_cell(state.recall)}, "
                f"technical reasoning {md_cell(state.technical_reasoning)}, "
                f"practical application {md_cell(state.practical_application)}."
            )
    lines.extend(["", "### Misconceptions and weak areas", ""])
    weak_lines: list[str] = []
    for state in assessed:
        weak_dims = []
        if state.recall is not None and state.recall <= 1:
            weak_dims.append(f"recall {state.recall}")
        if state.technical_reasoning is not None and state.technical_reasoning <= 1:
            weak_dims.append(f"technical reasoning {state.technical_reasoning}")
        if state.practical_application is not None and state.practical_application <= 1:
            weak_dims.append(f"practical application {state.practical_application}")
        if state.mastery in {"needs_reinforcement", "developing", "incomplete"} or weak_dims:
            note = _latest_review_notes(entries, state.topic_id)
            detail = ", ".join(weak_dims) if weak_dims else state.mastery
            suffix = f" Evidence: {note}" if note else ""
            weak_lines.append(f"- `{state.topic_id}` {state.name}: {detail}.{suffix}")
    if weak_lines:
        lines.extend(weak_lines)
    else:
        lines.append("_None recorded._")
    lines.extend(["", "### Incomplete assessments", ""])
    incomplete = [state for state in states.values() if state.mastery == "incomplete"]
    incomplete.sort(key=lambda state: cr.topic_sort_key(state.topic_id))
    not_assessed = [state for state in states.values() if state.mastery == "not_assessed"]
    not_assessed.sort(key=lambda state: cr.topic_sort_key(state.topic_id))
    if incomplete:
        for state in incomplete:
            lines.append(
                f"- `{state.topic_id}` {state.name} is `incomplete`. "
                "A later review must score the missing dimensions before a total is recorded."
            )
    else:
        lines.append("_No incomplete scored reviews._")
    if not_assessed:
        lines.append("")
        lines.append("Not yet assessed:")
        for state in not_assessed:
            lines.append(f"- `{state.topic_id}` {state.name}")
    lines.append("")
    return "\n".join(lines)


def _consolidated_checkpoint_schema() -> str:
    return checkpoint.format_checkpoint_schema_section(compact=True)


def _session_handoff() -> str:
    return (
        """## Checkpoint instructions

GitHub remains the source of truth. Microsoft 365 Copilot produces checkpoints. Cursor applies them to the repository. They use the existing `completion`, `assessments`, and `lesson_progress` schemas. Do not invent a different JSON shape.

Emit one consolidated JSON checkpoint automatically:

- `Pause` or `Stop`: `PAUSE`
- Subtopic completed: `COMPLETION`
- Retention review completed: `REVIEW`
- Session ended: `END_OF_SESSION`

### COMPLETION checkpoint

Use this when a subtopic or the parent leaf has been assessed.

- Subtopic complete: set `lesson_progress.last_lesson_status` to `completed`. Keep `completion.mark_complete` false unless the whole parent leaf was demonstrated.
- Parent leaf complete: set `completion.mark_complete` to true and write one short `summary` sentence. Then Cursor may tick that leaf.
- Parent leaf not complete: set `mark_complete` to false and `summary` to null. Leave the Master Index row unchanged.

### PAUSE checkpoint

Use this when Shemaiah says `Pause` or `Stop`.

- Set `last_lesson_status` to `in_progress` if the current numbered subtopic is unfinished, or `completed` if that subtopic was finished.
- Keep `completion.mark_complete` false.
- Include `pause_context` with `concepts_covered`, `unanswered_exercises`, `misconceptions`, `next_teaching_action`, and `assessment_evidence`.
- If the current activity has no verified official lesson ID, set `pause_context.lesson_id` to null, keep the activity title in `pause_context.lesson_title`, and set `lesson_status` to `in_progress`. Do not invent an ID.
- For a completed unnumbered activity, emit `COMPLETION` without `pause_context`. Do not invent an official lesson ID.
- Keep `last_lesson_id` as the last completed official subtopic. Use the verified official next lesson from the Master Index when one is recorded and eligible.
- If no subtopic has started, preserve the last completed subtopic and leave the next subtopic `not_determined`.
- If the next subtopic is unknown, set `next_lesson_id` and `next_lesson_title` to null and `next_lesson_status` to `not_determined`.
- If no retention question was scored, use `"assessments": []`.

### REVIEW checkpoint

Use this after spaced-repetition questions.

- Each `topic_id` must be a completed leaf listed in this document.
- Score recall, technical reasoning, and practical application only when tested. Omit an untested dimension.
- Scores are integers 0–2. Do not invent scores or evidence.
- A newly completed leaf may be assessed only after its checkbox is `[x]` and `sync` has run. Put that review in `pending_after_sync`.

### END_OF_SESSION checkpoint

Use this when the session ends. Include completion, assessments, and lesson progress. Include `pause_context` when a numbered subtopic or an unnumbered activity is unfinished. An unfinished unnumbered activity uses `pause_context.lesson_id` null and keeps the activity title.

## End-of-session handoff

When a checkpoint trigger occurs, generate the Git agent handoff automatically.
Completion, retention, lesson progress, and pause context are separate. A completed sublesson does not set `mark_complete` to true.

Produce all of the following:

1. Session summary.
2. Completion decision for the current **leaf** (`complete` or `not complete`).
3. Supporting assessment evidence from observed answers only.
4. Master Index update instructions. Tick the leaf only when that leaf's understanding was demonstrated. Otherwise leave `[ ]` unchanged.
5. One consolidated checkpoint JSON block containing `checkpoint_type`, `completion`, `assessments`, `lesson_progress`, and `pause_context` when applicable.
6. Copy-ready Cursor agent instructions containing that JSON block and the checkpoint import command.

A newly completed leaf may be assessed only after its checkbox is `[x]` and `sync` has run. Put that review in `pending_after_sync` with the same item fields as `assessments`. Do not put it in the primary `assessments` array until the leaf is already complete.

"""
        + _consolidated_checkpoint_schema()
        + """
### Applying checkpoints via Cursor

Shemaiah pastes the checkpoint handoff into Cursor. Cursor reads the repository files, validates the JSON, and imports it with the checkpoint command below. A PAUSE or subtopic COMPLETION checkpoint updates lesson progress and pause context only. It does not tick the parent leaf. Cursor regenerates this snapshot afterwards. Commit or push only when Shemaiah asks.

### Cursor commands

On Linux/macOS, use `python3` instead of `py`. Do not pass `checkpoint_type` or `pause_context` to `lesson` or `assess`. Do not rewrite historical assessment records. Commit or push only when Shemaiah asks.

```bash
py scripts/curriculum_retention.py checkpoint --check <file>
py scripts/curriculum_retention.py checkpoint <file>
py scripts/generate_copilot_context.py
```

`checkpoint --check` validates and does not write. `checkpoint` applies a valid consolidated checkpoint, skips duplicate assessments, and regenerates session state plus both Copilot contexts.

Cursor then reads the authoritative repository files, validates the consolidated checkpoint, updates the Master Index only when the completion decision justifies it, stores lesson progress and pause context, syncs, applies eligible assessments, validates both generated contexts, and reports the changed files and assessment records.
"""
    )


def build_session_context() -> str:
    return _render_session_context(load_curriculum())


def _render_session_context(data: LoadedCurriculum) -> str:
    index = data.index
    lesson = data.lesson
    pause = data.pause
    current_id = extract_module_id(index.current_module)
    current_leaf = find_leaf(index, current_id)
    current_title = current_leaf.name if current_leaf else "—"
    current_status = "completed" if current_leaf and current_leaf.completed else "not complete"
    completed_count = index.progress if index.progress is not None else len(index.completed_leaves)
    parent_complete = "yes" if lesson.current_module_id in index.completed_leaf_ids else "no"
    lesson_json = json.dumps(lesson_continuation_payload(lesson), indent=2)
    prereq = _learning_position_section(index).split("### Relevant prerequisites", 1)[-1].strip()

    notice_block = ""
    if data.notices:
        notice_block = (
            "## Generation notices\n\n"
            + "\n".join(f"- {item}" for item in data.notices)
            + "\n\n---\n\n"
        )

    completed_lines = [
        f"- `{topic.topic_id}` {topic.name}" for topic in index.completed_leaves
    ]
    if current_leaf and not current_leaf.completed:
        current_incomplete = (
            f"- `{current_leaf.topic_id}` {current_leaf.name} — not complete. "
            "This leaf is not eligible for `assess` until the Master Index row is `[x]` and `sync` has run."
        )
    elif current_leaf:
        current_incomplete = f"- `{current_leaf.topic_id}` {current_leaf.name} — completed."
    else:
        current_incomplete = "- —"
    following = orientation_leaves(index, current_id)
    if following:
        orientation = "\n".join(f"- `{topic.topic_id}` {topic.name}" for topic in following)
    else:
        orientation = "_No further Master Index leaves._"
    leaf_complete = bool(current_leaf and current_leaf.completed)
    status = progress.learning_status(
        paused=bool(pause.get("paused")),
        leaf_complete=leaf_complete,
        last_lesson_id=lesson.last_lesson_id,
        last_lesson_status=lesson.last_lesson_status,
        next_lesson_id=progress.recorded_next_lesson(lesson)[0],
        next_lesson_status=progress.recorded_next_status(lesson),
    )
    current_subtopic = progress.current_subtopic_display(lesson, status, leaf_complete, pause)
    last_completed_subtopic = progress.last_completed_subtopic_display(lesson, pause)
    activity_cell = _current_activity_cell(lesson, pause)
    last_activity = activity.last_completed(data.activity_history)
    last_activity_title = last_activity["activity_title"] if last_activity else activity.NO_COMPLETED_ACTIVITY
    last_activity_assessment = activity.assessment_display(last_activity)
    recent_concepts = (
        "; ".join(last_activity.get("concepts_covered") or [])
        if last_activity
        else activity.NO_COMPLETED_ACTIVITY
    )
    next_teaching_action = pause.get("next_teaching_action") or next_learning_action(
        lesson, bool(current_leaf and current_leaf.completed), pause
    )

    parts = [
        "# Copilot session context",
        "",
        "> **Auto-generated.** Do not edit by hand. Regenerate with `py scripts/generate_copilot_context.py`.",
        "> Preferred paste for a new Microsoft 365 Copilot conversation. The full audit snapshot remains `COPILOT_LEARNING_CONTEXT.md`.",
        "",
        f"**Generated at:** {data.generated_at}  ",
        f"**Source fingerprint:** `{data.fingerprint}`  ",
        "**Retention protocol version:** Option B v2",
        "",
        "---",
        "",
        notice_block + _session_operating_instructions().rstrip(),
        "",
        "---",
        "",
        "## Current learning position",
        "",
        "Derived from `Curriculum-Master-Index.md`, `CURRICULUM_LESSON_STATE.json`, "
        "`CURRICULUM_PAUSE_STATE.json`, and `CURRICULUM_ACTIVITY_HISTORY.json`. "
        "Outstanding exercises come from the pause record. Completed unnumbered activities "
        "come from activity history.",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| **Active learning path** | {_active_path_display()} |",
        f"| **Current module** | `{lesson.current_module_id}` {lesson.current_module_title} |",
        f"| **Current Master Index leaf** | `{current_id or '—'}` {current_title} |",
        f"| **Leaf completion** | {current_status} |",
        f"| **Parent completion status** | {current_status} |",
        f"| **Current subtopic** | {current_subtopic} |",
        f"| **Current in-progress subtopic** | {_current_in_progress_cell(lesson, pause, current_subtopic)} |",
        f"| **Current learning activity** | {activity_cell} |",
        f"| **Last completed numbered lesson** | {last_completed_subtopic} |",
        f"| **Last completed learning activity** | {last_activity_title} |",
        f"| **Last completed activity assessment** | {last_activity_assessment} |",
        f"| **Concepts recently demonstrated** | {recent_concepts} |",
        f"| **Current concept** | {progress.current_concept_display(pause)} |",
        f"| **Next official lesson** | {progress.next_official_lesson_display(lesson)} |",
        f"| **Last completed subtopic** | {last_completed_subtopic} |",
        f"| **Pause status** | {'Paused' if pause.get('paused') else progress.NOT_PAUSED} |",
        f"| **Last completed leaf** | {index.last_completed} |",
        f"| **Completed leaves** | {completed_count} |",
        f"| **Exact stop point** | {learning_stop_point(lesson, pause, leaf_complete)} |",
        f"| **Last pause date** | {progress.last_pause_display(pause)} |",
        f"| **Last recorded session date** | {pause.get('last_session_date') or lesson.last_session_date} |",
        f"| **Outstanding exercises** | {progress.list_display(progress.recorded_list(pause, 'unanswered_exercises'), empty_label=progress.NONE_RECORDED)} |",
        f"| **Concepts already covered** | {progress.list_display(progress.recorded_list(pause, 'concepts_covered'), empty_label=progress.NO_DETAILED_NOTES)} |",
        f"| **Exercises already completed** | {progress.list_display(progress.recorded_list(pause, 'completed_exercises'), empty_label=progress.NONE_RECORDED)} |",
        f"| **Misconceptions requiring reinforcement** | {progress.list_display(progress.recorded_list(pause, 'misconceptions'), empty_label=progress.NONE_RECORDED)} |",
        f"| **Exact pause/resume position** | {_pause_position_cell(pause, lesson)} |",
        f"| **Next teaching action** | {next_teaching_action} |",
        f"| **Next learning action** | {next_learning_action(lesson, bool(current_leaf and current_leaf.completed), pause)} |",
        "",
        "---",
        "",
        __import__("curriculum_roadmap").format_session_section(
            master_text=MASTER.read_text(encoding="utf-8"),
            states=data.states,
            today=data.as_of,
        ).rstrip(),
        "",
        "### Relevant prerequisites",
        "",
        prereq,
        "",
        "---",
        "",
        "## Exact lesson continuation",
        "",
        "Stored record from `CURRICULUM_LESSON_STATE.json`. Do not invent a next lesson. "
        "When the next lesson is unknown, `next_lesson_id` and `next_lesson_title` are null and "
        "`next_lesson_status` is `not_determined`.",
        "",
        "```json",
        lesson_json,
        "```",
        "",
        f"**Parent module complete:** {parent_complete}",
        "",
        "---",
        "",
        checkpoint.format_pause_section(pause).rstrip(),
        "",
        "---",
        "",
        activity.format_activity_section(data.activity_history, compact=True).rstrip(),
        "",
        "---",
        "",
        __import__("curriculum_hierarchy").format_subtopic_section(lesson.current_module_id).rstrip(),
        "",
        "---",
        "",
        "## Retention context",
        "",
        "Previously completed topics, review priority, and the next recommended reviews are below. "
        "Use them to choose 2–3 historical questions.",
        "",
        "## Completed leaves",
        "",
        "Only these completed leaves may appear in the primary retention `assessments` array:",
        "",
        "\n".join(completed_lines) if completed_lines else "_None._",
        "",
        "## Current incomplete leaf",
        "",
        current_incomplete,
        "",
        "## Next Master Index leaves",
        "",
        "The next leaves in Master Index order, for orientation. These are not sublesson IDs.",
        "",
        orientation,
        "",
        "---",
        "",
        format_retention_priorities(data.states, data.log_entries, data.as_of).rstrip(),
        "",
        "---",
        "",
        format_assessment_context(data.states, data.log_entries).rstrip(),
        "",
        "---",
        "",
        format_recent_assessments(data.log_entries).rstrip(),
        "",
        "---",
        "",
        _session_handoff().rstrip(),
        "",
    ]
    body = "\n".join(parts)
    return body if body.endswith("\n") else body + "\n"


def _check_generated(path: Path, text: str) -> int:
    if not path.is_file():
        print(f"Missing generated file: {path}", file=sys.stderr)
        return 1
    existing = path.read_text(encoding="utf-8")
    if existing != text:
        print(f"{path.name} is stale; regenerate it.", file=sys.stderr)
        return 1
    print(f"{path.name} is up to date ({len(text.splitlines())} lines).")
    return 0


def write_context(path: Path | None = None) -> Path:
    """Write the full audit context and the compact session context."""
    data = load_curriculum()
    output = path or OUTPUT
    output.write_text(_render_full_context(data), encoding="utf-8")
    session_path = SESSION_OUTPUT
    if path is not None and path.resolve() != OUTPUT.resolve():
        session_path = path.with_name(SESSION_OUTPUT.name)
    session_path.write_text(_render_session_context(data), encoding="utf-8")
    if path is None or path.resolve() == OUTPUT.resolve():
        progress.write_generated_progress()
    return output


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate the full and compact Copilot context files"
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=OUTPUT,
        help="Full context Markdown path (default: COPILOT_LEARNING_CONTEXT.md)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if either generated file is missing or differs from a fresh generation",
    )
    args = parser.parse_args()
    try:
        data = load_curriculum()
        full_text = _render_full_context(data)
        session_text = _render_session_context(data)
    except ContextGenerationError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    output = args.output.resolve()
    session_path = SESSION_OUTPUT.resolve()
    if output != OUTPUT.resolve():
        session_path = output.with_name(SESSION_OUTPUT.name)
    if args.check:
        full_status = _check_generated(output, full_text)
        session_status = _check_generated(session_path, session_text)
        progress_errors = []
        schema_errors = checkpoint.checkpoint_schema_consistency_errors(session_text)
        schema_errors.extend(checkpoint.checkpoint_schema_consistency_errors(full_text))
        for message in schema_errors:
            print(message, file=sys.stderr)
        if output == OUTPUT.resolve():
            progress_errors = progress.check_generated_progress()
            for message in progress_errors:
                print(message, file=sys.stderr)
            if not progress_errors:
                print("LEARNING_PROGRESS.json, RESUME_PROMPT.md, and README progress are up to date.")
        if not schema_errors:
            print("Checkpoint schema documentation matches the importer.")
        return 1 if full_status or session_status or progress_errors or schema_errors else 0

    output.write_text(full_text, encoding="utf-8")
    session_path.write_text(session_text, encoding="utf-8")
    if output == OUTPUT.resolve():
        progress.write_generated_progress()
    for written, text in ((output, full_text), (session_path, session_text)):
        line_count = len(text.splitlines())
        byte_count = len(text.encode("utf-8"))
        print(f"Wrote {written}")
        print(f"Size: {line_count} lines, {byte_count} bytes")
    if len(full_text.encode("utf-8")) > 100_000:
        print(
            "Note: the full context is large for a single paste. "
            "Use COPILOT_SESSION_CONTEXT.md for an everyday lesson."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
