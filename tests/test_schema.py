from pipeline.schema import INPUT_FIELDS, missing_columns, normalize_row


def test_required_input_fields_are_neutral():
    assert INPUT_FIELDS == ["batch", "item", "segment", "planned_value", "observed_value"]


def test_missing_columns_are_reported():
    assert missing_columns(["batch", "item"]) == ["segment", "planned_value", "observed_value"]


def test_normalize_row_parses_numbers_and_trims_text():
    row = normalize_row(
        {
            "batch": " b1 ",
            "item": " i1 ",
            "segment": " s1 ",
            "planned_value": "10.5",
            "observed_value": "12",
        },
        1,
    )

    assert row.batch == "b1"
    assert row.item == "i1"
    assert row.segment == "s1"
    assert row.planned_value == 10.5
    assert row.observed_value == 12.0
    assert row.parse_issue is None

