#!/usr/bin/env python
"""Validate the pack: curriculum schema, duplicate weeks, broken internal
Markdown links, and invalid resource-verification values.

Usage:
    python tools/validate_pack.py
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CURRICULUM_PATH = ROOT / "curriculum.yaml"

REQUIRED_WEEK_FIELDS = [
    "week", "phase", "phase_name", "title", "is_review_week", "is_phase_gate",
    "playlist_label", "prerequisites", "hours", "outcomes", "theory_hint",
    "resources", "labs", "retrieval_questions", "failure_modes", "deliverable",
    "definition_of_done", "stretch_task", "reflection_prompts", "adaptation_options",
]
ALLOWED_VERIFICATION_STATUSES = {"verified", "needs-manual-check"}
ALLOWED_PLAYLIST_LABELS = {"krish-naik-core", "supplementary-extension", None}
ALLOWED_RESOURCE_LABELS = {"primary", "official-companion", "supplementary"}

EXCLUDED_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache"}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


class Issue:
    def __init__(self, category: str, message: str):
        self.category = category
        self.message = message

    def __str__(self):
        return f"[{self.category}] {self.message}"


def load_curriculum() -> dict | None:
    if not CURRICULUM_PATH.exists():
        return None
    with CURRICULUM_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def check_schema_and_duplicates(curriculum: dict, issues: list[Issue]) -> None:
    if not curriculum or "weeks" not in curriculum:
        issues.append(Issue("schema", "curriculum.yaml has no top-level 'weeks' list"))
        return

    weeks = curriculum["weeks"]
    seen_numbers = {}
    for i, w in enumerate(weeks):
        label = f"weeks[{i}]"
        number = w.get("week")
        if number is not None:
            label = f"week {number}"
            seen_numbers.setdefault(number, []).append(i)

        for field in REQUIRED_WEEK_FIELDS:
            if field not in w:
                issues.append(Issue("missing-field", f"{label}: missing required field '{field}'"))

        outcomes = w.get("outcomes") or []
        if not (3 <= len(outcomes) <= 6):
            issues.append(Issue("schema", f"{label}: expected 3-6 outcomes, found {len(outcomes)}"))

        labs = w.get("labs") or []
        if len(labs) < 2:
            issues.append(Issue("schema", f"{label}: expected at least 2 labs, found {len(labs)}"))

        rq = w.get("retrieval_questions") or []
        if len(rq) != 5:
            issues.append(Issue("schema", f"{label}: expected exactly 5 retrieval questions, found {len(rq)}"))

        if not w.get("deliverable"):
            issues.append(Issue("schema", f"{label}: missing deliverable"))
        if not (w.get("definition_of_done") or []):
            issues.append(Issue("schema", f"{label}: missing definition_of_done"))
        if not w.get("reflection_prompts"):
            issues.append(Issue("schema", f"{label}: missing reflection_prompts"))
        if not w.get("adaptation_options"):
            issues.append(Issue("schema", f"{label}: missing adaptation_options"))

        playlist_label = w.get("playlist_label")
        if playlist_label not in ALLOWED_PLAYLIST_LABELS:
            issues.append(Issue(
                "invalid-value",
                f"{label}: invalid playlist_label {playlist_label!r}, expected one of {ALLOWED_PLAYLIST_LABELS}",
            ))

        for r in w.get("resources") or []:
            status = r.get("verification_status")
            if status not in ALLOWED_VERIFICATION_STATUSES:
                issues.append(Issue(
                    "invalid-value",
                    f"{label}: resource {r.get('title')!r} has invalid verification_status "
                    f"{status!r}, expected one of {ALLOWED_VERIFICATION_STATUSES}",
                ))
            label_val = r.get("label")
            if label_val not in ALLOWED_RESOURCE_LABELS:
                issues.append(Issue(
                    "invalid-value",
                    f"{label}: resource {r.get('title')!r} has invalid label "
                    f"{label_val!r}, expected one of {ALLOWED_RESOURCE_LABELS}",
                ))

    duplicates = {n: idxs for n, idxs in seen_numbers.items() if len(idxs) > 1}
    for n, idxs in duplicates.items():
        issues.append(Issue("duplicate-week", f"week number {n} appears {len(idxs)} times (indices {idxs})"))

    numbers = sorted(seen_numbers)
    if numbers != list(range(1, 49)):
        missing = sorted(set(range(1, 49)) - set(numbers))
        extra = sorted(set(numbers) - set(range(1, 49)))
        if missing:
            issues.append(Issue("missing-week", f"missing week numbers: {missing}"))
        if extra:
            issues.append(Issue("invalid-week", f"unexpected week numbers outside 1-48: {extra}"))


def iter_markdown_files():
    for path in ROOT.rglob("*.md"):
        if any(part in EXCLUDED_DIRS for part in path.parts):
            continue
        yield path


def check_internal_links(issues: list[Issue]) -> None:
    for md_path in iter_markdown_files():
        try:
            text = md_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for match in LINK_RE.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if "{{" in target:
                continue  # unrendered template placeholder, not a real link yet
            target_no_anchor = target.split("#", 1)[0]
            if not target_no_anchor:
                continue
            resolved = (md_path.parent / target_no_anchor).resolve()
            if not resolved.exists():
                rel = md_path.relative_to(ROOT)
                issues.append(Issue("broken-link", f"{rel}: link to '{target}' does not resolve to an existing file"))


def check_supporting_files(issues: list[Issue]) -> None:
    required_templates = [
        "week-readme.md", "theory-notes.md", "lab-report.md", "algorithm-card.md",
        "project-readme.md", "model-card.md", "weekly-reflection.md",
    ]
    for name in required_templates:
        if not (ROOT / "templates" / name).exists():
            issues.append(Issue("missing-file", f"templates/{name} is required by tools/generate_week.py but missing"))

    required_tools = ["generate_week.py", "update_progress.py", "build_dashboard.py", "validate_pack.py"]
    for name in required_tools:
        if not (ROOT / "tools" / name).exists():
            issues.append(Issue("missing-file", f"tools/{name} is required but missing"))


def main(argv=None) -> int:
    issues: list[Issue] = []
    curriculum = load_curriculum()
    if curriculum is None:
        issues.append(Issue("missing-file", f"curriculum.yaml not found at {CURRICULUM_PATH}"))
    else:
        check_schema_and_duplicates(curriculum, issues)

    check_supporting_files(issues)
    check_internal_links(issues)

    if not issues:
        print("validate_pack: OK — no issues found.")
        return 0

    by_category: dict[str, list[Issue]] = {}
    for issue in issues:
        by_category.setdefault(issue.category, []).append(issue)

    print(f"validate_pack: {len(issues)} issue(s) found:\n")
    for category, cat_issues in sorted(by_category.items()):
        print(f"-- {category} ({len(cat_issues)}) --")
        for issue in cat_issues:
            print(f"  {issue.message}")
        print()

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
