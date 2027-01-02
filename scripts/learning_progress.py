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

import curriculum_activity as activity
import curriculum_checkpoint as checkpoint
import curriculum_retention as cr

def repo_root() -> Path:
    return cr.REPO_ROOT


def _active_path_fields() -> tuple[str, str]:
    try:
        import curriculum_learning_paths as paths

        state = paths.load_path_state()
        path = paths.get_path(str(state["active_path_id"]))
        return str(path["path_id"]), str(path["title"])
    except Exception:
        return "legacy-master-index", "Legacy Master Index Path"


def progress_json_path() -> Path:
    return repo_root() / "LEARNING_PROGRESS.json"


def resume_prompt_path() -> Path:
    return repo_root() / "RESUME_PROMPT.md"


def readme_path() -> Path:
    return repo_root() / "README.md"
NOT_DETERMINED = "Not determined"
NO_RECORDED_VALUE = "No recorded value"
NOT_APPLICABLE = "Not applicable"
NO_ACTIVE_LESSON = "No active lesson"
NEXT_LESSON_NOT_SELECTED = "Next lesson not selected"
NOT_PAUSED = "Not paused"
NONE_RECORDED = "None recorded"
NONE_ACTIVE = activity.NONE_ACTIVE
NO_DETAILED_NOTES = "No detailed lesson notes recorded"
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
    ("Continue my curriculum", "Resume the verified current curriculum lesson."),
    ("Start roadmap", "Open the current incomplete roadmap phase without changing curriculum position."),
    ("Start roadmap phase N", "Open the requested roadmap phase and explain sequential progression if earlier phases are incomplete."),
    ("Continue roadmap", "Resume the selected roadmap activity, or the next outstanding activity if none is selected."),
    ("Roadmap recommendations", "Show supporting curriculum for the current roadmap phase."),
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


def _clean_list(items: Any) -> list[str] | None:
    if items is None:
        return None
    if not isinstance(items, list):
        return None
    return [str(item).strip() for item in items if str(item).strip()]


def recorded_list(record: dict[str, Any], field: str) -> list[str] | None:
    if field not in record:
        return None
    return _clean_list(record.get(field))


def list_display(items: list[str] | None, *, empty_label: str) -> str:
    if items is None:
        return NOT_DETERMINED
    if not items:
        return empty_label
    return "; ".join(items)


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
    if next_lesson_id and next_lesson_status == "in_progress":
        return "In progress"
    if next_lesson_id:
        return "Between subtopics"
    return "Between subtopics"


def unnumbered_activity(pause: dict[str, Any]) -> str | None:
    if (
        pause.get("paused")
        and pause.get("lesson_id") in (None, "")
        and pause.get("lesson_title")
        and pause.get("lesson_status") == "in_progress"
    ):
        return str(pause["lesson_title"]).strip()
    return None


def current_activity(
    lesson: cr.LessonState,
    pause: dict[str, Any],
) -> tuple[str | None, str | None, str | None]:
    """Return current activity ID, title, and status without inventing an ID."""
    unnumbered = unnumbered_activity(pause)
    if unnumbered:
        return None, unnumbered, "in_progress"
    if (
        pause.get("paused")
        and pause.get("lesson_status") == "in_progress"
        and pause.get("lesson_id")
        and pause.get("lesson_title")
    ):
        return str(pause["lesson_id"]), str(pause["lesson_title"]), "in_progress"
    if lesson.last_lesson_status == "in_progress":
        return lesson.last_lesson_id, lesson.last_lesson_title, "in_progress"
    next_id, next_title = recorded_next_lesson(lesson)
    next_status = recorded_next_status(lesson)
    if next_id and next_title and next_status == "in_progress":
        return next_id, next_title, next_status
    return None, None, None


def current_concept_display(pause: dict[str, Any]) -> str:
    if not pause.get("paused"):
        return NOT_APPLICABLE
    action = str(pause.get("next_teaching_action") or "").strip()
    if action.lower().startswith("resume "):
        rest = action[7:]
        for separator in (" within ", ". ", ","):
            if separator in rest:
                rest = rest.split(separator, 1)[0]
                break
        concept = rest.strip(" .")
        if concept:
            return concept
    return NOT_DETERMINED


def next_official_lesson_display(lesson: cr.LessonState) -> str:
    next_id, next_title = recorded_next_lesson(lesson)
    if next_id and next_title:
        return _id_title(next_id, next_title)
    if lesson.next_lesson_id:
        return _id_title(lesson.next_lesson_id, lesson.next_lesson_title)
    import curriculum_hierarchy as hierarchy

    blocked = hierarchy.blocked_next_lesson_message(lesson.current_module_id)
    if blocked:
        return blocked
    blocked_transition = hierarchy.blocked_transition_message(lesson.current_module_id)
    if blocked_transition:
        return blocked_transition
    return NEXT_LESSON_NOT_SELECTED


def current_subtopic(lesson: cr.LessonState) -> tuple[str | None, str | None]:
    if lesson.last_lesson_status == "in_progress":
        return lesson.last_lesson_id, lesson.last_lesson_title
    next_id, next_title = recorded_next_lesson(lesson)
    if next_id and next_title:
        return next_id, next_title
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


def recorded_next_lesson(lesson: cr.LessonState) -> tuple[str | None, str | None]:
    if lesson.next_lesson_id and lesson.next_lesson_title:
        return lesson.next_lesson_id, lesson.next_lesson_title
    if lesson.last_lesson_status == "in_progress":
        return None, None
    import curriculum_hierarchy as hierarchy

    next_id, next_title, _status = hierarchy.next_lesson_from_hierarchy(
        lesson.current_module_id,
        last_lesson_status=lesson.last_lesson_status,
    )
    if next_id and next_title:
        return next_id, next_title
    return None, None


def recorded_next_status(lesson: cr.LessonState) -> str | None:
    if lesson.next_lesson_id and lesson.next_lesson_status:
        return lesson.next_lesson_status
    next_id, next_title = recorded_next_lesson(lesson)
    if next_id and next_title:
        return "not_started"
    return lesson.next_lesson_status


def current_subtopic_display(
    lesson: cr.LessonState,
    status: str,
    leaf_complete: bool,
    pause: dict[str, Any] | None = None,
) -> str:
    pause = pause or {}
    unnumbered = unnumbered_activity(pause)
    if unnumbered:
        return f"{unnumbered} (in progress)"
    if leaf_complete or status == "Completed":
        return NOT_APPLICABLE
    if status == "Not started" or not lesson.last_lesson_id:
        return NO_ACTIVE_LESSON
    if lesson.last_lesson_status == "in_progress":
        return f"{_id_title(lesson.last_lesson_id, lesson.last_lesson_title)} (in progress)"
    if (
        pause.get("paused")
        and pause.get("lesson_status") == "in_progress"
        and pause.get("lesson_id")
        and pause.get("lesson_title")
    ):
        return f"{_id_title(pause.get('lesson_id'), pause.get('lesson_title'))} (in progress)"
    next_id, next_title = recorded_next_lesson(lesson)
    if next_id and next_title:
        return _id_title(next_id, next_title)
    import curriculum_hierarchy as hierarchy

    blocked = hierarchy.blocked_next_lesson_message(lesson.current_module_id)
    if blocked:
        return blocked
    if lesson.last_lesson_status == "completed" and not lesson.next_lesson_id:
        return NEXT_LESSON_NOT_SELECTED
    return NOT_DETERMINED


def last_completed_subtopic_display(
    lesson: cr.LessonState,
    pause: dict[str, Any],
) -> str:
    last_id, last_title = last_completed_subtopic(lesson, pause)
    if last_id and last_title:
        return _id_title(last_id, last_title)
    if lesson.last_lesson_status == "in_progress":
        return NO_RECORDED_VALUE
    if not lesson.last_lesson_id:
        return NO_ACTIVE_LESSON
    return NOT_DETERMINED


def last_pause_display(pause: dict[str, Any]) -> str:
    paused = pause.get("paused")
    paused_at = pause.get("paused_at")
    if paused is True:
        return str(paused_at) if paused_at else NOT_DETERMINED
    if paused is False and paused_at in (None, ""):
        return NOT_PAUSED
    if paused_at:
        return str(paused_at)
    return NOT_DETERMINED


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
    next_id, next_title = recorded_next_lesson(lesson)
    if next_id and next_title:
        return f"Resume `{next_id}` {next_title}."
    if not leaf_complete:
        import curriculum_hierarchy as hierarchy

        blocked = hierarchy.blocked_next_lesson_message(lesson.current_module_id)
        if not blocked:
            blocked = hierarchy.blocked_transition_message(lesson.current_module_id)
        if blocked:
            return (
                f"{blocked} Preserve the current learning position. "
                "Do not skip to a later lesson and do not invent a lesson ID or title."
            )
        pending = hierarchy.parent_pending_message(lesson.current_module_id)
        base = (
            f"Stay inside `{lesson.current_module_id}` {lesson.current_module_title}. "
            "Next lesson not selected. Copilot may propose an appropriate next topic "
            "from verified curriculum material. Leave the official next lesson ID null "
            "until that topic is verified and selected. Do not invent a lesson ID or title."
        )
        if pending:
            return f"{pending} {base}"
        return base
    return "The current leaf is complete. Use the next Master Index leaf. Do not invent a subtopic ID."


def stop_point(lesson: cr.LessonState, pause: dict[str, Any], status: str, leaf_complete: bool) -> str:
    if pause.get("paused") and pause.get("lesson_title"):
        action = str(pause.get("next_teaching_action") or "").strip()
        suffix = ""
        if action:
            suffix = f" Next action: {action}"
            if not suffix.endswith("."):
                suffix += "."
        status_text = pause.get("lesson_status") or lesson.last_lesson_status
        if pause.get("lesson_id"):
            return (
                f"Paused at `{pause['lesson_id']}` {pause['lesson_title']} "
                f"({status_text}).{suffix}"
            )
        return f"Paused at {pause['lesson_title']} ({status_text}; unnumbered).{suffix}"
    if not lesson.last_lesson_id:
        return NO_ACTIVE_LESSON
    next_text = current_subtopic_display(lesson, status, leaf_complete, pause)
    if lesson.last_lesson_status == "in_progress":
        next_text = "unfinished current subtopic"
    return (
        f"Stopped after `{lesson.last_lesson_id}` {lesson.last_lesson_title} "
        f"({lesson.last_lesson_status}) on {lesson.last_session_date}. "
        f"Next subtopic: {next_text}."
    )


def selected_topic(
    lesson: cr.LessonState,
    pause: dict[str, Any],
) -> tuple[str | None, str | None]:
    """Return a recorded topic. Unnumbered activities keep a null ID."""
    activity_id, activity_title, activity_status = current_activity(lesson, pause)
    if activity_status == "in_progress" and activity_title:
        return activity_id, activity_title
    if activity_id and activity_title:
        return activity_id, activity_title
    return recorded_next_lesson(lesson)


def resume_lesson_status(lesson: cr.LessonState, pause: dict[str, Any]) -> str | None:
    if pause.get("paused") and pause.get("lesson_status"):
        return str(pause["lesson_status"])
    if lesson.last_lesson_status == "in_progress":
        return "in_progress"
    next_id, next_title = recorded_next_lesson(lesson)
    next_status = recorded_next_status(lesson)
    if next_id and next_title and next_status:
        return next_status
    if lesson.last_lesson_status:
        return lesson.last_lesson_status
    return None


def build_resume_context(
    lesson: cr.LessonState,
    pause: dict[str, Any],
    *,
    status: str,
    leaf_complete: bool,
    stop: str,
) -> dict[str, Any]:
    topic_id, topic_title = selected_topic(lesson, pause)
    next_id, next_title = recorded_next_lesson(lesson)
    _activity_id, activity_title, activity_status = current_activity(lesson, pause)
    return {
        "current_module_id": lesson.current_module_id,
        "current_module_title": lesson.current_module_title,
        "selected_topic_id": topic_id,
        "selected_topic_title": topic_title,
        "current_activity_title": activity_title if activity_status == "in_progress" else None,
        "current_concept": current_concept_display(pause),
        "lesson_status": resume_lesson_status(lesson, pause),
        "learning_status": status,
        "stop_point": stop,
        "paused": bool(pause.get("paused")),
        "next_teaching_action": (
            str(pause["next_teaching_action"]).strip()
            if pause.get("next_teaching_action")
            else None
        ),
        "next_lesson_id": next_id,
        "next_lesson_title": next_title,
        "next_lesson_selected": bool(next_id and next_title),
        "leaf_complete": leaf_complete,
        "last_completed_lesson_id": (
            lesson.last_lesson_id
            if lesson.last_lesson_status == "completed"
            else pause.get("last_completed_lesson_id")
        ),
        "last_completed_lesson_title": (
            lesson.last_lesson_title
            if lesson.last_lesson_status == "completed"
            else pause.get("last_completed_lesson_title")
        ),
        "last_completed_activity_title": None,
        "last_completed_activity_date": None,
        "last_completed_activity_assessment": None,
    }


def _plain_id_title(topic_id: Any, title: Any) -> str | None:
    if not topic_id or not str(topic_id).strip():
        return None
    if title and str(title).strip():
        return f"{str(topic_id).strip()} {str(title).strip()}"
    return str(topic_id).strip()


def build_resume_prompt(resume: dict[str, Any]) -> str:
    """Build a short continuation prompt for an existing Copilot conversation."""
    lines: list[str] = []
    module_id = resume.get("current_module_id")
    module_title = resume.get("current_module_title")
    topic_id = resume.get("selected_topic_id")
    topic_title = resume.get("selected_topic_title")
    topic_selected = bool(topic_id and topic_title)
    activity_title = resume.get("current_activity_title") or topic_title
    unnumbered = bool(activity_title) and not topic_id and resume.get("paused")

    if topic_selected and module_id:
        lines.append(f"Continue Module {module_id}: {topic_title}.")
    elif unnumbered and module_id:
        lines.append(f"Continue Module {module_id}: {module_title or activity_title}.")
    else:
        lines.append("Continue my curriculum.")
    lines.append("Resume from my saved learning position.")

    module_label = _plain_id_title(module_id, module_title)
    if module_label:
        lines.append(f"Current module: {module_label}.")
    if topic_selected:
        lines.append(f"Selected topic: {_plain_id_title(topic_id, topic_title)}.")
        if resume.get("lesson_status") == "not_started":
            if not resume.get("paused"):
                lines.append("Current learning activity: None active.")
            last_label = _plain_id_title(
                resume.get("last_completed_lesson_id"),
                resume.get("last_completed_lesson_title"),
            )
            if last_label:
                lines.append(f"Last completed numbered lesson: {last_label}.")
            if resume.get("last_completed_activity_title"):
                lines.append(
                    f"Last completed learning activity: {resume['last_completed_activity_title']}."
                )
                lines.append("The previous activity is complete.")
            if not resume.get("paused"):
                lines.append("There is no active pause.")
            next_label = _plain_id_title(resume.get("next_lesson_id"), resume.get("next_lesson_title"))
            if next_label:
                lines.append(f"Next official lesson: {next_label} (not_started).")
    elif unnumbered:
        lines.append(f"Current activity: {activity_title}.")
        if resume.get("current_concept") and resume.get("current_concept") not in {
            NOT_DETERMINED,
            NOT_APPLICABLE,
        }:
            lines.append(f"Current concept: {resume['current_concept']}.")
        lines.append("The next official lesson is not selected. Do not invent a lesson ID or title.")
        last_label = _plain_id_title(
            resume.get("last_completed_lesson_id"),
            resume.get("last_completed_lesson_title"),
        )
        if last_label:
            lines.append(f"Last completed subtopic: {last_label}.")
    elif resume.get("learning_status") == "Between subtopics" or not resume.get("next_lesson_selected"):
        if not resume.get("paused"):
            lines.append("Current learning activity: None active.")
        last_label = _plain_id_title(
            resume.get("last_completed_lesson_id"),
            resume.get("last_completed_lesson_title"),
        )
        if last_label:
            lines.append(f"Last completed numbered lesson: {last_label}.")
        if resume.get("last_completed_activity_title"):
            lines.append(
                f"Last completed learning activity: {resume['last_completed_activity_title']}."
            )
            lines.append("The previous activity is complete.")
        if not resume.get("paused"):
            lines.append("There is no active pause.")
        next_label = _plain_id_title(resume.get("next_lesson_id"), resume.get("next_lesson_title"))
        if next_label:
            lines.append(f"Next official lesson: {next_label} (not_started).")
        else:
            lines.append("The next official lesson has not been selected.")
            lines.append("Do not invent a lesson ID or title.")

    if resume.get("lesson_status"):
        lines.append(f"Lesson status: {resume['lesson_status']}.")
    if resume.get("stop_point"):
        lines.append(f"Exact stopping point: {resume['stop_point']}")
    if resume.get("paused") and resume.get("next_teaching_action"):
        lines.append(f"Next teaching action: {resume['next_teaching_action']}")

    lines.append(
        "Follow Option B v2, including spaced repetition and automatic consolidated JSON checkpoints."
    )
    lines.append(
        "Use this prompt only in an existing Copilot conversation that already has the latest learning context."
    )
    return "\n".join(lines) + "\n"


def resume_prompt_text(progress: dict[str, Any] | None = None) -> str:
    data = progress if progress is not None else build_progress()
    prompt = data.get("resume_prompt")
    if isinstance(prompt, str) and prompt.strip():
        return prompt if prompt.endswith("\n") else prompt + "\n"
    resume = data.get("resume_context")
    if isinstance(resume, dict):
        return build_resume_prompt(resume)
    return build_resume_prompt(build_resume_context_from_progress(data))


def build_resume_context_from_progress(data: dict[str, Any]) -> dict[str, Any]:
    return {
        "current_module_id": data.get("current_module_id"),
        "current_module_title": data.get("current_module_title"),
        "selected_topic_id": data.get("current_subtopic_id"),
        "selected_topic_title": data.get("current_subtopic_title"),
        "lesson_status": data.get("status"),
        "learning_status": data.get("status"),
        "stop_point": data.get("stop_point"),
        "paused": data.get("status") == "Paused",
        "next_teaching_action": data.get("next_learning_action"),
        "next_lesson_id": data.get("next_lesson_id"),
        "next_lesson_title": data.get("next_lesson_title"),
        "next_lesson_selected": bool(data.get("next_lesson_id") and data.get("next_lesson_title")),
        "leaf_complete": data.get("leaf_complete"),
        "last_completed_lesson_id": data.get("last_completed_subtopic_id"),
        "last_completed_lesson_title": data.get("last_completed_subtopic_title"),
    }


def build_progress() -> dict[str, Any]:
    try:
        lesson = cr.load_lesson_state()
        pause = checkpoint.load_pause_state()
        position = cr.parse_master_learning_position()
        completed = cr.parse_master_completed()
        leaves = cr.parse_master_leaves()
        history = activity.load_history()
    except (cr.LessonStateError, checkpoint.PauseStateError, activity.ActivityHistoryError, OSError) as exc:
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
        next_lesson_id=recorded_next_lesson(lesson)[0],
        next_lesson_status=recorded_next_status(lesson),
    )
    last_pause_date = pause.get("paused_at") if pause.get("paused") else None
    last_session = pause.get("last_session_date") or lesson.last_session_date
    concepts = recorded_list(pause, "concepts_covered")
    outstanding = recorded_list(pause, "unanswered_exercises")
    misconceptions = recorded_list(pause, "misconceptions")
    completed_exercises = recorded_list(pause, "completed_exercises")
    stop = stop_point(lesson, pause, status, leaf_complete)
    resume = build_resume_context(
        lesson,
        pause,
        status=status,
        leaf_complete=leaf_complete,
        stop=stop,
    )
    last_activity = activity.last_completed(history)
    recent_activities = activity.recent_completed(5, history)
    current_activity_display = (
        resume.get("current_activity_title")
        if pause.get("paused") and resume.get("current_activity_title")
        else NONE_ACTIVE
    )
    resume["last_completed_activity_title"] = (
        last_activity.get("activity_title") if last_activity else None
    )
    resume["last_completed_activity_date"] = (
        last_activity.get("completion_date") if last_activity else None
    )
    resume["last_completed_activity_assessment"] = activity.assessment_display(last_activity)
    return {
        "active_path_id": _active_path_fields()[0],
        "active_path_title": _active_path_fields()[1],
        "current_module_id": current_id,
        "current_module_title": current_title,
        "current_subtopic_id": subtopic_id,
        "current_subtopic_title": subtopic_title,
        "current_subtopic_display": current_subtopic_display(lesson, status, leaf_complete, pause),
        "current_activity_title": resume.get("current_activity_title"),
        "current_activity_display": current_activity_display,
        "current_activity_status": resume.get("lesson_status"),
        "last_completed_activity_title": resume.get("last_completed_activity_title"),
        "last_completed_activity_date": resume.get("last_completed_activity_date"),
        "last_completed_activity_assessment": resume.get("last_completed_activity_assessment"),
        "last_completed_numbered_lesson_display": last_completed_subtopic_display(lesson, pause),
        "recent_completed_activities": recent_activities,
        "current_concept": resume.get("current_concept"),
        "next_official_lesson_display": next_official_lesson_display(lesson),
        "pause_status": "Paused" if pause.get("paused") else NOT_PAUSED,
        "last_completed_subtopic_id": last_sub_id,
        "last_completed_subtopic_title": last_sub_title,
        "last_completed_subtopic_display": last_completed_subtopic_display(lesson, pause),
        "last_completed_leaf_id": last_leaf_id,
        "last_completed_leaf_title": last_leaf_title,
        "leaf_complete": leaf_complete,
        "status": status,
        "stop_point": stop,
        "last_pause_date": last_pause_date,
        "last_pause_date_display": last_pause_display(pause),
        "concepts_covered": concepts or [],
        "concepts_covered_display": list_display(concepts, empty_label=NO_DETAILED_NOTES),
        "completed_exercises": completed_exercises or [],
        "outstanding_exercises": outstanding or [],
        "outstanding_exercises_display": list_display(outstanding, empty_label=NONE_RECORDED),
        "misconceptions": misconceptions or [],
        "misconceptions_display": list_display(misconceptions, empty_label=NONE_RECORDED),
        "next_learning_action": next_learning_action(lesson, pause, leaf_complete),
        "next_lesson_id": recorded_next_lesson(lesson)[0],
        "next_lesson_title": recorded_next_lesson(lesson)[1],
        "last_session_date": last_session,
        "completed_leaf_count": len(completed),
        "official_subtopics": hierarchy_subtopics(current_id),
        "parent_pending_message": parent_pending_display(current_id, leaf_complete),
        "resume_context": resume,
        "resume_prompt": build_resume_prompt(resume),
    }


def hierarchy_subtopics(leaf_id: str) -> list[dict[str, Any]]:
    import curriculum_hierarchy as hierarchy

    return hierarchy.subtopics_for_leaf(leaf_id)


def parent_pending_display(leaf_id: str, leaf_complete: bool) -> str | None:
    if leaf_complete:
        return None
    import curriculum_hierarchy as hierarchy

    return hierarchy.parent_pending_message(leaf_id)


def recent_activities_markdown(records: list[dict[str, Any]] | None) -> str:
    if not records:
        return "_None recorded._"
    lines = []
    for record in records:
        concepts = "; ".join(record.get("concepts_covered") or []) or NONE_RECORDED
        lines.append(
            f"- **{record.get('activity_title')}** — `{record.get('parent_module_id')}` "
            f"{record.get('parent_module_title')} — {record.get('completion_date')} — "
            f"{activity.assessment_display(record)}. Concepts: {concepts}"
        )
    return "\n".join(lines)


def progress_json_text(progress: dict[str, Any] | None = None) -> str:
    payload = progress if progress is not None else build_progress()
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def _md_list(items: list[str] | None, empty_label: str = NONE_RECORDED) -> str:
    return list_display(items, empty_label=empty_label)


def command_table_markdown() -> str:
    lines = [
        "| Command | Behaviour |",
        "| --- | --- |",
    ]
    for command, behaviour in COPILOT_COMMANDS:
        lines.append(f"| {command} | {behaviour} |")
    return "\n".join(lines)


def _official_subtopics_display(items: Any) -> str:
    if not isinstance(items, list) or not items:
        return "None recorded"
    parts = []
    for item in items:
        if not isinstance(item, dict):
            continue
        mark = "complete" if item.get("completed") else "incomplete"
        parts.append(f"`{item.get('topic_id')}` {item.get('title')} ({mark})")
    return "; ".join(parts) if parts else "None recorded"


def current_subtopic_fallback(data: dict[str, Any]) -> str:
    if data.get("current_subtopic_id"):
        return _id_title(data.get("current_subtopic_id"), data.get("current_subtopic_title"))
    if data.get("status") == "Between subtopics":
        return NEXT_LESSON_NOT_SELECTED
    if data.get("status") == "Not started":
        return NO_ACTIVE_LESSON
    if data.get("status") == "Completed" or data.get("leaf_complete"):
        return NOT_APPLICABLE
    return NOT_DETERMINED


def render_readme_dashboard(progress: dict[str, Any] | None = None) -> str:
    data = progress if progress is not None else build_progress()
    parent = "complete" if data["leaf_complete"] else "Not complete"
    return "\n".join(
        [
            README_START,
            "",
            "## My Learning Progress",
            "",
            "This summary is generated from the Master Index, lesson state, pause state, "
            "and activity history. Do not edit it by hand. GitHub remains the source of truth.",
            "",
            "| Field | Value |",
            "| --- | --- |",
            f"| **Active learning path** | `{data.get('active_path_id') or 'legacy-master-index'}` {data.get('active_path_title') or 'Legacy Master Index Path'} |",
            f"| **Current module** | {_id_title(data['current_module_id'], data['current_module_title'])} |",
            f"| **Current subtopic** | {data.get('current_subtopic_display') or current_subtopic_fallback(data)} |",
            f"| **Current learning activity** | {data.get('current_activity_display') or NONE_ACTIVE} |",
            f"| **Last completed learning activity** | {data.get('last_completed_activity_title') or NONE_RECORDED} |",
            f"| **Last completed activity date** | {data.get('last_completed_activity_date') or NONE_RECORDED} |",
            f"| **Last completed activity assessment** | {data.get('last_completed_activity_assessment') or NONE_RECORDED} |",
            f"| **Current concept** | {data.get('current_concept') or NOT_APPLICABLE} |",
            f"| **Next official lesson** | {data.get('next_official_lesson_display') or NEXT_LESSON_NOT_SELECTED} |",
            f"| **Last completed numbered lesson** | {data.get('last_completed_numbered_lesson_display') or data.get('last_completed_subtopic_display') or _id_title(data['last_completed_subtopic_id'], data['last_completed_subtopic_title'])} |",
            f"| **Last completed subtopic** | {data.get('last_completed_subtopic_display') or _id_title(data['last_completed_subtopic_id'], data['last_completed_subtopic_title'])} |",
            f"| **Pause status** | {data.get('pause_status') or NOT_PAUSED} |",
            f"| **Last completed Master Index leaf** | {_id_title(data['last_completed_leaf_id'], data['last_completed_leaf_title'])} |",
            f"| **Parent leaf** | {parent} |",
            f"| **Official subtopics** | {_official_subtopics_display(data.get('official_subtopics'))} |",
            f"| **Current learning status** | {_display(data['status'])} |",
            f"| **Exact stopping point** | {_display(data['stop_point'])} |",
            f"| **Last pause date** | {data.get('last_pause_date_display') or _display(data['last_pause_date'])} |",
            f"| **Concepts already covered** | {data.get('concepts_covered_display') or _md_list(data.get('concepts_covered'), NO_DETAILED_NOTES)} |",
            f"| **Outstanding exercises** | {data.get('outstanding_exercises_display') or _md_list(data.get('outstanding_exercises'))} |",
            f"| **Misconceptions requiring reinforcement** | {data.get('misconceptions_display') or _md_list(data.get('misconceptions'))} |",
            f"| **Next learning action** | {_display(data['next_learning_action'])} |",
            f"| **Last recorded session date** | {_display(data['last_session_date'])} |",
            "",
            "## Recently completed learning activities",
            "",
            recent_activities_markdown(data.get("recent_completed_activities")),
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
            "2. For a **new** Copilot conversation, copy the latest `COPILOT_SESSION_CONTEXT.md`, or use **Copy Copilot Context** on GitHub Pages.",
            "3. Paste the session context and say `Continue`.",
            "4. For an **existing** Copilot conversation that already has the latest context, use **Copy Resume Prompt**.",
            "5. Say `Continue Module [ID]` to resume a named Master Index leaf.",
            "6. Say `Pause` or `Stop` to save unfinished work. Pausing does not mark a lesson complete.",
            "7. Resume later in a new conversation by pasting the updated session context. In the same conversation, paste the updated resume prompt.",
            "8. Copy the single consolidated JSON checkpoint into Cursor.",
            "9. Ask Cursor to validate and import it with "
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
    resume_prompt_path().write_text(resume_prompt_text(progress), encoding="utf-8")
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
    expected_prompt = resume_prompt_text(progress)
    prompt_path = resume_prompt_path()
    if not prompt_path.is_file():
        errors.append(f"Missing generated file: {prompt_path.name}")
    elif prompt_path.read_text(encoding="utf-8") != expected_prompt:
        errors.append(f"{prompt_path.name} is stale; regenerate it.")
    readme = readme_path()
    if readme.is_file():
        current = readme.read_text(encoding="utf-8")
        expected = apply_readme_dashboard(current, progress)
        if current != expected:
            errors.append("README.md learning progress block is stale; regenerate it.")
    return errors
