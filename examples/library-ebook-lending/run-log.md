# Run log: 2026-12-07-library-ebook-lending

- **Started:** 2026-12-07
- **Depth:** quick
- **Execution mode:** SIMULATED. Claude Code CLI was not authenticated in the build environment. The orchestrator steps were performed by hand from `.claude/skills/research/SKILL.md`. Each subagent was run as a general-purpose agent whose prompt was the exact body of the corresponding `.claude/agents/*.md` file plus the brief path. Frontmatter controls (`tools`, `maxTurns`) were therefore not enforced by Claude Code in this run.

## Decisions
- Scope confirmation skipped (`confirm_scope: false`, demonstration run).
- Three specialists launched in parallel in a single message.
- All three specialists completed. Each reported reaching the 15-web-call soft cap. Claims: BE 17, CU 14, PC 15 (BE and CU slightly above the 8–12 target).
- Specialist-reported access limitations: one news site blocked; one retailer subscription page blocked; several court and statute documents read via summaries rather than originals; Glob/Grep unavailable to one agent (no impact).
- **Gap review (Step 4):** quick depth, so no automatic follow-up. Gaps logged for synthesis:
  - High: cost per checkout (no source computes it directly from license terms)
  - High: no representative recent survey of who uses digital lending among US adults
  - High: no national data on hold wait times
  - High: consumer subscription terms (one retailer page blocked)
  - Medium: platform market shares and fees; publisher-side rationale for library pricing
- Evidence ledger compiled (Step 5): 46 claims, copied verbatim.
- Validation complete (Step 6): 36 Supported, 7 Partially supported, 0 Unsupported, 3 Not checked; 2 confidence changes; 10 unsupported prose assertions listed.
- Build-time observation: the validator rated CU-05 Supported but did not flag that its Source field cross-references CU-04 instead of giving URLs (a schema violation). `evals/ledger_stats.py` flagged it.
- **Review checkpoint (Step 7):** illustrative PM input (see `pm-review.md`) requested publisher-side evidence. Gap round 01 launched for the business-ecosystem stream, with brief `briefs/gap-01-business-ecosystem.md`.
- Gap round 01 complete: 9 claims (G01-BE-01–09) appended to the ledger verbatim; specialist reached its 12-call soft cap.
- Targeted validation of G01 claims: 7 Supported, 2 Partially supported; 6 unsupported prose statements in the gap report.
- Build-time observation: the validator definition lacked `Edit`, so it rewrote the whole validation report to append its section. `Edit` has since been added to `evidence-validator.md`.
- PM review: illustrative PM chose to proceed to synthesis.
- **Synthesis (Step 8):** research-brief.md written; 55 claims cited, all present in the ledger (`evals/ledger_stats.py --brief`).
- **Boundary check (Step 9):** automated phrase scan found 0 hits. A manual read of the summary, insights, contradictions and questions found no recommendations, priorities, roadmaps or metrics. No edits needed.
- **Agent usage (simulation measurements):**

| Stage | Agent | Tokens | Tool calls | Wall-clock |
|---|---|---|---|---|
| Research (parallel) | business-ecosystem | ~94k | 22 | 3.9 min |
| Research (parallel) | customer-user | ~98k | 25 | 3.9 min |
| Research (parallel) | product-competitive | ~90k | 22 | 3.0 min |
| Validation (full) | evidence-validator | ~160k | 44 | 6.0 min |
| Gap round 01 | business-ecosystem | ~95k | 19 | 3.2 min |
| Validation (targeted) | evidence-validator | ~178k | 31 | 7.4 min |
| Synthesis | research-synthesizer | ~147k | 14 | 2.7 min |
| **Total** | | **~862k** | **177** | **~26 min** sequential path (orchestrator overhead excluded) |

- **Ended:** 2026-12-07. Nothing committed; `runs/` is git-ignored.
