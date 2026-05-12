from __future__ import annotations

import csv
import io
from typing import Any

from .features import deviation, segment_pressure
from .quality import evaluate_quality
from .schema import INPUT_FIELDS, missing_columns, normalize_row
from .scoring import score_row


def analyze_csv_text(csv_text: str) -> dict[str, Any]:
    reader = csv.DictReader(io.StringIO(csv_text))
    missing = missing_columns(reader.fieldnames)
    if missing:
        return {
            "ok": False,
            "errors": [f"Missing required column: {field}" for field in missing],
            "rows": [],
            "summary": _empty_summary(),
        }

    return analyze_rows(list(reader))


def analyze_rows(raw_rows: list[dict[str, object]]) -> dict[str, Any]:
    normalized = [normalize_row(raw, index + 1) for index, raw in enumerate(raw_rows)]
    pressure_by_segment = segment_pressure(normalized)

    output_rows = []
    issue_counts: dict[str, int] = {}
    flag_counts: dict[str, int] = {}

    for row in normalized:
        quality = evaluate_quality(row)
        risk_score = score_row(row, quality, pressure_by_segment.get(row.segment, 0.0))
        issue_counts[quality.issue_type] = issue_counts.get(quality.issue_type, 0) + 1
        flag_counts[quality.quality_flag] = flag_counts.get(quality.quality_flag, 0) + 1
        output_rows.append(
            {
                "batch": row.batch,
                "item": row.item,
                "segment": row.segment,
                "planned_value": row.planned_value,
                "observed_value": row.observed_value,
                "deviation": round(deviation(row), 4),
                "risk_score": risk_score,
                "quality_flag": quality.quality_flag,
                "issue_type": quality.issue_type,
            }
        )

    summary = {
        "row_count": len(output_rows),
        "average_risk_score": _average([row["risk_score"] for row in output_rows]),
        "quality_flags": flag_counts,
        "issue_types": issue_counts,
        "input_fields": INPUT_FIELDS,
    }

    return {"ok": True, "errors": [], "rows": output_rows, "summary": summary}


def _average(values: list[float]) -> float:
    if not values:
        return 0.0
    return round(sum(values) / len(values), 2)


def _empty_summary() -> dict[str, Any]:
    return {
        "row_count": 0,
        "average_risk_score": 0.0,
        "quality_flags": {},
        "issue_types": {},
        "input_fields": INPUT_FIELDS,
    }

