# UCNS3D single-bubble suite

This example connects **common-workflows → UCNS3D → common-analysis → common-qa**.
Each case has three steps: generate mesh/inputs, run the solver, and analyse.
It adapts CFD9's case-407 cylindrical bubble setup into six independent cases:
helium/krypton × radii 0.25/0.50/0.75 mm. It generates meshes directly;
common-models is not required.

Python and YAML describe the same workflow. Task archives preserve verified
inputs, raw fields and analyses; common-analysis stores reduced time histories;
common-qa receives one metadata object and Parquet artifact per case. A separate
collection command builds the suite DuckDB database with a single writer.

The [common-experiments integration](../../docs/ucns3d/experiments.md) can index
expected cases, task outcomes and verified analysis artifacts for partial coverage.
It is separate from this example's locked environment and QA collector.

## Install

Keep `common-workflows` in a sibling checkout alongside `common-tools`, then run these commands from `common-tools/examples/ucns3d-single-bubble`:

```sh
uv sync --locked --python 3.12
uv run --locked pytest -q
```

The isolated environment includes NumPy, PyVista/VTK and Arrow. The example uses
the local `common-workflows` checkout for archive glob filtering. The lockfile
records its relative path, so the code used comes from the current checkout.
It pins `common-analysis` to `48cafb7` and `common-qa` to `05e3bab`.
The adapted CFD9 source is `b3bac43`. The example environment uses Python 3.12.

## Reuse the submitting virtual environment

Every task explicitly activates the environment used for submission before
calling Python:

```sh
source "/absolute/path/to/the/submitting/.venv/bin/activate"
python scripts/prepare_case.py --from-workflow
```

`uv run` sets `VIRTUAL_ENV` automatically. YAML captures it as `cfg.venv_home`
when loading the specification; Python captures it in `build()` (falling back
to the running interpreter's `sys.prefix`). Both write the quoted absolute path
into each task's saved commands. This also applies to the commented model-suite
alternatives. Task execution does not depend on Slurm preserving `VIRTUAL_ENV`
or the submitting shell's `PATH`. A missing activation script fails the task.

Launch with the documented `uv run` commands, or activate the submitting venv
before calling `common-workflows` directly. Python embedding applications can
supply `build(..., venv_home=Path(...))`; YAML can override `cfg.venv_home` with
an explicit absolute path. Resume uses the saved path. If an environment must
move, create a new specification/run with its new location.

For Slurm, the captured venv and its underlying Python installation must be
accessible at that same absolute path on compute nodes, and built for those
nodes. The environment is reused in place, not copied into each workspace.
Site-specific UCNS3D/MPI modules still need to be available separately.

## Synthetic integration run

This mode writes deterministic VTK fixtures with no scientific interpretation.
It exercises the actual workflow, archive, analysis-storage and QA interfaces
without an installed solver. Metadata and reports label it `synthetic` / `smoke`.

YAML:

```sh
uv run --locked common-workflows conduct --spec workflow.yaml --spec config/smoke.yaml --dry-run
uv run --locked common-workflows conduct --spec workflow.yaml --spec config/smoke.yaml --directory runs/yaml-smoke --jobs 2
```

Equivalent Python:

```sh
SBI_RUNTIME=config/synthetic.toml uv run --locked common-workflows conduct --python workflow.py:workflow --dry-run
SBI_RUNTIME=config/synthetic.toml uv run --locked common-workflows conduct --python workflow.py:workflow --directory runs/python-smoke --jobs 2
```

Both execute six cases with coarse prepared meshes and four synthetic snapshots
per case. Python captures `SBI_RUNTIME` at import; YAML stages the corresponding
file through its override. Importing `workflow.py` does not launch work.
Use a fresh directory for a new run. Inspect existing work, or resume a paused run, with:

```sh
uv run --locked common-workflows diagnose runs/yaml-smoke
uv run --locked common-workflows resume runs/yaml-smoke --jobs 2
```

## Model catalogue alternative

The same six physical cases are also defined as models:

```text
models/
  he_0.25/model.yaml
  he_0.5/model.yaml
  he_0.75/model.yaml
  kr_0.25/model.yaml
  kr_0.5/model.yaml
  kr_0.75/model.yaml
```

Each `model.yaml` contains its stable name, description, searchable tags,
`material` (`helium` or `krypton`), `radius_mm`, ambient material and geometry.
Material properties and shared physics still come from `config/physics.toml`.

To use this catalogue, uncomment the `Suite` block following `workflow = build(...)`
in `workflow.py`. In `workflow.yaml`, comment out the entire `parameter_space`
root and uncomment the `suite` root below it. YAML requires exactly one root.
Both alternatives use the existing `bubble` template, archive profiles and result
store. Use the same execution/collection/export commands as above; the synthetic
runtime override works for either selection method. A Slurm overlay must use
`suite:` instead of `parameter_space:` when activating the catalogue.

The shared preparation command uses `--from-workflow`: parameter grids supply
`CW_PARAM_MATERIAL`/`CW_PARAM_RADIUS_MM`; model suites supply the runner's staged
`CW_MODEL_INPUTS/model.yaml`. The metadata file is copied to `inputs/model.yaml`
and retained in the solver/prepare archives. Direct `--material`/`--radius-mm`
invocation remains available for manual preparation.

Task addresses become `sbi/he_0.25/prepare`, `sbi/he_0.25/solve`, etc. rather than
`case-1` addresses. Discovery is lexical by directory name. Physical QA case
identities and metrics are the same for either selection method; workflow IDs
and execution timestamps identify their separate executions. Suite exports
include `models/` so the catalogue can be reused.

## Collect QA results

After the workflow succeeds:

```sh
uv run --locked python scripts/collect_qa.py runs/yaml-smoke qa-store/synthetic
```

Collection checks terminal status and published-result checksums, materializes
independent copies, reopens saved common-analysis runs, ingests all metadata in
one transaction, then publishes the finished directory by rename. It refuses
incomplete suites, duplicate physical cases/UIDs, mixed real/synthetic data and
existing destinations. No existing database is overwritten.

```text
qa-store/synthetic/
  runs.duckdb
  qa-settings.toml
  catalogue.json              # workflow run/step/attempt/result/archive mapping
  checksums.json
  artifacts/case-1/
    analysis/                 # common-analysis manifest and histories
    qa/
      metadata.json           # one top-level JSON object for common-qa
      metrics.parquet         # time, pressure, fraction, target cell count
      summary.json
      schema.json
      provenance.json
      report.html
  artifacts/case-2/ ...
```

The database stores artifact paths relative to the QA store root. Open it with
that directory as the working directory and artifact root after relocation.
`qa-settings.toml` supplies database settings; use the common-qa dashboard/CLI's
settings options as shown by `common-qa serve --help` (install the optional
web dependency separately). From the QA store directory, use
`/path/to/example/.venv/bin/common-qa serve --settings qa-settings.toml`.
Programmatic inspection
from the example directory:

```python
import common_analysis as ca
import duckdb

run = ca.open("qa-store/synthetic/artifacts/case-1/analysis")
print(run["target_history"]["p95_target"].to_arrow())
with duckdb.connect("qa-store/synthetic/runs.duckdb", read_only=True) as db:
    print(db.sql('SELECT model, "Ap95_target", "Mbad_target", "Ip_target" FROM runs'))
```

`model` includes material, radius, spacing, time window, profile, mode and
metric schema; `version` identifies the build. Compare matching models across
explicitly labelled solver versions. Synthetic data is not a physical baseline.
A regression policy and standard JUnit output can follow a real baseline.

## Real solver execution

Edit/copy `config/runtime.toml`: set the executable (prefer an absolute path),
launcher argument list, meaningful solver/build `version`, and wall-clock limit.
Examples are `["mpiexec", "-n", "4"]` locally or `["srun"]` in a Slurm allocation.
The wrapper resolves the executable on the execution node and records its
checksum. Arguments have no shell evaluation. UCNS3D and MPI are installed
separately.

```sh
uv run --locked common-workflows conduct workflow.yaml --dry-run
uv run --locked common-workflows conduct workflow.yaml --directory runs/scientific --jobs 2
```

For Python, use `--python workflow.py:workflow` instead of `workflow.yaml`.
`workflow.build(runtime, archive_root, result_store, venv_home)` accepts explicit paths.
YAML's `cfg.runtime` selects its staged runtime; input paths resolve beside the
specification. Run these commands from this example directory for consistent
default result-store/archive locations.

Defaults retain CFD9's Mach 1.22 shock moving left-to-right in atmospheric air,
pressure 101325 Pa, domain [−3,5] × [−2.5,2.5] mm, h = 12.5 µm, CFL 0.2,
inviscid-approximation Reynolds number 10¹², final time 12 µs, and output every
100 ns. The bubble is centred at (0,0). The circular target is centred at
(2,0) mm with radius 0.5 mm. These are **2D cylindrical bubbles**, not spheres.
`config/physics.toml` defines physical settings and field names; generated
`study.json` and `case.json` capture effective settings and actual mesh counts.

For Slurm, copy/edit `config/slurm.yaml` with the actual account, partition and
allocation, select the site's MPI launcher in the runtime file, then preview:

```sh
uv run --locked common-workflows conduct --spec workflow.yaml --spec config/slurm.yaml --dry-run
```

The overlay is a site template giving all steps the same allocation. A site
specification can assign smaller preparation/analysis allocations. Tasks activate the captured submission
environment on compute nodes as described above. Configure common-workflows'
shared storage for that cluster; keep SQLite on the submission host. No real
cluster submission is included in offline verification.

Start with an explicitly configured **real** one-case coarse run to verify
case-407 support, field names/timestamps and cost. Change axes in a copied YAML
override or use the Python builder and replace its axes. Collection/export
accept `--expected-cases 1` for an intentional one-case suite. Scientific
meshes have 208000 cells per case; budget field archive space and MPI resources
before running all six. Real UCNS3D/cluster operation remains unverified here.

## Script interfaces

Every task runs in an isolated workspace containing staged `scripts/`,
`physics.toml`, `runtime.toml` and verified producer inputs. Manual invocations
use the same paths and require fresh output directories.

| Script | Reads in current directory | Writes |
| --- | --- | --- |
| `prepare_case.py --material helium --radius-mm 0.5` | Physics/runtime files and helper sources | `inputs/`: Fluent `grid.msh`, solver DAT/NML files, case/study manifests, provenance and notes. |
| `run_ucns3d.py` | `inputs/`, including effective configuration | `raw/`: copied inputs, solver logs, process evidence, VTK and completion inventory. |
| `analyse.py` | Verified `raw/` inventory and complete snapshots | `analysis/`, `qa/`, `summary.json`, `report.html`. |
| `collect_qa.py RUN DESTINATION` | Terminal run and result store | Portable QA artifacts/database. |
| `export_suite.py DESTINATION --run RUN` | Terminal run, results and all step archives | Complete portable workflow/QA export. |

`--result-store PATH` on collection/export selects a non-default store.
A zero process exit and complete physical output window are required.
common-workflows also requires terminal scheduler/receipt evidence on Slurm.
Failed attempts block analysis/publication; their logs remain available through
`diagnose`. Successful task archives have verified manifests under
`archives/<run-id>/<step-address>/<attempt>/backup/`. Archive failure fails the
producing step. Raw fields are archived and are not also copied into the result
store. Compact analysis/QA results use `include_inputs=false`.

The catalogue maps solver execution UUIDs to workflow run, step, attempt and
result IDs after publication, avoiding mutation of already verified artifacts.
Preparation provenance records adapted source identity, staged source hashes,
package versions, library Git URLs/commits and configuration hashes. Git-installed
commit identities come from installation metadata. A modified installed package
is not detected by that metadata; local editable installs record working-tree
status when available.

## Data and metric contracts

- `Ap95_target`: maximum target cell-pressure 95th percentile / post-shock
  incident pressure. The percentile is unweighted, matching CFD9.
- `Mbad_target`: maximum area-weighted target bubble **volume fraction**. The
  legacy name does not mean mass.
- `Ip_target`: trapezoidal integral of positive area-weighted mean target
  pressure excess above ambient / (incident pressure × reference time).
  Reference time is 1 mm / shock speed, independent of bubble radius.

These metrics are dimensionless; peak times and raw impulse (Pa s) are retained.
Cell centres select the target and XY cell areas provide weights. Default cell
fields are `pressure` and `volume_fraction2`. Checks require physical
`TimeValue`, finite positive areas/pressures, nonempty targets, fractions in
[0,1] up to 1e-8, strictly increasing timestamps, initial time zero, final time
within 1e-10 s, and no missing intervals beyond that tolerance. Configure field
names/tolerances explicitly for the solver build.

PVTU references must be unique existing files inside the output tree, with
consistent piece times. Ghost cells are excluded. Arbitrary overlapping owned
meshes cannot be detected reliably; supply non-overlapping UCNS3D partitions.
No file-order fallback time or silent merging of restart segments is used.
Restarted output needs an explicitly selected complete physical segment.

Snapshot target histories are stored as common-analysis `TimeSeries` with
seconds, Pa and dimensionless quantities. QA Parquet and summaries derive from
the reopened stored history. Solver iteration logs remain raw archive artifacts
in this first version. Integrity checks do not establish mesh convergence or
experimental validation.

## Export the workflow

```sh
uv run --locked python scripts/export_suite.py exports/synthetic --run runs/yaml-smoke
uv run --locked python scripts/export_suite.py exports/synthetic --verify-only
```

Exports include QA/database, all successful step archives, both specifications,
helper sources (including the actually staged replay sources in each prepare archive), lockfile, diagnostics and a consistent terminal SQLite snapshot
when present. Captured configurations are retained in archived input manifests
and provenance. Verification checks checksums and reopens QA artifacts/analyses.
Move the whole export and repeat `--verify-only` to check portability.
Run state is preserved for inspection; resume after relocation is not promised.
Replay requires the matching `common-workflows` checkout at the path recorded
in the lockfile, the locked analysis and QA dependencies, and rebinding site/store paths.

No original CFD9 checkout is required. Adapted writers and attribution are in
`scripts/support/`. Runs/stores/exports are ignored by Git. [PLAN.md](PLAN.md)
tracks implementation and outstanding real-solver acceptance.
