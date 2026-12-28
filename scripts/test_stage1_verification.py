#!/usr/bin/env python3
"""Stage 1 verification: stored versus derived state, resume, and progression."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import curriculum_checkpoint as checkpoint
import curriculum_hierarchy as hierarchy
import curriculum_prerequisites as prereq
import curriculum_retention as cr
import generate_copilot_context as gcc
import learning_progress as progress
import test_checkpoint as checkpoint_fixtures
import test_copilot_context as fixtures

REPO = Path(__file__).resolve().parent.parent

# Git stores these files with LF. Windows checkouts may expand them to CRLF.
# Hash the canonical LF bytes so the same historical content matches on CI and locally.
HISTORICAL_HASHES = {
    "CURRICULUM_ACTIVITY_HISTORY.json": "17dd030bcc1f1a14960f3966119dc382efaa5d463e8d773f2384409b85feefbf",
    "CURRICULUM_RETENTION.md": "e200a7ecff917846e8741858ce42f8faa8184ab18e5bfff60fcd5a79dffef82e",
    "CURRICULUM_REVIEW_LOG.md": "bb7ddb142a1c86ed26184cf6ea98848900c640d247f12752572c7a5c85df0b79",
}


def _sha256(path: Path) -> str:
    import hashlib

    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


class StoredVersusDerivedStateTests(unittest.TestCase):
    def test_stored_checkpoint_history_differs_from_derived_next_lesson(self) -> None:
        stored = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["current_module_id"], "1.6.4")
        self.assertEqual(stored["next_lesson_id"], "1.6.4.1")
        self.assertEqual(stored["next_lesson_title"], "Inheritance models and composition")
        self.assertEqual(stored["next_lesson_status"], "not_started")
        self.assertEqual(stored["last_lesson_id"], "1.6.3.11")
        self.assertEqual(stored["last_lesson_status"], "completed")

        next_id, next_title, next_status = hierarchy.next_lesson_from_hierarchy(
            "1.6.4", last_lesson_status="completed"
        )
        self.assertEqual(next_id, "1.6.4.1")
        self.assertEqual(next_title, "Inheritance models and composition")
        self.assertEqual(next_status, "not_started")

        data = progress.build_progress()
        self.assertEqual(data["next_lesson_id"], "1.6.4.1")
        self.assertEqual(data["next_lesson_title"], "Inheritance models and composition")
        self.assertEqual(data["resume_context"]["lesson_status"], "not_started")
        self.assertIn("1.6.3.11", data["resume_prompt"])
        self.assertNotIn("1.6.3.11 Method overriding and super (in progress)", data["resume_prompt"])

        compact = gcc.build_session_context()
        self.assertIn('"next_lesson_id": "1.6.4.1"', compact)
        self.assertIn("| **Next official lesson** | `1.6.4.1` Inheritance models and composition |", compact)
        official = compact.split("## Official numbered subtopics", 1)[1].split("## Retention context", 1)[0]
        self.assertIn("Parent leaf status: incomplete.", official)
        self.assertNotIn("Parent leaf assessment pending", official)
        for topic_id in ("1.6.4.1", "1.6.4.2", "1.6.4.3"):
            self.assertIn(f"`{topic_id}`", official)
        readme = (REPO / "README.md").read_text(encoding="utf-8")
        protocol = (REPO / "CURRICULUM_TUTOR_PROTOCOL.md").read_text(encoding="utf-8")
        self.assertIn("Stored versus derived next lesson", readme)
        self.assertIn("derived next official lesson", protocol)


class LiveResumeAndHistoryTests(unittest.TestCase):
    def test_normal_resume_selects_1639_without_restarting_1638(self) -> None:
        data = progress.build_progress()
        self.assertEqual(data["current_module_id"], "1.6.4")
        self.assertFalse(data["leaf_complete"])
        self.assertEqual(data["last_completed_subtopic_id"], "1.6.3.11")
        self.assertEqual(data["next_lesson_id"], "1.6.4.1")
        self.assertEqual(data["status"], "Between subtopics")
        self.assertEqual(data["pause_status"], "Not paused")
        self.assertIsNone(data["current_activity_title"])
        prompt = data["resume_prompt"]
        self.assertIn("Current module: 1.6.4 Inheritance.", prompt)
        self.assertIn("Last completed numbered lesson: 1.6.3.11 Method overriding and super.", prompt)
        self.assertIn("Next official lesson: 1.6.4.1 Inheritance models and composition (not_started).", prompt)
        self.assertNotIn("1.5.2.1", prompt)
        for reserved in prereq.RESERVED_HISTORICAL_IDS:
            self.assertNotIn(f"`{reserved}`", (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8"))

    def test_historical_progress_and_activity_evidence_are_unchanged(self) -> None:
        for name, expected in HISTORICAL_HASHES.items():
            self.assertEqual(_sha256(REPO / name), expected, name)
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertEqual(len(cr.parse_master_completed()), 11)
        self.assertIn("[x]    | `1.6.3.6` Class Inheritance Using extends", master)
        self.assertIn("[x]    | `1.6.3.7` Class declarations and constructors", master)
        self.assertIn("[x]    | `1.6.3.8` Instance methods and public fields", master)
        self.assertIn("[x]    | `1.6.3` Classes", master)
        for topic_id in ("1.6.3.9", "1.6.3.10", "1.6.3.11"):
            self.assertIn(f"[x]    | `{topic_id}`", master)
        self.assertIn("[ ]    | `1.6.4` Inheritance", master)
        history = json.loads((REPO / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"))
        self.assertEqual(len(history["activities"]), 3)
        retention = (REPO / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        self.assertNotIn("`1.6.3.7`", retention)
        self.assertNotIn("`1.6.3.8`", retention)
        tracker = retention.split("## Tracker", 1)[1].split("## Due for review", 1)[0]
        self.assertIn("| `1.6.3` | Classes | not_assessed |", tracker)
        self.assertNotIn("`1.6.3.9`", tracker)


class IsolatedProgressionTests(fixtures._PatchedRepoTest):
    def _write(self, payload: dict) -> Path:
        path = self.tmp / "checkpoint.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def _master(self) -> str:
        return (self.tmp / "Curriculum-Master-Index.md").read_text(encoding="utf-8")

    def test_simulated_completion_unlocks_16310_and_keeps_parent_incomplete(self) -> None:
        next_id, next_title, status = hierarchy.next_lesson_from_hierarchy(
            "1.6.3", last_lesson_status="completed"
        )
        self.assertEqual((next_id, next_title, status), ("1.6.3.9", "Getters, setters, and private fields", "not_started"))

        retention_before = (self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8")
        history_before = (self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8")
        log_before = (self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8")

        payload = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            lesson_progress=checkpoint_fixtures._lesson(
                last_lesson_id="1.6.3.9",
                last_lesson_title="Getters, setters, and private fields",
                last_lesson_status="completed",
            ),
        )
        self.assertEqual(checkpoint.validate_checkpoint(payload), [])
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 0)

        master = self._master()
        self.assertIn("[x]    | `1.6.3.9` Getters, setters, and private fields", master)
        self.assertIn("[ ]    | `1.6.3.10` Static methods and static properties", master)
        self.assertIn("[ ]    | `1.6.3` Classes", master)
        self.assertEqual(prereq.unmet_required("1.6.3.10"), [])
        next_id, next_title, status = hierarchy.next_lesson_from_hierarchy(
            "1.6.3", last_lesson_status="completed"
        )
        self.assertEqual((next_id, next_title, status), ("1.6.3.10", "Static methods and static properties", "not_started"))
        self.assertEqual((self.tmp / "CURRICULUM_RETENTION.md").read_text(encoding="utf-8"), retention_before)
        self.assertEqual((self.tmp / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"), history_before)
        self.assertEqual((self.tmp / "CURRICULUM_REVIEW_LOG.md").read_text(encoding="utf-8"), log_before)
        self.assertNotIn("1.6.3", cr.parse_master_completed())

        stored = json.loads((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["last_lesson_id"], "1.6.3.9")
        self.assertEqual(stored["next_lesson_id"], "1.6.3.10")
        compact = gcc.build_session_context()
        self.assertIn("| [x] | `1.6.3.9` | Getters, setters, and private fields |", compact)
        self.assertIn("| **Next official lesson** | `1.6.3.10` Static methods and static properties |", compact)
        self.assertIn("Parent leaf status: incomplete.", compact)

        pause_payload = checkpoint_fixtures._checkpoint(
            "PAUSE",
            lesson_progress=checkpoint_fixtures._lesson(
                last_lesson_id="1.6.3.10",
                last_lesson_title="Static methods and static properties",
                last_lesson_status="in_progress",
            ),
            pause_context=checkpoint_fixtures._pause(
                lesson_id="1.6.3.10",
                lesson_title="Static methods and static properties",
                next_teaching_action="Resume the unfinished static-method exercise.",
            ),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(pause_payload)), 0)
        pause = json.loads((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertTrue(pause["paused"])
        self.assertEqual(pause["lesson_id"], "1.6.3.10")
        resumed = gcc.build_session_context()
        self.assertIn("Paused at `1.6.3.10` Static methods and static properties", resumed)
        self.assertIn("Resume the unfinished static-method exercise.", resumed)
        live_pause = json.loads((REPO / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"))
        self.assertFalse(live_pause["paused"])
        self.assertEqual(live_pause["lesson_id"], "1.6.3.11")

    def test_pause_resume_from_current_classes_position(self) -> None:
        payload = checkpoint_fixtures._checkpoint(
            "PAUSE",
            lesson_progress=checkpoint_fixtures._lesson(
                last_lesson_id="1.6.3.9",
                last_lesson_title="Getters, setters, and private fields",
                last_lesson_status="in_progress",
            ),
            pause_context=checkpoint_fixtures._pause(
                lesson_id="1.6.3.9",
                lesson_title="Getters, setters, and private fields",
                next_teaching_action="Resume the unfinished getter exercise.",
            ),
        )
        self.assertEqual(checkpoint.cmd_checkpoint(self._write(payload)), 0)
        compact = gcc.build_session_context()
        self.assertIn("Paused at `1.6.3.9` Getters, setters, and private fields", compact)
        self.assertIn("[ ]    | `1.6.3.9`", self._master())
        prompt = (self.tmp / "RESUME_PROMPT.md").read_text(encoding="utf-8")
        self.assertIn("Getters, setters, and private fields", prompt)
        self.assertNotIn("1.6.3.10", prompt.split("Exact stopping point:", 1)[0])

    def test_blocked_required_prerequisite_does_not_skip_ahead(self) -> None:
        master_path = self.tmp / "Curriculum-Master-Index.md"
        master = master_path.read_text(encoding="utf-8")
        master = master.replace(
            "| [x]    | `1.6.3.7` Class declarations and constructors |",
            "| [ ]    | `1.6.3.7` Class declarations and constructors |",
            1,
        )
        master = master.replace(
            "| [x]    | `1.6.3.8` Instance methods and public fields |",
            "| [ ]    | `1.6.3.8` Instance methods and public fields |",
            1,
        )
        master_path.write_text(master.replace("| [x]    | `1.6.2`", "| [ ]    | `1.6.2`", 1), encoding="utf-8")
        lesson_path = self.tmp / "CURRICULUM_LESSON_STATE.json"
        lesson = json.loads(lesson_path.read_text(encoding="utf-8"))
        lesson["last_lesson_id"] = "1.6.3.6"
        lesson["last_lesson_title"] = "Class Inheritance Using extends"
        lesson["last_lesson_status"] = "completed"
        lesson["next_lesson_id"] = None
        lesson["next_lesson_title"] = None
        lesson["next_lesson_status"] = "not_determined"
        lesson_path.write_text(json.dumps(lesson, indent=2) + "\n", encoding="utf-8")
        lesson_before = lesson_path.read_text(encoding="utf-8")
        pause_before = (self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8")

        self.assertEqual(prereq.unmet_required("1.6.3.7"), ["1.6.2"])
        self.assertEqual(
            hierarchy.next_lesson_from_hierarchy("1.6.3", last_lesson_status="completed"),
            (None, None, "not_determined"),
        )
        nxt = hierarchy.next_incomplete_subtopic("1.6.3")
        self.assertIsNotNone(nxt)
        assert nxt is not None
        self.assertEqual(nxt["topic_id"], "1.6.3.7")
        message = hierarchy.blocked_next_lesson_message("1.6.3")
        self.assertIsNotNone(message)
        assert message is not None
        self.assertIn("1.6.3.7", message)
        self.assertIn("1.6.2", message)
        self.assertNotIn("1.6.3.8", message)

        data = progress.build_progress()
        self.assertIsNone(data["next_lesson_id"])
        self.assertIn("blocked", data["next_official_lesson_display"].lower())
        self.assertIn("1.6.2", data["next_official_lesson_display"])
        self.assertEqual((self.tmp / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"), lesson_before)
        self.assertEqual((self.tmp / "CURRICULUM_PAUSE_STATE.json").read_text(encoding="utf-8"), pause_before)
        self.assertIn("[ ]    | `1.6.3.7`", self._master())
        self.assertIn("[ ]    | `1.6.3.8`", self._master())

    def test_recommended_and_preview_do_not_block_resume(self) -> None:
        spec = prereq.load_spec()
        spec["lessons"]["1.6.3.9"]["recommended"] = ["6.2"]
        spec["lessons"]["1.6.3.9"]["preview"] = ["5.8"]
        self.assertEqual(prereq.unmet_required("1.6.3.9", spec), [])
        self.assertTrue(prereq.required_satisfied("1.6.3.9", spec))
        next_id, _title, status = hierarchy.next_lesson_from_hierarchy(
            "1.6.3", last_lesson_status="completed"
        )
        self.assertEqual(next_id, "1.6.3.9")
        self.assertEqual(status, "not_started")
        data = progress.build_progress()
        self.assertEqual(data["next_lesson_id"], "1.6.3.9")


class OptionBCompatibilityTests(unittest.TestCase):
    def test_existing_checkpoint_types_remain_valid(self) -> None:
        completion = checkpoint_fixtures._checkpoint("COMPLETION")
        review = checkpoint_fixtures._checkpoint(
            "REVIEW",
            assessments=[
                {
                    "topic_id": "1.2",
                    "reviewed_at": "2026-12-26",
                    "recall": 2,
                    "technical_reasoning": 2,
                    "practical_application": 1,
                    "source": "copilot",
                    "notes": "Compatibility check.",
                }
            ],
        )
        pause = checkpoint_fixtures._checkpoint(
            "PAUSE",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="in_progress"),
            pause_context=checkpoint_fixtures._pause(),
        )
        end = checkpoint_fixtures._checkpoint(
            "END_OF_SESSION",
            lesson_progress=checkpoint_fixtures._lesson(last_lesson_status="in_progress"),
            pause_context=checkpoint_fixtures._pause(),
        )
        activity = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            activity_completion={
                "activity_title": "Illustrative unnumbered activity",
                "parent_module_id": "1.6.3",
                "completion_date": "2026-12-26",
                "completion_status": "completed",
                "concepts_covered": ["Illustrative concept demonstrated"],
                "assessment_evidence": ["Illustrative observed answer."],
                "recall": 2,
                "technical_reasoning": 2,
                "practical_application": 2,
            },
        )
        for payload in (completion, review, pause, end, activity):
            self.assertEqual(checkpoint.validate_checkpoint(payload), [])

    def test_invalid_reserved_and_reference_ids_are_rejected(self) -> None:
        invalid = checkpoint_fixtures._checkpoint("COMPLETION")
        invalid["module_id"] = "1.6.3"
        self.assertTrue(checkpoint.validate_checkpoint(invalid))

        reserved = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            lesson_progress=checkpoint_fixtures._lesson(
                last_lesson_id="1.6.3.4",
                last_lesson_title="Reserved historical lesson",
            ),
        )
        reserved_errors = checkpoint.validate_checkpoint(reserved)
        self.assertTrue(any("1.6.3.4" in err for err in reserved_errors))

        reference = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            lesson_progress=checkpoint_fixtures._lesson(
                module_id="1.5.2",
                last_lesson_id="1.5.2.1",
                last_lesson_title="Reference syllabus item",
            ),
        )
        reference_errors = checkpoint.validate_checkpoint(reference)
        self.assertTrue(any("1.5.2.1" in err for err in reference_errors))

        official = checkpoint_fixtures._checkpoint(
            "COMPLETION",
            lesson_progress=checkpoint_fixtures._lesson(
                last_lesson_id="1.6.3.7",
                last_lesson_title="Class declarations and constructors",
            ),
        )
        self.assertEqual(checkpoint.validate_checkpoint(official), [])

        scored = checkpoint_fixtures._checkpoint(
            "REVIEW",
            assessments=[
                {
                    "topic_id": "1.6.3.7",
                    "reviewed_at": "2026-12-26",
                    "recall": 2,
                    "source": "copilot",
                    "notes": "Subtopics are not retention units.",
                }
            ],
        )
        self.assertTrue(checkpoint.validate_checkpoint(scored))

        out_of_range = checkpoint_fixtures._checkpoint(
            "REVIEW",
            assessments=[
                {
                    "topic_id": "1.2",
                    "reviewed_at": "2026-12-26",
                    "recall": 3,
                    "source": "copilot",
                    "notes": "Scores remain 0-2.",
                }
            ],
        )
        self.assertTrue(checkpoint.validate_checkpoint(out_of_range))


if __name__ == "__main__":
    unittest.main()
