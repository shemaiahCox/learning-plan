#!/usr/bin/env python3
"""Import a consolidated Option B v2 checkpoint.

Copilot emits one JSON object. This module validates it, then applies
completion, lesson progress, pause context, and assessments through the
existing curriculum records. checkpoint_type and pause_context are not
passed to lesson or assess.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

import curriculum_activity as activity
import curriculum_retention as cr

def pause_state_path() -> Path:
    return cr.REPO_ROOT / "CURRICULUM_PAUSE_STATE.json"


CHECKPOINT_TYPES = frozenset({"REVIEW", "COMPLETION", "PAUSE", "END_OF_SESSION"})
ALLOWED_TOP_LEVEL = frozenset(
    {
        "checkpoint_type",
        "completion",
        "assessments",
        "lesson_progress",
        "pause_context",
        "pending_after_sync",
        "activity_completion",
    }
)
COMPLETION_KEYS = frozenset({"topic_id", "mark_complete", "summary", "evidence"})
ASSESSMENT_KEYS = frozenset(
    {
        "topic_id",
        "reviewed_at",
        "recall",
        "technical_reasoning",
        "practical_application",
        "source",
        "notes",
    }
)
LESSON_KEYS = frozenset(
    {
        "module_id",
        "last_lesson_id",
        "last_lesson_title",
        "last_lesson_status",
        "next_lesson_id",
        "next_lesson_title",
        "next_lesson_status",
        "last_session_date",
    }
)
PAUSE_KEYS = frozenset(
    {
        "module_id",
        "lesson_id",
        "lesson_title",
        "lesson_status",
        "concepts_covered",
        "unanswered_exercises",
        "misconceptions",
        "next_teaching_action",
        "assessment_evidence",
    }
)
OPTIONAL_PAUSE_KEYS = frozenset(
    {
        "module_title",
        "completed_exercises",
        "last_session_date",
        "last_completed_lesson_id",
        "last_completed_lesson_title",
    }
)
ALLOWED_PAUSE_KEYS = PAUSE_KEYS | OPTIONAL_PAUSE_KEYS
STORED_PAUSE_KEYS = (
    "paused",
    "checkpoint_type",
    "paused_at",
    "module_id",
    "module_title",
    "lesson_id",
    "lesson_title",
    "lesson_status",
    "last_completed_lesson_id",
    "last_completed_lesson_title",
    "concepts_covered",
    "completed_exercises",
    "unanswered_exercises",
    "misconceptions",
    "next_teaching_action",
    "assessment_evidence",
    "last_session_date",
)
REQUIRED_STORED_PAUSE_KEYS = (
    "paused",
    "checkpoint_type",
    "paused_at",
    "module_id",
    "lesson_id",
    "lesson_title",
    "lesson_status",
    "concepts_covered",
    "unanswered_exercises",
    "misconceptions",
    "next_teaching_action",
    "assessment_evidence",
)
JSON_FENCE_RE = re.compile(r"```json\s*(.*?)\s*```", re.DOTALL | re.IGNORECASE)
LEAF_ROW_RE = re.compile(
    r"^(\|\s*)\[([ xX])\](\s*\|\s*`([^`]+)`\s+)([^|]*?)(\s*\|\s*)(.*?)(\s*\|.*)$"
)
PROGRESS_RE = re.compile(r"^\*\*Progress:\*\*\s*\d+\s*topics completed.*$", re.MULTILINE)
LOG_HEADING_RE = re.compile(
    r"^## (?P<reviewed_at>\d{4}-\d{2}-\d{2}) — `(?P<topic_id>[^`]+)` (?P<name>.+)$"
)


class PauseStateError(RuntimeError):
    """Raised when pause/resume state is missing or invalid."""


def empty_pause_state() -> dict[str, Any]:
    return {
        "paused": False,
        "checkpoint_type": None,
        "paused_at": None,
        "module_id": None,
        "module_title": None,
        "lesson_id": None,
        "lesson_title": None,
        "lesson_status": None,
        "last_completed_lesson_id": None,
        "last_completed_lesson_title": None,
        "concepts_covered": [],
        "completed_exercises": [],
        "unanswered_exercises": [],
        "misconceptions": [],
        "next_teaching_action": None,
        "assessment_evidence": [],
        "last_session_date": None,
    }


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


def _reject_extra_keys(payload: dict[str, Any], allowed: frozenset[str], label: str) -> list[str]:
    extra = sorted(key for key in payload if key not in allowed)
    if extra:
        return [f"{label} has unsupported fields: " + ", ".join(extra) + "."]
    return []


def parse_checkpoint_text(raw: str) -> Any:
    text = raw.strip()
    if not text:
        raise ValueError("Checkpoint payload is empty.")
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    found: list[Any] = []
    for block in JSON_FENCE_RE.findall(text):
        try:
            parsed = json.loads(block)
        except json.JSONDecodeError:
            continue
        if isinstance(parsed, dict) and "checkpoint_type" in parsed:
            found.append(parsed)
    if len(found) == 1:
        return found[0]
    if len(found) > 1:
        raise ValueError("Checkpoint text contains more than one consolidated JSON block.")
    raise ValueError("Checkpoint payload is not valid JSON.")


UNNUMBERED_PAUSE_TYPES = frozenset({"PAUSE", "END_OF_SESSION"})


def _unnumbered_activity_allowed(
    checkpoint_type: str | None,
    lesson_progress: dict[str, Any] | None,
) -> list[str]:
    errors: list[str] = []
    if checkpoint_type is not None and checkpoint_type not in UNNUMBERED_PAUSE_TYPES:
        errors.append(
            "pause_context.lesson_id may be null only for PAUSE or END_OF_SESSION "
            "checkpoints of an unnumbered activity."
        )
    if lesson_progress is None:
        return errors
    if lesson_progress.get("next_lesson_id") is not None:
        errors.append(
            "pause_context.lesson_id may be null only when lesson_progress.next_lesson_id is null."
        )
    if lesson_progress.get("next_lesson_status") != "not_determined":
        errors.append(
            "pause_context.lesson_id may be null only when "
            "lesson_progress.next_lesson_status is not_determined."
        )
    return errors


def validate_pause_context(
    payload: Any,
    leaves: dict[str, str],
    lesson_progress: dict[str, Any] | None = None,
    checkpoint_type: str | None = None,
) -> list[str]:
    if not isinstance(payload, dict):
        return ["pause_context must be an object."]
    errors = _reject_extra_keys(payload, ALLOWED_PAUSE_KEYS, "pause_context")
    missing = [key for key in PAUSE_KEYS if key not in payload]
    if missing:
        errors.append("pause_context is missing: " + ", ".join(sorted(missing)) + ".")
        return errors

    module_id = payload.get("module_id")
    if not isinstance(module_id, str) or module_id not in leaves:
        errors.append(
            "pause_context.module_id must be a Master Index leaf. "
            "Parent groupings and Phase complete rows are not modules."
        )
        module_id = None
    elif lesson_progress and lesson_progress.get("module_id") not in (None, module_id):
        errors.append("pause_context.module_id must match lesson_progress.module_id.")

    lesson_id = payload.get("lesson_id")
    if lesson_id is None:
        errors.extend(_unnumbered_activity_allowed(checkpoint_type, lesson_progress))
        errors.extend(
            cr._check_lesson_title(
                payload.get("lesson_title"),
                "pause_context.lesson_title",
                None,
                leaves,
            )
        )
        if payload.get("lesson_status") != "in_progress":
            errors.append(
                "pause_context.lesson_status must be in_progress when lesson_id is null."
            )
    else:
        errors.extend(cr._check_lesson_id(lesson_id, "pause_context.lesson_id", module_id, leaves))
        if isinstance(lesson_id, str):
            errors.extend(
                cr._check_lesson_title(
                    payload.get("lesson_title"),
                    "pause_context.lesson_title",
                    lesson_id,
                    leaves,
                )
            )
        else:
            errors.extend(
                cr._check_lesson_title(
                    payload.get("lesson_title"),
                    "pause_context.lesson_title",
                    None,
                    leaves,
                )
            )

        if payload.get("lesson_status") not in cr.LAST_LESSON_STATUSES:
            errors.append("pause_context.lesson_status must be completed or in_progress.")
        elif (
            lesson_progress
            and payload.get("lesson_id") == lesson_progress.get("last_lesson_id")
            and payload.get("lesson_status") != lesson_progress.get("last_lesson_status")
        ):
            errors.append(
                "pause_context.lesson_status must match lesson_progress.last_lesson_status."
            )

    for field in (
        "concepts_covered",
        "unanswered_exercises",
        "misconceptions",
        "assessment_evidence",
    ):
        errors.extend(_string_list(payload.get(field), f"pause_context.{field}"))
    if "completed_exercises" in payload:
        errors.extend(_string_list(payload.get("completed_exercises"), "pause_context.completed_exercises"))
    if "module_title" in payload and payload.get("module_title") is not None:
        title = payload.get("module_title")
        if not isinstance(title, str) or not title.strip():
            errors.append("pause_context.module_title must be a non-empty string or null.")
        elif module_id and leaves.get(module_id) and title.strip() != leaves[module_id]:
            errors.append("pause_context.module_title must match the Master Index leaf title.")
    if "last_session_date" in payload and payload.get("last_session_date") is not None:
        if not cr._valid_iso_date(payload.get("last_session_date")):
            errors.append("pause_context.last_session_date must be YYYY-MM-DD or null.")
        elif (
            lesson_progress
            and lesson_progress.get("last_session_date")
            and payload.get("last_session_date") != lesson_progress.get("last_session_date")
        ):
            errors.append("pause_context.last_session_date must match lesson_progress.last_session_date.")
    last_completed_id = payload.get("last_completed_lesson_id")
    last_completed_title = payload.get("last_completed_lesson_title")
    if last_completed_id is not None or last_completed_title is not None:
        errors.extend(
            cr._check_lesson_id(
                last_completed_id,
                "pause_context.last_completed_lesson_id",
                module_id,
                leaves,
            )
        )
        if last_completed_id:
            errors.extend(
                cr._check_lesson_title(
                    last_completed_title,
                    "pause_context.last_completed_lesson_title",
                    last_completed_id,
                    leaves,
                )
            )

    action = payload.get("next_teaching_action")
    if not isinstance(action, str) or not action.strip():
        errors.append("pause_context.next_teaching_action must be a non-empty string.")
    elif "\n" in action:
        errors.append("pause_context.next_teaching_action must be a single line.")
    return errors


def validate_stored_pause_state(
    data: Any,
    leaves: dict[str, str] | None = None,
) -> list[str]:
    catalog = cr.parse_master_leaves() if leaves is None else leaves
    if not isinstance(data, dict):
        return ["Pause state must be a JSON object."]
    errors: list[str] = []
    missing = [key for key in REQUIRED_STORED_PAUSE_KEYS if key not in data]
    extra = [key for key in data if key not in STORED_PAUSE_KEYS]
    if missing:
        errors.append("Pause state is missing: " + ", ".join(missing) + ".")
    if extra:
        errors.append("Pause state has unsupported fields: " + ", ".join(extra) + ".")
    if missing:
        return errors
    if not isinstance(data.get("paused"), bool):
        errors.append("paused must be true or false.")
    checkpoint_type = data.get("checkpoint_type")
    if checkpoint_type is not None and checkpoint_type not in CHECKPOINT_TYPES:
        errors.append("checkpoint_type must be REVIEW, COMPLETION, PAUSE, END_OF_SESSION, or null.")
    paused_at = data.get("paused_at")
    if paused_at is not None and not cr._valid_iso_date(paused_at):
        errors.append("paused_at must be YYYY-MM-DD or null.")
    for field in (
        "concepts_covered",
        "unanswered_exercises",
        "misconceptions",
        "assessment_evidence",
    ):
        errors.extend(_string_list(data.get(field), field))
    if "completed_exercises" in data:
        errors.extend(_string_list(data.get("completed_exercises"), "completed_exercises"))
    if data.get("last_session_date") is not None and not cr._valid_iso_date(data.get("last_session_date")):
        errors.append("last_session_date must be YYYY-MM-DD or null.")

    if data.get("paused") is False:
        action = data.get("next_teaching_action")
        if action is not None and (not isinstance(action, str) or not action.strip()):
            errors.append("next_teaching_action must be a non-empty string or null when not paused.")
        module_id = data.get("module_id")
        if module_id is not None and module_id not in catalog:
            errors.append("module_id must be a Master Index leaf or null.")
        lesson_id = data.get("lesson_id")
        if lesson_id is not None:
            errors.extend(cr._check_lesson_id(lesson_id, "lesson_id", module_id, catalog))
        status = data.get("lesson_status")
        if status is not None and status not in cr.LAST_LESSON_STATUSES:
            errors.append("lesson_status must be completed, in_progress, or null.")
        return errors

    context = {key: data.get(key) for key in ALLOWED_PAUSE_KEYS if key in data}
    for key in PAUSE_KEYS:
        context.setdefault(key, data.get(key))
    errors.extend(
        validate_pause_context(
            context,
            catalog,
            checkpoint_type=data.get("checkpoint_type"),
        )
    )
    return errors


def load_pause_state() -> dict[str, Any]:
    path = pause_state_path()
    if not path.is_file():
        raise PauseStateError(f"Required pause state file is missing: {path.name}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PauseStateError(f"Could not read {path.name}: {exc}") from exc
    errors = validate_stored_pause_state(data)
    if errors:
        raise PauseStateError(f"{path.name} is invalid: " + "; ".join(errors))
    return normalize_pause_state(data)


def normalize_pause_state(data: dict[str, Any]) -> dict[str, Any]:
    record = empty_pause_state()
    record.update(data)
    record["concepts_covered"] = list(data.get("concepts_covered") or [])
    record["completed_exercises"] = list(data.get("completed_exercises") or [])
    record["unanswered_exercises"] = list(data.get("unanswered_exercises") or [])
    record["misconceptions"] = list(data.get("misconceptions") or [])
    record["assessment_evidence"] = list(data.get("assessment_evidence") or [])
    if record.get("module_id") and not record.get("module_title"):
        leaves = cr.parse_master_leaves()
        record["module_title"] = leaves.get(record["module_id"])
    if record.get("lesson_status") == "completed" and record.get("lesson_id"):
        record["last_completed_lesson_id"] = record.get("last_completed_lesson_id") or record.get("lesson_id")
        record["last_completed_lesson_title"] = (
            record.get("last_completed_lesson_title") or record.get("lesson_title")
        )
    return record


def pause_record_from_context(
    context: dict[str, Any],
    checkpoint_type: str,
    paused_at: str | None,
    paused: bool,
) -> dict[str, Any]:
    leaves = cr.parse_master_leaves()
    module_id = context["module_id"]
    lesson_status = context["lesson_status"]
    last_completed_id = context.get("last_completed_lesson_id")
    last_completed_title = context.get("last_completed_lesson_title")
    if lesson_status == "completed":
        last_completed_id = last_completed_id or context["lesson_id"]
        last_completed_title = last_completed_title or context["lesson_title"]
    return {
        "paused": paused,
        "checkpoint_type": checkpoint_type,
        "paused_at": paused_at,
        "module_id": module_id,
        "module_title": (context.get("module_title") or leaves.get(module_id) or "").strip() or None,
        "lesson_id": context["lesson_id"],
        "lesson_title": str(context["lesson_title"]).strip(),
        "lesson_status": lesson_status,
        "last_completed_lesson_id": last_completed_id,
        "last_completed_lesson_title": (
            last_completed_title.strip() if isinstance(last_completed_title, str) else last_completed_title
        ),
        "concepts_covered": [item.strip() for item in context["concepts_covered"]],
        "completed_exercises": [item.strip() for item in context.get("completed_exercises") or []],
        "unanswered_exercises": [item.strip() for item in context["unanswered_exercises"]],
        "misconceptions": [item.strip() for item in context["misconceptions"]],
        "next_teaching_action": context["next_teaching_action"].strip(),
        "assessment_evidence": [item.strip() for item in context["assessment_evidence"]],
        "last_session_date": context.get("last_session_date") or paused_at,
    }


def cleared_pause_state(lesson: dict[str, Any] | None = None) -> dict[str, Any]:
    record = empty_pause_state()
    if lesson:
        record["module_id"] = lesson.get("current_module_id") or lesson.get("module_id")
        record["module_title"] = lesson.get("current_module_title")
        record["lesson_id"] = lesson.get("last_lesson_id")
        record["lesson_title"] = lesson.get("last_lesson_title")
        record["lesson_status"] = lesson.get("last_lesson_status")
        record["last_session_date"] = lesson.get("last_session_date")
        if lesson.get("last_lesson_status") == "completed":
            record["last_completed_lesson_id"] = lesson.get("last_lesson_id")
            record["last_completed_lesson_title"] = lesson.get("last_lesson_title")
    return record


def format_pause_section(state: dict[str, Any]) -> str:
    def bullets(items: list[str]) -> str:
        if not items:
            return "_None recorded._"
        return "\n".join(f"- {item}" for item in items)

    paused = "yes" if state.get("paused") else "no"
    if state.get("lesson_id") and state.get("lesson_title"):
        lesson = f"`{state['lesson_id']}` {state['lesson_title']} ({state['lesson_status']})"
    elif state.get("lesson_title"):
        lesson = f"{state['lesson_title']} ({state.get('lesson_status') or 'in_progress'}; unnumbered)"
    else:
        lesson = "none recorded"
    module = f"`{state['module_id']}`" if state.get("module_id") else "—"
    action = state.get("next_teaching_action") or "none recorded"
    return (
        "## Pause and resume context\n"
        "\n"
        "Generated from `CURRICULUM_PAUSE_STATE.json`. "
        "This is the authoritative pause record. Copilot output is not stored until Cursor imports a checkpoint.\n"
        "\n"
        "| Field | Value |\n"
        "| --- | --- |\n"
        f"| **Paused** | {paused} |\n"
        f"| **Checkpoint type** | {state.get('checkpoint_type') or '—'} |\n"
        f"| **Paused at** | {state.get('paused_at') or '—'} |\n"
        f"| **Module** | {module} |\n"
        f"| **Lesson** | {lesson} |\n"
        f"| **Last completed subtopic** | {('`' + state['last_completed_lesson_id'] + '` ' + state['last_completed_lesson_title']) if state.get('last_completed_lesson_id') and state.get('last_completed_lesson_title') else 'Not determined'} |\n"
        f"| **Last session date** | {state.get('last_session_date') or 'Not determined'} |\n"
        f"| **Next teaching action** | {action} |\n"
        "\n"
        "### Concepts already covered\n"
        "\n"
        f"{bullets(state.get('concepts_covered') or [])}\n"
        "\n"
        "### Exercises already completed\n"
        "\n"
        f"{bullets(state.get('completed_exercises') or [])}\n"
        "\n"
        "### Unanswered exercises\n"
        "\n"
        f"{bullets(state.get('unanswered_exercises') or [])}\n"
        "\n"
        "### Misconceptions requiring reinforcement\n"
        "\n"
        f"{bullets(state.get('misconceptions') or [])}\n"
        "\n"
        "### Assessment evidence already collected\n"
        "\n"
        f"{bullets(state.get('assessment_evidence') or [])}\n"
    )


def _assessment_items(payload: Any, field: str) -> tuple[list[Any], list[str]]:
    if payload is None:
        return [], [f"{field} is required. Use an empty array when nothing was scored."]
    if not isinstance(payload, list):
        return [], [f"{field} must be an array."]
    return payload, []


def _validate_assessment_list(
    items: list[Any],
    field: str,
    completed_leaf_ids: set[str],
    leaf_ids: set[str],
    allow_empty: bool,
) -> list[str]:
    errors: list[str] = []
    if not items:
        if allow_empty:
            return errors
        return [f"{field} must contain at least one scored review."]
    import generate_copilot_context as gcc

    wrapped = {"assessments": items}
    # Reuse the existing assess schema, then add checkpoint-only field checks.
    schema_errors = gcc.validate_assessments_payload(wrapped, completed_leaf_ids, leaf_ids)
    for err in schema_errors:
        errors.append(err.replace("assessments", field, 1) if err.startswith("assessments") else err)
    for index, item in enumerate(items):
        prefix = f"{field}[{index}]"
        if not isinstance(item, dict):
            continue
        errors.extend(_reject_extra_keys(item, ASSESSMENT_KEYS, prefix))
    return errors


def validate_checkpoint(payload: Any) -> list[str]:
    if not isinstance(payload, dict):
        return ["Checkpoint payload must be a JSON object."]
    errors = _reject_extra_keys(payload, ALLOWED_TOP_LEVEL, "Checkpoint")
    checkpoint_type = payload.get("checkpoint_type")
    if checkpoint_type not in CHECKPOINT_TYPES:
        errors.append(
            "checkpoint_type must be REVIEW, COMPLETION, PAUSE, or END_OF_SESSION."
        )

    leaves = cr.parse_master_leaves()
    completed = cr.parse_master_completed()
    leaf_ids = set(leaves)
    completed_ids = set(completed)

    completion = payload.get("completion")
    if not isinstance(completion, dict):
        errors.append("completion object is required.")
        completion = {}
    else:
        errors.extend(_reject_extra_keys(completion, COMPLETION_KEYS, "completion"))
        import generate_copilot_context as gcc

        errors.extend(gcc.validate_completion_payload({"completion": completion}, leaf_ids))

    assessments, assessment_errors = _assessment_items(payload.get("assessments"), "assessments")
    errors.extend(assessment_errors)

    progress = payload.get("lesson_progress")
    if not isinstance(progress, dict):
        errors.append("lesson_progress object is required.")
        progress = {}
    else:
        errors.extend(_reject_extra_keys(progress, LESSON_KEYS, "lesson_progress"))
        errors.extend(cr.validate_lesson_progress({"lesson_progress": progress}, leaves))

    activity_completion = payload.get("activity_completion")
    if activity_completion is not None:
        if checkpoint_type != "COMPLETION":
            errors.append("activity_completion is allowed only on COMPLETION checkpoints.")
        else:
            errors.extend(
                activity.validate_activity_completion(
                    activity_completion,
                    leaves,
                    progress.get("module_id") if isinstance(progress.get("module_id"), str) else None,
                )
            )

    pause_context = payload.get("pause_context")
    pause_required = checkpoint_type == "PAUSE" or (
        checkpoint_type == "END_OF_SESSION"
        and progress.get("last_lesson_status") == "in_progress"
    )
    if pause_context is None:
        if pause_required:
            errors.append(f"{checkpoint_type} checkpoints require pause_context.")
    else:
        errors.extend(
            validate_pause_context(
                pause_context,
                leaves,
                progress or None,
                checkpoint_type=checkpoint_type if isinstance(checkpoint_type, str) else None,
            )
        )

    pending = payload.get("pending_after_sync")
    pending_items: list[Any] = []
    if pending is not None:
        pending_items, pending_errors = _assessment_items(pending, "pending_after_sync")
        errors.extend(pending_errors)

    mark_complete = completion.get("mark_complete") is True
    topic_id = completion.get("topic_id")
    module_id = progress.get("module_id")
    last_status = progress.get("last_lesson_status")

    if checkpoint_type == "PAUSE" and mark_complete:
        errors.append("PAUSE checkpoints must not mark a Master Index leaf complete.")
    if checkpoint_type == "REVIEW" and mark_complete:
        errors.append("REVIEW checkpoints must not mark a Master Index leaf complete.")
    if mark_complete and last_status == "in_progress":
        errors.append(
            "Cannot mark a Master Index leaf complete while the current subtopic is in_progress."
        )
    if mark_complete and isinstance(topic_id, str) and isinstance(module_id, str) and topic_id != module_id:
        errors.append("completion.topic_id must match lesson_progress.module_id.")
    if mark_complete and isinstance(topic_id, str):
        import curriculum_hierarchy as hierarchy

        errors.extend(
            hierarchy.parent_completion_errors(
                topic_id,
                evidence=completion.get("evidence"),
            )
        )
    if (
        isinstance(topic_id, str)
        and topic_id in leaf_ids
        and topic_id not in completed_ids
        and mark_complete is False
        and checkpoint_type == "COMPLETION"
        and last_status == "completed"
        and progress.get("last_lesson_id") == topic_id
    ):
        # Completing the leaf ID itself is allowed only with mark_complete true.
        pass

    completing_leaf = mark_complete and isinstance(topic_id, str) and topic_id not in completed_ids
    assess_completed = set(completed_ids)
    if completing_leaf:
        # Primary assessments still cannot include the newly completed leaf.
        pass
    errors.extend(
        _validate_assessment_list(
            assessments,
            "assessments",
            assess_completed,
            leaf_ids,
            allow_empty=checkpoint_type != "REVIEW",
        )
    )
    if pending is not None:
        pending_completed = set(assess_completed)
        if completing_leaf and isinstance(topic_id, str):
            pending_completed.add(topic_id)
        errors.extend(
            _validate_assessment_list(
                pending_items,
                "pending_after_sync",
                pending_completed,
                leaf_ids,
                allow_empty=True,
            )
        )
        if pending_items and not completing_leaf:
            for index, item in enumerate(pending_items):
                if isinstance(item, dict) and item.get("topic_id") not in completed_ids:
                    errors.append(
                        f"pending_after_sync[{index}] can be applied only after a justified leaf completion and sync."
                    )
    return errors


def parse_review_log_records(text: str | None = None) -> list[dict[str, str]]:
    raw = text if text is not None else cr.REVIEW_LOG.read_text(encoding="utf-8")
    records: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for line in raw.splitlines():
        heading = LOG_HEADING_RE.match(line)
        if heading:
            if current:
                records.append(current)
            current = {
                "reviewed_at": heading.group("reviewed_at"),
                "topic_id": heading.group("topic_id"),
                "name": heading.group("name").strip(),
            }
            continue
        if current is None:
            continue
        if line.startswith("|") and "`" not in line[:3]:
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) >= 2 and cells[0] not in {"Field", "---"}:
                current[cells[0]] = cells[1]
    if current:
        records.append(current)
    return records


def assessment_fingerprint(item: dict[str, Any]) -> tuple[str, ...]:
    reviewed = str(item.get("reviewed_at") or "")[:10]
    dims = []
    for key in ("recall", "technical_reasoning", "practical_application"):
        value = item.get(key)
        dims.append("" if value is None else str(value))
    return (
        str(item.get("topic_id") or ""),
        reviewed,
        dims[0],
        dims[1],
        dims[2],
        str(item.get("source") or "copilot"),
        str(item.get("notes") or ""),
    )


def existing_assessment_fingerprints() -> set[tuple[str, ...]]:
    fingerprints: set[tuple[str, ...]] = set()
    for record in parse_review_log_records():
        fingerprints.add(
            assessment_fingerprint(
                {
                    "topic_id": record.get("topic_id"),
                    "reviewed_at": record.get("reviewed_at"),
                    "recall": None if record.get("recall") in (None, "—") else record.get("recall"),
                    "technical_reasoning": None
                    if record.get("technical_reasoning") in (None, "—")
                    else record.get("technical_reasoning"),
                    "practical_application": None
                    if record.get("practical_application") in (None, "—")
                    else record.get("practical_application"),
                    "source": record.get("source", "copilot"),
                    "notes": record.get("notes", ""),
                }
            )
        )
    return fingerprints


def filter_new_assessments(items: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], int]:
    seen = existing_assessment_fingerprints()
    fresh: list[dict[str, Any]] = []
    skipped = 0
    for item in items:
        fingerprint = assessment_fingerprint(item)
        if fingerprint in seen:
            skipped += 1
            continue
        seen.add(fingerprint)
        fresh.append(item)
    return fresh, skipped


def _leaf_rows(text: str) -> list[tuple[str, str, bool]]:
    import curriculum_hierarchy as hierarchy

    rows: list[tuple[str, str, bool]] = []
    leaf_ids = set(hierarchy.parse_master_leaves(text))
    for line in text.splitlines():
        match = LEAF_ROW_RE.match(line)
        if not match:
            continue
        topic_id = match.group(4).strip()
        name = match.group(5).strip()
        if name.lower() == "phase complete":
            continue
        if topic_id not in leaf_ids:
            continue
        rows.append((topic_id, name, match.group(2).lower() == "x"))
    return rows


def apply_leaf_completion(topic_id: str, summary: str) -> list[str]:
    """Tick one Master Index leaf and reconcile learning position. No duplicate rows."""
    text = cr.MASTER.read_text(encoding="utf-8")
    leaves = _leaf_rows(text)
    ids = [row[0] for row in leaves]
    if ids.count(topic_id) != 1:
        raise RuntimeError(f"Master Index must contain exactly one row for `{topic_id}`.")
    target = next(row for row in leaves if row[0] == topic_id)
    notes: list[str] = []
    new_lines: list[str] = []
    changed = False
    for line in text.splitlines():
        match = LEAF_ROW_RE.match(line)
        if match and match.group(4).strip() == topic_id:
            already = match.group(2).lower() == "x"
            current_summary = match.group(7).strip()
            new_summary = summary.strip()
            if already and current_summary not in {"", "—"}:
                new_lines.append(line)
                notes.append(f"`{topic_id}` was already complete; Master Index row left unchanged.")
                continue
            rebuilt = (
                f"{match.group(1)}[x]{match.group(3)}{match.group(5)}"
                f"{match.group(6)}{new_summary}{match.group(8)}"
            )
            new_lines.append(rebuilt)
            changed = True
            notes.append(f"Marked `{topic_id}` complete and wrote the Master Index summary.")
            continue
        new_lines.append(line)
    if not changed and not target[2]:
        raise RuntimeError(f"Could not update Master Index row for `{topic_id}`.")
    updated = "\n".join(new_lines)
    if text.endswith("\n"):
        updated += "\n"
    updated = reconcile_master_position(updated)
    cr.MASTER.write_text(updated, encoding="utf-8")
    return notes


def reconcile_master_position(text: str) -> str:
    leaves = _leaf_rows(text)
    completed = [row for row in leaves if row[2]]
    progress = len(completed)
    text = PROGRESS_RE.sub(
        f"**Progress:** {progress} topics completed (count `x` in **Status** for Master Index leaves only, excluding official subtopics and phase-complete rows).",
        text,
        count=1,
    )
    last = completed[-1] if completed else None
    next_leaf = None
    if last:
        seen_last = False
        for topic_id, name, done in leaves:
            if topic_id == last[0]:
                seen_last = True
                continue
            if seen_last and not done:
                next_leaf = (topic_id, name)
                break
    elif leaves:
        next_leaf = (leaves[0][0], leaves[0][1])

    def replace_field(label: str, value: str, source: str) -> str:
        pattern = re.compile(
            rf"^(\|\s*\*\*{re.escape(label)}\*\*\s*\|\s*).*(\s*\|)$",
            re.MULTILINE,
        )
        return pattern.sub(rf"\1{value}\2", source, count=1)

    if last:
        last_value = f"`{last[0]}` {last[1]}"
    else:
        last_value = "—"
    if next_leaf:
        next_value = f"`{next_leaf[0]}` {next_leaf[1]}"
    else:
        next_value = "—"
    text = replace_field("Last completed module", last_value, text)
    text = replace_field("Next module", next_value, text)
    text = replace_field("Current module", next_value, text)
    return text


def apply_assessments(items: list[dict[str, Any]]) -> tuple[int, int]:
    fresh, skipped = filter_new_assessments(items)
    if not fresh:
        return 0, skipped
    completed = cr.parse_master_completed()
    states = cr.parse_tracker()
    for tid, name in completed.items():
        if tid not in states:
            states[tid] = cr.TopicState(topic_id=tid, name=name)
    from datetime import date

    for item in fresh:
        tid = item["topic_id"]
        if tid not in completed:
            raise ValueError(f"Invalid topic_id (not a completed leaf in Master Index): {tid}")
        if tid not in states:
            states[tid] = cr.TopicState(topic_id=tid, name=completed[tid])
        reviewed_raw = item.get("reviewed_at", date.today().isoformat())
        reviewed_at = date.fromisoformat(str(reviewed_raw)[:10])
        log_entry = cr.apply_assessment(states[tid], item, reviewed_at)
        cr.append_review_log(log_entry)
    order = sorted(states.keys(), key=cr.topic_sort_key)
    cr.write_retention(states, order)
    return len(fresh), skipped


def write_pause_state(record: dict[str, Any]) -> None:
    pause_state_path().write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


def apply_checkpoint(payload: dict[str, Any], check_only: bool = False) -> tuple[int, list[str]]:
    errors = validate_checkpoint(payload)
    if errors:
        return 1, errors
    if check_only:
        return 0, ["Checkpoint is valid."]

    notes: list[str] = []
    completion = payload["completion"]
    progress = payload["lesson_progress"]
    checkpoint_type = payload["checkpoint_type"]
    assessments = payload.get("assessments") or []
    pending = payload.get("pending_after_sync") or []
    pause_context = payload.get("pause_context")
    activity_completion = payload.get("activity_completion")

    try:
        current_pause = load_pause_state()
    except PauseStateError as exc:
        return 1, [str(exc)]
    try:
        history = activity.load_history()
    except activity.ActivityHistoryError as exc:
        return 1, [str(exc)]

    activity_record = None
    if checkpoint_type == "COMPLETION":
        leaves_for_activity = cr.parse_master_leaves()
        if isinstance(activity_completion, dict):
            activity_record = activity.record_from_completion(
                activity_completion, leaves_for_activity
            )
        elif (
            current_pause.get("paused")
            and current_pause.get("lesson_id") in (None, "")
            and current_pause.get("lesson_title")
        ):
            activity_record = activity.record_from_pause(
                current_pause,
                str(progress.get("last_session_date") or current_pause.get("last_session_date") or ""),
                completion.get("evidence") if isinstance(completion.get("evidence"), str) else None,
                leaves_for_activity,
            )
            if activity_record is None:
                return 1, [
                    "COMPLETION checkpoint could not identify the unnumbered activity title."
                ]
        if activity_record is not None:
            stored_errors = activity.validate_stored_activity(
                activity_record, leaves_for_activity
            )
            if stored_errors:
                return 1, stored_errors + [
                    "Active pause was left unchanged because activity history could not be saved."
                ]
            history, inserted = activity.upsert_activity(history, activity_record)
            try:
                activity.write_history(history)
            except activity.ActivityHistoryError as exc:
                return 1, [str(exc), "Active pause was left unchanged because activity history could not be saved."]
            if inserted:
                notes.append(
                    f"Recorded completed activity `{activity_record['activity_title']}` in "
                    f"{activity.activity_history_path().name}."
                )
            else:
                notes.append(
                    f"Skipped duplicate activity `{activity_record['activity_title']}` in "
                    f"{activity.activity_history_path().name}."
                )

    if completion.get("mark_complete") is True:
        notes.extend(apply_leaf_completion(completion["topic_id"], completion["summary"]))
    else:
        notes.append("Master Index leaf completion left unchanged.")

    import curriculum_hierarchy as hierarchy

    last_lesson_id = progress.get("last_lesson_id")
    if (
        checkpoint_type == "COMPLETION"
        and activity_record is None
        and progress.get("last_lesson_status") == "completed"
        and isinstance(last_lesson_id, str)
        and last_lesson_id in hierarchy.parse_master_subtopics()
    ):
        notes.extend(hierarchy.apply_subtopic_completion(last_lesson_id))

    leaves = cr.parse_master_leaves()
    record = hierarchy.refresh_lesson_record(cr.lesson_record_from_progress(progress, leaves))
    cr.LESSON_STATE.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    notes.append(
        f"Updated {cr.LESSON_STATE.name} for module {record['current_module_id']} "
        f"lesson {record['last_lesson_id']}."
    )

    paused_at = progress.get("last_session_date")
    if pause_context is not None:
        paused = checkpoint_type in {"PAUSE", "END_OF_SESSION"} or progress.get(
            "last_lesson_status"
        ) == "in_progress"
        pause_record = pause_record_from_context(
            pause_context, checkpoint_type, paused_at, paused
        )
        if (
            not pause_record.get("last_completed_lesson_id")
            and progress.get("last_lesson_status") == "completed"
            and progress.get("last_lesson_id")
            and progress.get("last_lesson_title")
        ):
            pause_record["last_completed_lesson_id"] = progress.get("last_lesson_id")
            pause_record["last_completed_lesson_title"] = progress.get("last_lesson_title")
        write_pause_state(pause_record)
        notes.append(f"Updated {pause_state_path().name}.")
    elif checkpoint_type == "COMPLETION" and progress.get("last_lesson_status") == "completed":
        write_pause_state(cleared_pause_state(record))
        notes.append(f"Cleared active pause in {pause_state_path().name}.")
    elif checkpoint_type == "REVIEW":
        notes.append(f"{pause_state_path().name} left unchanged.")

    sync_code = cr.cmd_sync()
    if sync_code != 0:
        return sync_code, notes + ["sync failed."]

    applied, skipped = apply_assessments(assessments)
    if applied:
        notes.append(f"Applied {applied} assessment(s).")
    if skipped:
        notes.append(f"Skipped {skipped} duplicate assessment(s).")
    if pending:
        pending_applied, pending_skipped = apply_assessments(pending)
        if pending_applied:
            notes.append(f"Applied {pending_applied} pending assessment(s) after sync.")
        if pending_skipped:
            notes.append(f"Skipped {pending_skipped} duplicate pending assessment(s).")
    if not assessments and not pending:
        notes.append("No assessments to apply.")

    cr.write_session_state()
    notes.append("Regenerated session state, Copilot contexts, dashboard data, resume prompt, and README progress.")
    notes.append("Changed files:")
    for name in (
        "Curriculum-Master-Index.md",
        "CURRICULUM_LESSON_STATE.json",
        "CURRICULUM_PAUSE_STATE.json",
        "CURRICULUM_ACTIVITY_HISTORY.json",
        "CURRICULUM_RETENTION.md",
        "CURRICULUM_REVIEW_LOG.md",
        "CURRICULUM_SESSION_STATE.md",
        "COPILOT_SESSION_CONTEXT.md",
        "COPILOT_LEARNING_CONTEXT.md",
        "LEARNING_PROGRESS.json",
        "RESUME_PROMPT.md",
        "README.md",
    ):
        notes.append(f"- {name}")
    return 0, notes


def cmd_checkpoint(path: Path | None, check_only: bool = False) -> int:
    try:
        raw = path.read_text(encoding="utf-8") if path else sys.stdin.read()
    except OSError as exc:
        print(f"Could not read checkpoint payload: {exc}", file=sys.stderr)
        return 1
    try:
        payload = parse_checkpoint_text(raw)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    code, messages = apply_checkpoint(payload, check_only=check_only)
    stream = sys.stderr if code else sys.stdout
    for message in messages:
        print(message, file=stream)
    return code


SCHEMA_SECTION_TITLE = "Option B v2: Checkpoint JSON Schema and Validation Rules"
REQUIRED_TOP_LEVEL = (
    "checkpoint_type",
    "completion",
    "assessments",
    "lesson_progress",
)
OPTIONAL_TOP_LEVEL = (
    "pause_context",
    "pending_after_sync",
    "activity_completion",
)
REQUIRED_COMPLETION_KEYS = ("topic_id", "mark_complete")
OPTIONAL_COMPLETION_KEYS = ("summary", "evidence")
REQUIRED_ASSESSMENT_KEYS = ("topic_id",)
OPTIONAL_ASSESSMENT_KEYS = (
    "reviewed_at",
    "recall",
    "technical_reasoning",
    "practical_application",
    "source",
    "notes",
)
DISPLAY_LABEL_FIELD_NAMES = (
    "misconceptions_requiring_reinforcement",
    "current_concept",
)
JSON_FENCE_CAPTURE_RE = re.compile(r"```json\s*(.*?)\s*```", re.DOTALL | re.IGNORECASE)


def _sorted_keys(keys: Any) -> list[str]:
    return sorted(str(key) for key in keys)


def _example_state() -> dict[str, Any]:
    leaves = cr.parse_master_leaves()
    completed = cr.parse_master_completed()
    try:
        lesson = cr.load_lesson_state()
        module_id = lesson.current_module_id
        module_title = lesson.current_module_title
        last_id = lesson.last_lesson_id or module_id
        last_title = lesson.last_lesson_title or module_title
        session_date = lesson.last_session_date or "2026-12-23"
        if last_id and not (last_id == module_id or str(last_id).startswith(str(module_id) + ".")):
            if lesson.next_lesson_id and lesson.next_lesson_title:
                last_id = lesson.next_lesson_id
                last_title = lesson.next_lesson_title
            else:
                last_id = module_id
                last_title = module_title
    except cr.LessonStateError:
        module_id = next(iter(leaves), "1.1")
        module_title = leaves.get(module_id, "Illustrative leaf")
        last_id = module_id
        last_title = module_title
        session_date = "2026-12-23"
    review_id = next(iter(completed), None)
    if review_id is None:
        review_id = next((leaf_id for leaf_id in leaves if leaf_id != module_id), module_id)
    review_title = completed.get(review_id) or leaves.get(review_id, "Illustrative completed leaf")
    return {
        "module_id": module_id,
        "module_title": module_title,
        "last_lesson_id": last_id,
        "last_lesson_title": last_title,
        "session_date": session_date,
        "review_id": review_id,
        "review_title": review_title,
    }


def illustrative_checkpoint_examples() -> dict[str, dict[str, Any]]:
    """Return labelled illustrative checkpoints that use current curriculum IDs."""
    state = _example_state()
    module_id = state["module_id"]
    last_id = state["last_lesson_id"]
    last_title = state["last_lesson_title"]
    session_date = state["session_date"]
    completion = {
        "topic_id": module_id,
        "mark_complete": False,
        "summary": None,
        "evidence": "Illustrative observed evidence. Do not import this example.",
    }
    completed_progress = {
        "module_id": module_id,
        "last_lesson_id": last_id,
        "last_lesson_title": last_title,
        "last_lesson_status": "completed",
        "next_lesson_id": None,
        "next_lesson_title": None,
        "next_lesson_status": "not_determined",
        "last_session_date": session_date,
    }
    in_progress = dict(completed_progress)
    in_progress["last_lesson_status"] = "in_progress"
    numbered_pause = {
        "module_id": module_id,
        "lesson_id": last_id,
        "lesson_title": last_title,
        "lesson_status": "in_progress",
        "concepts_covered": ["Illustrative concept actually taught"],
        "completed_exercises": ["Illustrative completed exercise"],
        "unanswered_exercises": ["Illustrative unanswered exercise"],
        "misconceptions": ["Illustrative misconception still needing reinforcement"],
        "next_teaching_action": "Resume the unfinished illustrative exercise.",
        "assessment_evidence": ["Illustrative observed answer"],
        "last_session_date": session_date,
    }
    unnumbered_pause = dict(numbered_pause)
    unnumbered_pause["lesson_id"] = None
    unnumbered_pause["lesson_title"] = "Illustrative unnumbered activity"
    unnumbered_pause["next_teaching_action"] = (
        "Resume the illustrative unnumbered activity. Do not invent a lesson ID."
    )
    return {
        "REVIEW": {
            "checkpoint_type": "REVIEW",
            "completion": completion,
            "assessments": [
                {
                    "topic_id": state["review_id"],
                    "reviewed_at": session_date,
                    "recall": 2,
                    "technical_reasoning": 1,
                    "practical_application": 2,
                    "source": "copilot",
                    "notes": "Illustrative review. Do not import this example.",
                }
            ],
            "lesson_progress": completed_progress,
        },
        "COMPLETION": {
            "checkpoint_type": "COMPLETION",
            "completion": completion,
            "assessments": [],
            "lesson_progress": completed_progress,
            "activity_completion": {
                "activity_title": "Illustrative unnumbered activity",
                "parent_module_id": module_id,
                "completion_date": session_date,
                "completion_status": "completed",
                "concepts_covered": ["Illustrative concept demonstrated"],
                "assessment_evidence": ["Illustrative observed answer. Do not import this example."],
                "recall": 2,
                "technical_reasoning": 2,
                "practical_application": 2,
                "outstanding_exercises": [],
                "misconceptions": [],
            },
        },
        "PAUSE_NUMBERED": {
            "checkpoint_type": "PAUSE",
            "completion": completion,
            "assessments": [],
            "lesson_progress": in_progress,
            "pause_context": numbered_pause,
        },
        "PAUSE_UNNUMBERED": {
            "checkpoint_type": "PAUSE",
            "completion": completion,
            "assessments": [],
            "lesson_progress": completed_progress,
            "pause_context": unnumbered_pause,
        },
        "END_OF_SESSION": {
            "checkpoint_type": "END_OF_SESSION",
            "completion": completion,
            "assessments": [],
            "lesson_progress": in_progress,
            "pause_context": numbered_pause,
        },
    }


def _json_block(payload: dict[str, Any]) -> str:
    return "```json\n" + json.dumps(payload, indent=2) + "\n```"


def format_checkpoint_schema_section(*, compact: bool = True) -> str:
    """Render Copilot checkpoint instructions from the importer schema."""
    examples = illustrative_checkpoint_examples()
    required_top = ", ".join(f"`{key}`" for key in REQUIRED_TOP_LEVEL)
    optional_top = ", ".join(f"`{key}`" for key in OPTIONAL_TOP_LEVEL)
    completion_required = ", ".join(f"`{key}`" for key in REQUIRED_COMPLETION_KEYS)
    completion_optional = ", ".join(f"`{key}`" for key in OPTIONAL_COMPLETION_KEYS)
    assessment_optional = ", ".join(f"`{key}`" for key in OPTIONAL_ASSESSMENT_KEYS)
    pause_required = ", ".join(f"`{key}`" for key in sorted(PAUSE_KEYS))
    pause_optional = ", ".join(f"`{key}`" for key in sorted(OPTIONAL_PAUSE_KEYS))
    lesson_fields = ", ".join(f"`{key}`" for key in sorted(LESSON_KEYS))
    types = ", ".join(f"`{key}`" for key in sorted(CHECKPOINT_TYPES))
    display_warning = ", ".join(f"`{name}`" for name in DISPLAY_LABEL_FIELD_NAMES)
    lines = [
        f"## {SCHEMA_SECTION_TITLE}",
        "",
        "The checkpoint importer in `scripts/curriculum_checkpoint.py` is the authoritative schema. "
        "Use only the field names below. Dashboard labels such as Outstanding exercises are display text "
        f"for pause lists. Do not emit {display_warning}. "
        "Completed unnumbered activities use optional `activity_completion`.",
        "",
        "### A. Supported checkpoint types",
        "",
        f"- {types}",
        "",
        "### B. Required and optional top-level fields",
        "",
        f"- Required: {required_top}",
        f"- Optional: {optional_top}",
        "- Any other top-level field is rejected.",
        "",
        "### C. Required and optional nested fields",
        "",
        f"- `completion` required: {completion_required}. Optional: {completion_optional}.",
        "- `assessments` is an array. Each item requires `topic_id` and at least one scored dimension.",
        f"- Assessment optional fields: {assessment_optional}.",
        f"- `lesson_progress` fields: {lesson_fields}. All of these keys are required.",
        f"- `pause_context` required: {pause_required}.",
        f"- `pause_context` optional: {pause_optional}.",
        "- `activity_completion` required fields: `activity_title`, `parent_module_id`, `completion_date`, "
        "`completion_status`, `concepts_covered`, `assessment_evidence`.",
        "- `activity_completion` optional fields: `recall`, `technical_reasoning`, `practical_application`, "
        "`outstanding_exercises`, `misconceptions`.",
        "",
        "### D. Exact supported field names",
        "",
        "- Use `unanswered_exercises` in `pause_context`, not Outstanding exercises.",
        "- Use `misconceptions`, not Misconceptions requiring reinforcement.",
        "- Use `assessment_evidence` for observed answers already collected.",
        "- Use `concepts_covered`, `completed_exercises`, and `next_teaching_action`.",
        "- Use `activity_completion` for a completed unnumbered activity. Do not put that record in `pause_context`.",
        "",
        "### E. Allowed values and data types",
        "",
        "- `checkpoint_type` is one of the four supported strings.",
        "- `mark_complete` is a boolean. `summary` is a single sentence when true, otherwise null.",
        "- Assessment scores are integers 0-2. Omit an untested dimension.",
        "- Lesson IDs are hierarchical strings. Titles are non-empty single-line strings.",
        "- Dates are `YYYY-MM-DD`. Pause lists are arrays of non-empty single-line strings.",
        "- `last_lesson_status` is `completed` or `in_progress`.",
        "- When `next_lesson_id` is null, `next_lesson_title` is null and `next_lesson_status` is `not_determined`.",
        "",
        "### F. Conditional validation rules",
        "",
        "- `PAUSE` requires `pause_context` and must keep `mark_complete` false.",
        "- `REVIEW` must keep `mark_complete` false and must include at least one assessment.",
        "- `END_OF_SESSION` requires `pause_context` when `last_lesson_status` is `in_progress`.",
        "- `COMPLETION` may omit `pause_context`. A completed numbered subtopic does not tick the parent leaf.",
        "- `activity_completion` is allowed only on `COMPLETION`. `parent_module_id` must match `lesson_progress.module_id`.",
        "- `activity_completion.activity_title` must not be an official lesson ID.",
        "- `pending_after_sync` is allowed only with a justified leaf completion.",
        "",
        "### G. Unnumbered learning activities",
        "",
        "- `pause_context.lesson_id` may be null only on `PAUSE` or `END_OF_SESSION`.",
        "- When `lesson_id` is null, `lesson_status` must be `in_progress` and `lesson_title` is the activity title.",
        "- Null `lesson_id` also requires `next_lesson_id` null and `next_lesson_status` `not_determined`.",
        "- A completed unnumbered activity uses `COMPLETION` without `pause_context`. Do not invent an official ID.",
        "- Include `activity_completion` when completing an unnumbered activity so the title and evidence can be stored.",
        "- If `activity_completion` is omitted, the importer may recover the title from an active unnumbered pause. It must not infer a title from the parent module ID alone.",
        "",
        "### H. Preserving existing lesson progress",
        "",
        "- Keep `lesson_progress.last_lesson_id` as the last official numbered lesson or leaf.",
        "- An unnumbered activity does not replace `last_lesson_id`.",
        "- Leave `next_lesson_id` null until an official next lesson is verified and selected.",
        "",
        "### I. Clearing completed pause states",
        "",
        "- A `COMPLETION` checkpoint with `last_lesson_status` `completed` and no `pause_context` clears the active pause.",
        "- Completed unnumbered activity evidence is written to `CURRICULUM_ACTIVITY_HISTORY.json` before the pause is cleared.",
        "- If activity-history persistence fails, the active pause is left unchanged.",
        "- `REVIEW` leaves the existing pause record unchanged.",
        "- `PAUSE` and unfinished `END_OF_SESSION` keep the pause active.",
        "",
        "### J. Recording assessments",
        "",
        "- Score only completed Master Index leaves listed in this document.",
        "- Put a newly completed leaf review in `pending_after_sync` until the leaf is `[x]` and `sync` has run.",
        "- Duplicate assessments already in the review log are skipped.",
        "",
        "### K. Incomplete or partial assessments",
        "",
        "- One or two scored dimensions are allowed. The review is stored as `incomplete`.",
        "- Do not invent a total from a subset of dimensions.",
        "- Use `\"assessments\": []` when nothing eligible was scored, except on `REVIEW`.",
        "",
        "### L. Preventing fabricated lesson IDs",
        "",
        "- `module_id` and `completion.topic_id` must be a Master Index leaf.",
        "- A sublesson ID must stay under the current module. Parent groupings are rejected.",
        "- If the next official lesson is unknown, keep null and `not_determined`. Do not invent an ID or title.",
        "- If the schema cannot represent a learning state, report the limitation instead of emitting invalid JSON.",
        "",
        "### Checkpoint-specific rules",
        "",
        "- `COMPLETION`: use after assessed completion of a numbered subtopic, unnumbered activity, or whole leaf. "
        "Keep `mark_complete` false unless the whole leaf was demonstrated. Preserve the last numbered lesson. "
        "Omit `pause_context` for a completed unnumbered activity and include `activity_completion` so the importer can store the activity and then clear the pause.",
        "- `PAUSE`: use for Pause or Stop. Preserve unanswered exercises, misconceptions, assessment evidence, "
        "and the exact next teaching action with the importer field names.",
        "- `REVIEW`: record only tested dimensions. Do not change completion ticks or historical review records.",
        "- `END_OF_SESSION`: preserve the final position and outstanding work. Do not mark unfinished work complete.",
        "",
        "### Illustrative examples",
        "",
        "These examples use current curriculum IDs and illustrative evidence. They are schema samples, "
        "not a handoff, and must not be imported into real curriculum progress.",
        "",
        "#### REVIEW",
        "",
        _json_block(examples["REVIEW"]),
        "",
        "#### COMPLETION",
        "",
        _json_block(examples["COMPLETION"]),
        "",
        "#### PAUSE with a numbered lesson",
        "",
        _json_block(examples["PAUSE_NUMBERED"]),
        "",
        "#### PAUSE with an unnumbered activity",
        "",
        _json_block(examples["PAUSE_UNNUMBERED"]),
        "",
        "#### END_OF_SESSION",
        "",
        _json_block(examples["END_OF_SESSION"]),
        "",
    ]
    if not compact:
        lines.extend(
            [
                "### Full importer notes",
                "",
                "- Extra keys are rejected at every object level.",
                "- `PAUSE` and `REVIEW` cannot set `mark_complete` true.",
                "- A leaf cannot be marked complete while `last_lesson_status` is `in_progress`.",
                "- `completion.topic_id` must match `lesson_progress.module_id` when marking a leaf complete.",
                "- `pause_context.module_id` must match `lesson_progress.module_id`.",
                "- When a numbered pause `lesson_id` equals `last_lesson_id`, the two status fields must match.",
                "- Optional `pause_context.last_session_date` must match `lesson_progress.last_session_date` when both are present.",
                "- Cursor validates with `checkpoint --check` before import. Invalid JSON is not applied.",
                "",
            ]
        )
    return "\n".join(lines)


def extract_schema_examples(text: str) -> list[dict[str, Any]]:
    if SCHEMA_SECTION_TITLE not in text:
        return []
    section = text.split(SCHEMA_SECTION_TITLE, 1)[1]
    examples: list[dict[str, Any]] = []
    for block in JSON_FENCE_CAPTURE_RE.findall(section):
        try:
            parsed = json.loads(block)
        except json.JSONDecodeError:
            continue
        if isinstance(parsed, dict) and "checkpoint_type" in parsed:
            examples.append(parsed)
    return examples


def _collect_keys(payload: Any) -> set[str]:
    keys: set[str] = set()
    if isinstance(payload, dict):
        keys.update(payload)
        for value in payload.values():
            keys.update(_collect_keys(value))
    elif isinstance(payload, list):
        for item in payload:
            keys.update(_collect_keys(item))
    return keys


def checkpoint_schema_consistency_errors(text: str) -> list[str]:
    errors: list[str] = []
    if SCHEMA_SECTION_TITLE not in text:
        return [f"Missing section: {SCHEMA_SECTION_TITLE}"]
    section = text.split(SCHEMA_SECTION_TITLE, 1)[1]
    next_heading = re.search(r"\n## ", section)
    if next_heading:
        section = section[: next_heading.start()]
    required_tokens = (
        list(REQUIRED_TOP_LEVEL)
        + list(OPTIONAL_TOP_LEVEL)
        + list(COMPLETION_KEYS)
        + list(ASSESSMENT_KEYS)
        + list(LESSON_KEYS)
        + list(ALLOWED_PAUSE_KEYS)
        + list(activity.ACTIVITY_COMPLETION_KEYS)
        + list(CHECKPOINT_TYPES)
        + ["activity_completion"]
        + [
            "unanswered_exercises",
            "misconceptions",
            "assessment_evidence",
            "not_determined",
            "in_progress",
            "pending_after_sync",
        ]
    )
    for token in required_tokens:
        if f"`{token}`" not in section:
            errors.append(f"Schema documentation is missing importer field `{token}`.")
    for forbidden in DISPLAY_LABEL_FIELD_NAMES:
        if f'"{forbidden}"' in section:
            errors.append(f"Schema documentation uses unsupported field `{forbidden}`.")
    examples = extract_schema_examples(text)
    expected_types = {"REVIEW", "COMPLETION", "PAUSE", "END_OF_SESSION"}
    found_types = {item.get("checkpoint_type") for item in examples}
    missing_types = sorted(expected_types - found_types)
    if missing_types:
        errors.append("Schema examples missing checkpoint types: " + ", ".join(missing_types) + ".")
    if len(examples) < 5:
        errors.append("Schema documentation must include the five illustrative checkpoint examples.")
    allowed = (
        set(ALLOWED_TOP_LEVEL)
        | set(COMPLETION_KEYS)
        | set(ASSESSMENT_KEYS)
        | set(LESSON_KEYS)
        | set(ALLOWED_PAUSE_KEYS)
        | set(activity.ACTIVITY_COMPLETION_KEYS)
    )
    for index, example in enumerate(examples):
        extra = sorted(_collect_keys(example) - allowed)
        if extra:
            errors.append(
                f"Schema example {index} uses unsupported fields: " + ", ".join(extra) + "."
            )
        validation = validate_checkpoint(example)
        if validation:
            errors.append(
                f"Schema example {index} failed importer validation: " + "; ".join(validation)
            )
    pause_examples = [item for item in examples if item.get("checkpoint_type") == "PAUSE"]
    if not any(
        isinstance(item.get("pause_context"), dict) and item["pause_context"].get("lesson_id") is None
        for item in pause_examples
    ):
        errors.append("Schema examples must include a PAUSE checkpoint for an unnumbered activity.")
    if not any(
        isinstance(item.get("pause_context"), dict) and item["pause_context"].get("lesson_id")
        for item in pause_examples
    ):
        errors.append("Schema examples must include a PAUSE checkpoint for a numbered lesson.")
    completion_examples = [item for item in examples if item.get("checkpoint_type") == "COMPLETION"]
    if completion_examples and any("pause_context" in item for item in completion_examples):
        errors.append("The COMPLETION example must omit pause_context.")
    if completion_examples and not any("activity_completion" in item for item in completion_examples):
        errors.append("The COMPLETION example must include activity_completion for an unnumbered activity.")
    if "lesson_id` may be null only on `PAUSE` or `END_OF_SESSION`" not in section:
        errors.append("Schema documentation must state the unnumbered lesson_id rule.")
    if "clears the active pause" not in section:
        errors.append("Schema documentation must state when a completed pause is cleared.")
    return errors

