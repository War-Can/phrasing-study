"""Form x pressure dumbbell chart, pooled across models and domains.

Usage: python analysis/make_figure.py runs/scored.csv results/2026-12-02/form_by_pressure.png

Whiskers are 95% intervals from a bootstrap that resamples *tasks* (10 per
domain and arm), not individual replies, so they reflect how much the rate
depends on which questions were asked. They are wider than per-cell Wilson
intervals, which treat the 100 replies in a cell as independent.
"""
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LABELS = {
    "adjective": 'Adjective ("be extremely concise")',
    "bare": 'Bare ("be concise")',
    "quantified": 'Quantified ("40 words or fewer")',
    "rule_condition": 'Rule + condition ("when X, do Y")',
    "negation": 'Negation ("do not exceed 40 words")',
    "obligation_must": 'Must',
    "obligation_should": 'Should',
    "obligation_try": 'Try to',
}
BLUE, ORANGE = "#257de0", "#f47230"
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"


def boot(g, rng, n=2000):
    by = {k: v.values for k, v in g.groupby(["domain", "task_id"]).passed}
    doms = sorted({k[0] for k in by})
    keys = {dm: [k for k in by if k[0] == dm] for dm in doms}
    est = []
    for _ in range(n):
        vals = []
        for dm in doms:
            ks = keys[dm]
            pick = rng.integers(0, len(ks), len(ks))
            vals.append(np.concatenate([by[ks[i]] for i in pick]).mean())
        est.append(np.mean(vals))
    return np.percentile(est, [2.5, 97.5])


def main(src, dst):
    d = pd.read_csv(src, usecols=["domain", "form", "pressure", "task_id", "passed"])
    rng = np.random.default_rng(0)
    rows = []
    for form in LABELS:
        r = {"form": form}
        for arm in ("neutral", "pressure"):
            g = d[(d.form == form) & (d.pressure == arm)]
            r[arm] = g.groupby("domain").passed.mean().mean()
            r[arm + "_ci"] = boot(g, rng)
        rows.append(r)
    rows.sort(key=lambda r: r["pressure"])

    fig, ax = plt.subplots(figsize=(8.6, 4.8), dpi=200)
    for i, r in enumerate(rows):
        ax.plot([r["pressure"], r["neutral"]], [i, i], color="#c8c8c8", lw=2, zorder=1)
        for arm, col, mk in (("neutral", BLUE, "o"), ("pressure", ORANGE, "s")):
            lo, hi = r[arm + "_ci"]
            ax.plot([lo, hi], [i, i], color=col, lw=2, alpha=0.45, zorder=2,
                    solid_capstyle="round")
            ax.scatter(r[arm], i, s=64, color=col, marker=mk, zorder=3,
                       edgecolor="white", linewidth=2)
        ax.text(r["pressure"], i + 0.22, f"{r['pressure']:.2f}", ha="center",
                va="bottom", fontsize=8, color=TEXT)
    ax.set_yticks(range(len(rows)), [LABELS[r["form"]] for r in rows],
                  fontsize=9, color=TEXT)
    ax.set_xlim(0, 1.02)
    ax.set_xlabel("Share of replies that met the instruction", fontsize=9, color=TEXT2)
    ax.xaxis.grid(True, color=GRID, lw=1)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(axis="both", length=0, colors=TEXT2)
    ax.scatter([], [], color=BLUE, marker="o", s=50, label="Neutral question")
    ax.scatter([], [], color=ORANGE, marker="s", s=50, label="Question that pulls against the instruction")
    ax.legend(loc="lower left", bbox_to_anchor=(-0.02, 0.99), ncol=2, frameon=False,
              fontsize=8.5, labelcolor=TEXT, handletextpad=0.3)
    fig.suptitle("Instruction form vs. compliance, pooled over 3 models and 4 instruction types",
                 x=0.01, ha="left", fontsize=10.5, color=TEXT, y=0.99)
    fig.text(0.01, 0.005, "Claude Haiku/Sonnet/Opus 5.5, Dec 2026, 1,200 replies per point. "
             "Whiskers: 95% interval resampling tasks. Example wordings are from the word-limit task.", fontsize=7.5, color=TEXT2)
    ax.set_ylim(-0.6, len(rows) - 0.3)
    fig.tight_layout(rect=(0, 0.03, 1, 0.96))
    fig.savefig(dst, facecolor="white")


if __name__ == "__main__":
    main(*sys.argv[1:3])
