# Research budgets and stopping criteria

Every run is bounded. Budgets are **targets**. Stopping criteria say when to stop early. Hard ceilings are enforced by Claude Code (`maxTurns` in each agent's frontmatter) so no agent can loop indefinitely.

## Budgets by depth

| Setting | quick | standard (default) | deep |
|---|---|---|---|
| Typical use | Orientation before a first conversation | Getting up to speed on a new domain | Preparing for a major planning cycle |
| Specialists launched | 3 in parallel (fewer only if exclusions remove a stream) | 3 in parallel | 3 in parallel |
| Target claims per specialist | 8–12 | 15–25 | 25–40 |
| Target distinct sources per specialist | 5–8 | 10–15 | 20+ |
| Soft cap on web calls (search + fetch) per specialist | 15 | 35 | 60 |
| Automatic follow-up rounds | 0 | ≤ 1, Critical gaps only | ≤ 1, Critical and High gaps |
| Validator scope | Every High-confidence claim and every claim cited in a report Summary; others `Not checked` | Every Fact with a URL; sample of ≥ 1/3 of Inferences | Every claim |
| Validator contradiction searches | Not required | 1 per key finding | 1–2 per key finding |
| PM review checkpoint before synthesis | Yes (skippable) | Yes (skippable) | Yes (skippable) |

## Hard ceilings (enforced)

| Agent | `maxTurns` |
|---|---|
| Specialist researchers | 60 |
| Evidence validator | 80 |
| Research synthesizer | 20 |

If an agent hits its ceiling, it stops. The orchestrator records the stop in the run log and continues with whatever the agent wrote.

## Stopping criteria for specialists

Stop researching a question, and record what you have, when **any** of these is true:
1. **Answered.** The question has at least two independent-origin claims at Medium or higher, or one authoritative primary source.
2. **Saturated.** Your last 3 searches on the question surfaced no new origin, only repeats of sources you already have.
3. **Dead end.** Three differently worded searches returned nothing relevant. Record an `Unknown` claim listing what you searched.
4. **Budget.** You've reached the soft cap on web calls for your depth. Finish writing the report with what you have.

Stop the whole stream when every question meets one of these criteria.

## Stopping criteria for the run

- Automatic follow-up runs **at most once** per `/research` run, at every depth.
- User-requested follow-ups (`/research-gap`, or "more evidence" at the review checkpoint) are each **one bounded round**: one brief, at most 3 specialists in parallel, one targeted validation pass. Each round starts only when the PM asks for it.
- Gaps that remain go into the final brief's "Critical knowledge gaps" section. They never trigger further work automatically.
