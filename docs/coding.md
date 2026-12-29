# Coding tools

These tools support Python testing, repository management and compiled solver development, including checks for programming errors and numerical regressions.

## Python analysis

- [Ruff](https://docs.astral.sh/ruff/) — linting and formatting
- [pytest](https://docs.pytest.org/en/stable/) — automated testing
    - [pytest-xdist](https://pytest-xdist.readthedocs.io/en/stable/) — run independent tests across multiple CPUs with `pytest -n auto`.
    - [pytest-cov](https://pytest-cov.readthedocs.io/en/stable/) — measure test coverage with `pytest --cov`.
    - [pytest-timeout](https://pypi.org/project/pytest-timeout/) — stop tests that exceed a configured time limit.
    - [pytest-regressions](https://pytest-regressions.readthedocs.io/en/latest/) — compare outputs against saved reference data.
- [ty](https://docs.astral.sh/ty/) — static type checking

## Runtime validation with Pydantic

[Pydantic](https://pydantic.dev/docs/validation/latest/get-started/) defines typed models that validate and serialise structured data such as solver settings, run manifests and command-line configuration. It can also generate JSON Schema for external tools. Use explicit validators for domain rules such as valid units or mutually compatible options; type validation alone does not establish that a scientific input is physically meaningful.

## Repositories and deployment

- [gitconductor](https://gitconductor.readthedocs.io/en/latest/) manages solvers, input generators and readers across nested GitLab groups. Review the group tree and repository status before applying cross-project changes. See the [repository](https://github.com/ejb90/gitconductor) for setup.
- [module-manager](https://module-manager.readthedocs.io/en/latest/) publishes versioned command-line tools through GNU environment modules on Linux clusters. It supports shared postprocessors and repeatable access to older versions. See the [repository](https://github.com/ejb90/module-manager) for installation details.

## Compiled solvers

- [CMake presets](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html) make build options visible in review. Share debug and optimised configurations in `CMakePresets.json`. Keep local compiler paths in an untracked `CMakeUserPresets.json`.
- [clang-tidy](https://clang.llvm.org/extra/clang-tidy/) checks C++ code using options from a compilation database. Begin with checks for likely bugs. Missing include paths or build definitions can produce misleading diagnostics.

## A useful first numerical check

For a conservative transport solver in a closed domain, compare total mass before and after a few steps. Record units and justify the tolerance. This can detect conservation errors that plots may not show.

## Git

Git records, reviews and shares source changes. The [Git documentation](https://git-scm.com/docs) is a command reference; the [Pro Git book](https://git-scm.com/book/en/v2) covers everyday use and collaboration. See the [Git cheat sheet](https://git-scm.com/cheat-sheet) for common commands.

## Git remotes

Git remotes store or mirror repositories outside the working copy. GitHub and GitLab provide collaboration tools; Codeberg is a community-hosted Forgejo instance, and Forgejo can also be self-hosted.

| Service | Use case | Documentation |
| --- | --- | --- |
| [GitHub](https://github.com/) | Public and private repositories with pull requests, issues and hosted CI. | [GitHub Docs](https://docs.github.com/en/get-started) |
| [GitLab](https://gitlab.com/) | Repositories with merge requests and integrated CI/CD, including self-managed installations. | [GitLab Docs](https://docs.gitlab.com/) |
| [Codeberg](https://codeberg.org/) / [Forgejo](https://forgejo.org/) | Community-hosted or self-hosted Git repositories using a free-software forge. | [Codeberg Docs](https://docs.codeberg.org/) · [Forgejo Docs](https://forgejo.org/docs/latest/) |
