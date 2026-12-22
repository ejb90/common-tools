# Model baseline

Two synthetic models share a common-workflows suite, with a project report
after each solve and a final comparison across the suite. The
[deployment guide](https://ejb90.github.io/common-tools/model-baseline/)
covers local execution, publishing the assets, and loading the versioned module.
The [guide source](../../docs/model-baseline.md) has the same commands.

For a local run from this directory with `common-workflows` already installed:

```bash
export MODEL_BASELINE_ROOT="$PWD"
export PATH="$PWD/scripts:$PATH"
scratch=$(mktemp -d)
run-baseline --dry-run --compact
run-baseline --directory "$scratch/run"
cat "$scratch/run/work/study/compare/total.txt"
```

Expected total is `1000`.

## TODO

- [ ] Add a Linux container smoke test with GNU Environment Modules, `uv`, and
  `env-module-manager`. Deploy a pinned common-workflows build with this
  manifest, load `model-baseline/0.1.0` in a fresh shell, and run from outside
  the example checkout. Check that the model reports contain `200` and `800`
  and the comparison contains `1000`.
