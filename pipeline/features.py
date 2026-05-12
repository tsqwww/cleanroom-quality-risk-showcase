from __future__ import annotations

from .schema import NormalizedRow


def relative_deviation(row: NormalizedRow) -> float:
    if row.planned_value is None or row.observed_value is None or row.planned_value <= 0:
        return 1.0
    return abs(row.observed_value - row.planned_value) / row.planned_value


def deviation(row: NormalizedRow) -> float:
    if row.planned_value is None or row.observed_value is None:
        return 0.0
    return row.observed_value - row.planned_value


def segment_pressure(rows: list[NormalizedRow]) -> dict[str, float]:
    grouped: dict[str, list[float]] = {}
    for row in rows:
        grouped.setdefault(row.segment, []).append(relative_deviation(row))

    return {
        segment: min(1.0, sum(values) / max(len(values), 1))
        for segment, values in grouped.items()
    }

