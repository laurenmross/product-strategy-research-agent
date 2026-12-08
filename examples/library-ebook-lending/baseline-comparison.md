# Baseline comparison: multi-agent workflow vs single agent

- **Brief:** `brief.md` in this folder (US public-library e-book lending; quick depth)
- **Date:** 2026-12-07 · **Same model for every agent**
- **Execution:** simulated (see `run-log.md`). Both runs used the same environment and tools.
- **Evaluator:** the build process, not blind. Rubric scores are left for a human evaluator (see below).

> **One brief is one data point.** Treat everything here as directional, not as evidence that one approach is generally better.

## What was compared

| | Multi-agent workflow | Single-agent baseline |
|---|---|---|
| Procedure | 3 parallel specialists → ledger → independent validation → PM checkpoint (1 gap round + targeted validation) → synthesis | One agent researched and wrote the ledger and brief ([prompt](../../evals/baseline-single-agent.md)) |
| Independent validation before the brief was written | Yes | No |
| Post-hoc validation for this comparison | n/a | Yes: the same validator agent was run over the baseline afterwards, **only to measure it**. The baseline's brief was not revised |

Not apples to apples: the multi-agent run includes one extra gap round (9 claims) prompted by the illustrative PM input. The figures below separate round 1 where that matters.

## Measurements

| Metric | Multi-agent | Baseline |
|---|---|---|
| Tokens (all agents) | ~862k (round 1 research + validation: ~442k) | ~147k (plus ~139k for post-hoc validation, comparison only) |
| Tool calls | 177 | 54 |
| Wall-clock | Research ~4 min in parallel; ~26 min across all stages | ~9 min |
| Web calls in research | 45 (3 × 15, each at its soft cap) + 12 gap round | 46 (cap 45) |
| Claims | 46 round 1 + 9 gap round = 55 | 54 |
| Sources containing a URL | 84% | 81% |
| Distinct source domains | 24 | 24 |
| Ledger claims Supported / Partially / Unsupported | Round 1: 36 / 7 / 0 (3 Not checked). With gap round: 43 / 9 / 0 | 44 / 7 / 0 (3 Not checked) |
| Fabricated sources found | 0 | 0 |
| Heuristic calibration flags (`ledger_stats.py`) | 0 | 2 (High confidence on a single non-primary origin) |
| Shared-origin problems found by the validator | Price "corroboration" collapsed to one research team | Corroboration mostly correct; library-advocate skew noted |
| **Errors that reached the final brief** | None found by the build-time read-through; corrected wording used; 16 unsupported prose statements excluded | Validator found: money flow reversed in the Executive summary; a misstated figure carried into the evidence table; an Unknown stated as fact; 4 unsupported prose assertions |
| Contradictions section in final brief | 9 items, including publisher-side vs library-side | Present, fewer items; no publisher-side evidence beyond older sources |
| Boundary check (no strategy) | Pass | Pass |

## Observations

1. **Ledger accuracy was similar.** Both agents sourced carefully under the same standards and schema, and the validator found no fabrication in either. On this brief, the specialist split did not by itself produce more accurate claims.
2. **The difference was in the final brief.** In the baseline, the same agent wrote the claims and the brief, and its errors and overreach went straight to the reader: a reversed money flow and a misstated figure. In the multi-agent run, validation came *before* synthesis, and the synthesizer had no web access. So the brief used corrected wording and dropped prose the validator flagged as unsupported.
3. **The independence check changed a conclusion.** The multi-agent validator showed that the "libraries pay more" evidence, which looked well corroborated, all came from one research team and library-side sources. That finding prompted the PM's request for publisher-side evidence, which surfaced a contrary 2026 study the baseline didn't find.
4. **The cost is real.** The multi-agent run used roughly 3× the baseline's tokens for round 1 alone and about 6× in total, mostly in validation. Parallel research was faster, but the full pipeline took longer end to end.
5. **The validator also misses things.** It didn't flag CU-05's cross-reference citation, which `ledger_stats.py` caught. Human spot checks remain part of the rubric.

**Directional verdict:** on this brief, the extra cost bought a **more trustworthy final brief and a better-calibrated view of contested evidence**, not more accurate raw research. A lighter option worth testing is a single researcher plus independent validation before synthesis. It might capture much of the benefit at a fraction of the cost.

## Rubric scores (for a human evaluator)

Not scored by the build process, to avoid self-grading. To score: sample 10 claims from each ledger (`python3 evals/ledger_stats.py <ledger> --sample 10 --seed 1`), apply [`evals/rubric.md`](../../evals/rubric.md), and record the results in a copy of [`evals/scorecard.md`](../../evals/scorecard.md).
