"""
Poll batch status; download results when a batch finishes.

Usage:
    python poll.py             # one status check
    python poll.py --watch     # check every 60s until all batches end

Results land in runs/results_{key}.jsonl. Re-running skips batches already
downloaded.
"""

import json
import os
import sys
import time

import anthropic

import config
import env_util
from submit import BATCHES_PATH, load_batches


def results_path(key):
    return os.path.join(config.OUT_DIR, f"results_{key}.jsonl")


def download(client, key, batch_id):
    path = results_path(key)
    n = 0
    with open(path, "w") as fh:
        for entry in client.messages.batches.results(batch_id):
            fh.write(entry.model_dump_json() + "\n")
            n += 1
    print(f"  downloaded {n} results -> {path}")


def check(client, batches, key):
    info = batches[key]
    batch = client.messages.batches.retrieve(info["id"])
    counts = batch.request_counts
    print(f"{key:8s} {batch.processing_status:12s} "
          f"succeeded={counts.succeeded} errored={counts.errored} "
          f"expired={counts.expired} canceled={counts.canceled} "
          f"processing={counts.processing}")

    if batch.processing_status == "ended":
        if os.path.exists(results_path(key)):
            print("  results already downloaded")
        else:
            download(client, key, info["id"])
        return True
    return False


def main():
    if not os.path.exists(BATCHES_PATH):
        print(f"{BATCHES_PATH} missing — nothing submitted yet")
        return

    client = anthropic.Anthropic(api_key=env_util.api_key())
    batches = load_batches()
    watch = "--watch" in sys.argv

    while True:
        done = [check(client, batches, key) for key in batches]
        if all(done) or not watch:
            break
        print("-- waiting 60s --")
        time.sleep(60)


if __name__ == "__main__":
    main()
