# Useful Slurm commands

This reference covers Slurm submission, monitoring, accounting and array commands. Replace sample job IDs and paths with values from the allocation.

Official documentation: [Slurm quick start](https://slurm.schedmd.com/quickstart.html) · [sbatch](https://slurm.schedmd.com/sbatch.html) · [squeue](https://slurm.schedmd.com/squeue.html) · [sacct](https://slurm.schedmd.com/sacct.html)

## Submit and monitor

| Use case | Command |
| --- | --- |
| Check partitions, time limits and node states | `sinfo -s` |
| Submit a batch script | `sbatch run.sh` |
| List your queued and running jobs | `squeue -u "$USER"` |
| Check the estimated start of a pending job | `squeue --start -j 123456` |
| Inspect a job's directory, output paths and resource request | `scontrol show job 123456` |
| Submit analysis after a successful solver job | `sbatch --dependency=afterok:123456 analyse.sh` |

Where permitted, start an interactive session with `srun --nodes=1 --ntasks=1 --cpus-per-task=2 --time=00:15:00 --pty bash -i`. Add site account and partition options. Use `hostname` to check the node; exit when finished.

??? example "Diagnose a pending job"

    Use `squeue` to inspect job state, elapsed time, time limit and pending reason or allocated nodes.

    ```bash
    squeue -u "$USER" -o "%.18i %.20j %.10T %.10M %.10l %R"
    ```

    Common [pending reasons](https://slurm.schedmd.com/job_reason_codes.html) include:

    - **Priority** — Higher priority jobs are ahead. Resubmitting may lose accrued waiting time.
    - **Resources** — Requested resources are unavailable. Check node count, memory and wall time.
    - **Dependency** — A prerequisite has not completed. Check its state and exit code.

??? example "Inspect a job and its steps"

    On sites with accounting enabled, inspect allocation and step state, exit code, elapsed time, time limit, CPU allocation and peak task memory.

    ```bash
    sacct -j 123456 --format=JobID,JobName,State,ExitCode,Elapsed,Timelimit,AllocCPUS,MaxRSS
    ```

    `MaxRSS` is the maximum reported resident memory for one task in a step, not total node memory.

    | State | Next check |
    | --- | --- |
    | `TIMEOUT` | Compare elapsed time with the limit and find the last complete checkpoint. |
    | `OUT_OF_MEMORY` | Inspect step memory and rank placement. |
    | `FAILED` | Read the first error in the [solver log](bash.md). `ExitCode` gives status and signal. |
    | `COMPLETED` | Confirm the final physical time and expected fields. |

??? example "Submit a job array"

    For 100 independent cases, limit the array to eight simultaneous tasks. Use `SLURM_ARRAY_TASK_ID` to select inputs and assign separate output directories.

    ```bash
    sbatch --array=0-99%8 --output=slurm-%A_%a.out run.sh
    ```

    For array ID `123456`, task 17 writes to `slurm-123456_17.out`. Use `squeue -r -j 123456` to list tasks individually.

    **Check the ID before cancelling.** `scancel 123456_17` cancels task 17; `scancel 123456` cancels the whole array. For a standalone job, use its job ID.
