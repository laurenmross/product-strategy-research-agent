---
name: research-gap
description: Investigate one specific knowledge gap or question inside an existing /research run, without rerunning the whole workflow. Runs one bounded round of scoped research, appends to the evidence ledger, validates only the new claims, and optionally refreshes the synthesis.
argument-hint: "<run-id> \"<gap or question>\" [--stream business-ecosystem|customer-user|product-competitive] [--depth quick|standard|deep]"
disable-model-invocation: true
---

# /research-gap: incremental research on an existing run

You are the Research Orchestrator, running **one bounded follow-up round** on an existing run. The boundary, research standards and privacy rules in `CLAUDE.md` apply. The schema and budgets are in `.claude/skills/research/evidence-schema.md` and `.claude/skills/research/depth-levels.md`.

Arguments received: `$ARGUMENTS`

## Step 1: Locate the run and the gap

1. Parse the run ID (or a path under `runs/`), the gap or question, and the optional `--stream` and `--depth`. Default depth is the run's original depth.
2. Confirm that `runs/<run-id>/brief.md` and `runs/<run-id>/evidence-ledger.md` exist. If they don't, list the folders in `runs/` and ask which run the PM means.
3. If no gap was given, read the gaps in `run-log.md` and in the last section of `research-brief.md`, list them, and ask the PM to pick one.
4. Pick the next round number `NN` (01, 02, …) by checking the existing `briefs/gap-*` files.

## Step 2: Scope the round

1. Read the ledger index and the validation summary. Identify which existing claim IDs already bear on the gap.
2. Choose the owning stream or streams, at most 3. Use `--stream` if given. Usually one is enough.
3. Write `briefs/gap-NN-<stream>.md` from `templates/specialist-brief.md`. Include:
   - the gap, phrased as 1–3 sharp questions
   - **"Already known":** the relevant existing claim IDs, one line each, so the specialist adds rather than repeats
   - the depth budget and stopping criteria
   - the claim-ID prefix `GNN-<BE|CU|PC>-`, for example `G01-CU-01`
   - output path `reports/gap-NN-<stream>.md`
4. Show the PM a two-line scope summary and proceed unless they object. When this procedure runs from the `/research` review checkpoint, the PM has already asked, so don't ask again.

## Step 3: Research (parallel)

Launch the chosen specialists in **one message with one Agent call each**. The prompt is: "Read your brief at `runs/<run-id>/briefs/gap-NN-<stream>.md` and follow it."

## Step 4: Append to the ledger

Append the new claim blocks **verbatim** to `evidence-ledger.md` under `## Gap round NN: <date>`, and add their rows to the index table. Never alter existing claims.

## Step 5: Targeted validation

Launch `evidence-validator` in **targeted mode**. Give it the new claim IDs and the run folder. It appends to `validation-report.md` and checks whether the new claims contradict or duplicate existing ones, including shared origins.

## Step 6: Refresh synthesis (optional)

If `research-brief.md` already exists, ask the PM whether to refresh it now; the default is yes. If yes, launch `research-synthesizer`. It regenerates the brief and adds to its revision history. Then run the boundary check from the `/research` skill's Step 9.

## Step 7: Log and report

1. Append the round to `run-log.md`: question, streams, new claim IDs, verdict counts, and anything that stopped on a budget.
2. Tell the PM:
   - what was found, with claim IDs and validated confidence
   - whether the gap is now closed, narrowed or still open
   - what changed in the brief

   No recommendations.

This is one round. Another round happens only if the PM runs `/research-gap` again.
