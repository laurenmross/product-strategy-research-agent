# Methodology

## Philosophy

AI is good at finding, reading and organizing large amounts of public evidence quickly. It is unreliable at judging what matters for a specific business, and it is prone to sounding confident about things it hasn't verified. This workflow uses the first strength and guards against the two weaknesses:

- **Speed where it is safe:** parallel research across three lenses.
- **Skepticism by design:** an independent validator re-checks sources.
- **Judgment stays human:** the output ends in findings, contradictions, gaps and questions, never in recommendations.

## The three research lenses

| Lens | Core question | Typical primary sources |
|---|---|---|
| Business and ecosystem | How do money, power and incentives flow? | Filings, official pricing and policy, regulator publications, trade-association data |
| Customer and user | Who needs what, and where does it break down? | Government and academic surveys, transparent industry research, plus qualitative signals |
| Product and competitive | What solutions exist and how do they differ? | Official docs, help centers, changelogs, pricing pages |

The orchestrator gives each research question exactly one owning lens to avoid duplicated effort.

## Evidence model

Every claim follows one schema ([evidence-schema.md](../.claude/skills/research/evidence-schema.md)). Four ideas matter most:

1. **Claim types.** *Fact* (the source states it), *Inference* (derived from cited facts), *Hypothesis* (plausible, partially supported) and *Unknown* (searched for, not found). Keeping these apart is the main defense against synthesis quietly upgrading guesses into facts.
2. **Evidence types with default weights.** A regulator on its own rule is strong. A vendor survey about the need for its product is weak. Reviews are directional only.
3. **Source independence.** Each claim records its *underlying origin* and its number of *independent origins*. Ten articles that rewrite one press release are one origin. High confidence requires two independent origins, or one source that is the natural authority on the matter.
4. **Confidence with rationale.** High, Medium or Low, always explained, and re-rated by the validator.

## Validation

The validator is a separate agent with a separate context. It sees the ledger and the sources, not the researchers' reasoning. It checks:

- **existence:** the URL resolves to the described document
- **support:** the source says what the claim says, with no scope creep, changed numbers or dropped hedges
- **claim-type labeling**
- **freshness,** against domain thresholds
- **source independence:** shared origins collapsed
- **sampling and incentive bias**
- **contradictions** across streams, plus targeted searches for contrary evidence
- **unsupported assertions** in report prose

It must give a verdict for every claim, including `Not checked`, so coverage is visible rather than implied.

## Human control points

| Point | What the PM can do |
|---|---|
| **Scope confirmation** (before research) | Adjust questions, exclusions and depth |
| **Review checkpoint** (after validation, before synthesis) | Challenge a claim, which triggers targeted re-validation. Redirect questions. Request more evidence, which runs one bounded gap round |
| **`/research-gap`** (any time after a run) | Investigate a specific gap in an existing run without rerunning everything |

A PM challenge is a reason to re-check, not evidence. The validator re-examines the source and records the PM's point and its conclusion either way. Unresolved challenges appear in the final brief as open questions.

## What the final brief is and isn't

**It is:** an executive research summary, key insights tied to claim IDs, a stakeholder map, a consolidated evidence table with validated confidence, contradictions, critical gaps, and questions only internal data can answer.

**It is not:** a strategy, a prioritized list, a roadmap or a metrics proposal. The orchestrator runs a boundary check for strategy language before handing off.

## Evaluation

[`evals/rubric.md`](../evals/rubric.md) scores six dimensions (factual accuracy, citation validity, coverage, source independence, uncertainty calibration and research efficiency) plus a pass/fail boundary check. [`evals/baseline-single-agent.md`](../evals/baseline-single-agent.md) defines a single-agent comparison on the same brief. [`evals/ledger_stats.py`](../evals/ledger_stats.py) automates the structural counting.

## Known methodological limits

- **Public evidence only.** Many of the most important facts in any business, such as unit economics, retention and contract terms, aren't public. The workflow surfaces these as internal questions.
- **The validator is also an LLM.** It is independent of the researchers, but it is not infallible. Factual accuracy still needs a human spot check, which is why the rubric samples claims manually.
- **Search is not a census.** Results depend on the search tool and on what is indexed and accessible. Paywalled research is usually invisible.
- **Run-to-run variance.** The same brief can produce different claims on different days.
