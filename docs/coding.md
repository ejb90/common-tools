# Coding tools

## Python analysis

- [Ruff](https://docs.astral.sh/ruff/) — linting and formatting
- [pytest](https://docs.pytest.org/en/stable/) — automated testing
- [pytest-regressions](https://pytest-regressions.readthedocs.io/en/latest/) — comparing outputs against saved reference data
- [ty](https://docs.astral.sh/ty/) — static type checking
- [mypy](https://mypy.readthedocs.io/en/stable/) — static type checking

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

[ruff](https://pypi.org/project/ruff/) · [pytest](https://pypi.org/project/pytest/) · [pytest-regressions](https://pypi.org/project/pytest-regressions/) · [ty](https://pypi.org/project/ty/) · [mypy](https://pypi.org/project/mypy/) · [gitconductor](https://pypi.org/project/gitconductor/) · [env-module-manager](https://pypi.org/project/env-module-manager/)
