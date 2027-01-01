# Multi-Physics Workflow Example

This example connects model preparation, UCNS3D execution, analysis, archiving and QA. It supports a parameter grid or a named model suite. Synthetic mode runs without a UCNS3D installation.

## Workflow stages

| Stage | Tool and purpose | Output |
| --- | --- | --- |
| [Prepare and solve](workflows.md) | `common-workflows` stages data between tasks and runs each case pipeline. | Solver fields, performance data and completion status. |
| [Analyse and store](analysis.md) | `common-analysis` reads UCNS3D output and stores unit-labelled time series. | Standardised analysis and QA artifacts. |
| [Track experiment cases](experiments.md) | `common-experiments` links expected cases, terminal task states and verified results to saved analyses. | Case coverage and analysis provenance. |
| [Collect and export](qa.md) | `common-qa` combines one analysis record per case. | DuckDB database and portable suite export. |

The locked UCNS3D example collects complete suites with common-qa. Experiment tracking is a separate Python integration and is not installed by the commands below.

From `examples/ucns3d-single-bubble`, with the sibling common-workflows checkout configured as described in the example README:

??? example "Run the synthetic example"

    ```sh
    uv sync --locked --python 3.12
    uv run --locked pytest -q
    uv run --locked common-workflows conduct --spec workflow.yaml --spec config/smoke.yaml --dry-run
    uv run --locked common-workflows conduct --spec workflow.yaml --spec config/smoke.yaml --directory runs/yaml-smoke --jobs 2
    uv run --locked python scripts/collect_qa.py runs/yaml-smoke qa-store/synthetic
    ```
