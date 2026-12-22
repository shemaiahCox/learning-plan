#!/usr/bin/env python3
"""Derive dashboard and README progress from authoritative curriculum files.

This module does not store completion, scores, or lesson position. GitHub
records remain the source of truth. LEARNING_PROGRESS.json and the README
progress block are generated snapshots.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import curriculum_checkpoint as checkpoint
import curriculum_retention as cr

def repo_root() -> Path:
    return cr.REPO_ROOT


def progress_json_path() -> Path:
    return repo_root() / "LEARNING_PROGRESS.json"


def readme_path() -> Path:
    return repo_root() / "README.md"
NOT_DETERMINED = "Not determined"
STATUS_LABELS = (
    "Not started",
    "In progress",
    "Paused",
    "Between subtopics",
    "Completed",
)
README_START = "<!-- BEGIN GENERATED LEARNING DASHBOARD -->"
README_END = "<!-- END GENERATED LEARNING DASHBOARD -->"
README_BLOCK_RE = re.compile(
    re.escape(README_START) + r".*?" + re.escape(README_END),
    re.DOTALL,
)

COPILOT_COMMANDS: tuple[tuple[str, str], ...] = (
    ("Continue", "Resume from the saved position."),
    ("Continue Module [ID]", "Continue a specific module."),
    ("Pause", "Generate a PAUSE checkpoint."),
    ("Stop", "Generate a PAUSE checkpoint and stop teaching."),
    ("Where am I?", "Display current learning position."),
    ("What's next?", "Display the next recorded action."),
    ("Review", "Start spaced-repetition questions."),
    (
        "Complete a subtopic",
        "Generate a COMPLETION checkpoint only after demonstrating understanding.",
    ),
    ("End session", "Generate an END_OF_SESSION checkpoint."),
)


class LearningProgressError(RuntimeError):
    """Raised when progress cannot be derived from authoritative files."""


def _display(value: Any) -> str:
    if value is None:
        return NOT_DETERMINED
    text = str(value).strip()
    return text if text else NOT_DETERMINED


def _id_title(topic_id: Any, title: Any) -> str:
    if not topic_id or not str(topic_id).strip():
        return NOT_DETERMINED
    if title and str(title).strip():
        return f"`{topic_id}` {str(title).strip()}"
    return f"`{topic_id}`"


def _list_or_none(items: Any) -> list[str]:
    if not isinstance(items, list):
        return []
    return [str(item).strip() for item in items if str(item).strip()]


def _parse_leaf_label(label: str) -> tuple[str | None, str | None]:
    match = re.match(r"`([^`]+)`\s*(.*)$", label.strip())
    if not match:
        return None, None
    title = match.group(2).strip() or None
    return match.group(1), title


def learning_status(
    *,
    paused: bool,
    leaf_complete: bool,
    last_lesson_id: str | None,
    last_lesson_status: str | None,
    next_lesson_id: str | None,
    next_lesson_status: str | None,
) -> str:
    if paused:
        return "Paused"
    if leaf_complete:
        return "Completed"
    if not last_lesson_id:
        return "Not started"
    if last_lesson_status == "in_progress" or next_lesson_status == "in_progress":
        return "In progress"
    if last_lesson_status == "completed" and not next_lesson_id:
        return "Between subtopics"
    if next_lesson_id:
        return "In progress"
    return "Between subtopics"


def current_subtopic(lesson: cr.LessonState) -> tuple[str | None, str | None]:
    if lesson.last_lesson_status == "in_progress":
        return lesson.last_lesson_id, lesson.last_lesson_title
    if lesson.next_lesson_id and lesson.next_lesson_title:
        return lesson.next_lesson_id, lesson.next_lesson_title
    return None, None


def last_completed_subtopic(
    lesson: cr.LessonState,
    pause: dict[str, Any],
) -> tuple[str | None, str | None]:
    recorded_id = pause.get("last_completed_lesson_id")
    recorded_title = pause.get("last_completed_lesson_title")
    if recorded_id and recorded_title:
        return str(recorded_id), str(recorded_title)
    if lesson.last_lesson_status == "completed":
        return lesson.last_lesson_id, lesson.last_lesson_title
    return None, None


def next_learning_action(lesson: cr.LessonState, pause: dict[str, Any], leaf_complete: bool) -> str:
    if pause.get("paused") and pause.get("next_teaching_action"):
        return str(pause["next_teaching_action"]).strip()
    if pause.get("next_teaching_action"):
        return str(pause["next_teaching_action"]).strip()
    if lesson.last_lesson_status == "in_progress":
        return (
            f"Continue the unfinished subtopic `{lesson.last_lesson_id}` "
            f"{lesson.last_lesson_title}."
        )
    if lesson.next_lesson_id and lesson.next_lesson_title:
        return f"Resume `{lesson.next_lesson_id}` {lesson.next_lesson_title}."
    if not leaf_complete:
        return (
            f"Stay inside `{lesson.current_module_id}` {lesson.current_module_title}. "
            "The next subtopic is not determined. Do not invent a lesson ID or title."
        )
    return "The current leaf is complete. Use the next Master Index leaf. Do not invent a subtopic ID."


def stop_point(lesson: cr.LessonState, pause: dict[str, Any]) -> str:
    if pause.get("paused") and pause.get("lesson_id") and pause.get("lesson_title"):
        action = pause.get("next_teaching_action")
        suffix = f" Next action: {action}." if action else ""
        return (
            f"Paused at `{pause['lesson_id']}` {pause['lesson_title']} "
            f"({pause.get('lesson_status') or lesson.last_lesson_status}).{suffix}"
        )
    next_text = (
        f"`{lesson.next_lesson_id}` {lesson.next_lesson_title}"
        if lesson.next_lesson_id and lesson.next_lesson_title
        else NOT_DETERMINED
    )
    return (
        f"Stopped after `{lesson.last_lesson_id}` {lesson.last_lesson_title} "
        f"({lesson.last_lesson_status}) on {lesson.last_session_date}. "
        f"Next subtopic: {next_text}."
    )


def build_progress() -> dict[str, Any]:
    try:
        lesson = cr.load_lesson_state()
        pause = checkpoint.load_pause_state()
        position = cr.parse_master_learning_position()
        completed = cr.parse_master_completed()
        leaves = cr.parse_master_leaves()
    except (cr.LessonStateError, checkpoint.PauseStateError, OSError) as exc:
        raise LearningProgressError(str(exc)) from exc

    current_id = lesson.current_module_id
    current_title = lesson.current_module_title or leaves.get(current_id)
    leaf_complete = current_id in completed
    last_leaf_id, last_leaf_title = _parse_leaf_label(position.get("Last completed module", ""))
    subtopic_id, subtopic_title = current_subtopic(lesson)
    last_sub_id, last_sub_title = last_completed_subtopic(lesson, pause)
    status = learning_status(
        paused=bool(pause.get("paused")),
        leaf_complete=leaf_complete,
        last_lesson_id=lesson.last_lesson_id,
        last_lesson_status=lesson.last_lesson_status,
        next_lesson_id=lesson.next_lesson_id,
        next_lesson_status=lesson.next_lesson_status,
    )
    last_pause_date = pause.get("paused_at") if pause.get("paused") else None
    last_session = pause.get("last_session_date") or lesson.last_session_date
    return {
        "current_module_id": current_id,
        "current_module_title": current_title,
        "current_subtopic_id": subtopic_id,
        "current_subtopic_title": subtopic_title,
        "last_completed_subtopic_id": last_sub_id,
        "last_completed_subtopic_title": last_sub_title,
        "last_completed_leaf_id": last_leaf_id,
        "last_completed_leaf_title": last_leaf_title,
        "leaf_complete": leaf_complete,
        "status": status,
        "stop_point": stop_point(lesson, pause),
        "last_pause_date": last_pause_date,
        "concepts_covered": _list_or_none(pause.get("concepts_covered")),
        "completed_exercises": _list_or_none(pause.get("completed_exercises")),
        "outstanding_exercises": _list_or_none(pause.get("unanswered_exercises")),
        "misconceptions": _list_or_none(pause.get("misconceptions")),
        "next_learning_action": next_learning_action(lesson, pause, leaf_complete),
        "last_session_date": last_session,
        "completed_leaf_count": len(completed),
    }


def progress_json_text(progress: dict[str, Any] | None = None) -> str:
    payload = progress if progress is not None else build_progress()
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def _md_list(items: list[str]) -> str:
    if not items:
        return "None recorded."
    return "; ".join(items)


def command_table_markdown() -> str:
    lines = [
        "| Command | Behaviour |",
        "| --- | --- |",
    ]
    for command, behaviour in COPILOT_COMMANDS:
        lines.append(f"| {command} | {behaviour} |")
    return "\n".join(lines)


def render_readme_dashboard(progress: dict[str, Any] | None = None) -> str:
    data = progress if progress is not None else build_progress()
    parent = "complete" if data["leaf_complete"] else "Not complete"
    return "\n".join(
        [
            README_START,
            "",
            "## My Learning Progress",
            "",
            "This summary is generated from the Master Index, lesson state, and pause state. "
            "Do not edit it by hand. GitHub remains the source of truth.",
            "",
            "| Field | Value |",
            "| --- | --- |",
            f"| **Current module** | {_id_title(data['current_module_id'], data['current_module_title'])} |",
            f"| **Current subtopic** | {_id_title(data['current_subtopic_id'], data['current_subtopic_title'])} |",
            f"| **Last completed subtopic** | {_id_title(data['last_completed_subtopic_id'], data['last_completed_subtopic_title'])} |",
            f"| **Last completed Master Index leaf** | {_id_title(data['last_completed_leaf_id'], data['last_completed_leaf_title'])} |",
            f"| **Parent leaf** | {parent} |",
            f"| **Current learning status** | {_display(data['status'])} |",
            f"| **Exact stopping point** | {_display(data['stop_point'])} |",
            f"| **Last pause date** | {_display(data['last_pause_date'])} |",
            f"| **Concepts already covered** | {_md_list(data['concepts_covered'])} |",
            f"| **Outstanding exercises** | {_md_list(data['outstanding_exercises'])} |",
            f"| **Misconceptions requiring reinforcement** | {_md_list(data['misconceptions'])} |",
            f"| **Next learning action** | {_display(data['next_learning_action'])} |",
            f"| **Last recorded session date** | {_display(data['last_session_date'])} |",
            "",
            "## Copilot Commands",
            "",
            "These are **natural-language instructions to Microsoft 365 Copilot**. "
            "They are not terminal commands.",
            "",
            command_table_markdown(),
            "",
            "`Complete a subtopic` still requires demonstrated understanding. "
            "It does not bypass assessment, and it does not complete the parent Master Index leaf.",
            "",
            "## Quick Start",
            "",
            "1. Open Microsoft 365 Copilot.",
            "2. Copy the latest `COPILOT_SESSION_CONTEXT.md`, or use **Copy Copilot Context** on GitHub Pages.",
            "3. Paste the session context and say `Continue`.",
            "4. Say `Continue Module [ID]` to resume a named Master Index leaf.",
            "5. Say `Pause` or `Stop` to save unfinished work. Pausing does not mark a lesson complete.",
            "6. Resume later by pasting the updated session context and saying `Continue`.",
            "7. Copy the single consolidated JSON checkpoint into Cursor.",
            "8. Ask Cursor to validate and import it with "
            "`py scripts/curriculum_retention.py checkpoint --check path/to/checkpoint.json` "
            "and then `py scripts/curriculum_retention.py checkpoint path/to/checkpoint.json`.",
            "",
            "Copilot teaches and generates checkpoints. Cursor validates and saves checkpoints. "
            "GitHub stores the authoritative learning records. GitHub Pages displays the latest published progress.",
            "",
            README_END,
        ]
    )


def apply_readme_dashboard(readme_text: str, progress: dict[str, Any] | None = None) -> str:
    block = render_readme_dashboard(progress)
    if README_BLOCK_RE.search(readme_text):
        return README_BLOCK_RE.sub(block, readme_text, count=1)
    lines = readme_text.splitlines()
    if lines and lines[0].startswith("# "):
        rest = "\n".join(lines[1:]).lstrip("\n")
        return f"{lines[0]}\n\n{block}\n\n{rest}"
    return f"{block}\n\n{readme_text}"


def write_generated_progress() -> dict[str, Any]:
    progress = build_progress()
    progress_json_path().write_text(progress_json_text(progress), encoding="utf-8")
    readme = readme_path()
    if readme.is_file():
        updated = apply_readme_dashboard(readme.read_text(encoding="utf-8"), progress)
        readme.write_text(updated, encoding="utf-8")
    return progress


def check_generated_progress() -> list[str]:
    errors: list[str] = []
    try:
        progress = build_progress()
    except LearningProgressError as exc:
        return [str(exc)]
    expected_json = progress_json_text(progress)
    progress_path = progress_json_path()
    if not progress_path.is_file():
        errors.append(f"Missing generated file: {progress_path.name}")
    elif progress_path.read_text(encoding="utf-8") != expected_json:
        errors.append(f"{progress_path.name} is stale; regenerate it.")
    readme = readme_path()
    if readme.is_file():
        current = readme.read_text(encoding="utf-8")
        expected = apply_readme_dashboard(current, progress)
        if current != expected:
            errors.append("README.md learning progress block is stale; regenerate it.")
    return errors
