"""Partition manifest generation and duplicate-key accounting."""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import date
from typing import Any


def validate_records(records: Any) -> list[str]:
    if not isinstance(records, list):
        return ["records must be a list"]
    errors: list[str] = []
    for index, row in enumerate(records):
        if not isinstance(row, dict):
            errors.append(f"record[{index}] must be an object")
            continue
        if not isinstance(row.get("record_id"), str) or not row["record_id"].strip():
            errors.append(f"record[{index}].record_id must be non-empty text")
        try:
            date.fromisoformat(str(row.get("event_date", "")))
        except ValueError:
            errors.append(f"record[{index}].event_date must be YYYY-MM-DD")
    return errors


def analyze(records: list[dict[str, Any]]) -> dict[str, Any]:
    errors = validate_records(records)
    if errors:
        raise ValueError("; ".join(errors))

    partitions: dict[str, list[str]] = defaultdict(list)
    for row in records:
        partitions[row["event_date"]].append(row["record_id"])

    manifests = []
    for day, record_ids in sorted(partitions.items()):
        counts = Counter(record_ids)
        manifests.append({
            "partition": day,
            "row_count": len(record_ids),
            "unique_key_count": len(counts),
            "duplicate_keys": sorted(record_id for record_id, count in counts.items() if count > 1),
        })
    return {
        "partition_manifest": manifests,
        "rejected_count": 0,
        "total_valid_rows": len(records),
    }
