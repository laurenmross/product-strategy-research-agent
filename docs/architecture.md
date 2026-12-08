# Architecture

## Design goals

1. **Native Claude Code only.** Skills, subagents, project settings and `CLAUDE.md`. No external services, databases, frontends or paid APIs beyond your Claude Code plan.
2. **Separation of duties.** The agents that find evidence don't judge it, and the agent that writes the synthesis can't add new evidence.
3. **Bounded by construction.** Effort budgets, stopping criteria, a single automatic follow-up round, and hard turn ceilings.
4. **Human control at the decisions that matter.** Scope confirmation before research, and a review checkpoint before synthesis.
5. **Local by default.** All run artifacts live in a git-ignored folder.

## Components

| Component | File | Runs as | Tools | Turn ceiling |
|---|---|---|---|---|
| Research Orchestrator | `.claude/skills/research/SKILL.md` (`/research`) | Main conversation | Session tools (subject to `.claude/settings.json`) | n/a (interactive) |
| Gap follow-up | `.claude/skills/research-gap/SKILL.md` (`/research-gap`) | Main conversation | Session tools | n/a |
| Business and Ecosystem Researcher | `.claude/agents/business-ecosystem-researcher.md` | Subagent | WebSearch, WebFetch, Read, Write, Glob, Grep | 60 |
| Customer and User Researcher | `.claude/agents/customer-user-researcher.md` | Subagent | same | 60 |
| Product and Competitive Researcher | `.claude/agents/product-competitive-researcher.md` | Subagent | same | 60 |
| Evidence Validator | `.claude/agents/evidence-validator.md` | Subagent | same, plus Edit (for appending targeted passes) | 80 |
| Research Synthesizer | `.claude/agents/research-synthesizer.md` | Subagent | Read, Write, Glob, Grep (**no web**) | 20 |

None of the subagents has the `Agent` tool, so none can spawn further agents.

### Why the orchestrator is a skill, not a subagent

A subagent orchestrator would add a nesting layer and couldn't hold a conversation with the PM mid-run. Running the orchestrator as a skill in the main conversation keeps the human checkpoints natural: scope approval, challenges, redirection. It also leaves the subagents to do what they are good at, which is self-contained work that returns a result.

### Why the synthesizer has no web access

If the synthesizer could search, it could introduce claims that never went through validation. Without web access, every statement in the final brief must trace to the ledger and validation report.

## Data flow

```mermaid
flowchart TD
    PM([Product manager]) -->|"/research inputs or brief file"| O[Orchestrator skill]
    O -->|scope summary| PM
    PM -->|approve / adjust| O
    O -->|scoped briefs| B[Business & ecosystem]
    O -->|scoped briefs| C[Customer & user]
    O -->|scoped briefs| P[Product & competitive]
    B & C & P -->|reports| O
    O -->|"≤1 automatic gap round"| B & C & P
    O -->|compiles| L[(Evidence ledger)]
    L --> V[Evidence validator]
    V -->|validation report| O
    O -->|"review: key claims, contradictions, gaps"| PM
    PM -->|"challenge / redirect / more evidence"| O
    O -.->|"targeted validation or bounded gap round"| V
    O -->|proceed| S[Research synthesizer]
    S -->|research brief| O
    O -->|"boundary check, summary"| PM
    PM -.->|"later: /research-gap run-id question"| O
```

## Run folder

```
runs/<YYYY-MM-DD>-<slug>/          # git-ignored
├── brief.md                       # normalized inputs and questions by stream
├── run-log.md                     # decisions, gaps, budget stops, failures
├── briefs/                        # exactly what each specialist was asked
│   ├── business-ecosystem.md
│   ├── customer-user.md
│   ├── product-competitive.md
│   ├── followup-<stream>.md       # automatic round, if any
│   └── gap-NN-<stream>.md         # PM-requested rounds
├── reports/                       # specialist outputs (same naming)
├── evidence-ledger.md             # all claims, verbatim, plus index
├── validation-report.md           # verdicts; targeted passes appended
├── pm-review.md                   # PM challenges and redirections
└── research-brief.md              # final synthesis with revision history
```

Writing the briefs to disk keeps a record of what each agent was asked, so you can audit whether the scoping was appropriate.

## Permissions

`.claude/settings.json` is deliberately narrow:

| Rule | Effect | Why |
|---|---|---|
| `allow: WebSearch` | Search runs without prompting | Research is search-heavy, and search is read-only |
| `allow: Edit(/runs/**)` | File writes under `runs/` don't prompt | Agents write reports there. Writes anywhere else still prompt |
| `ask: Bash(git add *)`, `Bash(git commit *)`, `Bash(git push *)` | Always asks | No silent commits or pushes. Not a security boundary: other spellings of git commands aren't matched (per Claude Code docs) |
| `deny: Read(./.env)`, `Read(./.env.*)`, `Read(./private/**)`, `Read(./confidential/**)` | Blocks file-tool reads | Keeps credentials and marked-confidential folders out of agent context |

**WebFetch is not pre-approved.** Claude Code asks once per domain, and with "don't ask again" it saves the approval to `.claude/settings.local.json`, which is git-ignored. That is more prompting, but it avoids blanket permission for agents to fetch any URL, a common prompt-injection exfiltration path. If you prefer fewer prompts, add specific `WebFetch(domain:…)` rules to your local settings.

## Budgets

See [`.claude/skills/research/depth-levels.md`](../.claude/skills/research/depth-levels.md). Summary:
- **Soft budgets** (claims, sources, web calls) are written into each specialist brief.
- **Stopping criteria** cover: answered, saturated, dead end, budget reached.
- **One automatic follow-up round**, at most.
- **Hard ceilings** come from Claude Code's `maxTurns` frontmatter.
- **PM-initiated rounds** run only on request, and each is bounded.
