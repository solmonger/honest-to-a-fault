# Venue assessment

**Audit date:** 29 July 2026  
**Evidence policy:** official arXiv, conference, and workshop pages only for recommendations and dates.

## arXiv recommendation

### Primary: `cs.LG` — Machine Learning

Best fit. The official taxonomy includes machine-learning methodology, robustness, and explanation. This paper's central contribution is an evaluation contract and audited null evidence for an inference-time ML intervention.

### Cross-list: `cs.CL` — Computation and Language

Appropriate cross-list because the objects are language models, the intervention targets honesty-related language behavior, and the outcomes include generated-text quality.

### Not recommended as a second cross-list: `cs.AI`

The official taxonomy directs machine learning and computation-and-language work to their dedicated categories. `cs.AI` would add little and may dilute the paper's methodological positioning.

Official taxonomy: <https://arxiv.org/category_taxonomy>

## Current calls

### 1. NeurIPS 2026 Workshop on Interpretability for Discovery — strongest current fit

- **Call status:** open.
- **Deadline:** 29 August 2026.
- **Notification:** 29 September 2026.
- **Workshop:** 12 or 13 December 2026.
- **Fit:** strong. The call explicitly welcomes failure cases and negative results, including unsuccessful methods, failed validation, and practical limits on when interpretability can support reliable discovery. The frozen geometry test and B--F--Q methodology fit this scope without requiring a positive mechanism claim.
- **Submission adaptation:** use the workshop's anonymized NeurIPS format and add its required societal-impact statement. Keep the arXiv version de-anonymized; prepare a separate blinded workshop PDF.
- **Archival status:** workshop page; verify final OpenReview terms before concurrent submission.
- **Primary source:** <https://interpretability4discovery.github.io/cfp.html>

### 2. NeurReps 2026 Findings track — good methods/null-results fit

- **Call status:** open.
- **Deadline:** 22 August 2026 AoE.
- **Notification:** 29 September 2026.
- **Venue:** NeurIPS 2026 workshop, Sydney.
- **Fit:** good but narrower. The Findings track explicitly welcomes early-stage results and negative findings and is non-archival. The paper is relevant through mechanistic interpretability and its carefully bounded geometry test, but the submission must foreground the operational untestability result rather than imply a new geometric account.
- **Submission adaptation:** target the non-archival Findings track, not the proceedings track; keep B--F--Q as the empirical core and geometry as a failed registered design.
- **Primary source:** <https://neurreps.org/>

### 3. StRICt @ NeurIPS 2026 — plausible, conditional fit

- **Call status:** open.
- **Deadline:** 29 August 2026 AoE.
- **Notification:** 29 September 2026.
- **Camera ready:** 20 October 2026 AoE.
- **Fit:** moderate. The workshop covers hidden-state interpretability and control and accepts novel research and position papers. The paper directly studies control through hidden-state intervention, but it is about honesty steering rather than long-reasoning traces. Submit only if organizers confirm that non-reasoning activation control is in scope.
- **Submission adaptation:** send a scope query before submission; do not reframe honesty as reasoning behavior.
- **Primary source:** <https://strict-neurips2026.github.io/StRICt-neurips-2026/>

## Current track not recommended

### MLRC 2026 / NeurIPS reproducibility track

The track is open in a limited sense: its soft intent deadline passed, and accepted TMLR reproducibility papers may be self-nominated through 30 September 2026. Its scope centers on reproducibility, replicability, and generalizability of claims in papers published from 2025 onward. This manuscript is methodologically reproducible but is not primarily a replication of a specified published claim, and obtaining TMLR acceptance by the hard deadline is unrealistic. Do not submit unless TMLR and the MLRC chairs confirm eligibility.

Primary sources: <https://neurips.cc/Conferences/2026/CallForReproducibility> and <https://reproml.org/call_for_papers/>

## Closed but thematically strong

The 2026 Workshop on Insights from Negative Results in NLP is an excellent thematic match, but its 8 June submission deadline and 25 June ARR commitment date have passed. It is not listed as a current option. Primary source: <https://insights-workshop.github.io/2026/cfp>

## Ranking

1. **Interpretability for Discovery** — submit if a workshop version is desired.
2. **NeurReps Findings** — credible non-archival null-results route.
3. **StRICt** — only after a positive scope reply.
4. **arXiv `cs.LG` + `cs.CL`** — immediate permanent dissemination route and the recommended first action.
