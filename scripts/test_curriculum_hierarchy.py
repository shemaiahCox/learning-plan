#!/usr/bin/env python3
"""Stage 1 tests for official Master Index subtopics and next-lesson selection."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import curriculum_hierarchy as hierarchy
import curriculum_retention as cr
import generate_copilot_context as gcc

REPO = Path(__file__).resolve().parent.parent


class HierarchyFoundationTests(unittest.TestCase):
    def test_existing_master_index_leaves_remain_valid(self) -> None:
        leaves = cr.parse_master_leaves()
        self.assertIn("1.6.3", leaves)
        self.assertEqual(leaves["1.6.3"], "Classes")
        self.assertIn("1.1", leaves)
        self.assertIn("11.18", leaves)
        self.assertIn("12.1", leaves)
        self.assertIn("12.16", leaves)
        self.assertNotIn("1.6", leaves)
        self.assertNotIn("1.5", leaves)
        self.assertEqual(len(cr.parse_master_completed()), 11)
        self.assertEqual(cr.parse_master_progress_count(), 11)

    def test_hierarchical_subtopics_are_parsed(self) -> None:
        subtopics = hierarchy.parse_master_subtopics()
        self.assertIn("1.6.3.6", subtopics)
        item = subtopics["1.6.3.6"]
        self.assertEqual(item["title"], "Class Inheritance Using extends")
        self.assertEqual(item["parent_id"], "1.6.3")
        self.assertTrue(item["completed"])
        self.assertNotIn("1.6.3.6", cr.parse_master_leaves())
        index = gcc.parse_master_index()
        topic = next(t for t in index.topics if t.topic_id == "1.6.3.6")
        self.assertTrue(topic.is_subtopic)
        self.assertFalse(topic.is_leaf)
        parent = gcc.find_leaf(index, "1.6.3")
        self.assertIsNotNone(parent)
        assert parent is not None
        self.assertTrue(parent.is_leaf)
        self.assertTrue(parent.completed)

    def test_parent_grouping_ids_remain_non_assessable(self) -> None:
        errors = cr.validate_lesson_progress(
            {
                "lesson_progress": {
                    "module_id": "1.6",
                    "last_lesson_id": "1.6.3.6",
                    "last_lesson_title": "Class Inheritance Using extends",
                    "last_lesson_status": "completed",
                    "next_lesson_id": None,
                    "next_lesson_title": None,
                    "next_lesson_status": "not_determined",
                    "last_session_date": "2026-12-26",
                }
            },
            cr.parse_master_leaves(),
        )
        self.assertTrue(any("Master Index leaf" in err for err in errors))
        self.assertNotIn("1.6", cr.parse_master_completed())

    def test_subtopics_are_excluded_from_retention(self) -> None:
        tracker = cr.parse_tracker()
        self.assertNotIn("1.6.3.6", tracker)
        self.assertEqual(len(tracker), 11)
        self.assertIn("1.6.3", tracker)
        self.assertEqual(tracker["1.6.3"].mastery, "not_assessed")
        completed = cr.parse_master_completed()
        self.assertNotIn("1.6.3.6", completed)

    def test_historical_lesson_ids_remain_unchanged(self) -> None:
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["last_lesson_id"], "1.6.3.11")
        self.assertEqual(lesson["last_lesson_title"], "Method overriding and super")
        self.assertEqual(lesson["current_module_id"], "1.6.4")
        self.assertEqual(lesson["next_lesson_id"], "1.6.4.1")
        self.assertEqual(lesson["next_lesson_status"], "not_started")
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("`1.6.3.6` Class Inheritance Using extends", master)
        self.assertNotIn("`1.6.3.1`", master)
        self.assertIn("`1.6.3.7` Class declarations and constructors", master)
        self.assertIn("[x]    | `1.6.3.7`", master)
        self.assertIn("[x]    | `1.6.3.8`", master)
        self.assertIn("[x]    | `1.6.3.9`", master)
        self.assertIn("[x]    | `1.6.3` Classes", master)
        self.assertIn("[ ]    | `1.6.4` Inheritance", master)

    def test_next_incomplete_official_subtopic_is_identified(self) -> None:
        sample = """
| [ ] | `1.6.3` Classes | — | — |
| [x] | `1.6.3.6` Class Inheritance Using extends | done | — |
| [x] | `1.6.3.7` Class declarations and constructors | done | — |
| [ ] | `1.6.3.8` Instance methods and public fields | — | — |
| [ ] | `1.6.4` Inheritance | — | — |
"""
        nxt = hierarchy.next_incomplete_subtopic("1.6.3", sample)
        self.assertIsNotNone(nxt)
        assert nxt is not None
        self.assertEqual(nxt["topic_id"], "1.6.3.8")
        self.assertEqual(nxt["title"], "Instance methods and public fields")
        next_id, next_title, status = hierarchy.next_lesson_from_hierarchy(
            "1.6.3", last_lesson_status="completed", text=sample
        )
        self.assertEqual(next_id, "1.6.3.8")
        self.assertEqual(next_title, "Instance methods and public fields")
        self.assertEqual(status, "not_started")

    def test_unknown_next_lesson_remains_null(self) -> None:
        next_id, next_title, status = hierarchy.next_lesson_from_hierarchy(
            "1.6.3", last_lesson_status="completed"
        )
        self.assertIsNone(next_id)
        self.assertIsNone(next_title)
        self.assertEqual(status, "not_determined")
        self.assertIsNone(hierarchy.parent_pending_message("1.6.3"))

    def test_invented_subtopic_id_is_rejected(self) -> None:
        errors = cr.validate_lesson_progress(
            {
                "lesson_progress": {
                    "module_id": "1.6.3",
                    "last_lesson_id": "1.6.3.6",
                    "last_lesson_title": "Class Inheritance Using extends",
                    "last_lesson_status": "completed",
                    "next_lesson_id": "1.6.3.12",
                    "next_lesson_title": "Invented Next Lesson",
                    "next_lesson_status": "not_started",
                    "last_session_date": "2026-12-26",
                }
            },
            cr.parse_master_leaves(),
        )
        self.assertTrue(errors)

    def test_parent_completion_requires_recorded_subtopics(self) -> None:
        sample = """
| [ ] | `1.6.3` Classes | — | — |
| [ ] | `1.6.3.6` Class Inheritance Using extends | — | — |
"""
        errors = hierarchy.parent_completion_errors(
            "1.6.3",
            evidence="Demonstrated class understanding.",
            text=sample,
        )
        self.assertTrue(any("1.6.3.6" in err for err in errors))
        ready = hierarchy.parent_completion_errors(
            "1.6.3",
            evidence="Demonstrated class understanding.",
        )
        self.assertEqual(ready, [])


class HierarchyWorkflowTests(unittest.TestCase):
    def test_unnumbered_activities_remain_separate(self) -> None:
        import curriculum_activity as activity

        history = activity.load_history()
        titles = [item["activity_title"] for item in history["activities"]]
        self.assertIn("Getters, Setters and Private Fields", titles)
        self.assertIn("JavaScript Classes Practical Challenge", titles)
        self.assertIn("Static Methods and Static Properties", titles)
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertNotIn("Getters, Setters and Private Fields", master)
        self.assertEqual(len(history["activities"]), len({item["activity_id"] for item in history["activities"]}))

    def test_recent_three_activities_are_newest_first(self) -> None:
        import curriculum_activity as activity
        import generate_copilot_context as gcc

        recent = activity.recent_completed(3)
        self.assertEqual(len(recent), 3)
        dates = [item["completion_date"] for item in recent]
        self.assertEqual(dates, sorted(dates, reverse=True))
        compact = gcc.build_session_context()
        for item in recent:
            self.assertIn(item["activity_title"], compact)
        last = activity.last_completed()
        self.assertIsNotNone(last)
        assert last is not None
        self.assertEqual(recent[0]["activity_title"], last["activity_title"])

    def test_retention_history_files_are_unchanged_by_hierarchy_parse(self) -> None:
        retention = (REPO / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        log = (REPO / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        self.assertIn("| `1.6.2` | Constructors | strong |", retention)
        self.assertNotIn("`1.6.3.6`", retention)
        tracker = retention.split("## Tracker", 1)[1].split("## Due for review", 1)[0]
        self.assertIn("| `1.6.3` | Classes | not_assessed |", tracker)
        self.assertNotIn("`1.6.3.6`", tracker)
        self.assertNotIn("`1.6.3.9`", tracker)
        self.assertIn("## 2026-12-26", log)

    def test_missing_assessment_dimensions_do_not_fabricate_totals(self) -> None:
        import curriculum_activity as activity

        display = activity.assessment_display({"recall": 2, "technical_reasoning": None, "practical_application": None})
        self.assertEqual(display, "Not fully scored")


class HierarchyCheckpointTests(unittest.TestCase):
    def setUp(self) -> None:
        import test_copilot_context as fixtures

        self.fixture = fixtures._PatchedRepoTest()
        self.fixture.setUp()
        self.tmp = self.fixture.tmp

    def tearDown(self) -> None:
        self.fixture.tearDown()

    def _write(self, payload: dict) -> Path:
        path = self.tmp / "checkpoint.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def test_subtopic_completion_does_not_complete_parent_leaf(self) -> None:
        import curriculum_checkpoint as checkpoint
        import test_checkpoint as checkpoint_fixtures

        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="completed"),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 0)
        master = (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("[ ]    | `1.6.3` Classes", master)
        self.assertIn("[x]    | `1.6.3.6` Class Inheritance Using extends", master)
        self.assertNotIn("1.6.3", cr.parse_master_completed())

    def test_parent_completion_requires_evidence_and_subtopics(self) -> None:
        import curriculum_checkpoint as checkpoint
        import test_checkpoint as checkpoint_fixtures

        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8")
        master_path.write_text(
            master.replace(
                "| [x]    | `1.6.3.6` Class Inheritance Using extends |",
                "| [ ]    | `1.6.3.6` Class Inheritance Using extends |",
            ),
            encoding="utf-8",
        )
        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            completion=checkpoint_fixtures._completion(
                mark_complete=True,
                summary="A class defines a constructor and methods for its instances.",
            ),
            lesson_progress=checkpoint_fixtures._lesson(
                last_lesson_id="1.6.3",
                last_lesson_title="Classes",
                last_lesson_status="completed",
            ),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload), check_only=True), 1)
        self.assertIn("[ ]    | `1.6.3` Classes", master_path.read_text(encoding="utf-8"))

    def test_reimport_does_not_duplicate_activities(self) -> None:
        import curriculum_activity as activity
        import curriculum_checkpoint as checkpoint
        import test_checkpoint as checkpoint_fixtures

        before = activity.load_history()
        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="completed"),
        )
        path = self._write(payload)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        after = activity.load_history()
        self.assertEqual(len(after["activities"]), len(before["activities"]))

    def test_contexts_regenerate_after_checkpoint(self) -> None:
        import curriculum_checkpoint as checkpoint
        import test_checkpoint as checkpoint_fixtures

        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="completed"),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 0)
        compact = (self.tmp / "COPILOT_SESSION_CONTEXT.md").read_text(encoding="utf-8")
        full = (self.tmp / "COPILOT_LEARNING_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("Getters, Setters and Private Fields", compact)
        self.assertIn("## Official numbered subtopics", compact)
        self.assertIn("## Official numbered subtopics", full)
        self.assertIn("1.6.3.6", compact)

    def test_pause_and_resume_remain_compatible(self) -> None:
        import curriculum_checkpoint as checkpoint
        import test_checkpoint as checkpoint_fixtures

        payload = checkpoint_fixtures._checkpoint(
            "PAUSE",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="in_progress"),
            pause_context=checkpoint_fixtures._pause(),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 0)
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertTrue(pause["paused"])
        self.assertEqual(pause["lesson_id"], "1.6.3.6")
        compact = (self.tmp / "COPILOT_SESSION_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("Paused at `1.6.3.6` Class Inheritance Using extends", compact)

    def test_existing_option_b_checkpoint_remains_valid(self) -> None:
        import curriculum_checkpoint as checkpoint
        import test_checkpoint as checkpoint_fixtures

        payload = checkpoint_fixtures._checkpoint(
            "REVIEW",
            assessments=[
                {
                    "topic_id": "1.2",
                    "reviewed_at": "2026-12-22",
                    "recall": 2,
                    "technical_reasoning": 2,
                    "practical_application": 2,
                    "source": "copilot",
                    "notes": "Compatibility check.",
                }
            ],
        )
        self.assertEqual(checkpoint.validate_checkpoint(payload), [])

    def test_invalid_checkpoint_does_not_partially_modify_state(self) -> None:
        import curriculum_checkpoint as checkpoint
        import test_checkpoint as checkpoint_fixtures

        before = {
            name: (self.tmp / name).read_text(encoding="utf-8")
            for name in (
                "Curriculum-Master-Index.md",
                "CURRICULUM_LESSON_STATE.json",
                "CURRICULUM_ACTIVITY_HISTORY.json",
                "CURRICULUM_RETENTION.md",
                "CURRICULUM_REVIEW_LOG.md",
            )
        }
        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            completion=checkpoint_fixtures._completion(topic_id="1.6"),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 1)
        for name, text in before.items():
            self.assertEqual((self.tmp / name).read_text(encoding="utf-8"), text)

    def test_historical_completion_records_remain_unchanged(self) -> None:
        lesson = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["last_lesson_id"], "1.6.3.8")
        self.assertEqual(lesson["last_lesson_title"], "Instance methods and public fields")
        self.assertEqual(lesson["last_lesson_status"], "completed")
        self.assertEqual(lesson["next_lesson_id"], "1.6.3.9")
        master = (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("[x]    | `1.6.2` Constructors", master)
        self.assertIn("[ ]    | `1.6.3` Classes", master)


if __name__ == "__main__":
    unittest.main()
