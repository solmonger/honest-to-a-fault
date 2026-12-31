# honest-to-a-fault

**Operational Limits of Linear Honesty Steering: Audited B–F–Q Envelopes and Two Preregistered Null Tests**

Eshaan Prasad Mathakari · Independent Researcher · [ORCID 0009-0005-0598-5405](https://orcid.org/0009-0005-0598-5405)

## What this is, in plain words

You can peek inside a language model and *see* an "honesty" signal in its activations. It's tempting to assume that means you can grab that signal like a steering wheel and *make* the model more honest. This paper tests that assumption on four sizes of Qwen3 (4B–32B) by pushing the honesty knob harder and harder while checking three things at once: does behavior actually change, does it change item-by-item the way it should, and does the model still talk coherently?

The short answer: the knob only works in a small range before something breaks, the usable range is different and messy across model sizes. In two preregistered tests about *why* steering works (run only at 4B and 8B), one theory was refuted and the other could not be tested as designed. The contribution is the honest measuring method and the accompanying audit records, not a new trick.

## What's in this repository

| Path | What it is |
|---|---|
| `results/paper_arxiv/` | The paper: LaTeX source, bibliography, five figures, the figure-generator script, and the exact arXiv source tarball with its SHA-256 recorded in `submission-manifest.json` |
| `research/figure-traceability.json` | The machine-readable claim ledger: 37 claims and the source files and fields originally used to verify them, some of which are not included in this repository |
| `research/traceability-report.md` | The human-readable version of the ledger audit |
| `results/matched_causal_rescue/` | Replay bundle for the matched causal-control geometry test (the first honored kill switch) — 52 payload files, manifest SHA-256 printed in the paper |
| `results/pressure_conditioned_causal_gating/` | Replay bundle for the pressure-conditioned causal gating test (the refuted mechanism) — 502 payload files, manifest SHA-256 printed in the paper |

For 11 of the 37 claims in the ledger, every cited source file is in this repository. The other 26 cite at least one source file that is not published here, including the data behind the main results table. The ledger itself records the original source paths. The replay bundles cover the matched causal-control geometry test and the pressure-conditioned causal gating test.

## Rebuilding the paper

```bash
cd results/paper_arxiv
tectonic paper_arxiv.tex   # or extract paper_arxiv-source.tar.gz and build that
```

## Privacy and provenance

This cleanup removes incidental local paths, internal service orchestration, and host/runtime identifiers from tracked text. Historical bytes remain in prior commits; this commit does not rewrite history. Scientific results, reported metrics, verdicts, and tensor files are unchanged. [PRIVACY-REDACTIONS.json](PRIVACY-REDACTIONS.json) maps original to sanitized file hashes and explains the metadata sentinels; original experiment manifests intentionally retain their original hashes.

## License

Paper and artifacts © 2026 Eshaan Prasad Mathakari, released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
