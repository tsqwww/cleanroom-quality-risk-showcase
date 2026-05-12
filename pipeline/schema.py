from __future__ import annotations

from dataclasses import dataclass


INPUT_FIELDS = ["batch", "item", "segment", "planned_value", "observed_value"]
OUTPUT_FIELDS = [
    "batch",
    "item",
    "segment",
    "planned_value",
    "observed_value",
    "deviation",
    "risk_score",
    "quality_flag",
    "issue_type",
]


@dataclass(frozen=True)
class NormalizedRow:
    batch: str
    item: str
    segment: str
    planned_value: float | None
    observed_value: float | None
    source_index: int
    parse_issue: str | None = None


def missing_columns(fieldnames: list[str] | None) -> list[str]:
    present = {field.strip() for field in fieldnames or []}
    return [field for field in INPUT_FIELDS if field not in present]


def _clean_text(value: object) -> str:
    return str(value or "").strip()


def _parse_number(value: object) -> tuple[float | None, bool]:
    text = _clean_text(value)
    if not text:
        return None, False
    try:
        return float(text), True
    except ValueError:
        return None, False


def normalize_row(raw: dict[str, object], source_index: int) -> NormalizedRow:
    planned_value, planned_ok = _parse_number(raw.get("planned_value"))
    observed_value, observed_ok = _parse_number(raw.get("observed_value"))

    parse_issue = None
    if not planned_ok or not observed_ok:
        parse_issue = "invalid_number"

    return NormalizedRow(
        batch=_clean_text(raw.get("batch")),
        item=_clean_text(raw.get("item")),
        segment=_clean_text(raw.get("segment")) or "general",
        planned_value=planned_value,
        observed_value=observed_value,
        source_index=source_index,
        parse_issue=parse_issue,
    )

