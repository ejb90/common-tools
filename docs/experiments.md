# common-experiments

[common-experiments](https://github.com/ejb90/common-experiments) is the Python
project for tracking expected simulation cases, verified workflow results and
saved analysis revisions. It uses common-workflows for execution evidence and
common-analysis for numerical data and persisted Runs.

## Local example

From a common-experiments checkout, install the locked dependencies and run the
included local sweep.

```sh
uv sync --locked
uv run --locked python examples/local_sweep.py
```

The example runs one task in a temporary directory, imports its result and
saves an analysis. Coverage includes both expected cases, including the case
without an analysis. The checkout's README and architecture guide describe
the Python API and storage contract.

## Collection lifecycle

- Create or reopen an `ExperimentCollection` with case IDs and scalar parameters.
- Import a verified result with `import_result`, or map case IDs to task addresses
  with `import_run_status` to retain terminal execution evidence.
- Call `analyse_result` with an artifact name, reader, recipe, version and options.
  The reader returns a common-analysis Run.
- Use `coverage` to report missing or ambiguous analyses. Strict coverage requires
  one successful matching revision per expected case.
- Use `open_analysis` with the returned key to reopen a specific saved Run.

Result manifests retain workflow, attempt and parent identifiers. Restart
parents must be imported explicitly when their evidence is needed. Recipe or
option changes can produce multiple matching revisions.

## Storage and scope

Collections use local single-writer storage. Active task states are returned
by the importer without being persisted as terminal evidence. Coverage reads
collection records; reopening an analysis verifies its saved files. The project
does not schedule jobs or discover arbitrary result directories.

## UCNS3D integration

The [UCNS3D case-tracking example](ucns3d/experiments.md) shows how to link
published analysis artifacts from the synthetic workflow. The example's locked
environment and QA collector remain separate.
