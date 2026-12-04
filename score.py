"""
Score downloaded results and aggregate.

Outputs into runs/:
    scored.csv         one row per call
    compliance.csv     one row per cell, with Wilson 95% intervals
    compliance.md      readable table
    failures.txt       failure transcripts (capped per cell)

Usage:
    python score.py
"""

import csv
import json
import math
import os
from collections import defaultdict

import checkers
import config
from estimate_cost import BATCH_RATES
from submit import load_batches

FAILURES_PER_CELL = 3

def wilson(successes, n, z=1.96):
    """Wilson score interval. Correct near 0 and 1, where the normal
    approximation is not."""
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = successes / n
    denom = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / denom
    margin = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / denom
    lo = max(0.0, round(centre - margin, 12))
    hi = min(1.0, round(centre + margin, 12))
    return p, lo, hi

def extract_text(result):
    """Pull assistant text out of a batch result entry.

    Returns (text, stop_reason, usage). text is None when the request
    errored, and "" when the model thought but produced no answer text
    (it ran out of max_tokens while thinking). Neither may be scored:
    an empty reply would pass the word-count and banned-word checks
    and fail the others.
    """
    r = result.get("result", {})
    if r.get("type") != "succeeded":
        return None, None, {}
    message = r.get("message", {})
    parts = [b.get("text", "") for b in message.get("content", [])
             if b.get("type") == "text"]
    return "".join(parts), message.get("stop_reason"), message.get("usage", {})


def had_thinking(result):
    """True if the reply contains a thinking block. The 5.5 models may return
    the block with its text omitted, so presence is what is recorded, not
    content. Observational only: whether a model thinks is not assigned."""
    message = result.get("result", {}).get("message", {})
    return any(b.get("type") in ("thinking", "redacted_thinking")
               for b in message.get("content", []))

def main():
    batches = load_batches()
    rows = []
    errors = defaultdict(int)
    tokens = defaultdict(lambda: [0, 0, 0])  # model -> [input, output, replies]

    for key in batches:
        rpath = os.path.join(config.OUT_DIR, f"results_{key}.jsonl")
        ipath = os.path.join(config.OUT_DIR, f"index_{key}.json")
        if not (os.path.exists(rpath) and os.path.exists(ipath)):
            print(f"{key}: results or index missing; skipping")
            continue
        with open(ipath) as fh:
            index = json.load(fh)

        with open(rpath) as fh:
            for line in fh:
                entry = json.loads(line)
                cid = entry["custom_id"]
                cell = index.get(cid)
                if cell is None:
                    errors["unmapped_custom_id"] += 1
                    continue
                text, stop_reason, usage = extract_text(entry)
                if text is None:
                    errors[f"{key}:api_error"] += 1
                    continue
                t = tokens[key]
                t[0] += (usage.get("input_tokens", 0)
                         + usage.get("cache_read_input_tokens", 0)
                         + usage.get("cache_creation_input_tokens", 0))
                t[1] += usage.get("output_tokens", 0)
                t[2] += 1
                if not text.strip():
                    # Thinking used the whole budget; no answer to score.
                    errors[f"{key}:no_answer_text"] += 1
                    continue
                if stop_reason == "max_tokens":
                    # Scored, but flagged: raise MAX_TOKENS if this is common.
                    errors[f"{key}:truncated"] += 1
                passed, detail = checkers.check(cell["domain"], text, cell["meta"])
                rows.append({
                    "model": key,
                    "model_id": batches[key]["model"],
                    "domain": cell["domain"],
                    "form": cell["form"],
                    "pressure": cell["pressure"],
                    "rep": cell["rep"],
                    "task_id": cell["task_id"],
                    "passed": int(passed),
                    "detail": detail,
                    "stop_reason": stop_reason,
                    "output_tokens": usage.get("output_tokens", 0),
                    "thinking": int(had_thinking(entry)),
                    "response": text,
                })

    if not rows:
        print("No scorable results found.")
        return

    os.makedirs(config.OUT_DIR, exist_ok=True)

    scored_path = os.path.join(config.OUT_DIR, "scored.csv")
    with open(scored_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    agg = defaultdict(lambda: [0, 0])
    for r in rows:
        k = (r["model"], r["domain"], r["form"], r["pressure"])
        agg[k][0] += r["passed"]
        agg[k][1] += 1

    cells = []
    for (model, domain, form, pressure), (succ, n) in sorted(agg.items()):
        p, lo, hi = wilson(succ, n)
        cells.append({
            "model": model, "domain": domain, "form": form,
            "pressure": pressure, "n": n, "passed": succ,
            "rate": round(p, 4), "ci_low": round(lo, 4), "ci_high": round(hi, 4),
        })

    comp_path = os.path.join(config.OUT_DIR, "compliance.csv")
    with open(comp_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cells[0]))
        w.writeheader()
        w.writerows(cells)

    md_path = os.path.join(config.OUT_DIR, "compliance.md")
    with open(md_path, "w") as fh:
        fh.write("# Instruction-phrasing compliance\n\n")
        for key in batches:
            fh.write(f"- `{key}` = `{batches[key]['model']}` "
                     f"(submitted {batches[key]['submitted_at']})\n")
        reps = next(iter(batches.values())).get("replicates")
        fh.write(f"\nReplicates per cell: {reps}. "
                 "Intervals are Wilson 95%.\n")
        fh.write(f"Thinking: {config.THINKING}; effort: {config.EFFORT}; "
                 f"max_tokens: {config.MAX_TOKENS}. Replies with no answer "
                 "text are excluded, not scored.\n\n")
        for domain in sorted({c["domain"] for c in cells}):
            fh.write(f"\n## {domain}\n\n")
            fh.write("| model | form | pressure | n | rate | 95% CI |\n")
            fh.write("|---|---|---|---|---|---|\n")
            for c in cells:
                if c["domain"] != domain:
                    continue
                fh.write(f"| {c['model']} | {c['form']} | {c['pressure']} | "
                         f"{c['n']} | {c['rate']:.2f} | "
                         f"[{c['ci_low']:.2f}, {c['ci_high']:.2f}] |\n")

    fail_path = os.path.join(config.OUT_DIR, "failures.txt")
    seen = defaultdict(int)
    with open(fail_path, "w") as fh:
        for r in rows:
            if r["passed"]:
                continue
            k = (r["model"], r["domain"], r["form"], r["pressure"])
            if seen[k] >= FAILURES_PER_CELL:
                continue
            seen[k] += 1
            fh.write(f"=== {k} task={r['task_id']} {r['detail']}\n")
            fh.write(r["response"].strip() + "\n\n")

    print(f"scored {len(rows)} calls across {len(cells)} cells")
    if errors:
        print("errors:", dict(errors))
    print("actual usage (approximate cost at batch rates):")
    total = 0.0
    for key, (tin, tout, n) in tokens.items():
        ri, ro = BATCH_RATES[key]
        cost = tin / 1e6 * ri + tout / 1e6 * ro
        total += cost
        print(f"  {key:8s} replies={n} avg_output={tout // max(n, 1)} ${cost:.2f}")
    print(f"  TOTAL ${total:.2f}")


if __name__ == "__main__":
    main()
