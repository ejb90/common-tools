# Useful PBS commands

This reference covers batch submission, queue status, job details and cancellation with PBS. PBS Professional and OpenPBS differ in some options and resource names; follow the cluster's documentation for local settings.

Official documentation: [PBS Professional User's Guide](https://help.altair.com/2024.1.0/PBS%20Professional/PBSUserGuide2024.1.pdf) · [OpenPBS `qsub`](https://github.com/openpbs/openpbs/blob/master/doc/man1/qsub.1B) · [OpenPBS `qstat`](https://github.com/openpbs/openpbs/blob/master/doc/man1/qstat.1B)

| Use case | Command | Purpose |
| --- | --- | --- |
| Submit a batch job | `qsub job.pbs` | Submit a script and return a job ID. |
| List your jobs | `qstat -u "$USER"` | Show queued and running jobs for the user. |
| Inspect a job | `qstat -f JOB_ID` | Show the full job record, including resource requests. |
| Cancel a job | `qdel JOB_ID` | Remove a queued or running job. |
| Request an interactive allocation | `qsub -I` | Start an interactive job when resources become available. |

??? example "Submit a PBS batch job"

    This PBS Professional script requests one node with eight CPUs and 32 GB of memory for up to 30 minutes. Resource names and output paths are site-dependent.
    ```bash
    #!/bin/bash
    #PBS -N solver-case
    #PBS -l select=1:ncpus=8:mpiprocs=8:mem=32gb
    #PBS -l walltime=00:30:00
    #PBS -j oe

    cd "$PBS_O_WORKDIR"
    ./solver case.in
    ```

    Save as `job.pbs` and submit with `qsub job.pbs`. Use the returned job ID with `qstat` or `qdel`.

See [HPC user guidance](etiquette.md) for shared-system practices.
