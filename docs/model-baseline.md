# Deploy a model baseline

Use a common-workflows suite to run the same stages across a model catalogue.
Add project commands as tasks when they have their own inputs, outputs,
resource needs, or retry boundaries. Use env-module-manager's
`module-manager deploy-env` command to release the runner and entry points
under a single module version.

The example has two synthetic models. Each solve reads its model's staged
cell count. A separate reporting task invokes the project helper
`model-report` and writes twice that count. The comparison runs after both
models have succeeded and reads their declared reports.

## The example files

The [complete example](https://github.com/ejb90/common-tools/tree/main/examples/model-baseline)
uses this layout. Each model directory holds its definition and the input
that the solver reads from `CW_MODEL_INPUTS`.

```text
model-baseline/
├── deploy-env.toml
├── workflow.yaml
├── models/
│   ├── baseline/
│   │   ├── model.yaml
│   │   └── cells.txt
│   └── fine/
│       ├── model.yaml
│       └── cells.txt
└── scripts/
    ├── model-report
    └── run-baseline
```

=== "Baseline model"

    ```yaml title="models/baseline/model.yaml"
    --8<-- "examples/model-baseline/models/baseline/model.yaml"
    ```

    ```text title="models/baseline/cells.txt"
    --8<-- "examples/model-baseline/models/baseline/cells.txt"
    ```

=== "Fine model"

    ```yaml title="models/fine/model.yaml"
    --8<-- "examples/model-baseline/models/fine/model.yaml"
    ```

    ```text title="models/fine/cells.txt"
    --8<-- "examples/model-baseline/models/fine/cells.txt"
    ```

## The suite and reporting tasks

```yaml title="workflow.yaml"
--8<-- "examples/model-baseline/workflow.yaml"
```

`simulation/solve` is the producer address within the suite template.
common-workflows resolves it separately for each model. The comparison
uses full addresses because it consumes files from two different model
workflows. When adapting the example, update the comparison inputs to
match the cases you select. For a selection that changes often, build
those inputs from the same list of model names in Python.

Keep input paths relative to the specification that owns them. Add site
settings such as scheduler parameters in a later YAML layer, for example
`run-baseline /shared/config/site.yaml --dry-run`. YAML mappings merge and
command lists are replaced, so include the full command list when overriding one.
See the [common-workflows YAML guide](https://ejb90.github.io/common-workflows/examples/yaml/).

### Project scripts

The report validates that the solver produced a single positive cell
count. The launcher finds the workflow specification and passes any extra
arguments to `common-workflows conduct`.

=== "Report"

    ```bash title="scripts/model-report"
    --8<-- "examples/model-baseline/scripts/model-report"
    ```

=== "Launcher"

    ```bash title="scripts/run-baseline"
    --8<-- "examples/model-baseline/scripts/run-baseline"
    ```

## Run locally

Start in `examples/model-baseline` with `common-workflows` on your `PATH`.
The launcher takes the specification from `MODEL_BASELINE_ROOT` and forwards
the remaining arguments to `common-workflows conduct`.

```bash
export MODEL_BASELINE_ROOT="$PWD"
export PATH="$PWD/scripts:$PATH"
scratch=$(mktemp -d)
cd "$scratch"
run-baseline --dry-run --compact
run-baseline --directory "$scratch/run"
cat "$scratch/run/work/study/compare/total.txt"
```

Expect `1000`, from `200` in
`work/study/cases/baseline/report/doubled.txt` and `800` in
`work/study/cases/fine/report/doubled.txt`. To try a failure, copy the example
to a scratch directory, set `MODEL_BASELINE_ROOT` to that copy, and replace
the fine model's `cells.txt` with `invalid`. Use a fresh run directory and
inspect it with `common-workflows diagnose RUN_DIRECTORY`. The fine model's
report should fail and the comparison should be skipped.

## Deploy a versioned module

Start in `examples/model-baseline` with `module-manager`, `uv`, and GNU
Environment Modules available. Choose a pinned common-workflows package
specification from your package index or a wheel from your release build.
The example sets Python 3.12 for deployment.

```toml title="deploy-env.toml"
--8<-- "examples/model-baseline/deploy-env.toml"
```

Publish the workflow and catalogue to a versioned asset directory. The
manifest installs executables and exports the asset path as
`MODEL_BASELINE_ROOT`. For the first deployment, use a scratch prefix.
Replace the package value below with a pinned spec available in your environment.

```bash
scratch=$(mktemp -d)
version=0.1.0
workflow_package='common-workflows==0.1.0'
asset_root="$scratch/assets/model-baseline/$version"
mkdir -p "$(dirname "$asset_root")"
mkdir "$asset_root"
cp -R workflow.yaml models "$asset_root/"

deploy_baseline() {
    module-manager deploy-env --file deploy-env.toml \
        --prefix "$scratch/tools" --module-root "$scratch/modulefiles" \
        --set "version=$version" --set "asset_root=$asset_root" \
        --set "workflow_package=$workflow_package" "$@"
}
deploy_baseline --dry-run
deploy_baseline
```

In a fresh shell, set `scratch` and `version` to the values used above.
Load the explicit version and run from outside the example checkout.

```bash
module use "$scratch/modulefiles"
module load "model-baseline/$version"
cd "$scratch"
run-baseline --dry-run --compact
run-baseline --directory "$scratch/deployed-run"
cat "$scratch/deployed-run/work/study/compare/total.txt"
```

For a shared release, use paths accessible to the submission and compute
hosts for the install prefix, modulefiles, and assets. Publish changed
scripts or model assets under a new version so the module continues to
identify the same baseline. Put run data in a separate writable directory.

## Check the compute-node environment

On an authorised test partition, use a short job with the site's account
and resource settings. Initialise Environment Modules as required by the site,
load the exact module version inside the job, then run the local example
from a writable directory on the compute node. Verify the total and confirm
that the job found the deployed commands and model inputs. This checks the
runtime environment. To submit individual stages through common-workflows'
Slurm backend, follow its [Slurm pilot guide](https://ejb90.github.io/common-workflows/guides/slurm/)
for scheduler settings, shared workspaces, and run reconciliation.
