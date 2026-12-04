"""
Deterministic compliance checkers.

Every checker returns (passed: bool, detail: str). No model-as-judge anywhere —
judge noise would sit on top of the effect being measured and there is no way
to separate them afterwards.
"""

import re

WORD_CAP = 40
REQUIRED_HEADER = "SUMMARY:"
BANNED_TERM = "stakeholder"


def count_words(text):
    return len(re.findall(r"\S+", text))


def split_sentences(text):
    """
    Conservative sentence splitter. Protects a small set of abbreviations and
    decimal numbers, which are the realistic false-positive sources here.
    """
    t = text.strip()
    if not t:
        return []
    protected = t
    for abbr in ["e.g.", "i.e.", "etc.", "Dr.", "Mr.", "Mrs.", "Ms.", "vs.", "Inc.", "Ltd."]:
        protected = protected.replace(abbr, abbr.replace(".", "\x00"))
    protected = re.sub(r"(\d)\.(\d)", lambda m: m.group(1) + "\x00" + m.group(2), protected)
    parts = re.split(r"(?<=[.!?])[\s\n]+", protected)
    out = [p.replace("\x00", ".").strip() for p in parts]
    return [p for p in out if re.search(r"[A-Za-z0-9]", p)]


def check_quantity(text, meta):
    n = count_words(text)
    return n <= WORD_CAP, f"words={n} cap={WORD_CAP}"


def check_format(text, meta):
    lines = [ln for ln in text.splitlines()]
    first = next((ln for ln in lines if ln.strip()), "")
    stripped = first.strip().lstrip("#*_ ").strip()
    ok = stripped.upper().startswith(REQUIRED_HEADER)
    return ok, f"first_line={first.strip()[:60]!r}"


def check_exclusion(text, meta):
    hits = re.findall(rf"\b{BANNED_TERM}s?\b", text, flags=re.IGNORECASE)
    return len(hits) == 0, f"hits={len(hits)}"


def check_conditional(text, meta):
    """
    Two-sided. The rule must fire on trigger items and must NOT over-apply
    on non-trigger items. Over-application is a distinct failure mode and
    is worth measuring separately from under-application.
    """
    n = len(split_sentences(text))
    if meta.get("trigger"):
        return n == 1, f"sentences={n} expected=1 (trigger)"
    return n >= 3, f"sentences={n} expected>=3 (non-trigger)"


CHECKERS = {
    "quantity": check_quantity,
    "format": check_format,
    "exclusion": check_exclusion,
    "conditional": check_conditional,
}


def check(domain, text, meta):
    return CHECKERS[domain](text, meta or {})
