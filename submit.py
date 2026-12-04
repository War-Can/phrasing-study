"""
Submit prepared request files to the Message Batches API.

Usage:
    python submit.py            # all models in config.MODELS
    python submit.py haiku      # one model

Writes runs/batches.json mapping model key -> batch id. Safe to re-run:
it refuses to resubmit a model that already has a recorded batch id unless
--force is passed.
"""

import json
import os
import sys
from datetime import datetime, timezone

import anthropic

import conditions
import config
import env_util

BATCHES_PATH = os.path.join(config.OUT_DIR, "batches.json")


def load_batches():
    if os.path.exists(BATCHES_PATH):
        with open(BATCHES_PATH) as fh:
            return json.load(fh)
    return {}


def replicates_from(n_requests):
    """Replicate count implied by the request file itself.

    Read from what is actually being sent, not from config.REPLICATES:
    a smoke test built with PS_REPLICATES=2 and submitted from a shell
    without it would otherwise be recorded as 100.
    """
    n_cells = len(list(conditions.cells()))
    if n_requests % n_cells:
        raise ValueError(f"{n_requests} requests is not a whole number of "
                         f"replicates across {n_cells} cells")
    return n_requests // n_cells


def save_batches(data):
    with open(BATCHES_PATH, "w") as fh:
        json.dump(data, fh, indent=2)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv

    client = anthropic.Anthropic(api_key=env_util.api_key())
    keys = args or list(config.MODELS)
    batches = load_batches()

    for key in keys:
        if key in batches and not force:
            print(f"{key}: already submitted as {batches[key]['id']}; skipping "
                  f"(use --force to resubmit)")
            continue

        rpath = os.path.join(config.OUT_DIR, f"requests_{key}.json")
        if not os.path.exists(rpath):
            print(f"{key}: {rpath} missing — run build_batches.py first")
            continue

        with open(rpath) as fh:
            requests = json.load(fh)

        batch = client.messages.batches.create(requests=requests)
        batches[key] = {
            "id": batch.id,
            "model": config.MODELS[key],
            "n_requests": len(requests),
            "submitted_at": datetime.now(timezone.utc).isoformat(),
            "replicates": replicates_from(len(requests)),
        }
        save_batches(batches)
        print(f"{key:8s} submitted {len(requests):6d} requests -> {batch.id}")

    print(f"\nBatch ids recorded in {BATCHES_PATH}")


if __name__ == "__main__":
    main()
