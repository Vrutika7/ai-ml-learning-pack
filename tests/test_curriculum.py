"""Schema and content-integrity tests for curriculum.yaml."""
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
CURRICULUM_PATH = ROOT / "curriculum.yaml"

REQUIRED_FIELDS = [
    "week", "phase", "phase_name", "title", "is_review_week", "is_phase_gate",
    "playlist_label", "prerequisites", "hours", "outcomes", "theory_hint",
    "resources", "labs", "retrieval_questions", "failure_modes", "deliverable",
    "definition_of_done", "stretch_task", "reflection_prompts", "adaptation_options",
]


@pytest.fixture(scope="module")
def curriculum():
    with CURRICULUM_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def test_curriculum_file_exists():
    assert CURRICULUM_PATH.exists()


def test_exactly_48_weeks(curriculum):
    assert len(curriculum["weeks"]) == 48


def test_week_numbers_unique_and_sequential(curriculum):
    numbers = sorted(w["week"] for w in curriculum["weeks"])
    assert numbers == list(range(1, 49))


def test_every_week_has_required_fields(curriculum):
    for w in curriculum["weeks"]:
        for field in REQUIRED_FIELDS:
            assert field in w, f"week {w.get('week')} missing field '{field}'"


def test_every_week_has_3_to_6_outcomes(curriculum):
    for w in curriculum["weeks"]:
        assert 3 <= len(w["outcomes"]) <= 6, f"week {w['week']} has {len(w['outcomes'])} outcomes"


def test_every_week_has_at_least_2_labs(curriculum):
    for w in curriculum["weeks"]:
        assert len(w["labs"]) >= 2, f"week {w['week']} has {len(w['labs'])} labs"


def test_every_week_has_exactly_5_retrieval_questions(curriculum):
    for w in curriculum["weeks"]:
        assert len(w["retrieval_questions"]) == 5, f"week {w['week']}"


def test_every_week_has_deliverable_and_dod(curriculum):
    for w in curriculum["weeks"]:
        assert w["deliverable"], f"week {w['week']} missing deliverable"
        assert len(w["definition_of_done"]) >= 1, f"week {w['week']} missing definition_of_done"


def test_every_week_has_stretch_task_labeled_optional(curriculum):
    for w in curriculum["weeks"]:
        assert "task" in w["stretch_task"]
        assert "optional" in w["stretch_task"]["label"].lower()


def test_resource_verification_status_values(curriculum):
    allowed = {"verified", "needs-manual-check"}
    for w in curriculum["weeks"]:
        for r in w["resources"]:
            assert r["verification_status"] in allowed, (
                f"week {w['week']} resource {r['title']!r} has invalid "
                f"verification_status {r['verification_status']!r}"
            )


def test_resource_label_values(curriculum):
    allowed = {"primary", "official-companion", "supplementary"}
    for w in curriculum["weeks"]:
        for r in w["resources"]:
            assert r["label"] in allowed


def test_playlist_label_values(curriculum):
    allowed = {"krish-naik-core", "supplementary-extension", None}
    for w in curriculum["weeks"]:
        assert w["playlist_label"] in allowed


def test_only_phase_3_weeks_have_playlist_labels(curriculum):
    # Week 24 is Phase 3's capstone/integration gate, not a new topic, so it
    # legitimately carries no playlist_label even though it's in Phase 3.
    for w in curriculum["weeks"]:
        if w["phase"] == 3 and w["week"] != 24:
            assert w["playlist_label"] is not None, f"week {w['week']} is Phase 3 but has no playlist_label"
        elif w["phase"] != 3:
            assert w["playlist_label"] is None, f"week {w['week']} is not Phase 3 but has a playlist_label"


def test_review_weeks_are_every_4th_week(curriculum):
    review_weeks = {w["week"] for w in curriculum["weeks"] if w["is_review_week"]}
    assert review_weeks == set(range(4, 49, 4))


def test_phase_gate_weeks_present(curriculum):
    gate_weeks = {w["week"] for w in curriculum["weeks"] if w["is_phase_gate"]}
    # every phase must end its range on a gate week
    for info in curriculum["meta"]["phases"].values():
        _, hi = info["weeks"]
        assert hi in gate_weeks, f"phase ending week {hi} has no gate"


def test_dependency_safe_order_phases_are_contiguous_and_increasing(curriculum):
    phases = curriculum["meta"]["phases"]
    ranges = sorted((info["weeks"][0], info["weeks"][1]) for info in phases.values())
    expected_start = 1
    for lo, hi in ranges:
        assert lo == expected_start, "phases must be contiguous with no gaps or overlaps"
        assert lo <= hi
        expected_start = hi + 1
    assert expected_start == 49  # last phase ends at week 48


def test_week_1_has_no_prerequisite_and_others_do(curriculum):
    by_number = {w["week"]: w for w in curriculum["weeks"]}
    assert "None" in by_number[1]["prerequisites"] or by_number[1]["prerequisites"].lower().startswith("none")
    for n in range(2, 49):
        assert by_number[n]["prerequisites"], f"week {n} missing prerequisites"


def test_meta_status_values_match_progress_module():
    import tools.update_progress as up
    with CURRICULUM_PATH.open(encoding="utf-8") as f:
        curriculum = yaml.safe_load(f)
    assert set(curriculum["meta"]["status_values"]) == set(up.STATUSES)
