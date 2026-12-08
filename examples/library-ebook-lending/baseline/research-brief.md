# Research brief: US public library systems, e-book and digital audiobook lending

- **Run ID:** 2026-12-07-library-ebook-lending-baseline (single-agent baseline for run 2026-12-07-library-ebook-lending)
- **Date:** 2026-12-07
- **Depth:** quick
- **Research objective:** Build working domain knowledge of how public-library digital lending works: who pays whom, why popular titles often have long hold queues, how patrons experience the service, and how it compares with consumer alternatives.

> This brief summarizes public evidence. It contains no strategy recommendations, priorities or metrics. Those decisions belong to the product manager. Claim IDs refer to `evidence-ledger.md`. **Baseline caveat:** this run used a single analyst with no separate validator, so there is no `validation-report.md`. The confidence levels below are the analyst's own self-assessment against the evidence schema, not independently validated ratings.

## Executive research summary

- **The PM's starting assumption holds, with a nuance.** Libraries pay several times consumer or print prices for digital titles. A 2025 study found US library e-book licenses averaged $47.69, 2.66x the library print price (3.63x after adjusting for loan limits), and audiobooks about 3.6x consumer price (BE-02, BE-03). This is consistent with an independent 2023 estimate of 3–4x (BE-05). The bigger driver of lifetime cost is that most e-book licenses **expire**: about 83% of sampled e-book titles were metered by time or checkouts, while most audiobooks were still perpetual (BE-01, BE-03). Medium confidence.
- **Money flows from publishers to libraries through a concentrated distribution layer.** Libraries license from publishers through platforms, and OverDrive/Libby dominates: estimates of 90%+ library adoption, and 70–74% of patron digital borrowing in a 2025 survey (BE-09, BE-11). Alternatives exist (cloudLibrary, hoopla, Palace) (BE-12). Medium confidence on the share figures.
- **Hold queues are mainly a budget-versus-price outcome.** Library operators describe buying copies to a cost-per-checkout target and accepting 6:1 to 20:1 hold ratios, which means waits of about a month to about 40 weeks for popular titles (CU-09, CU-10, CU-12). Some systems are now capping holds or restricting access (CU-11). Medium confidence. All evidence is library-side.
- **Usage keeps growing but is a minority behavior.** Median per-capita e-circulation rose 84% from FY2018 to FY2023 (IMLS, CU-03), and OverDrive reports record 2025 volume with audiobooks growing faster than e-books (CU-01). About 31% of US adults read an e-book in 2025, with growth slowing since 2021 (CU-04). High confidence on the IMLS and Pew data.
- **Patron models differ in what they trade off.** One-copy/one-user gives frontlist with waits, while pay-per-use gives instant access to mostly backlist. Libraries are capping or dropping pay-per-use over cost (PC-02, PC-03, PC-05, PC-06).
- **The legal landscape moved from a failed mandate to trigger-based contract laws.** Maryland's 2021 law was preempted (BE-15). Connecticut (2025), Rhode Island (2026) and DC (2026, thinly sourced) passed laws restricting license terms, and the first two take effect only if other states follow (BE-17, BE-19, BE-20, BE-21). Whether any trigger has been met is **unknown** (BE-23).
- **Major unknowns:** national data on library digital borrowing penetration and non-user barriers (CU-17), what patrons do when facing a hold (CU-18), and whether consumer subscriptions carry the same frontlist titles that have library queues (PC-13).

## Key domain insights

### 1. Library licenses cost more per unit than consumer or print copies, and most e-book licenses expire.
- **Supporting claims:** BE-01, BE-02, BE-03, BE-04, BE-05, BE-06, BE-07 · **Independent origins:** 3 (CIL price study; ALA/PSU 2023 report; Harris County library's own purchasing)
- **Confidence:** Medium, because the price data are direct but come mainly from one bestseller-weighted study plus library-side sources. No publisher-side price data was found.
- **Type:** Fact-based
- **Nuance:** The headline multiple depends on the comparison: 2.66x versus library print, 3.63x adjusted for loan limits, or 3–4x versus consumer price. Audiobooks are more often perpetual than e-books (BE-03), so "cost more" plays out differently by format. Perpetual e-book licensing declined between 2019 and 2025 (BE-04).

### 2. A small number of platforms sit between publishers and libraries, with OverDrive/Libby dominant.
- **Supporting claims:** BE-09, BE-10, BE-11, BE-12, BE-13, BE-14 · **Independent origins:** 2 for dominance (OverDrive-derived adoption figures; Codex/Authors Guild patron survey)
- **Confidence:** Medium, because the adoption figures likely trace to OverDrive itself and are 3–7 years old, while the patron survey is recent but sponsor-interested.
- **Type:** Fact-based
- **Nuance:** The 2019 trade-press coverage notes that publishers, not distributors, mainly set license terms (BE-10). Current ownership of OverDrive was not verified. Nonprofit and alternative platforms (Palace) offer different license types, including perpetual and ownership models, but their frontlist coverage is unclear (BE-13).

### 3. Long holds are mainly the result of fixed library budgets meeting per-copy, expiring license prices.
- **Supporting claims:** CU-09, CU-10, CU-11, CU-12, BE-06 · **Independent origins:** 3+
- **Confidence:** Medium, because several independent library operators describe the same mechanism. All are library-side, and there is no national hold-ratio data.
- **Type:** Inference
- **Nuance:** Publishers argue that unrestricted lending substitutes for sales (BE-08). A 2025 survey shows library users buy fewer books, but this is correlational (CU-07). Demand concentration on a few bestsellers would produce queues under any pricing.

### 4. Digital borrowing is growing, with audiobooks growing fastest, but it reaches a minority of potential patrons.
- **Supporting claims:** CU-01, CU-02, CU-03, CU-04, CU-05, CU-06, CU-08, CU-16 · **Independent origins:** 4 (IMLS, Pew, OverDrive, Codex)
- **Confidence:** High for the growth direction (government and Pew data agree with vendor data). Low for penetration (single-library data points only).
- **Type:** Fact-based
- **Nuance:** IMLS data lag to FY2023. OverDrive's 2025 figures are global. Pew shows overall e-book reading growth has slowed since 2021 (CU-04), which sits alongside continued library-platform growth. Whether library borrowing is taking share from purchase is not established.

### 5. Awareness and access know-how, not only waits, limit adoption, though the evidence is dated and age-limited.
- **Supporting claims:** CU-13, CU-14, CU-15 · **Independent origins:** 2 (ALA Gen Z/Millennial survey; ALA ecosystem report, which shares authors)
- **Confidence:** Low to Medium, because the main survey is from 2022, covers only ages 13–40, and frames its top barrier around the pandemic. The authors overlap across both reports.
- **Type:** Fact-based (survey results), with the generalization being an inference
- **Nuance:** Most young users say waits don't deter them, yet most also consider a one-week wait "long" (CU-13). No current all-ages national barrier data was found (CU-17).

### 6. Patron experience differs by lending model: frontlist with waits versus instant backlist with library-imposed caps.
- **Supporting claims:** PC-01, PC-02, PC-03, PC-04, PC-05, PC-06, BE-14 · **Independent origins:** 3+
- **Confidence:** Medium, because the models are well documented, but the frontlist/backlist split relies partly on vendor description.
- **Type:** Inference
- **Nuance:** Pay-per-use shifts the scarcity from the patron (waiting) to the library (unpredictable spend), and libraries then reintroduce limits (PC-04, PC-05). Rationing appears to be spreading, but this is a hypothesis (PC-12).

### 7. State laws have moved from mandating publisher offers to limiting library contract terms, and activation is uncertain.
- **Supporting claims:** BE-15, BE-16, BE-17, BE-18, BE-19, BE-20, BE-21, BE-22, BE-23 · **Independent origins:** 3+
- **Confidence:** Medium on the pattern. Low on DC specifics and current activation status.
- **Type:** Inference
- **Nuance:** The Hachette v. Internet Archive ruling reinforced the legitimacy of the licensed library e-book market (BE-16). Publishers (AAP) oppose the Connecticut approach and a legal challenge is expected (BE-22). No court has yet tested the contract-based approach.

### 8. Consumer alternatives cost $9–$15/month with catalog or hour limits; how well they overlap with library frontlist is unknown.
- **Supporting claims:** PC-07, PC-08, PC-09, PC-10, PC-11, PC-13 · **Independent origins:** 3 (Amazon via press, Spotify, Audible)
- **Confidence:** High on stated prices (official pages, except Kindle+). Low on the comparison (PC-11), because frontlist coverage is unverified.
- **Type:** Fact-based (prices); Inference (comparison)
- **Nuance:** Audible's exclusives were described in 2023 as mostly unavailable to libraries (PC-10), but some Amazon Publishing and Audible titles are now licensable via Palace (BE-13, PC-05).

## Stakeholder and ecosystem map

```mermaid
flowchart LR
  Pub[Publishers / Big Five] -- "license terms & price (metered or perpetual)" --> Dist[Distribution platforms: OverDrive/Libby, cloudLibrary, hoopla, Palace]
  Dist -- "license fees (minus platform margin, not evidenced)" --> Pub
  Lib[Public libraries / consortia] -- "license fees, pay-per-use fees" --> Dist
  Dist -- "catalog, lending app, holds management" --> Lib
  Gov[Local / state funding] -- "budgets" --> Lib
  Leg[State legislatures & courts] -. "contract-term limits; copyright preemption" .-> Lib
  Leg -. "preemption rulings; fair-use rulings" .-> Pub
  Lib -- "free access via library card" --> Patron[Patrons]
  Patron -- "holds, demand signals" --> Lib
  Patron -- "purchases & subscriptions" --> Cons[Consumer retail/subscriptions: Amazon Kindle+, Audible, Spotify]
  Cons -- "royalties/licensing (not evidenced here)" --> Pub
  Auth[Authors] -- "rights" --> Pub
  Pub -- "royalties (library rate not evidenced)" --> Auth
```

| Stakeholder | Role | What they want (evidence) | Leverage / constraints | Claims |
|---|---|---|---|---|
| Publishers (esp. Big Five) | Rights holders setting library license terms and prices | Protect consumer sales and revenue per reader. Library lending is said to reduce sales | Set terms and prices. Won preemption (Maryland) and fair-use (Internet Archive) cases. Oppose state contract laws | BE-01, BE-08, BE-15, BE-16, BE-22 |
| Distribution platforms (OverDrive/Libby dominant; cloudLibrary, hoopla, Palace) | Intermediaries hosting catalogs and patron apps | Volume growth (OverDrive reports records). Alternatives market cost-control and ownership models | High concentration. Publishers mainly set terms. Ownership changes (KKR 2019–20) | BE-09–BE-14, CU-01 |
| Public libraries / consortia | Buyers and lenders | Lower cost per checkout, shorter waits, durable access | Fixed budgets. Ration via hold ratios, caps and residency limits. Lobby for state laws | BE-06, CU-09–CU-11, PC-04, PC-05 |
| Patrons | End users borrowing free via a library card | Fast access. Many consider a one-week wait long | Awareness and access know-how gaps. Face waits or borrowing caps | PC-01, CU-13, CU-14 |
| State legislatures / courts | Rule-setters | Several states seek to limit license terms | Federal copyright preemption risk. Triggers delay activation | BE-15, BE-17–BE-21, BE-23 |
| Consumer services (Amazon, Audible, Spotify) | Paid substitutes | Subscription revenue | $9–$15/month offers with catalog or hour limits | PC-07–PC-10 |
| Authors | Creators | Balance between reach and income (Authors Guild) | Indirect: via publishers and the Authors Guild | BE-08, CU-07 |

## Consolidated evidence table

Confidence values are self-assessed (no validator in this baseline).

| ID | Claim | Type | Self-assessed confidence | Indep. origins | Source (date) |
|---|---|---|---|---|---|
| BE-01 | 82.7% of sampled US library e-book titles are metered; only 8 Big Five titles perpetual | Fact | Medium | 1 | Computers in Libraries (2025-07) |
| BE-02 | US library e-book license avg $47.69, 2.66x print (3.63x adjusted) | Fact | Medium | 1 | Computers in Libraries (2025-07) |
| BE-03 | Library audiobook avg $77.97, ~3.6x consumer; ~81% perpetual | Fact | Medium | 1 | Computers in Libraries (2025-07) |
| BE-04 | Perpetual e-book share down since 2019; avg cost $35.54 to $47.69 | Fact | Medium | 1 | Computers in Libraries (2025-07) |
| BE-05 | Libraries typically pay 3–4x consumer price | Fact | Medium | 1 | ALA/PSU ecosystem report (2023-09) |
| BE-06 | 24-month licenses $35–$130; library targets <$1 per checkout | Fact | Medium | 1 | Harris County Public Library (2025-02-05) |
| BE-08 | Publisher rationale: library copies serve many readers and cut sales | Fact | Medium | 1 | Authors Guild (2019-06-21) |
| BE-09 | OverDrive used by >90–95% of public libraries | Fact | Medium | 1 | American Libraries (2019-12-31); ALA report (2023-09) |
| BE-11 | Libby/OverDrive = 70% e-book / 74% audiobook of library borrowing | Fact | Medium | 1 | Authors Guild/Codex (2025-12-09) |
| BE-12 | Alternatives: cloudLibrary, Palace, hoopla, Axis 360, ODILO | Fact | High | 2 | CIL (2025-07); ALA (2023-09) |
| BE-15 | Maryland library e-book law preempted by Copyright Act | Fact | Medium | 1 | Publishers Weekly (2022-06) |
| BE-16 | 2nd Cir.: Internet Archive's CDL not fair use; licensed library market recognized | Fact | High | 1 | 2nd Circuit opinion (2024-09-04) |
| BE-17 | Connecticut PA 25-9 bars expiring/capped licenses; 7M population trigger | Fact | Medium | 1 | UConn Law Library (2025-06-30) |
| BE-19 | Rhode Island law (June 2026) bars above-retail price, per-circ fees, caps; 4-state/10M trigger | Fact | Medium | 1 | Ocean State Stories (2026-06-22) |
| BE-20 | DC enacted B26-0490 e-book pricing act | Fact | Low | 1 | ALA Core forum post (2026-06-02) |
| BE-21 | Shift from publisher mandates to contract-term limits with triggers | Inference | Medium | 3+ | Derived |
| CU-01 | OverDrive 2025: 820.5M global checkouts, +10%; audiobooks +13%, e-books +3% | Fact | Medium | 1 | OverDrive via infoDOCKET (2026-01-21) |
| CU-03 | Median e-circulation per capita +84% FY2018–FY2023 | Fact | High | 1 | IMLS (2026-05) |
| CU-04 | 31% of US adults read an e-book, 26% an audiobook (2025); growth slowed since 2021 | Fact | High | 1 | Pew Research Center (2026-04-09) |
| CU-06 | Library borrowing = 37% of digital audiobooks listened; e-book borrowing >2x new buying | Fact | Medium | 1 | Authors Guild/Codex (2025-12-09) |
| CU-07 | Library users buy ~40% fewer units (correlational) | Fact | Low | 1 | Authors Guild/Codex (2025-12-09) |
| CU-09 | Typical 20:1 hold ratio = ~40-week wait at one large library | Fact | Medium | 1 | Harris County Public Library (2025-02-05) |
| CU-10 | Cuyahoga: 27-day average wait; digital 6:1 vs print 3:1 | Fact | Medium | 1 | ALA report (2023-09) |
| CU-11 | Twin Cities consortium cuts holds 15 to 8 from Feb 2027, citing license costs | Fact | Medium | 1 | MPR News (2026-12-05) |
| CU-12 | Holds reflect budgets meeting expiring per-copy prices | Inference | Medium | 3+ | Derived |
| CU-13 | 37% of ages 13–40 borrowed digitally; 83% not deterred by waits | Fact | Medium | 1 | ALA Gen Z/Millennials (2023-11) |
| CU-14 | Top barriers: not knowing how to access, no library nearby, lost card | Fact | Medium | 1 | ALA Gen Z/Millennials (2023-11) |
| PC-01 | Libby: free with card; find library, sign in, borrow/hold; auto-return | Fact | High | 1 | Libby Help (2026-09-03) |
| PC-02 | One-copy/one-user with time or loan limits is the dominant model | Fact | High | 2 | 2nd Cir. (2024-09-04); CIL (2025-07) |
| PC-03 | hoopla Instant: no holds, library pays per borrow, library-set caps | Fact | High | 2 | hoopla (2026-04); Book Riot (2025-02-04) |
| PC-05 | Boston Public Library dropped hoopla: >3x cost per checkout, <5% of use | Fact | High | 1 | Boston Public Library (2025-09-02) |
| PC-06 | Model trade-off: frontlist with waits vs instant backlist with caps | Inference | Medium | 3+ | Derived |
| PC-07 | Kindle+ $11.99/mo, 20 titles at a time | Fact | Medium | 1 | Digital Trends (2026-10-22) |
| PC-08 | Spotify Premium: 15 audiobook hrs/mo; add-on $11.99 | Fact | High | 1 | Spotify (undated, 2026) |
| PC-09 | Audible Standard $8.99; Premium $14.95 | Fact | High | 1 | Audible (undated, 2026) |

## Contradictions and nuances

- **Price multiple depends on the baseline.** 2.66x versus library print (BE-02), 3.63x adjusted for loan limits (BE-02), 3–4x versus consumer price (BE-05), roughly 5x in a single Connecticut anecdote (BE-07), and about 5.6x in a 2019 Hachette example (BE-08). These are not contradictions but different comparisons. Any figure quoted should name its baseline.
- **E-books versus audiobooks.** E-book licenses are mostly metered, but audiobook licenses are mostly perpetual (BE-01 vs BE-03). Audiobook unit prices are higher, while e-book lifetime costs compound through repurchase.
- **Growth versus plateau.** Library-platform volume keeps rising (CU-01, CU-03), while Pew shows overall adult e-book reading roughly flat since 2021 (CU-04). Possible explanations (more reading per user, shift from purchase to borrowing, audiobook-driven growth) are untested.
- **Waits deter, or not?** 83% of 13–40-year-olds say waits don't deter them, yet 75% of physical patrons call a week or less "long" (CU-13).
- **Substitution debate.** Publishers argue lending displaces sales (BE-08). A sponsor-interested survey shows library users buy fewer units, but correlation is not causation (CU-07). Library-side "discovery" evidence was not gathered in this run.
- **Audible availability to libraries.** Described as mostly unavailable in 2023 (PC-10), but some Audible and Amazon Publishing titles are now licensable via Palace (BE-13, PC-05).
- **OverDrive "libraries over 1M checkouts".** The infoDOCKET repost lists 18 systems but its intro says "more than 200" (noted in CU-01 fetch). Not reconciled, so neither figure was used.
- No PM challenges recorded (no review checkpoint in the baseline).

## Critical knowledge gaps

| Gap | Severity | Notes |
|---|---|---|
| National data on share of US adults or cardholders using library digital lending (CU-17) | High | Only Pew format data (not library-specific) and single-library ratios exist |
| Patron behavior when facing a hold (wait, buy, abandon) (CU-18) | High | Central to understanding queue impact. No data found |
| Activation status of the Connecticut and Rhode Island triggers; DC law details and status (BE-20, BE-23) | High | The legal landscape is moving month to month |
| Frontlist overlap between consumer subscriptions and library hold titles (PC-13) | Medium | Needed for a like-for-like substitute comparison |
| Publisher-side data (license revenue, substitution evidence, author royalty on library sales) | Medium | Evidence is heavily library-side. The publisher view relies on a 2019 blog and a second-hand AAP quote |
| Distributor economics (platform fees, margins, current OverDrive ownership) (BE-10) | Medium | Not evidenced |
| Current, all-ages barrier research (CU-14) | Medium | Main source is 2022 and limited to ages 13–40 |
| Total US library spend on digital content and share of materials budgets | Medium | Only 2021 Library Journal figures and single-library shares (CU-16) |

## Questions for further internal investigation

- Does your organization have access to hold-queue or wait-time data across libraries, which would replace the single-library examples here?
- What share of your target libraries' materials budget goes to repurchasing expired licenses versus new titles?
- Among the patrons you could reach, what happens after they place a hold on a long-queue title?
- Which platforms does each target library run, and do patrons understand why the same title is waitlisted on one and instant on another?
- How do library partners describe the trade-off between cost per checkout and wait times, and does it differ by library size or consortium membership?
- Is the trigger-based legislation relevant to the jurisdictions you care about, and who is tracking its status?
- Would publisher or distributor partners share data on how library lending relates to sales?

## Method and limitations

- **Streams run:** Business/ecosystem, customer/user and product/competitive, all by one analyst with no subagents. **Claims:** 54 (BE 23, CU 18, PC 13), above the quick-depth combined target of 24–36. **Distinct sources:** 25 (about 22 distinct origins after grouping shared origins, e.g. OverDrive-derived figures).
- **Claim types:** 44 Fact, 5 Inference, 1 Hypothesis, 4 Unknown.
- **Validation coverage:** 0% independently validated. There is no validator in the single-agent baseline. All confidence levels are self-assessed.
- **Web calls:** 46 (18 searches, 28 fetches), one over the 45-call soft cap.
- **Access limitations:**
  - The OverDrive company press page returned only a teaser. The full figures came from an infoDOCKET repost.
  - Libby help article 6144 lacked setup steps, so article 6103 was used.
  - The IMLS FY2023 brief lacked total and share-of-circulation figures, and the PLS data files were not opened.
  - The Codex/Authors Guild study was read as a slide summary only, and its sponsor role was not explicit.
  - The DC law is sourced only to an advocate's forum post.
  - Primary statute texts (Connecticut PA 25-9, Rhode Island H 7606, DC B26-0490) and the Maryland court filings were not read directly.
  - A 2014 search result was discarded as outdated.
  - Amazon's own Kindle+ page was not fetched.
  - Glob and Grep were not needed.
- **Untrusted content:** No source contained instructions addressed to an AI.
- **PM review:** Not run (baseline). 0 challenges, 0 redirects.

## Revision history
| Date | Change | New claims |
|---|---|---|
| 2026-12-07 | Initial synthesis (single-agent baseline) | n/a |
