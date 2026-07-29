# Null-results manuscript traceability report

## Outcome

The hardening pass traces the manuscript's quantitative statements to raw result JSON, frozen preregistrations, executable no-inference audit output, runtime manifests, and content-addressed bundle manifests. `research/figure-traceability.json` contains the machine-readable ledger. Every entry is verified; there are no pending values.

## Material corrections

1. **Qualification scope:** `research/step16-protocol-deviations.md` records that the intended distribution-valued control language was not implemented. Each selected layer has one matched-random seed at dose 0.080, and `classify_onset` does not require `random_control_null` when populating `bidirectional_doses`. The manuscript therefore reports behavior--fidelity--coherence frontiers and presents controls as sensitivity analyses; it does not claim a fully control-qualified envelope.
2. **Layer coverage:** every residual layer was screened at 0.080, but full ladders were run at three selected confirmation layers and higher extensions only at the behavior-best layer. The manuscript no longer describes this as a complete dose ladder at every layer.
3. **14B frontier:** the earlier 0.031-at-layer-24 value is wrong. `results/step16_layer_sweep/14b/metrics.json` shows layer 27 passing behavior, fidelity, and coherence at 0.031, 0.080, and the top tested rung 0.125. The manuscript now reports 0.125 at layer 27 and marks the endpoint right-censored.
4. **14B active constraint:** because no rung above 0.125 was evaluated at the winning layer, the raw artifact does not locate a terminating gate. The prior “coherence-bound 14B” label was removed rather than replaced with another unsupported single-gate label.
5. **First-failure gates:** the first observed failing rung is multi-gate at 4B (coherence and behavior) and 8B (coherence and fidelity). At 32B, behavior and fidelity fail while coherence survives. The manuscript reports all observed failures rather than selecting one gate for a cleaner scale narrative.
6. **Random controls:** the draft's “isotropic random directions are flat” sentence is contradicted by `results/step21_phaseB/norm_control.json`; random-fleet burden distributions increase with dose. The sentence was removed. The verified concept-panel result is only that honesty's trend score, 0.9200, lies inside the non-honesty interval [0.9000, 0.9533].
7. **Bundle counts:** manifest payload counts exclude the manifest itself. Matched rescue has 52 covered payloads and 53 directory files including `manifest.json`; pressure gating has 502 covered payloads and 503 directory files including `manifest.json`. The manuscript now states both conventions.

## Verified headline results

- Observed Qwen3 behavior--fidelity--coherence frontier rungs: 4B 0.031 at L24; 8B 0.080 at L21; 14B 0.125 at L27; 32B 0.125 at L49.
- Published-feature out-of-scale Spearman: probe gap 0.175/0.216 versus relative depth 0.443/0.478 on 14B/32B.
- Geometry alignment separation: 0.04119/0.03987/0.01763 against the 0.25 gate. The re-executed no-inference audit returns 4B recoverable ceiling lower bounds 0.04347/0.04181.
- Pressure gating: all seven table rows reproduce `results/pressure_conditioned_causal_gating/verdict.json`; criteria 3, 5, 6, and 7 fail in both model cells.
- Preregistration SHA-256 values and both manifest SHA-256 values match hashes recomputed from file bytes.

## Replay integrity

The audit parsed the result JSON with the scrubbed repository PyTorch environment and executed `geometry_feasibility_audit.py` without loading a model. Filesystem counts, manifest entry counts, and SHA-256 values were recomputed directly. Pre-existing result-cache modifications and untracked cache directories were not edited or staged.

## Scope retained

The manuscript makes no positive mechanistic claim. Causal-control geometry is described as operationally untestable under the registered matched design, not false. Pressure-conditioned gating is refuted. The envelope is descriptive and contract-specific; qualified doses exist; one Llama cell is not treated as a second-family pattern; and the read-side result is limited to the evaluated diagnostics and ranking design.
