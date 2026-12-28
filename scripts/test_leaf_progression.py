#!/usr/bin/env python3
"""Tests for safe automatic progression between completed Master Index leaves."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import curriculum_hierarchy as hierarchy
import curriculum_prerequisites as prereq
import curriculum_retention as cr
import generate_copilot_context as gcc
import learning_progress as progress
import test_copilot_context as fixtures

REPO = Path(__file__).resolve().parent.parent


class LiveCompletedLeafTransitionTests(unittest.TestCase):
    def test_live_continuation_advanced_from_classes_to_inheritance(self) -> None:
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["current_module_id"], "1.6.4")
        self.assertEqual(lesson["current_module_title"], "Inheritance")
        self.assertEqual(lesson["last_lesson_id"], "1.6.3.11")
        self.assertEqual(lesson["last_lesson_title"], "Method overriding and super")
        self.assertEqual(lesson["last_lesson_status"], "completed")
        self.assertEqual(lesson["next_lesson_id"], "1.6.4.1")
        self.assertEqual(lesson["next_lesson_title"], "Inheritance models and composition")
        self.assertEqual(lesson["next_lesson_status"], "not_started")
        self.assertFalse(hierarchy.parse_master_subtopics()["1.6.4.1"]["completed"])
        self.assertEqual(prereq.unmet_required("1.6.4.1"), [])
        pause = json.loads((REPO / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertFalse(pause["paused"])
        self.assertEqual(pause["lesson_id"], "1.6.3.11")
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("[x]    | `1.6.3` Classes", master)
        self.assertIn("[ ]    | `1.6.4` Inheritance", master)
        self.assertIn("[ ]    | `1.6.4.1` Inheritance models and composition", master)


class IsolatedLeafProgressionTests(fixtures._PatchedRepoTest):
    def _lesson(self) -> dict:
        return json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))

    def _write_lesson(self, **overrides: object) -> None:
        record = self._lesson()
        record.update(overrides)
        (self.tmp / "CURRICULUM_LESSON_STATE.json").write_text(
            json.dumps(record, indent=2) + "\n", encoding="utf-8"
        )

    def _complete_classes_fixture(self) -> None:
        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8")
        replacements = (
            ("**Progress:** 10 topics completed", "**Progress:** 11 topics completed"),
            ("| **Current module** | `1.6.3` Classes |", "| **Current module** | `1.6.4` Inheritance |"),
            ("| **Next module** | `1.6.3` Classes |", "| **Next module** | `1.6.4` Inheritance |"),
            ("| **Last completed module** | `1.6.2` Constructors |", "| **Last completed module** | `1.6.3` Classes |"),
            (
                "| [ ]    | `1.6.3` Classes                  | —                                                                    | —       |",
                "| [x]    | `1.6.3` Classes                  | Classes combine constructors, methods, accessors, static members, and inheritance with super.                                                                    | —       |",
            ),
            (
                "| [ ]    | `1.6.3.9` Getters, setters, and private fields | —                                                              | —       |",
                "| [x]    | `1.6.3.9` Getters, setters, and private fields | Getters and setters control access; `#` fields stay private to the class. | —       |",
            ),
            (
                "| [ ]    | `1.6.3.10` Static methods and static properties | —                                                             | —       |",
                "| [x]    | `1.6.3.10` Static methods and static properties | Static methods and properties belong to the class, not each instance. | —       |",
            ),
            (
                "| [ ]    | `1.6.3.11` Method overriding and super | —                                                                  | —       |",
                "| [x]    | `1.6.3.11` Method overriding and super | Overridden methods replace inherited behaviour; `super` calls the parent. | —       |",
            ),
        )
        for old, new in replacements:
            master = master.replace(old, new)
        master_path.write_text(master, encoding="utf-8")
        self._write_lesson(
            current_module_id="1.6.3",
            current_module_title="Classes",
            last_lesson_id="1.6.3.11",
            last_lesson_title="Method overriding and super",
            last_lesson_status="completed",
            next_lesson_id=None,
            next_lesson_title=None,
            next_lesson_status="not_determined",
        )
        pause_path = self.tmp / "CURRICULUM_PAUSE_STATE.json"
        pause = json.loads(pause_path.read_text(encoding="utf-8"))
        pause["paused"] = False
        pause["lesson_id"] = "1.6.3.11"
        pause["lesson_title"] = "Method overriding and super"
        pause["lesson_status"] = "completed"
        pause_path.write_text(json.dumps(pause, indent=2) + "\n", encoding="utf-8")
        retention_path = self.tmp / "CURRICULUM_RETENTION.md"
        retention = retention_path.read_text(encoding="utf-8")
        retention = retention.replace(
            "**Tracked topics:** 10 (completed leaf topics from Master Index)",
            "**Tracked topics:** 11 (completed leaf topics from Master Index)",
        )
        if "| `1.6.3` | Classes | not_assessed |" not in retention:
            retention = retention.replace(
                "| `1.6.2` | Constructors | strong | 2026-12-23 | 2026-12-30 | 1 | 2 | 2 | 2 | 6 |\n",
                "| `1.6.2` | Constructors | strong | 2026-12-23 | 2026-12-30 | 1 | 2 | 2 | 2 | 6 |\n"
                "| `1.6.3` | Classes | not_assessed | — | — | 0 | — | — | — | — |\n",
            )
        retention_path.write_text(retention, encoding="utf-8")

    def test_completed_leaf_advances_to_next_leaf(self) -> None:
        self._complete_classes_fixture()
        before_master = (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        before_retention = (self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        before_log = (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        before_history = (self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8")
        payload = {
            "lesson_progress": {
                "module_id": "1.6.3",
                "last_lesson_id": "1.6.3.11",
                "last_lesson_title": "Method overriding and super",
                "last_lesson_status": "completed",
                "next_lesson_id": None,
                "next_lesson_title": None,
                "next_lesson_status": "not_determined",
                "last_session_date": "2026-12-28",
            }
        }
        path = self.tmp / "lesson.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        self.assertEqual(cr.cmd_lesson(path), 0)
        stored = self._lesson()
        self.assertEqual(stored["current_module_id"], "1.6.4")
        self.assertEqual(stored["last_lesson_id"], "1.6.3.11")
        self.assertEqual(stored["next_lesson_id"], "1.6.4.1")
        self.assertEqual(stored["next_lesson_status"], "not_started")
        self.assertEqual((self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8"), before_master)
        self.assertEqual((self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8"), before_retention)
        self.assertEqual((self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8"), before_log)
        self.assertEqual((self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"), before_history)
        self.assertIn("[ ]    | `1.6.4.1`", before_master)
        compact = gcc.build_session_context()
        self.assertIn("| **Next official lesson** | `1.6.4.1` Inheritance models and composition |", compact)

    def test_incomplete_current_leaf_does_not_advance(self) -> None:
        stored_before = self._lesson()
        refreshed = hierarchy.refresh_lesson_record(stored_before, paused=False)
        self.assertEqual(refreshed["current_module_id"], "1.6.3")
        self.assertEqual(refreshed["next_lesson_id"], "1.6.3.9")
        self.assertNotEqual(refreshed["current_module_id"], "1.6.4")

    def test_missing_next_leaf_preserves_position(self) -> None:
        sample = """
| [x] | `11.18` Data Literacy for AI Systems | done | — |
| [x] | `11.18.1` Data quality for AI systems | done | — |
| [x] | `11.18.2` Evaluating AI claims with data | done | — |
"""
        record = {
            "current_module_id": "11.18",
            "current_module_title": "Data Literacy for AI Systems",
            "last_lesson_id": "11.18.2",
            "last_lesson_title": "Evaluating AI claims with data",
            "last_lesson_status": "completed",
            "next_lesson_id": None,
            "next_lesson_title": None,
            "next_lesson_status": "not_determined",
            "last_session_date": "2026-12-28",
        }
        transition = hierarchy.completed_leaf_transition("11.18", sample)
        self.assertEqual(transition["reason"], "missing_next_leaf")
        refreshed = hierarchy.refresh_lesson_record(record, sample, paused=False)
        self.assertEqual(refreshed["current_module_id"], "11.18")
        self.assertEqual(refreshed["last_lesson_id"], "11.18.2")
        self.assertIsNone(refreshed["next_lesson_id"])

    def test_missing_official_subtopics_do_not_invent_ids(self) -> None:
        sample = """
| [x] | `1.6.3` Classes | done | — |
| [x] | `1.6.3.11` Method overriding and super | done | — |
| [ ] | `1.6.4` Inheritance | — | — |
"""
        transition = hierarchy.completed_leaf_transition("1.6.3", sample)
        self.assertEqual(transition["reason"], "missing_official_subtopics")
        self.assertIsNone(transition["next_lesson_id"])
        record = {
            "current_module_id": "1.6.3",
            "current_module_title": "Classes",
            "last_lesson_id": "1.6.3.11",
            "last_lesson_title": "Method overriding and super",
            "last_lesson_status": "completed",
            "next_lesson_id": None,
            "next_lesson_title": None,
            "next_lesson_status": "not_determined",
            "last_session_date": "2026-12-28",
        }
        refreshed = hierarchy.refresh_lesson_record(record, sample, paused=False)
        self.assertEqual(refreshed["current_module_id"], "1.6.3")
        self.assertIsNone(refreshed["next_lesson_id"])
        self.assertNotIn("1.6.4.1", json.dumps(refreshed))

    def test_blocked_required_prerequisite_does_not_skip(self) -> None:
        self._complete_classes_fixture()
        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8")
        master_path.write_text(master.replace("| [x]    | `1.6.1`", "| [ ]    | `1.6.1`", 1), encoding="utf-8")
        self.assertEqual(prereq.unmet_required("1.6.4.1"), ["1.6.1"])
        transition = hierarchy.completed_leaf_transition("1.6.3")
        self.assertEqual(transition["reason"], "blocked_required")
        self.assertEqual(transition["blockers"], ["1.6.1"])
        message = hierarchy.blocked_transition_message("1.6.3")
        self.assertIsNotNone(message)
        assert message is not None
        self.assertIn("1.6.4.1", message)
        self.assertIn("1.6.1", message)
        self.assertNotIn("1.6.4.2", message)
        payload = {
            "lesson_progress": {
                "module_id": "1.6.3",
                "last_lesson_id": "1.6.3.11",
                "last_lesson_title": "Method overriding and super",
                "last_lesson_status": "completed",
                "next_lesson_id": None,
                "next_lesson_title": None,
                "next_lesson_status": "not_determined",
                "last_session_date": "2026-12-28",
            }
        }
        path = self.tmp / "lesson.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        self.assertEqual(cr.cmd_lesson(path), 0)
        stored = self._lesson()
        self.assertEqual(stored["current_module_id"], "1.6.3")
        self.assertEqual(stored["last_lesson_id"], "1.6.3.11")
        self.assertIsNone(stored["next_lesson_id"])
        data = progress.build_progress()
        self.assertIn("blocked", data["next_official_lesson_display"].lower())
        self.assertIn("1.6.1", data["next_official_lesson_display"])

    def test_active_pause_does_not_advance(self) -> None:
        self._complete_classes_fixture()
        pause_path = self.tmp / "CURRICULUM_PAUSE_STATE.json"
        pause = json.loads(pause_path.read_text(encoding="utf-8"))
        pause["paused"] = True
        pause["paused_at"] = "2026-12-28"
        pause["checkpoint_type"] = "PAUSE"
        pause["module_id"] = "1.6.3"
        pause["module_title"] = "Classes"
        pause["lesson_id"] = "1.6.3.11"
        pause["lesson_title"] = "Method overriding and super"
        pause["lesson_status"] = "in_progress"
        pause["next_teaching_action"] = "Resume the unfinished Classes exercise."
        pause_path.write_text(json.dumps(pause, indent=2) + "\n", encoding="utf-8")
        record = self._lesson()
        refreshed = hierarchy.refresh_lesson_record(record)
        self.assertEqual(refreshed["current_module_id"], "1.6.3")
        self.assertEqual(refreshed["last_lesson_id"], "1.6.3.11")
        self.assertIsNone(refreshed["next_lesson_id"])
        self.assertTrue(json.loads(pause_path.read_text(encoding="utf-8"))["paused"])

    def test_future_transition_uses_the_same_workflow(self) -> None:
        sample = """
| [x] | `2.1` Big O Notation | done | — |
| [x] | `2.1.1` Time and space complexity | done | — |
| [x] | `2.1.2` Growth classes and practical analysis | done | — |
| [ ] | `2.2` Arrays | — | — |
| [ ] | `2.2.1` Array operations and cost | — | — |
| [ ] | `2.2.2` Iteration, search, and safe mutation | — | — |
"""
        record = {
            "current_module_id": "2.1",
            "current_module_title": "Big O Notation",
            "last_lesson_id": "2.1.2",
            "last_lesson_title": "Growth classes and practical analysis",
            "last_lesson_status": "completed",
            "next_lesson_id": None,
            "next_lesson_title": None,
            "next_lesson_status": "not_determined",
            "last_session_date": "2026-12-28",
        }
        refreshed = hierarchy.refresh_lesson_record(record, sample, paused=False)
        self.assertEqual(refreshed["current_module_id"], "2.2")
        self.assertEqual(refreshed["last_lesson_id"], "2.1.2")
        self.assertEqual(refreshed["next_lesson_id"], "2.2.1")
        self.assertEqual(refreshed["next_lesson_status"], "not_started")


if __name__ == "__main__":
    unittest.main()
