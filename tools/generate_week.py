#!/usr/bin/env python
"""Materialize a week's folder under weeks/ from curriculum.yaml + templates/.

Idempotent and non-destructive: an existing file is left untouched unless
--force is passed, and even then a timestamped backup is written first.

Usage:
    python tools/generate_week.py --week 5
    python tools/generate_week.py --all
    python tools/generate_week.py --week 5 --force
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CURRICULUM_PATH = ROOT / "curriculum.yaml"
TEMPLATES_DIR = ROOT / "templates"
WEEKS_DIR = ROOT / "weeks"

MIN_WEEK, MAX_WEEK = 1, 48


class PackError(Exception):
    """Raised for user-facing, expected errors (bad input, missing data)."""


def load_curriculum() -> dict:
    if not CURRICULUM_PATH.exists():
        raise PackError(f"curriculum.yaml not found at {CURRICULUM_PATH}")
    with CURRICULUM_PATH.open(encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not data or "weeks" not in data:
        raise PackError("curriculum.yaml is missing a top-level 'weeks' list")
    return data


def get_week(curriculum: dict, number: int) -> dict:
    if not (MIN_WEEK <= number <= MAX_WEEK):
        raise PackError(f"week must be between {MIN_WEEK} and {MAX_WEEK}, got {number}")
    for w in curriculum["weeks"]:
        if w["week"] == number:
            return w
    raise PackError(f"week {number} not found in curriculum.yaml")


def load_template(name: str) -> str:
    path = TEMPLATES_DIR / name
    if not path.exists():
        raise PackError(f"template not found: {path}")
    return path.read_text(encoding="utf-8")


def render(template: str, mapping: dict) -> str:
    out = template
    for key, value in mapping.items():
        out = out.replace(f"{{{{{key}}}}}", str(value))
    return out


def _bulleted(items) -> str:
    return "\n".join(f"- {item}" for item in items) if items else "- (none)"


def _numbered(items) -> str:
    return "\n".join(f"{i}. {item}" for i, item in enumerate(items, start=1)) if items else "1. (none)"


def _resources_md(resources) -> str:
    lines = []
    for r in resources:
        lines.append(
            f"- **[{r['label']}]** [{r['title']}]({r['url']}) — {r['note']} "
            f"(verification: `{r['verification_status']}`, checked {r['access_date']})"
        )
    return "\n".join(lines) if lines else "- (none)"


def _labs_md(labs) -> str:
    blocks = []
    for i, lab in enumerate(labs, start=1):
        blocks.append(
            f"### Lab {i}: {lab['title']} ({lab['kind']})\n\n"
            f"- **Objective:** {lab['objective']}\n"
            f"- **Dataset:** {lab['dataset']}\n"
            f"- **Prerequisites:** {lab['prerequisites']}\n"
            f"- **Time estimate:** {lab['time_estimate_hours']}h\n"
            f"- **From-scratch:** {'yes' if lab['from_scratch'] else 'no'}\n"
            f"- **Success criteria:** {lab['success_criteria']}\n"
            f"- **Reproducible seed required:** {'yes' if lab['reproducible_seed'] else 'no'}\n"
            f"- **Leakage check:** {lab['leakage_check']}\n"
        )
    return "\n".join(blocks)


def _quiz_md(week: dict) -> str:
    questions = week["retrieval_questions"]
    q_lines = "\n".join(f"{i}. {q}" for i, q in enumerate(questions, start=1))
    return (
        f"# Retrieval practice — Week {week['week']}: {week['title']}\n\n"
        "Answer from memory first. Only open your notes after you've written "
        "(or spoken) an attempt at every question.\n\n"
        f"{q_lines}\n\n"
        "<details>\n<summary>Answer key (click to expand — self-check, don't peek early)</summary>\n\n"
        "These questions are answered by this week's theory hint and resources, "
        "not a fixed one-line key — that's deliberate: retrieval practice for "
        "concepts works better than memorizing a canned phrase.\n\n"
        f"**Theory hint for grounding your answers:**\n\n{week['theory_hint']}\n\n"
        "**Where to check yourself:** your own `theory-notes.md`, this week's "
        "`resources` list in `README.md`, and the lab(s) you just completed.\n\n"
        "</details>\n"
    )


def build_mapping(week: dict) -> dict:
    review_badge = " — **Review week**" if week["is_review_week"] else ""
    gate_badge = " — **Phase gate**" if week["is_phase_gate"] else ""
    dod = week["definition_of_done"]
    adapt = week["adaptation_options"]
    return {
        "WEEK_NUMBER": week["week"],
        "WEEK_TITLE": week["title"],
        "PHASE_NUMBER": week["phase"],
        "PHASE_NAME": week["phase_name"],
        "REVIEW_BADGE": review_badge,
        "GATE_BADGE": gate_badge,
        "PREREQUISITES": week["prerequisites"],
        "PLAYLIST_LABEL": week["playlist_label"] or "n/a (not a Phase 3 week)",
        "HOURS_MIN": week["hours"]["minimum_viable"],
        "HOURS_STANDARD": week["hours"]["standard"],
        "HOURS_STRETCH": week["hours"]["stretch"],
        "OUTCOMES_LIST": _bulleted(week["outcomes"]),
        "THEORY_HINT": week["theory_hint"],
        "RESOURCES_LIST": _resources_md(week["resources"]),
        "LABS_LIST": _labs_md(week["labs"]),
        "FAILURE_MODES_LIST": _bulleted(week["failure_modes"]),
        "DELIVERABLE": week["deliverable"],
        "DOD_LIST": _bulleted(dod),
        "STRETCH_TASK": week["stretch_task"]["task"],
        "THEORY_HINT_SOURCE_NOTE": (week["resources"][0]["title"] if week["resources"] else "see README.md"),
        "ALGORITHM_NAME": week["title"],
        "RETRIEVAL_PROMPTS_LIST": _numbered(week["reflection_prompts"]),
        "ADAPT_ADVANCE": adapt["advance"],
        "ADAPT_REPEAT": adapt["repeat"],
        "ADAPT_REDUCE_SCOPE": adapt["reduce-scope"],
    }


def make_notebook(week: dict) -> dict:
    lab = week["labs"][0]
    md_source = (
        f"# Lab 1 (guided): {lab['title']}\n\n"
        f"**Objective:** {lab['objective']}\n\n"
        f"**Dataset:** {lab['dataset']}\n\n"
        f"**Success criteria:** {lab['success_criteria']}\n\n"
        "Follow the guided steps below, then move to `lab-02.py` for the "
        "partially-blank version."
    )
    return {
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": md_source.splitlines(keepends=True)},
            {
                "cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
                "source": [
                    "# Step 1: imports and reproducible seed\n",
                    "import numpy as np\n",
                    "\n",
                    "SEED = 42\n",
                    "rng = np.random.default_rng(SEED)\n",
                ],
            },
            {
                "cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
                "source": [
                    "# Step 2: load / construct the dataset described above\n",
                    "# TODO: replace with the real loading step for this lab\n",
                ],
            },
            {
                "cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
                "source": [
                    "# Step 3: baseline, then the real approach\n",
                    "# TODO\n",
                ],
            },
            {
                "cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
                "source": [
                    "# Step 4: check success criteria with an explicit assertion, not just eyeballing output\n",
                    "# TODO: assert <success criteria holds>\n",
                ],
            },
        ],
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.11"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def make_lab02(week: dict) -> str:
    lab = week["labs"][1] if len(week["labs"]) > 1 else week["labs"][0]
    return (
        f'"""Lab 2 (partially blank): {lab["title"]} — Week {week["week"]}.\n\n'
        f'Objective: {lab["objective"]}\n'
        f'Dataset: {lab["dataset"]}\n'
        f'Success criteria: {lab["success_criteria"]}\n'
        '"""\nfrom __future__ import annotations\n\nimport numpy as np\n\nSEED = 42\n\n\n'
        "def load_data():\n"
        '    """TODO: load/construct this lab\'s dataset. Raise NotImplementedError\n'
        '    until you fill this in — that keeps this file honestly \'partially\n'
        '    blank\' rather than silently passing on empty logic."""\n'
        "    raise NotImplementedError(\"fill in load_data() for this lab\")\n\n\n"
        "def run(data):\n"
        '    """TODO: implement this week\'s approach on `data`."""\n'
        "    raise NotImplementedError(\"fill in run() for this lab\")\n\n\n"
        "def check_success(result):\n"
        f'    """TODO: assert the success criteria stated above: {lab["success_criteria"]}"""\n'
        "    raise NotImplementedError(\"fill in check_success() for this lab\")\n\n\n"
        "def main():\n"
        "    rng = np.random.default_rng(SEED)\n"
        "    data = load_data()\n"
        "    result = run(data)\n"
        "    check_success(result)\n"
        '    print("Lab 2 succeeded.")\n\n\n'
        'if __name__ == "__main__":\n'
        "    main()\n"
    )


def backup_path(path: Path) -> Path:
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    return path.with_name(f"{path.name}.bak.{stamp}")


def write_file(path: Path, content: str, force: bool) -> str:
    """Returns 'created', 'skipped', or 'overwritten'."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if not force:
            return "skipped"
        shutil.copy2(path, backup_path(path))
        path.write_text(content, encoding="utf-8")
        return "overwritten"
    path.write_text(content, encoding="utf-8")
    return "created"


def generate_week(curriculum: dict, number: int, force: bool = False) -> dict:
    week = get_week(curriculum, number)
    mapping = build_mapping(week)
    week_dir = WEEKS_DIR / f"week-{number:02d}"

    results = {}
    results["README.md"] = write_file(
        week_dir / "README.md", render(load_template("week-readme.md"), mapping), force
    )
    results["theory-notes.md"] = write_file(
        week_dir / "theory-notes.md", render(load_template("theory-notes.md"), mapping), force
    )
    results["quiz.md"] = write_file(week_dir / "quiz.md", _quiz_md(week), force)
    results["reflection.md"] = write_file(
        week_dir / "reflection.md", render(load_template("weekly-reflection.md"), mapping), force
    )

    nb_path = week_dir / "lab-01.ipynb"
    if nb_path.exists() and not force:
        results["lab-01.ipynb"] = "skipped"
    else:
        if nb_path.exists() and force:
            shutil.copy2(nb_path, backup_path(nb_path))
            results["lab-01.ipynb"] = "overwritten"
        else:
            results["lab-01.ipynb"] = "created"
        nb_path.parent.mkdir(parents=True, exist_ok=True)
        nb_path.write_text(json.dumps(make_notebook(week), indent=1), encoding="utf-8")

    results["lab-02.py"] = write_file(week_dir / "lab-02.py", make_lab02(week), force)

    return {"week": number, "dir": str(week_dir.relative_to(ROOT)), "files": results}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Materialize week folder(s) under weeks/ from curriculum.yaml.",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--week", type=int, help=f"Week number ({MIN_WEEK}-{MAX_WEEK}) to generate.")
    group.add_argument("--all", action="store_true", help="Generate all 48 weeks.")
    parser.add_argument(
        "--force", action="store_true",
        help="Overwrite existing files (a timestamped .bak copy is made first).",
    )
    args = parser.parse_args(argv)

    try:
        curriculum = load_curriculum()
        if args.all:
            summaries = [generate_week(curriculum, n, args.force) for n in range(MIN_WEEK, MAX_WEEK + 1)]
        else:
            summaries = [generate_week(curriculum, args.week, args.force)]
    except PackError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    for s in summaries:
        counts = {}
        for status in s["files"].values():
            counts[status] = counts.get(status, 0) + 1
        summary_str = ", ".join(f"{v} {k}" for k, v in counts.items())
        print(f"week {s['week']:>2} -> {s['dir']} ({summary_str})")

    if any(status == "skipped" for s in summaries for status in s["files"].values()):
        print("\nSome files already existed and were left untouched (use --force to overwrite; a backup is made first).")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
