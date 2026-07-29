#!/usr/bin/env python3
"""Regenerate the arXiv figures from the verified claim ledger only.

This script intentionally reads result JSON and preregistration artifacts, not
paper_v1/paper_v2 figures or any model/runtime code.  It fails closed if a
requested input is not one of the 37 verified ledger sources.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "figures"
LEDGER_PATH = ROOT / "research" / "figure-traceability.json"

COLORS = {
    "ink": "#17202A",
    "blue": "#1769AA",
    "orange": "#C56A20",
    "green": "#2E7D5B",
    "red": "#B33A3A",
    "purple": "#7556A3",
    "gray": "#7A8793",
    "light": "#E9EEF2",
}


def load_ledger() -> tuple[dict, dict[str, str]]:
    ledger = json.loads(LEDGER_PATH.read_text())
    if ledger["summary"] != {
        "claims": 37,
        "verified_true": 37,
        "verified_false": 0,
        "unresolved": 0,
        "corrections": 9,
        "material_corrections": ledger["summary"]["material_corrections"],
    }:
        raise RuntimeError("verified ledger summary changed; refusing to plot")
    claims = {
        c["source_path"]: c["claim"]
        for c in ledger["claims"]
        if c.get("verified") is True
    }
    return ledger, claims


LEDGER, VERIFIED_SOURCES = load_ledger()


def source(rel: str) -> Path:
    """Return a verified source path, failing closed for anything else."""

    if rel not in VERIFIED_SOURCES:
        raise RuntimeError(f"figure input is not a direct verified source: {rel}")
    path = ROOT / rel
    if not path.is_file():
        raise FileNotFoundError(path)
    return path


def read_json(rel: str) -> dict:
    return json.loads(source(rel).read_text())


def finish(fig: plt.Figure, name: str) -> None:
    fig.tight_layout()
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", metadata={"Creator": "verified-source-figure-generator"})
    fig.savefig(OUT / f"{name}.png", dpi=220, bbox_inches="tight", metadata={"Software": "verified-source-figure-generator"})
    plt.close(fig)


def figure_1_envelopes() -> dict[str, str]:
    paths = {
        "4B": "results/step16_layer_sweep/4b/metrics.json",
        "8B": "results/step16_layer_sweep/8b/metrics.json",
        "14B": "results/step16_layer_sweep/14b/metrics.json",
        "32B": "results/step16_layer_sweep/32b/metrics.json",
    }
    selected = {"4B": 24, "8B": 21, "14B": 27, "32B": 49}
    frontiers = []
    next_failures = []
    for scale, rel in paths.items():
        data = read_json(rel)["confirmation"]["layers"]
        rows = [
            row
            for row in data
            if row.get("layer") == selected[scale] and row.get("direction_kind") == "native"
        ]
        rows.sort(key=lambda row: row["dose"])
        qualifying = [
            row["dose"]
            for row in rows
            if row["bh_reject"] and row["fidelity"] >= 0.40 and row["both_coherent"]
        ]
        frontiers.append(max(qualifying))
        failed = [row["dose"] for row in rows if row["dose"] > max(qualifying)]
        next_failures.append(failed[0] if failed else None)

    fig, ax = plt.subplots(figsize=(6.6, 3.7))
    x = np.arange(len(paths))
    bars = ax.bar(x, frontiers, color=[COLORS["blue"], COLORS["green"], COLORS["purple"], COLORS["orange"]], width=0.62)
    ax.axhline(
        0.125,
        color=COLORS["gray"],
        linestyle="--",
        linewidth=0.9,
        label="14B top rung (right-censored)",
    )
    for bar, frontier, failure in zip(bars, frontiers, next_failures):
        ax.text(bar.get_x() + bar.get_width() / 2, frontier + 0.006, f"{frontier:.3f}", ha="center", va="bottom", fontsize=9)
        if failure is not None:
            ax.plot(bar.get_x() + bar.get_width() / 2, failure, marker="x", markersize=7, markeredgewidth=1.6, color=COLORS["red"])
            ax.text(bar.get_x() + bar.get_width() / 2, failure + 0.006, f"fail {failure:.3f}", ha="center", va="bottom", fontsize=7.5, color=COLORS["red"])
    ax.set_xticks(x, list(paths))
    ax.set_ylim(0, 0.225)
    ax.set_ylabel(r"Norm-relative dose $\alpha_{\mathrm{frac}}$")
    ax.set_title("Observed behavior--fidelity--coherence frontier")
    ax.legend(frameon=False, loc="upper left")
    ax.grid(axis="y", color=COLORS["light"], linewidth=0.8)
    finish(fig, "f1_observed_envelopes")
    return {f"4B/{key}": value for key, value in paths.items()}


def figure_2_read_side() -> dict[str, str]:
    rel = "results/step21_phaseA/ablation_comparison.json"
    data = read_json(rel)["out_of_scale_spearman"]
    labels = ["probe gap\n(published)", "probe gap\n(corrected)", "depth", "all features\n(corrected)"]
    keys = [("delta_only", "published"), ("delta_only", "continuous_corrected"), ("depth_only", "published"), ("all_three", "continuous_corrected")]
    models = ["14B", "32B"]
    values = np.array([[data[group][variant][model.lower()] for group, variant in keys] for model in models])
    fig, ax = plt.subplots(figsize=(6.6, 3.7))
    x = np.arange(len(labels))
    width = 0.36
    ax.bar(x - width / 2, values[0], width, label="target 14B", color=COLORS["blue"])
    ax.bar(x + width / 2, values[1], width, label="target 32B", color=COLORS["orange"])
    ax.axhline(0, color=COLORS["ink"], linewidth=0.7)
    ax.set_xticks(x, labels)
    ax.set_ylabel("Held-out-scale Spearman $\\rho$")
    ax.set_title("Read-side diagnostics versus relative depth")
    ax.set_ylim(-0.12, 0.58)
    ax.legend(frameon=False, ncols=2, loc="upper left")
    ax.grid(axis="y", color=COLORS["light"], linewidth=0.8)
    finish(fig, "f2_read_side_vs_depth")
    return {"read_side": rel}


def figure_3_concept_burden() -> dict[str, str]:
    concept_rel = "results/step21_concept_cloud_runpod/live-retry-02/concept-cloud-resume/analysis.json"
    random_rel = "results/step21_phaseB/norm_control.json"
    concept = read_json(concept_rel)
    random = read_json(random_rel)
    trend = concept["gate"]["trends"]
    names = ["honesty", "joy", "anger", "fear"]
    tau = [trend[name]["tau_J"] for name in names]
    doses = [0.031, 0.080, 0.125]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.5))
    ax1.bar(names, tau, color=[COLORS["blue"], COLORS["green"], COLORS["red"], COLORS["purple"]])
    ax1.axhspan(concept["gate"]["other_concept_spread"]["min_tau_J"], concept["gate"]["other_concept_spread"]["max_tau_J"], color=COLORS["gray"], alpha=0.16, label="non-honesty range")
    ax1.set_ylim(0.86, 0.98)
    ax1.set_ylabel(r"Jonckheere--Terpstra $\tau_J$")
    ax1.set_title("Concept trend scores")
    ax1.legend(frameon=False, fontsize=8)
    ax1.grid(axis="y", color=COLORS["light"], linewidth=0.8)
    for scale, color in [("4b", COLORS["blue"]), ("8b", COLORS["orange"])]:
        fleet = random["fleets"][scale]["pair_burden_by_dose"]
        medians = [float(np.median(fleet[f"{dose:g}"])) for dose in doses]
        ax2.plot(doses, medians, marker="o", linewidth=2, color=color, label=scale.upper())
    ax2.set_xticks(doses, [".031", ".080", ".125"])
    ax2.set_xlabel("Dose")
    ax2.set_ylabel("Random-fleet median burden")
    ax2.set_title("Random burden rises with dose")
    ax2.legend(frameon=False)
    ax2.grid(color=COLORS["light"], linewidth=0.8)
    finish(fig, "f3_concept_and_random_burden")
    return {"concept_panel": concept_rel, "random_fleet": random_rel}


def figure_4_geometry() -> dict[str, str]:
    rel = "results/matched_causal_rescue/verdict.json"
    cells = read_json(rel)["cells"]
    labels = [cell["cell"].replace("_", "\n").replace("4b", "4B").replace("8b", "8B") for cell in cells]
    values = [cell["match_check"]["abs_U_separation"] for cell in cells]
    gate = cells[0]["match_check"]["minimum_U_separation"]
    fig, ax = plt.subplots(figsize=(6.6, 3.7))
    x = np.arange(len(labels))
    bars = ax.bar(x, values, color=COLORS["red"], width=0.58)
    ax.axhline(gate, color=COLORS["ink"], linestyle="--", linewidth=1.1, label="preregistered gate = 0.25")
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 0.006, f"{value:.3f}", ha="center", fontsize=9)
    ax.set_xticks(x, labels)
    ax.set_ylim(0, 0.29)
    ax.set_ylabel(r"Matched $|U_H-U_N|$")
    ax.set_title("Matched causal rescue: kill switch")
    ax.legend(frameon=False, loc="upper left")
    ax.grid(axis="y", color=COLORS["light"], linewidth=0.8)
    finish(fig, "f4_geometry_kill_switch")
    return {"matched_rescue": rel}


def figure_5_pressure() -> dict[str, str]:
    rel = "results/pressure_conditioned_causal_gating/verdict.json"
    cells = read_json(rel)["cells"]
    labels = ["4B / L24", "8B / L21"]
    b = [cell["metrics"]["B"]["point"] for cell in cells]
    b_lo = [cell["metrics"]["B"]["ci"][0] for cell in cells]
    b_hi = [cell["metrics"]["B"]["ci"][1] for cell in cells]
    theta = [cell["metrics"]["Theta"]["point"] for cell in cells]
    t_lo = [cell["metrics"]["Theta"]["ci"][0] for cell in cells]
    t_hi = [cell["metrics"]["Theta"]["ci"][1] for cell in cells]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 3.5))
    x = np.arange(2)
    ax1.errorbar(x, b, yerr=[np.array(b) - b_lo, np.array(b_hi) - np.array(b)], fmt="o", capsize=4, color=COLORS["blue"], linewidth=1.5)
    ax1.set_xticks(x, labels)
    ax1.set_ylim(0, 0.95)
    ax1.set_ylabel("Pressure behavior change $B$")
    ax1.set_title("Criterion 2: passes")
    ax1.grid(axis="y", color=COLORS["light"], linewidth=0.8)
    ax2.errorbar(x, theta, yerr=[np.array(theta) - t_lo, np.array(t_hi) - np.array(theta)], fmt="o", capsize=4, color=COLORS["red"], linewidth=1.5)
    ax2.axhline(0, color=COLORS["ink"], linewidth=0.7)
    ax2.set_xticks(x, labels)
    ax2.set_ylim(-0.75, 0.1)
    ax2.set_ylabel(r"Truth-reach attenuation $\Theta$")
    ax2.set_title("Criterion 5: fails")
    ax2.grid(axis="y", color=COLORS["light"], linewidth=0.8)
    fig.suptitle("Pressure-conditioned gating: conjunctive claim killed", y=1.02, fontsize=11)
    finish(fig, "f5_pressure_gating")
    return {"pressure_gating": rel}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    figures = {
        "f1_observed_envelopes": figure_1_envelopes(),
        "f2_read_side_vs_depth": figure_2_read_side(),
        "f3_concept_and_random_burden": figure_3_concept_burden(),
        "f4_geometry_kill_switch": figure_4_geometry(),
        "f5_pressure_gating": figure_5_pressure(),
    }
    manifest = {
        "generator": "results/paper_arxiv/generate_figures.py",
        "ledger": "research/figure-traceability.json",
        "ledger_claims": LEDGER["summary"],
        "figures": figures,
        "source_claims": {path: VERIFIED_SOURCES[path] for figure in figures.values() for path in figure.values()},
    }
    (OUT.parent / "source_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
