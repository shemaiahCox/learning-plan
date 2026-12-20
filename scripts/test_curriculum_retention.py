#!/usr/bin/env python3
"""Tests for curriculum_retention session generation (stdlib only)."""

from __future__ import annotations

import re
import unittest
from datetime import date, datetime, timezone
from pathlib import Path

import curriculum_retention as cr

REPO = Path(__file__).resolve().parent.parent


class SessionGenerationTests(unittest.TestCase):
    def test_ten_completed_topics_in_session(self) -> None:
        fixed = datetime(2026, 6, 15, 12, 0, 0, tzinfo=timezone.utc)
        body = cr.build_session_state_markdown(fixed)
        completed = cr.parse_master_completed()
        self.assertEqual(len(completed), 10)
        for tid in completed:
            self.assertIn(f"`{tid}`", body)

    def test_unassessed_eligible_for_due_bucket(self) -> None:
        states = cr.parse_tracker()
        due, overdue, _, not_assessed = cr.partition_revision_buckets(states, date(2099, 1, 1))
        self.assertEqual(len(not_assessed), 10)
        self.assertEqual(len(due), 10)
        self.assertEqual(len(overdue), 0)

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

    def test_no_fabricated_last_assessment_when_empty(self) -> None:
        states = cr.parse_tracker()
        self.assertIsNone(cr.last_assessment_date(states))
        body = cr.build_session_state_markdown(
            datetime(2026, 1, 1, tzinfo=timezone.utc)
        )
        self.assertIn("**Last assessment date** | —", body)

    def test_master_index_filename_case(self) -> None:
        self.assertTrue((REPO / "Curriculum-Master-Index.md").is_file())
        self.assertFalse((REPO / "CURRICULUM_MASTER_INDEX.md").exists())


if __name__ == "__main__":
    unittest.main()