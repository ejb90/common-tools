# Workflow tools

For a fixed sweep of independent cases on Slurm, start with a job array. A workflow engine earns its place when individual stages need to be reused, retried or scheduled separately.

## Choosing a tool

| Campaign | Starting point | Trade-off |
| --- | --- | --- |
| Run the same solver on 200 input decks | [Slurm job arrays](https://slurm.schedmd.com/job_array.html) | One submission can limit concurrency with `--array=0-199%10`. Each task starts with the same resource request, so split cases with very different memory needs. |
| Run and extend a shared model catalogue | [common-workflows and Environment Modules](model-baseline.md) | A suite runs the same workflow per model, and a versioned module exposes the runner and project commands. |
| Build meshes, solve cases and regenerate selected plots | [Snakemake](https://snakemake.readthedocs.io/en/stable/) | Rules describe the files each stage needs and produces. Include configuration files as inputs so changes can trigger the right rebuilds. |
| Run a pipeline of command-line tools on several clusters | [Nextflow](https://docs.seqera.io/nextflow/executor) | Executors let sites configure how processes run. Check each site's queue settings, storage visibility and software environment before moving a pipeline. |
| Use Python to choose the next cases from previous results | [Parsl](https://parsl.readthedocs.io/en/stable/) | Python functions can submit dependent work and consume futures. Plan where the driver runs and how to recover its decisions after an interruption. |

## A pilot before scaling up

Try three cases with a shared mesh and a final comparison plot. Interrupt one solve, resume the campaign, then change only the plotting code. Check which tasks ran again and whether the plot includes exactly the successful cases. A failed solve that leaves a partial output file is a useful way to find gaps in completion checks.

Keep a manifest mapping each case ID to its inputs, software revision and output directory. For Slurm arrays, use the array task index to look up a row. Job start order can vary.

## Packages on PyPI

[snakemake](https://pypi.org/project/snakemake/) · [parsl](https://pypi.org/project/parsl/)
