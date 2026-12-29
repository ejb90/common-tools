# Simulation campaign checklist

A simulation campaign is a set of related runs used to answer a research question or compare cases. A pilot checks the inputs, outputs, analysis and resource estimates before a large sweep.

Before scaling up, check that you can:

- Define the result you will compare and verify it against a known solution or physical balance.
- Recreate each case and distinguish retries using stable IDs and recorded inputs.
- Estimate runtime, storage and file counts, including checkpoints and retries.
- Identify complete, valid cases and explain exclusions.
- Restore archived results and regenerate a representative figure.

## Define a result you can check

Define the quantity to compare. For a transient heat calculation, this may be peak temperature, location and time. A coarse output interval can miss a peak despite small solver timesteps.

Use a case with a known solution or conservation balance, including source terms and boundary fluxes. [Verify numerical accuracy](verification.md) by varying mesh spacing, timestep and output interval separately. Record changes in the reported quantity. For stochastic solvers, retain seeds and repeat cases to distinguish sampling variation from regression.

## Make each attempt traceable

??? example "Case manifest"

    Assign each physical case a stable ID and each retry a separate directory. Save this [JSON manifest](data.md) beside each result.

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

Record the input deck, mesh checksum, solver revision, local patches, compiler flags, [loaded modules](packages.md) and scheduler job ID. The manifest links results to cases when jobs finish out of order.

## Budget the sweep

Estimate output size before the campaign. Two hundred 250 MB snapshots produce 50 GB per run, or 5 TB across 100 cases, before checkpoints and retries. Check byte and file-count quotas.

Compare rank counts on the same mesh. If twice as many cores reduce wall time by 20%, core-hour use increases by 60%. [Measure computation and output separately](profiling.md); if writing dominates, review the [storage layout](data.md) before requesting more cores.

Test restart behavior with a short job. Restart it from a checkpoint, compare against an uninterrupted run at the same physical time, and check for duplicate samples at the join.

## Decide which runs count

Define completion and validity checks before reviewing the sweep. Apply them consistently, then retain the reason for each excluded or incomplete case.

| Symptom | First check |
| --- | --- |
| Job exited successfully but a curve stops early | Compare the last recorded time with the requested end time. Check for missing ranks and non-finite values. |
| A peak shifted after a restart | Inspect duplicate times, unit conversions and output cadence before changing tolerances. |
| A field looks different across cases | Fix the colour range, slice plane and physical time in the [viewer](visualisation.md). |
| A case is missing from a summary | Join the expected case list to the observed runs. Report failed and incomplete attempts alongside completed ones. |

## Archive and reproduce a result

[Archive the input](archiving.md), manifest, comparison script and essential results before scratch storage expires. Restore the archive into a fresh directory and regenerate one figure. This checks that the retained files are enough to reproduce a result.

Before submitting the array, review [cluster etiquette](etiquette.md) and record the [execution environment](reproducibility.md) alongside the inputs.
