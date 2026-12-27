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

Keep shared guidance at the repository root. If a solver and a plotting package need different instructions, check how your agent discovers nested files. See [LLMs and coding agents](llms.md) for a worked example using a diffusion solver.

## Research project Markdown templates

Download the files you need and replace the bracketed prompts. Put shared files
in the project repository and private files in a sibling notebook outside the
shared Git worktree. Keep large datasets and simulation outputs in separate
storage. In Codex, opencode or Cline, point the assistant to `AGENTS.md` at the
start of the session. Provide private context only when needed.

### Project overview

[Download README.md](assets/research-templates/README.md.txt){: download="README.md" }

```markdown
--8<-- "docs/assets/research-templates/README.md.txt"
```

### Research questions

[Download questions.md](assets/research-templates/questions.md.txt){: download="questions.md" }

```markdown
--8<-- "docs/assets/research-templates/questions.md.txt"
```

### Agent instructions

[Download AGENTS.md](assets/research-templates/AGENTS.md.txt){: download="AGENTS.md" }

```markdown
--8<-- "docs/assets/research-templates/AGENTS.md.txt"
```

### Local setup

[Download SETUP.md](assets/research-templates/SETUP.md.txt){: download="SETUP.md" }

```markdown
--8<-- "docs/assets/research-templates/SETUP.md.txt"
```

### Current research state

[Download state.md](assets/research-templates/state.md.txt){: download="state.md" }

```markdown
--8<-- "docs/assets/research-templates/state.md.txt"
```

### Journal entry

[Download journal.md](assets/research-templates/journal.md.txt){: download="journal.md" }

```markdown
--8<-- "docs/assets/research-templates/journal.md.txt"
```

### Research checkpoint

[Download checkpoint.md](assets/research-templates/checkpoint.md.txt){: download="checkpoint.md" }

```markdown
--8<-- "docs/assets/research-templates/checkpoint.md.txt"
```

### Experiment record

[Download experiment.md](assets/research-templates/experiment.md.txt){: download="experiment.md" }

```markdown
--8<-- "docs/assets/research-templates/experiment.md.txt"
```

### Reading note

[Download reading-note.md](assets/research-templates/reading-note.md.txt){: download="reading-note.md" }

```markdown
--8<-- "docs/assets/research-templates/reading-note.md.txt"
```

### Shared technical finding

[Download finding.md](assets/research-templates/finding.md.txt){: download="finding.md" }

```markdown
--8<-- "docs/assets/research-templates/finding.md.txt"
```

### Technical report outline

[Download report-outline.md](assets/research-templates/report-outline.md.txt){: download="report-outline.md" }

```markdown
--8<-- "docs/assets/research-templates/report-outline.md.txt"
```
