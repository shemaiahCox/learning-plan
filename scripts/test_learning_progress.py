#!/usr/bin/env python3
"""Tests for generated learning progress, README dashboard, and status labels."""

from __future__ import annotations

import json
import unittest

import generate_copilot_context as gcc
import learning_progress as progress
import test_copilot_context as fixtures


class LearningProgressTests(fixtures._PatchedRepoTest):
    def test_live_baseline_is_derived_not_hardcoded(self) -> None:
        data = progress.build_progress()
        self.assertEqual(data["current_module_id"], "1.6.3")
        self.assertEqual(data["current_module_title"], "Classes")
        self.assertEqual(data["last_completed_subtopic_id"], "1.6.3.6")
        self.assertEqual(data["last_completed_subtopic_title"], "Class Inheritance Using extends")
        self.assertFalse(data["leaf_complete"])
        self.assertIsNone(data["current_subtopic_id"])
        self.assertIsNone(data["next_lesson_id"])
        self.assertEqual(data["status"], "Between subtopics")
        self.assertEqual(data["current_subtopic_display"], "Next lesson not selected")
        self.assertEqual(data["last_pause_date_display"], "Not paused")
        self.assertEqual(data["concepts_covered_display"], "No detailed lesson notes recorded")
        self.assertEqual(data["outstanding_exercises_display"], "None recorded")
        self.assertEqual(data["misconceptions_display"], "None recorded")
        self.assertEqual(data["last_session_date"], "2026-12-22")
        self.assertNotIn("1.6.3.7", data["next_learning_action"])
        self.assertIn("Leave the official next lesson ID null", data["next_learning_action"])

    def test_unknown_empty_missing_and_not_applicable_states(self) -> None:
        self.assertEqual(progress.list_display(None, empty_label=progress.NONE_RECORDED), "Not determined")
        self.assertEqual(progress.list_display([], empty_label=progress.NONE_RECORDED), "None recorded")
        self.assertEqual(
            progress.list_display([], empty_label=progress.NO_DETAILED_NOTES),
            "No detailed lesson notes recorded",
        )
        self.assertEqual(progress.recorded_list({}, "unanswered_exercises"), None)
        self.assertEqual(progress.recorded_list({"unanswered_exercises": []}, "unanswered_exercises"), [])
        self.assertEqual(progress.last_pause_display({"paused": False, "paused_at": None}), "Not paused")
        self.assertEqual(progress.last_pause_display({"paused": True, "paused_at": None}), "Not determined")
        self.assertEqual(
            progress.last_pause_display({"paused": True, "paused_at": "2026-12-22"}),
            "2026-12-22",
        )
        block = progress.render_readme_dashboard(
            {
                "current_module_id": "1.6.3",
                "current_module_title": "Classes",
                "current_subtopic_id": None,
                "current_subtopic_title": None,
                "current_subtopic_display": "Next lesson not selected",
                "last_completed_subtopic_id": None,
                "last_completed_subtopic_title": None,
                "last_completed_subtopic_display": "No recorded value",
                "last_completed_leaf_id": None,
                "last_completed_leaf_title": None,
                "leaf_complete": False,
                "status": "Between subtopics",
                "stop_point": None,
                "last_pause_date": None,
                "last_pause_date_display": "Not paused",
                "concepts_covered": [],
                "concepts_covered_display": "No detailed lesson notes recorded",
                "outstanding_exercises": [],
                "outstanding_exercises_display": "None recorded",
                "misconceptions": [],
                "misconceptions_display": "None recorded",
                "next_learning_action": None,
                "last_session_date": None,
            }
        )
        self.assertIn("| **Current subtopic** | Next lesson not selected |", block)
        self.assertIn("| **Last pause date** | Not paused |", block)
        self.assertIn("| **Concepts already covered** | No detailed lesson notes recorded |", block)
        self.assertIn("| **Outstanding exercises** | None recorded |", block)
        self.assertIn("| **Misconceptions requiring reinforcement** | None recorded |", block)
        self.assertIn("| **Last completed subtopic** | No recorded value |", block)
        completed = progress.render_readme_dashboard(
            {
                "current_module_id": "1.6.3",
                "current_module_title": "Classes",
                "current_subtopic_id": None,
                "current_subtopic_title": None,
                "current_subtopic_display": "Not applicable",
                "last_completed_subtopic_id": "1.6.3",
                "last_completed_subtopic_title": "Classes",
                "last_completed_leaf_id": "1.6.3",
                "last_completed_leaf_title": "Classes",
                "leaf_complete": True,
                "status": "Completed",
                "stop_point": "Leaf complete.",
                "last_pause_date": None,
                "last_pause_date_display": "Not paused",
                "concepts_covered": ["class fields"],
                "concepts_covered_display": "class fields",
                "outstanding_exercises": [],
                "outstanding_exercises_display": "None recorded",
                "misconceptions": [],
                "misconceptions_display": "None recorded",
                "next_learning_action": "Use the next Master Index leaf.",
                "last_session_date": "2026-12-22",
            }
        )
        self.assertIn("| **Current subtopic** | Not applicable |", completed)
        self.assertIn("| **Concepts already covered** | class fields |", completed)

    def test_status_labels(self) -> None:
        self.assertEqual(
            progress.learning_status(
                paused=True,
                leaf_complete=False,
                last_lesson_id="1.6.3.6",
                last_lesson_status="in_progress",
                next_lesson_id=None,
                next_lesson_status="not_determined",
            ),
            "Paused",
        )
        self.assertEqual(
            progress.learning_status(
                paused=False,
                leaf_complete=False,
                last_lesson_id="1.6.3.6",
                last_lesson_status="in_progress",
                next_lesson_id=None,
                next_lesson_status="not_determined",
            ),
            "In progress",
        )
        self.assertEqual(
            progress.learning_status(
                paused=False,
                leaf_complete=True,
                last_lesson_id="1.6.3",
                last_lesson_status="completed",
                next_lesson_id=None,
                next_lesson_status="not_determined",
            ),
            "Completed",
        )
        self.assertEqual(
            progress.learning_status(
                paused=False,
                leaf_complete=False,
                last_lesson_id=None,
                last_lesson_status=None,
                next_lesson_id=None,
                next_lesson_status=None,
            ),
            "Not started",
        )

    def test_write_generated_progress_updates_json_and_readme(self) -> None:
        gcc.write_context()
        payload = json.loads((self.tmp / "LEARNING_PROGRESS.json").read_text(encoding="utf-8"))
        readme = (self.tmp / "README.md").read_text(encoding="utf-8")
        self.assertEqual(payload["current_module_id"], "1.6.3")
        self.assertIn(progress.README_START, readme)
        self.assertIn("## My Learning Progress", readme)
        self.assertIn("## Copilot Commands", readme)
        self.assertIn("## Quick Start", readme)
        self.assertIn("`1.6.3` Classes", readme)
        self.assertIn("Where am I?", readme)
        self.assertEqual(progress.check_generated_progress(), [])

    def test_generation_does_not_change_master_index_or_history(self) -> None:
        master_before = (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        log_before = (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        gcc.write_context()
        self.assertEqual(
            (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8"),
            master_before,
        )
        self.assertEqual(
            (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8"),
            log_before,
        )


if __name__ == "__main__":
    unittest.main()
