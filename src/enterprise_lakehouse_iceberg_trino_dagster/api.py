from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any
from . import core
app=FastAPI(title="Enterprise Lakehouse & AI Analytics Platform (Iceberg + Trino)",version="1.0.0",description="Portfolio reference API")
class AnalyzeRequest(BaseModel):
    records: list[dict[str,Any]]
@app.get("/health")
def health(): return {"status":"ok","service":"enterprise_lakehouse_iceberg_trino_dagster"}
@app.post("/analyze")
def analyze(payload: AnalyzeRequest):
    errors=core.validate_records(payload.records)
    if errors: raise HTTPException(status_code=422,detail=errors)
    try: return {"result":core.analyze(payload.records)}
    except (ValueError,KeyError,TypeError) as exc: raise HTTPException(status_code=400,detail=str(exc)) from exc
