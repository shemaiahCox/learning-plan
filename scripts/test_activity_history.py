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
        live_master = (fixtures.REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("`1.6.3.7` Class declarations and constructors", live_master)
        self.assertIn("[x]    | `1.6.3.7`", live_master)
        self.assertIn("[x]    | `1.6.3.8`", live_master)
        self.assertIn("[x]    | `1.6.3.9`", live_master)
        self.assertIn("[x]    | `1.6.3` Classes", live_master)
        self.assertIn("[ ]    | `1.6.3.9`", self._master())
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
            lesson_progress=checkpoint_fixtures._lesson(
                last_lesson_id="1.6.3.8",
                last_lesson_title="Instance methods and public fields",
                last_lesson_status="completed",
            ),
            activity_completion=_activity_completion(completion_date="2026-12-27"),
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
        self.assertEqual(stored_lesson["last_lesson_id"], "1.6.3.8")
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
        self.assertIn("Stopped after `1.6.3.8` Instance methods and public fields", prompt)
        self.assertIn("1.6.3.9 Getters, setters, and private fields", prompt)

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
        self.assertIn("| [x] | `1.6.3.7` | Class declarations and constructors |", compact)
        self.assertIn("| [x] | `1.6.3.8` | Instance methods and public fields |", compact)
        self.assertIn("| [ ] | `1.6.3.9` | Getters, setters, and private fields |", compact)
        self.assertIn("`1.6.3.6` Class Inheritance Using extends (in progress)", compact)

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

    def _import_activity(self, **overrides: object) -> None:
        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            lesson_progress=checkpoint_fixtures._lesson(
                last_lesson_id="1.6.3.8",
                last_lesson_title="Instance methods and public fields",
                last_lesson_status="completed",
            ),
            activity_completion=_activity_completion(**overrides),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 0)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)

    def test_a_new_activity_becomes_latest_completed(self) -> None:
        self._import_activity(
            activity_title="Latest recorded activity",
            completion_date="2026-12-27",
        )
        latest = activity.last_completed(self._history())
        self.assertIsNotNone(latest)
        self.assertEqual(latest["activity_title"], "Latest recorded activity")
        compact = gcc.build_session_context()
        self.assertIn("| **Last completed learning activity** | Latest recorded activity |", compact)

    def test_b_session_context_lists_three_most_recent_activities(self) -> None:
        history = {
            "activities": [
                activity.record_from_completion(
                    _activity_completion(activity_title="Older activity", completion_date="2026-12-20")
                ),
                activity.record_from_completion(
                    _activity_completion(activity_title="Middle activity", completion_date="2026-12-21")
                ),
                activity.record_from_completion(
                    _activity_completion(activity_title="Newer activity", completion_date="2026-12-22")
                ),
                activity.record_from_completion(
                    _activity_completion(activity_title="Newest activity", completion_date="2026-12-23")
                ),
            ]
        }
        (self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").write_text(
            json.dumps(history, indent=2) + "\n", encoding="utf-8"
        )
        compact = gcc.build_session_context()
        recent = compact.split("### Recently completed learning activities", 1)[1].split("---", 1)[0]
        self.assertIn("Newest activity", recent)
        self.assertIn("Newer activity", recent)
        self.assertIn("Middle activity", recent)
        self.assertNotIn("Older activity", recent)
        self.assertIn("completed", recent)
        self.assertIn("6/6 (Strong)", recent)
        self.assertIn("Concepts:", recent)

    def test_c_same_date_activities_use_stable_history_order(self) -> None:
        first = activity.record_from_completion(
            _activity_completion(activity_title="Same day first", completion_date="2026-12-26")
        )
        second = activity.record_from_completion(
            _activity_completion(activity_title="Same day second", completion_date="2026-12-26")
        )
        history = {"activities": [first, second]}
        ordered = activity.recent_completed(3, history)
        self.assertEqual(
            [item["activity_title"] for item in ordered],
            ["Same day second", "Same day first"],
        )
        self.assertEqual(
            [item["activity_title"] for item in activity.recent_completed(3, history)],
            [item["activity_title"] for item in ordered],
        )

    def test_d_later_completion_preserves_historical_activities(self) -> None:
        before = [item["activity_title"] for item in self._history()["activities"]]
        self._import_activity(activity_title="Follow-on activity", completion_date="2026-12-27")
        after = [item["activity_title"] for item in self._history()["activities"]]
        for title in before:
            self.assertIn(title, after)
        self.assertIn("Follow-on activity", after)

    def test_e_reimport_does_not_duplicate_activity_history(self) -> None:
        self._import_activity(activity_title="Repeatable activity")
        first = self._history()
        self._import_activity(activity_title="Repeatable activity")
        second = self._history()
        titles = [item["activity_title"] for item in second["activities"]]
        self.assertEqual(titles.count("Repeatable activity"), 1)
        self.assertEqual(len(second["activities"]), len(first["activities"]))

    def test_f_unnumbered_activity_does_not_change_numbered_lesson(self) -> None:
        before = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self._import_activity(activity_title="Lesson-preserving activity")
        after = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(after["last_lesson_id"], before["last_lesson_id"])
        self.assertEqual(after["last_lesson_id"], "1.6.3.8")
        self.assertEqual(after["last_lesson_title"], "Instance methods and public fields")

    def test_g_unnumbered_activity_does_not_complete_parent_leaf(self) -> None:
        self._import_activity(activity_title="Leaf-preserving activity")
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())
        self.assertNotIn("[x]    | `1.6.3` Classes", self._master())

    def test_h_next_official_lesson_stays_undetermined(self) -> None:
        self._import_activity(activity_title="Undetermined-next activity")
        lesson = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["next_lesson_id"], "1.6.3.9")
        self.assertEqual(lesson["next_lesson_title"], "Getters, setters, and private fields")
        self.assertEqual(lesson["next_lesson_status"], "not_started")
        compact = gcc.build_session_context()
        self.assertIn("| **Next official lesson** | `1.6.3.9` Getters, setters, and private fields |", compact)
        self.assertIn("[ ] | `1.6.3.9`", compact)

    def test_i_both_contexts_reflect_activity_history(self) -> None:
        self._import_activity(activity_title="Shared context activity", completion_date="2026-12-27")
        compact = gcc.build_session_context()
        full = gcc.build_context()
        latest = activity.last_completed(self._history())
        self.assertIsNotNone(latest)
        for text in (compact, full):
            self.assertIn(latest["activity_title"], text)
            self.assertIn(latest["completion_date"], text)
            self.assertIn("Shared context activity", text)

    def test_j_missing_optional_scores_are_not_invented(self) -> None:
        payload = _activity_completion(activity_title="Unscored activity")
        del payload["recall"]
        del payload["technical_reasoning"]
        del payload["practical_application"]
        checkpoint_payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            activity_completion=payload,
        )
        path = self._write(checkpoint_payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        record = next(
            item
            for item in self._history()["activities"]
            if item["activity_title"] == "Unscored activity"
        )
        self.assertIsNone(record["recall"])
        self.assertIsNone(record["technical_reasoning"])
        self.assertIsNone(record["practical_application"])
        self.assertIsNone(record["total"])
        self.assertEqual(activity.assessment_display(record), "Not fully scored")
        compact = gcc.build_session_context()
        self.assertIn("Unscored activity", compact)
        self.assertIn("Not fully scored", compact)
        self.assertNotIn("Unscored activity — `1.6.3` Classes — 2026-12-23 — completed — 6/6 (Strong)", compact)

    def test_k_successful_import_regenerates_both_contexts(self) -> None:
        self._import_activity(activity_title="Regenerated context activity", completion_date="2026-12-27")
        compact = (self.tmp / "COPILOT_SESSION_CONTEXT.md").read_text(encoding="utf-8")
        full = (self.tmp / "COPILOT_LEARNING_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("Regenerated context activity", compact)
        self.assertIn("Regenerated context activity", full)
        self.assertIn("| **Last completed learning activity** | Regenerated context activity |", compact)

    def test_l_invalid_checkpoint_does_not_partially_modify_state(self) -> None:
        history_before = (self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8")
        lesson_before = (self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8")
        pause_before = (self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8")
        master_before = self._master()
        log_before = (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            activity_completion=_activity_completion(activity_title="1.6.3.7"),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path, check_only=True), 1)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 1)
        self.assertEqual(
            (self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"),
            history_before,
        )
        self.assertEqual(
            (self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"),
            lesson_before,
        )
        self.assertEqual(
            (self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"),
            pause_before,
        )
        self.assertEqual(self._master(), master_before)
        self.assertEqual((self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8"), log_before)

    def test_m_pause_resume_behaviour_is_unchanged(self) -> None:
        payload = checkpoint_fixtures._checkpoint(
            "PAUSE",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="in_progress"),
            pause_context=checkpoint_fixtures._pause(),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        lesson = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertTrue(pause["paused"])
        self.assertEqual(pause["lesson_id"], "1.6.3.6")
        self.assertEqual(pause["unanswered_exercises"], ["Predict the output of a subclass constructor"])
        self.assertEqual(lesson["last_lesson_id"], "1.6.3.6")
        self.assertIn("[ ]    | `1.6.3` Classes", self._master())
        compact = gcc.build_session_context()
        self.assertIn("| **Paused** | yes |", compact)


class LiveActivityHistoryTests(unittest.TestCase):
    def test_live_recent_three_match_authoritative_history(self) -> None:
        history = activity.load_history()
        recent = activity.recent_completed(3, history)
        compact = gcc.build_session_context()
        full = gcc.build_context()
        latest = activity.last_completed(history)
        self.assertIsNotNone(latest)
        self.assertEqual(recent[0]["activity_title"], latest["activity_title"])
        for text in (compact, full):
            self.assertIn(f"| **Last completed learning activity** | {latest['activity_title']} |", text)
            section = text.split("### Recently completed learning activities", 1)[1].split("---", 1)[0]
            for record in recent:
                self.assertIn(record["activity_title"], section)
                self.assertIn(record["completion_date"], section)
        getters = [
            item
            for item in history["activities"]
            if item["activity_title"] == "Getters, Setters and Private Fields"
        ]
        self.assertEqual(len(getters), 1)
        self.assertEqual(getters[0]["completion_date"], "2026-12-26")
        self.assertEqual(getters[0]["total"], 6)


if __name__ == "__main__":
    unittest.main()
