#!/usr/bin/env python3
"""Tests for unified Copilot context generation and handoff validation."""

from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import curriculum_retention as cr
import generate_copilot_context as gcc

REPO = Path(__file__).resolve().parent.parent
SOURCE_NAMES = (
    "Curriculum-Master-Index.md",
    "CURRICULUM_RETENTION.md",
    "CURRICULUM_REVIEW_LOG.md",
    "CURRICULUM_SESSION_STATE.md",
    "CURRICULUM_TUTOR_PROTOCOL.md",
    "CURRICULUM_LESSON_STATE.json",
    "CURRICULUM_PATH_STATE.json",
    "CURRICULUM_PAUSE_STATE.json",
    "CURRICULUM_ACTIVITY_HISTORY.json",
    "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md",
    "CURRICULUM_ROADMAP_STATE.json",
    "README.md",
)


def _copy_sources(dest: Path) -> None:
    for name in SOURCE_NAMES:
        shutil.copy2(REPO / name, dest / name)


_INCOMPLETE_CLASSES_LESSON = {
    "current_module_id": "1.6.3",
    "current_module_title": "Classes",
    "last_lesson_id": "1.6.3.8",
    "last_lesson_title": "Instance methods and public fields",
    "last_lesson_status": "completed",
    "next_lesson_id": "1.6.3.9",
    "next_lesson_title": "Getters, setters, and private fields",
    "next_lesson_status": "not_started",
    "last_session_date": "2026-12-27",
}

_INCOMPLETE_CLASSES_PAUSE = {
    "paused": False,
    "checkpoint_type": None,
    "paused_at": None,
    "module_id": "1.6.3",
    "module_title": "Classes",
    "lesson_id": "1.6.3.8",
    "lesson_title": "Instance methods and public fields",
    "lesson_status": "completed",
    "last_completed_lesson_id": "1.6.3.8",
    "last_completed_lesson_title": "Instance methods and public fields",
    "concepts_covered": [],
    "completed_exercises": [],
    "unanswered_exercises": [],
    "misconceptions": [],
    "next_teaching_action": None,
    "assessment_evidence": [],
    "last_session_date": "2026-12-27",
}


def rewind_incomplete_classes_fixture(tmp: Path) -> None:
    """Keep isolated progression tests on the incomplete 1.6.3 Classes baseline."""
    master_path = tmp / "Curriculum-Master-Index.md"
    master = master_path.read_text(encoding="utf-8")
    replacements = (
        ("**Progress:** 11 topics completed", "**Progress:** 10 topics completed"),
        ("| **Current module** | `1.6.4` Inheritance |", "| **Current module** | `1.6.3` Classes |"),
        ("| **Next module** | `1.6.4` Inheritance |", "| **Next module** | `1.6.3` Classes |"),
        ("| **Last completed module** | `1.6.3` Classes |", "| **Last completed module** | `1.6.2` Constructors |"),
        (
            "| [x]    | `1.6.3` Classes                  | Classes combine constructors, methods, accessors, static members, and inheritance with super.                                                                    | —       |",
            "| [ ]    | `1.6.3` Classes                  | —                                                                    | —       |",
        ),
        (
            "| [x]    | `1.6.3.9` Getters, setters, and private fields | Getters and setters control access; `#` fields stay private to the class. | —       |",
            "| [ ]    | `1.6.3.9` Getters, setters, and private fields | —                                                              | —       |",
        ),
        (
            "| [x]    | `1.6.3.10` Static methods and static properties | Static methods and properties belong to the class, not each instance. | —       |",
            "| [ ]    | `1.6.3.10` Static methods and static properties | —                                                             | —       |",
        ),
        (
            "| [x]    | `1.6.3.11` Method overriding and super | Overridden methods replace inherited behaviour; `super` calls the parent. | —       |",
            "| [ ]    | `1.6.3.11` Method overriding and super | —                                                                  | —       |",
        ),
    )
    for old, new in replacements:
        master = master.replace(old, new)
    master_path.write_text(master, encoding="utf-8")

    (tmp / "CURRICULUM_LESSON_STATE.json").write_text(
        json.dumps(_INCOMPLETE_CLASSES_LESSON, indent=2) + "\n",
        encoding="utf-8",
    )
    (tmp / "CURRICULUM_PAUSE_STATE.json").write_text(
        json.dumps(_INCOMPLETE_CLASSES_PAUSE, indent=2) + "\n",
        encoding="utf-8",
    )

    retention_path = tmp / "CURRICULUM_RETENTION.md"
    retention = retention_path.read_text(encoding="utf-8")
    retention = retention.replace(
        "**Tracked topics:** 11 (completed leaf topics from Master Index)",
        "**Tracked topics:** 10 (completed leaf topics from Master Index)",
    )
    retention = retention.replace(
        "| `1.6.3` | Classes | not_assessed | — | — | 0 | — | — | — | — |\n",
        "",
    )
    due_start = retention.find("## Due for review")
    due_end = retention.find("## Structured assessment")
    if due_start != -1 and due_end != -1:
        retention = (
            retention[:due_start]
            + "## Due for review\n\n"
            + "_None — all tracked topics are scheduled ahead of today._\n\n\n"
            + retention[due_end:]
        )
    retention_path.write_text(retention, encoding="utf-8")


def _patch_repo(tmp: Path):
    mapping_cr = {
        "REPO_ROOT": tmp,
        "MASTER": tmp / "Curriculum-Master-Index.md",
        "RETENTION": tmp / "CURRICULUM_RETENTION.md",
        "REVIEW_LOG": tmp / "CURRICULUM_REVIEW_LOG.md",
        "SESSION_STATE": tmp / "CURRICULUM_SESSION_STATE.md",
        "LESSON_STATE": tmp / "CURRICULUM_LESSON_STATE.json",
    }
    mapping_gcc = {
        "REPO_ROOT": tmp,
        "MASTER": tmp / "Curriculum-Master-Index.md",
        "RETENTION": tmp / "CURRICULUM_RETENTION.md",
        "REVIEW_LOG": tmp / "CURRICULUM_REVIEW_LOG.md",
        "SESSION_STATE": tmp / "CURRICULUM_SESSION_STATE.md",
        "PROTOCOL": tmp / "CURRICULUM_TUTOR_PROTOCOL.md",
        "OUTPUT": tmp / "COPILOT_LEARNING_CONTEXT.md",
        "SESSION_OUTPUT": tmp / "COPILOT_SESSION_CONTEXT.md",
    }
    patches = [patch.object(cr, key, value) for key, value in mapping_cr.items()]
    patches.extend(patch.object(gcc, key, value) for key, value in mapping_gcc.items())
    return patches


class _PatchedRepoTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        _copy_sources(self.tmp)
        rewind_incomplete_classes_fixture(self.tmp)
        self._patches = _patch_repo(self.tmp)
        for item in self._patches:
            item.start()
        cr.cmd_session()

    def tearDown(self) -> None:
        for item in self._patches:
            item.stop()
        shutil.rmtree(self.tmp, ignore_errors=True)


class HierarchyAndPositionTests(unittest.TestCase):
    def test_hierarchy_matches_master_index_leaves(self) -> None:
        index = gcc.parse_master_index()
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(len(index.leaves), 10)
        self.assertIn("1.6.3", index.leaf_ids)
        self.assertIn("11.18", index.leaf_ids)
        self.assertIn("12.1", index.leaf_ids)
        self.assertIn("12.16", index.leaf_ids)
        self.assertNotIn("1.5", index.leaf_ids)
        self.assertNotIn("1.6", index.leaf_ids)
        for topic in index.leaves:
            self.assertIn(f"`{topic.topic_id}`", master)
            self.assertTrue(topic.is_leaf)

    def test_completion_states_match_master_index(self) -> None:
        index = gcc.parse_master_index()
        completed = cr.parse_master_completed()
        self.assertEqual(index.completed_leaf_ids, set(completed))
        self.assertEqual(len(index.completed_leaves), 11)
        current = gcc.find_leaf(index, "1.6.4")
        self.assertIsNotNone(current)
        assert current is not None
        self.assertFalse(current.completed)
        done = gcc.find_leaf(index, "1.6.3")
        self.assertIsNotNone(done)
        assert done is not None
        self.assertTrue(done.completed)

    def test_learning_position_matches_master_index(self) -> None:
        text = gcc.build_context()
        position = cr.parse_master_learning_position()
        self.assertIn("**Current module ID** | `1.6.4`", text)
        self.assertIn("**Current module title** | Inheritance", text)
        self.assertIn(position["Last completed module"], text)
        self.assertIn(position["Next module"], text)
        self.assertIn("11 leaf topics completed", text)
        self.assertIn("Continue Module [ID]", text)
        self.assertIn("Continue my curriculum", text)
        self.assertIn("## Exact Lesson Continuation State", text)
        self.assertIn("use the supplied learning context and follow the Option B protocol", text)
        self.assertIn("### Completion JSON schema", text)
        self.assertIn("### Lesson progress JSON schema", text)
        self.assertIn('"mark_complete": true', text)
        self.assertIn("completion.summary", text)
        self.assertIn("curriculum_retention.py lesson", text)
        lesson = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertIn(f"`{lesson['last_lesson_id']}` {lesson['last_lesson_title']}", text)
        self.assertIn("**Parent module complete** | no", text)
        self.assertIn("**Current learning activity** | None active", text)
        last_activity = json.loads((REPO / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"))
        import curriculum_activity as activity
        latest = activity.last_completed(last_activity)
        self.assertIsNotNone(latest)
        self.assertIn(f"**Last completed learning activity** | {latest['activity_title']}", text)
        self.assertIn("**Current concept** | Not applicable", text)
        self.assertIn("**Next official lesson** | `1.6.4.1` Inheritance models and composition", text)
        self.assertIn("**Pause status** | Not paused", text)
        self.assertIn("## Option B v2: Checkpoint JSON Schema and Validation Rules", text)
        self.assertIn("`1.6.3.11` Method overriding and super", text)
        protocol = (REPO / "CURRICULUM_TUTOR_PROTOCOL.md").read_text(encoding="utf-8")
        self.assertIn("Continue my curriculum", protocol)
        self.assertIn("lesson_progress", protocol)

    def test_parent_groupings_are_not_assessable_leaves(self) -> None:
        index = gcc.parse_master_index()
        errors = gcc.validate_assessments_payload(
            {
                "assessments": [
                    {
                        "topic_id": "1.6",
                        "reviewed_at": "2026-12-21",
                        "recall": 2,
                        "technical_reasoning": 2,
                        "practical_application": 2,
                    }
                ]
            },
            index.completed_leaf_ids,
            index.leaf_ids,
        )
        self.assertTrue(errors)
        self.assertTrue(any("not a Master Index leaf" in err for err in errors))


class RetentionContextTests(unittest.TestCase):
    def test_retention_topic_ids_match_tracker(self) -> None:
        text = gcc.build_context()
        states = cr.parse_tracker()
        self.assertEqual(len(states), 11)
        for topic_id in states:
            self.assertIn(f"`{topic_id}`", text)
        self.assertIn("Completed leaf topics eligible for assessment", text)
        self.assertIn("`1.6.2` Constructors", text)
        eligible = text.split("### Completed leaf topics eligible for assessment", 1)[1]
        eligible = eligible.split("### Latest assessment scores", 1)[0]
        self.assertIn("`1.6.2` Constructors", eligible)
        self.assertIn("`1.6.3` Classes", eligible)
        self.assertNotIn("`1.6.4`", eligible)

    def test_does_not_invent_scores_or_history(self) -> None:
        text = gcc.build_context()
        tracker = (REPO / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        for topic_id in ("1.1", "1.2", "1.3"):
            row = next(line for line in tracker.splitlines() if line.startswith(f"| `{topic_id}` |"))
            self.assertIn(row, text)
        self.assertNotIn("`9.9.9`", text)


class AssessmentSchemaTests(unittest.TestCase):
    def setUp(self) -> None:
        self.index = gcc.parse_master_index()

    def test_complete_schema_is_accepted(self) -> None:
        payload = {
            "assessments": [
                {
                    "topic_id": "1.6.2",
                    "reviewed_at": "2026-12-21",
                    "recall": 2,
                    "technical_reasoning": 1,
                    "practical_application": 2,
                    "source": "copilot",
                    "notes": "Observed constructor explanation.",
                }
            ]
        }
        self.assertEqual(
            gcc.validate_assessments_payload(
                payload, self.index.completed_leaf_ids, self.index.leaf_ids
            ),
            [],
        )

    def test_missing_dimension_is_allowed_for_partial_review(self) -> None:
        payload = {
            "assessments": [
                {
                    "topic_id": "1.3",
                    "reviewed_at": "2026-12-21",
                    "recall": 1,
                    "technical_reasoning": 2,
                    "source": "copilot",
                }
            ]
        }
        self.assertEqual(
            gcc.validate_assessments_payload(
                payload, self.index.completed_leaf_ids, self.index.leaf_ids
            ),
            [],
        )

    def test_missing_all_dimensions_is_rejected(self) -> None:
        payload = {"assessments": [{"topic_id": "1.3", "reviewed_at": "2026-12-21"}]}
        errors = gcc.validate_assessments_payload(
            payload, self.index.completed_leaf_ids, self.index.leaf_ids
        )
        self.assertTrue(any("no scored dimensions" in err for err in errors))

    def test_multiple_assessments_in_one_session(self) -> None:
        payload = {
            "assessments": [
                {
                    "topic_id": "1.1",
                    "reviewed_at": "2026-12-21",
                    "recall": 2,
                    "technical_reasoning": 2,
                    "practical_application": 1,
                },
                {
                    "topic_id": "1.5.2",
                    "reviewed_at": "2026-12-21",
                    "recall": 1,
                },
            ]
        }
        self.assertEqual(
            gcc.validate_assessments_payload(
                payload, self.index.completed_leaf_ids, self.index.leaf_ids
            ),
            [],
        )

    def test_legacy_module_handoff_schema_is_rejected(self) -> None:
        payload = {
            "module_id": "1.6.3",
            "assessment_scores": {"recall": 2},
        }
        errors = gcc.validate_assessments_payload(
            payload, self.index.completed_leaf_ids, self.index.leaf_ids
        )
        self.assertTrue(errors)

    def test_incomplete_current_leaf_is_rejected_before_completion(self) -> None:
        payload = {
            "assessments": [
                {
                    "topic_id": "1.6.4",
                    "reviewed_at": "2026-12-21",
                    "recall": 2,
                    "technical_reasoning": 2,
                    "practical_application": 2,
                }
            ]
        }
        errors = gcc.validate_assessments_payload(
            payload, self.index.completed_leaf_ids, self.index.leaf_ids
        )
        self.assertTrue(any("not a completed leaf" in err for err in errors))

    def test_completion_summary_required_when_marking_complete(self) -> None:
        errors = gcc.validate_completion_payload(
            {
                "completion": {
                    "topic_id": "1.6.3",
                    "mark_complete": True,
                    "summary": "Classes bundle instance state with methods on a shared prototype.",
                    "evidence": "Defined a class and explained instance vs prototype methods.",
                }
            },
            self.index.leaf_ids,
        )
        self.assertEqual(errors, [])

    def test_completion_summary_rejected_when_missing(self) -> None:
        errors = gcc.validate_completion_payload(
            {
                "completion": {
                    "topic_id": "1.6.3",
                    "mark_complete": True,
                    "evidence": "Answered class questions.",
                }
            },
            self.index.leaf_ids,
        )
        self.assertTrue(any("completion.summary" in err for err in errors))

    def test_incomplete_completion_must_not_invent_summary(self) -> None:
        errors = gcc.validate_completion_payload(
            {
                "completion": {
                    "topic_id": "1.6.3",
                    "mark_complete": False,
                    "summary": None,
                    "evidence": "Could not explain extends.",
                }
            },
            self.index.leaf_ids,
        )
        self.assertEqual(errors, [])

    def test_parent_grouping_cannot_be_completed(self) -> None:
        errors = gcc.validate_completion_payload(
            {
                "completion": {
                    "topic_id": "1.6",
                    "mark_complete": True,
                    "summary": "Should be rejected.",
                }
            },
            self.index.leaf_ids,
        )
        self.assertTrue(any("not a Master Index leaf" in err for err in errors))


class GenerationSafetyTests(_PatchedRepoTest):
    def test_generation_is_deterministic(self) -> None:
        first = gcc.build_context()
        second = gcc.build_context()
        self.assertEqual(first, second)

    def test_generation_does_not_modify_authoritative_files(self) -> None:
        before = {
            name: (self.tmp / name).read_text(encoding="utf-8") for name in SOURCE_NAMES
        }
        gcc.write_context()
        for name, text in before.items():
            self.assertEqual((self.tmp / name).read_text(encoding="utf-8"), text)
        generated = (self.tmp / "COPILOT_LEARNING_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("## Section 1: Copilot operating instructions", generated)
        self.assertIn("## Section 5: End-of-session handoff protocol", generated)
        self.assertIn('"assessments"', generated)
        self.assertIn("use the supplied learning context and follow the Option B protocol", generated)

    def test_historical_review_log_is_preserved(self) -> None:
        log_path = self.tmp / "CURRICULUM_REVIEW_LOG.md"
        historical = (
            "## 2026-12-01 — `1.1` Execution Contexts\n\n"
            "| Field | Value |\n| --- | --- |\n| recall | 2 |\n| notes | historical |\n\n---\n\n"
        )
        existing = log_path.read_text(encoding="utf-8")
        marker = "\n---\n"
        head, separator, tail = existing.partition(marker)
        original = head + separator + "\n" + historical + tail.lstrip("\n")
        log_path.write_text(original, encoding="utf-8")
        gcc.write_context()
        self.assertEqual(log_path.read_text(encoding="utf-8"), original)
        generated = (self.tmp / "COPILOT_LEARNING_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("## 2026-12-01 — `1.1` Execution Contexts", log_path.read_text(encoding="utf-8"))
        self.assertIn("notes | historical", log_path.read_text(encoding="utf-8"))
        self.assertIn("2026-12-23 — `1.5.1` Call Stack", generated)

    def test_missing_source_file_fails_safely(self) -> None:
        (self.tmp / "Curriculum-Master-Index.md").unlink()
        with self.assertRaises(gcc.ContextGenerationError):
            gcc.build_context()

    def test_malformed_master_index_fails_safely(self) -> None:
        with self.assertRaises(gcc.ContextGenerationError):
            gcc.parse_master_index("# Empty\n\n## 1 — Broken\n\n| Status | Topic |\n| [x] | not-a-topic |\n")

    def test_newly_completed_topic_becomes_eligible_after_sync(self) -> None:
        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8")
        master_path.write_text(
            master.replace(
                "| [ ]    | `1.6.3` Classes                  |",
                "| [x]    | `1.6.3` Classes                  |",
            ),
            encoding="utf-8",
        )
        index_before_sync = gcc.parse_master_index(
            master_path.read_text(encoding="utf-8")
        )
        self.assertIn("1.6.3", index_before_sync.completed_leaf_ids)
        self.assertNotIn("1.6.3", cr.parse_tracker())

        self.assertEqual(cr.cmd_sync(), 0)
        self.assertIn("1.6.3", cr.parse_tracker())

        payload = {
            "assessments": [
                {
                    "topic_id": "1.6.3",
                    "reviewed_at": "2026-12-21",
                    "recall": 2,
                    "technical_reasoning": 1,
                    "practical_application": 2,
                    "source": "copilot",
                    "notes": "Explained class fields and methods.",
                }
            ]
        }
        self.assertEqual(
            gcc.validate_assessments_payload(
                payload,
                gcc.parse_master_index(master_path.read_text(encoding="utf-8")).completed_leaf_ids,
                gcc.parse_master_index(master_path.read_text(encoding="utf-8")).leaf_ids,
            ),
            [],
        )
        assess_path = self.tmp / "assessment.json"
        assess_path.write_text(json.dumps(payload), encoding="utf-8")
        log_before = (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        self.assertEqual(cr.cmd_assess(assess_path), 0)
        log_after = (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        self.assertIn("`1.6.3` Classes", log_after)
        self.assertIn("Explained class fields and methods.", log_after)
        self.assertNotEqual(log_before, log_after)
        generated = (self.tmp / "COPILOT_LEARNING_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("`1.6.3` Classes", generated)

    def test_assess_does_not_rewrite_prior_log_entries(self) -> None:
        log_path = self.tmp / "CURRICULUM_REVIEW_LOG.md"
        historical = (
            "# Curriculum Review Log\n\n"
            "Append-only history of retention assessments. **Do not edit or delete** prior entries.\n\n"
            "---\n\n"
            "## 2026-12-01 — `1.1` Execution Contexts\n\n"
            "| Field | Value |\n| --- | --- |\n| recall | 2 |\n| notes | keep-me |\n\n---\n\n"
        )
        log_path.write_text(historical, encoding="utf-8")
        payload = {
            "assessments": [
                {
                    "topic_id": "1.2",
                    "reviewed_at": "2026-12-21",
                    "recall": 1,
                    "technical_reasoning": 1,
                    "practical_application": 1,
                    "source": "copilot",
                }
            ]
        }
        assess_path = self.tmp / "assessment.json"
        assess_path.write_text(json.dumps(payload), encoding="utf-8")
        self.assertEqual(cr.cmd_assess(assess_path), 0)
        log_after = log_path.read_text(encoding="utf-8")
        self.assertIn("notes | keep-me", log_after)
        self.assertIn("## 2026-12-01 — `1.1` Execution Contexts", log_after)
        self.assertIn("`1.2`", log_after)
        self.assertLess(log_after.index("keep-me"), log_after.index("`1.2`"))


class LiveRepoUnchangedByReadOnlyGenerationTests(unittest.TestCase):
    def test_live_review_log_matches_recorded_reviews(self) -> None:
        log = (REPO / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        self.assertIn("## 2026-12-21 — `1.3` Closures", log)
        self.assertIn("## 2026-12-21 — `1.4` Objects & References", log)
        self.assertIn("## 2026-12-21 — `1.5.2` Event Loop", log)
        self.assertIn("## 2026-12-21 — `1.5.3` Microtasks vs Macrotasks", log)
        self.assertNotIn("_No reviews recorded yet._", log)
        self.assertNotIn("`9.9.9`", log)


def _lesson_payload(**overrides: object) -> dict:
    progress = {
        "module_id": "1.6.3",
        "last_lesson_id": "1.6.3.6",
        "last_lesson_title": "Class Inheritance Using extends",
        "last_lesson_status": "completed",
        "next_lesson_id": None,
        "next_lesson_title": None,
        "next_lesson_status": "not_determined",
        "last_session_date": "2026-12-21",
    }
    progress.update(overrides)
    return {"lesson_progress": progress}


class LessonProgressValidationTests(unittest.TestCase):
    def test_known_sublesson_with_unknown_next_is_valid(self) -> None:
        errors = cr.validate_lesson_progress(_lesson_payload(), cr.parse_master_leaves())
        self.assertEqual(errors, [])

    def test_parent_grouping_is_rejected(self) -> None:
        errors = cr.validate_lesson_progress(
            _lesson_payload(module_id="1.6"),
            cr.parse_master_leaves(),
        )
        self.assertTrue(any("Master Index leaf" in err for err in errors))

    def test_invented_next_lesson_is_rejected(self) -> None:
        errors = cr.validate_lesson_progress(
            _lesson_payload(
                next_lesson_id="2.2.2",
                next_lesson_title="Invented title",
                next_lesson_status="not_started",
            ),
            cr.parse_master_leaves(),
        )
        self.assertTrue(errors)

    def test_known_leaf_title_must_match_master_index(self) -> None:
        errors = cr.validate_lesson_progress(
            _lesson_payload(
                next_lesson_id="1.6.4",
                next_lesson_title="Not the real title",
                next_lesson_status="not_started",
            ),
            cr.parse_master_leaves(),
        )
        self.assertTrue(any("Inheritance" in err for err in errors))

    def test_explicit_next_master_leaf_is_accepted(self) -> None:
        errors = cr.validate_lesson_progress(
            _lesson_payload(
                next_lesson_id="1.6.4",
                next_lesson_title="Inheritance",
                next_lesson_status="not_started",
            ),
            cr.parse_master_leaves(),
        )
        self.assertEqual(errors, [])

    def test_formatter_does_not_hardcode_lesson_progress(self) -> None:
        source = Path(cr.__file__).read_text(encoding="utf-8")
        formatter = source.split("def format_exact_lesson_section", 1)[1].split("\ndef ", 1)[0]
        self.assertNotIn("1.6.3.6", formatter)
        self.assertNotIn("Class Inheritance", formatter)
        generator = Path(gcc.__file__).read_text(encoding="utf-8")
        self.assertNotIn("1.6.3.6", generator)
        self.assertNotIn("Class Inheritance Using extends", generator)


class LessonCommandTests(_PatchedRepoTest):
    def test_context_follows_lesson_state_file(self) -> None:
        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8")
        master = master.replace(
            "| [x]    | `1.6.3.6` Class Inheritance Using extends | Class inheritance uses `extends`.                             | —       |",
            "| [x]    | `1.6.3.6` Class Inheritance Using extends | Class inheritance uses `extends`.                             | —       |",
        )
        master_path.write_text(master, encoding="utf-8")
        path = self.tmp / "CURRICULUM_LESSON_STATE.json"
        state = json.loads(path.read_text(encoding="utf-8"))
        state["last_lesson_id"] = "1.6.3.7"
        state["last_lesson_title"] = "Class declarations and constructors"
        state["last_lesson_status"] = "in_progress"
        state["next_lesson_id"] = None
        state["next_lesson_title"] = None
        state["next_lesson_status"] = "not_determined"
        path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        pause_path = self.tmp / "CURRICULUM_PAUSE_STATE.json"
        pause = json.loads(pause_path.read_text(encoding="utf-8"))
        pause["lesson_id"] = "1.6.3.7"
        pause["lesson_title"] = "Class declarations and constructors"
        pause["lesson_status"] = "in_progress"
        pause["last_completed_lesson_id"] = None
        pause["last_completed_lesson_title"] = None
        pause_path.write_text(json.dumps(pause, indent=2) + "\n", encoding="utf-8")
        text = gcc.build_context()
        self.assertIn("`1.6.3.7` Class declarations and constructors", text)
        lesson_section = text.split("## Exact Lesson Continuation State", 1)[1].split(
            "## Official numbered subtopics", 1
        )[0]
        self.assertIn("`1.6.3.7` Class declarations and constructors", lesson_section)
        self.assertNotIn("1.6.3.6", lesson_section)
        self.assertIn("**Parent module complete** | no", text)
        master = master_path.read_text(encoding="utf-8")
        self.assertIn("`1.6.3` Classes", master)
        self.assertIn("[ ]", master)

    def test_invalid_lesson_progress_does_not_write(self) -> None:
        before = {
            name: (self.tmp / name).read_text(encoding="utf-8")
            for name in (
                "CURRICULUM_LESSON_STATE.json",
                "Curriculum-Master-Index.md",
                "CURRICULUM_REVIEW_LOG.md",
                "CURRICULUM_RETENTION.md",
            )
        }
        bad = self.tmp / "bad-lesson.json"
        bad.write_text(
            json.dumps(_lesson_payload(module_id="1.6")),
            encoding="utf-8",
        )
        self.assertEqual(cr.cmd_lesson(bad, check_only=True), 1)
        self.assertEqual(cr.cmd_lesson(bad), 1)
        for name, text in before.items():
            self.assertEqual((self.tmp / name).read_text(encoding="utf-8"), text)

    def test_lesson_command_does_not_complete_parent_leaf(self) -> None:
        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8")
        master = master.replace(
            "| [x]    | `1.6.3.6` Class Inheritance Using extends | Class inheritance uses `extends`.                             | —       |",
            "| [x]    | `1.6.3.6` Class Inheritance Using extends | Class inheritance uses `extends`.                             | —       |\n"
            "",
        )
        master_path.write_text(master, encoding="utf-8")
        payload_path = self.tmp / "lesson-progress.json"
        payload_path.write_text(
            json.dumps(
                _lesson_payload(
                    next_lesson_id="1.6.3.9",
                    next_lesson_title="Getters, setters, and private fields",
                    next_lesson_status="not_started",
                )
            ),
            encoding="utf-8",
        )
        master_before = master_path.read_text(encoding="utf-8")
        log_before = (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")
        retention_before = (self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        self.assertEqual(cr.cmd_lesson(payload_path, check_only=True), 0)
        self.assertEqual(cr.cmd_lesson(payload_path), 0)
        master_after = master_path.read_text(encoding="utf-8")
        self.assertEqual(master_before, master_after)
        self.assertEqual(log_before, (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8"))
        self.assertEqual(
            retention_before,
            (self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8"),
        )
        stored = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["current_module_id"], "1.6.3")
        self.assertEqual(stored["current_module_title"], "Classes")
        self.assertEqual(stored["next_lesson_id"], "1.6.3.9")
        self.assertEqual(stored["next_lesson_title"], "Getters, setters, and private fields")
        self.assertNotIn("1.6.3", cr.parse_master_completed())
        generated = (self.tmp / "COPILOT_LEARNING_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("`1.6.3.9` Getters, setters, and private fields (not_started)", generated)
        self.assertIn("**Parent module complete** | no", generated)


if __name__ == "__main__":
    unittest.main()
