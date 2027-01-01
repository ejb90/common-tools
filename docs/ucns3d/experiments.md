# Experiment case tracking

The UCNS3D example publishes a verified `analysis` artifact for each successful case. The [common-experiments](../experiments.md) project can associate those results with expected cases and retain analysis revisions. It records failed or skipped tasks as cases without a published result, so a partial run remains visible.

The locked example environment and `scripts/collect_qa.py` do not use common-experiments. The existing collector still requires a complete suite and writes the common-qa DuckDB store. Install common-experiments alongside compatible common-workflows and common-analysis packages before trying this separate Python API.

## Link cases to a saved run

From the UCNS3D example directory, this sketch imports the six analysis task states from an existing run. The case IDs match the parameter-grid task addresses; inspect the resolved workflow before applying the mapping to a different suite. Fill in scalar case parameters from the resolved specification when they are needed for queries.

```python
from pathlib import Path

import common_analysis as ca
from common_experiments import (
    ExperimentCollection,
    analyse_result,
    coverage,
    import_run_status,
    open_analysis,
)
from common_workflows import LocalResultStore

cases = {f"case-{number}": {} for number in range(1, 7)}
addresses = {case: f"sbi/{case}/analyse" for case in cases}
collection = ExperimentCollection.create(Path("experiment-store"), "sbi-smoke", cases)
store = LocalResultStore(Path("results"))

states = import_run_status(collection, Path("runs/yaml-smoke"), addresses, store)
for case in cases:
    executions = collection.snapshot()["cases"][case]["executions"]
    result_ids = [
        row["source"]["result_id"]
        for row in executions
        if row["source"]["result_id"] is not None
    ]
    if len(result_ids) > 1:
        raise ValueError(f"Select one result for {case}: {result_ids}")
    if result_ids:
        key = analyse_result(
            collection, case, store, result_ids[0], "analysis", ca.open,
            "sbi-target-history", "1",
        )
        run = open_analysis(collection, case, key)
        assert "target_history" in run.histories

print(states)
print(coverage(collection, recipe="sbi-target-history"))
```

Use `ExperimentCollection.open(Path("experiment-store"))` to inspect an existing collection. `analyse_result` verifies and stages the published artifact, reopens its common-analysis Run, and saves a separately keyed copy. A changed recipe version or options produces another analysis revision. Strict coverage with `coverage(collection, recipe="sbi-target-history", strict=True)` requires exactly one matching successful revision for every expected case; the default report lists missing or ambiguous cases.

The sketch was exercised locally with the synthetic YAML six-case suite: all six analysis tasks succeeded, their stored Runs reopened, and strict coverage reported six available cases with none missing. This does not verify real UCNS3D or a cluster.

## Storage and execution limits

The importer reads saved workflow diagnostics. It persists terminal task states and verified results; active states are returned but are not retained as immutable evidence. Case-to-task mapping is explicit. The collection assumes one writer and does not replace the example's QA database, complete-suite validation or portable export.

[Next, QA collection and export](qa.md)
