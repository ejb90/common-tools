# common-tools

[Read the scientific modelling and HPC guide](https://ejb90.github.io/common-tools/) or browse the [project directory](docs/index.md).

## Preview and build

With [uv](https://docs.astral.sh/uv/) installed, run `uv run --locked mkdocs serve` and open <http://127.0.0.1:8017/>. Use `uv run --locked mkdocs build --strict` for a static site in `site/`.

## Contributing

Edit the Markdown in `docs/` and register new pages in `mkdocs.yml`. Give each recommendation a modelling use case, a link to upstream documentation and one practical limitation. The guide builds independently of the project checkouts.

[GitHub Actions](.github/workflows/pages.yml) builds pull requests and publishes successful builds from `main` to GitHub Pages.
