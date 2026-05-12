from pipeline.quality import evaluate_quality
from pipeline.schema import normalize_row


def _row(**overrides):
    raw = {
        "batch": "b1",
        "item": "i1",
        "segment": "alpha",
        "planned_value": "100",
        "observed_value": "108",
    }
    raw.update(overrides)
    return normalize_row(raw, 1)


def test_passes_clean_row():
    result = evaluate_quality(_row())
    assert result.quality_flag == "pass"
    assert result.issue_type == "none"


def test_flags_missing_required_text():
    result = evaluate_quality(_row(item=""))
    assert result.quality_flag == "fail"
    assert result.issue_type == "missing_required"


def test_flags_large_deviation_for_review():
    result = evaluate_quality(_row(observed_value="160"))
    assert result.quality_flag == "review"
    assert result.issue_type == "large_deviation"

