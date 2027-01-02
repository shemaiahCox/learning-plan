#!/usr/bin/env python3
"""Tests for curriculum_retention session generation (stdlib only)."""

from __future__ import annotations

import re
import shutil
import tempfile
import unittest
from datetime import date, datetime, timezone
from pathlib import Path
from unittest.mock import patch

import curriculum_retention as cr
import generate_copilot_context as gcc

REPO = Path(__file__).resolve().parent.parent
COPILOT_SECTION = "Instructions for Microsoft Copilot — Option B"
COPILOT_MARKERS = (
    COPILOT_SECTION,
    "The retention tracker is authoritative for revision history",
    "Curriculum Master Index remains authoritative for topic completion",
    "scripts/curriculum_retention.py assess",
    "Select **2–3 historical revision topics**",
    "Never invent assessment results",
)


def retention_text() -> str:
    return (REPO / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")


def _isolated_retention_repo():
    tmp = Path(tempfile.mkdtemp())
    for name in (
        "Curriculum-Master-Index.md",
        "CURRICULUM_RETENTION.md",
        "CURRICULUM_REVIEW_LOG.md",
        "CURRICULUM_SESSION_STATE.md",
        "CURRICULUM_LESSON_STATE.json",
        "CURRICULUM_PATH_STATE.json",
        "CURRICULUM_PAUSE_STATE.json",
        "CURRICULUM_ACTIVITY_HISTORY.json",
        "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md",
        "CURRICULUM_ROADMAP_STATE.json",
        "CURRICULUM_TUTOR_PROTOCOL.md",
        "COPILOT_LEARNING_CONTEXT.md",
        "COPILOT_SESSION_CONTEXT.md",
    ):
        source = REPO / name
        if source.is_file():
            shutil.copy(source, tmp / name)
    patches = [
        patch.object(cr, "REPO_ROOT", tmp),
        patch.object(cr, "MASTER", tmp / "Curriculum-Master-Index.md"),
        patch.object(cr, "RETENTION", tmp / "CURRICULUM_RETENTION.md"),
        patch.object(cr, "REVIEW_LOG", tmp / "CURRICULUM_REVIEW_LOG.md"),
        patch.object(cr, "SESSION_STATE", tmp / "CURRICULUM_SESSION_STATE.md"),
        patch.object(cr, "LESSON_STATE", tmp / "CURRICULUM_LESSON_STATE.json"),
        patch.object(gcc, "REPO_ROOT", tmp),
        patch.object(gcc, "MASTER", tmp / "Curriculum-Master-Index.md"),
        patch.object(gcc, "RETENTION", tmp / "CURRICULUM_RETENTION.md"),
        patch.object(gcc, "REVIEW_LOG", tmp / "CURRICULUM_REVIEW_LOG.md"),
        patch.object(gcc, "SESSION_STATE", tmp / "CURRICULUM_SESSION_STATE.md"),
        patch.object(gcc, "PROTOCOL", tmp / "CURRICULUM_TUTOR_PROTOCOL.md"),
        patch.object(gcc, "OUTPUT", tmp / "COPILOT_LEARNING_CONTEXT.md"),
        patch.object(gcc, "SESSION_OUTPUT", tmp / "COPILOT_SESSION_CONTEXT.md"),
    ]
    return tmp, patches


class CopilotInstructionsTests(unittest.TestCase):
    def test_copilot_section_present(self) -> None:
        text = retention_text()
        for marker in COPILOT_MARKERS:
            self.assertIn(marker, text)

    def test_copilot_section_before_tracker(self) -> None:
        text = retention_text()
        copilot_at = text.index(COPILOT_SECTION)
        tracker_at = text.index("## Tracker")
        self.assertLess(copilot_at, tracker_at)

    def test_copilot_preserved_after_sync(self) -> None:
        live_before = retention_text()
        tmp, patches = _isolated_retention_repo()
        try:
            for item in patches:
                item.start()
            cr.cmd_sync()
            after = (tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
            for marker in COPILOT_MARKERS:
                self.assertIn(marker, after)
            self.assertEqual(len(cr.parse_tracker()), 11)
        finally:
            for item in reversed(patches):
                item.stop()
            shutil.rmtree(tmp, ignore_errors=True)
        self.assertEqual(retention_text(), live_before)

    def test_copilot_preserved_when_tracker_sections_regenerated(self) -> None:
        live_before = retention_text()
        tmp, patches = _isolated_retention_repo()
        try:
            for item in patches:
                item.start()
            prefix_before = (tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8").split("## Assessment model", 1)[0]
            states = cr.parse_tracker()
            order = sorted(states.keys(), key=cr.topic_sort_key)
            cr.write_retention(states, order)
            cr.cmd_session()
            prefix_after = (tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8").split("## Assessment model", 1)[0]
            self.assertEqual(prefix_before, prefix_after)
        finally:
            for item in reversed(patches):
                item.stop()
            shutil.rmtree(tmp, ignore_errors=True)
        self.assertEqual(retention_text(), live_before)


class SessionGenerationTests(unittest.TestCase):
    def test_ten_completed_topics_in_session(self) -> None:
        fixed = datetime(2026, 6, 15, 12, 0, 0, tzinfo=timezone.utc)
        body = cr.build_session_state_markdown(fixed)
        completed = cr.parse_master_completed()
        self.assertEqual(len(completed), 11)
        self.assertIn("**Total completed leaf topics** | 11", body)
        self.assertIn("## Exact Lesson Continuation State", body)
        due, _, _, not_assessed = cr.partition_revision_buckets(cr.parse_tracker(), fixed.date())
        for state in due + not_assessed:
            self.assertIn(f"`{state.topic_id}`", body)

    def test_unassessed_eligible_for_due_bucket(self) -> None:
        states = cr.parse_tracker()
        due, overdue, _, not_assessed = cr.partition_revision_buckets(states, date(2099, 1, 1))
        unassessed_count = sum(1 for state in states.values() if state.mastery == "not_assessed")
        self.assertEqual(len(not_assessed), unassessed_count)
        self.assertEqual(unassessed_count, 1)
        self.assertEqual(len(due), len(states))
        self.assertEqual(len(overdue), len(states) - unassessed_count)
        for state in not_assessed:
            self.assertIn(state, due)

    def test_session_deterministic_except_timestamp(self) -> None:
        fixed = datetime(2026, 1, 1, 0, 0, 0, tzinfo=timezone.utc)
        a = cr.build_session_state_markdown(fixed)
        b = cr.build_session_state_markdown(fixed)

        def strip_generated(line: str) -> str:
            if line.startswith("**Generated at:**"):
                return "**Generated at:** STRIPPED\n"
            return line

        self.assertEqual(
            [strip_generated(x) for x in a.splitlines()],
            [strip_generated(x) for x in b.splitlines()],
        )

    def test_last_assessment_date_comes_from_tracker(self) -> None:
        states = cr.parse_tracker()
        expected = cr.last_assessment_date(states)
        latest_review = max(
            (state.last_review for state in states.values() if state.last_review),
            default=None,
        )
        self.assertEqual(expected, latest_review)
        body = cr.build_session_state_markdown(
            datetime(2026, 1, 1, tzinfo=timezone.utc)
        )
        self.assertIn(f"**Last assessment date** | {expected}", body)
        self.assertIn("## Exact Lesson Continuation State", body)

    def test_master_index_filename_case(self) -> None:
        self.assertTrue((REPO / "Curriculum-Master-Index.md").is_file())
        self.assertFalse((REPO / "CURRICULUM_MASTER_INDEX.md").exists())


if __name__ == "__main__":
    unittest.main()