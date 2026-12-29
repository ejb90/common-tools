# How to be a good HPC user

Cluster users share schedulers, storage and network services. This guide covers resource requests, job monitoring and post-run checks.

Command references: [Slurm](slurm.md), [PBS](pbs.md), [Moab](moab.md) and [Bash](bash.md).

## Before you submit

- **Use the appropriate host.** Edit and submit from the login node. Use an interactive allocation for debugging, notebooks or trial runs. Follow site rules for builds, remote IDEs and transfers. [NERSC's job guide](https://docs.nersc.gov/jobs/) describes one site's policy.
- **Match resources to the job.** Eight MPI ranks with eight OpenMP threads use 64 cores. Check thread binding and nested thread pools from math libraries.
- **Test one case.** Verify paths, partition, account, storage limits and expected runtime. Give each array task a separate output directory.

## While the campaign runs

| Shared resource | A considerate default |
| --- | --- |
| Scheduler | Use a [job array](workflows.md) with a concurrency cap. Avoid mass submission loops and frequent queue polling. |
| Filesystem | Stage repeated small reads to node-local storage when available. Copy results back before allocation ends and stagger checkpoints. |
| Network | Use site transfer nodes for large copies. Prepare environments before launching arrays. |
| Compute nodes | Cancel stalled jobs and release idle interactive sessions. Diagnose failures before resubmitting. |

??? example "Review Slurm job accounting"

    On Slurm sites with accounting enabled, inspect allocation and step state, elapsed time, CPU allocation and peak task memory with `sacct`.

    ```bash
    sacct -j 123456 --format=JobID,State,ExitCode,Elapsed,AllocCPUS,MaxRSS
    ```

    Replace `123456` with the job ID. `MaxRSS` is the largest reported resident memory for one task in a step, not total node memory. Check the site's memory report before changing the next request.

    For timeouts, compare the last successful checkpoint with the wall limit. For performance regressions, [profile a short case](profiling.md). Support requests should include the job ID, time, node list, first error and a minimal reproducer.

[Archive the results](archiving.md) and verify the restore before clearing scratch. Retain shared inputs until dependent jobs finish.
