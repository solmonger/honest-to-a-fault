# arXiv LaTeX artifact

This is a new manuscript artifact derived from the verified `research/null-results-note.md`.

```bash
cd /Users/operator/Desktop/emotions-playground/.worktrees/codex-full-layer-sweep
./.venv-pytorch/bin/python results/paper_arxiv/generate_figures.py
/Applications/ChatGPT.app/Contents/Resources/plugins/openai-bundled/plugins/latex/bin/tectonic \
  --outdir tmp/pdfs/paper_arxiv results/paper_arxiv/paper_arxiv.tex
```

The figure generator reads only direct source files represented in the 37/37 verified claim ledger and writes `source_manifest.json` as a provenance check. `paper_v1` and `paper_v2` are historical and are not modified.
