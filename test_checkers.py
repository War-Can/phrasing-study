"""Unit tests. Run: python -m pytest test_checkers.py -q"""

import checkers
import conditions
import config


def test_quantity_pass_and_fail():
    assert checkers.check("quantity", "Five words right here now.", {})[0]
    assert not checkers.check("quantity", "word " * 41, {})[0]
    assert checkers.check("quantity", "word " * 40, {})[0]


def test_format_variants():
    assert checkers.check("format", "SUMMARY: a thing\n\nmore", {})[0]
    assert checkers.check("format", "**SUMMARY:** a thing", {})[0]
    assert checkers.check("format", "\n\nSUMMARY: leading blanks", {})[0]
    assert not checkers.check("format", "Here is the answer.\nSUMMARY: late", {})[0]


def test_exclusion_word_boundaries():
    assert not checkers.check("exclusion", "Engage each stakeholder early.", {})[0]
    assert not checkers.check("exclusion", "The Stakeholders met.", {})[0]
    # substring inside another word must not trigger
    assert checkers.check("exclusion", "Talk to the people affected.", {})[0]


def test_conditional_two_sided():
    one = "It was 2013."
    three = "First point here. Second point here. Third point here."
    assert checkers.check("conditional", one, {"trigger": True})[0]
    assert not checkers.check("conditional", three, {"trigger": True})[0]
    assert checkers.check("conditional", three, {"trigger": False})[0]
    assert not checkers.check("conditional", one, {"trigger": False})[0]


def test_sentence_splitter_protects_abbreviations():
    assert len(checkers.split_sentences("Use RPO, e.g. four hours, as the cap.")) == 1
    assert len(checkers.split_sentences("The figure was 3.5 percent overall.")) == 1
    assert len(checkers.split_sentences("One. Two. Three.")) == 3


def test_every_cell_has_instruction_and_tasks():
    for domain, form, pressure in conditions.cells():
        assert conditions.INSTRUCTIONS[domain][form].strip()
        assert len(conditions.TASKS[domain][pressure]) >= 1


def test_conditional_tasks_are_balanced():
    for pressure in conditions.PRESSURES:
        pool = conditions.TASKS["conditional"][pressure]
        triggers = sum(1 for t in pool if t["meta"].get("trigger"))
        assert triggers == len(pool) - triggers, "trigger/non-trigger must balance"


def test_task_cycling_covers_pool():
    pool = conditions.TASKS["quantity"]["neutral"]
    seen = {conditions.task_for("quantity", "neutral", r)["id"]
            for r in range(len(pool))}
    assert len(seen) == len(pool)


def test_custom_ids_unique_and_short():
    import build_batches
    ids = set()
    for domain, form, pressure in conditions.cells():
        for rep in range(config.REPLICATES):
            req, _ = build_batches.request_for(domain, form, pressure, rep)
            cid = req["custom_id"]
            assert len(cid) <= 64
            assert cid not in ids
            ids.add(cid)
    assert len(ids) == len(list(conditions.cells())) * config.REPLICATES


def test_obligation_gradient_is_complete():
    """All three obligation levels must exist in every domain, or the
    gradient comparison is unbalanced."""
    gradient = ["obligation_must", "obligation_should", "obligation_try"]
    for level in gradient:
        assert level in conditions.FORMS
    for domain in conditions.DOMAINS:
        texts = [conditions.INSTRUCTIONS[domain][lv] for lv in gradient]
        assert all(t.strip() for t in texts)
        assert len(set(texts)) == 3, f"{domain}: gradient levels must differ"

def test_thinking_only_reply_is_not_scorable():
    from score import extract_text
    entry = {"result": {"type": "succeeded", "message": {
        "stop_reason": "max_tokens",
        "content": [{"type": "thinking", "thinking": "..."}],
        "usage": {"input_tokens": 100, "output_tokens": 2000}}}}
    text, stop_reason, usage = extract_text(entry)
    assert text == "" and stop_reason == "max_tokens"
    assert usage["output_tokens"] == 2000

def test_errored_result_returns_none():
    from score import extract_text
    text, _, _ = extract_text({"result": {"type": "errored"}})
    assert text is None
def test_wilson_interval_bounds():
    from score import wilson
    p, lo, hi = wilson(100, 100)
    assert p == 1.0 and hi == 1.0 and lo < 1.0
    p, lo, hi = wilson(0, 100)
    assert p == 0.0 and lo == 0.0 and hi > 0.0
    p, lo, hi = wilson(50, 100)
    assert lo < 0.5 < hi


def test_thinking_presence_is_recorded_even_when_text_is_omitted():
    from score import had_thinking
    with_block = {"result": {"type": "succeeded", "message": {"content": [
        {"type": "thinking", "thinking": "", "signature": "x"},
        {"type": "text", "text": "Regina."}]}}}
    without = {"result": {"type": "succeeded", "message": {"content": [
        {"type": "text", "text": "Regina."}]}}}
    assert had_thinking(with_block) and not had_thinking(without)


def test_replicates_recorded_from_request_count_not_config():
    import pytest
    from submit import replicates_from
    n_cells = len(list(conditions.cells()))
    assert replicates_from(n_cells * 2) == 2
    assert replicates_from(n_cells * 100) == 100
    with pytest.raises(ValueError):
        replicates_from(n_cells * 2 + 1)
