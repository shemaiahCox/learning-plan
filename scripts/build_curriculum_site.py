#!/usr/bin/env python3
"""Build static HTML for GitHub Pages (read-only curriculum publication)."""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import learning_progress as progress

try:
    import markdown
    from markdown.extensions.tables import TableExtension
    from markdown.extensions.toc import TocExtension
except ImportError as exc:  # pragma: no cover
    raise SystemExit(
        "Install build deps: py -m pip install -r requirements-pages.txt"
    ) from exc

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = REPO_ROOT / "pages_build"
GITHUB_REPO = "https://github.com/shemaiahCox/learning-plan"
SITE_BASE = "https://shemaiahcox.github.io/learning-plan"

SESSION_CONTEXT_MD = "COPILOT_SESSION_CONTEXT.md"
RESUME_PROMPT_MD = "RESUME_PROMPT.md"
ROADMAP_MD = "AI-SOFTWARE-SYSTEMS-ENGINEER-ROADMAP.md"
HREF_RE = re.compile(r'href="([^"]*)"')
DETAILS_OPEN_RE = re.compile(r"<details(\s[^>]*)?>", re.IGNORECASE)

PAGES: list[dict[str, str]] = [
    {
        "slug": "session-context",
        "source": SESSION_CONTEXT_MD,
        "title": "Copilot Session Context",
        "description": "Latest generated paste for a Microsoft 365 Copilot lesson.",
    },
    {
        "slug": "learning-guide",
        "source": "README.md",
        "title": "Learning Guide",
        "description": "How to start, pause, resume, review, and import Copilot checkpoints.",
    },
    {
        "slug": "curriculum",
        "source": "Curriculum-Master-Index.md",
        "title": "Curriculum Master Index",
        "description": "Topic IDs, hierarchical numbering, completion status, and learning position.",
    },
    {
        "slug": "retention",
        "source": "CURRICULUM_RETENTION.md",
        "title": "Curriculum Retention Tracker",
        "description": "Retention scores, review history, weak areas, and assessment rules.",
    },
    {
        "slug": "roadmap",
        "source": ROADMAP_MD,
        "title": "AI Software Systems Engineer Roadmap",
        "description": "Career roadmap and portfolio phases. Independent from curriculum completion.",
    },
    {
        "slug": "learning-paths",
        "source": "LEARNING_PATHS.md",
        "title": "Learning Paths",
        "description": "Path catalog, active-path selection, and switching rules. Topic identity stays in the Master Index.",
    },
]
PAGE_BY_SLUG = {page["slug"]: page for page in PAGES}

PUBLISHED_SOURCES = {page["source"]: page["slug"] for page in PAGES}


def github_slugify(value: str, separator: str = "-") -> str:
    """Match GitHub heading anchors used in the source Markdown files."""
    slug = value.strip().lower()
    slug = re.sub(r"[^\w\- ]", "", slug, flags=re.UNICODE)
    return slug.replace(" ", separator)


MD = markdown.Markdown(
    extensions=[
        TableExtension(),
        TocExtension(slugify=github_slugify, permalink=False),
        "fenced_code",
        "sane_lists",
        "nl2br",
        "md_in_html",
    ],
    output_format="html5",
)


def enable_markdown_in_details(text: str) -> str:
    """Python-Markdown leaves raw HTML alone unless the block opts in."""

    def replace(match: re.Match[str]) -> str:
        attrs = match.group(1) or ""
        if re.search(r"\bmarkdown\s*=", attrs, flags=re.IGNORECASE):
            return match.group(0)
        return f'<details{attrs} markdown="1">'

    return DETAILS_OPEN_RE.sub(replace, text)


def convert_markdown(text: str) -> str:
    MD.reset()
    return MD.convert(enable_markdown_in_details(text))


def repo_root_filename(href_path: str) -> str | None:
    cleaned = href_path.replace("\\", "/").lstrip("./")
    if not cleaned or "/" in cleaned:
        return None
    return cleaned


def rewrite_href(href: str, depth: int) -> str:
    if not href or href.startswith(("#", "mailto:", "http://", "https://")):
        return href
    path, fragment = (href.split("#", 1) + [None])[:2]
    path = path.split("?", 1)[0]
    name = repo_root_filename(path)
    if name is None:
        return href
    suffix = f"#{fragment}" if fragment else ""
    root = "../" * depth if depth else ""
    slug = PUBLISHED_SOURCES.get(name)
    if slug:
        return f"{root}{slug}/{suffix}"
    if name.endswith((".md", ".json")):
        return f"{github_source_url(name)}{suffix}"
    return href


def rewrite_markdown_links(body_html: str, depth: int) -> str:
    def replace(match: re.Match[str]) -> str:
        return f'href="{html.escape(rewrite_href(html.unescape(match.group(1)), depth), quote=True)}"'

    return HREF_RE.sub(replace, body_html)


def extract_h1(md_text: str, fallback: str) -> str:
    for line in md_text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def github_source_url(filename: str) -> str:
    return f"{GITHUB_REPO}/blob/main/{filename}"


def copy_toolbar(depth: int, markdown_name: str = SESSION_CONTEXT_MD) -> str:
    root = "../" * depth if depth else ""
    md_href = f"{root}{markdown_name}"
    return f"""<div class="copy-panel copy-panel-primary">
      <p class="copy-actions">
        <button type="button" class="copy-context copy-context-primary" data-copy-mode="context" data-copy-label="Copy Copilot Context" data-context-url="{html.escape(md_href)}">Copy Copilot Context</button>
        <a href="{html.escape(md_href)}">Open Markdown</a>
      </p>
      <p class="copy-help">Use this for a <strong>new</strong> Microsoft 365 Copilot conversation. It copies the latest published session context, including learning position, retention priorities, pause context, and the next teaching action. The clipboard starts with <code>Continue</code>.</p>
      <p class="copy-status" role="status" aria-live="polite"></p>
    </div>"""


def resume_toolbar(depth: int = 0) -> str:
    root = "../" * depth if depth else ""
    prompt_href = f"{root}{RESUME_PROMPT_MD}"
    return f"""<div class="copy-panel copy-panel-resume">
      <p class="copy-actions">
        <button type="button" class="copy-context copy-context-primary copy-resume" data-copy-mode="resume" data-copy-label="Copy Resume Prompt" data-resume-url="{html.escape(prompt_href)}">Copy Resume Prompt</button>
        <a href="{html.escape(prompt_href)}">Open resume prompt</a>
      </p>
      <p class="copy-help">Use this for an <strong>existing</strong> Copilot conversation that already has the latest learning context. This short prompt does not restore the complete learning history in a new conversation.</p>
      <p class="copy-status" role="status" aria-live="polite"></p>
    </div>"""


def wrap_page(
    *,
    body_html: str,
    page_title: str,
    description: str,
    source_file: str,
    generated_at: datetime,
    depth: int,
    include_copy: bool = False,
    include_script: bool = False,
    copy_markdown: str = SESSION_CONTEXT_MD,
) -> str:
    root = "../" * depth if depth else ""
    assets = f"{root}assets/site.css"
    gen = generated_at.strftime("%Y-%m-%d %H:%M:%S UTC")
    gen_iso = generated_at.strftime("%Y-%m-%dT%H:%M:%SZ")
    src_url = github_source_url(source_file)
    nav_items = "".join(
        f'<li><a href="{root}{p["slug"]}/">{html.escape(p["title"])}</a></li>'
        for p in PAGES
    )
    toolbar = copy_toolbar(depth, copy_markdown) if include_copy else ""
    script = (
        f'  <script src="{root}assets/copy-context.js" defer></script>\n'
        if include_copy or include_script
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(page_title)} — Learning plan</title>
  <meta name="description" content="{html.escape(description)}">
  <meta name="curriculum-source-file" content="{html.escape(source_file)}">
  <meta name="curriculum-generated-at" content="{html.escape(gen)}">
  <link rel="stylesheet" href="{assets}">
</head>
<body>
  <header class="site-header">
    <p class="site-brand"><a href="{root}index.html">Learning plan</a></p>
    <nav aria-label="Learning plan documents">
      <ul class="site-nav">
        {nav_items}
      </ul>
    </nav>
  </header>
  <main id="content" class="doc-body">
    {toolbar}
    {body_html}
  </main>
  <footer class="site-footer">
    <p><strong>Source file:</strong> <code>{html.escape(source_file)}</code></p>
    <p><strong>Git source:</strong> <a href="{html.escape(src_url)}">{html.escape(src_url)}</a></p>
    <p><strong>Page generated:</strong> <time datetime="{gen_iso}">{gen}</time></p>
    <p>Read-only GitHub Pages mirror. The git repository is the source of truth.</p>
  </footer>
{script}</body>
</html>
"""


def homepage_card(
    page: dict[str, str],
    *,
    primary: bool = False,
    action: str | None = None,
    heading: str | None = None,
) -> str:
    extra = copy_toolbar(0, SESSION_CONTEXT_MD) if primary else ""
    label = action or ("Open session context" if primary else f"Open {page['title']}")
    card_class = "home-card home-card-primary" if primary else "home-card"
    title = heading or page["title"]
    return f"""      <section class="{card_class}">
        <h2>{html.escape(title)}</h2>
        <p>{html.escape(page["description"])}</p>
        {extra}
        <p><a href="{html.escape(page["slug"])}/">{html.escape(label)}</a></p>
        <p><small>Source: <code>{html.escape(page["source"])}</code></small></p>
      </section>"""


def _progress_value(value: object) -> str:
    if value is None:
        return progress.NOT_DETERMINED
    text = str(value).strip()
    return text if text else progress.NOT_DETERMINED


def _progress_id_title(topic_id: object, title: object) -> str:
    if not topic_id:
        return progress.NOT_DETERMINED
    if title:
        return f"<code>{html.escape(str(topic_id))}</code> {html.escape(str(title))}"
    return f"<code>{html.escape(str(topic_id))}</code>"


def _progress_list(items: object) -> str:
    if not isinstance(items, list) or not items:
        return "None recorded."
    return html.escape("; ".join(str(item) for item in items))


def _official_subtopics_html(records: object) -> str:
    if not isinstance(records, list) or not records:
        return "None recorded"
    items = []
    for record in records:
        if not isinstance(record, dict):
            continue
        topic_id = html.escape(str(record.get("topic_id") or ""))
        title = html.escape(str(record.get("title") or ""))
        status = "complete" if record.get("completed") else "incomplete"
        items.append(f"<li><code>{topic_id}</code> {title} — {status}</li>")
    if not items:
        return "None recorded"
    return "<ul class=\"subtopic-list\">" + "".join(items) + "</ul>"


def _recent_activities_html(records: object) -> str:
    if not isinstance(records, list) or not records:
        return "<p>None recorded.</p>"
    items = []
    for record in records[:5]:
        if not isinstance(record, dict):
            continue
        title = html.escape(str(record.get("activity_title") or "Untitled activity"))
        parent_id = html.escape(str(record.get("parent_module_id") or ""))
        parent_title = html.escape(str(record.get("parent_module_title") or ""))
        completed = html.escape(str(record.get("completion_date") or progress.NONE_RECORDED))
        concepts = record.get("concepts_covered") if isinstance(record.get("concepts_covered"), list) else []
        concept_text = html.escape("; ".join(str(item) for item in concepts) or progress.NONE_RECORDED)
        assessment = html.escape(progress.activity.assessment_display(record))
        items.append(
            "<li>"
            f"<strong>{title}</strong> — <code>{parent_id}</code> {parent_title} — "
            f"{completed} — {assessment}<br>"
            f"Concepts demonstrated: {concept_text}"
            "</li>"
        )
    if not items:
        return "<p>None recorded.</p>"
    return "<ul>\n        " + "\n        ".join(items) + "\n      </ul>"


def load_dashboard_progress() -> dict:
    path = REPO_ROOT / "LEARNING_PROGRESS.json"
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return progress.build_progress()


def _homepage_subtopics_html(data: dict) -> str:
    parent_id = html.escape(str(data.get("current_module_id") or ""))
    parent_title = html.escape(str(data.get("current_module_title") or ""))
    parent_status = "complete" if data.get("leaf_complete") else "incomplete"
    pending = data.get("parent_pending_message")
    pending_html = (
        f"<p>{html.escape(str(pending))}</p>" if pending else ""
    )
    next_lesson = html.escape(
        str(data.get("next_official_lesson_display") or progress.NEXT_LESSON_NOT_SELECTED)
    )
    return (
        f"<p>Parent module <code>{parent_id}</code> {parent_title} is {parent_status}. "
        f"Next official lesson: {next_lesson}.</p>"
        f"{_official_subtopics_html(data.get('official_subtopics'))}"
        f"{pending_html}"
    )


def homepage_progress_section(data: dict) -> str:
    parent = "complete" if data.get("leaf_complete") else "Not complete"
    rows = (
        (
            "Active learning path",
            html.escape(
                f"{data.get('active_path_id') or 'legacy-master-index'} "
                f"{data.get('active_path_title') or 'Legacy Master Index Path'}"
            ),
        ),
        ("Current module", _progress_id_title(data.get("current_module_id"), data.get("current_module_title"))),
        (
            "Current subtopic",
            html.escape(
                str(
                    data.get("current_subtopic_display")
                    or progress.current_subtopic_fallback(data)
                )
            ),
        ),
        (
            "Current learning activity",
            html.escape(str(data.get("current_activity_display") or progress.NONE_ACTIVE)),
        ),
        (
            "Last completed learning activity",
            html.escape(
                str(data.get("last_completed_activity_title") or progress.NONE_RECORDED)
            ),
        ),
        (
            "Last completed activity date",
            html.escape(
                str(data.get("last_completed_activity_date") or progress.NONE_RECORDED)
            ),
        ),
        (
            "Last completed activity assessment",
            html.escape(
                str(data.get("last_completed_activity_assessment") or progress.NONE_RECORDED)
            ),
        ),
        (
            "Current concept",
            html.escape(str(data.get("current_concept") or progress.NOT_APPLICABLE)),
        ),
        (
            "Next official lesson",
            html.escape(str(data.get("next_official_lesson_display") or progress.NEXT_LESSON_NOT_SELECTED)),
        ),
        (
            "Last completed numbered lesson",
            _progress_id_title(
                data.get("last_completed_subtopic_id"),
                data.get("last_completed_subtopic_title"),
            )
            if data.get("last_completed_subtopic_id")
            else html.escape(
                str(
                    data.get("last_completed_numbered_lesson_display")
                    or progress.NONE_RECORDED
                )
            ),
        ),
        (
            "Last completed subtopic",
            html.escape(
                str(
                    data.get("last_completed_subtopic_display")
                    or _progress_id_title(
                        data.get("last_completed_subtopic_id"),
                        data.get("last_completed_subtopic_title"),
                    )
                )
            ),
        ),
        (
            "Last completed Master Index leaf",
            _progress_id_title(
                data.get("last_completed_leaf_id"),
                data.get("last_completed_leaf_title"),
            ),
        ),
        ("Parent leaf", html.escape(parent)),
        (
            "Official subtopics",
            _official_subtopics_html(data.get("official_subtopics")),
        ),
        ("Current learning status", html.escape(_progress_value(data.get("status")))),
        (
            "Pause status",
            html.escape(str(data.get("pause_status") or progress.NOT_PAUSED)),
        ),
        ("Exact stopping point", html.escape(_progress_value(data.get("stop_point")))),
        (
            "Last pause date",
            html.escape(
                str(data.get("last_pause_date_display") or _progress_value(data.get("last_pause_date")))
            ),
        ),
        (
            "Concepts already covered",
            html.escape(
                str(
                    data.get("concepts_covered_display")
                    or progress.list_display(
                        data.get("concepts_covered") if isinstance(data.get("concepts_covered"), list) else None,
                        empty_label=progress.NO_DETAILED_NOTES,
                    )
                )
            ),
        ),
        (
            "Outstanding exercises",
            html.escape(
                str(
                    data.get("outstanding_exercises_display")
                    or progress.list_display(
                        data.get("outstanding_exercises")
                        if isinstance(data.get("outstanding_exercises"), list)
                        else None,
                        empty_label=progress.NONE_RECORDED,
                    )
                )
            ),
        ),
        (
            "Misconceptions requiring reinforcement",
            html.escape(
                str(
                    data.get("misconceptions_display")
                    or progress.list_display(
                        data.get("misconceptions") if isinstance(data.get("misconceptions"), list) else None,
                        empty_label=progress.NONE_RECORDED,
                    )
                )
            ),
        ),
        ("Next learning action", html.escape(_progress_value(data.get("next_learning_action")))),
        ("Last recorded session date", html.escape(_progress_value(data.get("last_session_date")))),
    )
    body_rows = "\n".join(
        f"          <tr><th>{html.escape(label)}</th><td>{value}</td></tr>"
        for label, value in rows
    )
    return f"""    <section class="home-card home-card-primary" id="my-learning-progress">
      <h2>My Learning Progress</h2>
      <p>Generated from the Master Index, lesson state, pause state, and activity history. GitHub remains the source of truth.</p>
      <table class="progress-table">
        <tbody>
{body_rows}
        </tbody>
      </table>
      <h3>Official numbered subtopics</h3>
      {_homepage_subtopics_html(data)}
      <h3>Recently completed learning activities</h3>
      {_recent_activities_html(data.get("recent_completed_activities"))}
      {resume_toolbar(0)}
    </section>"""


def homepage_commands_section() -> str:
    rows = "\n".join(
        "          <tr>"
        f"<td>{html.escape(command)}</td>"
        f"<td>{html.escape(behaviour)}</td>"
        "</tr>"
        for command, behaviour in progress.COPILOT_COMMANDS
    )
    return f"""    <section class="home-card" id="copilot-commands">
      <h2>Copilot Commands</h2>
      <p>These are natural-language instructions to Microsoft 365 Copilot. They are not terminal commands.</p>
      <table>
        <thead>
          <tr><th>Command</th><th>Behaviour</th></tr>
        </thead>
        <tbody>
{rows}
        </tbody>
      </table>
      <p><small>Complete a subtopic still requires demonstrated understanding. It does not complete the parent Master Index leaf.</small></p>
    </section>"""


def build_homepage(generated_at: datetime) -> str:
    dashboard = load_dashboard_progress()
    session_card = homepage_card(PAGE_BY_SLUG["session-context"], primary=True)
    guide_card = homepage_card(
        PAGE_BY_SLUG["learning-guide"],
        action="Open Learning Guide",
        heading="Learning Guide (README)",
    )
    curriculum_card = homepage_card(PAGE_BY_SLUG["curriculum"])
    retention_card = homepage_card(PAGE_BY_SLUG["retention"])
    roadmap_card = homepage_card(PAGE_BY_SLUG["roadmap"])
    paths_card = homepage_card(PAGE_BY_SLUG["learning-paths"])
    body = f"""
    <h1>Learning plan</h1>
    <p>Check the current learning position, copy the Copilot context for a new conversation or the resume prompt for an existing conversation, then open the Learning Guide or curriculum documents.</p>
    <div class="home-cards">
{homepage_progress_section(dashboard)}
{homepage_commands_section()}
{session_card}
{guide_card}
{curriculum_card}
{retention_card}
{roadmap_card}
{paths_card}
    </div>
    <h2>Publication</h2>
    <p>Site base: <a href="{SITE_BASE}/">{SITE_BASE}/</a></p>
    <p>Repository: <a href="{GITHUB_REPO}">{GITHUB_REPO}</a></p>
    <p>Local changes appear here only after commit, push, and a successful Pages deploy.</p>
"""
    return wrap_page(
        body_html=body,
        page_title="Learning plan",
        description="Learning progress, Copilot commands, session context, Learning Guide, Master Index, retention tracker, and career roadmap.",
        source_file="(homepage)",
        generated_at=generated_at,
        depth=0,
        include_copy=False,
        include_script=True,
    )


def build(output_dir: Path) -> None:
    generated_at = datetime.now(timezone.utc).replace(microsecond=0)
    resolved = output_dir.resolve()
    if resolved == REPO_ROOT.resolve():
        raise ValueError("Refusing to overwrite the repository root.")
    if resolved.exists():
        for child in resolved.iterdir():
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    else:
        resolved.mkdir(parents=True, exist_ok=True)
    output_dir = resolved
    assets_dir = output_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    css_src = REPO_ROOT / "pages" / "assets" / "site.css"
    (assets_dir / "site.css").write_text(css_src.read_text(encoding="utf-8"), encoding="utf-8")
    js_src = REPO_ROOT / "pages" / "assets" / "copy-context.js"
    (assets_dir / "copy-context.js").write_text(js_src.read_text(encoding="utf-8"), encoding="utf-8")

    context_src = REPO_ROOT / SESSION_CONTEXT_MD
    if not context_src.is_file():
        raise FileNotFoundError(context_src)
    (output_dir / SESSION_CONTEXT_MD).write_text(
        context_src.read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    readme_src = REPO_ROOT / "README.md"
    if not readme_src.is_file():
        raise FileNotFoundError(readme_src)
    (output_dir / "README.md").write_text(readme_src.read_text(encoding="utf-8"), encoding="utf-8")
    progress_src = REPO_ROOT / "LEARNING_PROGRESS.json"
    if progress_src.is_file():
        (output_dir / "LEARNING_PROGRESS.json").write_text(
            progress_src.read_text(encoding="utf-8"),
            encoding="utf-8",
        )
    resume_src = REPO_ROOT / RESUME_PROMPT_MD
    if not resume_src.is_file():
        raise FileNotFoundError(resume_src)
    (output_dir / RESUME_PROMPT_MD).write_text(
        resume_src.read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    for page in PAGES:
        src_path = REPO_ROOT / page["source"]
        if not src_path.is_file():
            raise FileNotFoundError(src_path)
        md_text = src_path.read_text(encoding="utf-8")
        h1 = extract_h1(md_text, page["title"])
        body = rewrite_markdown_links(convert_markdown(md_text), depth=1)
        if not re.search(r"<h1", body, re.I):
            body = f"<h1>{html.escape(h1)}</h1>\n{body}"
        page_dir = output_dir / page["slug"]
        page_dir.mkdir(parents=True, exist_ok=True)
        html_doc = wrap_page(
            body_html=body,
            page_title=h1,
            description=page["description"],
            source_file=page["source"],
            generated_at=generated_at,
            depth=1,
            include_copy=page["slug"] == "session-context",
            copy_markdown=page["source"],
        )
        (page_dir / "index.html").write_text(html_doc, encoding="utf-8")

    (output_dir / "index.html").write_text(build_homepage(generated_at), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build curriculum GitHub Pages site")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=DEFAULT_OUT,
        help="Output directory (default: pages_build/)",
    )
    args = parser.parse_args()
    build(args.output.resolve())
    print(f"Built site at {args.output.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
