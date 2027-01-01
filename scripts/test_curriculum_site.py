#!/usr/bin/env python3
"""Tests for static curriculum site generation."""

from __future__ import annotations

import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

import curriculum_activity as activity

REPO = Path(__file__).resolve().parent.parent
PUBLIC_SLUGS = ("session-context", "learning-guide", "curriculum", "retention", "roadmap", "learning-paths")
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

    def test_homepage_lists_the_four_primary_documents(self) -> None:
        html = (self.tmp / "index.html").read_text(encoding="utf-8")
        self.assertIn("Copilot Session Context", html)
        self.assertIn("Curriculum Master Index", html)
        self.assertIn("Curriculum Retention Tracker", html)
        self.assertIn("AI Software Systems Engineer Roadmap", html)
        self.assertIn("COPILOT_SESSION_CONTEXT.md", html)
        self.assertIn("AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md", html)
        self.assertIn('href="session-context/"', html)
        self.assertIn('href="learning-guide/"', html)
        self.assertIn('href="curriculum/"', html)
        self.assertIn('href="retention/"', html)
        self.assertIn('href="roadmap/"', html)
        self.assertIn("home-card-primary", html)
        self.assertIn("My Learning Progress", html)
        self.assertIn("Copilot Commands", html)
        self.assertIn("Learning Guide (README)", html)
        self.assertIn("Open Learning Guide", html)
        self.assertIn("Where am I?", html)
        self.assertIn("`1.6.3`" if "`1.6.3`" in html else "<code>1.6.3</code>", html)
        self.assertIn("Inheritance models and composition", html)
        self.assertIn("Official numbered subtopics", html)
        self.assertIn("1.6.4.1", html)
        self.assertIn("1.6.4.2", html)
        self.assertIn("Designing substitutable types", html)
        self.assertIn("Not paused", html)
        self.assertIn("incomplete", html)
        self.assertIn("Between subtopics", html)
        self.assertIn("None active", html)
        latest = activity.last_completed(
            json.loads((REPO / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"))
        )
        self.assertIsNotNone(latest)
        self.assertIn(latest["activity_title"], html)
        self.assertIn("Recently completed learning activities", html)
        self.assertIn("6/6 (Strong)", html)
        self.assertIn("None recorded", html)
        self.assertIn("Copy Resume Prompt", html)
        self.assertIn('data-resume-url="RESUME_PROMPT.md"', html)
        self.assertIn("existing", html)
        self.assertIn("does not restore the complete learning history", html)
        body = html.split('<div class="home-cards">', 1)[1]
        order = [
            body.index("My Learning Progress"),
            body.index("Copilot Commands"),
            body.index("Copilot Session Context"),
            body.index("Learning Guide (README)"),
            body.index("Curriculum Master Index"),
            body.index("Curriculum Retention Tracker"),
            body.index("AI Software Systems Engineer Roadmap"),
        ]
        self.assertEqual(order, sorted(order))
        for slug in HIDDEN_SLUGS:
            self.assertNotIn(f'href="{slug}/"', html)
        self.assertNotIn("Copilot learning context", html)
        self.assertNotIn("Curriculum session state", html)
        self.assertNotIn("Curriculum tutor protocol", html)

    def test_curriculum_contains_topic_ids_and_progress(self) -> None:
        html = (self.tmp / "curriculum" / "index.html").read_text(encoding="utf-8")
        self.assertIn("<code>1.6.3</code>", html)
        self.assertIn("11 topics completed", html)
        self.assertRegex(html, r"<h1[^>]*>", re.I)
        self.assertIn("Curriculum-Master-Index.md", html)
        self.assertIn("[ ]", html)
        self.assertIn("[x]", html)
        self.assertIn('href="../roadmap/#phase-2-performance"', html)
        self.assertIn('id="learning-position"', html)

    def test_retention_contains_tracker(self) -> None:
        html = (self.tmp / "retention" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Option B", html)
        self.assertIn("Tracker", html)
        self.assertIn("<table", html.lower())
        self.assertIn("CURRICULUM_RETENTION.md", html)
        self.assertIn("Due for review", html)
        self.assertIn("CURRICULUM_REVIEW_LOG.md", html)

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

    def test_roadmap_page_preserves_source_content(self) -> None:
        html = (self.tmp / "roadmap" / "index.html").read_text(encoding="utf-8")
        source = (REPO / "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md").read_text(encoding="utf-8")
        self.assertIn("AI Software Systems Engineer Roadmap", html)
        self.assertIn("Phase 1: Application architecture", html)
        self.assertIn("Phase 6: Integration", html)
        self.assertIn("Phase complete", html)
        self.assertIn("this README", html)
        self.assertIn("AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md", html)
        self.assertIn('id="phase-2-performance"', html)
        self.assertIn('href="../curriculum/"', html)
        self.assertIn("[ ]", html)
        self.assertNotIn("Copy Copilot Context", html)
        self.assertIn("Version 5.2", source)
        self.assertIn("Version 5.2", html)
        self.assertIn("<details", html.lower())
        self.assertIn("<summary>", html.lower())
        self.assertRegex(html, r"<h4[^>]*>\s*Outcome\s*</h4>", re.I)
        self.assertRegex(html, r"<h5[^>]*>\s*Modular monolith\s*</h5>", re.I)
        self.assertNotIn("#### Outcome", html)
        self.assertNotIn("##### Modular monolith", html)
        self.assertIn("<strong>Python API</strong>", html)

    def test_no_script_required_for_reading_pages(self) -> None:
        for slug in ("curriculum", "retention", "roadmap"):
            html = (self.tmp / slug / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("<script", html.lower())

    def test_source_files_unchanged_after_build(self) -> None:
        watched = (
            "Curriculum-Master-Index.md",
            "CURRICULUM_RETENTION.md",
            "CURRICULUM_REVIEW_LOG.md",
            "COPILOT_SESSION_CONTEXT.md",
            "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md",
            "CURRICULUM_LESSON_STATE.json",
            "README.md",
            "LEARNING_PROGRESS.json",
            "RESUME_PROMPT.md",
        )
        before = {name: (REPO / name).stat().st_mtime for name in watched}
        out = Path(tempfile.mkdtemp())
        try:
            self.site.build(out)
            after = {name: (REPO / name).stat().st_mtime for name in watched}
            self.assertEqual(before, after)
        finally:
            shutil.rmtree(out, ignore_errors=True)

    def _without_generated_stamp(self, html: str) -> str:
        html = re.sub(
            r'<meta name="curriculum-generated-at" content="[^"]*">',
            '<meta name="curriculum-generated-at" content="GEN">',
            html,
        )
        return re.sub(
            r"<strong>Page generated:</strong>.*?</p>",
            "GEN",
            html,
            flags=re.S,
        )

    def test_rebuild_is_repeatable(self) -> None:
        out = Path(tempfile.mkdtemp())
        try:
            self.site.build(out)
            a = self._without_generated_stamp(
                (out / "curriculum" / "index.html").read_text(encoding="utf-8")
            )
            self.site.build(out)
            b = self._without_generated_stamp(
                (out / "curriculum" / "index.html").read_text(encoding="utf-8")
            )
            self.assertEqual(a, b)
        finally:
            shutil.rmtree(out, ignore_errors=True)

    def test_homepage_copy_button_uses_generated_session_context(self) -> None:
        html = (self.tmp / "index.html").read_text(encoding="utf-8")
        self.assertIn("Copy Copilot Context", html)
        self.assertIn("Copy Resume Prompt", html)
        self.assertIn('data-context-url="COPILOT_SESSION_CONTEXT.md"', html)
        self.assertIn('data-resume-url="RESUME_PROMPT.md"', html)
        self.assertIn('data-copy-mode="context"', html)
        self.assertIn('data-copy-mode="resume"', html)
        self.assertIn("new", html)
        self.assertIn("existing", html)
        progress = html.split('id="my-learning-progress"', 1)[1].split("</section>", 1)[0]
        self.assertIn("Copy Resume Prompt", progress)
        self.assertNotIn("Copy Copilot Context", progress)
        session = html.split("Copilot Session Context", 1)[1]
        self.assertIn("Copy Copilot Context", session)
        self.assertIn("copy-context.js", html)
        self.assertTrue((self.tmp / "assets" / "copy-context.js").is_file())
        self.assertTrue((self.tmp / "COPILOT_SESSION_CONTEXT.md").is_file())
        published_prompt = (self.tmp / "RESUME_PROMPT.md").read_text(encoding="utf-8")
        source_prompt = (REPO / "RESUME_PROMPT.md").read_text(encoding="utf-8")
        self.assertEqual(published_prompt, source_prompt)
        self.assertIn("Last completed numbered lesson: 1.6.3.11 Method overriding and super.", published_prompt)
        self.assertIn("Next official lesson: 1.6.4.1 Inheritance models and composition (not_started).", published_prompt)
        latest = activity.last_completed(
            json.loads((REPO / "CURRICULUM_ACTIVITY_HISTORY.json").read_text(encoding="utf-8"))
        )
        self.assertIsNotNone(latest)
        self.assertIn(f"Last completed learning activity: {latest['activity_title']}.", published_prompt)
        self.assertIn("There is no active pause.", published_prompt)
        context = (self.tmp / "COPILOT_SESSION_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("| **Current module** | `1.6.4` Inheritance |", context)
        self.assertIn("| **Current Master Index leaf** | `1.6.4` Inheritance |", context)
        self.assertIn("1.6.3.11", context)
        self.assertIn("Method overriding and super", context)
        self.assertFalse((self.tmp / "COPILOT_LEARNING_CONTEXT.md").is_file())
        self.assertTrue((self.tmp / "README.md").is_file())
        self.assertTrue((self.tmp / "LEARNING_PROGRESS.json").is_file())
        self.assertFalse((self.tmp / ".env").is_file())
        self.assertFalse((self.tmp / "CURRICULUM_LESSON_STATE.json").is_file())
        source_context = (REPO / "COPILOT_SESSION_CONTEXT.md").read_text(encoding="utf-8")
        self.assertEqual(context, source_context)
        self.assertIn("| **Next official lesson** | `1.6.4.1` Inheritance models and composition |", context)
        for topic_id, title in (
            ("1.6.4.1", "Inheritance models and composition"),
            ("1.6.4.2", "Designing substitutable types"),
            ("1.6.4.3", "Polymorphism in practice"),
        ):
            self.assertIn(f"`{topic_id}`", context)
            self.assertIn(title, context)
            self.assertIn(topic_id, html)
        self.assertIn("Parent leaf status: incomplete.", context)
        official = context.split("## Official numbered subtopics", 1)[1].split("## Retention context", 1)[0]
        self.assertNotIn("Parent leaf assessment pending", official)
        self.assertIn("1.6.4.1", html)
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        self.assertIn("[x]    | `1.6.3.7` Class declarations and constructors", master)
        self.assertIn("[x]    | `1.6.3.8` Instance methods and public fields", master)
        self.assertIn("[x]    | `1.6.3.9` Getters, setters, and private fields", master)
        self.assertIn("[x]    | `1.6.3` Classes", master)
        self.assertIn("[ ]    | `1.6.4` Inheritance", master)
        stored = json.loads((REPO / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["next_lesson_id"], "1.6.4.1")
        self.assertIn("1.6.3.11 Method overriding and super", published_prompt)

    def test_copy_script_prefixes_continue_and_handles_errors(self) -> None:
        script = (REPO / "pages" / "assets" / "copy-context.js").read_text(encoding="utf-8")
        self.assertIn('Continue\\n\\n', script)
        self.assertIn("cache: \"no-store\"", script)
        self.assertIn("Copied. Paste into a new Copilot conversation.", script)
        self.assertIn("Copied. Paste into the existing Copilot conversation.", script)
        self.assertIn("data-copy-mode", script)
        self.assertIn("data-resume-url", script)
        self.assertIn("Clipboard copy was blocked", script)
        self.assertIn("Copy failed", script)
        self.assertIn("is-copied", script)
        css = (REPO / "pages" / "assets" / "site.css").read_text(encoding="utf-8")
        self.assertIn(".copy-context-primary", css)
        self.assertIn("@media (max-width: 40rem)", css)
        self.assertIn("width: 100%", css)

    def test_hidden_pages_are_not_published(self) -> None:
        for slug in HIDDEN_SLUGS:
            self.assertFalse((self.tmp / slug / "index.html").is_file())
        published_roots = {path.name for path in self.tmp.iterdir()}
        self.assertEqual(
            published_roots,
            {
                "index.html",
                "assets",
                "COPILOT_SESSION_CONTEXT.md",
                "README.md",
                "LEARNING_PROGRESS.json",
                "RESUME_PROMPT.md",
                *PUBLIC_SLUGS,
            },
        )

    def test_published_pages_rewrite_internal_markdown_links(self) -> None:
        curriculum = (self.tmp / "curriculum" / "index.html").read_text(encoding="utf-8")
        retention = (self.tmp / "retention" / "index.html").read_text(encoding="utf-8")
        roadmap = (self.tmp / "roadmap" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn('href="AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md"', curriculum)
        self.assertIn('href="../roadmap/"', curriculum)
        self.assertIn('href="../curriculum/"', retention)
        self.assertIn('href="../session-context/"', retention)
        self.assertIn(
            'href="https://github.com/shemaiahCox/learning-plan/blob/main/CURRICULUM_REVIEW_LOG.md"',
            retention,
        )
        self.assertIn(
            'href="https://github.com/shemaiahCox/learning-plan/blob/main/CURRICULUM_LESSON_STATE.json"',
            retention,
        )
        self.assertNotIn('href="CURRICULUM_LESSON_STATE.json"', retention)
        self.assertIn('href="../curriculum/"', roadmap)
        self.assertIn(
            'href="https://github.com/shemaiahCox/learning-plan/blob/main/LEARNING-PLAN-SCAN.md"',
            roadmap,
        )
        self.assertIn('id="phase-1-application-architecture"', roadmap)

    def test_learning_guide_renders_readme(self) -> None:
        html = (self.tmp / "learning-guide" / "index.html").read_text(encoding="utf-8")
        source = (REPO / "README.md").read_text(encoding="utf-8")
        self.assertIn("Learning Plan", html)
        self.assertIn("My Learning Progress", html)
        self.assertIn("Open Learning Guide", (self.tmp / "index.html").read_text(encoding="utf-8"))
        self.assertIn("checkpoint --check", html)
        self.assertIn("Copy Resume Prompt", html)
        self.assertIn("new conversation", html)
        self.assertIn("README.md", html)
        self.assertIn("## My Learning Progress", source)
        self.assertNotIn("copy-context-primary", html)
        self.assertNotIn('data-context-url="README.md"', html)

    def test_pages_workflow_builds_from_current_repository_state(self) -> None:
        workflow = (REPO / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("branches: [main]", workflow)
        self.assertIn("actions/checkout@v4", workflow)
        self.assertIn("python scripts/generate_copilot_context.py --check", workflow)
        self.assertIn("python scripts/build_curriculum_site.py --output pages_build", workflow)
        self.assertIn("python -m unittest discover -s scripts -p \"test_*.py\" -v", workflow)
        self.assertIn("scripts/test_*.py", workflow)
        self.assertLess(
            workflow.index("python scripts/generate_copilot_context.py --check"),
            workflow.index("python scripts/build_curriculum_site.py --output pages_build"),
        )
        self.assertLess(
            workflow.index("python scripts/build_curriculum_site.py --output pages_build"),
            workflow.index("python -m unittest discover -s scripts -p \"test_*.py\" -v"),
        )
        self.assertIn("path: pages_build", workflow)
        builder = (REPO / "scripts" / "build_curriculum_site.py").read_text(encoding="utf-8")
        self.assertIn('SESSION_CONTEXT_MD = "COPILOT_SESSION_CONTEXT.md"', builder)
        self.assertIn('RESUME_PROMPT_MD = "RESUME_PROMPT.md"', builder)
        self.assertIn("REPO_ROOT / SESSION_CONTEXT_MD", builder)
        self.assertIn("REPO_ROOT / RESUME_PROMPT_MD", builder)
        self.assertIn('source": "Curriculum-Master-Index.md"', builder)

    def test_built_context_matches_master_index_classes_rows(self) -> None:
        master = (REPO / "Curriculum-Master-Index.md").read_text(encoding="utf-8")
        context = (self.tmp / "COPILOT_SESSION_CONTEXT.md").read_text(encoding="utf-8")
        homepage = (self.tmp / "index.html").read_text(encoding="utf-8")
        official_rows = []
        for line in master.splitlines():
            if "`1.6.3." not in line or "|" not in line:
                continue
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) < 2:
                continue
            status, topic = cells[0], cells[1]
            match = re.fullmatch(r"`(1\.6\.3\.\d+)` (.+)", topic)
            if not match:
                continue
            official_rows.append((status, match.group(1), match.group(2)))
        self.assertGreaterEqual(len(official_rows), 6)
        incomplete = [row for row in official_rows if row[0] == "[ ]"]
        self.assertFalse(incomplete)
        self.assertIn("| **Next official lesson** | `1.6.4.1` Inheritance models and composition |", context)
        self.assertIn("Parent leaf status: incomplete.", context)
        official = context.split("## Official numbered subtopics", 1)[1].split("## Retention context", 1)[0]
        self.assertNotIn("Parent leaf assessment pending", official)
        self.assertIn("1.6.4.1", homepage)
        curriculum = (self.tmp / "curriculum" / "index.html").read_text(encoding="utf-8")
        for _status, topic_id, title in official_rows:
            self.assertIn(topic_id, master)
            self.assertIn(title, master)
            self.assertIn(topic_id, curriculum)
            self.assertIn(title, curriculum)
        for topic_id, title in (
            ("1.6.4.1", "Inheritance models and composition"),
            ("1.6.4.2", "Designing substitutable types"),
            ("1.6.4.3", "Polymorphism in practice"),
        ):
            self.assertIn(topic_id, homepage)
            self.assertIn(title, homepage)
        for topic_id, title in (
            ("1.6.4.1", "Inheritance models and composition"),
            ("1.6.4.2", "Designing substitutable types"),
            ("1.6.4.3", "Polymorphism in practice"),
        ):
            self.assertIn(f"| [ ] | `{topic_id}` | {title} |", context)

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
