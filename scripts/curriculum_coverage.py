#!/usr/bin/env python3
"""Curriculum coverage reporting, structural validation, and integrity checks.

Coverage measures curriculum structure, not learner completion.
The Master Index remains authoritative for official IDs, titles, and ticks.
This module is read-only except for regenerating CURRICULUM_COVERAGE_REPORT.md.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

import curriculum_checkpoint as checkpoint
import curriculum_hierarchy as hierarchy
import curriculum_prerequisites as prereq

SCRIPTS = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS.parent
STRUCTURE_SPEC_PATH = SCRIPTS / "curriculum_structure_spec.json"
BASELINE_PATH = SCRIPTS / "curriculum_integrity_baseline.json"
REPORT_PATH = REPO_ROOT / "CURRICULUM_COVERAGE_REPORT.md"

FULLY = "FULLY STRUCTURED"
PARTIAL = "PARTIALLY STRUCTURED"
MISSING = "MISSING STRUCTURE"

EXPECTED_CHECKPOINT_TYPES = ("COMPLETION", "REVIEW", "PAUSE", "END_OF_SESSION")
EXPECTED_LESSON_KEYS = {
    "module_id",
    "last_lesson_id",
    "last_lesson_title",
    "last_lesson_status",
    "next_lesson_id",
    "next_lesson_title",
    "next_lesson_status",
    "last_session_date",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def load_json(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise RuntimeError(f"{path.name} must contain a JSON object.")
    return data


def load_structure_spec(path: Path | None = None) -> dict[str, Any]:
    return load_json(path or STRUCTURE_SPEC_PATH)


def load_baseline(path: Path | None = None) -> dict[str, Any]:
    return load_json(path or BASELINE_PATH)


def spec_leaves(spec: dict[str, Any] | None = None) -> dict[str, dict[str, Any]]:
    data = spec if spec is not None else load_structure_spec()
    leaves = data.get("leaves") or {}
    if not isinstance(leaves, dict):
        raise RuntimeError("Structure specification leaves must be an object.")
    return {str(key): value for key, value in leaves.items() if isinstance(value, dict)}


def spec_items(spec: dict[str, Any] | None = None) -> dict[str, dict[str, Any]]:
    items: dict[str, dict[str, Any]] = {}
    for leaf in spec_leaves(spec).values():
        for item in leaf.get("items") or []:
            if isinstance(item, dict) and item.get("id"):
                items[str(item["id"])] = item
    return items


def _filled(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip()) and value.strip() not in {"—", "-"}


def hierarchy_sort_key(topic_id: str) -> list[int]:
    return [int(part) for part in topic_id.split(".")]


def collect_duplicate_ids(text: str | None = None) -> list[str]:
    seen: dict[str, int] = defaultdict(int)
    for row in hierarchy.topic_rows(text):
        seen[row.topic_id] += 1
    return [topic_id for topic_id, count in seen.items() if count > 1]


def invalid_hierarchy_errors(text: str | None = None) -> list[str]:
    errors: list[str] = []
    leaves = hierarchy.parse_master_leaves(text)
    rows = hierarchy.topic_rows(text)
    ids = {row.topic_id for row in rows}
    reserved = prereq.reserved_ids()
    references = prereq.reference_ids()
    deferred = set(load_structure_spec().get("deferred_leaves") or [])
    for row in rows:
        parts = row.topic_id.split(".")
        if any(not part.isdigit() for part in parts):
            errors.append(f"Invalid hierarchical ID `{row.topic_id}`.")
            continue
        if row.topic_id in reserved:
            errors.append(f"Reserved historical ID `{row.topic_id}` must not appear in the Master Index.")
        if row.topic_id in references:
            errors.append(f"Reference-syllabus ID `{row.topic_id}` must remain documentation-only.")
        if row.topic_id in deferred:
            errors.append(f"Deferred leaf `{row.topic_id}` is not authorised in the Master Index.")
        if hierarchy.is_subtopic_id(row.topic_id, ids):
            parent = row.parent_id or ""
            if parent not in leaves:
                errors.append(f"Official subtopic `{row.topic_id}` parent `{parent}` is not a Master Index leaf.")
            expected_parent = ".".join(parts[:-1])
            if parent != expected_parent:
                errors.append(f"Official subtopic `{row.topic_id}` has invalid parent `{parent}`.")
            if not row.name.strip():
                errors.append(f"Official subtopic `{row.topic_id}` is missing a title.")
    return errors


def leaf_structure(
    leaf_id: str,
    *,
    text: str | None = None,
    spec: dict[str, Any] | None = None,
) -> dict[str, Any]:
    data = spec if spec is not None else load_structure_spec()
    leaves = spec_leaves(data)
    entry = leaves.get(leaf_id) or {}
    representation = str(entry.get("representation") or "")
    items = [item for item in (entry.get("items") or []) if isinstance(item, dict)]
    official = hierarchy.official_subtopics_for_leaf(leaf_id, text)
    master_leaves = hierarchy.parse_master_leaves(text)
    title = master_leaves.get(leaf_id) or str(entry.get("title") or "")

    missing_objectives = [item["id"] for item in items if not _filled(item.get("learning_objective"))]
    missing_exercises = [item["id"] for item in items if not _filled(item.get("practical_exercise"))]
    missing_criteria = [item["id"] for item in items if not _filled(item.get("assessment_criteria"))]
    missing_titles = [item.get("id") for item in items if not _filled(item.get("title"))]

    catalog = set(master_leaves) | set(hierarchy.parse_master_subtopics(text)) | set(spec_items(data))
    reserved = set(data.get("reserved_historical_ids") or prereq.reserved_ids())
    references = set(data.get("documentation_only_reference_ids") or prereq.reference_ids())
    invalid_prereqs: list[str] = []
    for item in items:
        item_id = str(item.get("id") or "")
        for field in ("required", "recommended", "preview"):
            for ref in item.get(field) or []:
                ref_id = str(ref)
                if ref_id == item_id:
                    invalid_prereqs.append(f"{item_id} self-dependency")
                elif ref_id in reserved:
                    invalid_prereqs.append(f"{item_id} references reserved `{ref_id}`")
                elif representation != "reference" and ref_id in references:
                    invalid_prereqs.append(f"{item_id} references documentation-only `{ref_id}`")
                elif ref_id not in catalog and ref_id not in master_leaves:
                    invalid_prereqs.append(f"{item_id} missing {field} `{ref_id}`")

    has_items = bool(items) or bool(official)
    metadata_complete = (
        bool(items)
        and not missing_objectives
        and not missing_exercises
        and not missing_criteria
        and not missing_titles
    )
    official_aligned = True
    if representation == "reference":
        official_aligned = not official
    elif representation in {"official", "official_existing"}:
        official_ids = [item["topic_id"] for item in official]
        spec_ids = [str(item.get("id")) for item in items]
        official_aligned = official_ids == spec_ids and all(
            official[index]["title"] == items[index].get("title")
            for index in range(min(len(official), len(items)))
        )
    prerequisites_valid = not invalid_prereqs
    fully = (
        has_items
        and metadata_complete
        and official_aligned
        and prerequisites_valid
        and representation in {"reference", "official", "official_existing"}
    )
    if fully:
        status = FULLY
    elif has_items or official or items:
        status = PARTIAL
    else:
        status = MISSING

    outstanding: list[str] = []
    if not items:
        outstanding.append("missing structure metadata")
    if representation != "reference" and not official:
        outstanding.append("missing official subtopics")
    if representation == "reference" and official:
        outstanding.append("reference syllabus must not create official rows")
    if missing_objectives:
        outstanding.append("missing learning objectives")
    if missing_exercises:
        outstanding.append("missing practical exercises")
    if missing_criteria:
        outstanding.append("missing assessment criteria")
    if not official_aligned:
        outstanding.append("Master Index/specification mismatch")
    if invalid_prereqs:
        outstanding.append("invalid prerequisites")

    return {
        "leaf_id": leaf_id,
        "title": title,
        "representation": representation or "none",
        "status": status,
        "official_subtopic_count": len(official),
        "structure_item_count": len(items),
        "objectives_present": bool(items) and not missing_objectives,
        "exercises_present": bool(items) and not missing_exercises,
        "criteria_present": bool(items) and not missing_criteria,
        "prerequisites_valid": prerequisites_valid,
        "missing_objectives": missing_objectives,
        "missing_exercises": missing_exercises,
        "missing_criteria": missing_criteria,
        "invalid_prerequisites": invalid_prereqs,
        "outstanding": outstanding,
        "learner_complete": leaf_id in hierarchy.parse_master_completed_leaves(text),
    }


def coverage_snapshot(
    text: str | None = None,
    spec: dict[str, Any] | None = None,
) -> dict[str, Any]:
    master_text = hierarchy.read_master_text(text)
    data = spec if spec is not None else load_structure_spec()
    leaves = hierarchy.parse_master_leaves(master_text)
    rows = [leaf_structure(leaf_id, text=master_text, spec=data) for leaf_id in leaves]
    fully = [row for row in rows if row["status"] == FULLY]
    partial = [row for row in rows if row["status"] == PARTIAL]
    missing = [row for row in rows if row["status"] == MISSING]
    official_count = len(hierarchy.parse_master_subtopics(master_text))
    total = len(leaves)
    percentage = (len(fully) / total * 100) if total else 0.0
    missing_objectives = [item_id for row in rows for item_id in row["missing_objectives"]]
    missing_exercises = [item_id for row in rows for item_id in row["missing_exercises"]]
    missing_criteria = [item_id for row in rows for item_id in row["missing_criteria"]]
    invalid_prereqs = [item for row in rows for item in row["invalid_prerequisites"]]
    duplicates = collect_duplicate_ids(master_text)
    spec_ids = list(spec_items(data))
    spec_dupes = sorted({item_id for item_id in spec_ids if spec_ids.count(item_id) > 1})
    overlaps = data.get("overlaps") or []
    return {
        "total_assessable_leaves": total,
        "fully_structured_leaves": len(fully),
        "partially_structured_leaves": len(partial),
        "missing_structure_leaves": len(missing),
        "official_subtopic_count": official_count,
        "reference_item_count": sum(
            len(leaf.get("items") or [])
            for leaf in spec_leaves(data).values()
            if leaf.get("representation") == "reference"
        ),
        "coverage_percentage": percentage,
        "missing_learning_objectives": missing_objectives,
        "missing_practical_exercises": missing_exercises,
        "missing_assessment_criteria": missing_criteria,
        "invalid_prerequisite_references": invalid_prereqs,
        "duplicate_curriculum_ids": duplicates + spec_dupes,
        "overlaps": overlaps,
        "leaves": rows,
        "learner_completed_leaves": len(hierarchy.parse_master_completed_leaves(master_text)),
    }


def render_report(snapshot: dict[str, Any] | None = None) -> str:
    data = snapshot if snapshot is not None else coverage_snapshot()
    lines = [
        "# Curriculum coverage report",
        "",
        "Generated from the Master Index and `scripts/curriculum_structure_spec.json`.",
        "Do not edit the figures by hand. Coverage measures curriculum structure, not learner completion.",
        "",
        "## Summary",
        "",
        "| Measure | Value |",
        "| --- | ---: |",
        f"| Total assessable leaves | {data['total_assessable_leaves']} |",
        f"| Fully structured leaves | {data['fully_structured_leaves']} |",
        f"| Partially structured leaves | {data['partially_structured_leaves']} |",
        f"| Leaves missing structure | {data['missing_structure_leaves']} |",
        f"| Official subtopic count | {data['official_subtopic_count']} |",
        f"| Documentation-only reference items | {data['reference_item_count']} |",
        f"| Coverage percentage | {data['coverage_percentage']:.2f}% |",
        f"| Missing learning objectives | {len(data['missing_learning_objectives'])} |",
        f"| Missing practical exercises | {len(data['missing_practical_exercises'])} |",
        f"| Missing assessment criteria | {len(data['missing_assessment_criteria'])} |",
        f"| Invalid prerequisite references | {len(data['invalid_prerequisite_references'])} |",
        f"| Duplicate curriculum IDs | {len(data['duplicate_curriculum_ids'])} |",
        f"| Potentially overlapping topics | {len(data['overlaps'])} |",
        "",
        "Coverage percentage = fully structured leaves / total assessable leaves × 100.",
        f"Learner completion is separate: {data['learner_completed_leaves']} Master Index leaves are complete.",
        "",
        "## Missing structure details",
        "",
    ]
    if data["missing_learning_objectives"]:
        lines.append(
            "- Missing learning objectives: "
            + ", ".join(f"`{item}`" for item in data["missing_learning_objectives"])
        )
    else:
        lines.append("- Missing learning objectives: none")
    if data["missing_practical_exercises"]:
        lines.append(
            "- Missing practical exercises: "
            + ", ".join(f"`{item}`" for item in data["missing_practical_exercises"])
        )
    else:
        lines.append("- Missing practical exercises: none")
    if data["missing_assessment_criteria"]:
        lines.append(
            "- Missing assessment criteria: "
            + ", ".join(f"`{item}`" for item in data["missing_assessment_criteria"])
        )
    else:
        lines.append("- Missing assessment criteria: none")
    if data["invalid_prerequisite_references"]:
        lines.append("- Invalid prerequisite references:")
        for item in data["invalid_prerequisite_references"]:
            lines.append(f"  - {item}")
    else:
        lines.append("- Invalid prerequisite references: none")
    if data["duplicate_curriculum_ids"]:
        lines.append(
            "- Duplicate curriculum IDs: "
            + ", ".join(f"`{item}`" for item in data["duplicate_curriculum_ids"])
        )
    else:
        lines.append("- Duplicate curriculum IDs: none")
    lines.extend(["", "## Potentially overlapping topics", ""])
    if data["overlaps"]:
        for overlap in data["overlaps"]:
            topics = ", ".join(f"`{item}`" for item in overlap.get("topics") or [])
            lines.append(f"- {topics}: {overlap.get('note')}")
    else:
        lines.append("- None recorded")
    lines.extend(
        [
            "",
            "## Per-leaf coverage",
            "",
            "| Leaf ID | Title | Coverage status | Official subtopics | Objectives | Exercises | Criteria | Prerequisites valid | Outstanding structural work |",
            "| --- | --- | --- | ---: | --- | --- | --- | --- | --- |",
        ]
    )
    for row in data["leaves"]:
        outstanding = "; ".join(row["outstanding"]) if row["outstanding"] else "none"
        lines.append(
            "| `{leaf}` | {title} | {status} | {count} | {obj} | {exe} | {crit} | {pre} | {out} |".format(
                leaf=row["leaf_id"],
                title=row["title"].replace("|", "/"),
                status=row["status"],
                count=row["official_subtopic_count"],
                obj="yes" if row["objectives_present"] else "no",
                exe="yes" if row["exercises_present"] else "no",
                crit="yes" if row["criteria_present"] else "no",
                pre="yes" if row["prerequisites_valid"] else "no",
                out=outstanding.replace("|", "/"),
            )
        )
    lines.append("")
    return "\n".join(lines)


def write_report(path: Path | None = None) -> Path:
    target = path or REPORT_PATH
    target.write_text(render_report(), encoding="utf-8")
    return target


def checkpoint_compatibility_errors() -> list[str]:
    errors: list[str] = []
    if tuple(checkpoint.CHECKPOINT_TYPES) != EXPECTED_CHECKPOINT_TYPES and set(
        getattr(checkpoint, "CHECKPOINT_TYPES", ())
    ) != set(EXPECTED_CHECKPOINT_TYPES):
        # Accept either ordered tuple or equivalent set.
        actual = set(getattr(checkpoint, "CHECKPOINT_TYPES", ()))
        if actual != set(EXPECTED_CHECKPOINT_TYPES):
            errors.append("Checkpoint types are incompatible with Option B v2.")
    if set(checkpoint.LESSON_KEYS) != EXPECTED_LESSON_KEYS:
        errors.append("Checkpoint lesson_progress fields changed.")
    return errors


def integrity_findings(
    baseline: dict[str, Any] | None = None,
    text: str | None = None,
) -> dict[str, list[str]]:
    data = baseline if baseline is not None else load_baseline()
    master_text = hierarchy.read_master_text(text)
    blocking: list[str] = []
    historical: list[str] = []

    completed_leaves = hierarchy.parse_master_completed_leaves(master_text)
    for leaf_id, title in (data.get("completed_leaves") or {}).items():
        if leaf_id not in completed_leaves:
            blocking.append(f"Completed leaf `{leaf_id}` is no longer complete.")
        elif completed_leaves[leaf_id] != title:
            blocking.append(f"Completed leaf `{leaf_id}` title changed.")

    subtopics = hierarchy.parse_master_subtopics(master_text)
    for topic_id, title in (data.get("completed_official_subtopics") or {}).items():
        item = subtopics.get(topic_id)
        if item is None:
            blocking.append(f"Completed official subtopic `{topic_id}` is missing.")
        elif not item["completed"]:
            blocking.append(f"Completed official subtopic `{topic_id}` is no longer complete.")
        elif item["title"] != title:
            blocking.append(f"Completed official subtopic `{topic_id}` title changed.")

    leaves = hierarchy.parse_master_leaves(master_text)
    if len(leaves) != int(data.get("leaf_count") or 0):
        blocking.append(
            f"Assessable leaf count changed from {data.get('leaf_count')} to {len(leaves)}."
        )

    for reserved_id in data.get("reserved_historical_ids") or []:
        if reserved_id in hierarchy.topic_ids(master_text):
            blocking.append(f"Reserved historical ID `{reserved_id}` appeared in the Master Index.")
    for reference_id in data.get("documentation_only_reference_ids") or []:
        if reference_id in hierarchy.topic_ids(master_text):
            blocking.append(
                f"Documentation-only ID `{reference_id}` appeared in the Master Index."
            )

    file_hashes = data.get("files") or {}
    progress_files = {
        "CURRICULUM_LESSON_STATE.json": REPO_ROOT / "CURRICULUM_LESSON_STATE.json",
        "CURRICULUM_PAUSE_STATE.json": REPO_ROOT / "CURRICULUM_PAUSE_STATE.json",
        "CURRICULUM_ACTIVITY_HISTORY.json": REPO_ROOT / "CURRICULUM_ACTIVITY_HISTORY.json",
        "CURRICULUM_RETENTION.md": REPO_ROOT / "CURRICULUM_RETENTION.md",
        "CURRICULUM_REVIEW_LOG.md": REPO_ROOT / "CURRICULUM_REVIEW_LOG.md",
    }
    for name, path in progress_files.items():
        expected = file_hashes.get(name)
        if not expected or not path.is_file():
            continue
        actual = sha256_file(path)
        if actual == expected:
            continue
        if name == "CURRICULUM_REVIEW_LOG.md":
            historical.append(
                "Review log hash differs from the expansion baseline. Confirm entries were appended only."
            )
        elif name == "CURRICULUM_ACTIVITY_HISTORY.json":
            current = load_json(path)
            current_ids = [item.get("activity_id") for item in current.get("activities") or []]
            baseline_ids = list(data.get("activity_ids") or [])
            if current_ids[: len(baseline_ids)] != baseline_ids:
                blocking.append("Historical activity records were rewritten or removed.")
            else:
                historical.append("Activity history changed after the expansion baseline.")
        elif name == "CURRICULUM_PAUSE_STATE.json":
            historical.append(f"{name} differs from the expansion baseline.")
        elif name == "CURRICULUM_LESSON_STATE.json":
            current_lesson = load_json(path)
            baseline_lesson = data.get("lesson_state") or {}
            preserved = (
                current_lesson.get("last_lesson_id") == baseline_lesson.get("last_lesson_id")
                and current_lesson.get("last_lesson_title") == baseline_lesson.get("last_lesson_title")
                and current_lesson.get("last_lesson_status") == baseline_lesson.get("last_lesson_status")
            )
            if not preserved:
                blocking.append("Historical last completed official lesson was rewritten.")
            elif current_lesson != baseline_lesson:
                historical.append(
                    "Lesson continuation advanced after the expansion baseline; "
                    "the last completed official lesson is unchanged."
                )
        elif name == "CURRICULUM_RETENTION.md":
            historical.append("Retention tracker differs from the expansion baseline.")

    baseline_lesson = data.get("lesson_state") or {}
    try:
        current_lesson = json.loads(
            (REPO_ROOT / "CURRICULUM_LESSON_STATE.json").read_text(encoding="utf-8")
        )
    except (OSError, json.JSONDecodeError):
        blocking.append("Lesson state could not be read.")
        current_lesson = {}
    if baseline_lesson and current_lesson:
        if current_lesson.get("last_lesson_id") != baseline_lesson.get("last_lesson_id"):
            blocking.append("Last official lesson ID differs from the expansion baseline.")

    return {"blocking": blocking, "historical": historical}


def validate_structure(
    text: str | None = None,
    spec: dict[str, Any] | None = None,
) -> dict[str, list[str]]:
    master_text = hierarchy.read_master_text(text)
    data = spec if spec is not None else load_structure_spec()
    blocking: list[str] = []
    warnings: list[str] = []

    blocking.extend(f"Duplicate curriculum ID `{topic_id}`." for topic_id in collect_duplicate_ids(master_text))
    blocking.extend(invalid_hierarchy_errors(master_text))
    blocking.extend(prereq.validate_live(master_text))
    try:
        import curriculum_learning_paths as paths

        blocking.extend(paths.validate_catalog(text=master_text))
        blocking.extend(paths.validate_path_state(paths.load_path_state()))
    except Exception as exc:
        blocking.append(f"Learning-path validation failed: {exc}")
    try:
        import curriculum_roadmap as roadmap

        blocking.extend(roadmap.validate_live())
    except Exception as exc:
        blocking.append(f"Roadmap validation failed: {exc}")

    leaves = hierarchy.parse_master_leaves(master_text)
    spec_leaf_map = spec_leaves(data)
    missing_spec = sorted(set(leaves) - set(spec_leaf_map), key=hierarchy_sort_key)
    extra_spec = sorted(set(spec_leaf_map) - set(leaves), key=hierarchy_sort_key)
    for leaf_id in missing_spec:
        blocking.append(f"Master Index leaf `{leaf_id}` is missing from the structure specification.")
    for leaf_id in extra_spec:
        blocking.append(f"Structure specification leaf `{leaf_id}` is not a Master Index leaf.")

    official = hierarchy.parse_master_subtopics(master_text)
    items = spec_items(data)
    references = set(data.get("documentation_only_reference_ids") or [])
    for topic_id, item in official.items():
        spec_item = items.get(topic_id)
        if spec_item is None:
            blocking.append(f"Official subtopic `{topic_id}` is missing from the structure specification.")
            continue
        if str(spec_item.get("title") or "") != str(item["title"]):
            blocking.append(
                f"Structure specification title for `{topic_id}` does not match the Master Index."
            )
        parent = ".".join(topic_id.split(".")[:-1])
        leaf_entry = spec_leaf_map.get(parent) or {}
        if leaf_entry.get("representation") == "reference":
            blocking.append(f"Completed-leaf reference ID `{topic_id}` must not be an official row.")

    for item_id, item in items.items():
        parent = ".".join(item_id.split(".")[:-1])
        leaf_entry = spec_leaf_map.get(parent) or {}
        representation = leaf_entry.get("representation")
        if representation == "reference":
            if item_id not in references:
                blocking.append(f"Reference item `{item_id}` is not listed as documentation-only.")
            if item_id in official:
                blocking.append(f"Reference item `{item_id}` must not be an official Master Index row.")
        elif item_id not in official:
            blocking.append(f"Official specification item `{item_id}` is missing from the Master Index.")
        if not _filled(item.get("title")):
            blocking.append(f"`{item_id}` is missing a title.")
        if not _filled(item.get("learning_objective")):
            blocking.append(f"`{item_id}` is missing a learning objective.")
        if not _filled(item.get("practical_exercise")):
            blocking.append(f"`{item_id}` is missing a practical exercise.")
        if not _filled(item.get("assessment_criteria")):
            blocking.append(f"`{item_id}` is missing assessment criteria.")

    snapshot = coverage_snapshot(master_text, data)
    if snapshot["duplicate_curriculum_ids"]:
        blocking.append("Duplicate curriculum IDs remain.")
    if snapshot["invalid_prerequisite_references"]:
        blocking.extend(snapshot["invalid_prerequisite_references"])
    if snapshot["coverage_percentage"] != (
        snapshot["fully_structured_leaves"] / snapshot["total_assessable_leaves"] * 100
        if snapshot["total_assessable_leaves"]
        else 0.0
    ):
        blocking.append("Coverage percentage is inconsistent with fully structured leaf count.")

    blocking.extend(checkpoint_compatibility_errors())

    try:
        import generate_copilot_context as gcc

        gcc.load_curriculum()
    except Exception as exc:  # pragma: no cover - surfaced as validation error
        blocking.append(f"Copilot context generation failed: {exc}")

    integrity = integrity_findings(text=master_text)
    blocking.extend(integrity["blocking"])

    # Deduplicate while preserving order.
    def unique(values: list[str]) -> list[str]:
        seen: set[str] = set()
        ordered: list[str] = []
        for value in values:
            if value not in seen:
                ordered.append(value)
                seen.add(value)
        return ordered

    return {
        "blocking": unique(blocking),
        "warnings": unique(warnings),
        "historical": unique(integrity["historical"]),
    }


def cmd_report() -> int:
    path = write_report()
    snapshot = coverage_snapshot()
    print(f"Wrote {path.relative_to(REPO_ROOT)}")
    print(
        "Coverage: {fully}/{total} fully structured leaves ({pct:.2f}%).".format(
            fully=snapshot["fully_structured_leaves"],
            total=snapshot["total_assessable_leaves"],
            pct=snapshot["coverage_percentage"],
        )
    )
    return 0


def cmd_validate() -> int:
    result = validate_structure()
    print("Blocking structural errors:", len(result["blocking"]))
    for item in result["blocking"]:
        print(f"- {item}")
    print("Structural warnings:", len(result["warnings"]))
    for item in result["warnings"]:
        print(f"- {item}")
    print("Historical progress inconsistencies:", len(result["historical"]))
    for item in result["historical"]:
        print(f"- {item}")
    snapshot = coverage_snapshot()
    print(
        "Coverage: {fully}/{total} fully structured leaves ({pct:.2f}%).".format(
            fully=snapshot["fully_structured_leaves"],
            total=snapshot["total_assessable_leaves"],
            pct=snapshot["coverage_percentage"],
        )
    )
    return 1 if result["blocking"] else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Curriculum coverage report and validation.")
    parser.add_argument("command", choices=("report", "validate"))
    args = parser.parse_args(argv)
    if args.command == "report":
        return cmd_report()
    return cmd_validate()


if __name__ == "__main__":
    sys.exit(main())
