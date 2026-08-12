#!/usr/bin/env python
"""Update progress/ledger.yaml for one week — validated, atomic, diff-friendly.

Usage:
    python tools/update_progress.py --week 1 --status in-progress --hours 2.5
    python tools/update_progress.py --week 1 --status completed --confidence 4
    python tools/update_progress.py --week 1 --status blocked --blocker "can't install torch on 32-bit Windows"
    python tools/update_progress.py --week 1 --status skipped-with-reason --reason "already knew this from a prior course"
    python tools/update_progress.py --week 1 --evidence weeks/week-01/README.md
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "progress" / "ledger.yaml"

MIN_WEEK, MAX_WEEK = 1, 48
STATUSES = [
    "not-started", "planned", "in-progress", "blocked",
    "needs-review", "completed", "skipped-with-reason",
]

RECORD_FIELD_ORDER = [
    "week", "phase", "status", "planned_hours", "actual_hours",
    "theory_done", "lab_done", "quiz_done", "teachback_done", "project_done",
    "quiz_score", "confidence", "blockers", "evidence_links",
    "reflection_summary", "adaptation_decision", "completion_date",
]


class PackError(Exception):
    pass


def load_ledger() -> dict:
    if not LEDGER_PATH.exists():
        return {"weeks": {}}
    with LEDGER_PATH.open(encoding="utf-8") as f:
        data = yaml.safe_load(f) or {"weeks": {}}
    data.setdefault("weeks", {})
    return data


def blank_record(week: int) -> dict:
    return {
        "week": week,
        "phase": None,
        "status": "not-started",
        "planned_hours": 10,
        "actual_hours": 0,
        "theory_done": False,
        "lab_done": False,
        "quiz_done": False,
        "teachback_done": False,
        "project_done": False,
        "quiz_score": None,
        "confidence": None,
        "blockers": [],
        "evidence_links": [],
        "reflection_summary": None,
        "adaptation_decision": None,
        "completion_date": None,
    }


def ordered(record: dict) -> dict:
    return {k: record.get(k) for k in RECORD_FIELD_ORDER}


def atomic_write_yaml(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".ledger-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write("# Machine-readable progress ledger. Prefer tools/update_progress.py\n")
            f.write("# over hand-editing so writes stay validated and atomic.\n\n")
            yaml.dump(data, f, sort_keys=False, allow_unicode=True, width=100)
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            os.remove(tmp_name)


def validate_week(week: int) -> None:
    if not (MIN_WEEK <= week <= MAX_WEEK):
        raise PackError(f"--week must be between {MIN_WEEK} and {MAX_WEEK}, got {week}")


def validate_status(status: str) -> None:
    if status not in STATUSES:
        raise PackError(f"--status must be one of {STATUSES}, got {status!r}")


def validate_hours(hours) -> None:
    if hours is None:
        return
    if hours < 0:
        raise PackError(f"--hours must be >= 0, got {hours}")


def validate_confidence(confidence) -> None:
    if confidence is None:
        return
    if confidence not in (1, 2, 3, 4, 5):
        raise PackError(f"--confidence must be an integer 1-5, got {confidence}")


def validate_quiz_score(score) -> None:
    if score is None:
        return
    if not (0 <= score <= 100):
        raise PackError(f"--quiz-score must be 0-100, got {score}")


def apply_update(record: dict, args: argparse.Namespace) -> dict:
    record = dict(record)
    record["status"] = args.status
    if args.phase is not None:
        record["phase"] = args.phase
    if args.hours is not None:
        record["actual_hours"] = round(record.get("actual_hours", 0) + args.hours, 2)
    if args.confidence is not None:
        record["confidence"] = args.confidence
    if args.quiz_score is not None:
        record["quiz_score"] = args.quiz_score
        record["quiz_done"] = True
    if args.theory_done:
        record["theory_done"] = True
    if args.lab_done:
        record["lab_done"] = True
    if args.teachback_done:
        record["teachback_done"] = True
    if args.project_done:
        record["project_done"] = True
    if args.blocker:
        record["blockers"] = list(record.get("blockers") or []) + [args.blocker]
    if args.evidence:
        record["evidence_links"] = list(record.get("evidence_links") or []) + list(args.evidence)
    if args.note:
        record["reflection_summary"] = args.note
    if args.adaptation:
        record["adaptation_decision"] = args.adaptation
    if args.reason and args.status == "skipped-with-reason":
        record["reflection_summary"] = args.reason

    if args.status == "completed":
        record["completion_date"] = dt.date.today().isoformat()
        record["theory_done"] = True
        record["lab_done"] = True
        record["quiz_done"] = True
    elif args.status in ("not-started", "planned", "in-progress", "blocked", "needs-review"):
        record["completion_date"] = None

    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Validated, atomic updates to progress/ledger.yaml.")
    parser.add_argument("--week", type=int, required=True, help=f"Week number ({MIN_WEEK}-{MAX_WEEK}).")
    parser.add_argument("--status", choices=STATUSES, required=True, help="New status for this week.")
    parser.add_argument("--hours", type=float, default=None, help="Hours to ADD to actual_hours this call.")
    parser.add_argument("--confidence", type=int, default=None, help="Confidence 1-5.")
    parser.add_argument("--quiz-score", type=float, default=None, dest="quiz_score", help="Quiz score 0-100.")
    parser.add_argument("--phase", type=int, default=None, help="Override phase number (rarely needed).")
    parser.add_argument("--theory-done", action="store_true", help="Mark theory notes complete.")
    parser.add_argument("--lab-done", action="store_true", help="Mark lab(s) complete.")
    parser.add_argument("--teachback-done", action="store_true", help="Mark teach-back/algorithm card complete.")
    parser.add_argument("--project-done", action="store_true", help="Mark this week's deliverable complete.")
    parser.add_argument("--blocker", type=str, default=None, help="Append a blocker description.")
    parser.add_argument("--evidence", action="append", default=None, help="Relative repo path; repeatable.")
    parser.add_argument("--note", type=str, default=None, help="Short reflection summary.")
    parser.add_argument(
        "--adaptation", choices=["advance", "repeat", "reduce-scope"], default=None,
        help="This week's adaptation decision.",
    )
    parser.add_argument("--reason", type=str, default=None, help="Reason text, used with --status skipped-with-reason.")
    args = parser.parse_args(argv)

    try:
        validate_week(args.week)
        validate_status(args.status)
        validate_hours(args.hours)
        validate_confidence(args.confidence)
        validate_quiz_score(args.quiz_score)
        if args.status == "skipped-with-reason" and not args.reason:
            raise PackError("--status skipped-with-reason requires --reason")

        ledger = load_ledger()
        existing = ledger["weeks"].get(args.week) or blank_record(args.week)
        updated = apply_update(existing, args)
        ledger["weeks"][args.week] = ordered(updated)
        ledger["weeks"] = {k: ledger["weeks"][k] for k in sorted(ledger["weeks"])}
        atomic_write_yaml(LEDGER_PATH, ledger)
    except PackError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    print(f"week {args.week}: status={args.status}" + (f", +{args.hours}h" if args.hours else ""))
    print("Run `python tools/build_dashboard.py` to refresh progress/dashboard.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
