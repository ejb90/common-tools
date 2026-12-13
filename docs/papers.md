# Finding papers

Start with a question narrow enough to decide whether a result applies. For example, *how do I measure the spatial order of a diffusion solver when the boundary treatment may dominate the error?*

## Where to search

| Resource | Best use | What to watch for |
| --- | --- | --- |
| [OpenAlex](https://openalex.org/) | Start a free search, filter by year or open access and [export a shortlist](https://help.openalex.org/quickstart/). | Citation counts favour older papers. Read recent work as well. |
| [Google Scholar](https://scholar.google.com/) | Use [Cited by and All versions](https://scholar.google.com/intl/en/scholar/help.html) to follow a method forward or locate an author manuscript. | Multiple versions can have different pagination or corrections. |
| [arXiv](https://arxiv.org/search/) | Find preprints and recent numerical methods before journal publication. | Record the version you read and check for a published article or replacement. |
| [OSTI](https://www.osti.gov/) | Look for technical reports with derivations, implementation notes and benchmark details. | A report and a journal article may share a title. Check authors and identifiers. |

??? info "Scopus · optional institutional access"

    [Scopus](https://www.elsevier.com/products/scopus) provides abstract and citation searches through subscribing institutions. If your library provides access, search titles, abstracts and keywords, then export the relevant records. Free Scopus Preview can check which titles are indexed. Use OpenAlex for a free literature search without a subscription.

## Follow one method through the literature

1. Search for `"method of manufactured solutions" "diffusion"`. Try `"observed order"` or `"boundary conditions"` if the first results cover too many equations.
2. Start with [Salari and Knupp's technical report](https://www.osti.gov/biblio/759450) (DOI [10.2172/759450](https://doi.org/10.2172/759450)). Read its references for the method's origins and search for later papers that cite it and use your discretisation.
3. For each candidate, record the equation, source term, boundary conditions, mesh family, time integration and error norm. Note the equation or table number that supports your claim.
4. Separate the method from the result. The report can motivate a verification procedure. Your own [convergence measurements](verification.md) establish the order achieved by your implementation.

## Keep a usable bibliography

Install [Zotero for Linux](https://www.zotero.org/support/installation) and create a collection for the study. Add the report by DOI, check author names and publication type, then [export](https://www.zotero.org/support/kb/exporting) the collection as BibTeX to `references.bib`. Keep a dated search log with the query, database, filters and reasons for excluding close matches.

Use the exported keys in your [report](reports.md). Keep the library and notes backed up alongside the [archived study](archiving.md).
