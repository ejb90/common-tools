# How to be a good HPC user

A job that fits on one node can still slow down an entire cluster if every rank opens thousands of files. Think about the shared services your job uses as well as the cores you reserve.

Quick references · [Slurm commands](slurm.md) · [Bash commands](bash.md)

## Before you submit

- **Use the right host.** Edit scripts and submit jobs on the login node. Use an interactive allocation for a debugger, a large notebook or a trial solve. Follow the site's rules for builds, remote IDEs and transfers. [NERSC's job guide](https://docs.nersc.gov/jobs/) shows one site's split.
- **Request what you can use.** On a node with 64 physical cores, eight MPI ranks with eight OpenMP threads each can occupy all 64. Check thread binding and whether a threaded maths library starts another pool inside each rank.
- **Try one case first.** Check the paths, partition, account, free space, file quota and expected completion time. Make sure each array task writes to its own directory.

## While the campaign runs

| Shared resource | A considerate default |
| --- | --- |
| Scheduler | Use a [job array](workflows.md) with a concurrency cap. Avoid a loop that submits thousands of jobs or queries the queue every second. |
| Filesystem | Stage repeated small reads to node-local storage where available. Copy essential results back before the allocation ends. Stagger checkpoints if many jobs start together. |
| Network | Use the site's transfer nodes for large copies. Prepare environments once before launching the array. |
| Compute nodes | Cancel your own stalled jobs and release idle interactive sessions. Check why a task failed before resubmitting the array. |

## Learn from the last job

On a Slurm site with accounting enabled, substitute your job ID in this [sacct](https://slurm.schedmd.com/sacct.html) query.

```bash
sacct -j 123456 --format=JobID,State,ExitCode,Elapsed,AllocCPUS,MaxRSS
```

Look at the job steps as well as the allocation. `MaxRSS` is the largest reported resident memory of a single task in a step. It does not give total node memory. Check the site's memory report before resizing the next job.

If the job timed out, compare the last successful checkpoint with the wall limit. If performance has fallen, [profile a short case](profiling.md). When contacting support, include the job ID, time, node list, first error and a minimal reproducer.

[Archive the results](archiving.md) and confirm you can restore them before clearing scratch. Leave shared inputs in place while other jobs still depend on them.
