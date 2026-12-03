# Lab notes: instruction-phrasing study

Working notes kept while running the study. The README holds the results;
this file records how the run was done and what changed along the way.

Last updated: 2026-12-03. Full run complete, scored and written up.

## State

The full design has run: 8 forms x 4 domains x 2 pressure x 3 models x 100
replicates = 19,200 calls. Every call succeeded and every reply was scored:
none were excluded, and every cell has n = 100. Re-scoring the raw results
reproduces `results/2026-12-02/compliance.csv` byte for byte.

| Setting | Value |
|---|---|
| Models | `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5` |
| Thinking | adaptive, effort `low`, the same for all models |
| max_tokens | 2000 |
| temperature | 1.0 |
| Code version | commit `c08d10e` |
| Submission times | 2026-12-03 00:45 UTC (Haiku, Sonnet), 02:44 UTC (Opus) |

**Cost:** US$65.28 for the full run (Haiku $0.79, Sonnet $18.59, Opus
$45.90), plus about $1.92 for two smoke tests. Paid from Console API credits
with a workspace-scoped key. Claude.ai subscription credit cannot pay for
batch calls.

**Data quality:** 128 replies hit the 2,000-token cap (Opus 124, Haiku 4).
They are scored and flagged in the `stop_reason` column. Thinking appeared
in 5,966 of 6,400 Opus replies, 1,574 Haiku and 416 Sonnet: the same effort
setting produces very different amounts of thinking.

## Why the design changed from the September 2026 plan

- The September plan targeted the earlier model generation, with no thinking
  and `max_tokens` 400, at an estimated $40.
- The 5.5 models think by default, and Opus 5.5 cannot turn thinking off. The
  first smoke test (max_tokens 400, thinking unset) truncated 65% of replies.
  7% had no answer text, and `score.py` scored those empty replies: a pass on
  the quantity and exclusion domains, a fail on the others.
- The fix: adaptive thinking at a fixed effort for every model, max_tokens
  raised to 2000, and `score.py` now excludes replies with no answer text and
  records `stop_reason` and `output_tokens`.
- Default effort differs by model (Sonnet `high`, Haiku and Opus `medium`), so
  effort is fixed at `low` to remove that confound.

## Corrections made while checking the results

- An early summary called the conditional domain "the most fragile". It has
  the largest *drop* under pressure (0.97 to 0.59), but the quantity domain
  is lower under pressure (0.45). The README states both.
- Negation is not exactly tied with "must" and "should": it is 3–4 points
  higher, with intervals that only just exclude zero. Treated as noise
  across ten comparisons, not as a finding.
- The format checker accepts `Summary:` in any case and with text after the
  label. Recorded as a limitation; the checker was not changed, so the
  committed rates match the run.
- Haiku's visible self-corrections ("Wait, …") occur in 5 of 6,400 replies.
  Interesting in `failures.txt`, too rare to report as a pattern.

## Done since the run

- Results committed under `results/2026-12-02/`, with `scored.csv.gz`.
- README "Results" section, chart, and limitations.
- `score.py` records a `thinking` column (observational).
- `submit.py` now records the replicate count from the request file, not
  from `config.REPLICATES`. Before the fix, a smoke test submitted from a
  shell without `PS_REPLICATES` was labelled 100.
- `estimate_cost.py` output assumption updated to the observed averages.

## Open ideas, not started

- Conversation depth (turn 1 vs turn 10) on one model, roughly +$25.
- More questions per cell: the task-resampled intervals are the binding
  constraint, and more tasks narrow them faster than more replicates.
- A strict re-score of the format domain (free, from `scored.csv`).

## Keep `runs/`

`runs/` holds the raw results (gitignored, ~100 MB). `score.py` re-scores
them for free at any time. Do not delete it. Do not run `submit.py` again for
this design.

## Known traps

- **CRLF.** The project lives on a Windows drive. Any file touched by a
  Windows editor acquires CRLF. `env_util.py` strips it from the key and
  fails with a useful message if it cannot. Nothing else is protected.
- **`APIConnectionError` is often not a network problem.** It is the SDK's
  wrapper for anything httpx rejects, including malformed credentials. Read
  the innermost exception in the traceback, not the outermost.
- **`submit.py` is idempotent by design.** It refuses to resubmit a model
  already in `runs/batches.json`. That is a guard against double-billing, not
  a bug. `--force` overrides it.
