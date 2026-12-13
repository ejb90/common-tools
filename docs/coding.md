# Coding tools

## Python analysis

- [Ruff](https://docs.astral.sh/ruff/) handles linting and formatting. Put project rules in `pyproject.toml` so editors and CI agree. Keep large formatting changes separate from changes to numerical methods.
- [pytest parametrization](https://docs.pytest.org/en/stable/how-to/parametrize.html) runs one check across several cases. For a unit conversion, include zero, a typical value and a different unit scale. Give each case an informative name so a failed check identifies the input.

### Choose one Python type checker

- [ty](https://docs.astral.sh/ty/) is a good starting point for fast feedback while editing. With ty installed in the project environment, run `uv run ty check` from the project root. Try it on a reader that sometimes returns missing data and check how callers handle `None`.
- [mypy](https://mypy.readthedocs.io/en/stable/getting_started.html) suits projects with existing mypy settings or plugins. For a gradual rollout, check one annotated package first and tighten the rules as coverage grows.

Use the same checker in development and CI. A type checker can flag a missing array. Two arrays with identical types can still use different units or axis orders, so check those assumptions at the file boundary.

## Repositories and deployment

- [gitconductor](https://gitconductor.readthedocs.io/en/latest/) helps teams managing a solver, input generators and readers across nested GitLab groups. Inspect the group tree and repository status before applying a change across projects. See the [repository](https://github.com/ejb90/gitconductor) for setup.
- [module-manager](https://module-manager.readthedocs.io/en/latest/) publishes versioned command-line tools through GNU environment modules on Linux clusters. Use it when several users need the same postprocessor and older versions must remain available for repeat runs. The [repository](https://github.com/ejb90/module-manager) explains the installation and modulefile directories.

## Compiled solvers

- [CMake presets](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html) make build options visible in review. Share debug and optimised configurations in `CMakePresets.json`. Keep local compiler paths in an untracked `CMakeUserPresets.json`.
- [clang-tidy](https://clang.llvm.org/extra/clang-tidy/) checks C++ code using the compiler options from a compilation database. Start with a small set of checks for likely bugs. Missing include paths or build definitions can make diagnostics misleading.

## A useful first numerical check

Pick a tiny case with a known answer. For a conservative transport solver in a closed domain, compare total mass before and after a few steps. Document the units and justify the tolerance. This check can catch a conservation error even when the plot looks plausible.

## Packages on PyPI

Install module-manager using the distribution name `env-module-manager`.

[ruff](https://pypi.org/project/ruff/) · [pytest](https://pypi.org/project/pytest/) · [ty](https://pypi.org/project/ty/) · [mypy](https://pypi.org/project/mypy/) · [gitconductor](https://pypi.org/project/gitconductor/) · [env-module-manager](https://pypi.org/project/env-module-manager/)
