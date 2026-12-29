# HPC guides

HPC sites differ in schedulers, software environments, storage policies and compute nodes. Consult local documentation first, then use these references for common tasks.

| Use case | Resource | Guidance |
| --- | --- | --- |
| Run a first job | [Slurm quick start](https://slurm.schedmd.com/quickstart.html) | Submit a small job with `sbatch` and inspect it with `squeue`. |
| Choose ranks and threads | [ARCHER2 job examples](https://docs.archer2.ac.uk/user-guide/scheduler/) | Compare MPI and hybrid MPI/OpenMP layouts; adapt counts, launch commands and partitions to the target site. |
| Run a parameter sweep | [Slurm job arrays](https://slurm.schedmd.com/job_array.html) | Assign one array index per independent case. Group cases with similar resource requirements. |
| Investigate slow output | [NERSC I/O resources](https://docs.nersc.gov/performance/io/) | Measure checkpoint time and file counts before changing storage layout. Tuning is site-specific. |

See [workflow tools](workflows.md) to compare arrays and workflow engines, and [HPC user guidance](etiquette.md) for login hosts, array limits and resource requests.
