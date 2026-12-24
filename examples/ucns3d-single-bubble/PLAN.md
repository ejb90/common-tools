# UCNS3D single-bubble Common Tools example

Status: implemented example with Python/YAML specifications, ancillary scripts,
an isolated locked environment and synthetic integration verification. Real
UCNS3D and cluster acceptance remain outstanding. See [README.md](README.md)
for current commands and interface details; the design below records the
original scope and acceptance goals.

## Goal and scope

Demonstrate common-workflows, common-analysis and common-qa together using a
small shock–bubble interaction (SBI) study adapted from CFD9. Each case has
exactly three serial scientific steps:

1. **prepare** — generate the mesh and UCNS3D inputs.
2. **solve** — run UCNS3D and validate completion and output completeness.
3. **analyse** — reduce the fields, save a common-analysis run, and produce a
   common-qa artifact bundle.

Run independent cases as a material × radius Cartesian suite, with equivalent
Python and YAML workflow specifications. Archive verified outputs from all
three steps. Build the suite QA database after the cases finish, using one
writer. This final collection operation is a separate ancillary command; it
does not add a fourth step to each case.

Exclude common-models, optimisation, adaptive iteration, convergence studies,
remote archive storage and dashboard deployment from this first example.

## Source and current interfaces

Use the top-level source at
`/Users/ellis/Documents/msc_cfd/09_individual_research_project/cfd9`.
The untracked nested `cfd9-2/` tree is not the source for this example.

| Source | What to adapt |
| --- | --- |
| `optimisation/air_gas_single_bubble_driver.py` | Air-hosted case, shock direction, domain, mesh spacing, target region and metric configuration. |
| `optimisation/air_helium_single_bubble_driver.py` | Helium reference material. |
| `optimisation/air_krypton_single_bubble_driver.py` | Krypton reference material. |
| `cases/generate_cases.py` | Case-407 input writers, shock calculation, case manifest and validation. |
| `meshing/make_channel_mesh.py` | Direct channel mesh generation; no CAD dependency. |
| `analysis/compute_ucns3d_metrics.py` | Pressure and bubble-gas histories and scalar reductions. |

Inspected local revisions: CFD9 `b3bac43`, common-workflows `7d37229`,
common-analysis `48cafb7`, common-qa `05e3bab`. Recheck these interfaces when
implementing and pin the versions actually verified in the example environment.

Relevant existing contracts:

- common-workflows supports `ParameterSpace` with a workflow template,
  `Parametrisation` axes, `CW_PARAM_*` variables, producer-backed `Input`s,
  directory `Output`s, `Result` publication and `Archive` profiles. Internal
  template producer addresses are rebound for each expanded case.
- Archive profiles copy declared, verified outputs and publish manifests with
  checksums. Attach profiles to the tasks; no separate archive task is needed
  for this minimal example. Archive failure prevents that step succeeding.
- common-analysis provides `Run`, `TimeSeries`, `Field`, write/open validation
  and Arrow-backed storage. Its UCNS3D example is an adapter example, with an
  external reader, rather than a built-in general VTK ingestion service.
- common-qa ingests an artifact directory containing `metadata.json`; numeric
  top-level metadata fields become metrics. Parquet histories remain associated
  artifacts. `ingest_runs` supports a single transactional batch.

## Proposed physical study

Use the CFD9 air-hosted two-dimensional cylindrical bubble configuration.
UCNS3D is the solver name; this first example is not a three-dimensional sphere.
All values below are explicit example defaults, subject to the real-solver
acceptance run.

| Setting | Value |
| --- | --- |
| Ambient air | Density 1.198 kg/m³, gamma 1.4, sound speed 344 m/s. |
| Ambient/bubble pressure | 101325 Pa. |
| Shock | Mach 1.22, left to right; initial x = −1.25 mm. |
| Bubble centre | (0, 0) mm; one unperturbed bubble, initially at rest. |
| Bubble materials | Helium: density 0.164 kg/m³; krypton: 3.74 kg/m³; both gamma 5/3 and stiffened-gas pressure offset zero. |
| Radius axis | 0.25, 0.50, 0.75 mm, giving six cases. Density stays at the material reference value. |
| Domain | x ∈ [−3, 5] mm, y ∈ [−2.5, 2.5] mm. |
| Refined x interval | [−1.5, 3.5] mm, with CFD9 buffer factor 2. |
| Reference length | Fixed 1 mm for mesh spacing and metric reference time. |
| Scientific mesh | 80 cells per reference diameter: h = 12.5 µm; CFD9 documents 208000 cells. Verify the generated count. |
| Numerical settings | CFD9 case-407 scheme and boundary settings; CFL 0.2, Reynolds number 10¹² as its inviscid approximation. |
| Physical end time / output interval | 12 µs / 100 ns. |
| Target | Circle centred at (2, 0) mm, radius 0.5 mm. |
| Interaction region | Refined x interval × full y extent. |

Keep physical mesh spacing fixed across radii; record actual cells per bubble
diameter for each case. Keep the solver's characteristic length at the bubble
diameter, as in CFD9, and document its distinction from the fixed reference
length used for metrics. This example demonstrates integration; it does not
establish mesh convergence or validation against experiment.

Provide a one-case coarse smoke profile with a shorter end time and interval.
Label it `smoke` in every artifact and keep it out of scientific comparisons.
Its settings must still produce at least two snapshots and cover its own
declared time window. Synthetic fixtures are labelled `synthetic` separately.

## Python and YAML specifications

Create `workflow.py` and `workflow.yaml`, each independently defining the same
three-step template and the same ordered grid. Python exports `workflow` and
uses a main guard for execution; importing it must not launch work. YAML uses
named workflow, scheduler and archive definitions with a `parameter_space`
root. Use the current common-workflows loader and model constructors rather
than a new specification language.

Both versions must:

- Expand material first, radius second, with radius varying fastest. Use
  `CW_PARAM_MATERIAL` and `CW_PARAM_RADIUS_MM` in staged helper commands.
- Express `prepare → solve → analyse` with declared producer inputs, so each
  analysis receives only its own solver outputs. Keep case workspaces isolated.
- Use the template's producer addresses and verify expansion rebinding against
  the actual resolver. Do not derive dependencies from `case-1` path guesses.
- Start with at most two concurrent cases and an explicit job allocation limit.
  Supply local and site-configured Slurm profiles; resource requests, launcher,
  account, partition and UCNS3D executable are configuration, not hardcoded site
  assumptions. Preparation and analysis can use smaller allocations than solve.
- Attach archives to each task and publish selected verified result artifacts.
  Configure the result store and archive destination outside ephemeral run
  directories. Bound storage use before running the full suite.
- Capture the resolved specification, effective physical configuration, suite
  selection and source/version provenance for replay and comparison.

Use one shared physical configuration file and material catalogue for the
helpers. The workflow definitions describe orchestration in both formats;
neither should secretly load the other as its implementation. Test equality of
the resolved steps, commands, parameters, profiles, inputs, outputs and archive
selections after normalising invocation-dependent absolute paths.

## Step contracts

| Step | Inputs | Declared outputs and acceptance |
| --- | --- | --- |
| `prepare` | Physical configuration, selected material/radius, staged generator code. | `inputs/` directory containing `grid.msh`, `UCNS3D.DAT`, `407.nml`, `MULTISPECIES.DAT`, `case.json`; `provenance.json`. Validate mesh topology/count, one bubble, positive states, domain containment, shock ahead of bubble and target coverage. |
| `solve` | Verified `prepare/inputs` plus explicit solver executable and launch configuration. | `raw/` containing logs, history, PVTU manifests and every referenced VTU piece; `completion.json` with solver/version, exit evidence, times and inventory. Require successful process and scheduler evidence, a nonempty complete snapshot series, and final physical time within a documented tolerance. |
| `analyse` | Verified solver directory, case configuration and staged analysis code. | `analysis/` common-analysis run; `qa/` bundle containing metadata and histories; `summary.json`, `report.html`, `provenance.json`. Reopen the stored run, check finite values and units, and reconcile scalar summaries with saved histories before success. |

Stage producer directories as private copies. The solver wrapper runs inside
its own `raw/` directory after placing required inputs there. Preserve the
original generated inputs separately and avoid redeclaring child files as
overlapping directory outputs. All scripts and configuration needed on a
compute node must be staged or installed in the pinned environment.

Adapt the CFD9 writers into this example with attribution and a recorded source
revision; do not require the user's absolute CFD9 path at runtime. Retain its
input semantics, but replace the generated site-specific job script and cleanup
commands with common-workflows scheduling and isolated workspaces. Check the
solver's case-407 support and build identity before execution.

## Analysis and data contracts

Preserve the CFD9 definitions:

| Quantity | Definition | Units |
| --- | --- | --- |
| `p95_target` | Unweighted 95th percentile of cell pressures whose centres lie in the target. | Pa |
| `mean_p_target` | Cell-area-weighted mean target pressure. | Pa |
| `bubble_fraction_target` | Cell-area-weighted mean bubble volume fraction in the target. | 1 |
| `Ap95_target` | Maximum `p95_target / p_incident` over the saved time window. | 1 |
| `Mbad_target` | Maximum `bubble_fraction_target` over that window; a volume-fraction contamination metric, despite the legacy name. | 1 |
| `Ip_target` | Trapezoidal time integral of positive mean target pressure excess above ambient, divided by `p_incident × t_ref`. | 1 |

Here `p_incident` is the post-shock pressure from CFD9's normal-shock function,
and `t_ref = 1 mm / shock_speed`. Store both and the ambient pressure. Record
the time of each peak. Leave localisation and other optional metrics for later.

Confirm actual VTK names against the solver: the driver requests `pressure`
and `volume_fraction2`. Do not silently substitute another species or treat
partial density as volume fraction. Read PVTU assemblies once, excluding ghost
or overlapping cells so partitions are not double counted. For this case use
XY cell areas, not three-dimensional volumes.

Tighten the legacy analysis for this example: require physical timestamps,
finite fields, valid fractions within a stated numerical tolerance, positive
areas, nonempty target masks and a complete time window. Reject missing pieces
and ambiguous duplicate times. Preserve restart history segments explicitly if
encountered; do not silently sort overlapping segments into one history or use
filename order as seconds.

Save the reduced histories as named common-analysis `TimeSeries` datasets with
explicit time units `s`, quantity units, descriptions and source names. Keep
solver iteration history and snapshot metric history on their own time grids.
Use `Run.write` and reopen through common-analysis. Raw meshes and fields stay
in the solver archive; common-analysis stores the reusable reduced data.
Export QA Parquet histories from the reopened analysis run so the QA bundle
and saved analysis cannot drift through separate calculations.

## QA bundle and suite database

Produce one `qa/metadata.json` per successful case. Include:

- `uid`: stable workflow run ID + case address + successful attempt identity;
  repeated export of the same attempt keeps its UID.
- `model`: stable physical case identity including material, radius, mesh and
  time-window profile, so version comparisons match equivalent cases.
- `version`: explicit solver/build comparison label; record full solver commit,
  executable checksum, build flags when available, dirty state, example commit,
  library versions and metric-schema version in provenance.
- `date`: UTC execution timestamp; `name`, `status`, `material`, `radius_mm`,
  `mesh_cells`, profile and the scalar metrics above as top-level typed values.
- Workflow/analysis result identifiers and archive locations when available;
  include `procs`, elapsed `wallclock` seconds and platform only when measured.

Include `metrics.parquet`, `summary.json`, units/schema documentation and
provenance in the bundle. Emit strict JSON without NaN/Infinity. Final archive
locations and workflow result IDs become available after publication: write a
separate suite catalogue mapping case/step/attempt to these identifiers rather
than mutating already verified artifacts to create circular references.

`collect_qa.py` discovers verified successful analysis bundles from workflow
records/manifests, checks the expected six-case selection, and calls
`common_qa.ingest.ingest_runs` once. Build a fresh temporary DuckDB database,
validate counts and metrics, then publish it beside a persistent artifact tree.
Use explicit ingestion types in `qa-ingest.toml`. Preserve relative artifact
paths that work under the configured common-qa artifact root. Never point the
database at temporary task directories that will later disappear.

An incomplete suite should report missing/failed cases and withhold publication
of a complete suite database by default. Re-exporting an existing complete UID
must not silently clobber it. Write collection status outside per-case results.
Failed cases retain workflow diagnostics and any available failure artifacts;
they do not receive invented physical metrics.

Optionally demonstrate a second solver version and a common-qa regression
policy producing standard JUnit XML. Keep that separate from initial ingestion:
one suite supplies a usable database, but no validated regression baseline.

## Archiving and reproducibility

Archive prepare inputs/provenance, complete solver outputs/completion evidence,
and analysis/QA/report outputs using task archive profiles. Archive directory
outputs as complete trees so every PVTU reference remains resolvable. Publish
compact analysis and QA bundles to the common-workflows result store; retain
raw fields in the archive without automatically duplicating all of them into
the result store. Inspect `include_inputs` explicitly to avoid unnecessary
large solver-input copies in analysis results.

After collection, create a suite export containing both workflow specifications,
effective configuration, staged helper sources or their recoverable revision,
dependency lock, run snapshot and event/diagnostic export, case/result/archive
catalogue, QA database and persistent QA artifact tree. Record checksums and
verify reopening the analysis and QA data from a relocated export. Use a
consistent terminal snapshot of the workflow database, if included; do not
copy a live SQLite file without its transaction state. Retain original runs
until this verification passes. This export is the archive of the whole
workflow; per-step output archives alone do not capture the specification.

## Planned files

```text
examples/ucns3d-single-bubble/
  PLAN.md                       # this plan
  README.md                     # setup, previews, execution, inspect and replay
  pyproject.toml / uv.lock       # isolated, pinned example environment
  workflow.py / workflow.yaml   # parameter grids; commented model-suite alternatives
  models/*/model.yaml            # six named material/radius model definitions
  config/physics.toml            # defaults, materials and metric definitions
  config/smoke.yaml              # explicit small workflow override
  config/slurm.yaml              # site values supplied before real execution
  config/qa-ingest.toml          # stable metadata column types
  scripts/prepare_case.py        # CFD9 adapter and manifest
  scripts/run_ucns3d.py          # launch, inventory and completion validation
  scripts/analyse.py             # reductions, common-analysis and QA bundle
  scripts/collect_qa.py          # one-writer database and suite catalogue
  scripts/export_suite.py        # portable verified workflow export
  support/                      # adapted mesh/input/metric helpers
  tests/fixtures/                # tiny labelled VTK fixtures, no large outputs
  tests/                        # focused contract and integration tests
```

Generated runs, result stores, archives, exports and databases are ignored by
Git. Keep the hub's documentation dependencies separate from the example's
scientific dependencies. Determine a shared supported Python version from the
three packages during environment setup; do not inherit the hub's Python 3.14
requirement without checking the solver-reader/VTK dependencies.

## Implementation phases and acceptance

- [x] **1. Freeze the contract.** Create the isolated environment and shared
  configuration; adapt minimal CFD9 generators. Compare nominal generated
  mesh and input files with CFD9, explaining intentional differences. Record
  source provenance and all solver-specific assumptions.
- [x] **2. Build both specifications.** Resolve and dry-run Python and YAML.
  Assert six cases, eighteen scientific tasks, equivalent profiles/artifacts,
  serial dependencies within each case and isolated concurrent cases. Verify
  the smoke override and template producer rebinding.
- [x] **3. Complete analysis and QA.** Use tiny independent VTK fixtures with
  known metric values to check area weighting, percentiles, impulse and units.
  Test missing pieces/times, duplicate times, nonfinite fields, empty targets
  and incomplete end times. Reopen common-analysis output and ingest bundles
  into a temporary QA database, checking metadata and Parquet against it.
- [x] **4. Exercise orchestration offline.** A clearly labelled fake solver
  verifies staging, failure propagation, archive publication, result identity,
  resume without rerunning verified tasks at the entire parallel-suite boundary,
  and both specification entry points. Run two concurrent cases and collect
  with one database writer. Verify failed/incomplete collection, refusal to
  overwrite an export, archive/result manifests and relocation of the suite
  export. Duplicate UID rejection and archive publication failure also follow
  the existing package contracts; dedicated example-level fault injection for
  those two cases remains optional additional coverage.
- [ ] **5. Run a real smoke case.** With a known UCNS3D executable and launcher,
  verify case-407 compatibility, field names, timestamps, mesh areas, scheduler
  receipts and completion evidence. Record real solver evidence separately
  from synthetic/offline evidence. Slurm execution needs a specified target,
  account, partition and resource budget before any submission.
- [ ] **6. Run and document the six-case study.** Check disk/runtime estimates,
  run the scientific profile, produce the QA database and comparison plots,
  archive/export the complete workflow and verify it from a relocated copy.
  Add a hub documentation page/link once the example is runnable. State the
  actual verified solver, platform and package versions and scientific limits.

The implementation is complete when both specifications can reproduce the same
case selection and data contracts, a real suite has verified stored analyses
and QA ingestion, and its exported workflow can be inspected without the
original working directories or the private CFD9 checkout.

## Implementation evidence and current limits

- The example's 24 tests pass on Python 3.12.12. They exercise Python/YAML parameter grids and model suites, all eighteen scientific tasks, per-task archives, six
  published analysis results, QA collection, relocated exports, independent
  metric values, ghost exclusion, invalid/missing snapshots and solver failure.
- The nominal helium, radius 0.5 mm scientific mesh has 208000 cells.
  `grid.msh`, `UCNS3D.DAT`, `407.nml`, `MULTISPECIES.DAT` and `case.json` were
  compared byte-for-byte with the original CFD9 writer using the same case
  object; all matched. This comparison required the local source only during
  development, not when running the delivered example.
- Python/YAML resolved models match in both real-default and synthetic modes.
  The Slurm template passes an offline preview; no submission was made.
- Example lint/format checks, lockfile consistency, the hub test and strict
  documentation build pass.
- Runtime helper/configuration copies are preserved under `inputs/replay/`;
  source hash checks reject changes between preparation, solve and analysis.
  Library Git commit/dirty state and installed versions are recorded.
- Only snapshot target histories are mapped into common-analysis currently.
  Solver iteration logs remain raw archived artifacts. Synthetic smoke keeps
  all six cases to exercise the complete suite; a one-case selection is an
  explicit user override.
- Workflow export revalidates archive contents against recorded output hashes
  before copying and includes terminal SQLite state for inspection. It is not
  a promise of resuming a relocated run. Library dependencies are fetched from
  GitHub at the commits pinned in the exported lockfile.

### Model catalogue alternative

Six model definitions (`he_0.25`, `he_0.5`, `he_0.75`, `kr_0.25`, `kr_0.5`,
`kr_0.75`) now describe the same physical choices as the parameter grid. Both
specifications contain a commented suite alternative that reuses their existing
three-step template. The parameter grid remains the active default.
Preparation resolves either captured parameter variables or staged model YAML;
model metadata is retained in preparation/solver archives. Workflow exports
include the catalogue. Tests activate the literal commented Python and YAML
blocks and compare their resolved definitions and physical case selections.

### Submitting Python environment

Both specifications capture the submitting venv and source its
`bin/activate` directly in every task. YAML captures
`VIRTUAL_ENV` through configuration; Python also supports an explicit
`venv_home` argument. The saved absolute path is reused on resume and on compute
nodes. The venv/base interpreter must be available at that path on those nodes.
A focused check runs a task's activation commands with a bare system `PATH`
and no inherited `VIRTUAL_ENV`, and imports common-analysis through the
submitting venv.

### Dependency sources

The lockfile pins the GitHub commits for `common-analysis` and `common-qa`.
The example uses the adjacent editable `common-workflows` checkout for archive
glob filtering. Provenance reads Git installs' commits from distribution
metadata and records the local revision and working tree status for editable
installs.
