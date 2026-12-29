# Workflow tools

This page compares Slurm arrays and workflow engines for independent cases and multi-stage simulation pipelines. It also outlines a pilot before scaling a workflow.

## Choosing a tool

| Use case | Tool or resource | Guidance |
| --- | --- | --- |
| Run the same solver on 200 input decks | [Slurm job arrays](https://slurm.schedmd.com/job_array.html) | One submission can limit concurrency with `--array=0-199%10`. Each task starts with the same resource request, so split cases with very different memory needs. |
| Run and extend a shared model catalogue | [UCNS3D with common-workflows](ucns3d/workflows.md) | A suite runs the same workflow per model and publishes results for QA. |
| Build meshes, solve cases and regenerate selected plots | [Snakemake](https://snakemake.readthedocs.io/en/stable/) | Rules describe the files each stage needs and produces. Include configuration files as inputs so changes can trigger the right rebuilds. |
| Run a pipeline of command-line tools on several clusters | [Nextflow](https://docs.seqera.io/nextflow/executor) | Executors let sites configure how processes run. Check each site's queue settings, storage visibility and software environment before moving a pipeline. |
| Use Python to choose the next cases from previous results | [Parsl](https://parsl.readthedocs.io/en/stable/) | Python functions can submit dependent work and consume futures. Plan where the driver runs and how to recover its decisions after an interruption. |

## A pilot before scaling up

Run three cases with a shared mesh and comparison plot. Interrupt and resume one solve, then change only the plotting code. Check rerun tasks and plot membership. A partial output from a failed solve tests completion checks.

Map each case ID to its inputs, software revision and output directory in a manifest. For Slurm arrays, map the task index to a row; job start order is not fixed.
