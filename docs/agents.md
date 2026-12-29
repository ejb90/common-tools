# Writing AGENTS.md for scientific code

An `AGENTS.md` file records project-specific instructions for contributors and coding agents. Include routine checks, scientific assumptions and limits on expensive work. This page provides a simulation example and reusable research templates.

??? example "Simulation repository instructions"

    Replace paths, commands and conventions with those used by the project.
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

Put shared guidance in the repository-root `AGENTS.md`. Add nested files only for subprojects with different requirements, and verify that the coding agent reads them. See [LLMs and coding agents](llms.md).

## Research project Markdown templates

Download the required templates and replace the bracketed prompts. Store shared
files in the project repository and private notes outside the shared Git
worktree. Keep large datasets and simulation outputs in separate storage.

[Download README.md](assets/research-templates/README.md.txt){: download="README.md" }

??? example "Project overview template"

    ```markdown
    --8<-- "docs/assets/research-templates/README.md.txt"
    ```

[Download questions.md](assets/research-templates/questions.md.txt){: download="questions.md" }

??? example "Research questions template"

    ```markdown
    --8<-- "docs/assets/research-templates/questions.md.txt"
    ```

[Download AGENTS.md](assets/research-templates/AGENTS.md.txt){: download="AGENTS.md" }

??? example "Agent instructions template"

    ```markdown
    --8<-- "docs/assets/research-templates/AGENTS.md.txt"
    ```

[Download SETUP.md](assets/research-templates/SETUP.md.txt){: download="SETUP.md" }

??? example "Local setup template"

    ```markdown
    --8<-- "docs/assets/research-templates/SETUP.md.txt"
    ```

[Download state.md](assets/research-templates/state.md.txt){: download="state.md" }

??? example "Research state template"

    ```markdown
    --8<-- "docs/assets/research-templates/state.md.txt"
    ```

[Download journal.md](assets/research-templates/journal.md.txt){: download="journal.md" }

??? example "Journal entry template"

    ```markdown
    --8<-- "docs/assets/research-templates/journal.md.txt"
    ```

[Download checkpoint.md](assets/research-templates/checkpoint.md.txt){: download="checkpoint.md" }

??? example "Research checkpoint template"

    ```markdown
    --8<-- "docs/assets/research-templates/checkpoint.md.txt"
    ```

[Download experiment.md](assets/research-templates/experiment.md.txt){: download="experiment.md" }

??? example "Experiment record template"

    ```markdown
    --8<-- "docs/assets/research-templates/experiment.md.txt"
    ```

[Download reading-note.md](assets/research-templates/reading-note.md.txt){: download="reading-note.md" }

??? example "Reading note template"

    ```markdown
    --8<-- "docs/assets/research-templates/reading-note.md.txt"
    ```

[Download finding.md](assets/research-templates/finding.md.txt){: download="finding.md" }

??? example "Shared technical finding template"

    ```markdown
    --8<-- "docs/assets/research-templates/finding.md.txt"
    ```

[Download report-outline.md](assets/research-templates/report-outline.md.txt){: download="report-outline.md" }

??? example "Technical report outline template"

    ```markdown
    --8<-- "docs/assets/research-templates/report-outline.md.txt"
    ```
