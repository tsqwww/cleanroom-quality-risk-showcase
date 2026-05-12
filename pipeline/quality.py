from __future__ import annotations

from dataclasses import dataclass

from .schema import NormalizedRow


REVIEW_RELATIVE_DEVIATION = 0.42


@dataclass(frozen=True)
class QualityResult:
    quality_flag: str
    issue_type: str


def evaluate_quality(row: NormalizedRow) -> QualityResult:
    if not row.batch or not row.item:
        return QualityResult("fail", "missing_required")

    if row.parse_issue:
        return QualityResult("fail", row.parse_issue)

    assert row.planned_value is not None
    assert row.observed_value is not None

    if row.planned_value <= 0 or row.observed_value < 0:
        return QualityResult("fail", "invalid_range")

    relative_deviation = abs(row.observed_value - row.planned_value) / row.planned_value
    if relative_deviation >= REVIEW_RELATIVE_DEVIATION:
        return QualityResult("review", "large_deviation")

    return QualityResult("pass", "none")

