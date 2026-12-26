#!/usr/bin/env python3
"""Parent-aware prerequisite validation for official numbered subtopics.

REQUIRED edges block progression. RECOMMENDED and PREVIEW edges do not.
A REQUIRED parent-leaf reference means that leaf must be complete.
A REQUIRED subtopic reference means only that subtopic must be complete.
Reference-syllabus IDs stay documentation-only and are not official lessons.
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any

import curriculum_hierarchy as hierarchy

SPEC_PATH = Path(__file__).resolve().parent / "curriculum_prerequisite_spec.json"
RESERVED_HISTORICAL_IDS = (
    "1.6.3.1",
    "1.6.3.2",
    "1.6.3.3",
    "1.6.3.4",
    "1.6.3.5",
)


class PrerequisiteError(RuntimeError):
    """Raised when the approved prerequisite specification is missing or invalid."""


def spec_path() -> Path:
    return SPEC_PATH


def load_spec(path: Path | None = None) -> dict[str, Any]:
    target = path or spec_path()
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PrerequisiteError(f"Could not read prerequisite specification: {exc}") from exc
    if not isinstance(data, dict):
        raise PrerequisiteError("Prerequisite specification must be a JSON object.")
    return data


def reserved_ids(spec: dict[str, Any] | None = None) -> set[str]:
    data = spec if spec is not None else load_spec()
    values = data.get("reserved_historical_ids") or list(RESERVED_HISTORICAL_IDS)
    return {str(item) for item in values}


def reference_ids(spec: dict[str, Any] | None = None) -> set[str]:
    data = spec if spec is not None else load_spec()
    return {str(item) for item in data.get("documentation_only_reference_ids") or []}


def proposed_new_leaves(spec: dict[str, Any] | None = None) -> set[str]:
    data = spec if spec is not None else load_spec()
    return {str(item) for item in data.get("proposed_new_leaves") or []}


def spec_lessons(spec: dict[str, Any] | None = None) -> dict[str, dict[str, Any]]:
    data = spec if spec is not None else load_spec()
    lessons = data.get("lessons") or {}
    if not isinstance(lessons, dict):
        raise PrerequisiteError("Prerequisite specification lessons must be an object.")
    return {str(key): value for key, value in lessons.items() if isinstance(value, dict)}


def _ids_from(entry: dict[str, Any], field: str) -> list[str]:
    values = entry.get(field) or []
    if not isinstance(values, list):
        return []
    return [str(item) for item in values]


def official_completion_map(text: str | None = None) -> dict[str, bool]:
    completed: dict[str, bool] = {}
    for leaf_id, _name in hierarchy.parse_master_leaves(text).items():
        completed[leaf_id] = leaf_id in hierarchy.parse_master_completed_leaves(text)
    for topic_id, item in hierarchy.parse_master_subtopics(text).items():
        completed[topic_id] = bool(item["completed"])
    return completed


def _parent_of(topic_id: str) -> str | None:
    parts = topic_id.split(".")
    if len(parts) < 2:
        return None
    return ".".join(parts[:-1])


def validate_specification(
    spec: dict[str, Any] | None = None,
    text: str | None = None,
    *,
    require_master_alignment: bool = True,
) -> list[str]:
    """Return specification and graph errors. Empty means the graph is usable."""
    data = spec if spec is not None else load_spec()
    errors: list[str] = []
    lessons = spec_lessons(data)
    reserved = reserved_ids(data)
    references = reference_ids(data)
    proposed = proposed_new_leaves(data)
    leaves = hierarchy.parse_master_leaves(text)
    subtopics = hierarchy.parse_master_subtopics(text)
    catalog = set(leaves) | set(subtopics) | set(lessons)

    seen_ids: set[str] = set()
    for lesson_id, entry in lessons.items():
        if lesson_id in seen_ids:
            errors.append(f"Duplicate prerequisite lesson ID `{lesson_id}`.")
        seen_ids.add(lesson_id)
        if lesson_id in reserved:
            errors.append(f"Reserved historical ID `{lesson_id}` cannot be an official lesson.")
        if lesson_id in references:
            errors.append(
                f"Reference-syllabus ID `{lesson_id}` cannot be an official prerequisite lesson."
            )
        parent = str(entry.get("parent") or "")
        expected_parent = _parent_of(lesson_id)
        if not parent or parent != expected_parent:
            errors.append(
                f"Lesson `{lesson_id}` has invalid parent `{parent or 'missing'}`."
            )
        elif parent not in leaves and require_master_alignment:
            errors.append(f"Lesson `{lesson_id}` parent `{parent}` is not a Master Index leaf.")
        title = str(entry.get("title") or "").strip()
        if not title:
            errors.append(f"Lesson `{lesson_id}` is missing a title.")
        known_refs = set(lessons) | set(leaves) | set(subtopics)
        known_refs.update(str(item.get("parent") or "") for item in lessons.values())
        for field in ("required", "recommended", "preview"):
            refs = _ids_from(entry, field)
            if len(refs) != len(set(refs)):
                errors.append(f"Lesson `{lesson_id}` has duplicate {field} references.")
            for ref in refs:
                if ref == lesson_id:
                    errors.append(f"Lesson `{lesson_id}` has a self-dependency.")
                if ref in reserved:
                    errors.append(
                        f"Lesson `{lesson_id}` references reserved historical ID `{ref}`."
                    )
                if ref in references:
                    errors.append(
                        f"Lesson `{lesson_id}` references documentation-only ID `{ref}`."
                    )
                if ref not in known_refs and field == "required":
                    errors.append(
                        f"Lesson `{lesson_id}` has missing REQUIRED reference `{ref}`."
                    )

    if require_master_alignment:
        official_ids = set(subtopics)
        spec_ids = set(lessons)
        missing_spec = sorted(official_ids - spec_ids, key=hierarchy_sort_key)
        extra_spec = sorted(spec_ids - official_ids, key=hierarchy_sort_key)
        for topic_id in missing_spec:
            errors.append(
                f"Official Master Index subtopic `{topic_id}` is missing from the prerequisite specification."
            )
        for topic_id in extra_spec:
            errors.append(
                f"Prerequisite specification lesson `{topic_id}` is not an official Master Index subtopic."
            )
        for topic_id, item in subtopics.items():
            entry = lessons.get(topic_id)
            if not entry:
                continue
            if str(entry.get("title") or "") != str(item["title"]):
                errors.append(
                    f"Prerequisite specification title for `{topic_id}` does not match the Master Index."
                )
            if str(entry.get("parent") or "") != str(item["parent_id"]):
                errors.append(
                    f"Prerequisite specification parent for `{topic_id}` does not match the Master Index."
                )
        for reserved_id in reserved:
            if reserved_id in official_ids or reserved_id in leaves:
                errors.append(
                    f"Reserved historical ID `{reserved_id}` must not appear in the Master Index."
                )
        for reference_id in references:
            if reference_id in official_ids or reference_id in leaves:
                errors.append(
                    f"Reference-syllabus ID `{reference_id}` must remain documentation-only."
                )
        for leaf_id in proposed:
            if leaf_id in leaves:
                errors.append(
                    f"Proposed new leaf `{leaf_id}` is not authorised for Stage 1 integration."
                )

    errors.extend(detect_required_cycles(data, text, require_master_alignment=require_master_alignment))
    errors.extend(unsatisfiable_required(data, text, require_master_alignment=require_master_alignment))
    # Preserve order while dropping duplicates.
    unique: list[str] = []
    seen: set[str] = set()
    for error in errors:
        if error not in seen:
            unique.append(error)
            seen.add(error)
    return unique


def hierarchy_sort_key(topic_id: str) -> list[int]:
    return [int(part) for part in topic_id.split(".")]


def detect_required_cycles(
    spec: dict[str, Any] | None = None,
    text: str | None = None,
    *,
    require_master_alignment: bool = True,
) -> list[str]:
    data = spec if spec is not None else load_spec()
    lessons = spec_lessons(data)
    leaves = hierarchy.parse_master_leaves(text) if require_master_alignment else {}
    subtopics = hierarchy.parse_master_subtopics(text) if require_master_alignment else {}
    graph: dict[str, set[str]] = defaultdict(set)

    children: dict[str, list[str]] = defaultdict(list)
    if require_master_alignment:
        for topic_id, item in subtopics.items():
            children[str(item["parent_id"])].append(topic_id)
        completed_leaves = set(hierarchy.parse_master_completed_leaves(text))
    else:
        for lesson_id, entry in lessons.items():
            children[str(entry.get("parent") or "")].append(lesson_id)
        completed_leaves = set()

    for leaf_id, kids in children.items():
        if leaf_id in completed_leaves:
            continue
        for kid in kids:
            graph[leaf_id].add(kid)

    known = set(lessons) | set(leaves) | set(subtopics)
    for lesson_id, entry in lessons.items():
        for ref in _ids_from(entry, "required"):
            graph[lesson_id].add(ref)
            known.add(ref)

    cycles: list[str] = []
    visiting: set[str] = set()
    visited: set[str] = set()

    def dfs(node: str, stack: list[str]) -> None:
        visiting.add(node)
        stack.append(node)
        for nxt in graph.get(node, ()):
            if nxt in visiting:
                path = stack[stack.index(nxt) :] + [nxt]
                cycles.append("REQUIRED cycle: " + " -> ".join(f"`{item}`" for item in path))
            elif nxt not in visited:
                dfs(nxt, stack)
        stack.pop()
        visiting.remove(node)
        visited.add(node)

    for node in list(graph):
        if node not in visited:
            dfs(node, [])
    return cycles


def unsatisfiable_required(
    spec: dict[str, Any] | None = None,
    text: str | None = None,
    *,
    require_master_alignment: bool = True,
) -> list[str]:
    data = spec if spec is not None else load_spec()
    lessons = spec_lessons(data)
    reserved = reserved_ids(data)
    errors: list[str] = []
    completion = official_completion_map(text) if require_master_alignment else {}
    leaves = set(hierarchy.parse_master_leaves(text)) if require_master_alignment else set()
    for lesson_id, entry in lessons.items():
        for ref in _ids_from(entry, "required"):
            if ref in reserved:
                errors.append(
                    f"Lesson `{lesson_id}` has unsatisfiable REQUIRED reserved ID `{ref}`."
                )
            if require_master_alignment and ref not in completion and ref not in leaves and ref not in lessons:
                errors.append(
                    f"Lesson `{lesson_id}` has unsatisfiable REQUIRED reference `{ref}`."
                )
    return errors


def unmet_required(
    lesson_id: str,
    spec: dict[str, Any] | None = None,
    text: str | None = None,
) -> list[str]:
    data = spec if spec is not None else load_spec()
    lessons = spec_lessons(data)
    entry = lessons.get(lesson_id)
    if not entry:
        return []
    completion = official_completion_map(text)
    unmet: list[str] = []
    for ref in _ids_from(entry, "required"):
        if not completion.get(ref, False):
            unmet.append(ref)
    return unmet


def required_satisfied(
    lesson_id: str,
    spec: dict[str, Any] | None = None,
    text: str | None = None,
) -> bool:
    return not unmet_required(lesson_id, spec, text)


def validate_live(text: str | None = None) -> list[str]:
    return validate_specification(load_spec(), text, require_master_alignment=True)
