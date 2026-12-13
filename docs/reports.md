# Scientific reports

Choose the output your reader needs first. If a journal supplies a LaTeX class, start with that template. For a weekly simulation update, a short HTML report with linked figures may be easier to review.

| Local Linux tool | Good fit | Build command |
| --- | --- | --- |
| [LaTeX with TeX Live](https://www.latex-project.org/get/) | A thesis or paper with equations, cross-references and publisher templates. [latexmk](https://ctan.org/pkg/latexmk) handles the repeated compilation steps. | `latexmk -pdf report.tex` |
| [Typst CLI](https://github.com/typst/typst) | A short technical note with fast PDF previews. Check the submission format before adopting it for a journal. Install with `cargo install --locked typst-cli`. | `typst compile report.typ` |
| [Quarto](https://quarto.org/docs/authoring/citations.html) | A browsable report combining Markdown, plots and computed tables. Keep solver execution separate so a rebuild stays cheap. | `quarto render report.qmd --to html` |

## Cite a method and report your own result

Save [the bibliography exported from Zotero](papers.md) as `references.bib` beside the report. Replace `salari2000` below with the actual citation key. Each example cites the method and leaves room for your measured errors.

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

For the [diffusion example](verification.md), define the error norm, state the comparison time and list the mesh spacing, timestep and error in each row. Show the observed order for each pair of meshes. Describe how you checked that temporal error was small enough.

A caption such as *Maximum absolute temperature error at dimensionless time 0.05 for three uniform meshes* tells the reader what was measured. Give dimensional quantities units, identify any fitted slopes and label illustrative data explicitly.

Keep the figure script, source table, case IDs, bibliography and report source together. [Archive](archiving.md) the rendered output too, including any accompanying HTML assets, so a reader can open it without rebuilding the environment.
