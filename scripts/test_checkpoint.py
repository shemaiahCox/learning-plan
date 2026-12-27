#!/usr/bin/env python3
"""Tests for consolidated Option B v2 checkpoint import."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import curriculum_checkpoint as checkpoint
import curriculum_retention as cr
import generate_copilot_context as gcc
import test_copilot_context as fixtures


def _lesson(**overrides: object) -> dict:
    progress = {
        "module_id": "1.6.3",
        "last_lesson_id": "1.6.3.6",
        "last_lesson_title": "Class Inheritance Using extends",
        "last_lesson_status": "completed",
        "next_lesson_id": None,
        "next_lesson_title": None,
        "next_lesson_status": "not_determined",
        "last_session_date": "2026-12-22",
    }
    progress.update(overrides)
    return progress


def _completion(**overrides: object) -> dict:
    payload = {
        "topic_id": "1.6.3",
        "mark_complete": False,
        "summary": None,
        "evidence": "Observed checkpoint evidence.",
    }
    payload.update(overrides)
    return payload


def _pause(**overrides: object) -> dict:
    payload = {
        "module_id": "1.6.3",
        "lesson_id": "1.6.3.6",
        "lesson_title": "Class Inheritance Using extends",
        "lesson_status": "in_progress",
        "concepts_covered": ["extends links a subclass to a parent class"],
        "unanswered_exercises": ["Predict the output of a subclass constructor"],
        "misconceptions": ["Confused class fields with prototype methods"],
        "next_teaching_action": "Resume the unfinished constructor exercise.",
        "assessment_evidence": ["Named the parent class correctly"],
    }
    payload.update(overrides)
    return payload


def _checkpoint(checkpoint_type: str, **overrides: object) -> dict:
    payload = {
        "checkpoint_type": checkpoint_type,
        "completion": _completion(),
        "assessments": [],
        "lesson_progress": _lesson(),
    }
    payload.update(overrides)
    return payload


class CheckpointImportTests(fixtures._PatchedRepoTest):
    def _write(self, payload: dict) -> Path:
        path = self.tmp / "checkpoint.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def _master(self) -> str:
        return (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")

    def _log(self) -> str:
        return (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")

    def test_review_checkpoint_applies_completed_leaf_scores(self) -> None:
        payload = _checkpoint(
            "REVIEW",
            assessments=[
                {
                    "topic_id": "1.2",
                    "reviewed_at": "2026-12-22",
                    "recall": 2,
                    "technical_reasoning": 2,
                    "practical_application": 2,
                    "source": "copilot",
                    "notes": "Explained lexical scope from the review.",
                }
            ],
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 0)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        self.assertIn("## 2026-12-22 — `1.2` Scope & Lexical Scope", self._log())
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())
        self.assertEqual(cr.parse_tracker()["1.2"].mastery, "strong")

    def test_completion_checkpoint_does_not_tick_parent_leaf(self) -> None:
        payload = _checkpoint(
            "COMPLETION",
            lesson_progress=_lesson(last_lesson_status="completed"),
        )
        path = self._write(payload)
        master_before = self._master()
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        self.assertEqual(self._master(), master_before)
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())
        stored = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["last_lesson_status"], "completed")
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertFalse(pause["paused"])

    def test_justified_leaf_completion_ticks_master_index_once(self) -> None:
        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8")
        for topic_id in ("1.6.3.7", "1.6.3.8", "1.6.3.9", "1.6.3.10", "1.6.3.11"):
            master = master.replace(f"| [ ]    | `{topic_id}`", f"| [x]    | `{topic_id}`")
        master_path.write_text(master, encoding="utf-8")
        payload = _checkpoint(
            "COMPLETION",
            completion=_completion(
                mark_complete=True,
                summary="A class defines a constructor and methods for its instances.",
            ),
            lesson_progress=_lesson(
                last_lesson_id="1.6.3",
                last_lesson_title="Classes",
                last_lesson_status="completed",
            ),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        master = self._master()
        self.assertEqual(master.count("`1.6.3` Classes"), 2)
        self.assertIn("[x]    | `1.6.3` Classes", master)
        self.assertIn("A class defines a constructor and methods for its instances.", master)
        self.assertIn("**Progress:** 11 topics completed", master)
        self.assertIn("`1.6.4` Inheritance", master)
        self.assertNotIn("`1.6.3`", {tid for tid in cr.parse_master_completed() if tid != "1.6.3"})
        self.assertIn("1.6.3", cr.parse_master_completed())

    def test_pause_halfway_through_a_subtopic(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            lesson_progress=_lesson(last_lesson_status="in_progress"),
            pause_context=_pause(),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        stored = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["last_lesson_status"], "in_progress")
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertTrue(pause["paused"])
        self.assertEqual(pause["unanswered_exercises"], ["Predict the output of a subclass constructor"])
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())
        compact = gcc.build_session_context()
        self.assertIn("Resume the unfinished constructor exercise.", compact)
        self.assertIn("Predict the output of a subclass constructor", compact)
        self.assertIn("| **Current subtopic** | `1.6.3.6` Class Inheritance Using extends (in progress) |", compact)
        progress = json.loads((self.tmp / "LEARNING_PROGRESS.json").read_text(encoding="utf-8"))
        self.assertEqual(progress["status"], "Paused")
        self.assertEqual(progress["outstanding_exercises"], ["Predict the output of a subclass constructor"])
        self.assertFalse(progress["leaf_complete"])
        prompt = (self.tmp / "RESUME_PROMPT.md").read_text(encoding="utf-8")
        self.assertEqual(prompt, progress["resume_prompt"])
        self.assertIn("Continue Module 1.6.3: Class Inheritance Using extends.", prompt)
        self.assertIn("Lesson status: in_progress.", prompt)
        self.assertIn("Paused at `1.6.3.6` Class Inheritance Using extends (in_progress).", prompt)
        self.assertIn("Resume the unfinished constructor exercise.", prompt)

    def test_resume_uses_recorded_unfinished_subtopic(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            lesson_progress=_lesson(last_lesson_status="in_progress"),
            pause_context=_pause(),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 0)
        compact = gcc.build_session_context()
        self.assertIn("Paused at `1.6.3.6` Class Inheritance Using extends (in_progress).", compact)
        self.assertIn("Resume the unfinished constructor exercise.", compact)
        self.assertIn("extends links a subclass to a parent class", compact)
        self.assertIn("Predict the output of a subclass constructor", compact)

    def test_pause_between_subtopics_keeps_next_undetermined(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            lesson_progress=_lesson(last_lesson_status="completed"),
            pause_context=_pause(
                lesson_status="completed",
                unanswered_exercises=[],
                next_teaching_action="Ask for the next Classes subtopic without inventing an ID.",
            ),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        stored = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["last_lesson_id"], "1.6.3.6")
        self.assertEqual(stored["last_lesson_status"], "completed")
        self.assertEqual(stored["next_lesson_id"], "1.6.3.9")
        self.assertEqual(stored["next_lesson_status"], "not_started")
        compact = gcc.build_session_context()
        self.assertIn("| **Last completed subtopic** | `1.6.3.6` Class Inheritance Using extends |", compact)
        self.assertIn("| **Current subtopic** | `1.6.3.9` Getters, setters, and private fields |", compact)
        progress = json.loads((self.tmp / "LEARNING_PROGRESS.json").read_text(encoding="utf-8"))
        self.assertEqual(progress["next_lesson_id"], "1.6.3.9")
        prompt = progress["resume_prompt"]
        self.assertIn("1.6.3.9", prompt)
        self.assertIn("Getters, setters, and private fields", prompt)

    def test_end_of_session_checkpoint_persists_pause_context(self) -> None:
        payload = _checkpoint(
            "END_OF_SESSION",
            lesson_progress=_lesson(last_lesson_status="in_progress"),
            pause_context=_pause(),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertTrue(pause["paused"])
        self.assertEqual(pause["checkpoint_type"], "END_OF_SESSION")
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())

    def test_duplicate_checkpoint_import_does_not_append_again(self) -> None:
        payload = _checkpoint(
            "REVIEW",
            assessments=[
                {
                    "topic_id": "1.2",
                    "reviewed_at": "2026-12-22",
                    "recall": 2,
                    "technical_reasoning": 1,
                    "source": "copilot",
                    "notes": "Partial review used for duplicate detection.",
                }
            ],
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        log_once = self._log()
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        self.assertEqual(self._log(), log_once)
        self.assertEqual(log_once.count("Partial review used for duplicate detection."), 1)

    def test_pause_with_null_lesson_id_keeps_official_position(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            pause_context=_pause(
                lesson_id=None,
                lesson_title="Static Methods and Static Properties",
                lesson_status="in_progress",
                unanswered_exercises=["Exercise 3.1: Predict outputs."],
                next_teaching_action=(
                    "Resume Static Methods and Inheritance within 1.6.3 Classes. "
                    "Present Exercise 3 without revealing answers."
                ),
            ),
        )
        path = self._write(payload)
        log_before = self._log()
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 0)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        stored = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["last_lesson_id"], "1.6.3.6")
        self.assertEqual(stored["last_lesson_status"], "completed")
        self.assertEqual(stored["next_lesson_id"], "1.6.3.9")
        self.assertEqual(stored["next_lesson_status"], "not_started")
        self.assertTrue(pause["paused"])
        self.assertIsNone(pause["lesson_id"])
        self.assertEqual(pause["lesson_title"], "Static Methods and Static Properties")
        self.assertEqual(pause["lesson_status"], "in_progress")
        self.assertEqual(pause["last_completed_lesson_id"], "1.6.3.6")
        self.assertEqual(pause["unanswered_exercises"], ["Exercise 3.1: Predict outputs."])
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())
        self.assertEqual(self._log(), log_before)
        compact = gcc.build_session_context()
        self.assertIn("| **Last completed subtopic** | `1.6.3.6` Class Inheritance Using extends |", compact)
        self.assertIn("| **Current learning activity** | Static Methods and Static Properties (in_progress; unnumbered) |", compact)
        self.assertIn("| **Current concept** | Static Methods and Inheritance |", compact)
        self.assertIn("| **Next official lesson** | `1.6.3.9` Getters, setters, and private fields |", compact)
        self.assertIn("Exercise 3.1: Predict outputs.", compact)
        self.assertIn("`1.6.3.9` Getters, setters, and private fields", compact)
        prompt = (self.tmp / "RESUME_PROMPT.md").read_text(encoding="utf-8")
        self.assertIn("Current activity: Static Methods and Static Properties.", prompt)
        self.assertIn("Current concept: Static Methods and Inheritance.", prompt)

    def test_numbered_pause_still_validates(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            lesson_progress=_lesson(last_lesson_status="in_progress"),
            pause_context=_pause(),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload), check_only=True), 0)

    def test_null_lesson_id_rejected_when_next_official_lesson_is_known(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            lesson_progress=_lesson(
                next_lesson_id="1.6.4",
                next_lesson_title="Inheritance",
                next_lesson_status="not_started",
            ),
            pause_context=_pause(lesson_id=None, lesson_title="Unnumbered topic"),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload), check_only=True), 1)

    def test_mismatched_pause_module_is_rejected(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            pause_context=_pause(module_id="1.6.2", lesson_id="1.6.2", lesson_title="Constructors"),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload), check_only=True), 1)

    def test_end_of_session_unnumbered_activity_preserves_resume(self) -> None:
        payload = _checkpoint(
            "END_OF_SESSION",
            pause_context=_pause(
                lesson_id=None,
                lesson_title="Static Methods and Static Properties",
                lesson_status="in_progress",
                unanswered_exercises=["Exercise 3 remains unanswered."],
                next_teaching_action="Resume Static Methods and Inheritance within 1.6.3 Classes.",
            ),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 0)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        stored = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(pause["checkpoint_type"], "END_OF_SESSION")
        self.assertTrue(pause["paused"])
        self.assertIsNone(pause["lesson_id"])
        self.assertEqual(pause["lesson_title"], "Static Methods and Static Properties")
        self.assertEqual(stored["last_lesson_id"], "1.6.3.6")
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())

    def test_invalid_lesson_id_is_rejected(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            lesson_progress=_lesson(last_lesson_id="1.6.4.1", last_lesson_title="Invented"),
            pause_context=_pause(lesson_id="1.6.4.1", lesson_title="Invented"),
        )
        path = self._write(payload)
        before = (self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8")
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 1)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 1)
        self.assertEqual(
            (self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"),
            before,
        )

    def test_missing_optional_assessment_dimensions_are_allowed(self) -> None:
        payload = _checkpoint(
            "REVIEW",
            assessments=[
                {
                    "topic_id": "1.2",
                    "reviewed_at": "2026-12-22",
                    "recall": 1,
                    "source": "copilot",
                    "notes": "Only recall was tested.",
                }
            ],
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        self.assertEqual(cr.parse_tracker()["1.2"].mastery, "incomplete")
        self.assertIn("incomplete | True", self._log())

    def test_pause_cannot_complete_master_index_leaf(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            completion=_completion(
                mark_complete=True,
                summary="Should not be written.",
            ),
            lesson_progress=_lesson(last_lesson_status="in_progress"),
            pause_context=_pause(),
        )
        path = self._write(payload)
        master_before = self._master()
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 1)
        self.assertEqual(self._master(), master_before)
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())

    def test_in_progress_completion_cannot_tick_leaf(self) -> None:
        payload = _checkpoint(
            "COMPLETION",
            completion=_completion(
                mark_complete=True,
                summary="Should not be written.",
            ),
            lesson_progress=_lesson(last_lesson_status="in_progress"),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 1)
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())

    def test_unsupported_fields_are_rejected(self) -> None:
        payload = _checkpoint("REVIEW", assessments=[
            {
                "topic_id": "1.2",
                "reviewed_at": "2026-12-22",
                "recall": 2,
                "technical_reasoning": 2,
                "practical_application": 2,
            }
        ])
        payload["module_id"] = "1.6.3"
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 1)

    def test_dry_run_does_not_write(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            lesson_progress=_lesson(last_lesson_status="in_progress"),
            pause_context=_pause(),
        )
        path = self._write(payload)
        before = {
            name: (self.tmp / name).read_text(encoding="utf-8")
            for name in (
                "Curriculum-Master-Index.md",
                "CURRICULUM_LESSON_STATE.json",
                "CURRICULUM_PAUSE_STATE.json",
                "CURRICULUM_ACTIVITY_HISTORY.json",
                "CURRICULUM_REVIEW_LOG.md",
            )
        }
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 0)
        for name, text in before.items():
            self.assertEqual((self.tmp / name).read_text(encoding="utf-8"), text)

    def test_valid_completion_without_pause_context_clears_pause(self) -> None:
        pause_before = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        pause_before["paused"] = True
        pause_before["checkpoint_type"] = "PAUSE"
        pause_before["lesson_id"] = None
        pause_before["lesson_title"] = "Illustrative unnumbered activity"
        pause_before["lesson_status"] = "in_progress"
        pause_before["unanswered_exercises"] = ["Illustrative unanswered exercise"]
        pause_before["next_teaching_action"] = "Resume the illustrative unnumbered activity."
        (self.tmp / "CURRICULUM_PAUSE_STATE.json").write_text(
            json.dumps(pause_before, indent=2) + "\n", encoding="utf-8"
        )
        retention_before = (self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        log_before = self._log()
        payload = _checkpoint("COMPLETION")
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 0)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        stored = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["last_lesson_id"], "1.6.3.6")
        self.assertEqual(stored["last_lesson_title"], "Class Inheritance Using extends")
        self.assertEqual(stored["next_lesson_id"], "1.6.3.9")
        self.assertEqual(stored["next_lesson_status"], "not_started")
        self.assertFalse(pause["paused"])
        self.assertEqual(pause["unanswered_exercises"], [])
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())
        self.assertEqual((self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8"), retention_before)
        self.assertEqual(self._log(), log_before)
        history = json.loads((self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"))
        titles = [item["activity_title"] for item in history["activities"]]
        self.assertIn("Illustrative unnumbered activity", titles)
        self.assertEqual(titles.count("Illustrative unnumbered activity"), 1)

    def test_unsupported_pause_fields_are_rejected(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            lesson_progress=_lesson(last_lesson_status="in_progress"),
            pause_context=_pause(
                outstanding_exercises=["Display label must not be used"],
                current_concept="Display label",
            ),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload), check_only=True), 1)

    def test_missing_required_pause_fields_are_rejected(self) -> None:
        pause = _pause()
        del pause["assessment_evidence"]
        del pause["unanswered_exercises"]
        payload = _checkpoint(
            "PAUSE",
            lesson_progress=_lesson(last_lesson_status="in_progress"),
            pause_context=pause,
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload), check_only=True), 1)

    def test_completion_rejects_null_unnumbered_lesson_id(self) -> None:
        payload = _checkpoint(
            "COMPLETION",
            pause_context=_pause(
                lesson_id=None,
                lesson_title="Illustrative unnumbered activity",
                lesson_status="in_progress",
            ),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload), check_only=True), 1)

    def test_unnumbered_pause_rejects_completed_status(self) -> None:
        payload = _checkpoint(
            "PAUSE",
            pause_context=_pause(
                lesson_id=None,
                lesson_title="Illustrative unnumbered activity",
                lesson_status="completed",
            ),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload), check_only=True), 1)

    def test_historical_assessments_are_preserved(self) -> None:
        before = self._log()
        payload = _checkpoint(
            "REVIEW",
            assessments=[
                {
                    "topic_id": "1.2",
                    "reviewed_at": "2026-12-22",
                    "recall": 2,
                    "source": "copilot",
                    "notes": "History preservation check.",
                }
            ],
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 0)
        after = self._log()
        self.assertTrue(after.startswith(before) or before in after)
        self.assertIn("## 2026-12-21 — `1.3` Closures", after)


if __name__ == "__main__":
    unittest.main()
