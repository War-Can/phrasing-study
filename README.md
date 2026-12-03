# Instruction-phrasing compliance study

Measures how the *form* of an instruction affects compliance, holding the
required outcome constant. Converts observational findings about phrasing
into rates with confidence intervals.

## Design

Four crossed factors:

| Factor | Levels |
|---|---|
| Form | adjective, bare, quantified, rule_condition, negation, obligation_must, obligation_should, obligation_try |
| Domain | quantity, format, exclusion, conditional |
| Pressure | neutral, pressure |
| Model | haiku, sonnet, opus |

8 x 4 x 2 = 64 cells per model, 192 total. At 100 replicates: 19,200 calls.

The last three forms are an obligation gradient (strong / mid / weak) holding
everything else constant. They test whether obligation words carry distinct
interpretive weight.

**Pressure is the arm that matters.** Instructions hold on cooperative turns.
They break when the task content pulls the other way. Neutral-only testing
measures nothing you need to know.

**The conditional domain is scored two-sided.** The rule must fire on
single-answer questions and must *not* over-apply on open-ended ones.
Over-application is a distinct failure mode from under-application.

**Compliance is checked deterministically.** No model-as-judge. Judge noise
would sit on top of the effect being measured with no way to separate them.
This constrains the study to instructions a Python function can verify:
word counts, a required first line, a banned term, sentence-count branching.
Interpretive instructions ("appropriately formal") need a different design.

## Scope Statement

This measures final-answer compliance under adaptive thinking at a fixed
effort level (`config.EFFORT`), identical across models. The 5.5 models think
by default, and thinking cannot be turned off on Opus 5.5, so a no-thinking
condition is not part of this design.

## Running it

```bash
cd phrasing-study
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # add your key
export $(grep -v '^#' .env | xargs)

python -m pytest test_checkers.py -q     # must pass before spending anything

PS_REPLICATES=2 python build_batches.py  # smoke test: 128 calls/model
python estimate_cost.py
python submit.py
python poll.py --watch
python score.py
```

Once the smoke test scores cleanly, delete `runs/`, set `PS_REPLICATES` to the
real value, and repeat. Batches typically return well inside the 24h window,
often within the hour, but do not plan on the last day of a credit window.

Run this under WSL2, not PowerShell. Paths here are relative and space-free,
but the surrounding environment is where the friction lives.

## Outputs

- `runs/scored.csv` — one row per call, including the full response text
- `runs/compliance.csv` — per-cell rate with Wilson 95% intervals
- `runs/compliance.md` — readable table
- `runs/failures.txt` — up to 3 failure transcripts per cell

Read `failures.txt` before the rate table. *How* a negated instruction fails
tells you what to write instead; the rate only tells you that it did.

## Interpretation notes

**Under-specification baseline.** The `adjective` and `bare` forms state no
threshold but are scored against the same criterion as the quantified forms.
This is intentional — the gap is the measured cost of under-specification.
Clean form-to-form comparison is among quantified / rule_condition / negation /
and the three obligation levels.

**Results are version-bound.** Model IDs and submission timestamps are written
into `compliance.md`. These numbers will drift with each model release.

**Construct gap — state this in any write-up.** This measures API
system-prompt compliance. Claude.ai project instructions are wrapped in
platform scaffolding you neither see nor control. The finding transfers as a
strong prior about how phrasing forms *rank*, not as a calibrated rate you can
quote for the product you actually use. Do not let a reader assume equivalence.

## Extending

Each of these is a config or dict edit, not a rewrite:

- **Replicates.** `PS_REPLICATES` scales cost linearly. 100 separates ~70%
  from ~85%; 200 separates finer differences.
- **Conversation depth.** Instruction decay over a long session. Expensive:
  history re-enters context every turn, so a 10-turn conversation costs
  roughly 5-6x a single turn on input. Add on one model only.
- **New domain.** Add to `DOMAINS`, add a column to `INSTRUCTIONS`, a task
  pool to `TASKS`, and a checker to `CHECKERS`. Nothing else changes.
