# common-analysis Interface

This page describes the UCNS3D VTK adaptor, its time-series fields and derived scalar metrics.


## Time series

Each row contains:

| Field | Units | Reduction |
| --- | --- | --- |
| `time` | s | Physical snapshot time |
| `p95_target` | Pa | Unweighted 95th percentile of target cell pressure |
| `mean_p_target` | Pa | XY-area-weighted mean pressure |
| `bubble_fraction_target` | 1 | XY-area-weighted bubble volume fraction |
| `target_n_cells` | 1 | Number of owned target cells |

In `scripts/analyse.py`, the Arrow table becomes a common-analysis time series with units and descriptions in field metadata.

??? example "Create the common-analysis time series"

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

`ca.Run` writes `target_history` and case metadata to `analysis/`. The script reopens the run with `ca.open("analysis")`, verifies the stored rows and derives the QA bundle from the reopened history.

## Scalar metrics

The summary includes maximum pressure percentile divided by incident pressure (`Ap95_target`), maximum target volume fraction (`Mbad_target`), and positive mean-pressure excess integrated over time and normalised by incident pressure and reference time (`Ip_target`). The integral uses the trapezoidal rule. Peak times and raw impulse in Pa s are retained. `Mbad_target` is a volume fraction, not mass.

The reader requires valid fields and a complete, increasing time window. Select restart segments explicitly. These checks establish data integrity; mesh convergence and physical validation require separate studies.

[Next, experiment case tracking](experiments.md)
