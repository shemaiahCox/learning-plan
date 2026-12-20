#!/usr/bin/env python3
"""Tests for static curriculum site generation."""

from __future__ import annotations

import re
import shutil
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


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

    def test_four_section_indexes_exist(self) -> None:
        for slug in ("session", "retention", "protocol", "curriculum"):
            path = self.tmp / slug / "index.html"
            self.assertTrue(path.is_file(), msg=str(path))

    def test_homepage_exists(self) -> None:
        self.assertTrue((self.tmp / "index.html").is_file())

    def test_curriculum_contains_topic_ids_and_progress(self) -> None:
        html = (self.tmp / "curriculum" / "index.html").read_text(encoding="utf-8")
        self.assertIn("<code>1.6.3</code>", html)
        self.assertIn("10 topics completed", html)
        self.assertRegex(html, r"<h1[^>]*>", re.I)
        self.assertIn("Curriculum-Master-Index.md", html)

    def test_session_contains_learning_position(self) -> None:
        html = (self.tmp / "session" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Option B v2", html)
        self.assertIn("Last completed module", html)
        self.assertIn("<table", html.lower())

    def test_no_script_required_for_body(self) -> None:
        for slug in ("session", "retention", "protocol", "curriculum"):
            html = (self.tmp / slug / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("<script", html.lower())

    def test_source_files_unchanged_after_build(self) -> None:
        mtime_before = (REPO / "Curriculum-Master-Index.md").stat().st_mtime
        out = Path(tempfile.mkdtemp())
        try:
            self.site.build(out)
            mtime_after = (REPO / "Curriculum-Master-Index.md").stat().st_mtime
            self.assertEqual(mtime_before, mtime_after)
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


if __name__ == "__main__":
    unittest.main()