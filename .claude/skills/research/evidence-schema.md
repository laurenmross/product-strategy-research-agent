# Evidence schema

Every agent uses this schema. Each claim is a Markdown block, which stays readable where a 10-column table would not.

## Claim block

```markdown
### BE-03
- **Claim:** One specific, checkable statement.
- **Claim type:** Fact | Inference | Hypothesis | Unknown
- **Evidence type:** (see list below)
- **Source:** [Title](https://url), Publisher or author organization
- **Publication date:** 2025-04-12 (accessed 2026-12-07)
- **Underlying origin:** Same as source | the original evidence the source relies on, e.g. "Trade association 2024 member survey (via news article)"
- **Independent origins:** 1 | 2 | 3+
- **Confidence:** High | Medium | Low
- **Confidence rationale:** Why this level, in a sentence or two.
- **Limitations:** Sample, scope, recency, incentive or method caveats.
- **Open questions:** What would confirm, refute or sharpen this.
```

### Claim IDs

| Prefix | Owner |
|---|---|
| `BE-` | Business and ecosystem researcher |
| `CU-` | Customer and user researcher |
| `PC-` | Product and competitive researcher |
| `FU-` | Automatic follow-up round inside `/research`, e.g. `FU-BE-01` |
| `GNN-` | PM-requested gap round NN (`/research-gap` or the review checkpoint), e.g. `G01-CU-03` |

IDs never change once assigned. The validator and synthesizer refer to claims by ID.

### Field rules

- **Claim:** atomic and specific. "Market grew" is too vague. "US e-book library circulation rose X% from 2019 to 2023, per source" is right. One claim per block.
- **Multiple sources:** list each on its own line under **Source**, each with its own date. Two sources that trace back to the same original count as one (see *Source independence* below).
- **Underlying origin:** where the evidence actually comes from. A news article reporting a survey has the survey as its origin. A company blog post stating its own numbers is its own origin.
- **Independent origins:** how many genuinely separate origins support the claim, not how many links are cited.
- **Inference:** the Source field lists the claim IDs it is derived from (for example `Derived from BE-02, CU-05`) plus the reasoning in the rationale.
- **Unknown:** the claim states what is unknown. The Source field records what was searched, for example `None found. Searched: "...", "..."`.
- **Publication date:** use the most precise date available. Write `Undated` if none. Always add the accessed date.
- **Quotes:** paraphrase. Any direct quote must be under 15 words and in quotation marks.

## Claim types

| Type | Meaning |
|---|---|
| **Fact** | Directly stated by the cited source. A reader who opens the source finds it. |
| **Inference** | A reasonable conclusion drawn from one or more cited facts, but not stated outright by any source. |
| **Hypothesis** | A plausible explanation or pattern with partial or indirect support. Worth testing. |
| **Unknown** | An important question where no adequate evidence was found. |

## Evidence types

| Evidence type | Examples | Default weight |
|---|---|---|
| Primary: official/company | Annual reports, SEC filings, official docs, pricing pages, company blog announcements | Strong for what the company says or does; weak for claims about its own performance or market position |
| Primary: regulatory/government | Statutes, regulator publications, court filings, government statistics | Strong |
| Primary: dataset | Published datasets with stated methodology | Strong if the method is transparent |
| Research: peer-reviewed | Journal articles, academic working papers | Strong; check sample and date |
| Research: industry/analyst | Analyst reports, trade association surveys, think-tank research | Moderate; check method and sponsor |
| Journalism | Reputable news and trade press | Moderate; stronger when it cites primary data |
| Vendor/marketing | Vendor-sponsored studies, case studies, marketing pages | Weak for general claims (incentive bias) |
| Community/anecdotal | Reviews, forums, social posts, single case studies | Directional only; never representative |
| Background knowledge (unsourced) | General knowledge the agent could not source | Always Low confidence; must be flagged |

## Confidence levels

| Level | Use when |
|---|---|
| **High** | It is current for its domain, no credible contradiction was found, **and either** (a) 2+ independent origins support it, **or** (b) one authoritative primary source states it directly and is the natural authority on the matter (e.g. a regulator on its own rule, a company on its own published price). |
| **Medium** | A credible source supports it, with a caveat: secondary only, somewhat dated, limited sample, or plausible incentive bias. |
| **Low** | Weak, anecdotal, single, dated or indirect support, or an inference across several steps. |

Hypotheses and unknowns are never High.

## Validation verdicts (added by the evidence validator)

| Verdict | Meaning |
|---|---|
| **Supported** | Source exists, is accessible and supports the claim as worded. |
| **Partially supported** | Source supports a weaker, narrower or differently scoped version. The validator states the supportable wording. |
| **Unsupported** | Source exists but does not support the claim, or no source is given for a Fact. |
| **Source not found** | URL fails, or the cited document cannot be located. |
| **Inaccessible** | Paywalled, blocked or fetch failed. Support cannot be judged. |
| **Not checked** | Validator did not check it (state why, e.g. depth budget). |

Flags, any combination: `Outdated`, `Circular source`, `Duplicate evidence`, `Selection/sampling bias`, `Incentive bias`, `Contradicted by <ID or source>`, `Claim type mislabeled`, `Confidence overstated`.

## Freshness defaults

Flag as `Outdated` when older than the following, unless the claim is explicitly historical:

| Claim kind | Threshold |
|---|---|
| Pricing, feature availability, product UI | 12 months |
| Market size, share, adoption metrics | 3 years |
| Regulation | Superseded by any later change |
| Customer behavior research | 5 years, or pre-dates a major market shift |

## Source independence

Corroboration counts only when the origins are independent.

| Situation | Independent origins |
|---|---|
| Three news articles rewriting one press release | 1 |
| An analyst estimate quoted by many outlets, original report not seen | 1 (and flag `Circular source`) |
| A company report plus a trade-press article that only restates it | 1 |
| A government dataset and an unrelated academic study reaching the same result | 2 |
| A vendor survey and an independent survey with similar findings | 2, but note the vendor's incentive bias |
| Several community posts from one forum thread | 1, and anecdotal |

Rules:
1. Trace each claim to its origin where possible, and cite the origin rather than the echo.
2. Fill in **Underlying origin** and **Independent origins** for every claim.
3. Never describe a claim as "widely reported" or "corroborated" when the coverage shares one origin.
4. The validator checks these fields and groups claims that share an origin. Synthesis counts independent origins, not citations.
