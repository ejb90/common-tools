# Profiling simulations on Linux

A run takes 40 minutes. Does the solver need attention, or is the postprocessor reading the same fields repeatedly? Time input, computation, checkpoints and analysis separately before choosing a profiler.

## Establish a baseline

1. Pick a case that reproduces the slow phase and fits in a short compute allocation. Keep a copy of the input and record the commit, build flags, node type, thread count and MPI layout.
2. Run it several times without a profiler. Report the median wall time and range. Keep cold starts separate from runs that benefit from cached files.
3. For MPI, compare the slowest rank's elapsed time with the median for each phase. A rank spending time waiting at a collective may have finished its work early.

## Choose a profiler

All four tools are free and run on Linux. Substitute your own script, binary and case names in the examples. Use a fresh output directory for each run.

| Question | Tool | What to inspect |
| --- | --- | --- |
| Where does the Python reader spend time? | [py-spy on PyPI](https://pypi.org/project/py-spy/) | Wide stacks in the SVG account for many samples. Width includes calls made by that function. |
| Which allocations coincide with peak memory? | [Memray on PyPI](https://pypi.org/project/memray/) | Compare the [allocation flame graph](https://bloomberg.github.io/memray/flamegraph.html) for one timestep and ten. Look for arrays retained across steps. |
| Which Rust functions dominate CPU time? | [flamegraph for Cargo](https://github.com/flamegraph-rs/flamegraph) | Profile the optimised binary. Include debug symbols in the release profile to make stacks easier to read. |
| Did a compiled kernel use fewer instructions? | [Linux perf stat](https://man7.org/linux/man-pages/man1/perf-stat.1.html) | Compare instructions, cycles and elapsed time for identical work on the same CPU model. |

### Python analysis

Install the profilers in the analysis environment. Capture time and memory separately so the instrumentation for one measurement does not distort the other.

```bash
python -m pip install py-spy memray
py-spy record -o reader.svg -- python analyse.py case.h5
memray run -o allocations.bin analyse.py case.h5
memray flamegraph allocations.bin
```

### Rust and native code

```bash
cargo install flamegraph
cargo flamegraph --bin solver -- cases/small.toml
perf stat -r 5 -- ./target/release/solver cases/small.toml
```

The last command runs the solver five times. Use a case that can run repeatedly without reusing checkpoints or overwriting valuable results. Both Rust flame graphs and hardware counters depend on access to Linux perf events. If the cluster restricts access, ask which profiler the site supports or keep the phase timings.

## Check the improvement

Repeat the unprofiled baseline with one change. If a reader took 60 seconds of a 600-second run, halving reader time would save 30 seconds overall, assuming no overlap. Compare that estimate with the measured end-to-end time and check the numerical outputs before keeping the change.
