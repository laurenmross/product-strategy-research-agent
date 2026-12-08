# Research brief: US public library systems (sector-level), e-book and digital audiobook lending

- **Run ID:** 2026-12-07-library-ebook-lending
- **Date:** 2026-12-07
- **Depth:** quick (plus one PM-requested gap round on the business-ecosystem stream)
- **Research objective:** Build working domain knowledge of how public-library digital lending works: who pays whom, why popular titles often have long hold queues, how patrons experience the service, and how it compares with consumer alternatives. This is background for a product manager new to the space, before any strategy work.

> This brief summarizes validated public evidence. It contains no strategy recommendations, priorities or metrics. Those decisions belong to the product manager. Claim IDs refer to `evidence-ledger.md`, and confidence levels are the validator's ratings from `validation-report.md`. Where the validator corrected a claim's wording, this brief uses the corrected wording.

## Executive research summary

- **The PM's starting belief ("library e-books cost libraries more") holds per copy, but it depends on the unit.** Per title, library e-book licenses for popular titles cost roughly 2.7–5× the comparison price, and most Big Five e-book licenses expire (BE-01, BE-03 as corrected, BE-06 as corrected, PC-07, PC-08). Per checkout, one analysis of FY2022 government data finds the median electronic cost about 35% above print, and that analyst argues it is not overpriced (PC-10, PC-11 as corrected). **Medium confidence.** Every source on the per-copy premium is on the library side, and all title-level price data is from August 2024 or earlier.
- **The publisher side, gathered at the PM's request, disputes the framing but not the figures.** AAP, the Authors Guild and an AAP/Authors Guild-commissioned 2026 study argue there is no market failure, lending substitutes for sales, and terms belong in private negotiation under federal copyright (G01-BE-01, G01-BE-03 to G01-BE-07). No publisher-side source disputes the per-title prices or explains how specific price points or metered terms are set. **Medium confidence**, and both sides' evidence comes from interested parties.
- **No source tests whether license pricing causes hold queues.** Queues follow structurally from one-copy/one-user and metered licensing, while pay-per-use models replace queues with library budget caps (PC-04, PC-05). The price-to-queue link the PM asked about remains untested by either side (validation report, Targeted pass).
- **Demand is growing and shifting toward audio.** US median e-circulation per person rose 84% from FY2018 to FY2023 (CU-01, **High**). OverDrive's global network shows audiobooks growing faster than e-books in 2024–2025 (CU-04, CU-05, **Medium**, vendor self-report).
- **Patron friction goes beyond waits.** Documented issues include waits (27-day average at one large system, CU-07), titles that cannot be licensed at any wait (Amazon/Audible exclusives, CU-10), and not knowing how to access digital collections (CU-11). **Medium confidence**, mostly from one author team and a 13–40 age sample.
- **State efforts to regulate publisher terms have been blocked or are dormant.** Maryland's law was held preempted (BE-13), New York's bill was vetoed (BE-14), and Connecticut's 2025 law restricts library contract terms but waits on a 7-million-population trigger (BE-15 as corrected, BE-16). Whether that trigger has been met after Rhode Island's 2026 legislative action is unknown.
- **Major unknowns:** platform market shares (BE-12), a representative survey of US adult digital borrowers and national wait-time data (CU-14), an independent estimate of lending's effect on sales (G01-BE-08), current (2025–2026) library prices, and Kindle Unlimited's current terms (PC-14).

## Key domain insights

### 1. Per copy, popular library e-book licenses cost several times the consumer or print price and mostly expire. All of the evidence for this comes from the library side.
- **Supporting claims:** BE-01, BE-03 (as corrected), BE-05, BE-06 (as corrected), BE-07, PC-07, PC-08, PC-09, CU-13 · **Independent origins:** 3 (the CIL research team, ULC, Connecticut officials). All are library-side. PC-09 shares lead authors with PC-07 and is not independent.
- **Confidence:** Medium, because the essential inputs (BE-01, BE-03, BE-07, BE-06) are Medium. BE-05 (Low, unsourced) and PC-09 (Low, second-hand, December 2023 prices) are supporting only.
- **Type:** Inference (BE-06 as corrected: "roughly 2.7–5× the comparison price"; no single source states the range).
- **Nuance:** The baselines are mixed. BE-01's 2.66× is against *print*, and the only direct consumer e-book comparisons are ULC's unsourced figure (BE-05) and the older PC-09 dataset. 82.7% metered applies to all 185 available e-book titles, not Big Five only. Only 8 of 150 available Big Five titles were perpetual (BE-03 as corrected). Audiobooks differ: about 81% were perpetual (BE-04). Prices are from August 2024 or earlier, past the 12-month pricing threshold. The publisher side does not dispute these figures. Its one quantitative counterpoint, that "cost per license fell" (G01-BE-07), comes without a metric, source or period.

### 2. Whether library e-books "cost more" depends on the unit: per title, per checkout or per read.
- **Supporting claims:** BE-01, PC-07, PC-09, PC-10, PC-11 (as corrected), G01-BE-02 · **Independent origins:** 2 for the per-title/per-checkout contrast (the CIL team and Coffman's analysis of IMLS data), plus Macmillan's 2019 per-read figure.
- **Confidence:** Medium, because the per-checkout side rests on one analyst's calculation (PC-10), and the per-title side rests on one research team.
- **Type:** Inference.
- **Nuance:** PC-10's "electronic" category is broader than e-books. In the validator's illustrative arithmetic, BE-01's $47.69 average over a 26-checkout license is about $1.83 per checkout, which is compatible with Macmillan's 2019 statement of "well under $2" average revenue per library read (G01-BE-02). Most metered titles expire by time rather than by count (BE-03), so this is not a general per-read cost. The validator puts the same question to the PM: library sources use price per title, the publisher study uses cost per license and sales displacement, and Macmillan uses revenue per read.

### 3. Hold queues follow from how libraries license, and pay-per-use models swap queues for budget caps. No source tests whether the price premium itself causes the queues.
- **Supporting claims:** PC-02, PC-03, PC-04, PC-05, BE-03, CU-07, CU-08 · **Independent origins:** 2 (OverDrive and hoopla documentation) for the mechanism. Queue evidence is one library (CU-07) plus one vendor's 2020 figure (CU-08).
- **Confidence:** Medium for the mechanism (PC-05). Low for queue scale nationally, because CU-07 is a single well-resourced system and CU-08 is Low (2020, global, vendor).
- **Type:** Inference.
- **Nuance:** One-copy/one-user and most metered licenses allow one borrower per copy, so demand beyond copies becomes a queue. Cost Per Circ and hoopla Instant lend immediately but stop when the library's monthly or daily budget runs out (PC-03, PC-04). At Cuyahoga the e-book hold ratio is 6:1 against 3:1 for print (CU-07). The PM's challenge asked whether the price premium explains queues. The gap round did not settle that: the 2026 publisher-commissioned study treats waitlists as a condition of its estimates, not as an outcome (validation report, Targeted pass). This raises the question of whether queue length tracks price, copy count, license model or library budget, and no public source here separates them.

### 4. Digital lending is growing steadily, audio is growing faster than e-books, and audio licenses are more often perpetual.
- **Supporting claims:** CU-01, CU-02 (as corrected), CU-03, CU-04, CU-05, BE-02, BE-04 · **Independent origins:** 3 (IMLS, OverDrive releases, the CIL team).
- **Confidence:** Medium, because the format split (CU-05) is vendor self-report covering a global network that includes schools. The US growth trend itself (CU-01) is High.
- **Type:** Inference. No source links audio's faster growth to its licensing terms. That connection is this brief's juxtaposition, not a finding.
- **Nuance:** Physical circulation is still about 4× electronic by median (CU-03). Suburban median e-circulation doubled (CU-02 as corrected). OverDrive's growth slowed from +33% (2020) to +17% (2024) and about +10% (2025) (CU-04). In 2020, e-books grew faster than audiobooks (validator note on CU-05). Audiobooks cost libraries about 3.6× the consumer price per copy (BE-02) but are mostly perpetual (BE-04). What drives the shift toward audio is unknown (CU-05 open question).

### 5. Patron friction includes waits, titles that libraries cannot license, and low awareness of how to get started. Waits do not appear to stop most young adult borrowers.
- **Supporting claims:** CU-06, CU-07, CU-09, CU-10, CU-11, CU-12, PC-01, PC-06 · **Independent origins:** 3 (the ALA/PSU author team, HCPL, Pew 2011 as historical), plus OverDrive documentation for the sign-up flow.
- **Confidence:** Medium, because current evidence comes mostly from one author team using a non-probability 13–40 sample fielded in March 2022. CU-12 is Low and historical.
- **Type:** Fact-based, with an inferred ranking left open.
- **Nuance:** 83% of 13–40-year-olds say waits don't deter them, yet 75% consider a wait of a week or less "long" (CU-09). A majority of digital non-users in that survey didn't know how to access digital collections (CU-11). Amazon-imprint, Audible-exclusive and KU-exclusive titles are largely unavailable to libraries, as of 2023–2024 (CU-10, PC-06). No source ranks these pain points by frequency. The CU report's statement that hold queues are "the most documented pain point" is not supported. The only ranked dataset (CU-12, 2011) put missing titles (56%) above waiting lists (52%). There is no evidence here on older adults (CU-14).

### 6. Publishers and libraries disagree on framing, venue, remedy and sales effect, not on the price figures. Each side's evidence is concentrated in a few interested parties.
- **Supporting claims:** G01-BE-01, G01-BE-02, G01-BE-03, G01-BE-04, G01-BE-05, G01-BE-06 (as corrected), G01-BE-07, G01-BE-08, G01-BE-09 (as corrected), BE-13, BE-15 · **Independent origins:** publisher side effectively 3 (AAP, the Authors Guild, which co-commissioned the Secretariat study, and Macmillan 2019). Library side as in Insight 1.
- **Confidence:** Medium, because the positions are directly sourced (G01-BE-01 and G01-BE-03 are High as records of stated positions), but the empirical core rests on one industry-commissioned, non-peer-reviewed study.
- **Type:** Inference (G01-BE-09 as corrected).
- **Nuance:** The study reports that a 1-point rise in the library e-book share goes with a roughly 0.85–1.0% fall in print units (state panel, 2013–2023), larger title-level associations in Seattle, and small bestseller coefficients (about −0.19% to −0.28%). Its authors say the causal reading is "necessarily indirect" (G01-BE-04 to G01-BE-06). Pay-per-loan, differential pricing, windowing and tax credits are Authors Guild positions only, while AAP calls for more library funding and market negotiation (G01-BE-03, G01-BE-07). A library-side "discovery" position has no claim in this ledger. No independent US estimate of sales effects was found (G01-BE-08). Macmillan's 2019 embargo was withdrawn in March 2020 (G01-BE-02, historical).

### 7. State laws aimed at publishers have been preempted or vetoed. Connecticut instead restricts the contracts libraries may sign, and its law is dormant pending other states.
- **Supporting claims:** BE-13, BE-14, BE-15 (as corrected), BE-16, BE-17, G01-BE-01 · **Independent origins:** 4 (AAP/Copyright Alliance, the Connecticut statute read directly, UConn Journalism, the US Copyright Office).
- **Confidence:** Medium. BE-15 as corrected is High (statute read), but BE-16 is flagged Outdated and the appeal status of *AAP v. Frosh* is unconfirmed.
- **Type:** Fact-based.
- **Nuance:** Public Act 25-9 bars nine kinds of contract terms. They include loan-count limits combined with loan periods, and duration limits unless a pay-per-use or perpetual option is offered on commercially reasonable terms. It takes effect 60 days after the Secretary of the State, consulting the State Librarian, determines that other states with an aggregate population of at least 7 million have passed substantially similar laws (BE-15 as corrected). It has no price cap. Bills were moving in six states, including Massachusetts, as of May 2026 (BE-16). A 2026-06-12 consortium statement reports Rhode Island legislative passage, with signature status unknown. The Internet Archive ruling (BE-17) concerns unlicensed scan-and-lend. Its effect on library licensing is not established in this ledger. The BE report's statement that the ruling "closed off one unlicensed alternative" is interpretation.

### 8. The intermediary layer is small and may be consolidating toward OverDrive. When a platform exits, patrons bear visible switching costs.
- **Supporting claims:** BE-09 (as corrected), BE-10, BE-11, BE-12 · **Independent origins:** 3 (the CIL team, NISO, San José Public Library).
- **Confidence:** Low, because the consolidation pattern rests on one library's migration, and BE-12 (no market shares) is Not checked.
- **Type:** Hypothesis (consolidation toward OverDrive, per the validator's correction of BE-12).
- **Nuance:** Four vendors were in the 2025 study's scope, and OverDrive was described as "the market leader," without share data (BE-09). Baker & Taylor closed, and Boundless was discontinued on 2025-12-01 (BE-10, BE-11). San José moved its collection to OverDrive, and patrons lost checkouts, holds and history with no export (BE-11). Whether licenses transferred or had to be repurchased is unknown. An unfetched trade report suggests Amazon may be expanding its library business (validator note on BE-12), which bears on the consolidation framing.

## Stakeholder and ecosystem map

```mermaid
flowchart LR
  PUB["Publishers (Big Five, indie)"] -- "licenses: mostly metered e-books, mostly perpetual audio (BE-03, BE-04)" --> VEN["Platforms: OverDrive/Libby, hoopla, cloudLibrary, Palace (BE-09)"]
  VEN -- "license and per-circ fees (PC-04, PC-07)" --> PUB
  LIB["Public libraries"] -- "license purchases, CPC budgets (BE-07, PC-03, PC-04)" --> VEN
  VEN -- "catalog access, lending rules (PC-01–PC-04)" --> LIB
  LIB -- "free access with card; holds, caps (PC-01, PC-02, PC-05)" --> PAT["Patrons"]
  PAT -- "demand, holds (CU-01, CU-07)" --> LIB
  GOV["Taxpayers / local and state funding"] -- "collection budgets (BE-07, BE-08, CU-13)" --> LIB
  PUB -- "consumer sales (G01-BE-04)" --> PAT
  SUB["Consumer substitutes: Audible, Spotify (PC-12, PC-13)"] -- "paid immediate access (PC-15)" --> PAT
  AMZ["Amazon / Audible exclusives"] -. "not licensed to libraries (CU-10, PC-06)" .-> LIB
  STATE["State legislatures"] -. "contract-term laws, preempted or dormant (BE-13–BE-16)" .-> LIB
  TRADE["AAP, Authors Guild"] -. "litigation, commissioned study (G01-BE-01, G01-BE-04)" .-> STATE
  ADV["Library advocates: ULC, ALA, ReadersFirst-linked researchers"] -. "price research, legislation (BE-01, BE-05, CU-13)" .-> STATE
```

| Stakeholder | Role | What they want (evidence) | Leverage / constraints | Claims |
|---|---|---|---|---|
| Big Five publishers | Rights holders. Set license models and prices | Control of timing, pricing and format for a return on investment. Concern that lending cannibalizes sales | Choose terms (mostly metered e-books). Federal copyright preemption has defeated state mandates | BE-03, BE-13, G01-BE-01, G01-BE-02 |
| Smaller and independent publishers | Rights holders | Not directly evidenced | Mostly perpetual e-book licenses in the 2024 sample (27 vs 9) | BE-03 |
| Trade and author bodies (AAP, Authors Guild) | Advocacy, litigation, commissioned research | Private negotiation, more library funding. The Authors Guild also supports pay-per-loan, differential pricing, possible windowing and tax credits | Won *AAP v. Frosh*. Co-commissioned the 2026 study | G01-BE-01, G01-BE-03, G01-BE-07, BE-13 |
| Platforms (OverDrive/Libby, hoopla, cloudLibrary, Palace) | Intermediaries between publishers and libraries. Patron-facing apps | Not directly evidenced. OverDrive self-reports record growth | OverDrive described as market leader. Terms available vary by vendor. Baker & Taylor/Boundless exited in 2025 | BE-09, BE-10, BE-11, CU-04, PC-04 |
| Public libraries | Buyers and lenders | Lower prices, perpetual or less restrictive terms (advocacy positions) | Can only buy models publishers offer. Budget-limited. Digital about 27% of materials budgets (2021 estimate) | BE-05, BE-07, CU-13 (as corrected), PC-06 |
| Library advocates (ULC, ALA/PSU, CIL authors) | Research and legislative advocacy | State laws on contract terms, lower prices | Produce nearly all public price evidence | BE-01, BE-05, BE-08, CU-13 |
| Patrons | End users | Free access. Short waits (75% of 13–40s call a week or less "long") | Waits, caps and unavailable titles. Low awareness of how to access | CU-06, CU-09, CU-10, CU-11, PC-01 |
| State legislatures / officials | Regulators of library contracts | Varying: Connecticut enacted a conditional law, New York vetoed | Federal preemption. Population trigger | BE-13–BE-16 |
| Consumer substitutes (Audible, Spotify) | Paid alternatives | Not evidenced beyond product terms | Audible $8.99 / $14.95 per month. Spotify 15 hours a month (March 2026, secondary) | PC-12, PC-13, PC-15 |
| Amazon / Audible (as publisher) | Exclusive content owner | Not evidenced | Titles largely unavailable to libraries, except some via Palace (about 400 libraries, 2023) | CU-10, PC-06 |

## Consolidated evidence table

| ID | Claim (validated wording where corrected) | Type | Validated confidence | Indep. origins | Source (date) |
|---|---|---|---|---|---|
| BE-01 | August 2024 sample of 204 titles: library e-book licenses averaged $47.69 vs $17.90 print (2.66×). About 7× print over six years | Fact | Medium | 1 | Blackwell et al., *Computers in Libraries* (2025-07) |
| BE-02 | Same study: audiobooks $77.97 vs $21.79 consumer (3.6×). About 5× over six years | Fact | Medium | 1 | Same (2025-07) |
| BE-03 | Of 185 available e-book titles (all publishers), 153 (82.7%) metered. Only 8 of 150 Big Five titles perpetual. Indie 27 perpetual vs 9 metered. Counts don't fully reconcile | Fact | Medium | 1 | Same (2025-07) |
| BE-04 | 101 of 131 Big Five audiobooks had a perpetual option. 81.4% perpetual overall | Fact | Medium | 1 | Same (2025-07) |
| BE-05 | ULC states about $13 consumer perpetual e-book vs $55+ for a 2-year single-user library license (unnamed source) | Fact (that ULC states it) | Low | 1 (untraceable) | Urban Libraries Council (undated) |
| BE-06 | Per copy, popular Big Five e-book licenses cost roughly 2.7–5× the comparison price, on mixed baselines. Not tested per circulation | Inference | Medium | 3 (all library-side) | Derived |
| BE-07 | Connecticut officials: print about $15 to libraries, e-book license $56–$78, many expire after 2 years or about 26 checkouts, about $7M/yr statewide | Fact (reported statements) | Medium | 1 | UConn Journalism (2026-05-27) |
| BE-09 | Four vendors in scope (OverDrive, cloudLibrary, Palace, hoopla). OverDrive "the market leader." Vendors differ in terms offered | Fact | Medium | 1 | Blackwell et al. (2025-07) |
| BE-10 | Baker & Taylor announced closure (October 2025) after ReaderLink deal cancelled | Fact | Medium | 1 | NISO (2025-10) |
| BE-11 | Boundless discontinued 2025-12-01. San José moved to OverDrive. Patrons lost checkouts, holds, history | Fact | Medium | 1 | San José Public Library (2025-11-10) |
| BE-12 | Platform market shares unknown. Consolidation toward OverDrive is a Hypothesis | Unknown + Hypothesis | Low (Not checked) | 0 | n/a |
| BE-13 | Maryland's 2021 law held preempted by the Copyright Act (*AAP v. Frosh*, 2022). Appeal status unconfirmed | Fact | Medium | 1 | AAP (2022-06-13); Copyright Alliance (2025-07-15) |
| BE-14 | New York A5837B vetoed 2021-12-29 citing preemption. Similar 2021–22 bills in five states | Fact | Medium | 1 | Copyright Alliance (2025-07-15) |
| BE-15 | PA 25-9 bars Connecticut libraries from contracts with nine listed term types. Effective 60 days after a 7M-population trigger is determined | Fact | High (corrected wording) | 1 (statute) | UConn Law Library (2025-06-30); statute read by validator |
| BE-16 | As of May 2026, Connecticut law not in effect. Bills moving in IL, MA, RI, MO, TN, NJ | Fact | Medium (Outdated) | 1 | UConn Journalism (2026-05-27) |
| BE-17 | Second Circuit: Internet Archive scan-and-lend not fair use | Fact | High | 1 | US Copyright Office summary (2024 decision) |
| CU-01 | US median e-circulation per person 0.49 (FY2018) → 0.90 (FY2023), +84%, rising each year | Fact | High | 1 | IMLS (2026-05) |
| CU-02 | FY2023 medians: city 1.31, suburban 1.26, town 0.82, rural about 0.74. Suburban doubled, the largest gain among locales with FY2018 values | Fact + Inference | Medium | 1 | IMLS (2026-05) |
| CU-03 | Physical circulation about 4× electronic by median (3.91 vs 0.90) | Inference | Medium | 1 | IMLS (2026-05) |
| CU-04 | OverDrive global checkouts 430M (2020), 739.5M (2024), 820.5M (2025). Growth slowing | Fact | Medium | 1 | OverDrive releases (2021-01-07; 2025-01-27; 2026-01-21) |
| CU-05 | Audiobook checkouts growing faster than e-books in 2024–2025 (2025: +13% vs +3%) | Fact | Medium | 1 | OverDrive releases (same) |
| CU-06 | 2022 survey, ages 13–40: 37% had borrowed digitally (52% among physical patrons) | Fact | Medium | 1 | ALA/PSU (2023-11) |
| CU-07 | Cuyahoga County PL: 27-day average digital wait. E-book hold ratio 6:1 vs 3:1 print | Fact | Medium | 1 | ALA/PSU (2023-09) |
| CU-08 | OverDrive: 187M holds in 2020, +44% | Fact | Low | 1 | OverDrive (2021-01-07) |
| CU-09 | 83% of 13–40s say waits don't deter them. 75% consider a week or less "long" | Fact | Medium | 1 | ALA/PSU (2023-11) |
| CU-10 | Amazon-imprint, Audible-exclusive and KU-exclusive titles largely unavailable to libraries. About 400 libraries get some via Palace | Fact | Medium | 2 | ALA/PSU (2023-09); HCPL (2024-11-24) |
| CU-11 | Majority of digital non-users (13–40) didn't know how to access digital collections. Libby branding can obscure the library | Fact | Medium | 1 | ALA/PSU (2023-11; 2023-09) |
| CU-12 | 2011 (historical): 62% didn't know if their library lent e-books. Borrowers: 56% missing title, 52% waiting list | Fact | Low | 1 | Pew (2012-06-22) |
| CU-13 | Library-sector sources say libraries pay about 3–4× consumer price. Digital about 27% of materials budgets (2021 Library Journal estimate) | Fact (that sources state it) | Medium | 2 (possibly 1) | ALA/PSU (2023-09); HCPL (2024-11-24) |
| CU-14 | No representative post-2019 survey of US adult digital borrowers, and no national wait-time data, found | Unknown | Medium (Not checked) | n/a | n/a |
| PC-01 | Libby free with a library card. Flow: app, add library, sign in, borrow or hold, read | Fact | High | 1 | Libby Help (2026-09-03; 2026-12-07) |
| PC-02 | hoopla free with card. Instant vs Flex. Library-set monthly limits. 21-day loans | Fact | Medium (Outdated) | 1 | hoopla (modified 2025-04-25) |
| PC-03 | hoopla collective daily borrow limit stops all patron borrowing until midnight once hit | Fact | High | 1 | hoopla (modified 2026-08-24) |
| PC-04 | OverDrive models: OC/OU, Metered Access, Cost Per Circ (budgets and per-user limits), Subscription | Fact | High | 1 | OverDrive Developer (undated, © 2026) |
| PC-05 | Single-user models produce holds. Pay-per-use models produce budget caps | Inference | Medium | 2 | Derived |
| PC-06 | HCPL: libraries can only buy models publishers offer. Amazon imprints not sold. Metered usually 12 or 24 months | Fact | Medium | 1 | HCPL (2024-11-24) |
| PC-07 | Same 2025 study: e-book $47.69 (2.66× print), audiobook $77.97 (3.6× consumer) | Fact | Medium | 1 | Blackwell et al. (2025-07) |
| PC-08 | 153 of 185 available e-book titles (82.7%) metered. About 81.4% of audiobooks perpetual | Fact | Medium | 1 | Same (2025-07) |
| PC-09 | December 2023 prices: library e-book $54.62 (about 4× Kindle), audiobook $73.49 (3.85× Audible). May–December 2023 library +4.4% vs consumer +1.8% | Fact | Low | 1 (same team as PC-07) | Coffman via *CIL* (2025-05); original 2024-06 |
| PC-10 | IMLS FY2022, one analyst: median cost per circulation $0.93 electronic vs $0.69 print (about 35% higher) | Fact | Medium | 1 | Coffman, *CIL* (2025-05) |
| PC-11 | Per title about 2.7–4× (one team, two datasets). Per checkout about 35% above print in one analysis, argued to be offset | Inference | Medium | 2 | Derived |
| PC-12 | Audible Standard $8.99/month (one credit). Premium Plus $14.95/month | Fact | Medium | 1 | TechRadar (2026-03-04) |
| PC-13 | Spotify Premium includes 15 audiobook hours a month, no rollover | Fact | Medium | 1 | TechRadar (2026-03-04) |
| PC-14 | Kindle Unlimited current price and terms unknown | Unknown | Low (Not checked) | 0 | n/a |
| PC-15 | Library: $0 but holds, caps, missing titles. Substitutes: monthly fees, immediate access within their own catalog rules | Inference | Medium | 2+ | Derived |
| G01-BE-01 | AAP opposed Maryland's law (preemption, interstate commerce, due process; return on investment). Authors Guild backed the suit | Fact (stated positions) | High (as record of positions) | 2 (same side) | AAP; Authors Guild (2021-12-09) |
| G01-BE-02 | Macmillan 2019: embargo from cannibalization fears. 45% of Macmillan US e-book reads were library. Under $2 average revenue per read. Withdrawn 2020-03-20 | Fact (historical) | Medium | 1 | Library Journal (July 2019) |
| G01-BE-03 | Authors Guild (2026): not against lending. Opposes price caps and copy-limit removal. Supports funding, pay-per-loan, differential pricing, windowing, tax credits | Fact (stated position) | High (as record of position) | 1 | Authors Guild (2026-09-01) |
| G01-BE-04 | Commissioned study: 1-point rise in library e-book share associated with about 0.85–1.0% fall in print units (2013–2023) | Fact (what the study reports) | Medium | 1 | Secretariat Advisors (cover August 2026) |
| G01-BE-05 | Seattle title-level: 25-point rise associated with −2.1% baseline, larger for front-list and back-list fiction | Fact (what the study reports) | Medium | 1 | Same |
| G01-BE-06 | Bestsellers: small negative associations (about −0.19% to −0.28%), "not serving as a channel for discovery." Early-life substitution is from the title-level analysis | Fact | Medium (corrected wording) | 1 | Same |
| G01-BE-07 | Study argues "little evidence" of market failure. Its premise that cost per license fell has no metric, source or period | Fact (record of argument) | Medium | 1 | Same; AAP release (2026-09-01) |
| G01-BE-08 | No independent US estimate of lending's sales effect found. NBER paper does not measure it | Unknown | Low | 1 | NBER WP 30392 (August 2022) |
| G01-BE-09 | The two sides conflict on price framing, venue, remedy and sales effect, in different units. Library-side discovery position undocumented here | Inference | Medium (corrected wording) | 3+ (publisher side effectively AAP, Authors Guild, Macmillan) | Derived |

## Contradictions and nuances

1. **Per-copy premium vs per-checkout cost.** BE-01/PC-07 (2.66× print, about 7× over six years), PC-09 (about 4× Kindle), BE-05, BE-07 and CU-13 on one side. PC-10 (median $0.93 vs $0.69 per circulation, author argues not overpriced) on the other. **Validator's view:** different units, so not a direct contradiction. Neither side is clearly stronger. The premium side is specific but comes from one research team plus advocacy groups. The per-use side is one analyst's calculation on a category broader than e-books.
2. **Price trend: publisher study vs library data.** G01-BE-07: "costs per license have fallen," with no metric shown. PC-09: library e-book prices rose 4.4% vs 1.8% consumer (May–December 2023, second-hand, Low). BE-01: 2.66× print in August 2024. **Validator's view:** the metrics and periods differ, and neither establishes a multi-year per-title trend. The library side has the stronger evidence on what it measures. The validator hypothesizes, untested, that an average cost per license could fall through a shift toward cheaper back-list and independent titles even if front-list prices rise.
3. **Substitution vs discovery.** G01-BE-04 to G01-BE-06 report substitution and no discovery effect for bestsellers. No library-side discovery claim exists in this ledger. Untraced leads: a 2018 study cited by Library Journal, and Nagaraj & Reimers (2021), cited in the NBER paper. **Validator's view:** cannot be settled from the ledger. The scopes differ.
4. **Shared origins on both sides.** Every per-copy price source is library-side (BE-01–07, CU-13, PC-07–09). Every publisher-side source traces to AAP, the Authors Guild (who co-commissioned the study) or Macmillan 2019. The ALA/PSU price multiple (CU-13) may trace to the same ReadersFirst-linked data as BE-01 (unconfirmed possible circular source).
5. **OverDrive 2019 baseline and 2025 growth.** OverDrive's 2020 release implies about 323M checkouts in 2019. ALA/PSU gives 366M and calls 366→430 "33%," which is arithmetically about 17.5%. **Validator's view:** OverDrive's own figure is stronger. Separately, 2025 growth appears as both 10.9% and 10% on one page (unresolved).
6. **Baker & Taylor end date.** NISO: January 2026 (planned). San José FAQ: out of business December 2025. Possibly reconcilable, unresolved (BE-10, BE-11).
7. **CIL internal counts.** 153 + 35 = 188, and 150 + 36 = 186, against 185 available. Treat counts as approximate (BE-03, PC-08).
8. **Waits as pain point vs deterrent.** CU-07 documents long waits, but 83% of 13–40s say waits don't deter them (CU-09), and in 2011 missing titles outranked waiting lists (CU-12). Stated tolerance may differ from behavior such as abandoned holds.
9. **AAP "vast majority" of members offer full catalogs (G01-BE-01) vs Amazon-imprint titles unavailable (CU-10).** Not a direct conflict. Whether Amazon Publishing is an AAP member was not checked.

**PM challenge (from `pm-review.md`):** "Every source on library pricing is from the library side. Before I accept the price premium as the explanation for hold queues, I want the publisher perspective." **Outcome:** gap round 01 added 9 publisher-side claims (7 Supported, 2 Partially supported). They dispute the library-side *framing* but not the *figures*. **Status: partly resolved, partly open.** The publisher rationale (substitution, return on investment, federal venue) is now documented. Still open: (a) whether the premium causes hold queues, which neither side tests; (b) the library-side-only basis of the per-copy figures, which the validator records as narrowed, not closed; (c) how publishers set specific price points and metered terms, which no source explains.

## Critical knowledge gaps

| Gap | Severity | Notes |
|---|---|---|
| Whether license price causes hold queues (vs copy counts, license model, library budget) | High | Untested by either side. Central to the PM's challenge |
| Current (2025–2026) title-level library prices | High | All validated price data is from August 2024 or December 2023 |
| Publisher-side or independent price data; how price points and metered terms (e.g. 24 months, 26 loans) are set | High | No publisher source explains specific terms. Only Macmillan 2019 among individual publishers |
| Independent US estimate of lending's effect on consumer sales | High | G01-BE-08 (Low). Candidate sources (CMU, Melbourne, Panorama Project) not fetched |
| Independent or library-side methodological assessment of the 2026 Secretariat study | High | One contrary-evidence search returned titles only. The final ~1,900 characters of the PDF were unread |
| Representative post-2019 survey of US adult digital borrowers, including over-40s; national wait-time data | High | CU-14 (Not checked). Current evidence is ages 13–40, non-probability, March 2022 |
| Platform market shares and fees | Medium | BE-12 (Low, Not checked). Consolidation is a Hypothesis |
| Connecticut trigger status after Rhode Island's 2026 action; Massachusetts bill status | Medium | BE-16 flagged Outdated |
| Cost per checkout computed from license terms (e-book only) | Medium | PC-10's category includes non-e-book e-content |
| What patrons see when metered licenses expire | Medium | PC report prose only. Hypothesis with no claim ID |
| Kindle Unlimited, Everand, Kobo Plus, retail e-book prices; official Audible/Spotify pricing pages | Medium | PC-14 (Low). PC-12/13 secondary only |
| Whether Boundless licenses transferred or were repurchased | Low | BE-11 silent |
| Customer stream: Low-only evidence on holds volume trend | Low | CU-08 is 2020 vendor data. No newer holds figures |

## Questions for further internal investigation

- What hold-to-copy ratios and average wait times does the PM's organization (or a partner library) see for front-list vs back-list titles, and how do they differ by license model (OC/OU, metered, CPC)?
- What share of the organization's digital collection spending goes to metered licenses that must be re-licensed, and how often are expiring titles actually renewed?
- What does the organization's own data show as cost per checkout for e-books alone, separate from databases and other e-resources?
- What share of holds are cancelled, expire unfilled or are never checked out, and does that vary with wait length?
- How many patron requests are for titles that cannot be licensed to libraries (e.g. Amazon/Audible exclusives)?
- Among eligible patrons who do not use digital lending, what do customer conversations say about awareness, sign-up friction and age-related barriers, beyond the 13–40 survey data available publicly?
- What terms, prices and model options do the organization's current platform contracts include, and how do they compare across vendors?
- If a platform exit happened (as with Boundless), what would carry over for the organization's licenses, holds and patron history?
- For the PM: which unit does the hold-queue question turn on (price per title, cost per checkout, cost per patron served, or revenue per read)?

## Method and limitations

- Streams run: business and ecosystem (BE), customer and user (CU), product and competitive (PC), plus gap round 01 (business and ecosystem, publisher-side) · Claims: 55 (BE 17 · CU 14 · PC 15 · G01 9) · Distinct origins: about 24, counting shared author teams and echoed press releases once (see the validator's shared-origin tables)
- Validation coverage: 52 of 55 claims checked (95%). 3 Not checked (BE-12, CU-14, PC-14, all Unknowns not re-searched). Run totals: Supported 43 · Partially supported 9 · Unsupported 0 · Source not found 0 · Inaccessible 0. No fabricated sources, quotes or figures found.
- Access limitations: WebFetch returns model-summarized content, so quoted wording relies on the summarizer. Several pages were stored copies. One news site and the Kindle Unlimited page were blocked during research. Not fetched: the original Blackwell & Parker 2024 article, the *AAP v. Frosh* docket, the Second Circuit opinion, the NY veto message, official Audible and Spotify pricing pages, Rhode Island bill details, the original Macmillan memo and the last ~1,900 characters of the Secretariat PDF. No contrary-evidence searches were required at quick depth (one was run in the gap round). No text addressed to AI agents was found. The run was executed in simulated mode: frontmatter tool limits were not enforced by Claude Code (`run-log.md`).
- Freshness: pricing data is past the 12-month threshold. PC-02, CU-10 and PC-06 feature-availability evidence is over 12 months old. CU-08 is past the 3-year threshold for adoption metrics. CU-06, CU-09 and CU-11 were fielded in March 2022, with pandemic-era framing.
- Unsupported report prose excluded from this brief: 10 assertions in round-1 reports and 6 in the gap report, as listed by the validator. Examples: "82.7% of Big Five titles," "$13–$16 at consumer prices," "hold queues are the most documented pain point," "courts have struck them down" (plural), and "net" per library read.
- PM review: 1 challenge (publisher-side evidence on pricing), 0 redirects. 1 gap round resulted (see `pm-review.md`). The PM entry is illustrative in this demonstration run.

## Revision history
| Date | Change | New claims |
|---|---|---|
| 2026-12-07 | Initial synthesis, covering the round-1 ledger and validation plus gap round 01 and its targeted validation (no earlier brief existed) | n/a (G01-BE-01 to G01-BE-09 included from the start) |
