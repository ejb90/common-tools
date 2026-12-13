# Useful Bash commands

These examples use Bash and common Linux utilities. Run them from a case directory and replace the example filenames with your own. For a Slurm job, [find the log path](slurm.md) with `scontrol show job 123456`.

## Get your bearings

| Task | Command |
| --- | --- |
| Show the current directory and host | `pwd` and `hostname` |
| Return to the previous directory | `cd -` |
| List files newest first, with readable sizes | `ls -lht` |
| Find every solver executable on your path | `type -a solver` |
| Show the thread count or a fallback if unset | `echo "${OMP_NUM_THREADS:-unset}"` |
| Check a batch script's Bash syntax | `bash -n run.sh` |

Use **Ctrl+R** to search command history and **Tab** to complete a path. Quote variables such as `"$case_dir"` to keep paths containing spaces together.

## Read a solver log

| Task | Command |
| --- | --- |
| Watch the latest lines as they arrive | `tail -n 30 -f solver.log` |
| Read a large log interactively | `less solver.log` |
| Find the first error with surrounding lines | `grep -in -m 1 -C 3 -e error -e fatal -e "out of memory" solver.log` |
| Compare the inputs for two runs | `diff -u baseline.in candidate.in` |

In `less`, type `/residual` and press Enter to search. Use `n` for the next match, `G` for the end and `q` to quit. **Ctrl+C** stops `tail -f` while the batch job continues.

??? example "Keep a live log without losing the solver exit status"

    Inside a compute allocation, use Bash's `pipefail` option so a successful `tee` cannot hide a solver failure. Use a fresh log filename for each attempt.

    ```bash
    set -o pipefail
    ./solver case.in 2>&1 | tee solver.log
    ```

    `2>&1` combines standard error and standard output. If a batch script runs more commands afterwards, handle a failed pipeline immediately so the scheduler receives the failure.

## Inspect output and storage

```bash
df -h .
df -i .
du -h --max-depth=1 results | sort -h
find results -type f -name '*.vtu' -size +1G -print
```

The first two commands report filesystem space and inode usage. Your personal quota may be lower. The last two walk the results tree, so narrow the path before using them on a [shared filesystem](etiquette.md).

## Find cases that need attention

For a sweep with one directory per case, list missing or empty summaries. The `-s` check only establishes that a file has contents. [Check the final time](campaign.md) before counting a run as successful.

```bash
for case_dir in results/case-*/; do
    [[ -d "$case_dir" ]] || continue
    [[ -s "${case_dir}summary.csv" ]] || printf '%s\n' "$case_dir"
done
```

For a quick look at a simple two-column file containing `time_s,pressure_pa` and a header, print the last five samples in seconds and kPa.

```bash
awk -F, 'NR > 1 {print $1, $2 / 1000}' probes.csv | tail -n 5
```

Use a [CSV reader](python-data.md) for quoted fields, embedded commas or missing values.

[Bash manual](https://www.gnu.org/software/bash/manual/bash.html) · [GNU Coreutils](https://www.gnu.org/software/coreutils/manual/coreutils.html) · [GNU grep](https://www.gnu.org/software/grep/manual/grep.html)
