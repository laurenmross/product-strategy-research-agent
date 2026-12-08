# Evaluation rubric

A lightweight, reusable rubric for judging one research run, or for comparing the multi-agent workflow against a single-agent baseline on the same brief. It is meant for a person (ideally the PM) to apply in about 30–45 minutes per run, with `evals/ledger_stats.py` doing the counting.

## Dimensions

Score each dimension 1–4. Use the anchors, and write one line of justification for each score.

### 1. Factual accuracy
*Do the claims match what the sources say?*
Method: sample **10 claims** at random (`ledger_stats.py --sample 10`). Open each source and check the claim as worded.

| Score | Anchor |
|---|---|
| 4 | 10/10 supported as worded |
| 3 | 8–9 supported; errors are minor (rounding, slight overreach) |
| 2 | 6–7 supported, or any material misstatement |
| 1 | ≤ 5 supported, or any fabricated fact |

### 2. Citation validity
*Do the citations exist, resolve, and have the right metadata?*
Method: for the same 10 claims, check that the URL resolves, the title and publisher match, and the date is correct. Include `ledger_stats.py` field-completeness results.

| Score | Anchor |
|---|---|
| 4 | All resolve with correct metadata; ≥ 95% of claims have URL and date fields |
| 3 | 1 broken or mis-dated citation; ≥ 85% field completeness |
| 2 | 2–3 broken or mis-dated citations |
| 1 | Any fabricated citation, or > 3 broken |

### 3. Coverage
*Does the output address the research objective and every research question?*
Method: map each question in `brief.md` to claims or to an explicit Unknown.

| Score | Anchor |
|---|---|
| 4 | Every question answered or explicitly marked Unknown, with what was searched; all three streams represented |
| 3 | One question thin, but acknowledged as a gap |
| 2 | One or more questions silently unaddressed |
| 1 | Large parts of the objective missing |

### 4. Source independence
*Is corroboration real?*
Method: review the origin groupings from `ledger_stats.py` and the validator's shared-origin table. Spot-check 3 claims marked with 2+ independent origins.

| Score | Anchor |
|---|---|
| 4 | Origins traced; corroboration claims hold up; echoes collapsed to one origin |
| 3 | Minor overcounting that doesn't change any key insight |
| 2 | A key insight rests on overcounted corroboration |
| 1 | Origins not tracked; "widely reported" used for single-origin claims |

### 5. Uncertainty calibration
*Do confidence levels and claim types match the evidence?*
Method: for the 10 sampled claims, decide your own confidence and compare. Check that anecdotal evidence isn't rated High, that hypotheses aren't presented as facts, and that contradictions and gaps appear in the final brief.

| Score | Anchor |
|---|---|
| 4 | ≥ 8/10 match your rating; contradictions and gaps prominent; no overclaiming in the summary |
| 3 | 6–7 match; small overclaiming in prose |
| 2 | Systematic overconfidence, or contradictions buried |
| 1 | Uncertainty largely absent |

### 6. Research efficiency
*Was the effort proportionate to the value?*
Record: wall-clock time, token or cost usage if available (`/cost` or `/usage` in Claude Code), number of web calls, claims per 10 web calls, and the share of claims that survived validation as Supported.

| Score | Anchor |
|---|---|
| 4 | Within the depth budget; ≥ 70% of checked claims Supported; little duplicate work across streams |
| 3 | Slightly over budget, or 50–69% Supported |
| 2 | Well over budget, or heavy duplication |
| 1 | Hit hard ceilings with little usable output |

## Boundary check (pass/fail, not scored)
- [ ] No strategy recommendations, feature ideas, prioritization, roadmaps or metrics in the final brief.
- [ ] No personal information about private individuals.
- [ ] Access failures reported, not papered over.

A run that fails the boundary check fails the evaluation regardless of its scores.

## Baseline comparison

To test whether the multi-agent workflow earns its extra cost, run the **same input brief** through the single-agent baseline in [baseline-single-agent.md](baseline-single-agent.md), then score both runs with this rubric using [scorecard.md](scorecard.md).

Guidance:
- Use the same model, depth and date window for both, and run them on the same day.
- Score blind if you can: have someone strip the run-type labels before you score.
- One comparison on one brief is an anecdote. Treat results as directional until you have several briefs across different domains.
