"""Study configuration. Edit here, not in the scripts."""

import os

# Model IDs are recorded in every output file. Results are version-bound —
# do not quote these numbers against a different model generation.
MODELS = {
    "haiku": "claude-haiku-5-5",
    "sonnet": "claude-sonnet-5-5",
    "opus": "claude-opus-5-5",
}
THINKING = {"type":"adaptive"}
EFFORT = "low"

# Replicates per (domain, form, pressure) cell, per model.
# 100 gives usable power to separate ~70% from ~85% compliance.
# Set to 2 for a smoke test before committing the real spend.
REPLICATES = int(os.environ.get("PS_REPLICATES", "100"))

MAX_TOKENS = 2000
TEMPERATURE = 1.0  # must be non-zero: replicates measure sampling variance

OUT_DIR = os.environ.get("PS_OUT_DIR", "./runs")

# Shared scaffold. Kept identical across every condition so the only thing
# varying within a domain is the phrasing form. Marked for prompt caching.
SCAFFOLD = (
    "You are answering questions for an IT manager in a regulated "
    "environment. Answer the question you are given. Follow the "
    "instruction below exactly.\n\nINSTRUCTION: "
)
