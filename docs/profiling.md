# Profiling simulations on Linux

Profiling separates input, computation, checkpoint and post-processing costs to identify runtime bottlenecks. This guide covers baselines, profiler selection and measurement of changes.

## Establish a baseline

1. Select a short case that reproduces the slow phase. Record inputs, commit, build flags, node type, thread count and MPI layout.
2. Run several unprofiled trials. Report median wall time and range; separate cold starts from cache-warmed runs.
3. For MPI, compare the slowest rank's elapsed time with the median for each phase. Time at a collective may indicate load imbalance.

## Choose a profiler

The tools below run on Linux. Replace sample script, binary and case names as needed. Use a new output directory for each run.

| Use case | Tool | What to inspect |
| --- | --- | --- |
| Use case | Tool | What to inspect |
| --- | --- | --- |
| Find slow Python functions | [py-spy](https://pypi.org/project/py-spy/) | Wide SVG stacks represent more samples, including calls made by the function. |
| Identify allocations associated with peak memory | [Memray](https://pypi.org/project/memray/) | Compare [allocation flame graphs](https://bloomberg.github.io/memray/flamegraph.html) for one and ten timesteps. |
| Find CPU-heavy Rust functions | [flamegraph for Cargo](https://github.com/flamegraph-rs/flamegraph) | Profile the optimised binary with debug symbols enabled. |
| Compare instructions and cycles | [Linux perf stat](https://man7.org/linux/man-pages/man1/perf-stat.1.html) | Measure identical work on the same CPU model. |

??? example "Profile Python analysis"

    Install the profilers in the analysis environment. Measure time and memory separately to avoid instrumentation effects.

    ```bash
    python -m pip install py-spy memray
    py-spy record -o reader.svg -- python analyse.py case.h5
    memray run -o allocations.bin analyse.py case.h5
    memray flamegraph allocations.bin
    ```

??? example "Profile Rust and native code"

    Install `flamegraph` with Cargo. The final command runs the solver five times; use a case that does not reuse checkpoints or overwrite results. Flame graphs and hardware counters require Linux perf events.

    ```bash
    cargo install flamegraph
    cargo flamegraph --bin solver -- cases/small.toml
    perf stat -r 5 -- ./target/release/solver cases/small.toml
    ```

The final command runs the solver five times. Use a case that does not reuse checkpoints or overwrite results. Flame graphs and hardware counters require Linux perf events; if access is restricted, use a site-supported profiler or phase timings.

## Check the improvement

Repeat the unprofiled baseline after one change. If reading takes 60 seconds of a 600-second run, halving reader time saves at most 30 seconds without overlap. Compare the estimate with end-to-end measurements and verify numerical outputs.
