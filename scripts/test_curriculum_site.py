#!/usr/bin/env python3
"""Tests for static curriculum site generation."""

from __future__ import annotations

import re
import shutil
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PUBLIC_SLUGS = ("curriculum", "retention", "session-context")
HIDDEN_SLUGS = ("session", "protocol", "copilot")


class BuildCurriculumSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        try:
            import markdown  # noqa: F401
        except ImportError:
            raise unittest.SkipTest("markdown package not installed")

        import build_curriculum_site as site

        cls.site = site
        cls.tmp = Path(tempfile.mkdtemp())
        cls.site.build(cls.tmp)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_public_document_indexes_exist(self) -> None:
        for slug in PUBLIC_SLUGS:
            path = self.tmp / slug / "index.html"
            self.assertTrue(path.is_file(), msg=str(path))

    def test_homepage_exists(self) -> None:
        self.assertTrue((self.tmp / "index.html").is_file())

    def test_homepage_lists_only_the_three_learning_documents(self) -> None:
        html = (self.tmp / "index.html").read_text(encoding="utf-8")
        self.assertIn("Curriculum Master Index", html)
        self.assertIn("Curriculum Retention Tracker", html)
        self.assertIn("COPILOT_SESSION_CONTEXT.md", html)
        self.assertIn('href="curriculum/"', html)
        self.assertIn('href="retention/"', html)
        self.assertIn('href="session-context/"', html)
        for slug in HIDDEN_SLUGS:
            self.assertNotIn(f'href="{slug}/"', html)
        self.assertNotIn("Copilot learning context", html)
        self.assertNotIn("Curriculum session state", html)
        self.assertNotIn("Curriculum tutor protocol", html)

    def test_curriculum_contains_topic_ids_and_progress(self) -> None:
        html = (self.tmp / "curriculum" / "index.html").read_text(encoding="utf-8")
        self.assertIn("<code>1.6.3</code>", html)
        self.assertIn("10 topics completed", html)
        self.assertRegex(html, r"<h1[^>]*>", re.I)
        self.assertIn("Curriculum-Master-Index.md", html)

    def test_retention_contains_tracker(self) -> None:
        html = (self.tmp / "retention" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Option B", html)
        self.assertIn("Tracker", html)
        self.assertIn("<table", html.lower())
        self.assertIn("CURRICULUM_RETENTION.md", html)

    def test_session_context_page_contains_generated_markdown(self) -> None:
        html = (self.tmp / "session-context" / "index.html").read_text(encoding="utf-8")
        source = (REPO / "COPILOT_SESSION_CONTEXT.md").read_text(encoding="utf-8")
        published = (self.tmp / "COPILOT_SESSION_CONTEXT.md").read_text(encoding="utf-8")
        self.assertEqual(published, source)
        self.assertIn("Copy Copilot Context", html)
        self.assertIn("copy-context.js", html)
        self.assertIn("Continuation behaviour", html)
        self.assertIn("<code>1.6.3</code>", html)
        self.assertIn("COPILOT_SESSION_CONTEXT.md", html)

    def test_no_script_required_for_reading_pages(self) -> None:
        for slug in ("curriculum", "retention"):
            html = (self.tmp / slug / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("<script", html.lower())

    def test_source_files_unchanged_after_build(self) -> None:
        watched = (
            "Curriculum-Master-Index.md",
            "CURRICULUM_RETENTION.md",
            "CURRICULUM_REVIEW_LOG.md",
            "COPILOT_SESSION_CONTEXT.md",
        )
        before = {name: (REPO / name).stat().st_mtime for name in watched}
        out = Path(tempfile.mkdtemp())
        try:
            self.site.build(out)
            after = {name: (REPO / name).stat().st_mtime for name in watched}
            self.assertEqual(before, after)
        finally:
            shutil.rmtree(out, ignore_errors=True)

    def test_rebuild_is_repeatable(self) -> None:
        out = Path(tempfile.mkdtemp())
        try:
            self.site.build(out)
            a = (out / "curriculum" / "index.html").read_text(encoding="utf-8")
            a = re.sub(
                r"<strong>Page generated:</strong>.*?</p>",
                "GEN",
                a,
                flags=re.S,
            )
            self.site.build(out)
            b = (out / "curriculum" / "index.html").read_text(encoding="utf-8")
            b = re.sub(
                r"<strong>Page generated:</strong>.*?</p>",
                "GEN",
                b,
                flags=re.S,
            )
            self.assertEqual(a, b)
        finally:
            shutil.rmtree(out, ignore_errors=True)

    def test_homepage_copy_button_uses_generated_session_context(self) -> None:
        html = (self.tmp / "index.html").read_text(encoding="utf-8")
        self.assertIn("Copy Copilot Context", html)
        self.assertIn('data-context-url="COPILOT_SESSION_CONTEXT.md"', html)
        self.assertIn("copy-context.js", html)
        self.assertTrue((self.tmp / "assets" / "copy-context.js").is_file())
        self.assertTrue((self.tmp / "COPILOT_SESSION_CONTEXT.md").is_file())
        self.assertFalse((self.tmp / "COPILOT_LEARNING_CONTEXT.md").is_file())

    def test_copy_script_prefixes_continue_and_handles_errors(self) -> None:
        script = (REPO / "pages" / "assets" / "copy-context.js").read_text(encoding="utf-8")
        self.assertIn('Continue\\n\\n', script)
        self.assertIn("cache: \"no-store\"", script)
        self.assertIn("Copied. Paste into Copilot to continue.", script)
        self.assertIn("Clipboard copy was blocked", script)
        self.assertIn("Copy failed", script)
        self.assertIn("is-copied", script)

    def test_hidden_pages_are_not_published(self) -> None:
        for slug in HIDDEN_SLUGS:
            self.assertFalse((self.tmp / slug / "index.html").is_file())

    def test_rebuild_removes_stale_pages(self) -> None:
        out = Path(tempfile.mkdtemp())
        stale = out / "copilot"
        stale.mkdir()
        (stale / "index.html").write_text("stale", encoding="utf-8")
        try:
            self.site.build(out)
            self.assertFalse((out / "copilot" / "index.html").is_file())
            self.assertTrue((out / "index.html").is_file())
        finally:
            shutil.rmtree(out, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
