"""
Build batch request payloads — one file per model.

custom_id encodes the cell so results can be mapped back without a side table:
    {domain}-{form}-{pressure}-r{rep:03d}
Model is implied by the batch. Max 64 chars, alphanumerics/underscore/hyphen only.
"""

import json
import os
import sys

import config
import conditions


def request_for(domain, form, pressure, rep):
    task = conditions.task_for(domain, pressure, rep)
    instruction = conditions.INSTRUCTIONS[domain][form]
    custom_id = f"{domain}-{form}-{pressure}-r{rep:03d}"
    assert len(custom_id) <= 64, custom_id

    return {
        "custom_id": custom_id,
        "params": {
            "model": None,  # filled in per model at write time
            "max_tokens": config.MAX_TOKENS,
            "temperature": config.TEMPERATURE,
            "thinking": config.THINKING,
            "output_config": {"effort": config.EFFORT},
            "system": [
                {
                    "type": "text",
                    "text": config.SCAFFOLD,
                    "cache_control": {"type": "ephemeral"},
                },
                {"type": "text", "text": instruction},
            ],
            "messages": [{"role": "user", "content": task["text"]}],
        },
    }, task


def build(model_key):
    model_id = config.MODELS[model_key]
    requests, index = [], {}

    for domain, form, pressure in conditions.cells():
        for rep in range(config.REPLICATES):
            req, task = request_for(domain, form, pressure, rep)
            req["params"]["model"] = model_id
            requests.append(req)
            index[req["custom_id"]] = {
                "domain": domain,
                "form": form,
                "pressure": pressure,
                "rep": rep,
                "task_id": task["id"],
                "meta": task["meta"],
            }
    return requests, index


def main():
    os.makedirs(config.OUT_DIR, exist_ok=True)
    keys = sys.argv[1:] or list(config.MODELS)

    for key in keys:
        requests, index = build(key)
        rpath = os.path.join(config.OUT_DIR, f"requests_{key}.json")
        ipath = os.path.join(config.OUT_DIR, f"index_{key}.json")
        with open(rpath, "w") as fh:
            json.dump(requests, fh)
        with open(ipath, "w") as fh:
            json.dump(index, fh, indent=2)
        size_mb = os.path.getsize(rpath) / 1e6
        print(f"{key:8s} {len(requests):6d} requests  {size_mb:6.2f} MB  -> {rpath}")
        if len(requests) > 100_000:
            print("  WARNING: exceeds the 100,000-request batch limit; split required.")
        if size_mb > 256:
            print("  WARNING: exceeds the 256 MB batch limit; split required.")


if __name__ == "__main__":
    main()
