# arXiv upload checklist

## Identity and rights

- [x] Author name: Eshaan Prasad Mathakari
- [x] Affiliation: Independent Researcher
- [x] Email: eshaan.mathakari@gmail.com
- [x] ORCID: 0009-0005-0598-5405
- [x] EXL non-contribution statement included
- [x] Funding statement: "No external funding."
- [x] CC BY 4.0 statement included in the paper
- [ ] During arXiv submission, select the matching CC BY 4.0 license; arXiv licenses are irrevocable

## Metadata

- [x] Recommended title finalized
- [x] Final abstract matches the LaTeX abstract
- [x] Primary category: `cs.LG`
- [x] Cross-list: `cs.CL`
- [ ] Copy title and abstract from `SUBMISSION-NOTE.md` into the arXiv form
- [ ] Add any desired comments, e.g. page and figure count, after checking the final PDF

## Author-review placeholders

- [x] Acknowledgments set to "None." (2026-07-30)
- [x] Data/code availability set to https://github.com/solmonger/honest-to-a-fault (2026-07-30)
- [ ] Confirm that public artifacts do not expose credentials, private data, model caches, or internal tooling

## Scientific claims

- [x] Paper says B--F--Q only
- [x] No B--F--Q--C claim
- [x] No scaling-law claim
- [x] Geometry described as "operationally untestable"
- [x] Geometry not described as empirically falsified
- [x] Pressure-conditioned causal gating described as "refuted"
- [x] No promoted toolkit claim
- [x] No portability claim from the single Llama reference cell
- [x] Every scientific quantitative claim checked against the 37/37 ledger

## Source-package hygiene

- [x] Source archive contains one `.tex`, one `.bib`, one `.bbl`, and five figure PDFs
- [x] No generated paper PDF inside the source archive
- [x] No logs, caches, `.aux`, `.blg`, `.out`, or `.synctex` files (`.bbl` is included deliberately; current arXiv processing supports bibliography processing and uses the matching uploaded `.bbl` when present.)
- [x] No result directories or model artifacts
- [x] No hidden files
- [x] No figure-generator script or internal toolkit/oracle
- [x] Archive contents and SHA-256 recorded in `submission-manifest.json`

## Build and visual checks

- [x] Figures regenerated from `generate_figures.py` without inference
- [x] LaTeX compiled end-to-end with tectonic
- [x] All five standalone figures visually inspected
- [x] Final PDF pages visually inspected
- [x] References rendered and checked for unresolved citations
- [x] PDF metadata and page count recorded in `submission-manifest.json`

## Upload sequence

1. Resolve the two author-review placeholders.
2. Upload the `.tar.gz` source archive, not the local build directory.
3. Confirm arXiv detects TeX and compiles the same PDF.
4. Inspect arXiv's generated PDF page by page, especially all figures and references.
5. Set primary category `cs.LG` and cross-list `cs.CL`.
6. Select CC BY 4.0.
7. Verify author spelling, email, ORCID, title, abstract, and comments.
8. Preview once more before final submission.
