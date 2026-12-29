# Finding papers

Use literature searches to identify methods, benchmarks and context for a simulation study. This guide covers search resources, citation tracking and bibliography management.

## Where to search

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [OpenAlex](https://openalex.org/) | <span class="tool-badge tool-search">Literature search</span> | Search papers and filter by year or open access. Citation counts favour older work, so include recent papers in the review. | [Quickstart](https://help.openalex.org/quickstart/) |
| [Google Scholar](https://scholar.google.com/) | <span class="tool-badge tool-search">Literature search</span> | Follow a method through “Cited by” results or locate author manuscripts. Compare versions because pagination and corrections can differ. | [Search help](https://scholar.google.com/intl/en/scholar/help.html) |
| [arXiv](https://arxiv.org/search/) | <span class="tool-badge tool-repository">Research repository</span> | Find preprints and recent numerical methods before journal publication. Record the version and check for a published article or replacement. | [About arXiv](https://info.arxiv.org/about/index.html) |
| [OSTI](https://www.osti.gov/) | <span class="tool-badge tool-repository">Research repository</span> | Find technical reports with derivations, implementation notes and benchmark details. Check authors and identifiers when a report and article share a title. | [OSTI search](https://www.osti.gov/search) |

??? info "Scopus · optional institutional access"

    [Scopus](https://www.elsevier.com/products/scopus) provides abstract and citation searches through subscribing institutions. If your library provides access, search titles, abstracts and keywords, then export the relevant records. Free Scopus Preview can check which titles are indexed. Use OpenAlex for a free literature search without a subscription.

??? example "Trace a method through the literature"

    1. Search for `"method of manufactured solutions" "diffusion"`. Add terms such as `"observed order"` or `"boundary conditions"` to narrow results.
    2. Start with [Salari and Knupp's technical report](https://www.osti.gov/biblio/759450) (DOI [10.2172/759450](https://doi.org/10.2172/759450)). Read its references for the method's origins and search for later papers that cite it and use your discretisation.
    3. For each paper, record the equation, source term, boundary conditions, mesh family, time integration and error norm. Note the supporting equation or table.
    4. Separate the method from the result. The report can motivate a verification procedure. Your own [convergence measurements](verification.md) establish the order achieved by your implementation.

??? example "Keep a usable bibliography"

    Create a study collection in [Zotero](https://www.zotero.org/support/installation). Add papers by DOI, verify author names and publication type, and [export](https://www.zotero.org/support/kb/exporting) the collection as BibTeX to `references.bib`. Record the date, query, database, filters and exclusion reasons in a search log.

    Use the exported keys in your [report](reports.md). Keep the library and notes backed up alongside the [archived study](archiving.md).

## Research notes and references

Reference managers store citations and PDFs. Notes apps store searchable reading notes, methods and project links. Select tools that support export and the required storage and sync model.

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [Zotero](https://www.zotero.org/support/installation) | <span class="tool-badge tool-reference">Reference manager</span> | Store citation records and PDFs, then export a bibliography for reports. | [Exporting](https://www.zotero.org/support/kb/exporting) · [Zotero guide](https://www.zotero.org/support/) |
| [Zettlr](https://www.zettlr.com/) | <span class="tool-badge tool-notes">Research notes</span> | Write linked Markdown notes for papers and projects with academic citation support. | [Documentation](https://docs.zettlr.com/en/) |
| [Joplin](https://joplinapp.org/) | <span class="tool-badge tool-notes">Research notes</span> | Organise notebooks and searchable notes using Markdown or a rich text editor. | [Help](https://joplinapp.org/help/) |
| [Obsidian](https://obsidian.md/) | <span class="tool-badge tool-notes">Research notes</span> | Keep a local Markdown knowledge base with links between notes. | [Help](https://obsidian.md/help/obsidian) |

Keep citation records in Zotero or another reference manager and link citation keys or DOIs from notes. Store shared project notes with the repository and private notes outside shared worktrees.
