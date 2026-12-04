# Enterprise Lakehouse & AI Analytics Platform (Iceberg + Trino)

> Independent portfolio project · Modern Data Architecture

A partition-manifest exercise for organizing event data into date-based lakehouse partitions and checking key quality.

## What is implemented

`src/enterprise_lakehouse_iceberg_trino_dagster/core.py` contains the domain logic. The public functions are `validate_records` and `analyze`; their inputs are ordinary Python records so the logic can be tested without cloud credentials.

The core builds deterministic partition summaries and duplicate-key diagnostics. Iceberg catalog, Trino, and Dagster services need a configured runtime.

## Technology actually implemented

Python, FastAPI, and deterministic partition-manifest logic. The repository name describes the intended Iceberg/Trino/Dagster architecture, but those services and integrations are not implemented in the current code. They are not represented as completed experience.

## Run locally

Python 3.10 or newer is required. From this directory:

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python -m pytest -q
```

If you want to run the HTTP service, start it with the module shown in `pyproject.toml` and the package API file. The interactive API schema is available at `/docs` when the service is running.

## Repository layout

- `src/` — application and domain code
- `tests/` — deterministic tests using local inputs
- `data/` or `examples/` — small example inputs where included
- `docs/` — design, operations, and security notes
- `.github/workflows/` — automated checks

## Design notes

The domain logic is kept separate from cloud services and external providers. That makes the rules testable locally and leaves credentials, deployment topology, and managed-service choices in the infrastructure layer. Example records are synthetic. No production deployment, customer data, benchmark result, or cloud execution is claimed here.

## Next engineering steps

The next step is to add an Iceberg catalog-backed table definition, a Trino query integration, and a Dagster asset/job with local unit tests. Until then, describe this as a partition-manifest prototype rather than an implemented Iceberg/Trino/Dagster platform.

## License

MIT
