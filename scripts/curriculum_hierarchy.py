#!/usr/bin/env python3
"""Official Master Index hierarchy: leaves, numbered subtopics, and next lesson.

Curriculum-Master-Index.md is the authoritative curriculum definition.
Master Index leaves remain the completion and retention units.
Official numbered subtopics sit beneath those leaves and complete independently.
Unnumbered activities stay in CURRICULUM_ACTIVITY_HISTORY.json.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

TOPIC_ROW_RE = re.compile(
    r"^\|\s*\[(?P<mark>[ xX])\]\s*\|\s*`(?P<topic_id>[^`]+)`\s+(?P<name>[^|]+)\|"
)
TOPIC_ID_RE = re.compile(r"^\d+(?:\.\d+)*$")
PARENT_PENDING_MESSAGE = (
    "All recorded subtopics completed. Parent leaf assessment pending."
)


@dataclass(frozen=True)
class MasterRow:
    topic_id: str
    name: str
    completed: bool
    summary: str
    line: str
    is_phase_complete: bool = False

    @property
    def parent_id(self) -> str | None:
        parts = self.topic_id.split(".")
        if len(parts) < 2:
            return None
        return ".".join(parts[:-1])


def master_path() -> Path:
    import curriculum_retention as cr

    return cr.MASTER


def read_master_text(text: str | None = None) -> str:
    if text is not None:
        return text
    return master_path().read_text(encoding="utf-8")


def parse_master_rows(text: str | None = None) -> list[MasterRow]:
    raw = read_master_text(text)
    rows: list[MasterRow] = []
    for line in raw.splitlines():
        match = TOPIC_ROW_RE.match(line)
        if not match:
            continue
        topic_id = match.group("topic_id").strip()
        name = match.group("name").strip()
        if not TOPIC_ID_RE.match(topic_id) or not name:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        summary = cells[2] if len(cells) > 2 else "—"
        rows.append(
            MasterRow(
                topic_id=topic_id,
                name=name,
                completed=match.group("mark").lower() == "x",
                summary=summary or "—",
                line=line,
                is_phase_complete=name.lower() == "phase complete",
            )
        )
    return rows


def topic_rows(text: str | None = None) -> list[MasterRow]:
    return [row for row in parse_master_rows(text) if not row.is_phase_complete]


def topic_ids(text: str | None = None) -> set[str]:
    return {row.topic_id for row in topic_rows(text)}


def is_subtopic_id(topic_id: str, catalog_ids: set[str] | None = None) -> bool:
    ids = topic_ids() if catalog_ids is None else catalog_ids
    parts = topic_id.split(".")
    if len(parts) < 2:
        return False
    parent = ".".join(parts[:-1])
    return parent in ids


def parse_master_leaves(text: str | None = None) -> dict[str, str]:
    """Return Master Index leaves. Nested official subtopics are excluded."""
    ids = topic_ids(text)
    leaves: dict[str, str] = {}
    for row in topic_rows(text):
        if is_subtopic_id(row.topic_id, ids):
            continue
        leaves[row.topic_id] = row.name
    return leaves


def parse_master_completed_leaves(text: str | None = None) -> dict[str, str]:
    ids = topic_ids(text)
    completed: dict[str, str] = {}
    for row in topic_rows(text):
        if is_subtopic_id(row.topic_id, ids):
            continue
        if row.completed:
            completed[row.topic_id] = row.name
    return completed


def parse_master_subtopics(text: str | None = None) -> dict[str, dict[str, Any]]:
    ids = topic_ids(text)
    subtopics: dict[str, dict[str, Any]] = {}
    order = 0
    for row in topic_rows(text):
        if not is_subtopic_id(row.topic_id, ids):
            continue
        order += 1
        parent_id = row.parent_id or ""
        subtopics[row.topic_id] = {
            "topic_id": row.topic_id,
            "title": row.name,
            "parent_id": parent_id,
            "order": order,
            "completed": row.completed,
            "summary": row.summary,
        }
    return subtopics


def subtopics_for_leaf(leaf_id: str, text: str | None = None) -> list[dict[str, Any]]:
    items = [
        item
        for item in parse_master_subtopics(text).values()
        if item["parent_id"] == leaf_id
    ]
    items.sort(key=lambda item: [int(part) for part in str(item["topic_id"]).split(".")])
    return items


def official_titles(text: str | None = None) -> dict[str, str]:
    titles = parse_master_leaves(text)
    for topic_id, item in parse_master_subtopics(text).items():
        titles[topic_id] = str(item["title"])
    return titles


def _excluded_non_official_ids() -> set[str]:
    try:
        import curriculum_prerequisites as prereq

        spec = prereq.load_spec()
        return prereq.reserved_ids(spec) | prereq.reference_ids(spec)
    except Exception:
        return {"1.6.3.1", "1.6.3.2", "1.6.3.3", "1.6.3.4", "1.6.3.5"}


def official_subtopics_for_leaf(
    leaf_id: str,
    text: str | None = None,
) -> list[dict[str, Any]]:
    excluded = _excluded_non_official_ids()
    return [
        item
        for item in subtopics_for_leaf(leaf_id, text)
        if item["topic_id"] not in excluded
    ]


def next_incomplete_subtopic(
    leaf_id: str,
    text: str | None = None,
) -> dict[str, Any] | None:
    """Return the first incomplete official subtopic in numeric order.

    Does not skip a blocked lesson to select a later one.
    """
    for item in official_subtopics_for_leaf(leaf_id, text):
        if not item["completed"]:
            return item
    return None


def next_lesson_blockers(
    leaf_id: str,
    text: str | None = None,
) -> list[str]:
    nxt = next_incomplete_subtopic(leaf_id, text)
    if nxt is None:
        return []
    try:
        import curriculum_prerequisites as prereq

        return prereq.unmet_required(str(nxt["topic_id"]), text=text)
    except Exception:
        return []


def blocked_next_lesson_message(
    leaf_id: str,
    text: str | None = None,
) -> str | None:
    nxt = next_incomplete_subtopic(leaf_id, text)
    blockers = next_lesson_blockers(leaf_id, text)
    if nxt is None or not blockers:
        return None
    missing = ", ".join(f"`{item}`" for item in blockers)
    return (
        f"Next official lesson `{nxt['topic_id']}` {nxt['title']} is blocked. "
        f"Unmet REQUIRED prerequisites: {missing}."
    )


def all_recorded_subtopics_complete(leaf_id: str, text: str | None = None) -> bool:
    items = official_subtopics_for_leaf(leaf_id, text)
    return bool(items) and all(item["completed"] for item in items)


def parent_completion_errors(
    leaf_id: str,
    *,
    evidence: Any = None,
    text: str | None = None,
) -> list[str]:
    """Return why a parent leaf cannot be marked complete. Empty means allowed."""
    errors: list[str] = []
    items = official_subtopics_for_leaf(leaf_id, text)
    incomplete = [item for item in items if not item["completed"]]
    if incomplete:
        missing = ", ".join(f"`{item['topic_id']}`" for item in incomplete)
        errors.append(
            f"Cannot mark `{leaf_id}` complete until every required official subtopic "
            f"is complete. Incomplete: {missing}."
        )
    if items and (not isinstance(evidence, str) or not evidence.strip()):
        errors.append(
            f"Cannot mark `{leaf_id}` complete without supporting assessment evidence."
        )
    return errors


def next_lesson_from_hierarchy(
    module_id: str,
    *,
    last_lesson_status: str | None = None,
    text: str | None = None,
) -> tuple[str | None, str | None, str]:
    """Return verified next official subtopic, or null/not_determined.

    If the next incomplete official lesson is blocked by REQUIRED prerequisites,
    do not skip ahead to a later lesson.
    """
    if last_lesson_status == "in_progress":
        return None, None, "not_determined"
    nxt = next_incomplete_subtopic(module_id, text)
    if nxt is None:
        return None, None, "not_determined"
    if next_lesson_blockers(module_id, text):
        return None, None, "not_determined"
    return str(nxt["topic_id"]), str(nxt["title"]), "not_started"


def ordered_leaf_ids(text: str | None = None) -> list[str]:
    return list(parse_master_leaves(text))


def next_incomplete_leaf(leaf_id: str, text: str | None = None) -> str | None:
    """Return the next incomplete leaf after leaf_id.

    Legacy learners keep Master Index file order. Other active paths use the
    path sequence and skip officially completed leaves.
    """
    try:
        import curriculum_learning_paths as paths

        if paths.active_path_id() != paths.LEGACY_PATH_ID:
            return paths.next_incomplete_leaf_on_path(leaf_id, text)
    except Exception:
        pass
    leaves = ordered_leaf_ids(text)
    completed = parse_master_completed_leaves(text)
    if leaf_id not in leaves:
        return None
    for candidate in leaves[leaves.index(leaf_id) + 1 :]:
        if candidate not in completed:
            return candidate
    return None


def pause_is_active() -> bool:
    try:
        import curriculum_checkpoint as checkpoint

        return bool(checkpoint.load_pause_state().get("paused"))
    except Exception:
        # An unreadable pause record must not allow a completed-leaf advance.
        return True


def completed_leaf_transition(
    leaf_id: str,
    text: str | None = None,
) -> dict[str, Any]:
    """Describe the safe transition out of a completed Master Index leaf."""
    result: dict[str, Any] = {
        "ready": False,
        "next_leaf_id": None,
        "next_leaf_title": None,
        "next_lesson_id": None,
        "next_lesson_title": None,
        "blockers": [],
        "reason": None,
    }
    leaves = parse_master_leaves(text)
    completed = parse_master_completed_leaves(text)
    if leaf_id not in leaves:
        result["reason"] = "missing_current_leaf"
        return result
    if leaf_id not in completed:
        result["reason"] = "current_leaf_incomplete"
        return result
    nxt_leaf = next_incomplete_leaf(leaf_id, text)
    if nxt_leaf is None:
        result["reason"] = "missing_next_leaf"
        return result
    result["next_leaf_id"] = nxt_leaf
    result["next_leaf_title"] = leaves[nxt_leaf]
    official = official_subtopics_for_leaf(nxt_leaf, text)
    if not official:
        result["reason"] = "missing_official_subtopics"
        return result
    first = next_incomplete_subtopic(nxt_leaf, text)
    if first is None:
        result["reason"] = "missing_official_subtopics"
        return result
    result["next_lesson_id"] = str(first["topic_id"])
    result["next_lesson_title"] = str(first["title"])
    blockers = next_lesson_blockers(nxt_leaf, text)
    if blockers:
        result["blockers"] = blockers
        result["reason"] = "blocked_required"
        return result
    result["ready"] = True
    result["reason"] = "ready"
    return result


def blocked_transition_message(
    leaf_id: str,
    text: str | None = None,
) -> str | None:
    transition = completed_leaf_transition(leaf_id, text)
    if transition["reason"] != "blocked_required":
        return None
    missing = ", ".join(f"`{item}`" for item in transition["blockers"])
    return (
        f"Next official lesson `{transition['next_lesson_id']}` "
        f"{transition['next_lesson_title']} is blocked. "
        f"Unmet REQUIRED prerequisites: {missing}."
    )


def refresh_lesson_record(
    record: dict[str, Any],
    text: str | None = None,
    *,
    paused: bool | None = None,
) -> dict[str, Any]:
    """Fill next lesson from official Master Index subtopics when verified.

    When the current leaf is complete, advance to the next eligible leaf's first
    official subtopic if REQUIRED prerequisites are satisfied. Preserve the last
    completed official lesson. Do not advance during an active pause or while the
    last lesson is in progress.
    """
    updated = dict(record)
    module_id = str(updated.get("current_module_id") or "")
    if updated.get("last_lesson_status") == "in_progress":
        return updated
    active_pause = pause_is_active() if paused is None else paused
    if active_pause:
        next_id, next_title, next_status = next_lesson_from_hierarchy(
            module_id,
            last_lesson_status=str(updated.get("last_lesson_status") or ""),
            text=text,
        )
        updated["next_lesson_id"] = next_id
        updated["next_lesson_title"] = next_title
        updated["next_lesson_status"] = next_status
        return updated

    completed = parse_master_completed_leaves(text)
    if module_id in completed and updated.get("last_lesson_status") == "completed":
        transition = completed_leaf_transition(module_id, text)
        if transition["ready"]:
            leaves = parse_master_leaves(text)
            updated["current_module_id"] = transition["next_leaf_id"]
            updated["current_module_title"] = leaves[str(transition["next_leaf_id"])]
            updated["next_lesson_id"] = transition["next_lesson_id"]
            updated["next_lesson_title"] = transition["next_lesson_title"]
            updated["next_lesson_status"] = "not_started"
            return updated
        updated["next_lesson_id"] = None
        updated["next_lesson_title"] = None
        updated["next_lesson_status"] = "not_determined"
        return updated

    next_id, next_title, next_status = next_lesson_from_hierarchy(
        module_id,
        last_lesson_status=str(updated.get("last_lesson_status") or ""),
        text=text,
    )
    updated["next_lesson_id"] = next_id
    updated["next_lesson_title"] = next_title
    updated["next_lesson_status"] = next_status
    return updated


def parent_pending_message(leaf_id: str, text: str | None = None) -> str | None:
    leaves = parse_master_leaves(text)
    completed_leaves = parse_master_completed_leaves(text)
    if leaf_id not in leaves or leaf_id in completed_leaves:
        return None
    if all_recorded_subtopics_complete(leaf_id, text):
        return PARENT_PENDING_MESSAGE
    return None


def format_subtopic_section(leaf_id: str | None = None, text: str | None = None) -> str:
    leaves = parse_master_leaves(text)
    target = leaf_id
    lines = [
        "## Official numbered subtopics",
        "",
        "Generated from `Curriculum-Master-Index.md`. Subtopics complete independently. "
        "A completed subtopic does not complete the parent leaf. Unnumbered activities "
        "are listed separately and are not official subtopics.",
        "",
    ]
    leaf_ids = [target] if target else list(leaves)
    rendered = False
    for current_id in leaf_ids:
        if current_id not in leaves:
            continue
        items = official_subtopics_for_leaf(current_id, text)
        if not items:
            continue
        rendered = True
        parent_status = (
            "complete" if current_id in parse_master_completed_leaves(text) else "incomplete"
        )
        lines.append(f"### `{current_id}` {leaves[current_id]}")
        lines.append("")
        lines.append(f"Parent leaf status: {parent_status}.")
        lines.append("")
        lines.append("| Status | Subtopic | Title |")
        lines.append("| :---: | --- | --- |")
        for item in items:
            mark = "[x]" if item["completed"] else "[ ]"
            lines.append(f"| {mark} | `{item['topic_id']}` | {item['title']} |")
        pending = parent_pending_message(current_id, text)
        if pending:
            lines.append("")
            lines.append(pending)
        blocked = blocked_next_lesson_message(current_id, text)
        if blocked:
            lines.append("")
            lines.append(blocked)
        if current_id == "1.6.3":
            lines.append("")
            lines.append(
                "Reserved historical IDs `1.6.3.1`–`1.6.3.5` remain unused. "
                "They have no verified titles or completion and are not official rows."
            )
            lines.append("")
            lines.append(
                "Official numbered lessons `1.6.3.6`–`1.6.3.11` are recorded complete. "
                "Unnumbered activity evidence did not complete those numbered lessons. "
                "A completed subtopic still does not complete a later parent leaf."
            )
        lines.append("")
    if not rendered:
        lines.append("_No official numbered subtopics are recorded for this leaf._")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def apply_subtopic_completion(topic_id: str, summary: str | None = None) -> list[str]:
    """Tick one official subtopic row. Does not complete the parent leaf."""
    import curriculum_checkpoint as checkpoint

    text = master_path().read_text(encoding="utf-8")
    subtopics = parse_master_subtopics(text)
    if topic_id not in subtopics:
        raise RuntimeError(f"`{topic_id}` is not an official Master Index subtopic.")
    notes: list[str] = []
    new_lines: list[str] = []
    changed = False
    for line in text.splitlines():
        match = checkpoint.LEAF_ROW_RE.match(line)
        if match and match.group(4).strip() == topic_id:
            already = match.group(2).lower() == "x"
            current_summary = match.group(7).strip()
            new_summary = (summary or current_summary or "—").strip() or "—"
            if already and current_summary not in {"", "—"}:
                new_lines.append(line)
                notes.append(
                    f"`{topic_id}` was already complete; Master Index subtopic row left unchanged."
                )
                continue
            rebuilt = (
                f"{match.group(1)}[x]{match.group(3)}{match.group(5)}"
                f"{match.group(6)}{new_summary}{match.group(8)}"
            )
            new_lines.append(rebuilt)
            changed = True
            notes.append(
                f"Marked official subtopic `{topic_id}` complete. Parent leaf left unchanged."
            )
            continue
        new_lines.append(line)
    if not changed and not subtopics[topic_id]["completed"]:
        raise RuntimeError(f"Could not update Master Index subtopic row for `{topic_id}`.")
    updated = "\n".join(new_lines)
    if text.endswith("\n"):
        updated += "\n"
    master_path().write_text(updated, encoding="utf-8")
    return notes
