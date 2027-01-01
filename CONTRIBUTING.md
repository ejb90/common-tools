# Contributing

The Common Tools suite includes [common-tools](https://ejb90.github.io/common-tools/) · [common-analysis](https://ejb90.github.io/common-analysis/) · [common-models](https://ejb90.github.io/common-models/) · [common-qa](https://ejb90.github.io/common-qa/) · [common-workflows](https://github.com/ejb90/common-workflows). Each repository can be developed independently.

## Getting started

Clone the repository you want to change and install [uv](https://docs.astral.sh/uv/). Check its README and project configuration for the supported Python versions and optional dependencies. Use the checked-in lockfile.

## Documentation

Edit Markdown under `docs/` and update `mkdocs.yml` when adding a page. Use MkDocs Material, descriptive links, and runnable examples where practical. Keep the home page focused on the project and link it to the suite.

Build the documentation before opening a pull request. Use the command for the repository you are editing.

| Repository | Strict build |
| --- | --- |
| common-tools | `uv run --locked mkdocs build --strict` |
| common-analysis | `uv run --locked --group docs --extra plot mkdocs build --strict` |
| common-models | `uv run --locked --extra docs --extra cad --extra chemistry mkdocs build --strict` |
| common-qa | `uv run --locked --extra docs --extra web mkdocs build --strict` |
| common-workflows | `uv run --locked --group docs mkdocs build --strict` |

GitHub Actions builds documentation on pull requests and deploys successful builds from `main` to GitHub Pages. Configure the repository's Pages source to **GitHub Actions** if it is not already enabled.

## Code and tests

Follow the repository's existing conventions and development guide. Add focused tests for behaviour changes and run the checks in its README and CI workflows. Keep examples and API documentation in sync with the implementation. Clearly identify experimental features and any validation still outstanding.

## Pull requests

Describe the change, its motivation and the checks you ran. Include relevant limitations and update the changelog when the project maintains one.

## Suite configuration

The Common Tools repositories use MIT licence metadata and a checked-in `LICENSE.md`.
Use Python 3.12 for local development and test Python 3.12, 3.13 and 3.14 in CI.
Projects with dependency limits should declare them in `requires-python` and
retain dedicated integration checks.

Use `uv` and commit `uv.lock` with dependency or Python changes. The standard
GitHub Actions layout uses `test.yml` for quality, test and package checks,
and `pages.yml` for strict documentation builds and deployment from `main`.
Documentation-only repositories omit package builds. Keep specialised release
and integration workflows separate. Upload JUnit and coverage reports per
Python version.
