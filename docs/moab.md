# Useful Moab commands

This reference covers queue inspection, job diagnostics and start estimates with Moab Workload Manager. Moab may schedule jobs submitted through a resource manager such as PBS, or accept direct submissions through `msub` when enabled by the site.

Official documentation: [Moab end-user commands](https://docs.adaptivecomputing.com/mwm/7-0-4/Content/topics/moabCommands/user-cmds.html) · [`showq`](https://docs.adaptivecomputing.com/mwm/7-0/Content/commands/showq.html) · [`checkjob`](https://docs.adaptivecomputing.com/mwm/7-1-1/Content/commands/checkjob.html) · [`msub`](https://docs.adaptivecomputing.com/mwm/7-0-4/Content/commands/msub.html) · [`mjobctl`](https://docs.adaptivecomputing.com/mwm/7-2-10/Content/commands/mjobctl.html) · [`showstart`](https://docs.adaptivecomputing.com/mwm/7-0/Content/commands/showstart.html)

| Use case | Command | Purpose |
| --- | --- | --- |
| List scheduled jobs | `showq` | Display active, eligible and blocked jobs in scheduler order. |
| List blocked jobs | `showq -b` | Show jobs blocked from scheduling. |
| Inspect a job | `checkjob JOB_ID` | Show job state, requirements and diagnostic information. |
| Estimate a start time | `showstart JOB_ID` | Estimate a start time from current scheduler conditions. |
| Submit directly to Moab | `msub job.pbs` | Submit when direct Moab submission is enabled at the site. |
| Cancel a job | `mjobctl -c JOB_ID` | Cancel a job managed by Moab. |

When Moab schedules PBS jobs, PBS may remain the supported interface for submission and cancellation. Use the site's documented commands and job IDs.

??? example "Inspect a blocked job and its start estimate"

    ```bash
    checkjob 12345
    showstart 12345
    ```

    `checkjob` reports state and diagnostic details. `showstart` estimates a start time; scheduler conditions can change, so the estimate is not a guarantee.

See [PBS commands](pbs.md) for PBS job-manager operations.
