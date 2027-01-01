#!/usr/bin/env python3
"""Learning-path catalog, active-path state, and path-aware next-topic selection.

The Master Index remains authoritative for topic identity and completion.
Paths reference existing topic IDs. Missing path state defaults to the
Legacy Master Index Path so existing learners are not migrated.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import curriculum_hierarchy as hierarchy
import curriculum_prerequisites as prereq

SCRIPTS = Path(__file__).resolve().parent
CATALOG_PATH = SCRIPTS / "curriculum_learning_paths.json"
LEGACY_PATH_ID = "legacy-master-index"
RECOMMENDED_PATH_ID = "systems-engineering"
PATH_STATE_NAME = "CURRICULUM_PATH_STATE.json"
ALLOWED_STATE_KEYS = frozenset(
    {
        "active_path_id",
        "recommended_path_id",
        "selected_explicitly",
        "switched_at",
    }
)
ALLOWED_PATH_KEYS = frozenset(
    {
        "path_id",
        "title",
        "description",
        "kind",
        "recommended_for_new_learners",
        "sequence",
        "optional_topic_ids",
        "stages",
        "roadmap_milestones",
    }
)
ALLOWED_STAGE_KEYS = frozenset({"stage_id", "title", "role", "topic_ids"})
STAGE_ROLES = frozenset({"required", "recommended", "optional", "advanced"})


class LearningPathError(RuntimeError):
    """Raised when the path catalog or learner path state is invalid."""


def repo_root() -> Path:
    import curriculum_retention as cr

    return cr.REPO_ROOT


def catalog_path() -> Path:
    return CATALOG_PATH


def path_state_path() -> Path:
    return repo_root() / PATH_STATE_NAME


def load_catalog(path: Path | None = None) -> dict[str, Any]:
    target = path or catalog_path()
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise LearningPathError(f"Could not read learning-path catalog: {exc}") from exc
    if not isinstance(data, dict):
        raise LearningPathError("Learning-path catalog must be a JSON object.")
    return data


def default_path_state() -> dict[str, Any]:
    return {
        "active_path_id": LEGACY_PATH_ID,
        "recommended_path_id": RECOMMENDED_PATH_ID,
        "selected_explicitly": False,
        "switched_at": None,
    }


def load_path_state() -> dict[str, Any]:
    target = path_state_path()
    if not target.is_file():
        return default_path_state()
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise LearningPathError(f"Could not read {PATH_STATE_NAME}: {exc}") from exc
    errors = validate_path_state(data)
    if errors:
        raise LearningPathError("; ".join(errors))
    return data


def validate_path_state(data: Any, catalog: dict[str, Any] | None = None) -> list[str]:
    if not isinstance(data, dict):
        return [f"{PATH_STATE_NAME} must be a JSON object."]
    errors: list[str] = []
    extra = sorted(key for key in data if key not in ALLOWED_STATE_KEYS)
    missing = [key for key in ALLOWED_STATE_KEYS if key not in data]
    if extra:
        errors.append(f"{PATH_STATE_NAME} has unsupported fields: " + ", ".join(extra) + ".")
    if missing:
        errors.append(f"{PATH_STATE_NAME} is missing: " + ", ".join(missing) + ".")
        return errors
    paths = path_map(catalog)
    active = data.get("active_path_id")
    recommended = data.get("recommended_path_id")
    if active not in paths:
        errors.append(f"Unknown active_path_id `{active}`.")
    if recommended not in paths:
        errors.append(f"Unknown recommended_path_id `{recommended}`.")
    if not isinstance(data.get("selected_explicitly"), bool):
        errors.append("selected_explicitly must be true or false.")
    switched = data.get("switched_at")
    if switched is not None and not isinstance(switched, str):
        errors.append("switched_at must be a string or null.")
    return errors


def path_map(catalog: dict[str, Any] | None = None) -> dict[str, dict[str, Any]]:
    data = catalog if catalog is not None else load_catalog()
    paths = data.get("paths") or []
    if not isinstance(paths, list):
        raise LearningPathError("Learning-path catalog paths must be a list.")
    mapped: dict[str, dict[str, Any]] = {}
    for item in paths:
        if isinstance(item, dict) and item.get("path_id"):
            mapped[str(item["path_id"])] = item
    return mapped


def active_path_id() -> str:
    try:
        return str(load_path_state().get("active_path_id") or LEGACY_PATH_ID)
    except LearningPathError:
        return LEGACY_PATH_ID


def get_path(path_id: str | None = None, catalog: dict[str, Any] | None = None) -> dict[str, Any]:
    mapped = path_map(catalog)
    target = path_id or active_path_id()
    if target not in mapped:
        raise LearningPathError(f"Unknown learning path `{target}`.")
    return mapped[target]


def path_sequence(path_id: str | None = None, *, include_optional: bool = False) -> list[str]:
    path = get_path(path_id)
    sequence = [str(item) for item in path.get("sequence") or []]
    if include_optional:
        for item in path.get("optional_topic_ids") or []:
            topic_id = str(item)
            if topic_id not in sequence:
                sequence.append(topic_id)
    return sequence


def path_topic_ids(path_id: str | None = None) -> set[str]:
    path = get_path(path_id)
    ids = {str(item) for item in path.get("sequence") or []}
    ids.update(str(item) for item in path.get("optional_topic_ids") or [])
    return ids


def progression_leaf_ids(path_id: str | None = None, text: str | None = None) -> list[str]:
    """Return teaching-order leaves for the active or named path.

    Legacy order is Master Index file order. Other paths use catalog sequence.
    """
    target = path_id or active_path_id()
    if target == LEGACY_PATH_ID:
        return hierarchy.ordered_leaf_ids(text)
    return path_sequence(target)


def next_incomplete_leaf_on_path(
    leaf_id: str,
    text: str | None = None,
    path_id: str | None = None,
) -> str | None:
    completed = hierarchy.parse_master_completed_leaves(text)
    target = path_id or active_path_id()
    if target == LEGACY_PATH_ID:
        leaves = hierarchy.ordered_leaf_ids(text)
        if leaf_id not in leaves:
            return None
        for candidate in leaves[leaves.index(leaf_id) + 1 :]:
            if candidate not in completed:
                return candidate
        return None
    for candidate in path_sequence(target, include_optional=True):
        if candidate not in completed:
            return candidate
    return None


def include_optional_needed(path_id: str | None = None) -> bool:
    return (path_id or active_path_id()) != LEGACY_PATH_ID


def first_eligible_incomplete(
    text: str | None = None,
    path_id: str | None = None,
) -> dict[str, Any]:
    """Select the first incomplete eligible leaf on the path."""
    result: dict[str, Any] = {
        "leaf_id": None,
        "leaf_title": None,
        "lesson_id": None,
        "lesson_title": None,
        "blockers": [],
        "route": [],
        "reason": None,
        "eligible": False,
    }
    leaves = hierarchy.parse_master_leaves(text)
    completed = hierarchy.parse_master_completed_leaves(text)
    sequence = progression_leaf_ids(path_id, text)
    optional = []
    if include_optional_needed(path_id):
        optional = [
            item
            for item in path_sequence(path_id, include_optional=True)
            if item not in sequence
        ]
    for candidate in sequence + optional:
        if candidate in completed:
            continue
        if candidate not in leaves:
            result["reason"] = "unavailable_topic"
            result["blockers"] = [candidate]
            return result
        official = hierarchy.official_subtopics_for_leaf(candidate, text)
        first = hierarchy.next_incomplete_subtopic(candidate, text)
        if official and first is None:
            continue
        lesson_id = str(first["topic_id"]) if first else candidate
        lesson_title = str(first["title"]) if first else leaves[candidate]
        blockers = prereq.unmet_required(lesson_id, text=text) if first else []
        result["leaf_id"] = candidate
        result["leaf_title"] = leaves[candidate]
        result["lesson_id"] = lesson_id
        result["lesson_title"] = lesson_title
        if blockers:
            result["blockers"] = blockers
            result["route"] = prerequisite_route(blockers, text)
            result["reason"] = "blocked_required"
            return result
        result["eligible"] = True
        result["reason"] = "ready"
        return result
    result["reason"] = "path_complete"
    return result


def prerequisite_route(blockers: list[str], text: str | None = None) -> list[str]:
    leaves = hierarchy.parse_master_leaves(text)
    route: list[str] = []
    for item in blockers:
        if item in leaves:
            route.append(item)
            continue
        parent = item
        parts = item.split(".")
        while len(parts) > 1:
            parts = parts[:-1]
            parent = ".".join(parts)
            if parent in leaves:
                route.append(parent)
                break
        if item not in route:
            route.append(item)
    unique: list[str] = []
    for item in route:
        if item not in unique:
            unique.append(item)
    return unique


def current_topic_on_path(leaf_id: str, path_id: str | None = None) -> bool:
    return leaf_id in path_topic_ids(path_id)


def leaf_is_eligible(leaf_id: str, text: str | None = None) -> tuple[bool, list[str]]:
    completed = hierarchy.parse_master_completed_leaves(text)
    if leaf_id in completed:
        return False, []
    first = hierarchy.next_incomplete_subtopic(leaf_id, text)
    if first is None:
        official = hierarchy.official_subtopics_for_leaf(leaf_id, text)
        if official:
            return False, []
        return True, []
    blockers = prereq.unmet_required(str(first["topic_id"]), text=text)
    return (not blockers), blockers


def select_next_topic(
    *,
    current_leaf_id: str | None = None,
    text: str | None = None,
    path_id: str | None = None,
    paused: bool = False,
    last_lesson_status: str | None = None,
) -> dict[str, Any]:
    """Path-aware next-topic selection. Does not mark anything complete."""
    target_path = path_id or active_path_id()
    leaves = hierarchy.parse_master_leaves(text)
    completed = hierarchy.parse_master_completed_leaves(text)
    current = current_leaf_id
    if current is None:
        try:
            import curriculum_retention as cr

            current = cr.load_lesson_state().current_module_id
        except Exception:
            current = None

    explanation: dict[str, Any] = {
        "path_id": target_path,
        "current_leaf_id": current,
        "leaf_id": None,
        "leaf_title": None,
        "lesson_id": None,
        "lesson_title": None,
        "blockers": [],
        "route": [],
        "reason": None,
        "retained_current": False,
    }

    if paused or last_lesson_status == "in_progress":
        if current and current in leaves:
            first = hierarchy.next_incomplete_subtopic(current, text)
            explanation.update(
                {
                    "leaf_id": current,
                    "leaf_title": leaves[current],
                    "lesson_id": None if first is None else str(first["topic_id"]),
                    "lesson_title": None if first is None else str(first["title"]),
                    "reason": "preserve_in_progress",
                    "retained_current": True,
                }
            )
            return explanation

    if current and current in leaves and current not in completed:
        on_path = current_topic_on_path(current, target_path) or target_path == LEGACY_PATH_ID
        eligible, blockers = leaf_is_eligible(current, text)
        if on_path:
            first = hierarchy.next_incomplete_subtopic(current, text)
            explanation.update(
                {
                    "leaf_id": current,
                    "leaf_title": leaves[current],
                    "lesson_id": None if first is None else str(first["topic_id"]),
                    "lesson_title": None if first is None else str(first["title"]),
                    "retained_current": True,
                }
            )
            if blockers:
                explanation["blockers"] = blockers
                explanation["route"] = prerequisite_route(blockers, text)
                explanation["reason"] = "blocked_required"
            else:
                explanation["reason"] = "retain_current"
            return explanation

    if current and current in completed:
        nxt = next_incomplete_leaf_on_path(current, text, target_path)
        if nxt is None:
            chosen = first_eligible_incomplete(text, target_path)
        else:
            chosen = _describe_leaf(nxt, text)
        explanation.update(chosen)
        return explanation

    chosen = first_eligible_incomplete(text, target_path)
    explanation.update(chosen)
    return explanation


def _describe_leaf(leaf_id: str, text: str | None = None) -> dict[str, Any]:
    leaves = hierarchy.parse_master_leaves(text)
    first = hierarchy.next_incomplete_subtopic(leaf_id, text)
    blockers = hierarchy.next_lesson_blockers(leaf_id, text)
    result = {
        "leaf_id": leaf_id,
        "leaf_title": leaves.get(leaf_id),
        "lesson_id": None if first is None else str(first["topic_id"]),
        "lesson_title": None if first is None else str(first["title"]),
        "blockers": blockers,
        "route": prerequisite_route(blockers, text) if blockers else [],
        "reason": "blocked_required" if blockers else "ready",
        "eligible": not blockers,
        "retained_current": False,
    }
    return result


def switch_path(path_id: str, *, apply_lesson: bool = True) -> dict[str, Any]:
    """Switch active path without changing completion, retention, or assessments."""
    catalog = load_catalog()
    errors = validate_catalog(catalog)
    if errors:
        raise LearningPathError("; ".join(errors))
    if path_id not in path_map(catalog):
        raise LearningPathError(f"Unknown learning path `{path_id}`.")

    import curriculum_retention as cr

    before_ticks = hierarchy.parse_master_completed_leaves()
    lesson = json.loads(cr.LESSON_STATE.read_text(encoding="utf-8"))
    current = str(lesson.get("current_module_id") or "")
    paused = False
    try:
        import curriculum_checkpoint as checkpoint

        paused = bool(checkpoint.load_pause_state().get("paused"))
    except Exception:
        paused = True

    selection = select_next_topic(
        current_leaf_id=current,
        path_id=path_id,
        paused=paused,
        last_lesson_status=str(lesson.get("last_lesson_status") or ""),
    )
    # After an explicit switch, retain current only when it belongs to the new path.
    if (
        not paused
        and lesson.get("last_lesson_status") != "in_progress"
        and current
        and current_topic_on_path(current, path_id)
        and current not in hierarchy.parse_master_completed_leaves()
    ):
        eligible, blockers = leaf_is_eligible(current)
        first = hierarchy.next_incomplete_subtopic(current)
        selection = {
            "path_id": path_id,
            "current_leaf_id": current,
            "leaf_id": current,
            "leaf_title": hierarchy.parse_master_leaves().get(current),
            "lesson_id": None if first is None else str(first["topic_id"]),
            "lesson_title": None if first is None else str(first["title"]),
            "blockers": blockers,
            "route": prerequisite_route(blockers) if blockers else [],
            "reason": "blocked_required" if blockers else "retain_current",
            "retained_current": True,
            "eligible": eligible,
        }
    elif not paused and lesson.get("last_lesson_status") != "in_progress":
        selection = first_eligible_incomplete(path_id=path_id)
        selection["path_id"] = path_id
        selection["retained_current"] = False

    state = default_path_state()
    state["active_path_id"] = path_id
    state["selected_explicitly"] = True
    state["switched_at"] = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    path_state_path().write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

    notes = [
        f"Active path set to `{path_id}`.",
        "Completion ticks, retention records, and assessments were left unchanged.",
    ]
    if apply_lesson and selection.get("leaf_id") and selection.get("reason") != "path_complete":
        updated = dict(lesson)
        leaves = hierarchy.parse_master_leaves()
        new_leaf = str(selection["leaf_id"])
        if new_leaf != current and selection.get("reason") != "blocked_required":
            updated["current_module_id"] = new_leaf
            updated["current_module_title"] = leaves[new_leaf]
            if selection.get("lesson_id"):
                updated["next_lesson_id"] = selection["lesson_id"]
                updated["next_lesson_title"] = selection["lesson_title"]
                updated["next_lesson_status"] = "not_started"
            cr.LESSON_STATE.write_text(json.dumps(updated, indent=2) + "\n", encoding="utf-8")
            notes.append(
                f"Lesson continuation moved to `{new_leaf}`"
                + (
                    f" / `{selection['lesson_id']}`."
                    if selection.get("lesson_id")
                    else "."
                )
            )
        elif selection.get("reason") == "blocked_required":
            notes.append(blocked_message(selection))
        else:
            notes.append(f"Retained current leaf `{current}`.")
    elif selection.get("reason") == "path_complete":
        notes.append("No eligible incomplete topic remains on the selected path.")

    after_ticks = hierarchy.parse_master_completed_leaves()
    if after_ticks != before_ticks:
        raise LearningPathError("Path switch changed completion ticks.")
    return {"state": state, "selection": selection, "notes": notes}


def blocked_message(selection: dict[str, Any]) -> str:
    blockers = ", ".join(f"`{item}`" for item in selection.get("blockers") or [])
    route = ", ".join(f"`{item}`" for item in selection.get("route") or [])
    lesson = selection.get("lesson_id") or selection.get("leaf_id")
    text = f"Next topic `{lesson}` is blocked. Unmet REQUIRED prerequisites: {blockers}."
    if route:
        text += f" Safe route: complete {route} without skipping those lessons."
    off_path = [
        item
        for item in selection.get("route") or []
        if item not in path_topic_ids(selection.get("path_id"))
        and item in hierarchy.parse_master_leaves()
    ]
    if off_path:
        text += " Prerequisite leaves outside the active path: " + ", ".join(
            f"`{item}`" for item in off_path
        ) + "."
    return text


def validate_catalog(
    catalog: dict[str, Any] | None = None,
    text: str | None = None,
) -> list[str]:
    data = catalog if catalog is not None else load_catalog()
    errors: list[str] = []
    leaves = hierarchy.parse_master_leaves(text)
    subtopics = hierarchy.parse_master_subtopics(text)
    reserved = prereq.reserved_ids()
    references = prereq.reference_ids()
    paths = data.get("paths")
    if not isinstance(paths, list) or not paths:
        return ["Learning-path catalog must contain a non-empty paths list."]
    seen_ids: set[str] = set()
    recommended = 0
    for item in paths:
        if not isinstance(item, dict):
            errors.append("Each learning path must be an object.")
            continue
        extra = sorted(key for key in item if key not in ALLOWED_PATH_KEYS)
        if extra:
            errors.append(
                f"Path `{item.get('path_id')}` has unsupported fields: " + ", ".join(extra) + "."
            )
        path_id = str(item.get("path_id") or "")
        if not path_id:
            errors.append("A learning path is missing path_id.")
            continue
        if path_id in seen_ids:
            errors.append(f"Duplicate path_id `{path_id}`.")
        seen_ids.add(path_id)
        if item.get("recommended_for_new_learners"):
            recommended += 1
        sequence = item.get("sequence") or []
        optional = item.get("optional_topic_ids") or []
        stages = item.get("stages") or []
        if not sequence:
            errors.append(f"Path `{path_id}` is empty.")
        if not isinstance(sequence, list) or not isinstance(optional, list) or not isinstance(stages, list):
            errors.append(f"Path `{path_id}` has invalid sequence, optional topics, or stages.")
            continue
        refs = [str(topic) for topic in sequence] + [str(topic) for topic in optional]
        if len(refs) != len(set(refs)):
            errors.append(f"Path `{path_id}` has duplicate topic references.")
        stage_refs: list[str] = []
        stage_ids: set[str] = set()
        for stage in stages:
            if not isinstance(stage, dict):
                errors.append(f"Path `{path_id}` has a non-object stage.")
                continue
            extra_stage = sorted(key for key in stage if key not in ALLOWED_STAGE_KEYS)
            if extra_stage:
                errors.append(
                    f"Path `{path_id}` stage has unsupported fields: " + ", ".join(extra_stage) + "."
                )
            stage_id = str(stage.get("stage_id") or "")
            if not stage_id:
                errors.append(f"Path `{path_id}` has a stage without stage_id.")
            elif stage_id in stage_ids:
                errors.append(f"Path `{path_id}` has duplicate stage_id `{stage_id}`.")
            stage_ids.add(stage_id)
            if stage.get("role") not in STAGE_ROLES:
                errors.append(f"Path `{path_id}` stage `{stage_id}` has invalid role.")
            topic_ids = stage.get("topic_ids") or []
            if not isinstance(topic_ids, list):
                errors.append(f"Path `{path_id}` stage `{stage_id}` topic_ids must be a list.")
                continue
            stage_refs.extend(str(topic) for topic in topic_ids)
        if sorted(stage_refs) != sorted(refs):
            errors.append(f"Path `{path_id}` stage references do not match sequence and optional topics.")
        for topic_id in refs:
            if topic_id in reserved:
                errors.append(f"Path `{path_id}` references reserved ID `{topic_id}`.")
            if topic_id in references:
                errors.append(f"Path `{path_id}` references documentation-only ID `{topic_id}`.")
            if topic_id not in leaves:
                if topic_id in subtopics:
                    errors.append(
                        f"Path `{path_id}` references subtopic `{topic_id}`; paths must reference leaves."
                    )
                else:
                    errors.append(f"Path `{path_id}` references unavailable topic `{topic_id}`.")
        if path_id == LEGACY_PATH_ID and [str(item) for item in sequence] != hierarchy.ordered_leaf_ids(text):
            errors.append("Legacy Master Index Path must reproduce Master Index file order.")
        errors.extend(_required_order_errors(path_id, [str(item) for item in sequence], text))
    if LEGACY_PATH_ID not in seen_ids:
        errors.append("Legacy Master Index Path is missing.")
    if RECOMMENDED_PATH_ID not in seen_ids:
        errors.append("Systems Engineering Path is missing.")
    if "go-engineering" not in seen_ids:
        errors.append("Go Engineering Path is missing.")
    if "ai-engineering" not in seen_ids:
        errors.append("AI Engineering Path is missing.")
    if "php-engineering" not in seen_ids:
        errors.append("PHP Engineering specialization is missing.")
    if recommended != 1:
        errors.append("Exactly one path must be recommended for new learners.")
    if data.get("default_existing_learner_path_id") != LEGACY_PATH_ID:
        errors.append("Existing learners must default to the Legacy Master Index Path.")
    if data.get("recommended_new_learner_path_id") != RECOMMENDED_PATH_ID:
        errors.append("New learners must be recommended the Systems Engineering Path.")
    return errors


def _required_order_errors(
    path_id: str,
    sequence: list[str],
    text: str | None = None,
) -> list[str]:
    errors: list[str] = []
    position = {leaf_id: index for index, leaf_id in enumerate(sequence)}
    leaves = hierarchy.parse_master_leaves(text)
    lessons = prereq.spec_lessons()
    for leaf_id in sequence:
        for item in hierarchy.official_subtopics_for_leaf(leaf_id, text):
            entry = lessons.get(str(item["topic_id"])) or {}
            for ref in entry.get("required") or []:
                parent = str(ref)
                if parent not in leaves:
                    parts = parent.split(".")
                    while len(parts) > 1:
                        parts = parts[:-1]
                        candidate = ".".join(parts)
                        if candidate in leaves:
                            parent = candidate
                            break
                if parent in position and position[parent] > position[leaf_id]:
                    errors.append(
                        f"Path `{path_id}` places `{leaf_id}` before REQUIRED prerequisite leaf `{parent}`."
                    )
    return errors


def format_path_section() -> str:
    try:
        state = load_path_state()
        path = get_path(str(state["active_path_id"]))
    except LearningPathError as exc:
        return f"## Learning path\n\nPath state could not be read: {exc}\n"
    selection = select_next_topic()
    lines = [
        "## Learning path",
        "",
        "Generated from `CURRICULUM_PATH_STATE.json` and `scripts/curriculum_learning_paths.json`. "
        "The Master Index remains authoritative for topic identity and completion. "
        "Existing learners stay on the Legacy Master Index Path unless they explicitly switch.",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| **Active path** | `{path['path_id']}` {path['title']} |",
        f"| **Recommended path for new learners** | `{state['recommended_path_id']}` |",
        f"| **Explicitly selected** | {'yes' if state.get('selected_explicitly') else 'no'} |",
        f"| **Path selection reason** | {selection.get('reason') or '—'} |",
    ]
    if selection.get("lesson_id"):
        lines.append(
            f"| **Path-aware next lesson** | `{selection['lesson_id']}` {selection.get('lesson_title')} |"
        )
    elif selection.get("reason") == "path_complete":
        lines.append("| **Path-aware next lesson** | No eligible incomplete topic remains on this path. |")
    if selection.get("blockers"):
        lines.append(f"| **Blocked by REQUIRED** | {blocked_message(selection)} |")
    lines.append("")
    return "\n".join(lines)


def cmd_validate() -> int:
    errors = validate_catalog()
    try:
        errors.extend(validate_path_state(load_path_state()))
    except LearningPathError as exc:
        errors.append(str(exc))
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("Learning-path catalog and active-path state are valid.")
    return 0


def cmd_status() -> int:
    state = load_path_state()
    path = get_path(str(state["active_path_id"]))
    selection = select_next_topic()
    print(f"Active path: {path['path_id']} ({path['title']})")
    print(f"Recommended for new learners: {state['recommended_path_id']}")
    print(f"Explicitly selected: {state['selected_explicitly']}")
    print(f"Selection reason: {selection.get('reason')}")
    if selection.get("lesson_id"):
        print(f"Next lesson: {selection['lesson_id']} {selection.get('lesson_title')}")
    if selection.get("blockers"):
        print(blocked_message(selection))
    if selection.get("reason") == "path_complete":
        print("No eligible incomplete topic remains on this path.")
    return 0


def cmd_switch(path_id: str) -> int:
    try:
        result = switch_path(path_id)
    except LearningPathError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    for note in result["notes"]:
        print(note)
    import curriculum_retention as cr

    cr.cmd_session()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Learning-path catalog and active-path state")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="Validate the path catalog and learner path state")
    sub.add_parser("status", help="Show the active path and path-aware next lesson")
    switch_p = sub.add_parser("switch", help="Explicitly switch the active learning path")
    switch_p.add_argument("path_id")
    args = parser.parse_args()
    if args.command == "validate":
        return cmd_validate()
    if args.command == "status":
        return cmd_status()
    if args.command == "switch":
        return cmd_switch(args.path_id)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
