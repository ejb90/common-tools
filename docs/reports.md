# Scientific reports

This page compares report tools and explains how to manage citations and present simulation results for review.

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [LaTeX with TeX Live](https://www.latex-project.org/get/) | <span class="tool-badge tool-typeset">Typesetting</span> | Write a thesis or paper with equations, cross-references and publisher templates. Build with `latexmk -pdf report.tex`. | [latexmk](https://ctan.org/pkg/latexmk) · [LaTeX project](https://www.latex-project.org/help/documentation/) |
| [Typst CLI](https://typst.app/docs/) | <span class="tool-badge tool-typeset">Typesetting</span> | Write a technical note with fast PDF previews. Install with `cargo install --locked typst-cli`; build with `typst compile report.typ`. Check journal requirements first. | [CLI reference](https://typst.app/docs/reference/cli/) · [Typst packages](https://typst.app/universe/) |
| [Quarto](https://quarto.org/docs/) | <span class="tool-badge tool-typeset">Typesetting</span> | Build a report from Markdown, plots and computed tables. Keep solver execution separate so rebuilding the report stays quick. Run `quarto render report.qmd --to html`. | [Citations](https://quarto.org/docs/authoring/citations.html) · [Get started](https://quarto.org/docs/get-started/) |

## Reference management and bibliography files

Manage publication details in a reference manager, then export a bibliography file for the report. The [Finding papers guide](papers.md#research-notes-and-references) covers Zotero, BibTeX export and citation-key checks. Keep the bibliography file, report source and style file together so the references can be rebuilt.

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [BibTeX](https://ctan.org/pkg/bibtex) and [BibLaTeX](https://ctan.org/pkg/biblatex) | <span class="tool-badge tool-format">Bibliography format</span> | Store references in `.bib` files with citation keys. LaTeX templates may require a particular backend; Typst and Quarto also read `.bib` references. | [Biber](https://ctan.org/pkg/biber) |
| [CSL](https://citationstyles.org/) | <span class="tool-badge tool-style">Citation style</span> | Apply a consistent citation and bibliography style in supported Quarto or Typst workflows. | [Zotero styles](https://www.zotero.org/styles) · [CSL styles repository](https://github.com/citation-style-language/styles) |
| [Zotero](https://www.zotero.org/support/installation) | <span class="tool-badge tool-reference">Reference manager</span> | Collect and verify citation records, organise papers and export selected records for a report. | [Exporting](https://www.zotero.org/support/kb/exporting) · [Better BibTeX](https://retorque.re/zotero-better-bibtex/) |

Check imported metadata, DOI, author list and publication version before submission. Use the journal or institution template when it specifies a citation backend or style.

## Make the result reviewable

For the [diffusion example](verification.md), define the error norm and comparison time. Report mesh spacing, timestep and error for each run, along with observed order. State how temporal error was limited.

A caption such as *Maximum absolute temperature error at dimensionless time 0.05 for three uniform meshes* tells the reader what was measured. Give dimensional quantities units, identify any fitted slopes and label illustrative data explicitly.

Keep the figure script, source table, case IDs, bibliography and report source together. [Archive](archiving.md) rendered output and HTML assets for access without rebuilding the environment.
