#!/usr/bin/env python3
"""Tests for the compact Copilot session context."""

from __future__ import annotations

import json
import re
import unittest
from datetime import date

import curriculum_activity as activity
import curriculum_retention as cr
import generate_copilot_context as gcc

REPO = gcc.REPO_ROOT


def _fingerprint(text: str) -> str:
    match = re.search(r"\*\*Source fingerprint:\*\*\s*`([0-9a-f]+)`", text)
    if not match:
        raise AssertionError("missing source fingerprint")
    return match.group(1)


def _lesson_record(text: str) -> dict:
    section = text.split("## Exact lesson continuation", 1)[1]
    section = section.split("## Completed leaves", 1)[0]
    raw = section.split("```json", 1)[1].split("```", 1)[0]
    return json.loads(raw)


def _topic_ids(section: str) -> list[str]:
    return re.findall(r"`(\d+(?:\.\d+)+)`", section)


class CompactContextLiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.full = gcc.build_context()
        cls.compact = gcc.build_session_context()
        cls.index = gcc.parse_master_index()
        cls.lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))

    def test_generation_is_deterministic(self) -> None:
        self.assertEqual(self.compact, gcc.build_session_context())
        self.assertEqual(_fingerprint(self.full), _fingerprint(self.compact))
        self.assertIn(f"**Generated at:**", self.compact)
        generated = re.search(r"\*\*Generated at:\*\*\s*(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} UTC)", self.compact)
        self.assertIsNotNone(generated)
        self.assertIn("**Retention protocol version:** Option B v2", self.compact)

    def test_current_master_index_position(self) -> None:
        self.assertIn("| **Current Master Index leaf** | `1.6.4` Inheritance |", self.compact)
        self.assertIn("| **Leaf completion** | not complete |", self.compact)
        self.assertIn("| **Last completed leaf** | `1.6.3` Classes |", self.compact)
        self.assertIn("| **Completed leaves** | 11 |", self.compact)
        self.assertIn("Previous leaf in Master Index order: `1.6.3` Classes", self.compact)
        self.assertEqual(len(self.index.completed_leaves), 11)
        self.assertTrue(gcc.find_leaf(self.index, "1.6.3").completed)
        self.assertFalse(gcc.find_leaf(self.index, "1.6.4").completed)

    def test_exact_lesson_continuation_comes_from_state_file(self) -> None:
        record = _lesson_record(self.compact)
        self.assertEqual(record, self.lesson)
        self.assertEqual(record["current_module_id"], "1.6.4")
        self.assertEqual(record["last_lesson_id"], "1.6.3.11")
        self.assertEqual(record["last_lesson_title"], "Method overriding and super")
        self.assertEqual(record["last_lesson_status"], "completed")
        self.assertEqual(record["next_lesson_id"], "1.6.4.1")
        self.assertEqual(record["next_lesson_title"], "Inheritance models and composition")
        self.assertEqual(record["next_lesson_status"], "not_started")
        self.assertEqual(record["last_session_date"], self.lesson["last_session_date"])
        self.assertIn("**Parent module complete:** no", self.compact)
        source = (REPO / "scripts" / "generate_copilot_context.py").read_text(encoding="utf-8")
        self.assertNotIn("1.6.3.6", source)
        self.assertNotIn("Class Inheritance Using extends", source)

    def test_completed_topic_ids_are_preserved_and_future_curriculum_is_limited(self) -> None:
        completed_section = self.compact.split("## Completed leaves", 1)[1].split("## Current incomplete leaf", 1)[0]
        for topic in self.index.completed_leaves:
            self.assertIn(f"`{topic.topic_id}` {topic.name}", completed_section)
        self.assertIn("`1.6.3` Classes", completed_section)
        self.assertIn("`1.6.4` Inheritance — not complete", self.compact)
        self.assertIn("not eligible for `assess`", self.compact)
        orientation = self.compact.split("## Next Master Index leaves", 1)[1].split("---", 1)[0]
        self.assertEqual(_topic_ids(orientation), ["2.1", "2.2", "2.3"])
        self.assertNotIn("`11.18`", self.compact)
        self.assertIn("`11.18`", self.full)
        self.assertNotIn("`12.1`", self.compact)
        self.assertIn("`12.1`", self.full)
        self.assertIn("`1.6.3.11` Method overriding and super", self.compact)

    def test_retention_priority_order_and_actionable_topics(self) -> None:
        headings = [
            "### 1. Overdue reviews",
            "### 2. needs_reinforcement",
            "### 3. incomplete",
            "### 4. developing",
            "### 5. Due not_assessed topics",
            "### 6. Other due topics",
            "### 7. Upcoming reviews",
        ]
        positions = [self.compact.index(heading) for heading in headings]
        self.assertEqual(positions, sorted(positions))
        as_of = gcc.generation_date(gcc.parse_session_generated_at())
        groups = {
            heading: [state.topic_id for state in topics]
            for heading, topics, _omitted in gcc.retention_priority_groups(cr.parse_tracker(), as_of)
        }
        due = self.compact.split("### 5. Due not_assessed topics", 1)[1].split("### 6. Other due topics", 1)[0]
        self.assertEqual(_topic_ids(due), groups["5. Due not_assessed topics"])
        other_due = self.compact.split("### 6. Other due topics", 1)[1].split("### 7. Upcoming reviews", 1)[0]
        self.assertEqual(_topic_ids(other_due), groups["6. Other due topics"])
        upcoming = self.compact.split("### 7. Upcoming reviews", 1)[1].split("---", 1)[0]
        upcoming_ids = _topic_ids(upcoming)
        self.assertTrue(upcoming_ids)
        self.assertLessEqual(len(upcoming_ids), 5)
        tracker = cr.parse_tracker()
        for topic_id in upcoming_ids:
            self.assertIn(topic_id, tracker)
            self.assertIsNotNone(tracker[topic_id].next_review)
        recent = self.compact.split("## Recent assessment evidence", 1)[1].split("---", 1)[0]
        log = (REPO / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        latest_heading = [line for line in log.splitlines() if line.startswith("## 20")][-1]
        latest_topic = latest_heading.split("`")[1]
        self.assertIn(f"`{latest_topic}`", recent)
        self.assertLessEqual(recent.count("\n- "), 5)

    def test_handoff_schemas_are_sufficient_without_the_full_context(self) -> None:
        handoff = self.compact.split("## End-of-session handoff", 1)[1]
        self.assertNotIn("## Section 3: Curriculum Master Index", self.compact)
        for token in (
            '"completion"',
            '"topic_id"',
            '"mark_complete"',
            '"summary"',
            '"evidence"',
            '"assessments"',
            '"reviewed_at"',
            '"recall"',
            '"technical_reasoning"',
            '"practical_application"',
            '"source"',
            '"notes"',
            '"lesson_progress"',
            '"module_id"',
            '"last_lesson_id"',
            '"last_lesson_title"',
            '"last_lesson_status"',
            '"next_lesson_id": null',
            '"next_lesson_title": null',
            '"next_lesson_status": "not_determined"',
            '"last_session_date"',
            "pending_after_sync",
            '"checkpoint_type"',
            '"pause_context"',
            "py scripts/curriculum_retention.py checkpoint --check <file>",
            "py scripts/curriculum_retention.py checkpoint <file>",
            "py scripts/generate_copilot_context.py",
            "python3",
            "Do not pass `checkpoint_type` or `pause_context` to `lesson` or `assess`",
            "A completed sublesson does not set `mark_complete` to true",
        ):
            self.assertIn(token, handoff)
        self.assertIn("Continue my curriculum", self.compact)
        self.assertIn("A completed sublesson does not complete the parent Master Index leaf.", self.compact)

    def test_session_context_is_self_contained_for_a_new_conversation(self) -> None:
        required = (
            "## Continuation behaviour",
            "Treat this document as the primary session context.",
            "Do not require additional instructions",
            "says `Continue`",
            "## Tutor protocol",
            "brief, skippable refresher",
            "2–3 spaced-repetition questions",
            "| Recall |",
            "integer 0–2",
            "After each subtopic, emit a JSON checkpoint automatically.",
            "### Pause and resume",
            "### Subtopic completion",
            "| **Current subtopic** | `1.6.4.1` Inheritance models and composition |",
            "| **Current learning activity** | None active |",
            "| **Last completed learning activity** |",
            "| **Last completed activity assessment** | 6/6 (Strong) |",
            "| **Current concept** | Not applicable |",
            "| **Next official lesson** | `1.6.4.1` Inheritance models and composition |",
            "| **Last pause date** | Not paused |",
            "| **Last completed subtopic** | `1.6.3.11` Method overriding and super |",
            "| **Exact stop point** |",
            "| **Outstanding exercises** | None recorded |",
            "| **Concepts already covered** |",
            "| **Misconceptions requiring reinforcement** | None recorded |",
            "| **Exact pause/resume position** |",
            "| **Next learning action** |",
            "## Option B v2: Checkpoint JSON Schema and Validation Rules",
            "`unanswered_exercises`",
            "`assessment_evidence`",
            "### Automatic checkpoint triggers",
            "`Pause`: generate a `PAUSE` checkpoint.",
            "`Stop`: generate a `PAUSE` checkpoint.",
            "`Where am I?`",
            "`What's next?`",
            "`Review`: start spaced-repetition questions",
            "`Complete a subtopic`: generate a `COMPLETION` checkpoint only after demonstrated understanding",
            "Session ended: generate an `END_OF_SESSION` checkpoint.",
            "Do not invent an ID or title",
            "## Assessment context",
            "### Latest assessment results",
            "recall 2",
            "### Demonstrated understanding",
            "### Misconceptions and weak areas",
            "practical application 1",
            "### Incomplete assessments",
            "_No incomplete scored reviews._",
            "## Retention context",
            "### 1. Overdue reviews",
            "## Checkpoint instructions",
            "### COMPLETION checkpoint",
            "### PAUSE checkpoint",
            "### REVIEW checkpoint",
            "### END_OF_SESSION checkpoint",
            "## Option B v2: Checkpoint JSON Schema and Validation Rules",
            "### Applying checkpoints via Cursor",
            "GitHub remains the source of truth.",
            "Never fabricate historical progress",
        )
        for token in required:
            self.assertIn(token, self.compact)
        self.assertNotIn("See CURRICULUM_TUTOR_PROTOCOL.md for the teaching rules", self.compact)
        self.assertIn("| **Next official lesson** | `1.6.4.1` Inheritance models and composition |", self.compact)
        action = self.compact.split("| **Next learning action** |", 1)[1].split("|", 1)[0]
        self.assertIn("1.6.4.1", action)
        self.assertIn("Inheritance models and composition", action)
        history = json.loads((REPO / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"))
        latest = activity.last_completed(history)
        self.assertIsNotNone(latest)
        self.assertIn(latest["activity_title"], self.compact)
        self.assertNotIn(f"{latest['activity_title']} (in_progress; unnumbered)", self.compact)
        recent_titles = [item["activity_title"] for item in activity.recent_completed(3, history)]
        recent_section = self.compact.split("### Recently completed learning activities", 1)[1].split("---", 1)[0]
        for title in recent_titles:
            self.assertIn(title, recent_section)

    def test_full_and_compact_contexts_share_authoritative_position(self) -> None:
        self.assertIn("`1.6.4`", self.full)
        self.assertIn("**Parent module complete** | no", self.full)
        self.assertIn("**Parent module complete:** no", self.compact)
        self.assertIn("Inheritance models and composition", self.full)
        self.assertIn("Inheritance models and composition", self.compact)
        self.assertIn("## Section 5: End-of-session handoff protocol", self.full)


class RetentionSelectionTests(unittest.TestCase):
    def test_large_history_keeps_every_overdue_and_weak_topic(self) -> None:
        states: dict[str, cr.TopicState] = {}
        for number in range(1, 31):
            states[f"8.{number}"] = cr.TopicState(
                topic_id=f"8.{number}",
                name=f"Unassessed {number}",
                mastery="not_assessed",
            )
        for number in range(1, 6):
            states[f"7.{number}"] = cr.TopicState(
                topic_id=f"7.{number}",
                name=f"Overdue {number}",
                mastery="strong",
                last_review="2026-01-01",
                next_review="2026-01-08",
                recall=2,
                technical_reasoning=2,
                practical_application=2,
                total=6,
            )
        states["6.1"] = cr.TopicState(
            topic_id="6.1",
            name="Needs work",
            mastery="needs_reinforcement",
            last_review="2026-12-01",
            next_review="2027-01-01",
            recall=0,
            technical_reasoning=1,
            practical_application=0,
            total=1,
        )
        states["6.2"] = cr.TopicState(
            topic_id="6.2",
            name="Still weak",
            mastery="needs_reinforcement",
            last_review="2026-12-01",
            next_review="2026-12-02",
            recall=1,
            technical_reasoning=0,
            practical_application=1,
            total=2,
        )
        states["4.1"] = cr.TopicState(
            topic_id="4.1",
            name="Developing later",
            mastery="developing",
            last_review="2026-12-01",
            next_review="2027-02-01",
            recall=1,
            technical_reasoning=2,
            practical_application=1,
            total=4,
        )
        groups = dict(
            (heading, (shown, omitted))
            for heading, shown, omitted in gcc.retention_priority_groups(states, date(2026, 12, 21))
        )
        overdue_ids = [state.topic_id for state in groups["1. Overdue reviews"][0]]
        self.assertEqual(overdue_ids, ["6.2", "7.1", "7.2", "7.3", "7.4", "7.5"])
        self.assertEqual(groups["1. Overdue reviews"][1], 0)
        weak_ids = [state.topic_id for state in groups["2. needs_reinforcement"][0]]
        self.assertEqual(weak_ids, ["6.1", "6.2"])
        self.assertEqual([state.topic_id for state in groups["4. developing"][0]], ["4.1"])
        shown_unassessed = [state.topic_id for state in groups["5. Due not_assessed topics"][0]]
        self.assertEqual(shown_unassessed, [f"8.{number}" for number in range(1, 13)])
        self.assertEqual(groups["5. Due not_assessed topics"][1], 18)
        rendered = gcc.format_retention_priorities(states, [], date(2026, 12, 21))
        for topic_id in ("6.1", "6.2", "7.1", "7.5", "4.1"):
            self.assertIn(f"`{topic_id}`", rendered)
        self.assertIn("_Omitted 18 further topics", rendered)
        self.assertNotIn("`8.13`", rendered)

    def test_recent_selection_prefers_weak_evidence_and_keeps_the_newest(self) -> None:
        entries = []
        for index in range(8):
            entries.append(
                gcc.ReviewLogEntry(
                    reviewed_at=f"2026-12-{index + 1:02d}",
                    topic_id=f"1.{index + 1}",
                    name=f"Topic {index + 1}",
                    fields={
                        "recall": "2",
                        "technical_reasoning": "2",
                        "practical_application": "2",
                        "classification": "strong",
                    },
                )
            )
        entries[1].fields = {
            "recall": "0",
            "technical_reasoning": "1",
            "practical_application": "0",
            "classification": "needs_reinforcement",
            "notes": "Confused the binding.",
        }
        selected = gcc.select_recent_assessments(entries, limit=5)
        selected_ids = [entry.topic_id for entry in selected]
        self.assertIn("1.2", selected_ids)
        self.assertEqual(selected_ids[0], "1.8")
        self.assertLessEqual(len(selected), 5)
        rendered = gcc.format_recent_assessments(entries)
        self.assertIn("Confused the binding.", rendered)


class CompactWriteTests(unittest.TestCase):
    def test_write_context_creates_both_files_without_changing_completion(self) -> None:
        import shutil
        import tempfile
        from pathlib import Path

        import test_copilot_context as fixtures

        tmp = Path(tempfile.mkdtemp())
        patches = []
        try:
            fixtures._copy_sources(tmp)
            patches = fixtures._patch_repo(tmp)
            for patch in patches:
                patch.start()
            master_before = (tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
            retention_before = (tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
            log_before = (tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
            lesson_before = (tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8")
            gcc.write_context()
            self.assertTrue((tmp / "COPILOT_LEARNING_CONTEXT.md").is_file())
            compact = (tmp / "COPILOT_SESSION_CONTEXT.md").read_text(encoding="utf-8")
            self.assertIn("## End-of-session handoff", compact)
            self.assertIn('"lesson_progress"', compact)
            self.assertEqual((tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8"), master_before)
            self.assertEqual((tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8"), retention_before)
            self.assertEqual((tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8"), log_before)
            self.assertEqual((tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"), lesson_before)
            self.assertIn("[ ]", master_before)
            self.assertIn("`1.6.3` Classes", master_before)
        finally:
            for patch in patches:
                patch.stop()
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
