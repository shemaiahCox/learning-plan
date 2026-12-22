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
        self.assertEqual(data["status"], "Between subtopics")
        self.assertEqual(data["last_session_date"], "2026-12-22")
        self.assertNotIn("1.6.3.7", data["next_learning_action"])

    def test_unknown_values_display_as_not_determined(self) -> None:
        block = progress.render_readme_dashboard(
            {
                "current_module_id": "1.6.3",
                "current_module_title": "Classes",
                "current_subtopic_id": None,
                "current_subtopic_title": None,
                "last_completed_subtopic_id": None,
                "last_completed_subtopic_title": None,
                "last_completed_leaf_id": None,
                "last_completed_leaf_title": None,
                "leaf_complete": False,
                "status": "Between subtopics",
                "stop_point": None,
                "last_pause_date": None,
                "concepts_covered": [],
                "outstanding_exercises": [],
                "misconceptions": [],
                "next_learning_action": None,
                "last_session_date": None,
            }
        )
        self.assertIn("| **Current subtopic** | Not determined |", block)
        self.assertIn("| **Last pause date** | Not determined |", block)
        self.assertIn("| **Outstanding exercises** | None recorded. |", block)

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
