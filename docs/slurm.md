# Useful Slurm commands

Replace `123456` with your job ID. If a job has disappeared from `squeue`, go straight to [job history](#what-happened-to-my-job).

## Submit and monitor

| Task | Command |
| --- | --- |
| List partitions, time limits and node states | `sinfo -s` |
| Check a Bash script for syntax errors without running it | `bash -n run.sh` |
| Ask the scheduler for an estimate without submitting | `sbatch --test-only run.sh` |
| Submit the script and record the returned ID | `sbatch run.sh` |
| See my queued and running jobs | `squeue -u "$USER"` |
| Show the predicted start for a pending job, if available | `squeue --start -j 123456` |
| Find the working directory, output paths and resource requests | `scontrol show job 123456` |
| Run analysis only after the solver exits successfully | `sbatch --dependency=afterok:123456 analyse.sh` |

For a short interactive session, use `srun --nodes=1 --ntasks=1 --cpus-per-task=2 --time=00:15:00 --pty bash -i` from a login node where permitted. Add the account and partition required by your site. Run `hostname` to check where you landed and `exit` when finished.

## Why is my job pending?

```bash
squeue -u "$USER" -o "%.18i %.20j %.10T %.10M %.10l %R"
```

The columns show job ID, name, state, elapsed time, time limit and either the pending reason or allocated nodes. Common [pending reasons](https://slurm.schedmd.com/job_reason_codes.html) include the following.

- **Priority** — Higher priority jobs are ahead of yours. Resubmitting may lose accrued waiting time.
- **Resources** — The requested resources are unavailable. Check whether your node count, memory and wall time match what the case needs.
- **Dependency** — A prerequisite has yet to be satisfied. Check the parent job's state and exit code.

## What happened to my job?

On sites with accounting enabled, inspect both the allocation and its steps.

```bash
sacct -j 123456 --format=JobID,JobName,State,ExitCode,Elapsed,Timelimit,AllocCPUS,MaxRSS
```

| State | Next step |
| --- | --- |
| `TIMEOUT` | Compare elapsed time with the limit. Find the last complete checkpoint before restarting. |
| `OUT_OF_MEMORY` | Inspect step memory and rank placement. `MaxRSS` is the maximum reported for one task in a step. |
| `FAILED` | Read the first error in the [solver log](bash.md). The two parts of `ExitCode` are exit status and signal. |
| `COMPLETED` | Check that the result reached the intended physical time and contains the expected fields. |

## Manage a sweep

For 100 independent cases, limit the array to eight simultaneous tasks. The script must use `SLURM_ARRAY_TASK_ID` to select each input and give it a separate results directory.

```bash
sbatch --array=0-99%8 --output=slurm-%A_%a.out run.sh
```

If the returned array ID is `123456`, task 17 writes to `slurm-123456_17.out`. Use `squeue -r -j 123456` to list tasks individually.

**Check the ID before cancelling.** `scancel 123456_17` cancels just task 17. `scancel 123456` cancels the whole array, including running tasks. For a standalone job, use its own job ID.

[Submission](https://slurm.schedmd.com/sbatch.html) · [Queue](https://slurm.schedmd.com/squeue.html) · [Accounting](https://slurm.schedmd.com/sacct.html) · [Arrays](https://slurm.schedmd.com/job_array.html) · [Cancellation](https://slurm.schedmd.com/scancel.html)
