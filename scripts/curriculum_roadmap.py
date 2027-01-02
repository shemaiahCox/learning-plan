#!/usr/bin/env python3
"""Roadmap state discovery, curriculum mappings, and recommendations.

The roadmap Markdown remains authoritative for phase, Build, and Evidence
completion. Master Index leaves remain authoritative for curriculum identity
and completion. This module is read-only except for optional CLI display.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any

import curriculum_hierarchy as hierarchy
import curriculum_learning_paths as paths
import curriculum_prerequisites as prereq
import curriculum_retention as cr

SCRIPTS = Path(__file__).resolve().parent
MAPPING_PATH = SCRIPTS / "curriculum_roadmap_mapping.json"
ROADMAP_NAME = "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md"
STATE_NAME = "CURRICULUM_ROADMAP_STATE.json"
ALLOWED_STATE_KEYS = frozenset(
    {
        "selected_phase",
        "selected_activity_id",
        "selected_activity_title",
        "selected_at",
    }
)
CATEGORY_KEYS = ("learn_now", "learn_alongside", "learn_later")
CATEGORY_LABELS = {
    "learn_now": "Learn Now",
    "learn_alongside": "Learn Alongside",
    "learn_later": "Learn Later",
}
CATEGORY_CAPS = {"learn_now": 3, "learn_alongside": 3, "learn_later": 3}
PHASE_HEADING_RE = re.compile(r"^### Phase (?P<number>\d+): (?P<title>.+)$")
SECTION_RE = re.compile(r"^#### (?P<title>.+)$")
ITEM_RE = re.compile(r"^- \[(?P<mark>[ xX])\]\s+(?P<title>.+)$")
PROGRESS_RE = re.compile(
    r"^- \[(?P<mark>[ xX])\] \[Phase (?P<number>\d+) — (?P<title>.+)\]"
)
ACTIVE_PHASE_RE = re.compile(
    r"\*\*Active phase\*\*\s*\|\s*\[Phase (?P<number>\d+)"
)
MASTER_LINK = "Curriculum-Master-Index.md"


class RoadmapError(RuntimeError):
    """Raised when roadmap sources are missing or invalid."""


def repo_root() -> Path:
    return cr.REPO_ROOT


def roadmap_path() -> Path:
    return repo_root() / ROADMAP_NAME


def state_path() -> Path:
    return repo_root() / STATE_NAME


def mapping_path() -> Path:
    return MAPPING_PATH


def default_roadmap_state() -> dict[str, Any]:
    return {
        "selected_phase": None,
        "selected_activity_id": None,
        "selected_activity_title": None,
        "selected_at": None,
    }


def _plain(text: str) -> str:
    cleaned = re.sub(r"[*`]", "", text)
    cleaned = re.sub(r"\s+", " ", cleaned).strip().lower()
    return cleaned


def _strip_md(text: str) -> str:
    return re.sub(r"[*`]", "", text).strip()


def load_mapping(path: Path | None = None) -> dict[str, Any]:
    target = path or mapping_path()
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RoadmapError(f"Could not read roadmap mapping: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("phases"), list):
        raise RoadmapError("Roadmap mapping must contain a phases list.")
    return data


def load_roadmap_state() -> dict[str, Any]:
    target = state_path()
    if not target.is_file():
        return default_roadmap_state()
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RoadmapError(f"Could not read {STATE_NAME}: {exc}") from exc
    errors = validate_roadmap_state(data)
    if errors:
        raise RoadmapError("; ".join(errors))
    return data


def validate_roadmap_state(data: Any) -> list[str]:
    if not isinstance(data, dict):
        return [f"{STATE_NAME} must be a JSON object."]
    errors: list[str] = []
    extra = sorted(key for key in data if key not in ALLOWED_STATE_KEYS)
    missing = [key for key in ALLOWED_STATE_KEYS if key not in data]
    if extra:
        errors.append(f"{STATE_NAME} has unsupported fields: " + ", ".join(extra) + ".")
    if missing:
        errors.append(f"{STATE_NAME} is missing: " + ", ".join(missing) + ".")
        return errors
    phase = data.get("selected_phase")
    if phase is not None and (not isinstance(phase, int) or phase < 1):
        errors.append("selected_phase must be null or a positive integer.")
    for key in ("selected_activity_id", "selected_activity_title", "selected_at"):
        value = data.get(key)
        if value is not None and not isinstance(value, str):
            errors.append(f"{key} must be null or a string.")
    return errors


def _activity_id(phase: int, kind: str, index: int) -> str:
    return f"p{phase}-{kind}-{index}"


def parse_roadmap(text: str | None = None) -> dict[str, Any]:
    raw = text if text is not None else roadmap_path().read_text(encoding="utf-8")
    lines = raw.splitlines()
    active_phase = None
    match = ACTIVE_PHASE_RE.search(raw)
    if match:
        active_phase = int(match.group("number"))

    progress: list[dict[str, Any]] = []
    in_progress = False
    for line in lines:
        if line.startswith("## Progress"):
            in_progress = True
            continue
        if in_progress and line.startswith("## "):
            break
        if in_progress:
            item = PROGRESS_RE.match(line)
            if item:
                progress.append(
                    {
                        "phase": int(item.group("number")),
                        "title": item.group("title").strip(),
                        "completed": item.group("mark").lower() == "x",
                    }
                )

    phases: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    section: str | None = None
    counters = {"build": 0, "evidence": 0}

    def close_phase() -> None:
        nonlocal current
        if current is not None:
            phases.append(current)
            current = None

    for line in lines:
        heading = PHASE_HEADING_RE.match(line)
        if heading:
            close_phase()
            number = int(heading.group("number"))
            current = {
                "phase": number,
                "title": heading.group("title").strip(),
                "outcome": "",
                "build": [],
                "evidence": [],
                "phase_complete": False,
                "has_supporting_curriculum": False,
            }
            section = None
            counters = {"build": 0, "evidence": 0}
            continue
        if current is None:
            continue
        section_match = SECTION_RE.match(line)
        if section_match:
            section = section_match.group("title").strip()
            if section == "Supporting Curriculum":
                current["has_supporting_curriculum"] = True
            continue
        if section == "Outcome" and line.strip() and not line.startswith("#"):
            if current["outcome"]:
                current["outcome"] += " " + line.strip()
            else:
                current["outcome"] = line.strip()
            continue
        item = ITEM_RE.match(line)
        if not item or section is None:
            continue
        title = item.group("title").strip()
        completed = item.group("mark").lower() == "x"
        optional = _plain(title).startswith("optional:") or "not required for phase completion" in _plain(title)
        if section == "Build":
            counters["build"] += 1
            current["build"].append(
                {
                    "activity_id": _activity_id(current["phase"], "build", counters["build"]),
                    "kind": "build",
                    "title": title,
                    "plain_title": _strip_md(title),
                    "completed": completed,
                    "optional": optional,
                }
            )
        elif section == "Evidence":
            counters["evidence"] += 1
            current["evidence"].append(
                {
                    "activity_id": _activity_id(current["phase"], "evidence", counters["evidence"]),
                    "kind": "evidence",
                    "title": title,
                    "plain_title": _strip_md(title),
                    "completed": completed,
                    "optional": optional,
                }
            )
        elif section == "Phase complete":
            current["phase_complete"] = completed
    close_phase()

    if not phases:
        raise RoadmapError("Roadmap contains no phases.")

    progress_by_phase = {item["phase"]: item["completed"] for item in progress}
    for phase in phases:
        if phase["phase"] in progress_by_phase:
            phase["progress_complete"] = progress_by_phase[phase["phase"]]
        else:
            phase["progress_complete"] = phase["phase_complete"]

    first_incomplete = next(
        (item["phase"] for item in progress if not item["completed"]),
        phases[-1]["phase"] if phases else None,
    )
    current_phase = active_phase or first_incomplete
    return {
        "active_phase": active_phase,
        "first_incomplete_phase": first_incomplete,
        "current_phase": current_phase,
        "progress": progress,
        "phases": phases,
        "sequential_rule": (
            "Finish a phase's Build and Evidence before opening the next phase. "
            "Curriculum completion does not tick roadmap items."
        ),
    }


def phase_by_number(roadmap: dict[str, Any], number: int) -> dict[str, Any] | None:
    for phase in roadmap["phases"]:
        if phase["phase"] == number:
            return phase
    return None


def outstanding_items(phase: dict[str, Any], kind: str) -> list[dict[str, Any]]:
    return [
        item
        for item in phase.get(kind) or []
        if not item["completed"] and not item.get("optional")
    ]


def next_outstanding_activity(phase: dict[str, Any]) -> dict[str, Any] | None:
    build = outstanding_items(phase, "build")
    if build:
        return build[0]
    evidence = outstanding_items(phase, "evidence")
    if evidence:
        return evidence[0]
    if not phase.get("phase_complete"):
        return {
            "activity_id": f"p{phase['phase']}-complete",
            "kind": "phase_complete",
            "title": f"Phase {phase['phase']} complete",
            "plain_title": f"Phase {phase['phase']} complete",
            "completed": False,
            "optional": False,
        }
    return None


def selected_activity(
    roadmap: dict[str, Any], state: dict[str, Any] | None = None
) -> dict[str, Any] | None:
    record = state if state is not None else load_roadmap_state()
    activity_id = record.get("selected_activity_id")
    if not activity_id:
        return None
    for phase in roadmap["phases"]:
        for item in list(phase["build"]) + list(phase["evidence"]):
            if item["activity_id"] == activity_id:
                return {**item, "phase": phase["phase"]}
    title = record.get("selected_activity_title")
    if title:
        return {
            "activity_id": activity_id,
            "kind": "selected",
            "title": title,
            "plain_title": _strip_md(str(title)),
            "completed": False,
            "optional": False,
            "phase": record.get("selected_phase"),
            "unverified": True,
        }
    return None


def mapping_for_phase(phase: int, mapping: dict[str, Any] | None = None) -> dict[str, Any] | None:
    data = mapping if mapping is not None else load_mapping()
    for item in data["phases"]:
        if int(item.get("phase") or 0) == phase:
            return item
    return None


def _leaf_titles(master_text: str | None = None) -> dict[str, str]:
    text = master_text if master_text is not None else cr.MASTER.read_text(encoding="utf-8")
    return hierarchy.parse_master_leaves(text)


def _completed_leaves(master_text: str | None = None) -> set[str]:
    text = master_text if master_text is not None else cr.MASTER.read_text(encoding="utf-8")
    return set(hierarchy.parse_master_completed_leaves(text))


def _first_lesson_id(leaf_id: str, master_text: str | None = None) -> str:
    nxt = hierarchy.next_incomplete_subtopic(leaf_id, master_text)
    if nxt:
        return str(nxt["topic_id"])
    return leaf_id


def _prereq_status(leaf_id: str, master_text: str | None = None) -> dict[str, Any]:
    lesson_id = _first_lesson_id(leaf_id, master_text)
    unmet = prereq.unmet_required(lesson_id, text=master_text)
    return {
        "lesson_id": lesson_id,
        "satisfied": not unmet,
        "unmet_required": unmet,
    }


def _due_completed_ids(states: dict[str, cr.TopicState] | None, today: date | None) -> set[str]:
    if not states or today is None:
        return set()
    due, _overdue, _reinforcement, _not_assessed = cr.partition_revision_buckets(states, today)
    return {item.topic_id for item in due}


def _on_active_path(topic_id: str) -> bool:
    try:
        return topic_id in paths.path_topic_ids()
    except Exception:
        return True


def _matches_activity(mapped_activity: str, activity: dict[str, Any] | None) -> bool:
    if not activity:
        return False
    left = _plain(mapped_activity)
    right = _plain(str(activity.get("plain_title") or activity.get("title") or ""))
    if not left or not right:
        return False
    return left in right or right in left


def recommend_for_phase(
    phase_number: int,
    *,
    roadmap: dict[str, Any] | None = None,
    mapping: dict[str, Any] | None = None,
    master_text: str | None = None,
    states: dict[str, cr.TopicState] | None = None,
    today: date | None = None,
    activity: dict[str, Any] | None = None,
) -> dict[str, Any]:
    parsed = roadmap if roadmap is not None else parse_roadmap()
    phase = phase_by_number(parsed, phase_number)
    if phase is None:
        raise RoadmapError(f"Roadmap phase {phase_number} is not defined.")
    mapped = mapping_for_phase(phase_number, mapping)
    if mapped is None:
        raise RoadmapError(f"No curriculum mapping exists for roadmap phase {phase_number}.")
    target = activity or next_outstanding_activity(phase)
    titles = _leaf_titles(master_text)
    completed = _completed_leaves(master_text)
    due_ids = _due_completed_ids(states, today)
    categories: dict[str, list[dict[str, Any]]] = {key: [] for key in CATEGORY_KEYS}

    def annotate(entry: dict[str, Any], category: str) -> dict[str, Any] | None:
        topic_id = str(entry.get("topic_id") or "")
        if topic_id not in titles:
            return None
        prereqs = _prereq_status(topic_id, master_text)
        is_complete = topic_id in completed
        due = is_complete and topic_id in due_ids
        return {
            "topic_id": topic_id,
            "title": titles[topic_id],
            "category": category,
            "purpose": str(entry.get("purpose") or ""),
            "build_activity": str(entry.get("build_activity") or ""),
            "supports_current_activity": _matches_activity(str(entry.get("build_activity") or ""), target),
            "completed": is_complete,
            "prerequisites_satisfied": prereqs["satisfied"] if not is_complete else True,
            "unmet_required": prereqs["unmet_required"] if not is_complete else [],
            "next_lesson_id": prereqs["lesson_id"],
            "recommendation_kind": "retention_review" if due else ("completed" if is_complete else "new_lesson"),
            "on_active_path": _on_active_path(topic_id),
        }

    retention_reviews: list[dict[str, Any]] = []
    seen: set[str] = set()
    for category in CATEGORY_KEYS:
        preferred: list[dict[str, Any]] = []
        fallback: list[dict[str, Any]] = []
        for entry in mapped.get(category) or []:
            item = annotate(entry, category)
            if item is None or item["topic_id"] in seen:
                continue
            if item["recommendation_kind"] == "retention_review":
                retention_reviews.append(item)
                seen.add(item["topic_id"])
                continue
            if item["completed"]:
                continue
            if item["supports_current_activity"]:
                preferred.append(item)
            else:
                fallback.append(item)
        chosen = (preferred + fallback)[: CATEGORY_CAPS[category]]
        for item in chosen:
            seen.add(item["topic_id"])
        categories[category] = chosen

    return {
        "phase": phase_number,
        "phase_title": phase["title"],
        "next_outstanding_activity": target,
        "learn_now": categories["learn_now"],
        "learn_alongside": categories["learn_alongside"],
        "learn_later": categories["learn_later"],
        "retention_reviews": retention_reviews,
    }


def validate_mapping(
    mapping: dict[str, Any] | None = None,
    *,
    roadmap: dict[str, Any] | None = None,
    master_text: str | None = None,
) -> list[str]:
    errors: list[str] = []
    try:
        data = mapping if mapping is not None else load_mapping()
    except RoadmapError as exc:
        return [str(exc)]
    try:
        parsed = roadmap if roadmap is not None else parse_roadmap()
    except (OSError, RoadmapError) as exc:
        return [f"Could not parse roadmap: {exc}"]
    titles = _leaf_titles(master_text)
    roadmap_phases = {phase["phase"]: phase for phase in parsed["phases"]}
    mapped_phases = []
    for item in data.get("phases") or []:
        try:
            number = int(item.get("phase"))
        except (TypeError, ValueError):
            errors.append("Mapping phase number is missing or invalid.")
            continue
        mapped_phases.append(number)
        if number not in roadmap_phases:
            errors.append(f"Mapping phase {number} is not present in the roadmap.")
            continue
        build_titles = {_plain(entry["plain_title"]) for entry in roadmap_phases[number]["build"]}
        seen: set[str] = set()
        for category in CATEGORY_KEYS:
            entries = item.get(category) or []
            if not isinstance(entries, list):
                errors.append(f"Phase {number} {category} must be a list.")
                continue
            if not 1 <= len(entries) <= 6:
                errors.append(
                    f"Phase {number} {CATEGORY_LABELS[category]} should list 1-6 supporting lessons."
                )
            for entry in entries:
                topic_id = str(entry.get("topic_id") or "")
                if topic_id not in titles:
                    errors.append(
                        f"Phase {number} maps unknown Master Index leaf `{topic_id}`."
                    )
                if topic_id in seen:
                    errors.append(f"Phase {number} repeats curriculum leaf `{topic_id}`.")
                seen.add(topic_id)
                activity = str(entry.get("build_activity") or "")
                if activity and _plain(activity) not in build_titles and not any(
                    _plain(activity) in title or title in _plain(activity) for title in build_titles
                ):
                    errors.append(
                        f"Phase {number} maps `{topic_id}` to unknown Build activity `{activity}`."
                    )
                if not str(entry.get("purpose") or "").strip():
                    errors.append(f"Phase {number} `{topic_id}` is missing a learning purpose.")
    missing = sorted(set(roadmap_phases) - set(mapped_phases))
    extra = sorted(set(mapped_phases) - set(roadmap_phases))
    for number in missing:
        errors.append(f"Roadmap phase {number} has no curriculum mapping.")
    for number in extra:
        errors.append(f"Mapping includes unknown roadmap phase {number}.")
    return errors


def validate_supporting_sections(roadmap_text: str | None = None) -> list[str]:
    raw = roadmap_text if roadmap_text is not None else roadmap_path().read_text(encoding="utf-8")
    parsed = parse_roadmap(raw)
    errors: list[str] = []
    titles = _leaf_titles()
    for phase in parsed["phases"]:
        if not phase["has_supporting_curriculum"]:
            errors.append(f"Phase {phase['phase']} is missing a Supporting Curriculum section.")
            continue
        block = _supporting_block(raw, phase["phase"])
        if "Learn Now" not in block or "Learn Alongside" not in block or "Learn Later" not in block:
            errors.append(
                f"Phase {phase['phase']} Supporting Curriculum must include Learn Now, Learn Alongside, and Learn Later."
            )
        if re.search(r"^- \[[ xX]\]", block, re.MULTILINE):
            errors.append(
                f"Phase {phase['phase']} Supporting Curriculum must not add curriculum completion checkboxes."
            )
        ids = re.findall(r"`(\d+(?:\.\d+)*)`", block)
        if not ids:
            errors.append(f"Phase {phase['phase']} Supporting Curriculum has no Master Index IDs.")
        for topic_id in ids:
            if topic_id not in titles:
                errors.append(
                    f"Phase {phase['phase']} Supporting Curriculum references unknown leaf `{topic_id}`."
                )
        mapped = mapping_for_phase(phase["phase"])
        if mapped:
            expected = [
                str(entry["topic_id"])
                for key in CATEGORY_KEYS
                for entry in mapped.get(key) or []
            ]
            if ids[: len(expected)] != expected and set(expected) - set(ids):
                missing = [topic_id for topic_id in expected if topic_id not in ids]
                if missing:
                    errors.append(
                        f"Phase {phase['phase']} Supporting Curriculum is missing mapped IDs: "
                        + ", ".join(f"`{topic_id}`" for topic_id in missing)
                        + "."
                    )
    # Outcome must precede Supporting Curriculum, which must precede Learn.
    for phase in parsed["phases"]:
        pattern = (
            rf"### Phase {phase['phase']}:.*?"
            r"#### Outcome.*?#### Supporting Curriculum.*?#### Learn"
        )
        if not re.search(pattern, raw, re.DOTALL):
            errors.append(
                f"Phase {phase['phase']} must place Supporting Curriculum after Outcome and before Learn."
            )
    return errors


def _supporting_block(text: str, phase_number: int) -> str:
    match = re.search(
        rf"### Phase {phase_number}:.*?#### Supporting Curriculum\n(?P<body>.*?)(?:\n#### |\n### |\Z)",
        text,
        re.DOTALL,
    )
    return match.group("body") if match else ""


def format_static_section(phase_number: int, mapping: dict[str, Any] | None = None) -> str:
    mapped = mapping_for_phase(phase_number, mapping)
    if mapped is None:
        raise RoadmapError(f"No curriculum mapping exists for roadmap phase {phase_number}.")
    titles = _leaf_titles()
    lines = [
        "#### Supporting Curriculum",
        "",
        "These Master Index lessons support this phase. They are recommendations, not roadmap checkboxes. Curriculum completion stays in the Master Index. Copilot personalises the same mapping from the pasted session context.",
        "",
    ]
    for category in CATEGORY_KEYS:
        lines.append(f"**{CATEGORY_LABELS[category]}**")
        lines.append("")
        for entry in mapped.get(category) or []:
            topic_id = str(entry["topic_id"])
            title = titles.get(topic_id, topic_id)
            purpose = str(entry.get("purpose") or "").strip()
            lines.append(
                f"- [`{topic_id}` {title}]({MASTER_LINK}) — {purpose}"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _item_line(item: dict[str, Any] | None, empty: str) -> str:
    if not item:
        return empty
    return f"`{item['activity_id']}` {item['plain_title']}"


def format_recommendation_item(item: dict[str, Any]) -> str:
    status = "completed" if item["completed"] else "incomplete"
    prereq = (
        "prerequisites satisfied"
        if item["prerequisites_satisfied"]
        else "blocked by REQUIRED " + ", ".join(f"`{ref}`" for ref in item["unmet_required"])
    )
    kind = {
        "new_lesson": "new lesson",
        "retention_review": "retention review",
        "completed": "already completed",
    }[item["recommendation_kind"]]
    path_note = "" if item["on_active_path"] else "; outside the active curriculum path"
    return (
        f"- `{item['topic_id']}` {item['title']} — {item['purpose']} "
        f"Supports: {item['build_activity']}. Status: {status}; {prereq}; {kind}{path_note}."
    )


def format_recommendations(recs: dict[str, Any]) -> str:
    lines = [
        f"Recommendations for Phase {recs['phase']} — {recs['phase_title']}:",
        "",
    ]
    activity = recs.get("next_outstanding_activity")
    if activity:
        lines.append(f"Next outstanding activity: {_item_line(activity, 'None')}")
        lines.append("")
    for category in CATEGORY_KEYS:
        lines.append(f"**{CATEGORY_LABELS[category]}**")
        lines.append("")
        items = recs.get(category) or []
        if not items:
            lines.append("- None in this snapshot.")
        else:
            lines.extend(format_recommendation_item(item) for item in items)
        lines.append("")
    lines.append("**Retention reviews due**")
    lines.append("")
    reviews = recs.get("retention_reviews") or []
    if not reviews:
        lines.append("- None of the mapped completed topics are due in this snapshot.")
    else:
        lines.extend(format_recommendation_item(item) for item in reviews)
    return "\n".join(lines).rstrip() + "\n"


def snapshot(
    *,
    master_text: str | None = None,
    states: dict[str, cr.TopicState] | None = None,
    today: date | None = None,
) -> dict[str, Any]:
    parsed = parse_roadmap()
    state = load_roadmap_state()
    current = parsed["current_phase"]
    phase = phase_by_number(parsed, current) if current else None
    selected = selected_activity(parsed, state)
    nxt = next_outstanding_activity(phase) if phase else None
    recs = (
        recommend_for_phase(
            current,
            roadmap=parsed,
            master_text=master_text,
            states=states,
            today=today,
            activity=selected or nxt,
        )
        if current
        else None
    )
    earlier_incomplete = []
    if current:
        earlier_incomplete = [
            item["phase"]
            for item in parsed["progress"]
            if item["phase"] < current and not item["completed"]
        ]
    return {
        "roadmap": parsed,
        "state": state,
        "current_phase": current,
        "current_phase_record": phase,
        "selected_activity": selected,
        "next_outstanding_activity": nxt,
        "outstanding_build": outstanding_items(phase, "build") if phase else [],
        "outstanding_evidence": outstanding_items(phase, "evidence") if phase else [],
        "recommendations": recs,
        "earlier_incomplete_phases": earlier_incomplete,
    }


def format_session_section(
    *,
    master_text: str | None = None,
    states: dict[str, cr.TopicState] | None = None,
    today: date | None = None,
) -> str:
    try:
        data = snapshot(master_text=master_text, states=states, today=today)
    except (OSError, RoadmapError) as exc:
        return (
            "## Roadmap learning state\n\n"
            f"Roadmap context is missing or unreadable: {exc}. "
            "If Shemaiah asks to start or continue the roadmap, say the pasted context "
            "does not contain usable roadmap state. Do not invent phase progress.\n"
        )

    parsed = data["roadmap"]
    phase = data["current_phase_record"]
    selected = data["selected_activity"]
    nxt = data["next_outstanding_activity"]
    recs = data["recommendations"]
    lines = [
        "## Roadmap learning state",
        "",
        "Derived from `AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md`, "
        "`scripts/curriculum_roadmap_mapping.json`, and `CURRICULUM_ROADMAP_STATE.json`. "
        "This is a snapshot. Roadmap checkboxes stay independent of curriculum completion. "
        "No roadmap activity is treated as in progress unless this section names an explicitly selected activity.",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| **Current roadmap phase** | Phase {data['current_phase']} — {phase['title'] if phase else 'not determined'} |",
        f"| **Active phase recorded on the roadmap** | {parsed['active_phase'] if parsed['active_phase'] else 'not determined'} |",
        f"| **First incomplete progress phase** | {parsed['first_incomplete_phase'] if parsed['first_incomplete_phase'] else 'not determined'} |",
        f"| **Explicitly selected activity** | {_item_line(selected, 'None recorded')} |",
        f"| **Next outstanding activity** | {_item_line(nxt, 'None outstanding')} |",
        f"| **Phase complete checkbox** | {'complete' if phase and phase['phase_complete'] else 'not complete'} |",
        f"| **Curriculum position preserved** | yes — roadmap commands do not change the curriculum lesson |",
        "",
        "### Phase completion",
        "",
        "| Phase | Title | Progress |",
        "| --- | --- | --- |",
    ]
    for item in parsed["progress"]:
        lines.append(
            f"| {item['phase']} | {item['title']} | {'complete' if item['completed'] else 'incomplete'} |"
        )
    lines.extend(["", "### Outstanding Build activities", ""])
    if data["outstanding_build"]:
        for item in data["outstanding_build"]:
            lines.append(f"- `{item['activity_id']}` {item['plain_title']}")
    else:
        lines.append("- None outstanding.")
    lines.extend(["", "### Outstanding Evidence requirements", ""])
    if data["outstanding_evidence"]:
        for item in data["outstanding_evidence"]:
            lines.append(f"- `{item['activity_id']}` {item['plain_title']}")
    else:
        lines.append("- None outstanding.")
    if data["earlier_incomplete_phases"]:
        lines.extend(
            [
                "",
                "Earlier incomplete phases: "
                + ", ".join(str(number) for number in data["earlier_incomplete_phases"])
                + ". Explain the sequential progression rule. Do not mark those phases complete.",
            ]
        )
    lines.extend(["", "### Dynamic curriculum recommendations", ""])
    if recs:
        lines.append(format_recommendations(recs).rstrip())
    else:
        lines.append("No current roadmap phase is available for recommendations.")
    lines.extend(
        [
            "",
            "If this Roadmap learning state section is missing, say the pasted context is incomplete. "
            "If **Generated at** is missing or Shemaiah says the paste is old, say the snapshot may be stale "
            "and ask for a freshly generated `COPILOT_SESSION_CONTEXT.md`. Do not invent roadmap or curriculum state.",
            "",
        ]
    )
    return "\n".join(lines)


def format_mode_instructions() -> str:
    return """### Learning modes

Curriculum Learning Mode and Roadmap Learning Mode share this pasted snapshot. Follow the learner's explicit command. Do not switch the active curriculum learning path. Do not change the curriculum lesson position during a roadmap session. Do not tick roadmap items or curriculum topics unless verified evidence is later imported through the existing repository workflow.

Curriculum Mode:

- `Continue my curriculum`: resume the verified current curriculum lesson.

Roadmap Mode:

- `Start roadmap`: open the current incomplete roadmap phase. If an activity is explicitly selected, resume that activity. Otherwise start from the next outstanding activity. Do not invent an in-progress activity.
- `Start roadmap phase N`: open the requested phase. If earlier phases are incomplete, explain the sequential progression rule. Do not mark earlier phases complete and do not silently bypass them.
- `Continue roadmap`: resume the explicitly selected activity if one is recorded; otherwise resume the next outstanding activity of the current phase.
- `Roadmap recommendations`: show supporting curriculum for the current roadmap phase.

Roadmap teaching:

1. Briefly introduce the current phase.
2. Identify the next practical activity.
3. Recommend supporting curriculum.
4. Explain the immediate engineering objective.
5. Ask the learner to attempt a practical step.
6. Wait for the learner's response.
7. Review their implementation or reasoning.
8. Correct misconceptions.
9. Continue incrementally.
10. Produce a checkpoint when appropriate.

Do not dump every phase activity at once. Do not reveal exercise solutions before the learner attempts them. Incomplete curriculum lessons do not block roadmap activities. If a recommended curriculum lesson is blocked by a REQUIRED prerequisite, explain the missing prerequisite and do not bypass it. Keep due retention reviews separate from new lesson recommendations.

Option B v2 checkpoints still use only the existing importer fields. Do not emit roadmap-specific JSON keys. Roadmap Build and Evidence ticks stay in the roadmap Markdown after verified evidence is recorded in the repository. A curriculum checkpoint must not tick roadmap items, and a roadmap discussion must not tick curriculum leaves.
"""


def validate_live() -> list[str]:
    errors = validate_mapping()
    try:
        errors.extend(validate_roadmap_state(load_roadmap_state()))
    except RoadmapError as exc:
        errors.append(str(exc))
    try:
        errors.extend(validate_supporting_sections())
    except (OSError, RoadmapError) as exc:
        errors.append(str(exc))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect roadmap learning state and mappings.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="Validate mappings, state, and Supporting Curriculum sections.")
    sub.add_parser("state", help="Print the current roadmap snapshot.")
    rec = sub.add_parser("recommend", help="Print dynamic recommendations.")
    rec.add_argument("--phase", type=int, default=None)
    supporting = sub.add_parser("supporting", help="Print static Supporting Curriculum markdown.")
    supporting.add_argument("--phase", type=int, default=None)
    args = parser.parse_args(argv)

    if args.command == "validate":
        errors = validate_live()
        if errors:
            for item in errors:
                print(item, file=sys.stderr)
            return 1
        print("Roadmap mappings, state, and Supporting Curriculum sections are valid.")
        return 0
    if args.command == "state":
        print(format_session_section())
        return 0
    if args.command == "recommend":
        parsed = parse_roadmap()
        phase = args.phase or parsed["current_phase"]
        print(format_recommendations(recommend_for_phase(phase, roadmap=parsed)))
        return 0
    parsed = parse_roadmap()
    numbers = [args.phase] if args.phase else [phase["phase"] for phase in parsed["phases"]]
    for number in numbers:
        print(format_static_section(number))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
