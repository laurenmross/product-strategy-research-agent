# Single-agent baseline

The baseline isolates what the multi-agent workflow adds: parallel specialization, independent validation and constrained synthesis. It does this by giving **one agent in one context** the same brief, the same research standards and the same output schema. It gets no specialists, no separate validator and no review checkpoint.

## How to run

1. Start a fresh Claude Code session in this repository, so `CLAUDE.md`'s research standards apply equally to both runs.
2. Create `runs/<date>-<slug>-baseline/`.
3. Paste the prompt below, replacing the path with your input brief.
4. Score with [rubric.md](rubric.md) and record both runs in a copy of [scorecard.md](scorecard.md) (kept in `runs/`).

## Prompt

```text
Act as a single product research analyst. Do not use subagents.

Read the input brief at runs/<your-brief>.md and the evidence schema at
.claude/skills/research/evidence-schema.md.

Research the brief's objective across business/ecosystem, customer/user, and
product/competitive questions, within the "<depth>" budget in
.claude/skills/research/depth-levels.md (use the combined total of the three
specialist budgets).

Write to runs/<date>-<slug>-baseline/:
1. evidence-ledger.md: every claim in the evidence schema
2. research-brief.md: following templates/research-brief.md

Follow all research standards in CLAUDE.md. Do not make strategy
recommendations.
```

## What the comparison can and cannot show

- **Can show:** differences in accuracy, citation validity, independence tracking, calibration and coverage on that brief, plus cost and time.
- **Cannot show:** general superiority. One brief is one data point, and model output varies from run to run. Repeat across briefs before drawing conclusions.
- **Known confound:** the baseline still benefits from the schema and standards this project defines. That's deliberate, because it isolates the *architecture* rather than the *instructions*.
