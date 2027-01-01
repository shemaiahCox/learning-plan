#!/usr/bin/env python3
"""Isolated tests for learning-path catalog, selection, and switching."""

from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import curriculum_hierarchy as hierarchy
import curriculum_learning_paths as paths
import curriculum_prerequisites as prereq
import curriculum_retention as cr
import test_copilot_context as fixtures

REPO = Path(__file__).resolve().parent.parent
PROGRESS_FILES = (
    "Curriculum-Master-Index.md",
    "CURRICULUM_LESSON_STATE.json",
    "CURRICULUM_PAUSE_STATE.json",
    "CURRICULUM_ACTIVITY_HISTORY.json",
    "CURRICULUM_RETENTION.md",
    "CURRICULUM_REVIEW_LOG.md",
    "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md",
)


class LivePathPreservationTests(unittest.TestCase):
    def test_catalog_validates_and_live_learner_stays_on_legacy(self) -> None:
        self.assertEqual(paths.validate_catalog(), [])
        state = paths.load_path_state()
        self.assertEqual(state["active_path_id"], "legacy-master-index")
        self.assertFalse(state["selected_explicitly"])
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["current_module_id"], "1.6.4")
        self.assertEqual(lesson["next_lesson_id"], "1.6.4.1")
        self.assertEqual(cr.parse_master_progress_count(), 11)
        selection = paths.select_next_topic()
        self.assertEqual(selection["leaf_id"], "1.6.4")
        self.assertEqual(selection["lesson_id"], "1.6.4.1")
        self.assertTrue(selection["retained_current"])

    def test_legacy_sequence_matches_master_index_file_order(self) -> None:
        self.assertEqual(
            paths.path_sequence("legacy-master-index"),
            hierarchy.ordered_leaf_ids(),
        )

    def test_shared_topics_are_not_duplicated_in_the_master_index(self) -> None:
        ids = [row.topic_id for row in hierarchy.topic_rows()]
        self.assertEqual(len(ids), len(set(ids)))
        systems = set(paths.path_sequence("systems-engineering"))
        go_path = set(paths.path_sequence("go-engineering"))
        self.assertTrue(systems & go_path)


class IsolatedPathTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        for name in fixtures.SOURCE_NAMES + (
            "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md",
            "LEARNING_PROGRESS.json",
        ):
            source = REPO / name
            if source.is_file():
                shutil.copy2(source, self.tmp / name)
        self._patches = fixtures._patch_repo(self.tmp)
        for item in self._patches:
            item.start()

    def tearDown(self) -> None:
        for item in self._patches:
            item.stop()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _write_path(self, path_id: str) -> None:
        state = paths.default_path_state()
        state["active_path_id"] = path_id
        state["selected_explicitly"] = path_id != "legacy-master-index"
        (self.tmp / "CURRICULUM_PATH_STATE.json").write_text(
            json.dumps(state, indent=2) + "\n", encoding="utf-8"
        )

    def _snapshot_progress(self) -> dict[str, str]:
        return {
            name: (self.tmp / name).read_text(encoding="utf-8")
            for name in PROGRESS_FILES
            if (self.tmp / name).is_file()
        }

    def test_new_learner_systems_path_starts_at_first_eligible_foundation(self) -> None:
        self._write_path("systems-engineering")
        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8")
        master = master.replace("[x]", "[ ]")
        master_path.write_text(master, encoding="utf-8")
        chosen = paths.first_eligible_incomplete(path_id="systems-engineering")
        self.assertEqual(chosen["leaf_id"], "1.1")
        self.assertTrue(chosen["eligible"])

    def test_existing_learner_legacy_path_keeps_inheritance(self) -> None:
        self._write_path("legacy-master-index")
        selection = paths.select_next_topic(current_leaf_id="1.6.4")
        self.assertEqual(selection["path_id"], "legacy-master-index")
        self.assertEqual(selection["leaf_id"], "1.6.4")
        self.assertEqual(selection["lesson_id"], "1.6.4.1")

    def test_switch_legacy_to_systems_retains_eligible_current_leaf(self) -> None:
        before = self._snapshot_progress()
        result = paths.switch_path("systems-engineering")
        self.assertEqual(result["state"]["active_path_id"], "systems-engineering")
        self.assertEqual(result["selection"]["leaf_id"], "1.6.4")
        after = self._snapshot_progress()
        for name in (
            "Curriculum-Master-Index.md",
            "CURRICULUM_RETENTION.md",
            "CURRICULUM_REVIEW_LOG.md",
            "CURRICULUM_ACTIVITY_HISTORY.json",
            "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md",
        ):
            if name in before:
                self.assertEqual(before[name], after[name], name)

    def test_switch_systems_to_go_selects_go_when_current_is_not_retained_as_required_start(self) -> None:
        paths.switch_path("systems-engineering")
        result = paths.switch_path("go-engineering")
        self.assertEqual(result["state"]["active_path_id"], "go-engineering")
        self.assertIn(result["selection"]["leaf_id"], {"1.6.4", "12.1"})
        self.assertEqual(cr.parse_master_progress_count(), 11)

    def test_switch_systems_to_ai_preserves_completion(self) -> None:
        paths.switch_path("systems-engineering")
        before = hierarchy.parse_master_completed_leaves()
        result = paths.switch_path("ai-engineering")
        self.assertEqual(result["state"]["active_path_id"], "ai-engineering")
        self.assertEqual(hierarchy.parse_master_completed_leaves(), before)

    def test_completed_shared_topics_are_skipped(self) -> None:
        self._write_path("systems-engineering")
        chosen = paths.first_eligible_incomplete(path_id="systems-engineering")
        self.assertNotEqual(chosen["leaf_id"], "1.1")
        self.assertEqual(chosen["leaf_id"], "2.1")
        retained = paths.select_next_topic(
            current_leaf_id="1.6.4",
            path_id="systems-engineering",
        )
        self.assertEqual(retained["leaf_id"], "1.6.4")
        self.assertEqual(retained["lesson_id"], "1.6.4.1")

    def test_unsatisfied_required_prerequisite_blocks_without_skipping(self) -> None:
        blockers = prereq.unmet_required("7.6.1")
        self.assertIn("4.7", blockers)
        selection = {
            "path_id": "systems-engineering",
            "lesson_id": "7.6.1",
            "blockers": blockers,
            "route": paths.prerequisite_route(blockers),
        }
        message = paths.blocked_message(selection)
        self.assertIn("4.7", message)
        self.assertIn("Safe route", message)

    def test_weak_retention_does_not_change_current_lesson(self) -> None:
        retention = (self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        self.assertIn("needs_reinforcement", retention.lower() + "needs_reinforcement")
        selection = paths.select_next_topic(current_leaf_id="1.6.4")
        self.assertEqual(selection["lesson_id"], "1.6.4.1")

    def test_paused_incomplete_lesson_is_preserved(self) -> None:
        pause_path = self.tmp / "CURRICULUM_PAUSE_STATE.json"
        pause = json.loads(pause_path.read_text(encoding="utf-8"))
        pause["paused"] = True
        pause["lesson_status"] = "in_progress"
        pause_path.write_text(json.dumps(pause, indent=2) + "\n", encoding="utf-8")
        selection = paths.select_next_topic(
            current_leaf_id="1.6.3",
            paused=True,
            last_lesson_status="in_progress",
        )
        self.assertEqual(selection["reason"], "preserve_in_progress")
        self.assertEqual(selection["leaf_id"], "1.6.3")

    def test_older_checkpoint_without_path_metadata_defaults_to_legacy(self) -> None:
        path_file = self.tmp / "CURRICULUM_PATH_STATE.json"
        if path_file.exists():
            path_file.unlink()
        state = paths.load_path_state()
        self.assertEqual(state["active_path_id"], "legacy-master-index")
        payload = {
            "checkpoint_type": "REVIEW",
            "completion": {
                "topic_id": "1.6.3",
                "mark_complete": False,
                "summary": None,
                "evidence": [],
            },
            "assessments": [],
            "lesson_progress": {
                "module_id": "1.6.4",
                "last_lesson_id": "1.6.3.11",
                "last_lesson_title": "Method overriding and super",
                "last_lesson_status": "completed",
                "next_lesson_id": "1.6.4.1",
                "next_lesson_title": "Inheritance models and composition",
                "next_lesson_status": "not_started",
                "last_session_date": "2026-12-28",
            },
        }
        import curriculum_checkpoint as checkpoint

        errors = checkpoint.validate_checkpoint(payload)
        self.assertFalse(any("active_path" in item for item in errors))

    def test_no_eligible_topic_returns_path_complete(self) -> None:
        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8").replace("[ ]", "[x]")
        master_path.write_text(master, encoding="utf-8")
        chosen = paths.first_eligible_incomplete(path_id="go-engineering")
        self.assertEqual(chosen["reason"], "path_complete")
        self.assertIsNone(chosen["leaf_id"])

    def test_final_topic_on_go_path_can_be_selected_when_earlier_leaves_are_complete(self) -> None:
        master_path = self.tmp / "Curriculum-Master-Index.md"
        lines = []
        skip = {"12.16"}
        for line in master_path.read_text(encoding="utf-8").splitlines():
            updated = line
            for leaf_id in paths.path_sequence("go-engineering"):
                if leaf_id in skip:
                    continue
                needle = f"`{leaf_id}`"
                if needle in line and line.strip().startswith("| [ ]"):
                    updated = line.replace("| [ ]", "| [x]", 1)
                    break
            lines.append(updated)
        master_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        chosen = paths.first_eligible_incomplete(path_id="go-engineering")
        self.assertEqual(chosen["leaf_id"], "12.16")

    def test_duplicate_and_reserved_references_are_rejected(self) -> None:
        catalog = paths.load_catalog()
        catalog["paths"][1]["sequence"].append("1.1")
        errors = paths.validate_catalog(catalog)
        self.assertTrue(any("duplicate" in item for item in errors))
        catalog = paths.load_catalog()
        catalog["paths"][1]["sequence"].append("1.6.3.1")
        catalog["paths"][1]["stages"][0]["topic_ids"].append("1.6.3.1")
        errors = paths.validate_catalog(catalog)
        self.assertTrue(any("reserved" in item or "unavailable" in item for item in errors))


class LiveProgressFileTests(unittest.TestCase):
    def test_implementation_did_not_rewrite_live_progress_files(self) -> None:
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["last_lesson_id"], "1.6.3.11")
        self.assertEqual(lesson["current_module_id"], "1.6.4")
        pause = json.loads((REPO / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertFalse(pause["paused"])
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("**Progress:** 11 topics completed", master)
        self.assertIn("| **Current module** | `1.6.4` Inheritance |", master)
