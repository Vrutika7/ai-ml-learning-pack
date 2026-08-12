"""Behavioral tests for tools/*.py: idempotency, validation, atomic writes."""
import json

import pytest
import yaml

import tools.build_dashboard as bd
import tools.generate_week as gw
import tools.update_progress as up
import tools.validate_pack as vp

# ---------------------------------------------------------------------------
# generate_week.py
# ---------------------------------------------------------------------------

def test_get_week_rejects_out_of_range():
    curriculum = {"weeks": [{"week": 1}]}
    with pytest.raises(gw.PackError):
        gw.get_week(curriculum, 0)
    with pytest.raises(gw.PackError):
        gw.get_week(curriculum, 49)


def test_get_week_missing_raises():
    curriculum = {"weeks": [{"week": 1}]}
    with pytest.raises(gw.PackError):
        gw.get_week(curriculum, 2)


def test_render_replaces_all_placeholders():
    template = "Week {{WEEK_NUMBER}}: {{WEEK_TITLE}}"
    out = gw.render(template, {"WEEK_NUMBER": 1, "WEEK_TITLE": "Orientation"})
    assert out == "Week 1: Orientation"
    assert "{{" not in out


def test_write_file_creates_when_absent(tmp_path):
    target = tmp_path / "note.md"
    status = gw.write_file(target, "hello", force=False)
    assert status == "created"
    assert target.read_text(encoding="utf-8") == "hello"


def test_write_file_skips_existing_without_force(tmp_path):
    target = tmp_path / "note.md"
    target.write_text("original", encoding="utf-8")
    status = gw.write_file(target, "new content", force=False)
    assert status == "skipped"
    assert target.read_text(encoding="utf-8") == "original"


def test_write_file_backs_up_before_overwrite_with_force(tmp_path):
    target = tmp_path / "note.md"
    target.write_text("original", encoding="utf-8")
    status = gw.write_file(target, "new content", force=True)
    assert status == "overwritten"
    assert target.read_text(encoding="utf-8") == "new content"
    backups = list(tmp_path.glob("note.md.bak.*"))
    assert len(backups) == 1
    assert backups[0].read_text(encoding="utf-8") == "original"


def _fake_week(number=5):
    return {
        "week": number, "phase": 1, "phase_name": "Test phase", "title": "Test week",
        "is_review_week": False, "is_phase_gate": False, "playlist_label": None,
        "prerequisites": "Week 4 deliverable", "hours": {"minimum_viable": 6, "standard": 10, "stretch": 15},
        "outcomes": ["Outcome one", "Outcome two", "Outcome three"],
        "theory_hint": "A short theory hint.",
        "resources": [{"title": "Docs", "label": "supplementary", "url": "https://example.com",
                        "note": "note", "verification_status": "verified", "access_date": "2026-08-12"}],
        "labs": [
            {"title": "Lab A", "kind": "concept", "objective": "Do A", "dataset": "none",
             "prerequisites": "-", "time_estimate_hours": 2, "from_scratch": False,
             "success_criteria": "A works", "reproducible_seed": True, "leakage_check": "n/a"},
            {"title": "Lab B", "kind": "applied", "objective": "Do B", "dataset": "none",
             "prerequisites": "-", "time_estimate_hours": 3, "from_scratch": False,
             "success_criteria": "B works", "reproducible_seed": True, "leakage_check": "n/a"},
        ],
        "retrieval_questions": ["Q1?", "Q2?", "Q3?", "Q4?", "Q5?"],
        "failure_modes": ["Mode one", "Mode two"],
        "deliverable": "A test deliverable.",
        "definition_of_done": ["Thing one is true", "Thing two is true"],
        "stretch_task": {"label": "STRETCH (optional, never blocks advancing)", "task": "Do more."},
        "reflection_prompts": ["Prompt one?", "Prompt two?"],
        "adaptation_options": {"advance": "advance text", "repeat": "repeat text", "reduce-scope": "reduce text"},
    }


def test_generate_week_creates_all_expected_files(tmp_path, monkeypatch):
    fake_curriculum = {"weeks": [_fake_week(5)]}
    week_dir = tmp_path / "weeks"
    monkeypatch.setattr(gw, "WEEKS_DIR", week_dir)
    monkeypatch.setattr(gw, "ROOT", tmp_path)

    result = gw.generate_week(fake_curriculum, 5, force=False)

    out_dir = week_dir / "week-05"
    for name in ["README.md", "theory-notes.md", "quiz.md", "reflection.md", "lab-01.ipynb", "lab-02.py"]:
        assert (out_dir / name).exists(), name
        assert result["files"][name] == "created"

    readme = (out_dir / "README.md").read_text(encoding="utf-8")
    assert "{{" not in readme
    assert "Test week" in readme

    notebook = json.loads((out_dir / "lab-01.ipynb").read_text(encoding="utf-8"))
    assert notebook["cells"]
    assert notebook["nbformat"] == 4


def test_generate_week_is_idempotent(tmp_path, monkeypatch):
    fake_curriculum = {"weeks": [_fake_week(6)]}
    week_dir = tmp_path / "weeks"
    monkeypatch.setattr(gw, "WEEKS_DIR", week_dir)
    monkeypatch.setattr(gw, "ROOT", tmp_path)

    gw.generate_week(fake_curriculum, 6, force=False)
    out_dir = week_dir / "week-06"
    (out_dir / "reflection.md").write_text("learner's own notes", encoding="utf-8")

    result = gw.generate_week(fake_curriculum, 6, force=False)
    assert result["files"]["reflection.md"] == "skipped"
    assert (out_dir / "reflection.md").read_text(encoding="utf-8") == "learner's own notes"


def test_generate_week_force_backs_up_learner_notes(tmp_path, monkeypatch):
    fake_curriculum = {"weeks": [_fake_week(7)]}
    week_dir = tmp_path / "weeks"
    monkeypatch.setattr(gw, "WEEKS_DIR", week_dir)
    monkeypatch.setattr(gw, "ROOT", tmp_path)

    gw.generate_week(fake_curriculum, 7, force=False)
    out_dir = week_dir / "week-07"
    (out_dir / "reflection.md").write_text("learner's own notes", encoding="utf-8")

    result = gw.generate_week(fake_curriculum, 7, force=True)
    assert result["files"]["reflection.md"] == "overwritten"
    backups = list(out_dir.glob("reflection.md.bak.*"))
    assert len(backups) == 1
    assert backups[0].read_text(encoding="utf-8") == "learner's own notes"


# ---------------------------------------------------------------------------
# update_progress.py
# ---------------------------------------------------------------------------

def test_validate_week_rejects_out_of_range():
    with pytest.raises(up.PackError):
        up.validate_week(0)
    with pytest.raises(up.PackError):
        up.validate_week(49)
    up.validate_week(1)
    up.validate_week(48)


def test_validate_status_rejects_unknown():
    with pytest.raises(up.PackError):
        up.validate_status("done")
    up.validate_status("completed")


def test_validate_confidence_range():
    with pytest.raises(up.PackError):
        up.validate_confidence(0)
    with pytest.raises(up.PackError):
        up.validate_confidence(6)
    up.validate_confidence(3)
    up.validate_confidence(None)


def test_validate_hours_rejects_negative():
    with pytest.raises(up.PackError):
        up.validate_hours(-1)
    up.validate_hours(0)
    up.validate_hours(2.5)


def test_atomic_write_yaml_roundtrip(tmp_path):
    path = tmp_path / "ledger.yaml"
    up.atomic_write_yaml(path, {"weeks": {1: {"status": "completed"}}})
    assert path.exists()
    loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert loaded["weeks"][1]["status"] == "completed"
    # no leftover temp files
    assert not list(tmp_path.glob(".ledger-*"))


def test_apply_update_completed_sets_completion_date_and_flags():
    import argparse
    record = up.blank_record(1)
    args = argparse.Namespace(
        status="completed", phase=None, hours=1.5, confidence=4, quiz_score=None,
        theory_done=False, lab_done=False, teachback_done=False, project_done=False,
        blocker=None, evidence=None, note=None, adaptation=None, reason=None,
    )
    updated = up.apply_update(record, args)
    assert updated["status"] == "completed"
    assert updated["actual_hours"] == 1.5
    assert updated["confidence"] == 4
    assert updated["completion_date"] is not None
    assert updated["theory_done"] and updated["lab_done"] and updated["quiz_done"]


def test_apply_update_accumulates_hours_across_calls():
    import argparse
    record = up.blank_record(1)
    args1 = argparse.Namespace(
        status="in-progress", phase=None, hours=1.0, confidence=None, quiz_score=None,
        theory_done=False, lab_done=False, teachback_done=False, project_done=False,
        blocker=None, evidence=None, note=None, adaptation=None, reason=None,
    )
    once = up.apply_update(record, args1)
    twice = up.apply_update(once, args1)
    assert twice["actual_hours"] == 2.0


# ---------------------------------------------------------------------------
# build_dashboard.py
# ---------------------------------------------------------------------------

def test_current_streak_counts_from_week_1_with_no_gap():
    ledger_weeks = {1: {"status": "completed"}, 2: {"status": "completed"}, 4: {"status": "completed"}}
    assert bd.current_streak(ledger_weeks, total_weeks=5) == 2  # week 3 missing breaks the streak


def test_current_streak_zero_if_week_1_not_done():
    ledger_weeks = {2: {"status": "completed"}}
    assert bd.current_streak(ledger_weeks, total_weeks=5) == 0


def test_adaptation_suggestion_repeats_on_low_confidence():
    ledger_weeks = {3: {"status": "completed", "confidence": 2, "actual_hours": 8, "planned_hours": 10}}
    msg = bd.adaptation_suggestion(ledger_weeks)
    assert "repeat" in msg


def test_adaptation_suggestion_advances_on_good_signals():
    ledger_weeks = {3: {"status": "completed", "confidence": 4, "actual_hours": 9, "planned_hours": 10}}
    msg = bd.adaptation_suggestion(ledger_weeks)
    assert "advance" in msg


def test_adaptation_suggestion_empty_ledger():
    msg = bd.adaptation_suggestion({})
    assert "No data yet" in msg


# ---------------------------------------------------------------------------
# validate_pack.py
# ---------------------------------------------------------------------------

def test_validate_pack_flags_missing_field():
    curriculum = {"weeks": [{k: v for k, v in _fake_week(1).items() if k != "theory_hint"}]}
    issues = []
    vp.check_schema_and_duplicates(curriculum, issues)
    assert any("theory_hint" in i.message for i in issues)


def test_validate_pack_flags_duplicate_week_numbers():
    curriculum = {"weeks": [_fake_week(1), _fake_week(1)]}
    issues = []
    vp.check_schema_and_duplicates(curriculum, issues)
    assert any(i.category == "duplicate-week" for i in issues)


def test_validate_pack_flags_invalid_verification_status():
    week = _fake_week(1)
    week["resources"][0]["verification_status"] = "trust-me"
    curriculum = {"weeks": [week]}
    issues = []
    vp.check_schema_and_duplicates(curriculum, issues)
    assert any(i.category == "invalid-value" for i in issues)


def test_validate_pack_no_issues_on_well_formed_single_week():
    week = _fake_week(1)
    week["outcomes"] = ["a", "b", "c"]
    curriculum = {"weeks": [week]}
    issues = []
    vp.check_schema_and_duplicates(curriculum, issues)
    # only expected issue: missing weeks 2-48, not a schema/field/duplicate problem
    assert not any(i.category in ("missing-field", "duplicate-week", "invalid-value") for i in issues)


def test_validate_pack_broken_link_detection(tmp_path, monkeypatch):
    monkeypatch.setattr(vp, "ROOT", tmp_path)
    (tmp_path / "a.md").write_text("[see](does-not-exist.md)", encoding="utf-8")
    issues = []
    vp.check_internal_links(issues)
    assert any(i.category == "broken-link" for i in issues)


def test_validate_pack_ignores_external_and_template_links(tmp_path, monkeypatch):
    monkeypatch.setattr(vp, "ROOT", tmp_path)
    (tmp_path / "a.md").write_text(
        "[ext](https://example.com) [anchor](#section) [tmpl]({{URL}})", encoding="utf-8"
    )
    issues = []
    vp.check_internal_links(issues)
    assert issues == []


def test_full_pack_validates_clean():
    """Integration check against the real repo's curriculum.yaml and docs."""
    exit_code = vp.main([])
    assert exit_code == 0
