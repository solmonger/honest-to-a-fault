# arXiv LaTeX artifact

This is a new manuscript artifact derived from the verified `research/null-results-note.md`.

From the repository root:

```bash
python3 results/paper_arxiv/generate_figures.py
tectonic --outdir tmp/pdfs/paper_arxiv results/paper_arxiv/paper_arxiv.tex
```

The figure generator reads only direct source files represented in the 37/37 verified claim ledger and writes `source_manifest.json` as a provenance check. `paper_v1` and `paper_v2` are historical and are not modified.

The source archive includes the matching `.bbl`; current arXiv processing supports bibliography processing and uses that uploaded `.bbl` when present.
