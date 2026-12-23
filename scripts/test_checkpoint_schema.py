#!/usr/bin/env python3
"""Tests that generated Copilot checkpoint docs stay aligned with the importer."""

from __future__ import annotations

import json
import unittest

import curriculum_checkpoint as checkpoint
import generate_copilot_context as gcc
import test_copilot_context as fixtures


class CheckpointSchemaDocumentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.compact = gcc.build_session_context()
        cls.full = gcc.build_context()

    def test_generated_contexts_include_importer_schema_section(self) -> None:
        for text in (self.compact, self.full):
            self.assertIn(checkpoint.SCHEMA_SECTION_TITLE, text)
            self.assertEqual(checkpoint.checkpoint_schema_consistency_errors(text), [])

    def test_generated_examples_pass_importer_validation(self) -> None:
        examples = checkpoint.illustrative_checkpoint_examples()
        self.assertEqual(
            set(examples),
            {"REVIEW", "COMPLETION", "PAUSE_NUMBERED", "PAUSE_UNNUMBERED", "END_OF_SESSION"},
        )
        for name, payload in examples.items():
            self.assertEqual(
                checkpoint.validate_checkpoint(payload),
                [],
                msg=name,
            )
        documented = checkpoint.extract_schema_examples(self.compact)
        self.assertGreaterEqual(len(documented), 5)
        for payload in documented:
            self.assertEqual(checkpoint.validate_checkpoint(payload), [])

    def test_generated_docs_use_importer_field_names(self) -> None:
        section = self.compact.split(checkpoint.SCHEMA_SECTION_TITLE, 1)[1]
        for field in (
            "unanswered_exercises",
            "misconceptions",
            "assessment_evidence",
            "concepts_covered",
            "next_teaching_action",
        ):
            self.assertIn(f"`{field}`", section)
        for forbidden in checkpoint.DISPLAY_LABEL_FIELD_NAMES:
            self.assertNotIn(f'"{forbidden}"', section)

    def test_schema_check_fails_when_required_field_is_removed(self) -> None:
        broken = self.compact.replace("`assessment_evidence`", "`missing_evidence_field`")
        broken = broken.replace('"assessment_evidence"', '"missing_evidence_field"')
        errors = checkpoint.checkpoint_schema_consistency_errors(broken)
        self.assertTrue(any("assessment_evidence" in item for item in errors))

    def test_schema_check_fails_when_unsupported_field_is_documented(self) -> None:
        broken = self.compact.replace(
            '"unanswered_exercises"',
            '"outstanding_exercises"',
        )
        errors = checkpoint.checkpoint_schema_consistency_errors(broken)
        self.assertTrue(errors)

    def test_schema_check_fails_when_example_is_invalid(self) -> None:
        examples = checkpoint.extract_schema_examples(self.compact)
        payload = dict(examples[0])
        payload["module_id"] = "1.6.3"
        broken = self.compact.replace(
            json.dumps(examples[0], indent=2),
            json.dumps(payload, indent=2),
            1,
        )
        errors = checkpoint.checkpoint_schema_consistency_errors(broken)
        self.assertTrue(any("failed importer validation" in item or "unsupported fields" in item for item in errors))


class CheckpointSchemaFixtureTests(fixtures._PatchedRepoTest):
    def test_existing_numbered_pause_checkpoint_remains_valid(self) -> None:
        payload = {
            "checkpoint_type": "PAUSE",
            "completion": {
                "topic_id": "1.6.3",
                "mark_complete": False,
                "summary": None,
                "evidence": "Illustrative compatibility evidence.",
            },
            "assessments": [],
            "lesson_progress": {
                "module_id": "1.6.3",
                "last_lesson_id": "1.6.3.6",
                "last_lesson_title": "Class Inheritance Using extends",
                "last_lesson_status": "in_progress",
                "next_lesson_id": None,
                "next_lesson_title": None,
                "next_lesson_status": "not_determined",
                "last_session_date": "2026-12-23",
            },
            "pause_context": {
                "module_id": "1.6.3",
                "lesson_id": "1.6.3.6",
                "lesson_title": "Class Inheritance Using extends",
                "lesson_status": "in_progress",
                "concepts_covered": ["extends links a subclass to a parent class"],
                "unanswered_exercises": ["Predict the output of a subclass constructor"],
                "misconceptions": ["Confused class fields with prototype methods"],
                "next_teaching_action": "Resume the unfinished constructor exercise.",
                "assessment_evidence": ["Named the parent class correctly"],
            },
        }
        self.assertEqual(checkpoint.validate_checkpoint(payload), [])


if __name__ == "__main__":
    unittest.main()
