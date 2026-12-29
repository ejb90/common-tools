# Scientific reports

This page compares local report tools and outlines how to present methods, results and supporting evidence for review.

| Local Linux tool | Use case | Build command |
| --- | --- | --- |
| [LaTeX with TeX Live](https://www.latex-project.org/get/) | A thesis or paper with equations, cross-references and publisher templates. [latexmk](https://ctan.org/pkg/latexmk) handles the repeated compilation steps. | `latexmk -pdf report.tex` |
| [Typst CLI](https://github.com/typst/typst) | A short technical note with fast PDF previews. Check the submission format before adopting it for a journal. Install with `cargo install --locked typst-cli`. | `typst compile report.typ` |
| [Quarto](https://quarto.org/docs/authoring/citations.html) | A browsable report combining Markdown, plots and computed tables. Keep solver execution separate so a rebuild stays cheap. | `quarto render report.qmd --to html` |

## Cite a method and report your own result

Save the [Zotero bibliography](papers.md) as `references.bib` beside the report. Replace `salari2000` with the citation key for the source. The examples cite the method and leave space for measured errors.

=== "LaTeX"

    Save as `report.tex`. This example uses BibTeX. Follow the journal template if it specifies a different bibliography backend.

    ```latex
    \documentclass{article}
    \begin{document}
    \section{Spatial convergence}
    We used the method of manufactured solutions~\cite{salari2000}.
    For successive mesh spacings $h$ and $h/2$, we estimated
    \[
      p = \log_2(E_h/E_{h/2}).
    \]
    \bibliographystyle{plain}
    \bibliography{references}
    \end{document}
    ```

=== "Typst"

    Save as `report.typ`. The [bibliography function](https://typst.app/docs/reference/model/bibliography/) reads the same BibTeX file.

    ```typst
    = Spatial convergence
    We used the method of manufactured solutions @salari2000.
    We halved the mesh spacing between successive runs.

    #bibliography("references.bib")
    ```

=== "Quarto"

    Save as `report.qmd`. Quarto resolves the citation when rendering the document.

    ```markdown
    ---
    title: Spatial convergence
    bibliography: references.bib
    ---

    We used the method of manufactured solutions [@salari2000].
    We halved the mesh spacing between successive runs.

    ## References
    ```

## Make the result reviewable

For the [diffusion example](verification.md), define the error norm and comparison time. Report mesh spacing, timestep and error for each run, along with observed order. State how temporal error was limited.

A caption such as *Maximum absolute temperature error at dimensionless time 0.05 for three uniform meshes* tells the reader what was measured. Give dimensional quantities units, identify any fitted slopes and label illustrative data explicitly.

Keep the figure script, source table, case IDs, bibliography and report source together. [Archive](archiving.md) rendered output and HTML assets for access without rebuilding the environment.
