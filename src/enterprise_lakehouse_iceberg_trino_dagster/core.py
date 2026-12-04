from __future__ import annotations
from collections import defaultdict
from typing import Any

def validate_records(records: list[dict[str,Any]]) -> list[str]:
    if not isinstance(records,list): return ["records must be a list"]
    return [f"record[{i}] must be an object" for i,r in enumerate(records) if not isinstance(r,dict)]
def analyze(records: list[dict[str,Any]]) -> dict[str,Any]:
    partitions=defaultdict(list); rejected=[]
    for r in records:
        if not isinstance(r,dict) or not r.get("event_date") or not r.get("record_id"):
            rejected.append(r); continue
        partitions[str(r["event_date"])].append(r)
    manifests=[]
    for day, rows in sorted(partitions.items()):
        ids=[str(r["record_id"]) for r in rows]
        manifests.append({"partition":day,"row_count":len(rows),"unique_key_count":len(set(ids)),"duplicate_keys":sorted(k for k in set(ids) if ids.count(k)>1)})
    return {"partition_manifest":manifests,"rejected_count":len(rejected),"total_valid_rows":sum(x["row_count"] for x in manifests)}

