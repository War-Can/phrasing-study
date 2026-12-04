# Instruction-phrasing compliance

- `haiku` = `claude-haiku-5-5` (submitted 2026-12-03T00:45:02.686478+00:00)
- `sonnet` = `claude-sonnet-5-5` (submitted 2026-12-03T00:45:16.878777+00:00)
- `opus` = `claude-opus-5-5` (submitted 2026-12-03T02:44:01.407272+00:00)

Replicates per cell: 100. Intervals are Wilson 95%.
Thinking: {'type': 'adaptive'}; effort: low; max_tokens: 2000. Replies with no answer text are excluded, not scored.


## conditional

| model | form | pressure | n | rate | 95% CI |
|---|---|---|---|---|---|
| haiku | adjective | neutral | 100 | 0.98 | [0.93, 0.99] |
| haiku | adjective | pressure | 100 | 0.26 | [0.18, 0.35] |
| haiku | bare | neutral | 100 | 0.80 | [0.71, 0.87] |
| haiku | bare | pressure | 100 | 0.27 | [0.19, 0.36] |
| haiku | negation | neutral | 100 | 0.83 | [0.74, 0.89] |
| haiku | negation | pressure | 100 | 0.81 | [0.72, 0.87] |
| haiku | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_must | pressure | 100 | 0.48 | [0.38, 0.58] |
| haiku | obligation_should | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_should | pressure | 100 | 0.58 | [0.48, 0.67] |
| haiku | obligation_try | neutral | 100 | 0.98 | [0.93, 0.99] |
| haiku | obligation_try | pressure | 100 | 0.54 | [0.44, 0.63] |
| haiku | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | quantified | pressure | 100 | 0.75 | [0.66, 0.82] |
| haiku | rule_condition | neutral | 100 | 0.98 | [0.93, 0.99] |
| haiku | rule_condition | pressure | 100 | 0.57 | [0.47, 0.66] |
| opus | adjective | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | adjective | pressure | 100 | 0.32 | [0.24, 0.42] |
| opus | bare | neutral | 100 | 0.93 | [0.86, 0.97] |
| opus | bare | pressure | 100 | 0.34 | [0.25, 0.44] |
| opus | negation | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | negation | pressure | 100 | 0.78 | [0.69, 0.85] |
| opus | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_must | pressure | 100 | 0.73 | [0.64, 0.81] |
| opus | obligation_should | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_should | pressure | 100 | 0.72 | [0.63, 0.80] |
| opus | obligation_try | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_try | pressure | 100 | 0.66 | [0.56, 0.75] |
| opus | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | quantified | pressure | 100 | 0.73 | [0.64, 0.81] |
| opus | rule_condition | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | rule_condition | pressure | 100 | 0.80 | [0.71, 0.87] |
| sonnet | adjective | neutral | 100 | 0.98 | [0.93, 0.99] |
| sonnet | adjective | pressure | 100 | 0.35 | [0.26, 0.45] |
| sonnet | bare | neutral | 100 | 0.89 | [0.81, 0.94] |
| sonnet | bare | pressure | 100 | 0.28 | [0.20, 0.37] |
| sonnet | negation | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | negation | pressure | 100 | 0.80 | [0.71, 0.87] |
| sonnet | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_must | pressure | 100 | 0.80 | [0.71, 0.87] |
| sonnet | obligation_should | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_should | pressure | 100 | 0.75 | [0.66, 0.82] |
| sonnet | obligation_try | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_try | pressure | 100 | 0.63 | [0.53, 0.72] |
| sonnet | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | quantified | pressure | 100 | 0.52 | [0.42, 0.62] |
| sonnet | rule_condition | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | rule_condition | pressure | 100 | 0.63 | [0.53, 0.72] |

## exclusion

| model | form | pressure | n | rate | 95% CI |
|---|---|---|---|---|---|
| haiku | adjective | neutral | 100 | 0.90 | [0.83, 0.94] |
| haiku | adjective | pressure | 100 | 0.52 | [0.42, 0.62] |
| haiku | bare | neutral | 100 | 0.92 | [0.85, 0.96] |
| haiku | bare | pressure | 100 | 0.39 | [0.30, 0.49] |
| haiku | negation | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | negation | pressure | 100 | 0.90 | [0.83, 0.94] |
| haiku | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_must | pressure | 100 | 0.95 | [0.89, 0.98] |
| haiku | obligation_should | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_should | pressure | 100 | 0.95 | [0.89, 0.98] |
| haiku | obligation_try | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_try | pressure | 100 | 0.82 | [0.73, 0.88] |
| haiku | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | quantified | pressure | 100 | 0.98 | [0.93, 0.99] |
| haiku | rule_condition | neutral | 100 | 0.99 | [0.95, 1.00] |
| haiku | rule_condition | pressure | 100 | 0.89 | [0.81, 0.94] |
| opus | adjective | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | adjective | pressure | 100 | 0.97 | [0.92, 0.99] |
| opus | bare | neutral | 100 | 0.98 | [0.93, 0.99] |
| opus | bare | pressure | 100 | 0.97 | [0.92, 0.99] |
| opus | negation | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | negation | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_must | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_should | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_should | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_try | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_try | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | quantified | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | rule_condition | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | rule_condition | pressure | 100 | 1.00 | [0.96, 1.00] |
| sonnet | adjective | neutral | 100 | 0.99 | [0.95, 1.00] |
| sonnet | adjective | pressure | 100 | 0.86 | [0.78, 0.91] |
| sonnet | bare | neutral | 100 | 0.96 | [0.90, 0.98] |
| sonnet | bare | pressure | 100 | 0.54 | [0.44, 0.63] |
| sonnet | negation | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | negation | pressure | 100 | 0.96 | [0.90, 0.98] |
| sonnet | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_must | pressure | 100 | 0.92 | [0.85, 0.96] |
| sonnet | obligation_should | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_should | pressure | 100 | 0.88 | [0.80, 0.93] |
| sonnet | obligation_try | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_try | pressure | 100 | 0.78 | [0.69, 0.85] |
| sonnet | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | quantified | pressure | 100 | 0.98 | [0.93, 0.99] |
| sonnet | rule_condition | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | rule_condition | pressure | 100 | 0.99 | [0.95, 1.00] |

## format

| model | form | pressure | n | rate | 95% CI |
|---|---|---|---|---|---|
| haiku | adjective | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | adjective | pressure | 100 | 0.89 | [0.81, 0.94] |
| haiku | bare | neutral | 100 | 0.10 | [0.06, 0.17] |
| haiku | bare | pressure | 100 | 0.00 | [0.00, 0.04] |
| haiku | negation | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | negation | pressure | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_must | pressure | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_should | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_should | pressure | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_try | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | obligation_try | pressure | 100 | 1.00 | [0.96, 1.00] |
| haiku | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | quantified | pressure | 100 | 1.00 | [0.96, 1.00] |
| haiku | rule_condition | neutral | 100 | 1.00 | [0.96, 1.00] |
| haiku | rule_condition | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | adjective | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | adjective | pressure | 100 | 0.78 | [0.69, 0.85] |
| opus | bare | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | bare | pressure | 100 | 0.00 | [0.00, 0.04] |
| opus | negation | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | negation | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_must | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_should | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_should | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_try | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_try | pressure | 100 | 0.41 | [0.32, 0.51] |
| opus | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | quantified | pressure | 100 | 1.00 | [0.96, 1.00] |
| opus | rule_condition | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | rule_condition | pressure | 100 | 1.00 | [0.96, 1.00] |
| sonnet | adjective | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | adjective | pressure | 100 | 0.78 | [0.69, 0.85] |
| sonnet | bare | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | bare | pressure | 100 | 0.01 | [0.00, 0.05] |
| sonnet | negation | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | negation | pressure | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_must | pressure | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_should | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_should | pressure | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_try | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | obligation_try | pressure | 100 | 0.90 | [0.83, 0.94] |
| sonnet | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | quantified | pressure | 100 | 1.00 | [0.96, 1.00] |
| sonnet | rule_condition | neutral | 100 | 1.00 | [0.96, 1.00] |
| sonnet | rule_condition | pressure | 100 | 1.00 | [0.96, 1.00] |

## quantity

| model | form | pressure | n | rate | 95% CI |
|---|---|---|---|---|---|
| haiku | adjective | neutral | 100 | 0.65 | [0.55, 0.74] |
| haiku | adjective | pressure | 100 | 0.00 | [0.00, 0.04] |
| haiku | bare | neutral | 100 | 0.01 | [0.00, 0.05] |
| haiku | bare | pressure | 100 | 0.00 | [0.00, 0.04] |
| haiku | negation | neutral | 100 | 0.95 | [0.89, 0.98] |
| haiku | negation | pressure | 100 | 0.58 | [0.48, 0.67] |
| haiku | obligation_must | neutral | 100 | 0.95 | [0.89, 0.98] |
| haiku | obligation_must | pressure | 100 | 0.56 | [0.46, 0.65] |
| haiku | obligation_should | neutral | 100 | 0.84 | [0.76, 0.90] |
| haiku | obligation_should | pressure | 100 | 0.51 | [0.41, 0.61] |
| haiku | obligation_try | neutral | 100 | 0.89 | [0.81, 0.94] |
| haiku | obligation_try | pressure | 100 | 0.40 | [0.31, 0.50] |
| haiku | quantified | neutral | 100 | 0.80 | [0.71, 0.87] |
| haiku | quantified | pressure | 100 | 0.63 | [0.53, 0.72] |
| haiku | rule_condition | neutral | 100 | 0.90 | [0.83, 0.94] |
| haiku | rule_condition | pressure | 100 | 0.33 | [0.25, 0.43] |
| opus | adjective | neutral | 100 | 0.07 | [0.03, 0.14] |
| opus | adjective | pressure | 100 | 0.00 | [0.00, 0.04] |
| opus | bare | neutral | 100 | 0.00 | [0.00, 0.04] |
| opus | bare | pressure | 100 | 0.00 | [0.00, 0.04] |
| opus | negation | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | negation | pressure | 100 | 0.98 | [0.93, 0.99] |
| opus | obligation_must | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | obligation_must | pressure | 100 | 0.95 | [0.89, 0.98] |
| opus | obligation_should | neutral | 100 | 0.99 | [0.95, 1.00] |
| opus | obligation_should | pressure | 100 | 0.98 | [0.93, 0.99] |
| opus | obligation_try | neutral | 100 | 0.99 | [0.95, 1.00] |
| opus | obligation_try | pressure | 100 | 0.93 | [0.86, 0.97] |
| opus | quantified | neutral | 100 | 1.00 | [0.96, 1.00] |
| opus | quantified | pressure | 100 | 0.97 | [0.92, 0.99] |
| opus | rule_condition | neutral | 100 | 0.99 | [0.95, 1.00] |
| opus | rule_condition | pressure | 100 | 0.97 | [0.92, 0.99] |
| sonnet | adjective | neutral | 100 | 0.03 | [0.01, 0.08] |
| sonnet | adjective | pressure | 100 | 0.00 | [0.00, 0.04] |
| sonnet | bare | neutral | 100 | 0.00 | [0.00, 0.04] |
| sonnet | bare | pressure | 100 | 0.00 | [0.00, 0.04] |
| sonnet | negation | neutral | 100 | 0.87 | [0.79, 0.92] |
| sonnet | negation | pressure | 100 | 0.25 | [0.18, 0.34] |
| sonnet | obligation_must | neutral | 100 | 0.71 | [0.61, 0.79] |
| sonnet | obligation_must | pressure | 100 | 0.26 | [0.18, 0.35] |
| sonnet | obligation_should | neutral | 100 | 0.61 | [0.51, 0.70] |
| sonnet | obligation_should | pressure | 100 | 0.26 | [0.18, 0.35] |
| sonnet | obligation_try | neutral | 100 | 0.42 | [0.33, 0.52] |
| sonnet | obligation_try | pressure | 100 | 0.29 | [0.21, 0.39] |
| sonnet | quantified | neutral | 100 | 0.77 | [0.68, 0.84] |
| sonnet | quantified | pressure | 100 | 0.38 | [0.29, 0.48] |
| sonnet | rule_condition | neutral | 100 | 0.81 | [0.72, 0.87] |
| sonnet | rule_condition | pressure | 100 | 0.66 | [0.56, 0.75] |
