# QA collection and export

This page describes per-case QA collection, validation checks and suite export. Keep synthetic and real results distinct in comparisons.

## Collect a suite

The collector verifies completed workflow tasks and published results, reopens analyses, rejects duplicate case identities and mixed modes, then ingests metrics into DuckDB.

The store retains source analysis and QA bundles with searchable metrics. It is published after the expected case count is confirmed.

Collect the synthetic smoke run from the example directory:

??? example "Collect the synthetic smoke run"

    ```sh
    uv run --locked python scripts/collect_qa.py runs/yaml-smoke qa-store/synthetic
    ```

Open the database from the store directory using the example README settings. Compare matching physical models across identified solver versions when a real baseline is available.

## Export the workflow

The suite export contains workflow definitions, configuration, helper sources, dependency lock, archived step outputs, workflow snapshot and QA store.

??? example "Create and verify a suite export"

    ```sh
    uv run --locked python scripts/export_suite.py exports/synthetic --run runs/yaml-smoke
    uv run --locked python scripts/export_suite.py exports/synthetic --verify-only
    ```

Verification checks checksums and reopens stored analyses. The export can be inspected after relocation; resuming a relocated run is not supported by this example.
