from __future__ import annotations

from .features import relative_deviation
from .quality import QualityResult
from .schema import NormalizedRow


QUALITY_PENALTY = {
    "pass": 0.0,
    "review": 18.0,
    "fail": 35.0,
}


def score_row(row: NormalizedRow, quality: QualityResult, segment_pressure: float) -> float:
    base = min(relative_deviation(row), 1.0) * 55.0
    segment_component = min(max(segment_pressure, 0.0), 1.0) * 10.0
    quality_component = QUALITY_PENALTY[quality.quality_flag]
    return round(min(100.0, base + segment_component + quality_component), 2)

