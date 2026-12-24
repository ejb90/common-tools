# Run the UCNS3D model suite

The [UCNS3D single-bubble example](https://github.com/ejb90/common-tools/tree/main/examples/ucns3d-single-bubble)
is the shared example for running a model catalogue with common-workflows.
It contains six models spanning helium and krypton at three bubble radii.
Each case prepares inputs, runs UCNS3D and analyses the results. The same
example includes archiving, QA collection and portable exports.

## Run the example

From the example directory, install the locked environment with
`uv sync --locked --python 3.12`. Follow the
[example README](https://github.com/ejb90/common-tools/blob/main/examples/ucns3d-single-bubble/README.md)
for synthetic runs, solver configuration, collection and Slurm settings.

The active specification uses a parameter grid. To run the named model
catalogue instead, enable the commented suite block in `workflow.yaml` or
`workflow.py` as described in the README. Both use the same tasks and
physical case definitions. Preview the selected YAML specification before
launching it.

```sh
uv run --locked common-workflows conduct --spec workflow.yaml --spec config/smoke.yaml --dry-run
```

The smoke override uses synthetic fields. Real solver and cluster execution
require a site installation and separate verification.

## Sharing the environment

For a shared installation, keep the example assets and submitting virtual
environment at paths accessible to the compute nodes. The specifications
capture the submitting environment and activate it in each task. The README
describes the path and interpreter requirements for Slurm.
