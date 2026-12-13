# HPC guides

Start with your cluster's own guide. Check where to run calculations, which account to charge and when scratch files expire. Then use the references below for the task at hand.

| Task | Where to start | What to look for |
| --- | --- | --- |
| Run a first job | [Slurm quick start](https://slurm.schedmd.com/quickstart.html) | Follow a small job from submission with `sbatch` to inspection with `squeue`. These commands apply to Slurm clusters. |
| Choose ranks and threads | [ARCHER2 job examples](https://docs.archer2.ac.uk/user-guide/scheduler/) | Compare MPI and hybrid MPI/OpenMP scripts. Adapt core counts, launch commands and partition names to your machine. |
| Run a parameter sweep | [Slurm job arrays](https://slurm.schedmd.com/job_array.html) | Use one array index per independent case. Group cases with similar memory and time requirements together. |
| Investigate slow output | [NERSC I/O resources](https://docs.nersc.gov/performance/io/) | Measure time spent writing checkpoints and count files per rank before changing the storage layout. Filesystem tuning depends on the site. |

See [workflow tools](workflows.md) for a comparison of arrays and workflow engines.

For day-to-day decisions about login hosts, array limits and resource requests, see [How to be a good HPC user](etiquette.md).
