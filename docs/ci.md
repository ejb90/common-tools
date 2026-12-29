# CI best practices

Continuous integration (CI) checks builds, scientific results and failure reproducibility. Use a small simulation that runs on a Linux CPU in seconds for routine checks.

## Choose when to run each check

| Trigger | Checks | Decision |
| --- | --- | --- |
| Pull or merge request | Build from a clean checkout, lint, check types, run unit tests and a small reference case | Require these checks before merging. |
| Scheduled run | Exercise larger meshes, additional compilers, MPI layouts and checkpoint restarts | Investigate drift against the last successful revision. Record the first failing commit when known. |
| Release candidate | Install the built package in a fresh environment and follow the documented quick start | Publish the exact artifact that passed. |

Make a scheduled check a merge requirement when it catches costly errors and can be reduced to a small case.

??? example "CI check script"

    For a Python project with Ruff, ty and pytest in its development dependencies, commit `uv.lock`. Save as `ci/check.sh` and run from the repository root locally and in CI.

    ```bash
    set -euo pipefail
    uv sync --locked
    uv run --no-sync ruff check .
    uv run --no-sync ruff format --check .
    uv run --no-sync ty check
    uv run --no-sync pytest -q --junitxml=results.xml
    ```

[Locked installation](https://docs.astral.sh/uv/concepts/projects/sync/) detects dependency changes missing from the lockfile. Use a clean runner and cache dependency downloads, not solver outputs.

In [GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), run the script with uv installed and retain the XML report on failure. In [GitLab CI](https://docs.gitlab.com/ci/testing/unit_test_reports/), declare `results.xml` as a JUnit report. Use the script's exit status as the job result.

## Check a physical result

A heat solver may exit successfully after writing only its initial condition. For the [diffusion example](verification.md), check:

1. **Completion.** Confirm the final time is 0.05 within the chosen time tolerance. Reject missing samples and non-finite temperatures.
2. **Accuracy.** Compare the computed field with the exact solution at the recorded time. Report the largest absolute error, its location and the allowed error for that mesh.
3. **Convergence.** In a scheduled run, halve the mesh spacing twice and check the observed order. Keep the temporal error small enough to isolate the spatial scheme.

For changed reference values, report old and new values, units and the physical or numerical reason. Derive tolerances from refinement results or rounding error. Do not regenerate references automatically after failures.

## Keep cluster jobs bounded

- Run a small serial case first. Reserve [cluster allocations](etiquette.md) for checks that need MPI, GPUs or site libraries.
- Submit from a trusted workflow with an explicit wall time and concurrency limit. Keep cluster credentials away from unreviewed contributions.
- Record the scheduler job ID and wait for the final job state. A successful submission only means the scheduler accepted the request. Cancel the associated job if the pipeline is cancelled.
- Compare [performance](profiling.md) on equivalent hardware across repeated runs. Measure solver time separately from queue time.

## Leave enough evidence to debug

Retain the failing case, command, commit, [environment](reproducibility.md), exit status and a difference plot. Upload reports on failure. For large fields, retain a diagnostic slice and link to the [archived run](archiving.md) instead of uploading every timestep.
