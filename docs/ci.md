# CI best practices

Continuous integration (CI) should tell a reviewer whether a change builds, whether the science still holds for a known case and how to reproduce a failure. Start with one small simulation that runs on a Linux CPU in a few seconds.

## Choose when to run each check

| Trigger | Checks | Decision |
| --- | --- | --- |
| Pull or merge request | Build from a clean checkout, lint, check types, run unit tests and a small reference case | Require these checks before merging. |
| Scheduled run | Exercise larger meshes, additional compilers, MPI layouts and checkpoint restarts | Investigate drift against the last successful revision. Record the first failing commit when known. |
| Release candidate | Install the built package in a fresh environment and follow the documented quick start | Publish the exact artifact that passed. |

Move a scheduled check into the merge requirements if it repeatedly catches expensive mistakes and you can reduce it to a small reproducer.

## Make the local command match CI

For a Python project that keeps Ruff, ty and pytest in its default development dependencies, commit `uv.lock` and save the following as `ci/check.sh`. Run `bash ci/check.sh` from the repository root both locally and on the runner.

```bash
set -euo pipefail
uv sync --locked
uv run --no-sync ruff check .
uv run --no-sync ruff format --check .
uv run --no-sync ty check
uv run --no-sync pytest -q --junitxml=results.xml
```

[Locked installation](https://docs.astral.sh/uv/concepts/projects/sync/) catches dependency changes that are missing from the lockfile. Use a clean runner and cache dependency downloads. Keep old solver outputs out of the cache so a stale result cannot satisfy a check.

In [GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), run the script in a checkout with uv installed and retain the XML file when pytest fails. In [GitLab CI](https://docs.gitlab.com/ci/testing/unit_test_reports/), declare `results.xml` as a JUnit report. Let the script's exit status determine whether the job passes.

## Check a physical result

A heat solver can exit successfully after writing only its initial condition. For the [diffusion example](verification.md), check the following in order.

1. **Completion.** Confirm the final time is 0.05 within the chosen time tolerance. Reject missing samples and non-finite temperatures.
2. **Accuracy.** Compare the computed field with the exact solution at the recorded time. Report the largest absolute error, its location and the allowed error for that mesh.
3. **Convergence.** In a scheduled run, halve the mesh spacing twice and check the observed order. Keep the temporal error small enough to isolate the spatial scheme.

When a reference value changes, include the old and new values, units and a physical or numerical explanation in the review. Derive tolerances from a refinement study or expected rounding error. Avoid automatically regenerating references after a failure.

## Keep cluster jobs bounded

- Run a small serial case first. Reserve [cluster allocations](etiquette.md) for checks that need MPI, GPUs or site libraries.
- Submit from a trusted workflow with an explicit wall time and concurrency limit. Keep cluster credentials away from unreviewed contributions.
- Record the scheduler job ID and wait for the final job state. A successful submission only means the scheduler accepted the request. Cancel the associated job if the pipeline is cancelled.
- Compare [performance](profiling.md) on equivalent hardware across repeated runs. Measure solver time separately from queue time.

## Leave enough evidence to debug

Keep the failing case, command, commit, [environment](reproducibility.md), exit status and a small difference plot. Upload reports even when the numerical check fails. For large fields, retain a diagnostic slice and link to the [archived run](archiving.md) instead of uploading every timestep.
