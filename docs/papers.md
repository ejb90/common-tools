# Finding papers

Use literature searches to identify methods, benchmarks and context for a simulation study. This guide covers search resources, citation tracking and bibliography management.

## Where to search

| Resource | Use case | Caveat |
| --- | --- | --- |
| [OpenAlex](https://openalex.org/) | Start a free search, filter by year or open access and [export a shortlist](https://help.openalex.org/quickstart/). | Citation counts favour older papers. Read recent work as well. |
| [Google Scholar](https://scholar.google.com/) | Use [Cited by and All versions](https://scholar.google.com/intl/en/scholar/help.html) to follow a method forward or locate an author manuscript. | Multiple versions can have different pagination or corrections. |
| [arXiv](https://arxiv.org/search/) | Find preprints and recent numerical methods before journal publication. | Record the version you read and check for a published article or replacement. |
| [OSTI](https://www.osti.gov/) | Look for technical reports with derivations, implementation notes and benchmark details. | A report and a journal article may share a title. Check authors and identifiers. |

??? info "Scopus · optional institutional access"

    [Scopus](https://www.elsevier.com/products/scopus) provides abstract and citation searches through subscribing institutions. If your library provides access, search titles, abstracts and keywords, then export the relevant records. Free Scopus Preview can check which titles are indexed. Use OpenAlex for a free literature search without a subscription.

## Follow one method through the literature

1. Search for `"method of manufactured solutions" "diffusion"`. Add terms such as `"observed order"` or `"boundary conditions"` to narrow results.
2. Start with [Salari and Knupp's technical report](https://www.osti.gov/biblio/759450) (DOI [10.2172/759450](https://doi.org/10.2172/759450)). Read its references for the method's origins and search for later papers that cite it and use your discretisation.
3. For each paper, record the equation, source term, boundary conditions, mesh family, time integration and error norm. Note the supporting equation or table.
4. Separate the method from the result. The report can motivate a verification procedure. Your own [convergence measurements](verification.md) establish the order achieved by your implementation.

## Keep a usable bibliography

Create a study collection in [Zotero](https://www.zotero.org/support/installation). Add papers by DOI, verify author names and publication type, and [export](https://www.zotero.org/support/kb/exporting) the collection as BibTeX to `references.bib`. Record the date, query, database, filters and exclusion reasons in a search log.

Use the exported keys in your [report](reports.md). Keep the library and notes backed up alongside the [archived study](archiving.md).

## Notes apps

Reference managers store citations and PDFs. Notes apps store searchable reading notes, methods and project links. Select an app that supports note export and the required storage and sync model.

| App | Use case | Guide |
| --- | --- | --- |
| [Zettlr](https://www.zettlr.com/) | Write linked Markdown notes for papers and research projects, with academic citation support. | [Zettlr documentation](https://docs.zettlr.com/en/) |
| [Joplin](https://joplinapp.org/) | Organise notebooks and searchable notes using Markdown or a rich text editor. | [Joplin help](https://joplinapp.org/help/) |
| [Obsidian](https://obsidian.md/) | Keep a local Markdown knowledge base with links between notes. | [Obsidian help](https://obsidian.md/help/obsidian) |

Keep citation records in Zotero or another reference manager and link citation keys or DOIs from notes. Store shared project notes with the repository and private notes outside shared worktrees.
