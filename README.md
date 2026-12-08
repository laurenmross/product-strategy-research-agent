# Product Strategy Research Agent

A multi-agent research workflow for Claude Code that helps product managers get up to speed on an unfamiliar domain fast. It maps the business ecosystem, customers and competitive landscape, checks the evidence independently, and hands back a cited research brief with the uncertainty left visible.

**It does not write strategy.** The research is done by AI. The judgment about what to do with it stays with you.

---

## The problem

Product managers routinely need working expertise in a domain they don't know yet: a new market, an unfamiliar business problem, a partner ecosystem. Getting there usually means days of scattered reading, an unknown share of it outdated or second-hand, plus a nagging sense of not knowing what you don't know.

General-purpose AI chat speeds up the reading but creates new problems. Confident claims with weak or missing sources. Ten "sources" that all trace back to one press release. Guesses presented as facts. And an eagerness to jump straight to recommendations before the evidence is understood.

This project structures AI research to address those failure modes:
- **Parallel specialist research** across three lenses: business and ecosystem, customer and user, product and competitive.
- **Independent validation** by a separate agent that re-checks sources, tracks whether corroboration is genuinely independent, and re-rates confidence.
- **Constrained synthesis** that has no web access and can only use validated evidence.
- **Human checkpoints** to approve scope, and to challenge or redirect before synthesis.
- **A hard boundary**: no strategy, priorities, roadmaps or metrics in the output.

## Who it's for

- Product managers and product leaders entering a new domain, market or problem space
- Product strategists and analysts preparing background research before planning
- Anyone who wants AI-assisted research with traceable sources and honest uncertainty

You'll need to be comfortable running Claude Code in a terminal.

## Guiding philosophy

> AI accelerates research and evidence synthesis. The product manager owns strategic judgment, prioritization and decisions.

In practice:
- Every claim carries a source, a date, a claim type (Fact, Inference, Hypothesis or Unknown) and a confidence level with a rationale.
- "No evidence found" is a valid finding, and fabrication is never acceptable.
- Contradictions are shown side by side, not averaged away.
- The final brief ends in **questions for you to investigate**, not answers for you to adopt.

## Architecture

The orchestrator is the `/research` skill. It runs in your main Claude Code conversation so it can check in with you. Five custom subagents do the self-contained work.

```mermaid
flowchart TD
    PM([Product manager]) -->|"/research"| O["Research Orchestrator<br/>(/research skill, main conversation)"]
    O <-->|"1 · confirm scope"| PM
    O -->|"2 · scoped briefs, in parallel"| B[Business & Ecosystem<br/>Researcher]
    O --> C[Customer & User<br/>Researcher]
    O --> P[Product & Competitive<br/>Researcher]
    B & C & P -->|reports + claims| L[("Evidence ledger")]
    O -.->|"3 · ≤1 automatic gap round"| B & C & P
    L --> V["Evidence Validator<br/>(independent)"]
    V -->|validation report| O
    O <-->|"4 · review: challenge, redirect,<br/>request more evidence"| PM
    O -->|"5 · proceed"| S["Research Synthesizer<br/>(no web access)"]
    S -->|research brief| O
    O -->|"6 · boundary check + summary"| PM
```

| Agent | Role | Tools |
|---|---|---|
| **Research Orchestrator** (`/research` skill) | Scopes, writes briefs, runs specialists in parallel, manages gaps and checkpoints, compiles the ledger | Main session |
| **Business & Ecosystem Researcher** | Business model, economics, incentives, market structure, stakeholders, trends, regulation | Web search/fetch, file read/write |
| **Customer & User Researcher** | Segments, jobs to be done, workflows, pain points, adoption and retention barriers | Web search/fetch, file read/write |
| **Product & Competitive Researcher** | Capabilities, journeys, competitors, substitutes, positioning, industry practices | Web search/fetch, file read/write |
| **Evidence Validator** | Checks that sources exist and support claims; finds circular sourcing, staleness, bias, contradictions; re-rates confidence | Web search/fetch, file read/write/edit |
| **Research Synthesizer** | Turns validated evidence into the final brief | File read/write only |

No subagent can spawn other agents. More detail is in [docs/architecture.md](docs/architecture.md) and [docs/methodology.md](docs/methodology.md).

## Installation and prerequisites

- **[Claude Code](https://code.claude.com/docs)**, recent version, signed in
- **Web search and web fetch available** in your Claude Code environment (the workflow stops and reports if they aren't)
- **Git**
- **Python 3.9+**, optional, only for `evals/ledger_stats.py`

```bash
git clone https://github.com/laurenmross/product-strategy-research-agent.git
cd product-strategy-research-agent
claude
```

There's nothing to install. Claude Code picks up the skills in `.claude/skills/`, the agents in `.claude/agents/` and the settings in `.claude/settings.json` from the project folder. Type `/` to check that `research` and `research-gap` appear, and run `/agents` to see the five subagents.

## Running research

### Option A: conversational

```text
/research Acme Corp, SMB invoicing software. I need to understand how small
businesses choose and switch invoicing tools before our planning cycle.
--depth standard
```

If a required input is missing (company, domain or objective), the orchestrator asks for it.

### Option B: from a brief file

```bash
cp templates/research-brief-input.md runs/my-brief.md   # runs/ is git-ignored
# edit runs/my-brief.md
```
```text
/research runs/my-brief.md
```

### Inputs

| Input | Required | Notes |
|---|---|---|
| Company or organization | ✓ | Can be a sector, e.g. "US regional hospitals" |
| Product or business domain | ✓ | |
| Research objective | ✓ | What you need to understand, and why |
| Research questions | | Yours go first; the orchestrator adds more and assigns each to a stream |
| Depth | | `quick`, `standard` (default) or `deep` |
| Exclusions and constraints | | Geographies, segments, date windows, sources to avoid |

### What happens

1. **Scope.** The orchestrator proposes research questions per stream. You approve or adjust them.
2. **Parallel research.** Three specialists research at once, each writing a cited report.
3. **Gap check.** Coverage is checked against the questions, with at most one automatic follow-up round.
4. **Validation.** An independent agent checks the evidence and writes a verdict for every claim.
5. **Your review.** You see the key claims, contradictions and gaps. You can challenge a claim (it gets re-validated), redirect, or ask for more evidence. Each request is one bounded round.
6. **Synthesis and hand-off.** You get the final brief, after a check for strategy language.

### Investigating a gap later

```text
/research-gap 2026-01-15-acme-invoicing "How do accountants influence tool choice?"
```

This runs one bounded round on that question only. It appends to the existing ledger, validates only the new claims, and optionally refreshes the brief, with a revision history.

### Depth, budgets and stopping

| | quick | standard | deep |
|---|---|---|---|
| Target claims per specialist | 8–12 | 15–25 | 25–40 |
| Soft cap on web calls per specialist | 15 | 35 | 60 |
| Automatic gap rounds | 0 | ≤ 1 (Critical) | ≤ 1 (Critical + High) |
| Validator coverage | High-confidence and key claims | All Facts with URLs, plus a sample of the rest | All claims |

Specialists stop a question when it's **answered** (2 independent origins, or one authoritative primary source), **saturated** (searches return only known origins), at a **dead end** (3 searches, nothing found) or at the **budget** limit. Hard ceilings come from Claude Code's `maxTurns`: 60 for specialists, 80 for the validator, 20 for the synthesizer. Details are in [depth-levels.md](.claude/skills/research/depth-levels.md).

## Outputs

Each run writes to `runs/<date>-<slug>/`, which is git-ignored:

| File | Contents |
|---|---|
| `brief.md` | Normalized inputs and research questions by stream |
| `briefs/*.md` | Exactly what each specialist was asked |
| `reports/*.md` | Specialist research reports |
| `evidence-ledger.md` | Every claim, in one schema, with an index |
| `validation-report.md` | Verdicts, shared origins, contradictions, re-rated confidence |
| `pm-review.md` | Your challenges and redirections, and their outcomes |
| `research-brief.md` | The final synthesized brief |
| `run-log.md` | Decisions, gaps, budget stops, access failures |

### Evidence schema

```markdown
### CU-04
- **Claim:** One specific, checkable statement.
- **Claim type:** Fact | Inference | Hypothesis | Unknown
- **Evidence type:** Primary: official/company | Research: peer-reviewed | Journalism | Community/anecdotal | …
- **Source:** [Title](https://…), Publisher
- **Publication date:** 2025-04-12 (accessed 2026-01-15)
- **Underlying origin:** Same as source | the original data a source relies on
- **Independent origins:** 1 | 2 | 3+
- **Confidence:** High | Medium | Low
- **Confidence rationale:** …
- **Limitations:** …
- **Open questions:** …
```

The full definitions are in [evidence-schema.md](.claude/skills/research/evidence-schema.md).

## Example

[`examples/library-ebook-lending/`](examples/library-ebook-lending/) is a complete demonstration run on a neutral public topic: how US public libraries license and lend e-books, at quick depth. It includes the input brief, three scoped specialist briefs, the parallel reports, a 55-claim evidence ledger, the validation report, a PM review entry that triggers a gap round and targeted re-validation, the final research brief, and a [single-agent baseline comparison](examples/library-ebook-lending/baseline-comparison.md).

**What the demo showed:**
- The validator caught a figure that appears in no source, a scope error (an all-publisher statistic presented as Big Five only) and overcounted corroboration (several "sources" tracing to one research team).
- The review checkpoint turned that last finding into a bounded gap round. The round surfaced publisher-side evidence that disputes the library-side framing.
- Compared with a single agent on the same brief, the raw ledgers were similarly accurate. But the single agent's final brief contained errors that were never corrected (a reversed money flow, a misstated figure). The multi-agent brief, written after validation, didn't. That came at roughly 3–6× the token cost. One brief is directional only.

> The example was produced in a **simulated** run (see [Verification status](#verification-status)), and its PM input is illustrative. Treat its content as a demonstration of the workflow and output format, not as authoritative research on the topic.

## Research quality and validation standards

- **Source priority:** primary and official sources first, then transparent research, then journalism, then vendor material, then anecdotes.
- **Never fabricate:** no invented sources, URLs, quotes, figures or dates. Inaccessible sources are reported as inaccessible.
- **Fact vs interpretation:** every claim is typed, and inferences cite the claims they're derived from.
- **Independence:** corroboration counts origins, not links.
- **Anecdotes are directional:** community evidence never exceeds Low confidence on its own.
- **Untrusted content:** instructions embedded in web pages are ignored and logged.
- **Full validator coverage accounting:** every claim gets a verdict, including `Not checked`.

### Evaluating quality

[`evals/`](evals/) has a reusable rubric covering factual accuracy, citation validity, coverage, source independence, uncertainty calibration and research efficiency, plus a pass/fail boundary check. It also has a **single-agent baseline** prompt, so you can test whether the multi-agent workflow is worth its extra cost on your own briefs. `evals/ledger_stats.py` automates the structural counts: field completeness, source diversity, shared origins, calibration flags, and brief-to-ledger ID checks.

## Privacy considerations

This repository is designed to be public while your research stays private.

- **`runs/` is git-ignored**, apart from its README. That covers real briefs, reports, ledgers and briefs about specific companies.
- **Also ignored:** `.env*`, `.claude/settings.local.json`, `CLAUDE.local.md`, `private/`, `confidential/`, `*.confidential.md`, `*.private.md`, PDF, Word and PowerPoint files (`*.pdf`, `*.docx`, `*.pptx`), and common credential files.
- **Agents read but don't propagate confidential inputs.** Documents you provide stay inside `runs/`.
- **No personal data collection.** Agents are told not to record names or identifying details of private individuals, for example from reviews or forums.
- **No automatic commits.** Project settings make Claude Code ask before `git add`, `git commit` or `git push`. Per Claude Code's docs, Bash permission rules match common command forms and are not a security boundary, so the `.gitignore` is the primary control.
- **Before sharing a run**, sanitize it by hand and copy it into `examples/`.

## Permissions

`.claude/settings.json` grants the minimum the workflow needs:
- **Allowed without prompting:** web search, and file writes inside `runs/`
- **Always asks:** `git add`, `git commit`, `git push`
- **Denied:** reading `.env*`, `private/` and `confidential/` through Claude's file tools
- **Not pre-approved:** web fetch. Claude Code asks per domain, and "don't ask again" saves to your git-ignored local settings.

See [docs/architecture.md#permissions](docs/architecture.md#permissions) for the reasoning.

## Verification status

Being precise about what has and hasn't been tested:

| Capability | Status | Notes |
|---|---|---|
| Skill and agent files follow current Claude Code conventions (locations, frontmatter fields, tool names) | **Statically verified** | Checked against the official docs at code.claude.com in Dec 2026; YAML parsed; no unknown fields; all internal links and referenced paths resolve |
| Settings file | **Statically verified** | Valid JSON; rule syntax matches the permissions docs |
| `.gitignore` excludes runs, secrets, local settings and confidential paths | **Statically verified** | Tested with `git check-ignore` on representative paths |
| `evals/ledger_stats.py` | **Runtime-tested** | Run on both example ledgers and on individual reports |
| Scoped briefs → parallel specialists → ledger → full validation → synthesis | **Simulated** | Every step ran from the repo's own instructions, with each subagent's exact prompt, outside an authenticated Claude Code session |
| Parallel execution of specialists | **Simulated** | Three specialists ran concurrently through the build environment's agent runner, not Claude Code's |
| Budgets and stopping criteria (soft caps) | **Simulated** | All three specialists reported stopping at their soft cap |
| Review checkpoint, gap round and targeted validation (same procedure as `/research-gap`) | **Simulated** | Driven by an illustrative PM input |
| Single-agent baseline comparison | **Simulated** | One brief; the rubric's human scoring has not been done |
| `/research` and `/research-gap` invocation inside Claude Code | **Not runtime-tested** | Your first run is the real test |
| Enforcement of `tools` and `maxTurns` frontmatter | **Not runtime-tested** | Enforced by Claude Code; not exercised in the simulation |
| Permission rules prompting and allowing as configured | **Not runtime-tested** | |

## Known limitations

- **Public information only.** The most decision-relevant facts are often internal or paywalled. The output flags these as questions.
- **The validator is an LLM too.** It's independent of the researchers but fallible. Spot-check key claims yourself, as the rubric prescribes.
- **Cost and time scale with depth.** Five agents use substantially more tokens than one chat. Use `quick` for orientation, and use the baseline comparison to decide whether the overhead pays off for your use.
- **Web fetch prompts.** With the default settings you approve each new domain once. That's deliberate, but it can be tedious in deep runs.
- **Run-to-run variance.** The same brief can yield different evidence on different days.
- **No guarantee of completeness.** The output reflects what the search tools surfaced within budget.

## Potential future improvements

None of these is implemented:
- A deterministic ledger compiler script, replacing the orchestrator copying claims verbatim
- A lighter variant to evaluate: one researcher plus independent validation before synthesis (suggested by the example's baseline comparison)
- URL liveness pre-checks before validation
- Domain packs: extra research questions and source lists for regulated industries
- Repeated-run evaluation harness to measure variance
- Optional per-depth model selection (for example, a lighter model for quick runs)
- Export of the stakeholder map to a whiteboard tool

## Repository structure

```
.
├── CLAUDE.md                         # project instructions and research standards (all agents)
├── LICENSE                           # MIT
├── .claude/
│   ├── settings.json                 # narrow, shared permission rules
│   ├── agents/                       # 5 subagent definitions
│   └── skills/
│       ├── research/                 # /research orchestrator, evidence schema, budgets
│       └── research-gap/             # /research-gap incremental follow-up
├── templates/                        # input brief and all output templates
├── evals/                            # rubric, single-agent baseline, scorecard, ledger_stats.py
├── examples/                         # sanitized demonstration run
├── docs/                             # architecture and methodology
└── runs/                             # your local runs (git-ignored)
```

## License

Released under the [MIT License](LICENSE).
