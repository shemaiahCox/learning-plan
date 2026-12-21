#!/usr/bin/env python3
"""Curriculum retention: sync, assess, and session state (Option B v2)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
MASTER = REPO_ROOT / "Curriculum-Master-Index.md"
RETENTION = REPO_ROOT / "CURRICULUM_RETENTION.md"
REVIEW_LOG = REPO_ROOT / "CURRICULUM_REVIEW_LOG.md"
SESSION_STATE = REPO_ROOT / "CURRICULUM_SESSION_STATE.md"
RETENTION_PROTOCOL_VERSION = "Option B v2"

ROW_RE = re.compile(
    r"^\|\s*\[x\]\s*\|\s*`([^`]+)`\s+([^|]+)\|",
    re.MULTILINE,
)
TRACKER_TABLE_START = "## Tracker"


def topic_sort_key(topic_id: str) -> list[int]:
    return [int(p) for p in topic_id.split(".")]


def parse_master_progress_count() -> int | None:
    text = MASTER.read_text(encoding="utf-8")
    m = re.search(r"\*\*Progress:\*\*\s*(\d+)\s*topics completed", text)
    return int(m.group(1)) if m else None


def parse_master_learning_position() -> dict[str, str]:
    text = MASTER.read_text(encoding="utf-8")
    fields = ("Current module", "Next module", "Last completed module")
    out: dict[str, str] = {}
    for label in fields:
        pat = rf"\*\*{re.escape(label)}\*\*\s*\|\s*`([^`]+)`\s*([^|\n]+)"
        m = re.search(pat, text)
        if m:
            out[label] = f"`{m.group(1).strip()}` {m.group(2).strip()}"
        else:
            out[label] = "—"
    return out


def parse_master_completed() -> dict[str, str]:
    text = MASTER.read_text(encoding="utf-8")
    topics: dict[str, str] = {}
    for tid, name in ROW_RE.findall(text):
        if name.strip().lower() == "phase complete":
            continue
        topics[tid.strip()] = name.strip()
    return topics


def classify(total: int) -> str:
    if total <= 2:
        return "needs_reinforcement"
    if total <= 4:
        return "developing"
    return "strong"


def interval_days(classification: str, consecutive_strong_after: int) -> int:
    if classification == "needs_reinforcement":
        return 1
    if classification == "developing":
        return 3
    if consecutive_strong_after <= 1:
        return 7
    if consecutive_strong_after == 2:
        return 14
    if consecutive_strong_after == 3:
        return 30
    return 60


def md_cell(value: Any) -> str:
    if value is None or value == "":
        return "—"
    return str(value)


@dataclass
class TopicState:
    topic_id: str
    name: str
    mastery: str = "not_assessed"
    last_review: str | None = None
    next_review: str | None = None
    consecutive_strong: int = 0
    recall: int | None = None
    technical_reasoning: int | None = None
    practical_application: int | None = None
    total: int | None = None


def _strip_topic_id(cell: str) -> str:
    cell = cell.strip()
    m = re.match(r"`([^`]+)`", cell)
    return m.group(1).strip() if m else cell.strip("` ")


def _parse_tracker_row(line: str) -> TopicState | None:
    line = line.strip()
    if not line.startswith("|") or "`" not in line:
        return None
    cells = [c.strip() for c in line.strip("|").split("|")]
    if len(cells) < 10:
        return None
    tid = _strip_topic_id(cells[0])
    if not tid or tid == "Topic ID" or not re.match(r"^\d+(\.\d+)*$", tid):
        return None

    def parse_score(s: str) -> int | None:
        if s in ("—", "-", ""):
            return None
        return int(s)

    def parse_date(s: str) -> str | None:
        if s in ("—", "-", ""):
            return None
        return s

    return TopicState(
        topic_id=tid,
        name=cells[1].strip(),
        mastery=cells[2].strip(),
        last_review=parse_date(cells[3]),
        next_review=parse_date(cells[4]),
        consecutive_strong=int(cells[5]),
        recall=parse_score(cells[6]),
        technical_reasoning=parse_score(cells[7]),
        practical_application=parse_score(cells[8]),
        total=parse_score(cells[9]),
    )


def parse_tracker() -> dict[str, TopicState]:
    text = RETENTION.read_text(encoding="utf-8")
    start = text.find(TRACKER_TABLE_START)
    if start == -1:
        raise RuntimeError("Tracker section not found in CURRICULUM_RETENTION.md")
    end = text.find("\n---\n\n## Due for review", start)
    chunk = text[start:end] if end != -1 else text[start:]
    states: dict[str, TopicState] = {}
    for line in chunk.splitlines():
        row = _parse_tracker_row(line)
        if row:
            states[row.topic_id] = row
    return states


def format_tracker_row(state: TopicState) -> str:
    return (
        f"| `{state.topic_id}` | {state.name} | {state.mastery} | "
        f"{md_cell(state.last_review)} | {md_cell(state.next_review)} | "
        f"{state.consecutive_strong} | {md_cell(state.recall)} | "
        f"{md_cell(state.technical_reasoning)} | {md_cell(state.practical_application)} | "
        f"{md_cell(state.total)} |"
    )


def build_tracker_table(states: dict[str, TopicState], order: list[str]) -> str:
    header = (
        "| Topic ID | Topic | Mastery | Last review | Next review | "
        "Consecutive strong | Recall | Technical reasoning | "
        "Practical application | Total |"
    )
    sep = "| :--- | --- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |"
    rows = [header, sep]
    for tid in order:
        if tid in states:
            rows.append(format_tracker_row(states[tid]))
    return "\n".join(rows)


def _topic_list_table(topics: list[TopicState]) -> str:
    if not topics:
        return "_None._\n"
    lines = [
        "| Topic ID | Topic | Mastery | Next review |",
        "| :--- | --- | :--- | :--- |",
    ]
    for s in topics:
        lines.append(
            f"| `{s.topic_id}` | {s.name} | {s.mastery} | {md_cell(s.next_review)} |"
        )
    return "\n".join(lines) + "\n"


def partition_revision_buckets(
    states: dict[str, TopicState], today: date
) -> tuple[list[TopicState], list[TopicState], list[TopicState], list[TopicState]]:
    """Return due, overdue, needs_reinforcement, not_assessed (sorted by topic ID)."""
    due: list[TopicState] = []
    overdue: list[TopicState] = []
    reinforcement: list[TopicState] = []
    not_assessed: list[TopicState] = []
    for s in states.values():
        if s.mastery == "not_assessed":
            not_assessed.append(s)
        if s.mastery == "needs_reinforcement":
            reinforcement.append(s)
        scheduled = s.next_review
        is_due = s.mastery == "not_assessed" or scheduled is None
        if not is_due and scheduled:
            try:
                nd = date.fromisoformat(scheduled)
                is_due = nd <= today
                if nd < today:
                    overdue.append(s)
            except ValueError:
                is_due = True
        if is_due:
            due.append(s)
    key = topic_sort_key
    for bucket in (due, overdue, reinforcement, not_assessed):
        bucket.sort(key=lambda x: key(x.topic_id))
    return due, overdue, reinforcement, not_assessed


def last_assessment_date(states: dict[str, TopicState]) -> str | None:
    dates: list[date] = []
    for s in states.values():
        if not s.last_review:
            continue
        try:
            dates.append(date.fromisoformat(s.last_review[:10]))
        except ValueError:
            continue
    if not dates:
        return None
    return max(dates).isoformat()


def build_session_state_markdown(generated_at: datetime) -> str:
    position = parse_master_learning_position()
    progress = parse_master_progress_count()
    completed = parse_master_completed()
    try:
        states = parse_tracker()
    except (FileNotFoundError, RuntimeError):
        states = {}
    for tid, name in completed.items():
        if tid not in states:
            states[tid] = TopicState(topic_id=tid, name=name)
    today = generated_at.date()
    due, overdue, reinforcement, not_assessed = partition_revision_buckets(states, today)
    last_assess = last_assessment_date(states)
    total_completed = progress if progress is not None else len(completed)
    ts = generated_at.strftime("%Y-%m-%d %H:%M:%S UTC")

    return f"""# Curriculum session state

> **Auto-generated.** Regenerate with `py scripts/curriculum_retention.py session`. Do not edit by hand.

Copilot and tutors: start each lesson from this file. Teaching workflow: [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md).

**Retention protocol version:** {RETENTION_PROTOCOL_VERSION}  
**Generated at:** {ts}

---

## Learning position

| Field | Value |
| --- | --- |
| **Current module** | {position["Current module"]} |
| **Next module** | {position["Next module"]} |
| **Last completed module** | {position["Last completed module"]} |
| **Total completed leaf topics** | {total_completed} |

---

## Retention snapshot

| Metric | Count |
| --- | ---: |
| Tracked completed topics | {len(states)} |
| Due for revision | {len(due)} |
| Overdue for revision | {len(overdue)} |
| Requiring reinforcement | {len(reinforcement)} |
| Not yet assessed | {len(not_assessed)} |
| **Last assessment date** | {md_cell(last_assess)} |

---

## Topics due for revision

Eligible today: `not_assessed`, no next-review date, or next review on or before today.

{_topic_list_table(due)}

---

## Topics overdue for revision

Scheduled next review **before** today (excludes never-scheduled `not_assessed`).

{_topic_list_table(overdue)}

---

## Topics requiring reinforcement

Mastery `needs_reinforcement` from the latest complete assessment.

{_topic_list_table(reinforcement)}

---

## Topics not yet assessed

Mastery `not_assessed` (retention not yet measured).

{_topic_list_table(not_assessed)}

---

## Source files

| File | Role |
| --- | --- |
| [Curriculum-Master-Index.md](Curriculum-Master-Index.md) | Completion ticks and learning position |
| [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md) | Active retention tracker and scoring rules |
| [CURRICULUM_REVIEW_LOG.md](CURRICULUM_REVIEW_LOG.md) | Append-only assessment history |
| [CURRICULUM_TUTOR_PROTOCOL.md](CURRICULUM_TUTOR_PROTOCOL.md) | Option B tutor workflow for Copilot |
"""


def write_session_state(generated_at: datetime | None = None) -> None:
    when = generated_at or datetime.now(timezone.utc).replace(microsecond=0)
    SESSION_STATE.write_text(build_session_state_markdown(when), encoding="utf-8")
    _regenerate_copilot_context()


def _regenerate_copilot_context() -> None:
    """Refresh the paste-ready Copilot snapshot after session state is written."""
    import generate_copilot_context as gcc

    gcc.write_context()


def cmd_session() -> int:
    write_session_state()
    print(f"Wrote {SESSION_STATE.relative_to(REPO_ROOT)}")
    return 0


def due_section(states: dict[str, TopicState], today: date) -> str:
    due: list[TopicState] = []
    for s in states.values():
        if s.mastery == "not_assessed" or s.next_review is None:
            due.append(s)
            continue
        try:
            nd = date.fromisoformat(s.next_review)
        except ValueError:
            due.append(s)
            continue
        if nd <= today:
            due.append(s)
    due.sort(key=lambda x: x.topic_id)
    if not due:
        return "_None — all tracked topics are scheduled ahead of today._\n"
    lines = ["| Topic ID | Topic | Mastery | Next review |", "| :--- | --- | :--- | :--- |"]
    for s in due:
        lines.append(
            f"| `{s.topic_id}` | {s.name} | {s.mastery} | {md_cell(s.next_review)} |"
        )
    return "\n".join(lines) + "\n"


def write_retention(states: dict[str, TopicState], order: list[str]) -> None:
    text = RETENTION.read_text(encoding="utf-8")
    today = date.today()
    table = build_tracker_table(states, order)
    pattern = re.compile(
        r"(## Tracker\n\n)(.*?)(\n\n---\n\n## Due for review)",
        re.DOTALL,
    )
    if not pattern.search(text):
        raise RuntimeError("Could not replace Tracker table")
    text = pattern.sub(rf"\1{table}\3", text, count=1)
    due_pattern = re.compile(
        r"(## Due for review\n\n)(.*?)(\n\n---\n\n## Structured assessment)",
        re.DOTALL,
    )
    due_body = due_section(states, today)
    text = due_pattern.sub(rf"\1{due_body}\3", text, count=1)
    count_line = re.compile(r"^\*\*Tracked topics:\*\* \d+.*$", re.MULTILINE)
    text = count_line.sub(f"**Tracked topics:** {len(states)} (completed leaf topics from Master Index)", text)
    RETENTION.write_text(text, encoding="utf-8")


def append_review_log(entry: dict[str, Any]) -> None:
    log = REVIEW_LOG.read_text(encoding="utf-8")
    placeholder = "_No reviews recorded yet._"
    if placeholder in log:
        log = log.replace(placeholder, "").rstrip() + "\n\n"
    if not log.endswith("\n"):
        log += "\n"
    reviewed_at = entry["reviewed_at"]
    tid = entry["topic_id"]
    name = entry.get("topic_name", "")
    title = f"## {reviewed_at} — `{tid}` {name}\n\n"
    lines = [
        title,
        "| Field | Value |",
        "| --- | --- |",
    ]
    for key in (
        "recall",
        "technical_reasoning",
        "practical_application",
        "total",
        "classification",
        "incomplete",
        "consecutive_strong_after",
        "next_review",
        "source",
        "notes",
    ):
        if key in entry and entry[key] is not None:
            lines.append(f"| {key} | {entry[key]} |")
    lines.append("\n---\n\n")
    REVIEW_LOG.write_text(log + "\n".join(lines), encoding="utf-8")


def apply_assessment(
    state: TopicState,
    assessed: dict[str, Any],
    reviewed_at: date,
) -> dict[str, Any]:
    recall = assessed.get("recall")
    technical = assessed.get("technical_reasoning")
    practical = assessed.get("practical_application")
    dims = {
        "recall": recall,
        "technical_reasoning": technical,
        "practical_application": practical,
    }
    present = {k: v for k, v in dims.items() if v is not None}
    for k, v in present.items():
        if not isinstance(v, int) or v < 0 or v > 2:
            raise ValueError(f"{k} must be 0–2 for topic {state.topic_id}")

    incomplete = len(present) < 3
    total: int | None = None
    classification: str | None = None
    consecutive_after = state.consecutive_strong

    if present:
        state.recall = recall if recall is not None else state.recall
        state.technical_reasoning = (
            technical if technical is not None else state.technical_reasoning
        )
        state.practical_application = (
            practical if practical is not None else state.practical_application
        )

    state.last_review = reviewed_at.isoformat()

    if incomplete:
        state.mastery = "incomplete"
        state.total = None
        next_d = reviewed_at + timedelta(days=1)
        state.next_review = next_d.isoformat()
        log_entry = {
            "topic_id": state.topic_id,
            "topic_name": state.name,
            "reviewed_at": reviewed_at.isoformat(),
            **dims,
            "total": None,
            "classification": None,
            "incomplete": True,
            "consecutive_strong_after": consecutive_after,
            "next_review": state.next_review,
            "source": assessed.get("source", "copilot"),
            "notes": assessed.get("notes"),
        }
        return log_entry

    total = sum(dims[k] for k in ("recall", "technical_reasoning", "practical_application"))  # type: ignore[arg-type]
    classification = classify(total)
    state.total = total
    state.mastery = classification

    if classification == "strong":
        consecutive_after = state.consecutive_strong + 1
        state.consecutive_strong = consecutive_after
    else:
        consecutive_after = 0
        state.consecutive_strong = 0

    days = interval_days(classification, consecutive_after)
    state.next_review = (reviewed_at + timedelta(days=days)).isoformat()

    return {
        "topic_id": state.topic_id,
        "topic_name": state.name,
        "reviewed_at": reviewed_at.isoformat(),
        "recall": recall,
        "technical_reasoning": technical,
        "practical_application": practical,
        "total": total,
        "classification": classification,
        "incomplete": False,
        "consecutive_strong_after": consecutive_after,
        "next_review": state.next_review,
        "source": assessed.get("source", "copilot"),
        "notes": assessed.get("notes"),
    }


def cmd_sync() -> int:
    completed = parse_master_completed()
    try:
        states = parse_tracker()
    except (FileNotFoundError, RuntimeError):
        states = {}
    for tid, name in completed.items():
        if tid not in states:
            states[tid] = TopicState(topic_id=tid, name=name)
        else:
            states[tid].name = name
    order = sorted(states.keys(), key=topic_sort_key)
    write_retention(states, order)
    cmd_session()
    print(f"Synced {len(states)} topic(s) to tracker.")
    return 0


def cmd_assess(path: Path | None) -> int:
    completed = parse_master_completed()
    states = parse_tracker()
    for tid, name in completed.items():
        if tid not in states:
            states[tid] = TopicState(topic_id=tid, name=name)
    raw = path.read_text(encoding="utf-8") if path else sys.stdin.read()
    payload = json.loads(raw)
    items = payload if isinstance(payload, list) else payload.get("assessments", [])
    if not items:
        print("No assessments in payload.", file=sys.stderr)
        return 1

    for item in items:
        tid = item["topic_id"]
        if tid not in completed:
            print(f"Invalid topic_id (not a completed leaf in Master Index): {tid}", file=sys.stderr)
            return 1
        if tid not in states:
            states[tid] = TopicState(topic_id=tid, name=completed[tid])
        reviewed_raw = item.get("reviewed_at", date.today().isoformat())
        reviewed_at = date.fromisoformat(reviewed_raw[:10])
        log_entry = apply_assessment(states[tid], item, reviewed_at)
        append_review_log(log_entry)

    order = sorted(states.keys(), key=topic_sort_key)
    write_retention(states, order)
    cmd_session()
    print(f"Applied {len(items)} assessment(s).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Curriculum retention (Option B v2)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("sync", help="Add completed Master Index topics missing from tracker")
    sub.add_parser(
        "session",
        help="Regenerate CURRICULUM_SESSION_STATE.md (read-only for source files)",
    )
    assess_p = sub.add_parser("assess", help="Apply JSON assessment(s); stdin if no file")
    assess_p.add_argument("file", nargs="?", type=Path)
    args = parser.parse_args()
    if args.command == "sync":
        return cmd_sync()
    if args.command == "session":
        return cmd_session()
    if args.command == "assess":
        return cmd_assess(args.file)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())