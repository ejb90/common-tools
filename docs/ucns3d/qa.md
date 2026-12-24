# common-qa interface and export

The analysis task writes a `qa/` bundle containing `metadata.json`,
`metrics.parquet`, summary, schema, provenance and an HTML report. Metadata
identifies the execution by UID, physical model, solver version, mode and
date, alongside scalar metrics. Synthetic and real results carry distinct
mode labels.

## Collect a suite

```sh
uv run --locked python scripts/collect_qa.py runs/yaml-smoke qa-store/synthetic
```

The collector uses common-workflows `diagnose` to check terminal task states
and `LocalResultStore` to verify and materialize published results. It reopens
each common-analysis run, rejects duplicate models or UIDs and mixed modes,
then calls common-qa's `ingest_runs` with settings from
`config/qa-ingest.toml`. One writer creates the DuckDB database in a staging
directory. The finished directory is published only after the row count
matches the expected case count.

| File | Purpose |
| --- | --- |
| `runs.duckdb` | Searchable run metadata and scalar metrics |
| `artifacts/case-N/analysis/` | Reopenable time series |
| `artifacts/case-N/qa/` | Metadata, Parquet, report and provenance |
| `catalogue.json` | Workflow addresses, attempts and result mapping |
| `checksums.json` | Integrity checks for the collected files |

Artifact paths are relative to the QA store. Open the database from that
directory using `qa-settings.toml` as described in the example README.
Compare matching physical models across explicitly identified solver versions
when a real baseline is available.

## Export the workflow

```sh
uv run --locked python scripts/export_suite.py exports/synthetic --run runs/yaml-smoke
uv run --locked python scripts/export_suite.py exports/synthetic --verify-only
```

The export includes the specifications, configuration, helper sources,
dependency lock, step archives, terminal workflow snapshot and QA store.
Verification checks checksums and reopens the stored analyses. The export can
be inspected after relocation. Resuming a relocated run is outside the
example's guarantees.
