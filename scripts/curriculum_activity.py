#!/usr/bin/env python3
"""Persistent history of completed unnumbered learning activities.

Official numbered lesson progress stays in CURRICULUM_LESSON_STATE.json.
Active unfinished work stays in CURRICULUM_PAUSE_STATE.json.
Retention scores stay in CURRICULUM_RETENTION.md.
This file records completed unnumbered activities only.
Internal activity IDs are not official curriculum lesson IDs.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import curriculum_retention as cr

ACTIVITY_ID_RE = re.compile(r"^act-[a-z0-9]+(?:-[a-z0-9]+)*$")
ACTIVITY_COMPLETION_KEYS = frozenset(
    {
        "activity_title",
        "parent_module_id",
        "completion_date",
        "completion_status",
        "concepts_covered",
        "assessment_evidence",
        "recall",
        "technical_reasoning",
        "practical_application",
        "outstanding_exercises",
        "misconceptions",
    }
)
REQUIRED_ACTIVITY_COMPLETION_KEYS = (
    "activity_title",
    "parent_module_id",
    "completion_date",
    "completion_status",
    "concepts_covered",
    "assessment_evidence",
)
STORED_ACTIVITY_KEYS = (
    "activity_id",
    "parent_module_id",
    "parent_module_title",
    "activity_title",
    "completion_date",
    "completion_status",
    "concepts_covered",
    "assessment_evidence",
    "recall",
    "technical_reasoning",
    "practical_application",
    "total",
    "outstanding_exercises",
    "misconceptions",
)
SCORE_FIELDS = ("recall", "technical_reasoning", "practical_application")
NONE_ACTIVE = "None active"
NO_COMPLETED_ACTIVITY = "None recorded"
SESSION_RECENT_LIMIT = 3
FULL_RECENT_LIMIT = 20


class ActivityHistoryError(RuntimeError):
    """Raised when activity history is missing or invalid."""


def activity_history_path() -> Path:
    return cr.REPO_ROOT / "CURRICULUM_ACTIVITY_HISTORY.json"


def empty_history() -> dict[str, Any]:
    return {"activities": []}


def slugify_title(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.strip().lower()).strip("-")
    return slug or "activity"


def stable_activity_id(parent_module_id: str, activity_title: str) -> str:
    module_slug = parent_module_id.replace(".", "-")
    return f"act-{module_slug}-{slugify_title(activity_title)}"


def looks_like_official_lesson_id(value: str) -> bool:
    return bool(cr.LESSON_ID_RE.match(value.strip()))


def _string_list(value: Any, field: str) -> list[str]:
    errors: list[str] = []
    if not isinstance(value, list):
        return [f"{field} must be an array of strings."]
    for index, item in enumerate(value):
        if not isinstance(item, str) or not item.strip():
            errors.append(f"{field}[{index}] must be a non-empty string.")
        elif "\n" in item:
            errors.append(f"{field}[{index}] must be a single line.")
    return errors


def _score(value: Any, field: str) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, int) or isinstance(value, bool) or value < 0 or value > 2:
        return [f"{field} must be an integer 0-2 or null."]
    return []


def computed_total(record: dict[str, Any]) -> int | None:
    scores = [record.get(field) for field in SCORE_FIELDS]
    if any(score is None for score in scores):
        return None
    if any(not isinstance(score, int) or isinstance(score, bool) for score in scores):
        return None
    return int(scores[0]) + int(scores[1]) + int(scores[2])


def assessment_display(record: dict[str, Any] | None) -> str:
    if not record:
        return NO_COMPLETED_ACTIVITY
    total = record.get("total")
    if total is None:
        total = computed_total(record)
    if total is None:
        return "Not fully scored"
    label = "Strong" if total >= 5 else "Developing" if total >= 3 else "Needs reinforcement"
    return f"{total}/6 ({label})"


def validate_activity_completion(
    payload: Any,
    leaves: dict[str, str],
    module_id: str | None = None,
) -> list[str]:
    if not isinstance(payload, dict):
        return ["activity_completion must be an object."]
    extra = sorted(key for key in payload if key not in ACTIVITY_COMPLETION_KEYS)
    errors: list[str] = []
    if extra:
        errors.append("activity_completion has unsupported fields: " + ", ".join(extra) + ".")
    missing = [key for key in REQUIRED_ACTIVITY_COMPLETION_KEYS if key not in payload]
    if missing:
        errors.append("activity_completion is missing: " + ", ".join(missing) + ".")
        return errors

    title = payload.get("activity_title")
    if not isinstance(title, str) or not title.strip() or "\n" in title:
        errors.append("activity_completion.activity_title must be a non-empty single-line title.")
    elif looks_like_official_lesson_id(title):
        errors.append(
            "activity_completion.activity_title must not be an official lesson ID."
        )

    parent_id = payload.get("parent_module_id")
    if not isinstance(parent_id, str) or parent_id not in leaves:
        errors.append("activity_completion.parent_module_id must be a Master Index leaf.")
    elif module_id and parent_id != module_id:
        errors.append("activity_completion.parent_module_id must match lesson_progress.module_id.")

    if payload.get("completion_status") != "completed":
        errors.append("activity_completion.completion_status must be completed.")
    if not cr._valid_iso_date(payload.get("completion_date")):
        errors.append("activity_completion.completion_date must be YYYY-MM-DD.")

    for field in ("concepts_covered", "assessment_evidence"):
        errors.extend(_string_list(payload.get(field), f"activity_completion.{field}"))
    if "outstanding_exercises" in payload:
        errors.extend(
            _string_list(payload.get("outstanding_exercises"), "activity_completion.outstanding_exercises")
        )
    if "misconceptions" in payload:
        errors.extend(_string_list(payload.get("misconceptions"), "activity_completion.misconceptions"))
    for field in SCORE_FIELDS:
        if field in payload:
            errors.extend(_score(payload.get(field), f"activity_completion.{field}"))
    return errors


def validate_stored_activity(record: Any, leaves: dict[str, str] | None = None) -> list[str]:
    catalog = cr.parse_master_leaves() if leaves is None else leaves
    if not isinstance(record, dict):
        return ["Activity history record must be an object."]
    errors: list[str] = []
    missing = [key for key in STORED_ACTIVITY_KEYS if key not in record]
    extra = [key for key in record if key not in STORED_ACTIVITY_KEYS]
    if missing:
        errors.append("Activity record is missing: " + ", ".join(missing) + ".")
    if extra:
        errors.append("Activity record has unsupported fields: " + ", ".join(extra) + ".")
    if missing:
        return errors

    activity_id = record.get("activity_id")
    if not isinstance(activity_id, str) or not ACTIVITY_ID_RE.match(activity_id):
        errors.append("activity_id must be an internal act- identifier, not an official lesson ID.")
    elif looks_like_official_lesson_id(activity_id):
        errors.append("activity_id must not be an official lesson ID.")

    completion = {
        "activity_title": record.get("activity_title"),
        "parent_module_id": record.get("parent_module_id"),
        "completion_date": record.get("completion_date"),
        "completion_status": record.get("completion_status"),
        "concepts_covered": record.get("concepts_covered"),
        "assessment_evidence": record.get("assessment_evidence"),
        "recall": record.get("recall"),
        "technical_reasoning": record.get("technical_reasoning"),
        "practical_application": record.get("practical_application"),
        "outstanding_exercises": record.get("outstanding_exercises"),
        "misconceptions": record.get("misconceptions"),
    }
    errors.extend(validate_activity_completion(completion, catalog))
    title = record.get("parent_module_title")
    parent_id = record.get("parent_module_id")
    if not isinstance(title, str) or not title.strip():
        errors.append("parent_module_title must be a non-empty string.")
    elif isinstance(parent_id, str) and parent_id in catalog and title.strip() != catalog[parent_id]:
        errors.append("parent_module_title must match the Master Index leaf title.")
    expected_total = computed_total(record)
    if record.get("total") != expected_total:
        errors.append("total must equal the sum of all three scores, or null when any score is missing.")
    expected_id = None
    if isinstance(parent_id, str) and isinstance(record.get("activity_title"), str):
        expected_id = stable_activity_id(parent_id, record["activity_title"])
    if expected_id and activity_id != expected_id:
        errors.append("activity_id must be the stable identifier for the parent module and title.")
    return errors


def validate_history(data: Any, leaves: dict[str, str] | None = None) -> list[str]:
    if not isinstance(data, dict):
        return ["Activity history must be a JSON object."]
    extra = [key for key in data if key != "activities"]
    errors: list[str] = []
    if extra:
        errors.append("Activity history has unsupported fields: " + ", ".join(extra) + ".")
    activities = data.get("activities")
    if not isinstance(activities, list):
        return errors + ["activities must be an array."]
    seen: set[str] = set()
    for index, record in enumerate(activities):
        item_errors = validate_stored_activity(record, leaves)
        errors.extend(f"activities[{index}]: {item}" for item in item_errors)
        if isinstance(record, dict):
            activity_id = record.get("activity_id")
            if isinstance(activity_id, str):
                if activity_id in seen:
                    errors.append(f"Duplicate activity_id `{activity_id}`.")
                seen.add(activity_id)
    return errors


def load_history() -> dict[str, Any]:
    path = activity_history_path()
    if not path.is_file():
        raise ActivityHistoryError(f"Required activity history file is missing: {path.name}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ActivityHistoryError(f"Could not read {path.name}: {exc}") from exc
    errors = validate_history(data)
    if errors:
        raise ActivityHistoryError(f"{path.name} is invalid: " + "; ".join(errors))
    return data


def write_history(data: dict[str, Any]) -> None:
    errors = validate_history(data)
    if errors:
        raise ActivityHistoryError("Cannot write invalid activity history: " + "; ".join(errors))
    activity_history_path().write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def record_from_completion(
    completion: dict[str, Any],
    leaves: dict[str, str] | None = None,
) -> dict[str, Any]:
    catalog = cr.parse_master_leaves() if leaves is None else leaves
    parent_id = str(completion["parent_module_id"])
    title = str(completion["activity_title"]).strip()
    record = {
        "activity_id": stable_activity_id(parent_id, title),
        "parent_module_id": parent_id,
        "parent_module_title": catalog[parent_id],
        "activity_title": title,
        "completion_date": completion["completion_date"],
        "completion_status": "completed",
        "concepts_covered": [item.strip() for item in completion.get("concepts_covered") or []],
        "assessment_evidence": [item.strip() for item in completion.get("assessment_evidence") or []],
        "recall": completion.get("recall"),
        "technical_reasoning": completion.get("technical_reasoning"),
        "practical_application": completion.get("practical_application"),
        "outstanding_exercises": [
            item.strip() for item in completion.get("outstanding_exercises") or []
        ],
        "misconceptions": [item.strip() for item in completion.get("misconceptions") or []],
    }
    record["total"] = computed_total(record)
    return record


def record_from_pause(
    pause: dict[str, Any],
    completion_date: str,
    evidence: str | None = None,
    leaves: dict[str, str] | None = None,
) -> dict[str, Any] | None:
    title = pause.get("lesson_title")
    parent_id = pause.get("module_id")
    if pause.get("lesson_id") not in (None, "") or not title or not parent_id:
        return None
    assessment = [item.strip() for item in pause.get("assessment_evidence") or [] if str(item).strip()]
    if evidence and evidence.strip() and evidence.strip() not in assessment:
        assessment.append(evidence.strip())
    completion = {
        "activity_title": str(title).strip(),
        "parent_module_id": str(parent_id),
        "completion_date": completion_date,
        "completion_status": "completed",
        "concepts_covered": list(pause.get("concepts_covered") or []),
        "assessment_evidence": assessment or ["Completed unnumbered learning activity."],
        "outstanding_exercises": [],
        "misconceptions": list(pause.get("misconceptions") or []),
    }
    return record_from_completion(completion, leaves)


def upsert_activity(history: dict[str, Any], record: dict[str, Any]) -> tuple[dict[str, Any], bool]:
    activities = list(history.get("activities") or [])
    for index, existing in enumerate(activities):
        if existing.get("activity_id") == record["activity_id"]:
            return history, False
        if (
            existing.get("parent_module_id") == record["parent_module_id"]
            and existing.get("activity_title") == record["activity_title"]
        ):
            return history, False
    activities.append(record)
    return {"activities": activities}, True


def completed_activities(history: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Return completed activities newest first.

    Sort by completion_date descending. Activities that share a date keep a
    stable tie-breaker: the later record in CURRICULUM_ACTIVITY_HISTORY.json
    comes first. No timestamps are invented.
    """
    data = history if history is not None else load_history()
    indexed = [
        (index, item)
        for index, item in enumerate(data.get("activities") or [])
        if isinstance(item, dict) and item.get("completion_status") == "completed"
    ]
    indexed.sort(
        key=lambda pair: (str(pair[1].get("completion_date") or ""), pair[0]),
        reverse=True,
    )
    return [item for _, item in indexed]


def last_completed(history: dict[str, Any] | None = None) -> dict[str, Any] | None:
    activities = completed_activities(history)
    if not activities:
        return None
    return activities[0]


def recent_completed(limit: int = 5, history: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    return completed_activities(history)[:limit]


def format_activity_section(history: dict[str, Any], *, compact: bool = True) -> str:
    last = last_completed(history)
    recent = recent_completed(SESSION_RECENT_LIMIT if compact else FULL_RECENT_LIMIT, history)
    lines = [
        "## Learning activity history",
        "",
        "Generated from `CURRICULUM_ACTIVITY_HISTORY.json`. "
        "Completed unnumbered activities are stored separately from official numbered lessons, "
        "active pause state, and retention scores. Internal activity IDs are not official lesson IDs.",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| **Last completed learning activity** | {last['activity_title'] if last else NO_COMPLETED_ACTIVITY} |",
        f"| **Last completed activity date** | {last['completion_date'] if last else NO_COMPLETED_ACTIVITY} |",
        f"| **Last completed activity assessment** | {assessment_display(last)} |",
        f"| **Concepts recently demonstrated** | {'; '.join(last.get('concepts_covered') or []) if last else NO_COMPLETED_ACTIVITY} |",
        "",
        "### Recently completed learning activities",
        "",
    ]
    if not recent:
        lines.append("_None recorded._")
        lines.append("")
        return "\n".join(lines)
    for record in recent:
        status = record.get("completion_status") or "completed"
        lines.append(
            f"- {record['activity_title']} — `{record['parent_module_id']}` "
            f"{record['parent_module_title']} — {record['completion_date']} — "
            f"{status} — {assessment_display(record)}"
        )
        concepts = "; ".join(record.get("concepts_covered") or []) or "None recorded"
        lines.append(f"  - Concepts: {concepts}")
        if not compact:
            evidence = "; ".join(record.get("assessment_evidence") or []) or "None recorded"
            lines.append(f"  - Evidence: {evidence}")
    lines.append("")
    return "\n".join(lines)
