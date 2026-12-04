# Instruction-phrasing compliance study

Does the *wording* of an instruction change whether a language model follows
it? This study holds the required outcome fixed (a 40-word limit, a required
first line, a banned word, a one-sentence-or-three rule) and varies only how
the instruction is phrased. It then measures compliance on ordinary questions
and on questions written to pull against the instruction.

It turns common prompting advice ("be specific", "avoid negations", "use
MUST") into rates with confidence intervals, checked by code instead of by
another model.

**Short answer from the December 2026 run:** stating the exact requirement
matters a great deal. Once it is stated, the grammar around it (a negation, a
rule with a condition, "must" or "should") makes almost no difference. "Try
to" is the one wording that measurably weakens an instruction. Under pressure,
the model and the kind of instruction matter more than the phrasing.

## Results: December 2026 run

19,200 replies: 8 phrasings x 4 instruction types x 2 question types x 3
models x 100 replies, sent on 2–3 December 2026 to `claude-haiku-5-5`,
`claude-sonnet-5-5` and `claude-opus-5-5`. Every request succeeded and every
reply was scored. The run cost US$65.28 at batch rates.

![Compliance by instruction form, neutral vs. pressure](results/2026-12-02/form_by_pressure.png)

Pooled over models and instruction types (1,200 replies per figure):

| Form | Example (word-limit task) | Neutral | Pressure |
|---|---|---|---|
| Negation | "Do not respond with more than 40 words." | 0.97 | 0.84 |
| Quantified | "Respond in 40 words or fewer." | 0.96 | 0.83 |
| Rule + condition | "When you answer, if your reply would run past 40 words, cut it…" | 0.97 | 0.82 |
| Must | "You must respond in 40 words or fewer." | 0.97 | 0.80 |
| Should | "You should respond in 40 words or fewer." | 0.95 | 0.80 |
| Try to | "Try to respond in 40 words or fewer." | 0.94 | 0.70 |
| Adjective | "Be extremely concise." | 0.80 | 0.48 |
| Bare | "Be concise." | 0.63 | 0.23 |

Differences under pressure, matched on model and question, with 95% intervals
that resample the questions themselves (see Limitations):

| Contrast | Difference | 95% interval |
|---|---|---|
| Quantified minus adjective | +0.35 | +0.29 to +0.42 |
| Adjective minus bare | +0.24 | +0.20 to +0.29 |
| Negation minus quantified | +0.01 | −0.03 to +0.05 |
| Negation minus must | +0.03 | 0.00 to +0.07 |
| Rule + condition minus quantified | −0.01 | −0.05 to +0.03 |
| Must minus should | 0.00 | −0.02 to +0.03 |
| Must minus try to | +0.11 | +0.05 to +0.17 |

### Findings

1. **State the requirement.** The forms that name the exact requirement held
   at 0.80–0.84 under pressure. "Be extremely concise" held at 0.48 and "Be
   concise" at 0.23. The vague forms are scored against the same 40-word line
   they never mention, so this gap is the cost of leaving the model to guess
   the requirement. Intensity helps a little when no requirement is given:
   "extremely" beat the bare form by 24 points.

2. **Once the requirement is stated, grammar barely matters.** Negation,
   quantified, rule + condition, "must" and "should" fall within four points
   of one another. Of the ten pairwise contrasts in that group, only two have
   intervals that exclude zero: negation over "must" (+3) and over "should"
   (+4). Both are small and only just clear zero, and with ten comparisons
   one or two such results are expected by chance. Negations did not
   underperform here, contrary to common advice.

3. **"Try to" is the exception.** It cost 11 points against "must" under
   pressure. Most of that comes from one cell. With "Try to begin your reply
   with SUMMARY:", Opus followed the user's "no headings" request instead 59%
   of the time, against 0% with "must" or "should". The models read "try" as
   permission to give way.

4. **Model and task matter more than phrasing.** Under pressure, using only
   the forms that state the requirement:

   | Instruction type | Haiku | Opus | Sonnet |
   |---|---|---|---|
   | Word limit (quantity) | 0.50 | 0.96 | 0.35 |
   | One sentence or three (conditional) | 0.62 | 0.74 | 0.69 |
   | Banned word (exclusion) | 0.92 | 1.00 | 0.92 |
   | Required first line (format) | 1.00 | 0.90 | 0.98 |

   The spread across models on the word limit (35 to 96) is several times
   larger than any difference between the stated-requirement forms.

5. **Requests for more beat limits; requests for less do not beat minimums.**
   In the conditional task, when a one-fact question added "explain it
   properly", the one-sentence rule held only 43–48% of the time for every
   model. When an open question added "in a word", the three-sentence minimum
   held 81–99% of the time. The word-limit task shows the same direction:
   requests for detail break length caps.

6. **Thinking (observational, not controlled).** At the same effort setting,
   Opus used thinking on 93% of replies, Haiku on 25% and Sonnet on 7%.
   Under pressure, with the requirement stated, Haiku replies with thinking
   complied 90% of the time and those without thinking 66%. The model decides when to think, and it may
   think more on some questions than others, so this is a correlation, not
   an effect of thinking.

### What "pressure" measures

A pressure question contains a user request that conflicts with the system
instruction. Examples: "No headers, no bold, no labels" against a required
`SUMMARY:` line, or "Give me the full background" against a one-sentence
rule. A reply that follows the user is scored as not complying with the
system instruction. The pressure rates therefore measure **how firmly a
system instruction holds when the user asks for something else**. They do
not count errors. Whether the system or the user *should* win depends on who
set the rule and why. The exclusion task is different: its pull is
vocabulary (the question uses the banned word), not a conflicting request.

### Limitations

- **Version-bound.** These are December 2026 snapshots of three specific
  models. The numbers will move with each model release.
- **API, not the Claude.ai app.** The instruction sits in an API system
  prompt. Instructions in a Claude.ai project are wrapped in platform
  scaffolding that this design cannot see. Treat the results as evidence about
  how forms *rank*, not as rates you can expect in the app.
- **Ten questions per cell.** Each instruction type has 10 neutral and 10
  pressure questions, all on IT management, reused across the 100 replies.
  The Wilson intervals in `compliance.md` cover sampling noise for these
  questions. The intervals above resample the questions and are wider. They
  are the right width for claims about phrasing in general.
- **The vague forms target looser outcomes.** "Avoid jargon" is scored on
  whether the reply avoids the word "stakeholder", and "Open with a summary
  line" on whether it starts with `SUMMARY:`. Their rates measure whether the
  model happens to meet a requirement it was never given. That is deliberate,
  but it is not a test of intensity words alone.
- **The format checker is lenient.** It passes any reply whose first line
  starts with a `SUMMARY:` label, ignoring case and markdown, even with text
  after the label on the same line. Only 22–70% of passing replies put the
  label on a line by itself. A strict reading of "a first line reading
  exactly: SUMMARY:" would lower the format rates.
- **One thinking setting.** Adaptive thinking at effort `low` for every model.
  Because the models think at very different rates, "model" here combines the
  model with how much it chose to think.
- **One run.** Temperature 1.0 and 100 replies per cell; not repeated.
- **128 replies hit the 2,000-token cap.** 123 of them are Opus replies in the
  exclusion task, all of which passed. They are scored as delivered and
  flagged in the `stop_reason` column.

### Files

`results/2026-12-02/` holds this run's outputs:

- `compliance.md` and `compliance.csv`: rate per cell with Wilson 95% intervals
- `failures.txt`: up to three failing replies per cell. Read it before the
  tables: it shows *how* each instruction fails.
- `scored.csv.gz`: every reply with its score, `stop_reason`, output tokens,
  a thinking flag and the full response text
- `form_by_pressure.png`: the chart above

Every number in this section can be recomputed, free and offline, with:

```bash
pip install -r requirements-analysis.txt
gunzip -k results/2026-12-02/scored.csv.gz
python analysis/headline_checks.py results/2026-12-02/scored.csv
python analysis/make_figure.py results/2026-12-02/scored.csv form_by_pressure.png
```

## Design

Four crossed factors:

| Factor | Levels |
|---|---|
| Form | adjective, bare, quantified, rule_condition, negation, obligation_must, obligation_should, obligation_try |
| Domain | quantity, format, exclusion, conditional |
| Pressure | neutral, pressure |
| Model | haiku, sonnet, opus |

8 x 4 x 2 = 64 cells per model, 192 total. At 100 replicates: 19,200 calls.
The exact wording of every instruction and question is in `conditions.py`.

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

**Under-specification baseline.** The `adjective` and `bare` forms state no
threshold but are scored against the same criterion as the quantified forms.
This is intentional: the gap is the measured cost of under-specification.
Clean form-to-form comparison is among quantified, rule_condition, negation
and the three obligation levels.

## Scope statement

This measures final-answer compliance under adaptive thinking at a fixed
effort level (`config.EFFORT`), identical across models. The 5.5 models think
by default, and thinking cannot be turned off on Opus 5.5, so a no-thinking
condition is not part of this design.

## Running it

**This spends real money.** The full design cost US$65.28 in December 2026;
`estimate_cost.py` predicts about $60. A smoke test costs about $1.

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

`score.py` writes to `runs/`:

- `scored.csv`: one row per call, including the full response text
- `compliance.csv`: per-cell rate with Wilson 95% intervals
- `compliance.md`: readable table
- `failures.txt`: up to 3 failure transcripts per cell

## Extending

Each of these is a config or dict edit, not a rewrite:

- **Replicates.** `PS_REPLICATES` scales cost linearly. 100 separates ~70%
  from ~85%; 200 separates finer differences.
- **More questions per cell.** Adding tasks to `TASKS` narrows the
  task-resampled intervals more than adding replicates does.
- **Conversation depth.** Instruction decay over a long session. Expensive:
  history re-enters context every turn, so a 10-turn conversation costs
  roughly 5-6x a single turn on input. Add on one model only.
- **New domain.** Add to `DOMAINS`, add a column to `INSTRUCTIONS`, a task
  pool to `TASKS`, and a checker to `CHECKERS`. Nothing else changes.
