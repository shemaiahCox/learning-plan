#!/usr/bin/env python3
"""Tests for persistent unnumbered learning-activity history."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import curriculum_activity as activity
import curriculum_checkpoint as checkpoint
import curriculum_retention as cr
import generate_copilot_context as gcc
import learning_progress as progress
import test_checkpoint as checkpoint_fixtures
import test_copilot_context as fixtures


def _activity_completion(**overrides: object) -> dict:
    payload = {
        "activity_title": "Illustrative unnumbered activity",
        "parent_module_id": "1.6.3",
        "completion_date": "2026-12-23",
        "completion_status": "completed",
        "concepts_covered": ["Illustrative concept demonstrated"],
        "assessment_evidence": ["Illustrative observed answer."],
        "recall": 2,
        "technical_reasoning": 2,
        "practical_application": 2,
        "outstanding_exercises": [],
        "misconceptions": [],
    }
    payload.update(overrides)
    return payload


class ActivityHistoryTests(fixtures._PatchedRepoTest):
    def _write(self, payload: dict) -> Path:
        path = self.tmp / "checkpoint.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def _history(self) -> dict:
        return json.loads((self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"))

    def _master(self) -> str:
        return (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")

    def test_live_static_methods_activity_is_recorded_once(self) -> None:
        history = activity.load_history()
        matches = [
            item
            for item in history["activities"]
            if item["activity_title"] == "Static Methods and Static Properties"
        ]
        self.assertEqual(len(matches), 1)
        record = matches[0]
        self.assertEqual(record["activity_id"], "act-1-6-3-static-methods-and-static-properties")
        self.assertEqual(record["parent_module_id"], "1.6.3")
        self.assertEqual(record["completion_date"], "2026-12-23")
        self.assertEqual(record["total"], 6)
        self.assertEqual(record["recall"], 2)
        self.assertFalse(record["activity_id"].startswith("1."))
        self.assertNotIn("1.6.3.7", self._master())
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())

    def test_unnumbered_completion_persists_after_pause_is_cleared(self) -> None:
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        pause["paused"] = True
        pause["checkpoint_type"] = "PAUSE"
        pause["lesson_id"] = None
        pause["lesson_title"] = "Illustrative unnumbered activity"
        pause["lesson_status"] = "in_progress"
        pause["concepts_covered"] = ["Illustrative concept demonstrated"]
        pause["assessment_evidence"] = ["Illustrative observed answer."]
        pause["next_teaching_action"] = "Resume the illustrative unnumbered activity."
        (self.tmp / "CURRICULUM_PAUSE_STATE.json").write_text(
            json.dumps(pause, indent=2) + "\n", encoding="utf-8"
        )
        master_before = self._master()
        retention_before = (self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        log_before = (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        lesson_before = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            activity_completion=_activity_completion(),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 0)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)

        stored_pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        stored_lesson = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        history = self._history()
        titles = [item["activity_title"] for item in history["activities"]]
        self.assertFalse(stored_pause["paused"])
        self.assertIn("Illustrative unnumbered activity", titles)
        self.assertEqual(stored_lesson["last_lesson_id"], lesson_before["last_lesson_id"])
        self.assertEqual(stored_lesson["last_lesson_id"], "1.6.3.6")
        self.assertEqual(self._master(), master_before)
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())
        self.assertEqual((self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8"), retention_before)
        self.assertEqual((self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8"), log_before)

        data = progress.build_progress()
        self.assertEqual(data["current_activity_display"], "None active")
        self.assertEqual(data["last_completed_activity_title"], "Illustrative unnumbered activity")
        self.assertEqual(data["last_completed_activity_assessment"], "6/6 (Strong)")
        compact = gcc.build_session_context()
        self.assertIn("| **Current learning activity** | None active |", compact)
        self.assertIn("| **Last completed learning activity** | Illustrative unnumbered activity |", compact)
        self.assertIn("6/6 (Strong)", compact)
        prompt = data["resume_prompt"]
        self.assertIn("Last completed numbered lesson: 1.6.3.6 Class Inheritance Using extends.", prompt)
        self.assertIn("Last completed learning activity: Illustrative unnumbered activity.", prompt)
        self.assertIn("Current learning activity: None active.", prompt)
        self.assertIn("There is no active pause.", prompt)
        self.assertNotIn("1.6.3.7", prompt)

        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        history_again = self._history()
        self.assertEqual(
            [item["activity_title"] for item in history_again["activities"]].count(
                "Illustrative unnumbered activity"
            ),
            1,
        )

    def test_history_write_failure_does_not_clear_pause(self) -> None:
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        pause["paused"] = True
        pause["checkpoint_type"] = "PAUSE"
        pause["lesson_id"] = None
        pause["lesson_title"] = "Illustrative unnumbered activity"
        pause["lesson_status"] = "in_progress"
        pause["next_teaching_action"] = "Resume the illustrative unnumbered activity."
        (self.tmp / "CURRICULUM_PAUSE_STATE.json").write_text(
            json.dumps(pause, indent=2) + "\n", encoding="utf-8"
        )
        (self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").write_text("{not-json", encoding="utf-8")
        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            activity_completion=_activity_completion(),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 1)
        stored_pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertTrue(stored_pause["paused"])
        self.assertEqual(stored_pause["lesson_title"], "Illustrative unnumbered activity")

    def test_malformed_activity_records_are_rejected(self) -> None:
        leaves = cr.parse_master_leaves()
        missing_title = _activity_completion()
        del missing_title["activity_title"]
        self.assertTrue(activity.validate_activity_completion(missing_title, leaves, "1.6.3"))
        official_title = _activity_completion(activity_title="1.6.3.7")
        self.assertTrue(activity.validate_activity_completion(official_title, leaves, "1.6.3"))
        extra = _activity_completion(module_id="1.6.3")
        self.assertTrue(activity.validate_activity_completion(extra, leaves, "1.6.3"))
        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            activity_completion=_activity_completion(activity_title="1.6.3.7"),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload), check_only=True), 1)
        review = checkpoint_fixtures._checkpoint(
            "REVIEW",
            assessments=[
                {
                    "topic_id": "1.2",
                    "reviewed_at": "2026-12-22",
                    "recall": 2,
                    "technical_reasoning": 2,
                    "practical_application": 2,
                }
            ],
            activity_completion=_activity_completion(),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(review), check_only=True), 1)

    def test_existing_checkpoint_types_remain_compatible(self) -> None:
        examples = checkpoint.illustrative_checkpoint_examples()
        for name, payload in examples.items():
            self.assertEqual(checkpoint.validate_checkpoint(payload), [], msg=name)
        numbered = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="completed"),
        )
        self.assertEqual(checkpoint.validate_checkpoint(numbered), [])
        pause = checkpoint_fixtures._checkpoint(
            "PAUSE",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="in_progress"),
            pause_context=checkpoint_fixtures._pause(),
        )
        self.assertEqual(checkpoint.validate_checkpoint(pause), [])

    def test_history_survives_starting_another_lesson(self) -> None:
        before = self._history()
        payload = checkpoint_fixtures._checkpoint(
            "PAUSE",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="in_progress"),
            pause_context=checkpoint_fixtures._pause(),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 0)
        after = self._history()
        self.assertEqual(after, before)
        self.assertTrue(
            any(
                item["activity_title"] == "Static Methods and Static Properties"
                for item in after["activities"]
            )
        )
        compact = gcc.build_session_context()
        self.assertIn("Static Methods and Static Properties", compact)
        self.assertNotIn("1.6.3.7", compact)

    def test_generated_examples_do_not_invent_official_ids(self) -> None:
        examples = checkpoint.illustrative_checkpoint_examples()
        completion = examples["COMPLETION"]
        self.assertIn("activity_completion", completion)
        self.assertEqual(checkpoint.validate_checkpoint(completion), [])
        title = completion["activity_completion"]["activity_title"]
        self.assertFalse(activity.looks_like_official_lesson_id(title))
        history = activity.record_from_completion(completion["activity_completion"])
        self.assertTrue(history["activity_id"].startswith("act-"))
        self.assertFalse(activity.looks_like_official_lesson_id(history["activity_id"]))


if __name__ == "__main__":
    unittest.main()
