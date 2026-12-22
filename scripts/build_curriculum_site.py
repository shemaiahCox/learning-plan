#!/usr/bin/env python3
"""Build static HTML for GitHub Pages (read-only curriculum publication)."""

from __future__ import annotations

import argparse
import html
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

try:
    import markdown
    from markdown.extensions.tables import TableExtension
except ImportError as exc:  # pragma: no cover
    raise SystemExit(
        "Install build deps: py -m pip install -r requirements-pages.txt"
    ) from exc

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = REPO_ROOT / "pages_build"
GITHUB_REPO = "https://github.com/shemaiahCox/learning-plan"
SITE_BASE = "https://shemaiahcox.github.io/learning-plan"

SESSION_CONTEXT_MD = "COPILOT_SESSION_CONTEXT.md"

PAGES: list[dict[str, str]] = [
    {
        "slug": "curriculum",
        "source": "Curriculum-Master-Index.md",
        "title": "Curriculum Master Index",
        "description": "Topic IDs, completion status, and learning position.",
    },
    {
        "slug": "retention",
        "source": "CURRICULUM_RETENTION.md",
        "title": "Curriculum Retention Tracker",
        "description": "Retention scores, intervals, and assessment rules.",
    },
    {
        "slug": "session-context",
        "source": SESSION_CONTEXT_MD,
        "title": "COPILOT_SESSION_CONTEXT.md",
        "description": "Latest generated paste for a Microsoft 365 Copilot lesson.",
    },
]

MD = markdown.Markdown(
    extensions=[TableExtension(), "fenced_code", "sane_lists", "nl2br"],
    output_format="html5",
)


def convert_markdown(text: str) -> str:
    MD.reset()
    return MD.convert(text)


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
      <p>Copy the latest generated session context. The clipboard starts with <code>Continue</code>, then the full Markdown.</p>
      <p class="copy-actions">
        <button type="button" class="copy-context copy-context-primary" data-context-url="{html.escape(md_href)}">Copy Copilot Context</button>
        <a href="{html.escape(md_href)}">Open Markdown</a>
      </p>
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
    <p class="site-brand"><a href="{root}index.html">Software Engineering Curriculum</a></p>
    <nav aria-label="Curriculum documents">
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


def build_homepage(generated_at: datetime) -> str:
    links = "\n".join(
        f"""      <li>
        <a href="{p["slug"]}/"><strong>{html.escape(p["title"])}</strong></a>
        <span> — {html.escape(p["description"])}</span>
        <br><small>Source: <code>{html.escape(p["source"])}</code></small>
      </li>"""
        for p in PAGES
    )
    body = f"""
    <h1>Curriculum learning</h1>
    <p>Copy the latest Copilot session context, paste it into Microsoft 365 Copilot, and continue the recorded lesson.</p>
    {copy_toolbar(0, SESSION_CONTEXT_MD)}
    <h2>Documents</h2>
    <ul class="doc-list">
{links}
    </ul>
    <h2>Publication</h2>
    <p>Site base: <a href="{SITE_BASE}/">{SITE_BASE}/</a></p>
    <p>Repository: <a href="{GITHUB_REPO}">{GITHUB_REPO}</a></p>
"""
    return wrap_page(
        body_html=body,
        page_title="Curriculum learning",
        description="Copy the Copilot session context and open the Master Index or retention tracker.",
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

    for page in PAGES:
        src_path = REPO_ROOT / page["source"]
        if not src_path.is_file():
            raise FileNotFoundError(src_path)
        md_text = src_path.read_text(encoding="utf-8")
        h1 = extract_h1(md_text, page["title"])
        body = convert_markdown(md_text)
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
