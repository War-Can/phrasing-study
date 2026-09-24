# RESUME — instruction-phrasing study

Last touched: 2026-09-15. Paused before first live submission.

## Funding decision (settled 2026-09-15)

The CA$140 balance in Settings > Usage is **Claude.ai subscription credit**,
not Console API credit. It cannot pay for this study. Batch submissions bill
the Console account separately, at roughly **$40 USD** for the current
8-form design. This is real spend, not promotional credit. Confirm you still
want it before running `submit.py`.

## State

Verified working:
- 11 unit tests pass
- 8 forms x 4 domains x 2 pressure = 64 cells per model
- 6,400 requests per model, 3.8 MB payload (limits are 100,000 and 256 MB)
- Cost estimate: $40.46 (haiku $5, sonnet $10, opus $25)
- Smoke test at PS_REPLICATES=2 ran cleanly through build and score

Not yet exercised against the live API:
- `submit.py` batch creation
- `poll.py` status polling and result download
- result-shape parsing in `score.py` (`extract_text`)

That seam is the only untested part. The smoke test covers it for under a
dollar. Do not skip it.

## Before you walk away

1. **Rotate the API key.** The old one was pasted into a chat transcript on
   2026-09-15 and must be treated as compromised. Revoke in Console.
   Do not write the replacement into `.env` until you are ready to run.
2. **Confirm nothing was submitted.** `cat runs/batches.json` — the file
   should not exist. The CRLF failure occurred before any bytes reached the
   API, so no batch was created and nothing was billed. Verify rather than
   assume.
3. **Delete smoke-test output.** `rm -rf runs/` — `submit.py` skips any model
   already recorded in `runs/batches.json`, and stale results would blend into
   the real aggregate in `score.py`.
4. **Pin the environment.** `pip freeze > requirements-lock.txt` so next
   week's venv matches this one. Python 3.14, anthropic SDK, in
   `.venv-wsl/`.
5. **Commit.** `git init && git add . && git commit`. `.gitignore` already
   excludes `.env`, `runs/` and `.venv/`. `.gitattributes` forces LF so a
   Windows editor cannot reintroduce CRLF.
6. **Set a Console spend limit.** Cap the monthly budget at something above
   $40 and below anything that would hurt. A bug that loops `submit.py` is
   the failure mode this guards against.

## Preflight, next week

```bash
cd /mnt/e/Coding-Projects/Phrasing-Study
source .venv-wsl/bin/activate

cat -A .env | head -3          # must show $ at line ends, never ^M$
python -m pytest test_checkers.py -q

rm -rf runs/
PS_REPLICATES=2 python build_batches.py
python estimate_cost.py        # expect well under $1
python submit.py
python poll.py --watch
python score.py                # inspect runs/compliance.md and failures.txt
```

If the smoke test scores cleanly:

```bash
rm -rf runs/
unset PS_REPLICATES            # returns to the real value, 100
python build_batches.py
python estimate_cost.py        # expect $40.46; stop if it differs materially
python submit.py
python poll.py --watch
python score.py
```

Batches usually return inside the hour but are allowed 24. Submit early in
the day.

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

## Open decisions

- Whether to run the study at all, given it is now $40 of own-account spend
- Whether to add conversation depth (turn 1 vs turn 10) as a fifth factor on
  one model, roughly +$25
- Where the write-up lives, and whether the construct-gap caveat in README.md
  is stated plainly enough for a reader who has not seen this conversation
