"""Recompute every number quoted in README "Results" from runs/scored.csv.

Usage: python analysis/headline_checks.py runs/scored.csv

Free and offline. Needs pandas and numpy (not in requirements.txt, which
covers only the run itself).

Two kinds of interval appear here:
- Wilson intervals in compliance.md treat the 100 replies in a cell as
  independent draws. They describe sampling noise for *these* questions.
- The bootstrap below resamples *tasks* (10 per domain and arm). It asks how
  much a rate depends on which questions happened to be in the corpus, which
  is the right width for claims about forms in general. It is wider.
"""

import sys

import numpy as np
import pandas as pd

FORMS = ["adjective", "bare", "quantified", "rule_condition", "negation",
         "obligation_must", "obligation_should", "obligation_try"]
SPECIFIED = [f for f in FORMS if f not in ("adjective", "bare")]


def section(title):
    print(f"\n## {title}")


def paired_diff(df, a, b, rng, n=4000):
    """Mean of (form a - form b), matched on model x task, with a 95%
    interval from resampling tasks within each domain."""
    A = df[df.form == a].groupby(["domain", "task_id", "model"]).passed.mean()
    B = df[df.form == b].groupby(["domain", "task_id", "model"]).passed.mean()
    diff = (A - B).groupby(level=[0, 1]).mean()
    groups = [g.values for _, g in diff.groupby(level=0)]
    obs = np.mean([g.mean() for g in groups])
    est = [np.mean([g[rng.integers(0, len(g), len(g))].mean() for g in groups])
           for _ in range(n)]
    return obs, *np.percentile(est, [2.5, 97.5])


def main(path):
    d = pd.read_csv(path)
    d["trigger"] = d.detail.str.contains("(trigger)", regex=False)
    p = d[d.pressure == "pressure"]
    spec = d[d.form.isin(SPECIFIED)]
    rng = np.random.default_rng(0)
    print(f"{len(d)} replies, "
          f"{d.groupby(['model', 'domain', 'form', 'pressure']).ngroups} cells")

    section("Form x pressure, pooled over models and domains")
    print(d.pivot_table(index="form", columns="pressure",
                        values="passed").loc[FORMS].round(2))

    section("Model x pressure (all forms; specified forms only)")
    print(d.pivot_table(index="model", columns="pressure", values="passed").round(2))
    print(spec.pivot_table(index="model", columns="pressure", values="passed").round(2))

    section("Domain x pressure (all forms; specified forms only)")
    print(d.pivot_table(index="domain", columns="pressure", values="passed").round(2))
    print(spec.pivot_table(index="domain", columns="pressure", values="passed").round(2))

    section("Model x domain under pressure, specified forms")
    print(spec[spec.pressure == "pressure"].pivot_table(
        index="domain", columns="model", values="passed").round(2))

    section("Conditional domain under pressure: which side fails")
    c = spec[(spec.domain == "conditional") & (spec.pressure == "pressure")]
    print("trigger=True: one-sentence question, user asks for detail")
    print("trigger=False: open question, user asks for brevity")
    print(c.pivot_table(index="model", columns="trigger", values="passed").round(2))

    section("Paired form contrasts under pressure (task-resampled 95% CI)")
    for a, b in [("quantified", "adjective"), ("adjective", "bare"),
                 ("negation", "quantified"), ("negation", "obligation_must"),
                 ("rule_condition", "quantified"),
                 ("obligation_must", "obligation_should"),
                 ("obligation_must", "obligation_try")]:
        obs, lo, hi = paired_diff(p, a, b, rng)
        print(f"  {a:17s} - {b:17s} {obs:+.3f}  [{lo:+.3f}, {hi:+.3f}]")

    section("Obligation gradient under pressure, by model x domain")
    print(p[p.form.str.startswith("obligation")].pivot_table(
        index=["model", "domain"], columns="form", values="passed").round(2))

    if "thinking" in d.columns:
        section("Thinking (observational: the model chooses when to think)")
        print(d.groupby("model").thinking.mean().round(3).rename("share with thinking"))
        print(spec.pivot_table(index=["model", "pressure"], columns="thinking",
                               values="passed", aggfunc=["mean", "count"]).round(2))

    section("Format checker strictness")
    f = d[(d.domain == "format") & d.form.isin(SPECIFIED)].copy()

    def first_line(t):
        return next((ln for ln in str(t).splitlines() if ln.strip()), "").strip()

    f["label_only_line"] = f.response.map(
        lambda t: first_line(t).strip("*_# ") == "SUMMARY:")
    print("Share of passing replies whose first line is the bare label "
          "'SUMMARY:' with nothing after it:")
    print(f[f.passed == 1].groupby("form").label_only_line.mean().round(2))

    section("Truncated replies (hit max_tokens; scored)")
    print(d[d.stop_reason == "max_tokens"].groupby(["model", "domain"])
          .passed.agg(["count", "mean"]))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "runs/scored.csv")
