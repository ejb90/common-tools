# common-analysis interface

The example reads UCNS3D VTK snapshots with PyVista in `scripts/fields.py`.
It checks physical timestamps, excludes ghost cells and selects owned cells
whose centres lie inside the target. The script computes reductions before
passing the resulting table to common-analysis.

## Time series

Each row contains the following fields.

| Field | Units | Reduction |
| --- | --- | --- |
| `time` | s | Physical snapshot time |
| `p95_target` | Pa | Unweighted 95th percentile of target cell pressure |
| `mean_p_target` | Pa | XY-area-weighted mean pressure |
| `bubble_fraction_target` | 1 | XY-area-weighted bubble volume fraction |
| `target_n_cells` | 1 | Number of owned target cells |

In `scripts/analyse.py`, the Arrow table becomes a common-analysis time
series. Field metadata records units and descriptions.

```python
series = ca.TimeSeries(
    ds.dataset(table),
    "s",
    {
        name: ca.Field(unit, description, source_name=name, source_units=unit)
        for name, (unit, description) in FIELDS.items()
    },
)
```

A `ca.Run` writes `target_history` and case metadata to `analysis/`.
The script reopens the run with `ca.open("analysis")` and checks that the
stored rows match the reductions. It then derives the QA bundle from the
reopened history.

## Scalar metrics

The summary includes the maximum pressure percentile divided by incident
pressure (`Ap95_target`), maximum target volume fraction (`Mbad_target`), and
positive mean-pressure excess integrated over time and divided by incident
pressure times reference time (`Ip_target`). The integral uses the trapezoidal
rule. Peak times and raw impulse in Pa s are retained. Despite its name,
`Mbad_target` measures volume fraction, not mass.

The reader requires a complete, increasing time window and valid fields.
Restart segments must be selected explicitly. These checks establish data
integrity, while mesh convergence and physical validation require separate
studies.

[Next, QA collection and export](qa.md)
