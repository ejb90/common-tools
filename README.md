<p align="center">
  <img src="docs/assets/logo.svg" width="72" height="72" alt="common-tools logo">
</p>

# common-tools

[![Tests and coverage](https://github.com/ejb90/common-tools/actions/workflows/test.yml/badge.svg)](https://github.com/ejb90/common-tools/actions/workflows/test.yml)
[![Documentation](https://github.com/ejb90/common-tools/actions/workflows/pages.yml/badge.svg)](https://ejb90.github.io/common-tools/)

This repository builds the Common Tools documentation hub for scientific modelling and HPC. It brings the suite together with practical guides to simulations, reproducibility, research and development.

The [UCNS3D single-bubble example](examples/ucns3d-single-bubble/README.md) connects
workflow execution, archiving, analysis storage and QA ingestion, with equivalent
Python and YAML specifications and a synthetic integration mode.

Part of the [Common Tools suite](https://ejb90.github.io/common-tools/).

## Quick start

Install [uv](https://docs.astral.sh/uv/) and use Python 3.12.

```sh
uv sync --locked
uv run --locked mkdocs serve
```

Open <http://127.0.0.1:8017/> to preview the site.

## Documentation

[Read the documentation](https://ejb90.github.io/common-tools/)

[Project directory](https://ejb90.github.io/common-tools/) · [HPC guides](https://ejb90.github.io/common-tools/hpc/)

## Development

Run the documentation build and checks from the repository root.

```sh
uv run --locked mkdocs build --strict
```

## Contributing

See the [contributing guide](CONTRIBUTING.md).

## Licence

Released under the [MIT licence](LICENSE.md).
