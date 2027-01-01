#!/usr/bin/env python3
"""Regression tests for the Go curriculum domain."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import curriculum_coverage as coverage
import curriculum_hierarchy as hierarchy
import curriculum_prerequisites as prereq
import curriculum_retention as cr
import generate_copilot_context as gcc

REPO = Path(__file__).resolve().parent.parent
GO_LEAVES = [f"12.{n}" for n in range(1, 17)]
PROGRESS_FILES = (
    "CURRICULUM_LESSON_STATE.json",
    "CURRICULUM_PAUSE_STATE.json",
    "CURRICULUM_ACTIVITY_HISTORY.json",
    "CURRICULUM_RETENTION.md",
    "CURRICULUM_REVIEW_LOG.md",
)


class GoCurriculumTests(unittest.TestCase):
    def test_go_leaves_and_subtopics_are_official_and_incomplete(self) -> None:
        leaves = hierarchy.parse_master_leaves()
        subtopics = hierarchy.parse_master_subtopics()
        completed = hierarchy.parse_master_completed_leaves()
        for leaf_id in GO_LEAVES:
            self.assertIn(leaf_id, leaves)
            self.assertNotIn(leaf_id, completed)
            official = hierarchy.official_subtopics_for_leaf(leaf_id)
            self.assertGreaterEqual(len(official), 4)
            for item in official:
                topic_id = item["topic_id"]
                self.assertEqual(subtopics[topic_id]["parent_id"], leaf_id)
                self.assertFalse(subtopics[topic_id]["completed"])
        self.assertEqual(len([leaf_id for leaf_id in leaves if leaf_id.startswith("12.")]), 16)
        self.assertEqual(
            len([topic_id for topic_id in subtopics if topic_id.startswith("12.")]),
            66,
        )

    def test_go_ids_are_unique_and_existing_ids_remain(self) -> None:
        rows = hierarchy.topic_rows()
        ids = [row.topic_id for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        leaves = hierarchy.parse_master_leaves()
        for existing in ("1.6.3", "1.6.4", "4.1", "5.1", "11.18"):
            self.assertIn(existing, leaves)
        self.assertEqual(leaves["1.6.3"], "Classes")
        self.assertEqual(leaves["1.6.4"], "Inheritance")
        self.assertEqual(cr.parse_master_progress_count(), 11)

    def test_go_structure_and_prerequisites_are_complete(self) -> None:
        spec = coverage.load_structure_spec()
        lessons = prereq.spec_lessons()
        for leaf_id in GO_LEAVES:
            entry = spec["leaves"][leaf_id]
            self.assertEqual(entry["representation"], "official")
            official = [item["topic_id"] for item in hierarchy.official_subtopics_for_leaf(leaf_id)]
            spec_ids = [item["id"] for item in entry["items"]]
            self.assertEqual(spec_ids, official)
            for item in entry["items"]:
                self.assertTrue(item["learning_objective"].strip())
                self.assertTrue(item["practical_exercise"].strip())
                self.assertIn("recall", item["assessment_criteria"])
                self.assertIn("technical reasoning", item["assessment_criteria"])
                self.assertIn("practical application", item["assessment_criteria"])
                self.assertIn(item["id"], lessons)
                self.assertEqual(lessons[item["id"]]["title"], item["title"])
                self.assertEqual(lessons[item["id"]]["required"], item["required"])
        self.assertEqual(prereq.validate_live(), [])
        self.assertEqual(prereq.detect_required_cycles(), [])
        self.assertEqual(lessons["12.1.1"]["required"], [])
        self.assertEqual(lessons["12.2.1"]["required"], ["12.1"])
        self.assertNotIn("1.1", lessons["12.1.1"]["required"])
        self.assertIn("2.3", lessons["12.4.3"]["recommended"])
        self.assertIn("6.1", lessons["12.11.1"]["recommended"])
        self.assertIn("3.9", lessons["12.12.3"]["recommended"])

    def test_go_does_not_change_learner_position_or_retention(self) -> None:
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("| **Current module** | `1.6.4` Inheritance |", master)
        self.assertIn("| **Next module** | `1.6.4` Inheritance |", master)
        self.assertIn("| **Last completed module** | `1.6.3` Classes |", master)
        self.assertIn("**Progress:** 11 topics completed", master)
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["current_module_id"], "1.6.4")
        self.assertEqual(lesson["next_lesson_id"], "1.6.4.1")
        self.assertEqual(lesson["last_lesson_id"], "1.6.3.11")
        retention = (REPO / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        review_log = (REPO / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        self.assertNotIn("`12.", retention)
        self.assertNotIn("12.1", review_log)
        next_id, next_title, status = hierarchy.next_lesson_from_hierarchy(
            "1.6.4", last_lesson_status="completed"
        )
        self.assertEqual(next_id, "1.6.4.1")
        self.assertEqual(next_title, "Inheritance models and composition")
        self.assertEqual(status, "not_started")

    def test_go_notes_cover_every_official_subtopic(self) -> None:
        notes = (REPO / "CURRICULUM_GO.md").read_text(encoding="utf-8")
        for topic_id in hierarchy.parse_master_subtopics():
            if topic_id.startswith("12."):
                self.assertIn(f"`{topic_id}`", notes)
        self.assertIn("Go 1.27", notes)
        self.assertNotIn("learning-path", notes.lower())

    def test_learning_path_architecture_was_not_introduced(self) -> None:
        names = {path.name for path in REPO.iterdir()}
        self.assertNotIn("LEARNING_PATHS.json", names)
        self.assertNotIn("curriculum_learning_paths.py", names)
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertNotIn("path_id", master)
        compact = gcc.build_session_context()
        self.assertIn("| **Next official lesson** | `1.6.4.1` Inheritance models and composition |", compact)

    def test_progress_files_remain_readable(self) -> None:
        for name in PROGRESS_FILES:
            path = REPO / name
            self.assertTrue(path.is_file())
            self.assertGreater(path.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
