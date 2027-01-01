#!/usr/bin/env python3
"""Curriculum retention: sync, assess, and session state (Option B v2)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
MASTER = REPO_ROOT / "Curriculum-Master-Index.md"
RETENTION = REPO_ROOT / "CURRICULUM_RETENTION.md"
REVIEW_LOG = REPO_ROOT / "CURRICULUM_REVIEW_LOG.md"
SESSION_STATE = REPO_ROOT / "CURRICULUM_SESSION_STATE.md"
LESSON_STATE = REPO_ROOT / "CURRICULUM_LESSON_STATE.json"
RETENTION_PROTOCOL_VERSION = "Option B v2"
LESSON_ID_RE = re.compile(r"^\d+(?:\.\d+)+$")
STORED_LESSON_KEYS = (
    "current_module_id",
    "current_module_title",
    "last_lesson_id",
    "last_lesson_title",
    "last_lesson_status",
    "next_lesson_id",
    "next_lesson_title",
    "next_lesson_status",
    "last_session_date",
)
LAST_LESSON_STATUSES = frozenset({"completed", "in_progress"})
KNOWN_NEXT_LESSON_STATUSES = frozenset({"not_started", "in_progress"})

ROW_RE = re.compile(
    r"^\|\s*\[x\]\s*\|\s*`([^`]+)`\s+([^|]+)\|",
    re.MULTILINE,
)
ALL_LEAF_RE = re.compile(
    r"^\|\s*\[[ xX]\]\s*\|\s*`([^`]+)`\s+([^|]+)\|",
    re.MULTILINE,
)
TRACKER_TABLE_START = "## Tracker"


def topic_sort_key(topic_id: str) -> list[int]:
    return [int(p) for p in topic_id.split(".")]


def parse_master_progress_count() -> int | None:
    text = MASTER.read_text(encoding="utf-8")
    m = re.search(r"\*\*Progress:\*\*\s*(\d+)\s*topics completed", text)
    return int(m.group(1)) if m else None


def parse_master_learning_position() -> dict[str, str]:
    text = MASTER.read_text(encoding="utf-8")
    fields = ("Current module", "Next module", "Last completed module")
    out: dict[str, str] = {}
    for label in fields:
        pat = rf"\*\*{re.escape(label)}\*\*\s*\|\s*`([^`]+)`\s*([^|\n]+)"
        m = re.search(pat, text)
        if m:
            out[label] = f"`{m.group(1).strip()}` {m.group(2).strip()}"
        else:
            out[label] = "—"
    return out


def parse_master_completed() -> dict[str, str]:
    import curriculum_hierarchy as hierarchy

    return hierarchy.parse_master_completed_leaves(MASTER.read_text(encoding="utf-8"))


def parse_master_leaves() -> dict[str, str]:
    """Return every Master Index leaf id and title, completed or not.

    Official numbered subtopics nested beneath a leaf are excluded.
    """
    import curriculum_hierarchy as hierarchy

    return hierarchy.parse_master_leaves(MASTER.read_text(encoding="utf-8"))


class LessonStateError(RuntimeError):
    """Raised when lesson continuation state is missing or invalid."""


@dataclass
class LessonState:
    current_module_id: str
    current_module_title: str
    last_lesson_id: str
    last_lesson_title: str
    last_lesson_status: str
    next_lesson_id: str | None
    next_lesson_title: str | None
    next_lesson_status: str
    last_session_date: str


def _lesson_under_module(lesson_id: str, module_id: str) -> bool:
    return lesson_id == module_id or lesson_id.startswith(module_id + ".")


def _progress_object(payload: Any) -> tuple[dict[str, Any] | None, list[str]]:
    if not isinstance(payload, dict):
        return None, ["Lesson payload must be a JSON object."]
    if "lesson_progress" in payload:
        progress = payload["lesson_progress"]
        if not isinstance(progress, dict):
            return None, ["lesson_progress must be an object."]
        return progress, []
    if "module_id" in payload:
        return payload, []
    return None, ["lesson_progress object is required."]


def _valid_iso_date(value: Any) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _check_lesson_id(
    lesson_id: Any,
    field: str,
    module_id: str | None,
    leaves: dict[str, str],
) -> list[str]:
    if not isinstance(lesson_id, str) or not LESSON_ID_RE.match(lesson_id):
        return [
            f"{field} must be a hierarchical lesson ID: a Master Index leaf, "
            "or a sublesson under the current module."
        ]
    if module_id and not (_lesson_under_module(lesson_id, module_id) or lesson_id in leaves):
        return [
            f"{field} `{lesson_id}` is neither under module `{module_id}` "
            "nor a Master Index leaf. Supply only a real curriculum ID."
        ]
    import curriculum_hierarchy as hierarchy

    try:
        import curriculum_prerequisites as prereq

        if lesson_id in prereq.reserved_ids():
            return [
                f"{field} `{lesson_id}` is a reserved historical ID and cannot be used."
            ]
        if lesson_id in prereq.reference_ids():
            return [
                f"{field} `{lesson_id}` is a documentation-only reference-syllabus ID "
                "and cannot be used as an official lesson."
            ]
    except Exception:
        if lesson_id in {"1.6.3.1", "1.6.3.2", "1.6.3.3", "1.6.3.4", "1.6.3.5"}:
            return [
                f"{field} `{lesson_id}` is a reserved historical ID and cannot be used."
            ]

    official = hierarchy.official_subtopics_for_leaf(module_id) if module_id else []
    if official and lesson_id not in leaves and lesson_id != module_id:
        official_ids = {item["topic_id"] for item in official}
        if lesson_id not in official_ids:
            return [
                f"{field} `{lesson_id}` is not an official numbered subtopic of "
                f"`{module_id}`. Do not invent lesson IDs."
            ]
    return []


def _check_lesson_title(
    title: Any,
    field: str,
    lesson_id: str | None,
    leaves: dict[str, str],
) -> list[str]:
    if not isinstance(title, str) or not title.strip() or "\n" in title or "|" in title:
        return [f"{field} must be a non-empty single-line title supplied with the lesson."]
    cleaned = title.strip()
    if cleaned in {"—", "-", "null"} or len(cleaned) > 200:
        return [f"{field} must be the lesson title supplied with the lesson."]
    if isinstance(lesson_id, str) and lesson_id in leaves and cleaned != leaves[lesson_id]:
        return [
            f"{field} for Master Index leaf `{lesson_id}` must be `{leaves[lesson_id]}`."
        ]
    import curriculum_hierarchy as hierarchy

    official = hierarchy.official_titles()
    if isinstance(lesson_id, str) and lesson_id in official and lesson_id not in leaves:
        if cleaned != official[lesson_id]:
            return [
                f"{field} for official subtopic `{lesson_id}` must be `{official[lesson_id]}`."
            ]
    return []


def validate_lesson_progress(
    payload: Any,
    leaves: dict[str, str] | None = None,
) -> list[str]:
    """Return validation errors for a lesson_progress payload. Empty means valid.

    This does not read or write completion ticks, retention scores, or the review log.
    It does not fill in a next lesson when the payload leaves that unknown.
    """
    catalog = parse_master_leaves() if leaves is None else leaves
    progress, errors = _progress_object(payload)
    if progress is None:
        return errors

    module_id = progress.get("module_id")
    if not isinstance(module_id, str) or module_id not in catalog:
        errors.append(
            "lesson_progress.module_id must be a Master Index leaf. "
            "Parent groupings and Phase complete rows are not modules."
        )
        module_id = None

    last_id = progress.get("last_lesson_id")
    errors.extend(_check_lesson_id(last_id, "last_lesson_id", module_id, catalog))
    if isinstance(last_id, str):
        errors.extend(
            _check_lesson_title(progress.get("last_lesson_title"), "last_lesson_title", last_id, catalog)
        )
    else:
        errors.extend(
            _check_lesson_title(progress.get("last_lesson_title"), "last_lesson_title", None, catalog)
        )

    last_status = progress.get("last_lesson_status")
    if last_status not in LAST_LESSON_STATUSES:
        errors.append("last_lesson_status must be completed or in_progress.")

    if "next_lesson_id" not in progress:
        errors.append(
            "next_lesson_id is required. Use null when the next lesson is not determined."
        )
        next_id = None
    else:
        next_id = progress.get("next_lesson_id")

    if next_id is None:
        if progress.get("next_lesson_title") is not None:
            errors.append("next_lesson_title must be null when next_lesson_id is null.")
        if progress.get("next_lesson_status") != "not_determined":
            errors.append(
                "next_lesson_status must be not_determined when next_lesson_id is null."
            )
    elif next_id is not None and "next_lesson_id" in progress:
        errors.extend(_check_lesson_id(next_id, "next_lesson_id", module_id, catalog))
        if progress.get("next_lesson_status") not in KNOWN_NEXT_LESSON_STATUSES:
            errors.append(
                "next_lesson_status must be not_started or in_progress when a next lesson is named."
            )
        errors.extend(
            _check_lesson_title(
                progress.get("next_lesson_title"),
                "next_lesson_title",
                next_id if isinstance(next_id, str) else None,
                catalog,
            )
        )

    if not _valid_iso_date(progress.get("last_session_date")):
        errors.append("last_session_date must be YYYY-MM-DD.")
    return errors


def lesson_record_from_progress(
    progress: dict[str, Any],
    leaves: dict[str, str],
) -> dict[str, Any]:
    module_id = progress["module_id"]
    next_title = progress["next_lesson_title"]
    return {
        "current_module_id": module_id,
        "current_module_title": leaves[module_id],
        "last_lesson_id": progress["last_lesson_id"],
        "last_lesson_title": progress["last_lesson_title"].strip(),
        "last_lesson_status": progress["last_lesson_status"],
        "next_lesson_id": progress["next_lesson_id"],
        "next_lesson_title": None if next_title is None else next_title.strip(),
        "next_lesson_status": progress["next_lesson_status"],
        "last_session_date": progress["last_session_date"],
    }


def validate_stored_lesson_state(
    data: Any,
    leaves: dict[str, str] | None = None,
) -> list[str]:
    catalog = parse_master_leaves() if leaves is None else leaves
    if not isinstance(data, dict):
        return ["Lesson state must be a JSON object."]
    errors: list[str] = []
    missing = [key for key in STORED_LESSON_KEYS if key not in data]
    extra = [key for key in data if key not in STORED_LESSON_KEYS]
    if missing:
        errors.append("Lesson state is missing: " + ", ".join(missing) + ".")
    if extra:
        errors.append("Lesson state has unsupported fields: " + ", ".join(extra) + ".")
    if missing:
        return errors
    progress = {
        "module_id": data.get("current_module_id"),
        "last_lesson_id": data.get("last_lesson_id"),
        "last_lesson_title": data.get("last_lesson_title"),
        "last_lesson_status": data.get("last_lesson_status"),
        "next_lesson_id": data.get("next_lesson_id"),
        "next_lesson_title": data.get("next_lesson_title"),
        "next_lesson_status": data.get("next_lesson_status"),
        "last_session_date": data.get("last_session_date"),
    }
    module_id = data.get("current_module_id")
    last_id = data.get("last_lesson_id")
    progressed = _stored_completed_leaf_transition(data, catalog)
    if progressed:
        errors.extend(_validate_progressed_lesson_state(data, catalog))
    else:
        errors.extend(validate_lesson_progress({"lesson_progress": progress}, catalog))
    title = data.get("current_module_title")
    if isinstance(module_id, str) and module_id in catalog and title != catalog[module_id]:
        errors.append(
            f"current_module_title must match the Master Index leaf name `{catalog[module_id]}`."
        )
    elif not isinstance(title, str) or not title.strip():
        errors.append("current_module_title must match the Master Index leaf name.")
    if progressed and isinstance(last_id, str) and isinstance(module_id, str):
        if last_id == module_id or last_id.startswith(str(module_id) + "."):
            errors.append(
                "Progressed lesson state must keep the last completed official lesson "
                "from the previous leaf."
            )
    return errors


def _leaf_order(leaves: dict[str, str]) -> list[str]:
    return list(leaves)


def _parent_leaf_of(lesson_id: str, leaves: dict[str, str]) -> str | None:
    if lesson_id in leaves:
        return lesson_id
    parts = lesson_id.split(".")
    while len(parts) > 1:
        parts = parts[:-1]
        candidate = ".".join(parts)
        if candidate in leaves:
            return candidate
    return None


def _stored_completed_leaf_transition(data: dict[str, Any], leaves: dict[str, str]) -> bool:
    module_id = data.get("current_module_id")
    last_id = data.get("last_lesson_id")
    if not isinstance(module_id, str) or not isinstance(last_id, str):
        return False
    if last_id == module_id or last_id.startswith(module_id + "."):
        return False
    return data.get("last_lesson_status") == "completed"


def _validate_progressed_lesson_state(
    data: dict[str, Any],
    leaves: dict[str, str],
) -> list[str]:
    """Allow stored continuation to name the next leaf while keeping the last completed lesson."""
    errors: list[str] = []
    module_id = data.get("current_module_id")
    last_id = data.get("last_lesson_id")
    if not isinstance(module_id, str) or module_id not in leaves:
        errors.append("current_module_id must be a Master Index leaf.")
        return errors
    if module_id in parse_master_completed():
        errors.append("Progressed lesson state cannot keep a completed leaf as the current module.")
    if not isinstance(last_id, str) or not LESSON_ID_RE.match(last_id):
        errors.append("last_lesson_id must be a hierarchical lesson ID.")
        return errors
    previous_leaf = _parent_leaf_of(last_id, leaves)
    if previous_leaf is None:
        errors.append(f"last_lesson_id `{last_id}` is not an official curriculum ID.")
        return errors
    order = _leaf_order(leaves)
    path_aware = False
    try:
        import curriculum_learning_paths as paths

        if paths.active_path_id() != paths.LEGACY_PATH_ID:
            path_aware = True
            order = paths.progression_leaf_ids()
    except Exception:
        path_aware = False
    if previous_leaf not in leaves or module_id not in leaves:
        errors.append("Progressed lesson state references an unknown Master Index leaf.")
        return errors
    if not path_aware and (
        previous_leaf not in order
        or module_id not in order
        or order.index(previous_leaf) >= order.index(module_id)
    ):
        errors.append("last_lesson_id must belong to a previous Master Index leaf.")
    if previous_leaf not in parse_master_completed():
        errors.append(
            f"Cannot continue on `{module_id}` until previous leaf `{previous_leaf}` is complete."
        )
    errors.extend(_check_lesson_title(data.get("last_lesson_title"), "last_lesson_title", last_id, leaves))
    if data.get("last_lesson_status") != "completed":
        errors.append("Progressed lesson state requires last_lesson_status completed.")
    next_id = data.get("next_lesson_id")
    if next_id is None:
        if data.get("next_lesson_title") is not None:
            errors.append("next_lesson_title must be null when next_lesson_id is null.")
        if data.get("next_lesson_status") != "not_determined":
            errors.append("next_lesson_status must be not_determined when next_lesson_id is null.")
    else:
        errors.extend(_check_lesson_id(next_id, "next_lesson_id", module_id, leaves))
        if data.get("next_lesson_status") not in KNOWN_NEXT_LESSON_STATUSES:
            errors.append(
                "next_lesson_status must be not_started or in_progress when a next lesson is named."
            )
        errors.extend(
            _check_lesson_title(
                data.get("next_lesson_title"),
                "next_lesson_title",
                next_id if isinstance(next_id, str) else None,
                leaves,
            )
        )
    if not _valid_iso_date(data.get("last_session_date")):
        errors.append("last_session_date must be YYYY-MM-DD.")
    official = __import__("curriculum_hierarchy").official_subtopics_for_leaf(previous_leaf)
    if official and last_id not in leaves and last_id != previous_leaf:
        official_ids = {item["topic_id"] for item in official}
        if last_id not in official_ids:
            errors.append(
                f"last_lesson_id `{last_id}` is not an official numbered subtopic of `{previous_leaf}`."
            )
    return errors


def load_lesson_state() -> LessonState:
    if not LESSON_STATE.is_file():
        raise LessonStateError(f"Required lesson state file is missing: {LESSON_STATE.name}")
    try:
        data = json.loads(LESSON_STATE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise LessonStateError(f"Could not read {LESSON_STATE.name}: {exc}") from exc
    errors = validate_stored_lesson_state(data)
    if errors:
        raise LessonStateError(
            f"{LESSON_STATE.name} is invalid: " + "; ".join(errors)
        )
    return LessonState(
        current_module_id=data["current_module_id"],
        current_module_title=data["current_module_title"],
        last_lesson_id=data["last_lesson_id"],
        last_lesson_title=data["last_lesson_title"],
        last_lesson_status=data["last_lesson_status"],
        next_lesson_id=data["next_lesson_id"],
        next_lesson_title=data["next_lesson_title"],
        next_lesson_status=data["next_lesson_status"],
        last_session_date=data["last_session_date"],
    )


def format_exact_lesson_section(state: LessonState, parent_complete: bool) -> str:
    """Render lesson continuation from persistent state. No lesson IDs are fixed here."""
    last_label = (
        "Last completed lesson" if state.last_lesson_status == "completed" else "Last lesson"
    )
    if state.next_lesson_id and state.next_lesson_title:
        next_value = (
            f"`{state.next_lesson_id}` {state.next_lesson_title} ({state.next_lesson_status})"
        )
    else:
        import curriculum_hierarchy as hierarchy

        next_id, next_title, next_status = hierarchy.next_lesson_from_hierarchy(
            state.current_module_id,
            last_lesson_status=state.last_lesson_status,
        )
        blocked = hierarchy.blocked_next_lesson_message(state.current_module_id)
        if not blocked:
            blocked = hierarchy.blocked_transition_message(state.current_module_id)
        if next_id and next_title:
            next_value = f"`{next_id}` {next_title} ({next_status})"
        elif blocked:
            next_value = blocked
        else:
            next_value = "not determined"
    parent_value = "yes" if parent_complete else "no"
    return (
        "## Exact Lesson Continuation State\n"
        "\n"
        "Generated from `CURRICULUM_LESSON_STATE.json`. "
        "Lesson position is separate from Master Index completion and retention scores. "
        "A completed lesson does not mark the parent module complete.\n"
        "\n"
        "| Field | Value |\n"
        "| --- | --- |\n"
        f"| **Current Master Index module** | `{state.current_module_id}` {state.current_module_title} |\n"
        f"| **Parent module complete** | {parent_value} |\n"
        f"| **{last_label}** | `{state.last_lesson_id}` {state.last_lesson_title} |\n"
        f"| **Last lesson status** | {state.last_lesson_status} |\n"
        f"| **Next lesson** | {next_value} |\n"
        f"| **Last learning session** | {state.last_session_date} |\n"
    )


def cmd_lesson(path: Path | None, check_only: bool = False) -> int:
    """Validate lesson_progress and, unless check_only, store it.

    Does not change Master Index completion, retention scores, or the review log.
    Does not invent a next lesson when the payload leaves it unknown.
    """
    try:
        raw = path.read_text(encoding="utf-8") if path else sys.stdin.read()
    except OSError as exc:
        print(f"Could not read lesson payload: {exc}", file=sys.stderr)
        return 1
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"Lesson payload is not valid JSON: {exc}", file=sys.stderr)
        return 1
    leaves = parse_master_leaves()
    errors = validate_lesson_progress(payload, leaves)
    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        return 1
    if check_only:
        print("Lesson progress is valid.")
        return 0
    progress, _ = _progress_object(payload)
    assert progress is not None
    import curriculum_hierarchy as hierarchy

    record = hierarchy.refresh_lesson_record(lesson_record_from_progress(progress, leaves))
    LESSON_STATE.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    write_session_state()
    print(
        f"Updated {LESSON_STATE.name} for module {record['current_module_id']} "
        f"lesson {record['last_lesson_id']}."
    )
    return 0


def classify(total: int) -> str:
    if total <= 2:
        return "needs_reinforcement"
    if total <= 4:
        return "developing"
    return "strong"


def interval_days(classification: str, consecutive_strong_after: int) -> int:
    if classification == "needs_reinforcement":
        return 1
    if classification == "developing":
        return 3
    if consecutive_strong_after <= 1:
        return 7
    if consecutive_strong_after == 2:
        return 14
    if consecutive_strong_after == 3:
        return 30
    return 60


def md_cell(value: Any) -> str:
    if value is None or value == "":
        return "—"
    return str(value)


@dataclass
class TopicState:
    topic_id: str
    name: str
    mastery: str = "not_assessed"
    last_review: str | None = None
    next_review: str | None = None
    consecutive_strong: int = 0
    recall: int | None = None
    technical_reasoning: int | None = None
    practical_application: int | None = None
    total: int | None = None


def _strip_topic_id(cell: str) -> str:
    cell = cell.strip()
    m = re.match(r"`([^`]+)`", cell)
    return m.group(1).strip() if m else cell.strip("` ")


def _parse_tracker_row(line: str) -> TopicState | None:
    line = line.strip()
    if not line.startswith("|") or "`" not in line:
        return None
    cells = [c.strip() for c in line.strip("|").split("|")]
    if len(cells) < 10:
        return None
    tid = _strip_topic_id(cells[0])
    if not tid or tid == "Topic ID" or not re.match(r"^\d+(\.\d+)*$", tid):
        return None

    def parse_score(s: str) -> int | None:
        if s in ("—", "-", ""):
            return None
        return int(s)

    def parse_date(s: str) -> str | None:
        if s in ("—", "-", ""):
            return None
        return s

    return TopicState(
        topic_id=tid,
        name=cells[1].strip(),
        mastery=cells[2].strip(),
        last_review=parse_date(cells[3]),
        next_review=parse_date(cells[4]),
        consecutive_strong=int(cells[5]),
        recall=parse_score(cells[6]),
        technical_reasoning=parse_score(cells[7]),
        practical_application=parse_score(cells[8]),
        total=parse_score(cells[9]),
    )


def parse_tracker() -> dict[str, TopicState]:
    text = RETENTION.read_text(encoding="utf-8")
    start = text.find(TRACKER_TABLE_START)
    if start == -1:
        raise RuntimeError("Tracker section not found in CURRICULUM_RETENTION.md")
    end = text.find("\n---\n\n## Due for review", start)
    chunk = text[start:end] if end != -1 else text[start:]
    states: dict[str, TopicState] = {}
    for line in chunk.splitlines():
        row = _parse_tracker_row(line)
        if row:
            states[row.topic_id] = row
    return states


def format_tracker_row(state: TopicState) -> str:
    return (
        f"| `{state.topic_id}` | {state.name} | {state.mastery} | "
        f"{md_cell(state.last_review)} | {md_cell(state.next_review)} | "
        f"{state.consecutive_strong} | {md_cell(state.recall)} | "
        f"{md_cell(state.technical_reasoning)} | {md_cell(state.practical_application)} | "
        f"{md_cell(state.total)} |"
    )


def build_tracker_table(states: dict[str, TopicState], order: list[str]) -> str:
    header = (
        "| Topic ID | Topic | Mastery | Last review | Next review | "
        "Consecutive strong | Recall | Technical reasoning | "
        "Practical application | Total |"
    )
    sep = "| :--- | --- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |"
    rows = [header, sep]
    for tid in order:
        if tid in states:
            rows.append(format_tracker_row(states[tid]))
    return "\n".join(rows)


def _topic_list_table(topics: list[TopicState]) -> str:
    if not topics:
        return "_None._\n"
    lines = [
        "| Topic ID | Topic | Mastery | Next review |",
        "| :--- | --- | :--- | :--- |",
    ]
    for s in topics:
        lines.append(
            f"| `{s.topic_id}` | {s.name} | {s.mastery} | {md_cell(s.next_review)} |"
        )
    return "\n".join(lines) + "\n"


def partition_revision_buckets(
    states: dict[str, TopicState], today: date
) -> tuple[list[TopicState], list[TopicState], list[TopicState], list[TopicState]]:
    """Return due, overdue, needs_reinforcement, not_assessed (sorted by topic ID)."""
    due: list[TopicState] = []
    overdue: list[TopicState] = []
    reinforcement: list[TopicState] = []
    not_assessed: list[TopicState] = []
    for s in states.values():
        if s.mastery == "not_assessed":
            not_assessed.append(s)
        if s.mastery == "needs_reinforcement":
            reinforcement.append(s)
        scheduled = s.next_review
        is_due = s.mastery == "not_assessed" or scheduled is None
        if not is_due and scheduled:
            try:
                nd = date.fromisoformat(scheduled)
                is_due = nd <= today
                if nd < today:
                    overdue.append(s)
            except ValueError:
                is_due = True
        if is_due:
            due.append(s)
    key = topic_sort_key
    for bucket in (due, overdue, reinforcement, not_assessed):
        bucket.sort(key=lambda x: key(x.topic_id))
    return due, overdue, reinforcement, not_assessed


def last_assessment_date(states: dict[str, TopicState]) -> str | None:
    dates: list[date] = []
    for s in states.values():
        if not s.last_review:
            continue
        try:
            dates.append(date.fromisoformat(s.last_review[:10]))
        except ValueError:
            continue
    if not dates:
        return None
    return max(dates).isoformat()


def build_session_state_markdown(generated_at: datetime) -> str:
    position = parse_master_learning_position()
    progress = parse_master_progress_count()
    completed = parse_master_completed()
    try:
        states = parse_tracker()
    except (FileNotFoundError, RuntimeError):
        states = {}
    for tid, name in completed.items():
        if tid not in states:
            states[tid] = TopicState(topic_id=tid, name=name)
    today = generated_at.date()
    due, overdue, reinforcement, not_assessed = partition_revision_buckets(states, today)
    last_assess = last_assessment_date(states)
    total_completed = progress if progress is not None else len(completed)
    ts = generated_at.strftime("%Y-%m-%d %H:%M:%S UTC")
    lesson = load_lesson_state()
    lesson_md = format_exact_lesson_section(
        lesson,
        lesson.current_module_id in completed,
    ).rstrip()
    path_md = _path_section_markdown()
    pause_md = _pause_section_markdown()
    activity_md = _activity_section_markdown()
    subtopic_md = _subtopic_section_markdown(lesson.current_module_id)

    return f"""# Curriculum session state

> **Auto-generated.** Regenerate with `py scripts/curriculum_retention.py session`. Do not edit by hand.

Copilot and tutors: start each lesson from this file. Teaching workflow: [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md).

**Retention protocol version:** {RETENTION_PROTOCOL_VERSION}  
**Generated at:** {ts}

---

## Learning position

| Field | Value |
| --- | --- |
| **Current module** | {position["Current module"]} |
| **Next module** | {position["Next module"]} |
| **Last completed module** | {position["Last completed module"]} |
| **Total completed leaf topics** | {total_completed} |

---

{lesson_md}

---

{path_md}

---

{subtopic_md}

---

{pause_md}

---

{activity_md}

---

## Retention snapshot

| Metric | Count |
| --- | ---: |
| Tracked completed topics | {len(states)} |
| Due for revision | {len(due)} |
| Overdue for revision | {len(overdue)} |
| Requiring reinforcement | {len(reinforcement)} |
| Not yet assessed | {len(not_assessed)} |
| **Last assessment date** | {md_cell(last_assess)} |

---

## Topics due for revision

Eligible today: `not_assessed`, no next-review date, or next review on or before today.

{_topic_list_table(due)}

---

## Topics overdue for revision

Scheduled next review **before** today (excludes never-scheduled `not_assessed`).

{_topic_list_table(overdue)}

---

## Topics requiring reinforcement

Mastery `needs_reinforcement` from the latest complete assessment.

{_topic_list_table(reinforcement)}

---

## Topics not yet assessed

Mastery `not_assessed` (retention not yet measured).

{_topic_list_table(not_assessed)}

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
"""


def _path_section_markdown() -> str:
    import curriculum_learning_paths as paths

    return paths.format_path_section().rstrip()


def _pause_section_markdown() -> str:
    import curriculum_checkpoint as checkpoint

    try:
        state = checkpoint.load_pause_state()
    except checkpoint.PauseStateError as exc:
        raise LessonStateError(str(exc)) from exc
    return checkpoint.format_pause_section(state).rstrip()


def _subtopic_section_markdown(leaf_id: str) -> str:
    import curriculum_hierarchy as hierarchy

    return hierarchy.format_subtopic_section(leaf_id).rstrip()


def _activity_section_markdown() -> str:
    import curriculum_activity as activity

    try:
        history = activity.load_history()
    except activity.ActivityHistoryError as exc:
        raise LessonStateError(str(exc)) from exc
    return activity.format_activity_section(history, compact=True).rstrip()


def write_session_state(generated_at: datetime | None = None) -> None:
    when = generated_at or datetime.now(timezone.utc).replace(microsecond=0)
    SESSION_STATE.write_text(build_session_state_markdown(when), encoding="utf-8")
    _regenerate_copilot_context()


def _regenerate_copilot_context() -> None:
    """Refresh the paste-ready Copilot snapshot after session state is written."""
    import generate_copilot_context as gcc

    gcc.write_context()


def cmd_session() -> int:
    write_session_state()
    print(f"Wrote {SESSION_STATE.relative_to(REPO_ROOT)}")
    return 0


def due_section(states: dict[str, TopicState], today: date) -> str:
    due: list[TopicState] = []
    for s in states.values():
        if s.mastery == "not_assessed" or s.next_review is None:
            due.append(s)
            continue
        try:
            nd = date.fromisoformat(s.next_review)
        except ValueError:
            due.append(s)
            continue
        if nd <= today:
            due.append(s)
    due.sort(key=lambda x: x.topic_id)
    if not due:
        return "_None — all tracked topics are scheduled ahead of today._\n"
    lines = ["| Topic ID | Topic | Mastery | Next review |", "| :--- | --- | :--- | :--- |"]
    for s in due:
        lines.append(
            f"| `{s.topic_id}` | {s.name} | {s.mastery} | {md_cell(s.next_review)} |"
        )
    return "\n".join(lines) + "\n"


def write_retention(states: dict[str, TopicState], order: list[str]) -> None:
    text = RETENTION.read_text(encoding="utf-8")
    today = date.today()
    table = build_tracker_table(states, order)
    pattern = re.compile(
        r"(## Tracker\n\n)(.*?)(\n\n---\n\n## Due for review)",
        re.DOTALL,
    )
    if not pattern.search(text):
        raise RuntimeError("Could not replace Tracker table")
    text = pattern.sub(rf"\1{table}\3", text, count=1)
    due_pattern = re.compile(
        r"(## Due for review\n\n)(.*?)(\n\n---\n\n## Structured assessment)",
        re.DOTALL,
    )
    due_body = due_section(states, today)
    text = due_pattern.sub(rf"\1{due_body}\3", text, count=1)
    count_line = re.compile(r"^\*\*Tracked topics:\*\* \d+.*$", re.MULTILINE)
    text = count_line.sub(f"**Tracked topics:** {len(states)} (completed leaf topics from Master Index)", text)
    RETENTION.write_text(text, encoding="utf-8")


def append_review_log(entry: dict[str, Any]) -> None:
    log = REVIEW_LOG.read_text(encoding="utf-8")
    placeholder = "_No reviews recorded yet._"
    if placeholder in log:
        log = log.replace(placeholder, "").rstrip() + "\n\n"
    if not log.endswith("\n"):
        log += "\n"
    reviewed_at = entry["reviewed_at"]
    tid = entry["topic_id"]
    name = entry.get("topic_name", "")
    title = f"## {reviewed_at} — `{tid}` {name}\n\n"
    lines = [
        title,
        "| Field | Value |",
        "| --- | --- |",
    ]
    for key in (
        "recall",
        "technical_reasoning",
        "practical_application",
        "total",
        "classification",
        "incomplete",
        "consecutive_strong_after",
        "next_review",
        "source",
        "notes",
    ):
        if key in entry and entry[key] is not None:
            lines.append(f"| {key} | {entry[key]} |")
    lines.append("\n---\n\n")
    REVIEW_LOG.write_text(log + "\n".join(lines), encoding="utf-8")


def apply_assessment(
    state: TopicState,
    assessed: dict[str, Any],
    reviewed_at: date,
) -> dict[str, Any]:
    recall = assessed.get("recall")
    technical = assessed.get("technical_reasoning")
    practical = assessed.get("practical_application")
    dims = {
        "recall": recall,
        "technical_reasoning": technical,
        "practical_application": practical,
    }
    present = {k: v for k, v in dims.items() if v is not None}
    for k, v in present.items():
        if not isinstance(v, int) or v < 0 or v > 2:
            raise ValueError(f"{k} must be 0–2 for topic {state.topic_id}")

    incomplete = len(present) < 3
    total: int | None = None
    classification: str | None = None
    consecutive_after = state.consecutive_strong

    if present:
        state.recall = recall if recall is not None else state.recall
        state.technical_reasoning = (
            technical if technical is not None else state.technical_reasoning
        )
        state.practical_application = (
            practical if practical is not None else state.practical_application
        )

    state.last_review = reviewed_at.isoformat()

    if incomplete:
        state.mastery = "incomplete"
        state.total = None
        next_d = reviewed_at + timedelta(days=1)
        state.next_review = next_d.isoformat()
        log_entry = {
            "topic_id": state.topic_id,
            "topic_name": state.name,
            "reviewed_at": reviewed_at.isoformat(),
            **dims,
            "total": None,
            "classification": None,
            "incomplete": True,
            "consecutive_strong_after": consecutive_after,
            "next_review": state.next_review,
            "source": assessed.get("source", "copilot"),
            "notes": assessed.get("notes"),
        }
        return log_entry

    total = sum(dims[k] for k in ("recall", "technical_reasoning", "practical_application"))  # type: ignore[arg-type]
    classification = classify(total)
    state.total = total
    state.mastery = classification

    if classification == "strong":
        consecutive_after = state.consecutive_strong + 1
        state.consecutive_strong = consecutive_after
    else:
        consecutive_after = 0
        state.consecutive_strong = 0

    days = interval_days(classification, consecutive_after)
    state.next_review = (reviewed_at + timedelta(days=days)).isoformat()

    return {
        "topic_id": state.topic_id,
        "topic_name": state.name,
        "reviewed_at": reviewed_at.isoformat(),
        "recall": recall,
        "technical_reasoning": technical,
        "practical_application": practical,
        "total": total,
        "classification": classification,
        "incomplete": False,
        "consecutive_strong_after": consecutive_after,
        "next_review": state.next_review,
        "source": assessed.get("source", "copilot"),
        "notes": assessed.get("notes"),
    }


def cmd_sync() -> int:
    completed = parse_master_completed()
    try:
        states = parse_tracker()
    except (FileNotFoundError, RuntimeError):
        states = {}
    for tid, name in completed.items():
        if tid not in states:
            states[tid] = TopicState(topic_id=tid, name=name)
        else:
            states[tid].name = name
    order = sorted(states.keys(), key=topic_sort_key)
    write_retention(states, order)
    cmd_session()
    print(f"Synced {len(states)} topic(s) to tracker.")
    return 0


def cmd_assess(path: Path | None) -> int:
    completed = parse_master_completed()
    states = parse_tracker()
    for tid, name in completed.items():
        if tid not in states:
            states[tid] = TopicState(topic_id=tid, name=name)
    raw = path.read_text(encoding="utf-8") if path else sys.stdin.read()
    payload = json.loads(raw)
    items = payload if isinstance(payload, list) else payload.get("assessments", [])
    if not items:
        print("No assessments in payload.", file=sys.stderr)
        return 1

    import curriculum_checkpoint as checkpoint

    fresh, skipped = checkpoint.filter_new_assessments(items)
    if not fresh:
        print(f"Skipped {skipped} duplicate assessment(s).")
        return 0

    for item in fresh:
        tid = item["topic_id"]
        if tid not in completed:
            print(f"Invalid topic_id (not a completed leaf in Master Index): {tid}", file=sys.stderr)
            return 1
        if tid not in states:
            states[tid] = TopicState(topic_id=tid, name=completed[tid])
        reviewed_raw = item.get("reviewed_at", date.today().isoformat())
        reviewed_at = date.fromisoformat(reviewed_raw[:10])
        log_entry = apply_assessment(states[tid], item, reviewed_at)
        append_review_log(log_entry)

    order = sorted(states.keys(), key=topic_sort_key)
    write_retention(states, order)
    cmd_session()
    print(f"Applied {len(fresh)} assessment(s).")
    if skipped:
        print(f"Skipped {skipped} duplicate assessment(s).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Curriculum retention (Option B v2)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("sync", help="Add completed Master Index topics missing from tracker")
    sub.add_parser(
        "session",
        help="Regenerate CURRICULUM_SESSION_STATE.md (read-only for source files)",
    )
    assess_p = sub.add_parser("assess", help="Apply JSON assessment(s); stdin if no file")
    assess_p.add_argument("file", nargs="?", type=Path)
    lesson_p = sub.add_parser(
        "lesson",
        help="Store lesson continuation state without changing completion or scores",
    )
    lesson_p.add_argument("file", nargs="?", type=Path)
    lesson_p.add_argument(
        "--check",
        action="store_true",
        help="Validate lesson_progress and do not write",
    )
    checkpoint_p = sub.add_parser(
        "checkpoint",
        help="Validate and apply a consolidated Copilot checkpoint",
    )
    checkpoint_p.add_argument("file", nargs="?", type=Path)
    checkpoint_p.add_argument(
        "--check",
        action="store_true",
        help="Validate the checkpoint and do not write",
    )
    args = parser.parse_args()
    if args.command == "sync":
        return cmd_sync()
    if args.command == "session":
        return cmd_session()
    if args.command == "assess":
        return cmd_assess(args.file)
    if args.command == "lesson":
        return cmd_lesson(args.file, check_only=args.check)
    if args.command == "checkpoint":
        import curriculum_checkpoint as checkpoint

        return checkpoint.cmd_checkpoint(args.file, check_only=args.check)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())