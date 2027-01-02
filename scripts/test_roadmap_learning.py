#!/usr/bin/env python3
"""Tests for Roadmap Learning Mode discovery, mappings, and generated context.

Commands are prompt-driven. These tests validate repository state, generated
instructions, and recommendation output. They do not execute Microsoft 365 Copilot.
"""

from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from datetime import date
from pathlib import Path

import curriculum_checkpoint as checkpoint
import curriculum_retention as cr
import curriculum_roadmap as roadmap
import generate_copilot_context as gcc
import test_copilot_context as fixtures

REPO = Path(__file__).resolve().parent.parent
PROGRESS_FILES = (
    "Curriculum-Master-Index.md",
    "CURRICULUM_LESSON_STATE.json",
    "CURRICULUM_PATH_STATE.json",
    "CURRICULUM_PAUSE_STATE.json",
    "CURRICULUM_ACTIVITY_HISTORY.json",
    "CURRICULUM_RETENTION.md",
    "CURRICULUM_REVIEW_LOG.md",
    "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md",
    "CURRICULUM_ROADMAP_STATE.json",
)


class LiveRoadmapDiscoveryTests(unittest.TestCase):
    def test_parser_reads_six_live_phases_without_inventing_selection(self) -> None:
        parsed = roadmap.parse_roadmap()
        self.assertEqual([phase["phase"] for phase in parsed["phases"]], [1, 2, 3, 4, 5, 6])
        self.assertEqual(parsed["current_phase"], 1)
        self.assertEqual(parsed["active_phase"], 1)
        state = roadmap.load_roadmap_state()
        self.assertIsNone(state["selected_activity_id"])
        self.assertIsNone(roadmap.selected_activity(parsed, state))
        phase = roadmap.phase_by_number(parsed, 1)
        assert phase is not None
        nxt = roadmap.next_outstanding_activity(phase)
        self.assertIsNotNone(nxt)
        assert nxt is not None
        self.assertEqual(nxt["plain_title"], "Local setup scripts (shell)")
        self.assertFalse(nxt["completed"])

    def test_mapping_uses_real_master_index_leaves(self) -> None:
        self.assertEqual(roadmap.validate_mapping(), [])
        titles = roadmap._leaf_titles()
        mapping = roadmap.load_mapping()
        for phase in mapping["phases"]:
            for key in roadmap.CATEGORY_KEYS:
                for entry in phase[key]:
                    self.assertIn(entry["topic_id"], titles)

    def test_static_supporting_curriculum_is_present_on_every_phase(self) -> None:
        self.assertEqual(roadmap.validate_supporting_sections(), [])
        text = (REPO / "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md").read_text(encoding="utf-8")
        self.assertEqual(text.count("#### Supporting Curriculum"), 6)
        self.assertNotIn("- [ ] [`6.2`", text)
        self.assertIn("[`6.2` REST APIs](Curriculum-Master-Index.md)", text)

    def test_live_recommendations_use_incomplete_phase_one_topics(self) -> None:
        recs = roadmap.recommend_for_phase(1, today=date(2027, 1, 2))
        ids = [item["topic_id"] for item in recs["learn_now"]]
        self.assertTrue(ids)
        self.assertLessEqual(len(recs["learn_now"]), 3)
        self.assertLessEqual(len(recs["learn_alongside"]), 3)
        self.assertLessEqual(len(recs["learn_later"]), 3)
        for item in recs["learn_now"] + recs["learn_alongside"] + recs["learn_later"]:
            self.assertFalse(item["completed"])
            self.assertEqual(item["recommendation_kind"], "new_lesson")
        blocked = next(item for item in recs["learn_now"] if item["topic_id"] == "6.2")
        self.assertFalse(blocked["prerequisites_satisfied"])
        self.assertIn("6.1", blocked["unmet_required"])

    def test_phase_five_recommendations_are_available(self) -> None:
        recs = roadmap.recommend_for_phase(5)
        self.assertEqual(recs["phase"], 5)
        self.assertTrue(any(item["topic_id"] == "9.6" for item in recs["learn_now"]))


class GeneratedInstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.compact = gcc.build_session_context()
        cls.full = gcc.build_context()

    def test_continue_my_curriculum_instructions_remain(self) -> None:
        self.assertIn("Continue my curriculum", self.compact)
        self.assertIn("Resume the exact learning position recorded below.", self.compact)
        self.assertIn("| **Current Master Index leaf** | `1.6.4` Inheritance |", self.compact)

    def test_roadmap_commands_are_embedded_in_generated_context(self) -> None:
        for text in (self.compact, self.full):
            self.assertIn("`Start roadmap`", text)
            self.assertIn("`Start roadmap phase N`", text)
            self.assertIn("`Continue roadmap`", text)
            self.assertIn("`Roadmap recommendations`", text)
            self.assertIn("## Roadmap learning state", text)
            self.assertIn("Phase 1 — Application architecture", text)
            self.assertIn("None recorded", text)
            self.assertIn("p1-build-1", text)
            self.assertIn("Do not invent an in-progress activity.", text)
            self.assertIn("snapshot may be stale", text)
            self.assertIn("If this Roadmap learning state section is missing", text)
            self.assertIn("Do not emit roadmap-specific JSON keys.", text)

    def test_generated_context_keeps_curriculum_and_roadmap_positions_independent(self) -> None:
        self.assertIn("| **Current Master Index leaf** | `1.6.4` Inheritance |", self.compact)
        self.assertIn("| **Current roadmap phase** | Phase 1 — Application architecture |", self.compact)
        self.assertIn("roadmap commands do not change the curriculum lesson", self.compact)
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(lesson["current_module_id"], "1.6.4")
        self.assertEqual(lesson["next_lesson_id"], "1.6.4.1")

    def test_dynamic_recommendations_are_in_the_session_snapshot(self) -> None:
        section = self.compact.split("## Roadmap learning state", 1)[1]
        self.assertIn("`6.2` REST APIs", section)
        self.assertIn("blocked by REQUIRED `6.1`", section)
        self.assertIn("**Retention reviews due**", section)
        self.assertIn("new lesson", section)


class IsolatedRoadmapTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        fixtures._copy_sources(self.tmp)
        self._patches = fixtures._patch_repo(self.tmp)
        for item in self._patches:
            item.start()

    def tearDown(self) -> None:
        for item in self._patches:
            item.stop()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _snapshot(self) -> dict[str, str]:
        return {
            name: (self.tmp / name).read_text(encoding="utf-8")
            for name in PROGRESS_FILES
            if (self.tmp / name).is_file()
        }

    def test_generation_does_not_mutate_authoritative_progress(self) -> None:
        before = self._snapshot()
        gcc.write_context()
        self.assertEqual(self._snapshot(), before)

    def test_completed_mapped_topic_is_not_recommended_as_a_new_lesson(self) -> None:
        master = (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        master = master.replace("| [ ] | `3.12` Database Design", "| [x] | `3.12` Database Design", 1)
        (self.tmp / "Curriculum-Master-Index.md").write_text(master, encoding="utf-8")
        recs = roadmap.recommend_for_phase(1, master_text=master)
        ids = [item["topic_id"] for item in recs["learn_now"] + recs["learn_alongside"] + recs["learn_later"]]
        self.assertNotIn("3.12", ids)

    def test_due_retention_review_stays_separate_from_new_lessons(self) -> None:
        master = (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        master = master.replace("| [ ] | `3.12` Database Design", "| [x] | `3.12` Database Design", 1)
        (self.tmp / "Curriculum-Master-Index.md").write_text(master, encoding="utf-8")
        states = {
            "3.12": cr.TopicState(
                topic_id="3.12",
                name="Database Design",
                mastery="strong",
                last_review="2026-12-01",
                next_review="2026-12-15",
            )
        }
        recs = roadmap.recommend_for_phase(
            1, master_text=master, states=states, today=date(2027, 1, 2)
        )
        review_ids = [item["topic_id"] for item in recs["retention_reviews"]]
        new_ids = [item["topic_id"] for item in recs["learn_now"]]
        self.assertIn("3.12", review_ids)
        self.assertNotIn("3.12", new_ids)
        self.assertEqual(recs["retention_reviews"][0]["recommendation_kind"], "retention_review")

    def test_missing_roadmap_file_reports_limitation(self) -> None:
        (self.tmp / "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md").unlink()
        section = roadmap.format_session_section()
        self.assertIn("Roadmap context is missing or unreadable", section)
        self.assertIn("Do not invent phase progress.", section)

    def test_explicit_selected_activity_is_distinct_from_next_outstanding(self) -> None:
        state = roadmap.default_roadmap_state()
        state["selected_phase"] = 1
        state["selected_activity_id"] = "p1-build-2"
        state["selected_activity_title"] = "Python API with modular structure and dependency injection at boundaries"
        state["selected_at"] = "2027-01-02"
        (self.tmp / "CURRICULUM_ROADMAP_STATE.json").write_text(
            json.dumps(state, indent=2) + "\n", encoding="utf-8"
        )
        parsed = roadmap.parse_roadmap()
        selected = roadmap.selected_activity(parsed)
        nxt = roadmap.next_outstanding_activity(roadmap.phase_by_number(parsed, 1))
        self.assertIsNotNone(selected)
        self.assertIsNotNone(nxt)
        assert selected is not None and nxt is not None
        self.assertEqual(selected["activity_id"], "p1-build-2")
        self.assertEqual(nxt["activity_id"], "p1-build-1")

    def test_phase_five_selection_does_not_complete_earlier_phases(self) -> None:
        parsed = roadmap.parse_roadmap()
        earlier = [item for item in parsed["progress"] if item["phase"] < 5]
        self.assertTrue(all(not item["completed"] for item in earlier))
        recs = roadmap.recommend_for_phase(5, roadmap=parsed)
        self.assertEqual(recs["phase"], 5)
        after = roadmap.parse_roadmap()
        self.assertEqual(after["progress"], parsed["progress"])

    def test_checkpoint_importer_still_rejects_roadmap_fields(self) -> None:
        payload = {
            "checkpoint_type": "PAUSE",
            "roadmap_progress": {"phase": 1, "complete": True},
        }
        errors = checkpoint.validate_checkpoint(payload)
        self.assertTrue(errors)
        self.assertNotIn("roadmap_progress", checkpoint.ALLOWED_TOP_LEVEL)

    def test_switching_mode_instructions_preserve_both_positions(self) -> None:
        compact = gcc.build_session_context()
        self.assertIn("`Continue my curriculum`", compact)
        self.assertIn("`Continue roadmap`", compact)
        self.assertIn("Do not switch the active curriculum learning path.", compact)
        lesson_before = (self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8")
        roadmap_before = (self.tmp / "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md").read_text(encoding="utf-8")
        gcc.build_session_context()
        self.assertEqual(
            (self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"),
            lesson_before,
        )
        self.assertEqual(
            (self.tmp / "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md").read_text(encoding="utf-8"),
            roadmap_before,
        )


class CheckpointCompatibilityTests(unittest.TestCase):
    def test_allowed_checkpoint_fields_are_unchanged(self) -> None:
        self.assertEqual(
            checkpoint.ALLOWED_TOP_LEVEL,
            frozenset(
                {
                    "checkpoint_type",
                    "completion",
                    "assessments",
                    "lesson_progress",
                    "pause_context",
                    "pending_after_sync",
                    "activity_completion",
                }
            ),
        )
