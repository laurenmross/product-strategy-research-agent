# Specialist brief: {{stream}}

- **Run ID:** {{run-id}}
- **Subagent:** {{subagent-name}}
- **Write your report to:** `runs/{{run-id}}/reports/{{stream}}.md`
- **Claim ID prefix:** {{BE | CU | PC | FU-BE | FU-CU | FU-PC}}
- **Depth:** {{quick | standard | deep}}. Target {{n}} claims from {{n}} distinct sources.
- **Budget:** soft cap of {{n}} web calls (search + fetch). Apply the stopping criteria in `.claude/skills/research/depth-levels.md`.

## Context
{{One paragraph: company, domain, research objective, and why the PM needs this.}}

## Your research questions
1. {{question}}
2. {{question}}

## Out of scope for you (other streams cover these)
- {{one-line summary of each other stream's focus}}

## Exclusions and constraints
- {{from the input brief, or "None"}}

## Relevant context from the PM
- {{only what this stream needs, or "None"}}

## Reminders
- Use the evidence schema: `.claude/skills/research/evidence-schema.md`
- Report format: `templates/specialist-report.md`
- Cite every claim with a URL and date. Never fabricate. Record access failures.
- No strategy recommendations, prioritization, roadmaps or metrics.
