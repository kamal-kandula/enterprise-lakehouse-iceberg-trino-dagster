import pytest

from enterprise_lakehouse_iceberg_trino_dagster import core


def test_manifest_groups_rows_and_counts_duplicate_keys():
    rows = [
        {"record_id": "r1", "event_date": "2026-01-01"},
        {"record_id": "r1", "event_date": "2026-01-01"},
        {"record_id": "r2", "event_date": "2026-01-02"},
    ]
    result = core.analyze(rows)
    assert result["total_valid_rows"] == 3
    assert result["partition_manifest"][0]["unique_key_count"] == 1
    assert result["partition_manifest"][0]["duplicate_keys"] == ["r1"]


def test_manifest_is_sorted_by_partition():
    rows = [
        {"record_id": "b", "event_date": "2026-02-01"},
        {"record_id": "a", "event_date": "2026-01-01"},
    ]
    assert [item["partition"] for item in core.analyze(rows)["partition_manifest"]] == [
        "2026-01-01", "2026-02-01"
    ]


def test_invalid_record_id_and_date_are_rejected():
    assert core.validate_records([{"record_id": "", "event_date": "yesterday"}])


def test_non_object_row_is_rejected():
    assert core.validate_records([None]) == ["record[0] must be an object"]


def test_empty_input():
    assert core.analyze([])["partition_manifest"] == []


@pytest.mark.parametrize("event_date", ["20260101", "2026-02-30", "2026-1-01"])
def test_partition_date_must_be_valid_iso_calendar_date(event_date):
    assert any(
        "valid YYYY-MM-DD" in error
        for error in core.validate_records([{"record_id": "r1", "event_date": event_date}])
    )
