#!/usr/bin/env python3
"""Tests for curriculum coverage, structure validation, and integrity checks."""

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


class CoverageAndStructureTests(unittest.TestCase):
    def test_ids_are_unique_and_hierarchical(self) -> None:
        rows = hierarchy.topic_rows()
        ids = [row.topic_id for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        leaves = hierarchy.parse_master_leaves()
        self.assertEqual(len(leaves), 130)
        for topic_id, item in hierarchy.parse_master_subtopics().items():
            self.assertEqual(item["parent_id"], ".".join(topic_id.split(".")[:-1]))
            self.assertIn(item["parent_id"], leaves)
            self.assertNotIn(topic_id, leaves)

    def test_reserved_and_reference_ids_stay_out_of_the_master_index(self) -> None:
        master_ids = hierarchy.topic_ids()
        for reserved_id in prereq.reserved_ids():
            self.assertNotIn(reserved_id, master_ids)
        for reference_id in prereq.reference_ids():
            self.assertNotIn(reference_id, master_ids)
        spec = coverage.load_structure_spec()
        self.assertEqual(len(spec["documentation_only_reference_ids"]), 25)
        for leaf_id in ("1.1", "1.2", "1.3", "1.4", "1.5.1", "1.5.2", "1.5.3", "1.5.4", "1.6.1", "1.6.2"):
            self.assertEqual(hierarchy.official_subtopics_for_leaf(leaf_id), [])
            self.assertEqual(spec["leaves"][leaf_id]["representation"], "reference")
            self.assertTrue(spec["leaves"][leaf_id]["items"])

    def test_completed_leaves_and_classes_ticks_are_preserved(self) -> None:
        completed = hierarchy.parse_master_completed_leaves()
        self.assertEqual(
            list(completed),
            ["1.1", "1.2", "1.3", "1.4", "1.5.1", "1.5.2", "1.5.3", "1.5.4", "1.6.1", "1.6.2", "1.6.3"],
        )
        subtopics = hierarchy.parse_master_subtopics()
        for topic_id in ("1.6.3.6", "1.6.3.7", "1.6.3.8", "1.6.3.9", "1.6.3.10", "1.6.3.11"):
            self.assertTrue(subtopics[topic_id]["completed"])
        self.assertFalse(hierarchy.parse_master_subtopics()["1.6.4.1"]["completed"])
        self.assertEqual(cr.parse_master_progress_count(), 11)
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("| **Current module** | `1.6.4` Inheritance |", master)
        self.assertIn("| **Last completed module** | `1.6.3` Classes |", master)

    def test_prerequisite_graph_is_valid_and_acyclic(self) -> None:
        self.assertEqual(prereq.validate_live(), [])
        self.assertEqual(prereq.detect_required_cycles(), [])
        self.assertEqual(prereq.unmet_required("1.6.4.1"), [])
        self.assertEqual(prereq.unmet_required("1.6.4.2"), ["1.6.4.1"])

    def test_circular_required_dependencies_are_detected(self) -> None:
        spec = {
            "reserved_historical_ids": list(prereq.RESERVED_HISTORICAL_IDS),
            "proposed_new_leaves": ["1.7"],
            "documentation_only_reference_ids": [],
            "lessons": {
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
            },
        }
        cycles = prereq.detect_required_cycles(spec, require_master_alignment=False)
        self.assertTrue(cycles)

    def test_coverage_percentage_uses_fully_structured_leaves(self) -> None:
        snapshot = coverage.coverage_snapshot()
        self.assertEqual(snapshot["total_assessable_leaves"], 130)
        self.assertEqual(snapshot["fully_structured_leaves"], 130)
        self.assertEqual(snapshot["partially_structured_leaves"], 0)
        self.assertEqual(snapshot["missing_structure_leaves"], 0)
        self.assertEqual(snapshot["official_subtopic_count"], 353)
        self.assertEqual(snapshot["reference_item_count"], 25)
        self.assertEqual(snapshot["coverage_percentage"], 100.0)
        self.assertEqual(snapshot["learner_completed_leaves"], 11)
        self.assertEqual(snapshot["missing_learning_objectives"], [])
        self.assertEqual(snapshot["missing_practical_exercises"], [])
        self.assertEqual(snapshot["missing_assessment_criteria"], [])
        report = coverage.render_report(snapshot)
        self.assertIn("| Coverage percentage | 100.00% |", report)
        self.assertIn("Coverage measures curriculum structure, not learner completion.", report)
        self.assertIn("11 Master Index leaves are complete.", report)

    def test_validate_reports_no_blocking_errors(self) -> None:
        result = coverage.validate_structure()
        self.assertEqual(result["blocking"], [])
        self.assertTrue(
            all("last completed official lesson is unchanged" in item for item in result["historical"])
        )

    def test_integrity_baseline_matches_historical_progress(self) -> None:
        findings = coverage.integrity_findings()
        self.assertEqual(findings["blocking"], [])
        baseline = coverage.load_baseline()
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        pause = json.loads((REPO / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["last_lesson_id"], baseline["lesson_state"]["last_lesson_id"])
        self.assertEqual(lesson["last_lesson_title"], baseline["lesson_state"]["last_lesson_title"])
        self.assertEqual(pause["lesson_id"], "1.6.3.11")
        self.assertEqual(lesson["current_module_id"], "1.6.4")
        self.assertEqual(lesson["next_lesson_id"], "1.6.4.1")
        self.assertEqual(lesson["next_lesson_status"], "not_started")

    def test_first_eligible_164_lesson_is_derived_without_rewriting_state(self) -> None:
        next_id, next_title, status = hierarchy.next_lesson_from_hierarchy(
            "1.6.4", last_lesson_status="completed"
        )
        self.assertEqual(next_id, "1.6.4.1")
        self.assertEqual(next_title, "Inheritance models and composition")
        self.assertEqual(status, "not_started")
        stored_id, stored_title, stored_status = hierarchy.next_lesson_from_hierarchy(
            "1.6.3", last_lesson_status="completed"
        )
        self.assertIsNone(stored_id)
        self.assertIsNone(stored_title)
        self.assertEqual(stored_status, "not_determined")
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["current_module_id"], "1.6.4")
        self.assertEqual(lesson["next_lesson_id"], "1.6.4.1")
        self.assertEqual(lesson["last_lesson_id"], "1.6.3.11")

    def test_checkpoint_schema_and_copilot_generation_remain_compatible(self) -> None:
        self.assertEqual(coverage.checkpoint_compatibility_errors(), [])
        data = gcc.load_curriculum()
        self.assertEqual(data.lesson.current_module_id, "1.6.4")
        compact = gcc.build_session_context()
        self.assertIn("Option B", compact)
        self.assertIn("| **Next official lesson** | `1.6.4.1` Inheritance models and composition |", compact)
        self.assertIn("1.6.4.1", compact.split("## Exact lesson continuation", 1)[-1][:2000])

    def test_deferred_leaves_are_absent(self) -> None:
        leaves = hierarchy.parse_master_leaves()
        for leaf_id in ("1.7", "6.11", "6.12", "8.9", "10.6"):
            self.assertNotIn(leaf_id, leaves)


if __name__ == "__main__":
    unittest.main()
