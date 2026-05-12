from pipeline.quality import evaluate_quality
from pipeline.runner import analyze_rows
from pipeline.schema import normalize_row
from pipeline.scoring import score_row


def test_score_increases_with_deviation():
    low = normalize_row(
        {
            "batch": "b1",
            "item": "i1",
            "segment": "alpha",
            "planned_value": "100",
            "observed_value": "101",
        },
        1,
    )
    high = normalize_row(
        {
            "batch": "b1",
            "item": "i2",
            "segment": "alpha",
            "planned_value": "100",
            "observed_value": "150",
        },
        2,
    )

    assert score_row(high, evaluate_quality(high), 0.2) > score_row(low, evaluate_quality(low), 0.2)


def test_runner_returns_explainable_outputs():
    result = analyze_rows(
        [
            {
                "batch": "b1",
                "item": "i1",
                "segment": "alpha",
                "planned_value": "100",
                "observed_value": "120",
            }
        ]
    )

    assert result["ok"] is True
    assert result["summary"]["row_count"] == 1
    assert set(result["rows"][0]) == {
        "batch",
        "item",
        "segment",
        "planned_value",
        "observed_value",
        "deviation",
        "risk_score",
        "quality_flag",
        "issue_type",
    }

