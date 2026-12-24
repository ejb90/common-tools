# common-workflows interface

The workflow owns task dependencies, staging, execution, output checks,
archives and result publication. The project scripts own the solver-specific
work. The example provides `workflow.yaml` and `workflow.py` with equivalent
prepare, solve and analyse tasks.

## Case selection

The active parameter space combines material and radius axes, with at most two
cases running at once. Each case executes its three tasks in order. The
commented suite alternative uses the six definitions in `models/` instead.
Enable the suite as described in the example README to select named models.
Preparation reads `CW_PARAM_MATERIAL` and `CW_PARAM_RADIUS_MM` for the grid,
or `model.yaml` under `CW_MODEL_INPUTS` for the suite.

## Task contracts

| Task | Staged inputs | Declared outputs |
| --- | --- | --- |
| prepare | Helper scripts, physics and runtime configuration | `inputs/` with mesh, solver files and provenance |
| solve | Helpers, configuration and prepare's verified `inputs/` | `raw/` with solver fields, logs and completion inventory |
| analyse | Helpers, configuration and solve's verified `raw/` | `analysis/`, `qa/`, `summary.json` and `report.html` |

For example, the solve task declares its dependency on preparation in YAML.

```yaml
- {producer: bubble/prepare, source: inputs, destination: inputs}
```

The runner resolves the producer within the same case and stages its verified
output. The task activates the submitting virtual environment before running
`python scripts/run_ucns3d.py`. That script checks the solver exit status and
snapshot coverage before writing completion evidence.

## Archives and published results

Each task uses the backup archive profile. The analysis task also publishes
the compact analysis and QA directories to the result store, with
`include_inputs: false`. Raw solver fields remain in the task archive.
A failed task or archive blocks dependent work. Inspect a run with
`common-workflows diagnose RUN_DIRECTORY` and follow the example README
for resume and Slurm instructions.

[Next, the common-analysis interface](analysis.md)
