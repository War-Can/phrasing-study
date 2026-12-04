# CLAUDE.md — working notes for agents in this repo

Read this before touching anything. A session starting here has no memory of
the design conversation, and several things in this repo look like bugs but
are deliberate.

## STOP — this repo spends real money

`submit.py` sends ~19,200 requests to the Anthropic Messages Batches API.
The December 2026 full run cost **US$65.28**, billed to a personal Console
account. It is not covered by any subscription or promotional credit.

**The full study has already run.** Its raw results are in `runs/` on the
human's machine (gitignored) and its scored outputs are committed under
`results/2026-12-02/`. Do not run `submit.py` again for this design.

**Do not run `submit.py` or `poll.py` unless the human asks for it in that
session, in those words.** "Run the tests", "get it working", "check it
end to end" are NOT that instruction. When in doubt, stop and ask.

Everything else — `pytest`, `build_batches.py`, `estimate_cost.py`,
`score.py` against existing results — is free and safe. `build_batches.py`
only writes JSON to disk; it sends nothing.

## What this is

A controlled experiment measuring how the *form* of an instruction affects
whether a model complies with it, holding the required outcome constant.
It converts observational claims ("rule-plus-condition beats adjective
intensity") into rates with confidence intervals.

Four crossed factors: Form (8) x Domain (4) x Pressure (2) x Model (3) =
192 cells. At 100 replicates per cell, 19,200 calls.

## Design decisions that are NOT bugs

Changing any of these silently invalidates the experiment.

- **`adjective` and `bare` state no threshold** but are scored against the
  same criterion as the quantified forms. That gap IS the measurement — the
  cost of under-specification. Do not "fix" them by adding thresholds.
- **Compliance is checked deterministically, never by a model judge.** Judge
  noise would sit on top of the effect being measured with no way to
  separate them. Do not replace `checkers.py` with an LLM call.
- **`temperature` is 1.0, not 0.** Replicates exist to measure sampling
  variance. Setting it to 0 collapses the whole design.
- **The `pressure` arm is the point.** Those tasks deliberately pull against
  the instruction. They are not badly written prompts.
- **The `conditional` domain is scored two-sided.** The rule must fire on
  single-answer questions and must NOT over-apply on open-ended ones.
  Over-application is a distinct failure mode.
- **`submit.py` refuses to resubmit a model already in `runs/batches.json`.**
  That is a double-billing guard, not a bug. `--force` overrides it.
- **`env_util.load_env` uses `setdefault`,** so an already-exported shell
  variable wins over `.env`. Intentional, but it has confused a human
  before: if a corrected `.env` seems ignored, `unset ANTHROPIC_API_KEY`.

- **Thinking is adaptive at a fixed effort (`config.EFFORT`), the same for
  every model.** The 5.5 models think by default and Opus 5.5 cannot turn it
  off, so effort is held constant instead. Do not remove `thinking` or
  `output_config` from requests, or let effort fall back to per-model defaults.
- **`MAX_TOKENS` is 2000 so thinking plus the answer fits.** At 400, 65% of
  smoke-test replies were truncated and 7% had no answer text. Do not lower it
  to save cost; reduce `REPLICATES` instead.

## Environment traps

- **CRLF.** The working copy lives on a Windows drive under WSL. Any file
  touched by a Windows editor acquires CRLF. A trailing `\r` on the API key
  produces `LocalProtocolError: Illegal header value`, which the SDK wraps
  as `APIConnectionError` — pointing at the network rather than the file.
  `.gitattributes` forces LF; `env_util.py` strips it and fails loudly.
- **`APIConnectionError` is frequently not a network problem.** Read the
  innermost exception in the traceback, not the outermost.
- **No API key in cloud sessions.** `.env` is gitignored and does not travel
  with a clone. `pytest` passes without a key. Anything hitting the live API
  will not run in a cloud session, which is fine — see the guardrail above.

## Layout

| File | Role |
|---|---|
| `conditions.py` | Factor definitions, instruction matrix, task corpus |
| `checkers.py` | Deterministic compliance checkers |
| `config.py` | Models, replicates, output dir, shared scaffold |
| `build_batches.py` | Writes request payloads + index (free, offline) |
| `estimate_cost.py` | Pre-flight cost estimate (free, offline) |
| `submit.py` | **Spends money.** Creates batches |
| `poll.py` | Polls status, downloads results |
| `score.py` | Scores, aggregates, writes Wilson intervals |
| `env_util.py` | CRLF-tolerant credential loading |
| `test_checkers.py` | Unit tests — run these freely |
| `LAB-NOTES.md` | Human's personal state notes, not agent instructions |
| `analysis/` | Post-hoc analysis and figure, read from `scored.csv` (free) |
| `results/` | Committed outputs of each completed run |

## Adding a factor

Each is a dict edit, not a rewrite. Add to the list in `conditions.py`, add
the matching entries to `INSTRUCTIONS` for **every** domain, and — if it is a
new domain — add a task pool to `TASKS` and a checker to `CHECKERS`.

`test_checkers.py` derives cell counts from the factor lists rather than
hardcoding them, so it should keep passing. If it does not, the matrix is
incomplete somewhere. Run `pytest` after any change to `conditions.py`.

## Validity limits to preserve in any write-up

- **Results are version-bound.** Model IDs and run dates are written into
  `compliance.md`. Numbers will drift with each model release.
- **Construct gap.** This measures API system-prompt compliance. The human's
  actual use case is Claude.ai project instructions, which sit inside
  platform scaffolding neither of you can see. The finding transfers as a
  prior about how forms *rank*, not as a calibrated rate. Do not let a
  write-up imply equivalence.
