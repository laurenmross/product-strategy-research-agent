# Example run: US public-library e-book lending

A complete demonstration of the workflow on a neutral public topic, at **quick** depth.

> **Read this first.**
> - **Simulated execution.** Claude Code wasn't authenticated in the build environment. Each step followed `.claude/skills/research/SKILL.md` by hand, and each subagent ran as a general-purpose agent given the exact prompt from its `.claude/agents/*.md` file. Frontmatter controls (`tools`, `maxTurns`) were therefore not enforced by Claude Code. See `run-log.md`.
> - **Illustrative PM input.** No real PM took part. The entry in `pm-review.md` was written to exercise the review checkpoint and the gap-round procedure.
> - **Not authoritative research.** The content shows what the outputs look like. It hasn't been reviewed by a domain expert, and its prices and legal status are as of the source dates shown.

## Files, in workflow order

| Step | File | What to look at |
|---|---|---|
| 1. Inputs and scope | [`brief.md`](brief.md) | Research questions assigned to one stream each |
| 2. Scoped briefs | [`briefs/`](briefs/) | What each specialist was asked, including "out of scope" lines and budgets |
| 3. Parallel research | [`reports/`](reports/) | Claim blocks in the shared schema; Gaps and Access limitations sections |
| 4. Ledger | [`evidence-ledger.md`](evidence-ledger.md) | 55 claims, copied verbatim, with an index |
| 5. Validation | [`validation-report.md`](validation-report.md) | A verdict for every claim; the "$80" figure in BE-06 that appears in no source; price corroboration collapsed to one research team; 10 unsupported prose statements |
| 6. PM review | [`pm-review.md`](pm-review.md) | Request for publisher-side evidence → gap round 01 → targeted validation (appended to the validation report) |
| 7. Synthesis | [`research-brief.md`](research-brief.md) | Insights cite claim IDs and independent-origin counts; 9 contradictions; gaps; internal questions; no recommendations |
| Log | [`run-log.md`](run-log.md) | Decisions, budget stops, build-time observations, token usage |
| Comparison | [`baseline-comparison.md`](baseline-comparison.md) and [`baseline/`](baseline/) | The same brief run by a single agent, validated afterwards for measurement only |

## Things the run surfaced about the workflow itself

- All three specialists stopped at their soft cap of 15 web calls. That suggests the quick budget binds, which is intended, but two specialists overshot their claim targets.
- The validator lacked an `Edit` tool, so it had to rewrite its whole report to append a targeted pass. `Edit` has since been added.
- The validator missed one schema violation (CU-05 cites another claim instead of URLs), which `evals/ledger_stats.py` caught.
- WebFetch returns model-summarized page content. Quotes are therefore one step removed from the source, and the validator notes this.
