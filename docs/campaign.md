# Simulation campaign checklist

Before launching a sweep, take one representative case all the way from input generation to the figure you intend to publish. This catches missing variables, unsuitable output intervals and unit mistakes while a rerun is still cheap.

## 1. Define a result you can check

For a transient heat calculation, record the peak temperature, its location and the time it occurred. A peak on a coarse output grid can be lower than the real peak even if the solver takes small steps.

- Start with a case that has a known solution or a conservation balance. Include source terms and boundary fluxes.
- [Verify numerical accuracy](verification.md). Vary mesh spacing, timestep and output interval **separately**. Compare the quantity you plan to report and record how much it changes.
- For a stochastic solver, retain the seeds and repeat enough cases to distinguish sampling variation from a regression.

## 2. Make each attempt traceable

Give each physical case a stable ID and every retry a separate directory. Keep a small [JSON manifest](data.md) beside each result. For example,

```json
{
  "case": "heat-042",
  "attempt": 2,
  "mesh_spacing_m": 0.002,
  "timestep_s": 0.0001,
  "output_interval_s": 0.01,
  "mpi_ranks": 16,
  "threads_per_rank": 2,
  "restart_from": "heat-042/attempt-1/checkpoint-0800"
}
```

Also capture the exact input deck, mesh checksum, solver revision, local patches, compiler flags, [loaded modules](packages.md) and scheduler job ID. Use the manifest to join results to cases even when jobs finish out of order.

## 3. Budget the sweep

A run that writes 200 snapshots of 250 MB each produces 50 GB. Across 100 cases that becomes **5 TB** before checkpoints and retries. Check both the byte quota and file count limit.

- Compare two rank counts on the same mesh. If doubling the cores cuts wall time by only 20%, the run costs 60% more core-hours.
- [Time computation and output separately](profiling.md). If writing dominates, investigate [storage layout](data.md) before requesting more cores.
- Restart a short job from a checkpoint. Compare it with an uninterrupted run at the same physical time and check for duplicate samples at the join.

## 4. Decide which runs count

| Symptom | First check |
| --- | --- |
| Job exited successfully but a curve stops early | Compare the last recorded time with the requested end time. Check for missing ranks and non-finite values. |
| A peak shifted after a restart | Inspect duplicate times, unit conversions and output cadence before changing tolerances. |
| A field looks different across cases | Fix the colour range, slice plane and physical time in the [viewer](visualisation.md). |
| A case is missing from a summary | Join the expected case list to the observed runs. Report failed and incomplete attempts alongside completed ones. |

[Archive the input](archiving.md), manifest, comparison script and essential results before scratch storage expires. Regenerate one figure from that archive in a fresh directory.

Review [cluster etiquette](etiquette.md) before submitting the array and record the [execution environment](reproducibility.md) alongside the inputs.
