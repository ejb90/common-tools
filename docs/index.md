---
hide:
  - toc
---

# common-tools

Common Tools is a collection of software and guidance for scientific computing.

## Common projects

Common Tools comprises five projects for model building, simulation workflows, analysis, experiment tracking and run comparison.

<div class="grid cards" markdown>

-   :material-cube-outline: **common-models**

    Define geometry, materials and assemblies. Save a recipe with units so you can rebuild the same model at a different resolution.

    [Documentation](https://ejb90.github.io/common-models/) · [Source](https://github.com/ejb90/common-models)

-   :material-graph-outline: **common-workflows**

    Stage inputs, inspect a task graph and recover workflows on macOS or Linux. Run production workflows on Slurm with jobs and arrays; validate the configuration on your target cluster. Released under the MIT licence.

    [Documentation](https://ejb90.github.io/common-workflows/) · [Source](https://github.com/ejb90/common-workflows)

-   :material-chart-line: **common-analysis**

    Read probe or material histories with your own parser, convert units and save selected time series in Parquet.

    [Documentation](https://ejb90.github.io/common-analysis/) · [Source](https://github.com/ejb90/common-analysis)

-   :material-compare-horizontal: **common-qa**

    Track run metadata in DuckDB, compare metrics across versions and save a snapshot of a regression investigation.

    [Documentation](https://ejb90.github.io/common-qa/) · [Source](https://github.com/ejb90/common-qa)

-   :material-flask-outline: **common-experiments**

    Connect expected cases, workflow task outcomes and verified results to saved analysis runs. Report partial coverage without losing failed cases.

    [Documentation](https://ejb90.github.io/common-experiments/) · [Source](https://github.com/ejb90/common-experiments)

</div>

See the [Multi-Physics Workflow Example](ucns3d/index.md) for the workflow, analysis, experiment and QA interfaces. Each project can also be used independently. Comparisons in common-qa require a run record with the metrics to track.

## Guide contents

The guides cover simulation planning, HPC use, data analysis, research and software development. Most focus on Linux; cluster procedures and software vary by site.

### Running and checking simulations

- [Campaign checklist](campaign.md) — plan a pilot, track attempts, estimate resources and define run acceptance.
- [Workflow tools](workflows.md) — compare Slurm arrays and workflow engines for independent cases and multi-stage pipelines.
- [Useful Slurm commands](slurm.md), [Useful PBS commands](pbs.md), [Useful Moab commands](moab.md) and [Useful Bash commands](bash.md) — submit and inspect jobs, read logs and find incomplete outputs.
- [HPC guides](hpc.md) and [HPC user guidance](etiquette.md) — scheduler, resource and shared-system practices.
- [Performance profiling](profiling.md) and [Numerical verification](verification.md) — identify runtime bottlenecks and measure numerical error.
- [Mesh generation and quality](mesh-generation.md) — create solver-ready meshes and check geometry tags, element quality and refinement.
- [Reproducing a simulation](reproducibility.md) and [Data archiving](archiving.md) — record environments, package results and verify a restore.

### Data and visualisation

- [Scientific data formats](data.md) — compare formats for settings, tables, mesh fields and large arrays.
- [Python for simulation data](python-data.md) — choose libraries for tables, distributed data, mesh I/O and multidimensional fields.
- [Scientific Python](python-science.md) — numerical, symbolic, unit, geometry and graph libraries for analysis and reference calculations.
- [Uncertainty quantification](uq.md) — propagate uncertain inputs, rank influential parameters and plan calibration studies.
- [Visualisation](visualisation.md) — inspect tables and meshes, compare histories and create figures.

### Research and writing

- [Finding papers](papers.md) — search literature and manage references and research notes.
- [LLMs and coding agents](llms.md) — compare local model runtimes and coding agents for scientific code work.
- [Scientific reports](reports.md) — compare report tools and present methods, evidence and results for review.

### Development and project setup

- [Editors and IDEs](editors.md) and [Package managers and environments](packages.md) — editor setup and dependency management.
- [Coding tools](coding.md) — find tools for Python checks, runtime data validation, Git hosting and compiled solver development.
- [CI best practices](ci.md) — organise automated build, test and scientific checks.
- [AGENTS.md guidance](agents.md) — write project instructions and keep reusable research templates.
