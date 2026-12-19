---
hide:
  - toc
---

# common-tools

Part of the Common Tools suite. [common-tools](https://ejb90.github.io/common-tools/) · [common-analysis](https://ejb90.github.io/common-analysis/) · [common-models](https://ejb90.github.io/common-models/) · [common-qa](https://ejb90.github.io/common-qa/) · [common-workflows](https://github.com/ejb90/common-workflows)

Plan a simulation campaign, inspect the results and compare runs. Start with one of the four projects below or choose a guide for the task in front of you.

[Plan a campaign](campaign.md){ .md-button .md-button--primary }
[Choose a file format](data.md){ .md-button }

## Common projects

The Common Tools project maintains these four tools for building models, running simulations, analysing results and comparing runs.

<div class="grid cards" markdown>

-   :material-cube-outline: **common-models**

    Define geometry, materials and assemblies. Save a recipe with units so you can rebuild the same model at a different resolution.

    [Documentation](https://ejb90.github.io/common-models/) · [Source](https://github.com/ejb90/common-models)

-   :material-graph-outline: **common-workflows**

    Stage inputs, inspect a task graph and recover workflows on macOS or Linux. Slurm support is experimental. The repository has no declared licence, so check reuse terms before adopting it.

    [Quick start](https://github.com/ejb90/common-workflows/blob/main/docs/quickstart.md) · [Source](https://github.com/ejb90/common-workflows)

-   :material-chart-line: **common-analysis**

    Read probe or material histories with your own parser, convert units and save selected time series in Parquet.

    [Documentation](https://ejb90.github.io/common-analysis/) · [Source](https://github.com/ejb90/common-analysis)

-   :material-compare-horizontal: **common-qa**

    Track run metadata in DuckDB, compare metrics across versions and save a snapshot of a regression investigation.

    [Documentation](https://ejb90.github.io/common-qa/) · [Source](https://github.com/ejb90/common-qa)

</div>

Each project can be used independently. To compare analysis results in common-qa, prepare a run record with the metrics you want to track.

## Recommended tools

These guides cover other tools we recommend for scientific modelling and HPC, with a focus on free options for Linux. Package links point to local installs where possible. Cluster access and storage depend on your site.

| I want to… | Start here |
| --- | --- |
| Find a benchmark and cite it in a report | [Finding papers](papers.md) · [Scientific reports](reports.md) |
| Investigate solver code with a local model | [LLMs and coding agents](llms.md) · [Project instructions](agents.md) |
| Check a job or inspect its output | [Slurm commands](slurm.md) · [Bash commands](bash.md) |
| Share a cluster responsibly | [How to be a good HPC user](etiquette.md) · [HPC guides](hpc.md) |
| Find the bottleneck and check accuracy | [Performance profiling](profiling.md) · [Numerical verification](verification.md) |
| Recreate a run after scratch is purged | [Reproducibility](reproducibility.md) · [Data archiving](archiving.md) |
| Launch a sweep and handle failed jobs | [Workflow tools](workflows.md) · [HPC guides](hpc.md) |
| Choose a storage layout and read a subset | [File formats](data.md) · [Python data tools](python-data.md) |
| Calculate a quantity and inspect a field | [Scientific Python](python-science.md) · [Visualisation](visualisation.md) |
| Set up a workstation or cluster environment | [Editors and IDEs](editors.md) · [Package managers](packages.md) |
| Maintain code and deploy shared tools | [Coding tools](coding.md) · [CI best practices](ci.md) · [AGENTS.md guidance](agents.md) |
