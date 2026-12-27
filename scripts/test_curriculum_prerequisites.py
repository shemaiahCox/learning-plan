#!/usr/bin/env python3
"""Stage 1 prerequisite, Classes integration, and Option B compatibility tests."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import curriculum_hierarchy as hierarchy
import curriculum_prerequisites as prereq
import curriculum_retention as cr
import generate_copilot_context as gcc
import learning_progress as progress

REPO = Path(__file__).resolve().parent.parent

CLASSES_ROWS = (
    ("1.6.3.7", "Class declarations and constructors"),
    ("1.6.3.8", "Instance methods and public fields"),
    ("1.6.3.9", "Getters, setters, and private fields"),
    ("1.6.3.10", "Static methods and static properties"),
    ("1.6.3.11", "Method overriding and super"),
)


def _fixture_spec(lessons: dict) -> dict:
    return {
        "reserved_historical_ids": list(prereq.RESERVED_HISTORICAL_IDS),
        "proposed_new_leaves": ["1.7", "6.11", "6.12", "8.9", "10.6"],
        "documentation_only_reference_ids": ["1.5.2.1"],
        "lessons": lessons,
    }


class PrerequisiteValidatorTests(unittest.TestCase):
    def test_live_stage1_graph_is_valid(self) -> None:
        self.assertEqual(prereq.validate_live(), [])

    def test_direct_subtopic_cycle_is_detected(self) -> None:
        spec = _fixture_spec(
            {
                "9.1.1": {
                    "title": "A",
                    "parent": "9.1",
                    "required": ["9.1.2"],
                    "recommended": [],
                    "preview": [],
                },
                "9.1.2": {
                    "title": "B",
                    "parent": "9.1",
                    "required": ["9.1.1"],
                    "recommended": [],
                    "preview": [],
                },
            }
        )
        errors = prereq.validate_specification(spec, require_master_alignment=False)
        self.assertTrue(any("REQUIRED cycle" in err for err in errors))

    def test_indirect_subtopic_cycle_is_detected(self) -> None:
        spec = _fixture_spec(
            {
                "3.2.1": {
                    "title": "A",
                    "parent": "3.2",
                    "required": ["3.2.2"],
                    "recommended": [],
                    "preview": [],
                },
                "3.2.2": {
                    "title": "B",
                    "parent": "3.2",
                    "required": ["3.2.3"],
                    "recommended": [],
                    "preview": [],
                },
                "3.2.3": {
                    "title": "C",
                    "parent": "3.2",
                    "required": ["3.2.1"],
                    "recommended": [],
                    "preview": [],
                },
            }
        )
        errors = prereq.validate_specification(spec, require_master_alignment=False)
        self.assertTrue(any("REQUIRED cycle" in err for err in errors))

    def test_parent_subtopic_cycle_is_detected(self) -> None:
        spec = _fixture_spec(
            {
                "3.2.2": {
                    "title": "Constraints",
                    "parent": "3.2",
                    "required": ["3.13"],
                    "recommended": [],
                    "preview": [],
                },
                "3.13.1": {
                    "title": "Quality gates",
                    "parent": "3.13",
                    "required": ["3.2"],
                    "recommended": [],
                    "preview": [],
                },
            }
        )
        errors = prereq.detect_required_cycles(spec, require_master_alignment=False)
        self.assertTrue(any("REQUIRED cycle" in err for err in errors))

    def test_missing_required_reference_is_rejected(self) -> None:
        spec = _fixture_spec(
            {
                "1.6.3.7": {
                    "title": "Class declarations and constructors",
                    "parent": "1.6.3",
                    "required": ["3.99.1"],
                    "recommended": [],
                    "preview": [],
                }
            }
        )
        errors = prereq.validate_specification(spec, require_master_alignment=False)
        self.assertTrue(any("3.99.1" in err for err in errors))

    def test_reserved_historical_required_reference_is_rejected(self) -> None:
        spec = _fixture_spec(
            {
                "1.6.3.7": {
                    "title": "Class declarations and constructors",
                    "parent": "1.6.3",
                    "required": ["1.6.3.1"],
                    "recommended": [],
                    "preview": [],
                }
            }
        )
        errors = prereq.validate_specification(spec, require_master_alignment=False)
        self.assertTrue(any("1.6.3.1" in err for err in errors))

    def test_recommended_forward_reference_is_allowed(self) -> None:
        spec = _fixture_spec(
            {
                "1.6.3.7": {
                    "title": "Class declarations and constructors",
                    "parent": "1.6.3",
                    "required": ["1.6.2"],
                    "recommended": ["6.2"],
                    "preview": [],
                }
            }
        )
        errors = prereq.detect_required_cycles(spec, require_master_alignment=False)
        self.assertEqual(errors, [])
        self.assertTrue(prereq.required_satisfied("1.6.3.7"))

    def test_preview_does_not_block_progression(self) -> None:
        spec = prereq.load_spec()
        spec["lessons"]["1.6.3.7"]["preview"] = ["5.8"]
        self.assertEqual(prereq.unmet_required("1.6.3.7", spec), [])
        nxt = hierarchy.next_incomplete_subtopic("1.6.3")
        self.assertIsNotNone(nxt)
        assert nxt is not None
        self.assertEqual(nxt["topic_id"], "1.6.3.9")


class Stage1ClassesIntegrationTests(unittest.TestCase):
    def test_classes_rows_are_official_and_incomplete(self) -> None:
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        subtopics = hierarchy.parse_master_subtopics()
        self.assertIn("1.6.3.6", subtopics)
        self.assertTrue(subtopics["1.6.3.6"]["completed"])
        self.assertEqual(subtopics["1.6.3.6"]["title"], "Class Inheritance Using extends")
        self.assertTrue(subtopics["1.6.3.7"]["completed"])
        self.assertEqual(subtopics["1.6.3.7"]["title"], "Class declarations and constructors")
        self.assertTrue(subtopics["1.6.3.8"]["completed"])
        self.assertEqual(subtopics["1.6.3.8"]["title"], "Instance methods and public fields")
        for topic_id, title in CLASSES_ROWS:
            self.assertIn(topic_id, subtopics)
            self.assertEqual(subtopics[topic_id]["title"], title)
            if topic_id in {"1.6.3.7", "1.6.3.8"}:
                self.assertTrue(subtopics[topic_id]["completed"])
            else:
                self.assertFalse(subtopics[topic_id]["completed"])
            self.assertIn(f"`{topic_id}` {title}", master)
        self.assertIn("[ ]    | `1.6.3` Classes", master)
        self.assertEqual(len(cr.parse_master_leaves()), 114)
        self.assertEqual(len(cr.parse_master_completed()), 10)
        self.assertNotIn("1.6.3", cr.parse_master_completed())

    def test_reserved_ids_remain_unused(self) -> None:
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        for reserved in prereq.RESERVED_HISTORICAL_IDS:
            self.assertNotIn(f"`{reserved}`", master)
            self.assertNotIn(reserved, hierarchy.parse_master_subtopics())

    def test_reference_syllabus_stays_out_of_master_index(self) -> None:
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        for reference_id in prereq.reference_ids():
            self.assertNotIn(f"`{reference_id}`", master)
        self.assertIsNone(hierarchy.next_incomplete_subtopic("1.5.2"))
        self.assertIn("1.5.2", cr.parse_master_completed())

    def test_reference_ids_are_rejected_by_retention(self) -> None:
        leaves = set(cr.parse_master_leaves())
        errors = gcc.validate_assessments_payload(
            {
                "assessments": [
                    {
                        "topic_id": "1.5.2.1",
                        "reviewed_at": "2026-12-26",
                        "recall": 2,
                        "technical_reasoning": 2,
                        "practical_application": 2,
                        "source": "copilot",
                        "notes": "Reference item must not enter retention.",
                    }
                ]
            },
            set(cr.parse_master_completed()),
            leaves,
        )
        self.assertTrue(errors)

    def test_proposed_new_leaves_are_absent(self) -> None:
        leaves = cr.parse_master_leaves()
        for leaf_id in prereq.proposed_new_leaves():
            self.assertNotIn(leaf_id, leaves)

    def test_next_lesson_is_1639_and_later_lessons_stay_blocked_by_order(self) -> None:
        next_id, next_title, status = hierarchy.next_lesson_from_hierarchy(
            "1.6.3", last_lesson_status="completed"
        )
        self.assertEqual(next_id, "1.6.3.9")
        self.assertEqual(next_title, "Getters, setters, and private fields")
        self.assertEqual(status, "not_started")
        self.assertEqual(prereq.unmet_required("1.6.3.7"), [])
        self.assertEqual(prereq.unmet_required("1.6.3.8"), [])
        self.assertEqual(prereq.unmet_required("1.6.3.9"), [])
        self.assertEqual(prereq.unmet_required("1.6.3.10"), [])
        self.assertEqual(prereq.unmet_required("1.6.3.11"), [])
        ordered = [item["topic_id"] for item in hierarchy.official_subtopics_for_leaf("1.6.3")]
        self.assertEqual(
            ordered,
            ["1.6.3.6", "1.6.3.7", "1.6.3.8", "1.6.3.9", "1.6.3.10", "1.6.3.11"],
        )

    def test_blocked_lesson_does_not_skip_ahead(self) -> None:
        sample = """
| [x] | `1.6.1` Prototype Chain | done | — |
| [x] | `1.6.2` Constructors | done | — |
| [ ] | `1.6.3` Classes | — | — |
| [x] | `1.6.3.6` Class Inheritance Using extends | done | — |
| [ ] | `1.6.3.7` Class declarations and constructors | — | — |
| [ ] | `1.6.3.8` Instance methods and public fields | — | — |
"""
        # Live spec still applies; 1.6.3.9 is eligible on the live index.
        self.assertEqual(prereq.unmet_required("1.6.3.9"), [])
        nxt = hierarchy.next_incomplete_subtopic("1.6.3", sample)
        self.assertIsNotNone(nxt)
        assert nxt is not None
        self.assertEqual(nxt["topic_id"], "1.6.3.7")

    def test_parent_completion_stays_incomplete(self) -> None:
        errors = hierarchy.parent_completion_errors(
            "1.6.3",
            evidence="Would-be parent evidence.",
        )
        self.assertTrue(any("1.6.3.9" in err for err in errors))
        self.assertIsNone(hierarchy.parent_pending_message("1.6.3"))

    def test_activity_evidence_does_not_complete_numbered_lessons(self) -> None:
        import curriculum_activity as activity

        history = activity.load_history()
        titles = [item["activity_title"] for item in history["activities"]]
        self.assertIn("Static Methods and Static Properties", titles)
        self.assertIn("JavaScript Classes Practical Challenge", titles)
        self.assertIn("Getters, Setters and Private Fields", titles)
        subtopics = hierarchy.parse_master_subtopics()
        self.assertTrue(subtopics["1.6.3.7"]["completed"])
        self.assertTrue(subtopics["1.6.3.8"]["completed"])
        for topic_id, _title in CLASSES_ROWS:
            if topic_id in {"1.6.3.7", "1.6.3.8"}:
                continue
            self.assertFalse(subtopics[topic_id]["completed"])

    def test_retention_history_and_lesson_state_are_preserved(self) -> None:
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["last_lesson_id"], "1.6.3.8")
        self.assertEqual(lesson["last_lesson_status"], "completed")
        self.assertEqual(lesson["next_lesson_id"], "1.6.3.9")
        self.assertEqual(lesson["next_lesson_status"], "not_started")
        retention = (REPO / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        log = (REPO / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        self.assertNotIn("`1.6.3.7`", retention)
        self.assertNotIn("`1.6.3.8`", retention)
        self.assertNotIn("`1.6.3`", retention.split("## Tracker", 1)[1].split("## Due for review", 1)[0])
        self.assertIn("## 2026-12-26", log)
        pause = json.loads((REPO / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertFalse(pause["paused"])
        self.assertEqual(pause["lesson_id"], "1.6.3.8")

    def test_generated_contexts_show_official_next_lesson(self) -> None:
        compact = gcc.build_session_context()
        full = gcc.build_context()
        data = progress.build_progress()
        for text in (compact, full):
            self.assertIn("1.6.3.9", text)
            self.assertIn("Getters, setters, and private fields", text)
            self.assertIn("`1.6.3.8` Instance methods and public fields", text)
            self.assertIn("1.6.3.1", text)
            self.assertIn("Getters, Setters and Private Fields", text)
        self.assertEqual(data["next_lesson_id"], "1.6.3.9")
        self.assertEqual(data["next_official_lesson_display"], "`1.6.3.9` Getters, setters, and private fields")
        self.assertFalse(data["leaf_complete"])
        stored = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["next_lesson_id"], "1.6.3.9")


class PauseResumeCompatibilityTests(unittest.TestCase):
    def setUp(self) -> None:
        import test_copilot_context as fixtures

        self.fixture = fixtures._PatchedRepoTest()
        self.fixture.setUp()
        self.tmp = self.fixture.tmp

    def tearDown(self) -> None:
        self.fixture.tearDown()

    def test_pause_resume_still_works_with_official_subtopics(self) -> None:
        import curriculum_checkpoint as checkpoint
        import test_checkpoint as checkpoint_fixtures

        payload = checkpoint_fixtures._checkpoint(
            "PAUSE",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="in_progress"),
            pause_context=checkpoint_fixtures._pause(),
        )
        path = self.tmp / "checkpoint.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        self.assertEqual(checkpoint.cmd_checkpoint(path), 0)
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertTrue(pause["paused"])
        self.assertEqual(pause["lesson_id"], "1.6.3.6")
        compact = gcc.build_session_context()
        self.assertIn("Paused at `1.6.3.6` Class Inheritance Using extends", compact)
        master = (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("`1.6.3.7` Class declarations and constructors", master)
        self.assertIn("[x]    | `1.6.3.7`", master)
        self.assertIn("[x]    | `1.6.3.8`", master)
        self.assertIn("[ ]    | `1.6.3.9`", master)


if __name__ == "__main__":
    unittest.main()
