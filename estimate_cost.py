"""
Pre-flight cost estimate. Run before submit.py.

Token counts are estimated from character length (chars/3.6), which is
deliberately conservative — newer tokenizers count more tokens for the same
text. Treat the output as an upper-ish bound, not a quote. Actual usage is
reported per batch by the API.

Rates are batch rates (50% of standard), USD per million tokens.
Verify against https://docs.claude.com before relying on these.
"""

import json
import os
import sys

import config

BATCH_RATES = {          # (input, output) per MTok, batch pricing
    "haiku":  (0.05, 0.25),
    "sonnet": (1.00, 5.00),
    "opus":   (2.00, 10.00),
}

CHARS_PER_TOKEN = 3.6
ASSUMED_OUTPUT_TOKENS = 600   # Dec 2026 run averaged 473 (haiku), 561 (sonnet), 697 (opus), thinking included


def est_tokens(text):
    return len(text) / CHARS_PER_TOKEN


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else config.OUT_DIR
    total = 0.0
    print(f"{'model':8s} {'calls':>7s} {'in Mtok':>9s} {'out Mtok':>9s} {'USD':>8s}")

    for key in config.MODELS:
        path = os.path.join(out_dir, f"requests_{key}.json")
        if not os.path.exists(path):
            print(f"{key}: {path} missing — run build_batches.py first")
            continue
        with open(path) as fh:
            requests = json.load(fh)

        in_tok = 0.0
        for r in requests:
            p = r["params"]
            for block in p["system"]:
                in_tok += est_tokens(block["text"])
            for m in p["messages"]:
                in_tok += est_tokens(m["content"])

        out_tok = len(requests) * ASSUMED_OUTPUT_TOKENS
        ri, ro = BATCH_RATES[key]
        cost = in_tok / 1e6 * ri + out_tok / 1e6 * ro
        total += cost
        print(f"{key:8s} {len(requests):7d} {in_tok/1e6:9.3f} "
              f"{out_tok/1e6:9.3f} {cost:8.2f}")

    print(f"{'TOTAL':8s} {'':7s} {'':9s} {'':9s} {total:8.2f}")
    print("\nOutput dominates: it is ~5x input per token and the volume is "
          "fixed by max_tokens, not by prompt size.")
    print("Prompt caching on the shared scaffold reduces the input side only, "
          "which is already the minor term here.")


if __name__ == "__main__":
    main()
