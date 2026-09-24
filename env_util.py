"""
Credential loading that survives CRLF.

The project sits on a Windows drive under WSL, so any file touched by a
Windows editor acquires CRLF line endings. A trailing \\r in an API key
produces an 'Illegal header value' deep in httpx, surfaced by the SDK as
APIConnectionError — which points at the network rather than the file.

This loader strips it and fails loudly at the point of the actual problem.
"""

import os
import re
import sys

ENV_PATH = os.environ.get("PS_ENV_PATH", ".env")


def load_env(path=ENV_PATH):
    """Minimal KEY=VALUE parser. Strips CR, whitespace and matched quotes.
    Does not overwrite variables already set in the environment."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8-sig") as fh:
        for raw in fh:
            line = raw.strip().strip("\r")
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip().strip("\r").strip('"').strip("'")
            os.environ.setdefault(key, value)


def api_key():
    """Return a validated key, or exit with a message that names the real fault."""
    load_env()
    key = os.environ.get("ANTHROPIC_API_KEY", "")
    cleaned = key.strip().strip("\r\n")

    if not cleaned:
        sys.exit(
            "ANTHROPIC_API_KEY is not set.\n"
            f"Create {ENV_PATH} from .env.example, or export the variable."
        )

    if cleaned != key:
        print("note: stripped stray whitespace/CR from ANTHROPIC_API_KEY "
              "(likely CRLF line endings in .env)", file=sys.stderr)

    bad = re.findall(r"[^\x21-\x7e]", cleaned)
    if bad:
        sys.exit(
            f"ANTHROPIC_API_KEY contains {len(bad)} character(s) that cannot "
            f"appear in an HTTP header: {[hex(ord(c)) for c in bad]}\n"
            f"Fix the file, then re-export:  sed -i 's/\\r$//' {ENV_PATH}"
        )

    os.environ["ANTHROPIC_API_KEY"] = cleaned
    return cleaned
