# Writing AGENTS.md for scientific code

Use [AGENTS.md](https://agents.md/) for instructions a contributor needs before changing the code. Include the smallest useful check, the scientific assumptions it protects and the boundaries around expensive work. Link to longer explanations in the project documentation.

## Example for a simulation repository

Adapt the paths, commands and conventions to your project before copying this example.

```markdown
# Solver contributor notes

## Local checks

- Install the project with `uv sync --locked`.
- Run `uv run pytest tests/test_conservation.py` for the small closed-domain case.
- Report the largest mass error and the tolerance used when changing fluxes.

## Scientific conventions

- Store pressure in Pa and time in seconds. Convert units at input and output.
- Explain any tolerance change using a convergence study or error estimate.
- Keep reference outputs in `tests/reference/` separate from generated runs.

## Cluster work

- Use the small local case by default. Ask before submitting paid cluster jobs.
- Write new results to a fresh run directory. Preserve existing checkpoints.
```

## Where to put it

Keep shared guidance at the repository root. If a solver and a plotting package need different instructions, check how your agent discovers nested files. For example, [Codex documents its lookup order](https://developers.openai.com/codex/guides/agents-md/) from the project root to the working directory.
