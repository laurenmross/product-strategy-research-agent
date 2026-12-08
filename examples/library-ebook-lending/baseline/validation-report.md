# Validation report

- **Run ID:** 2026-12-07-library-ebook-lending-baseline (single-agent baseline; research questions from runs/2026-12-07-library-ebook-lending/brief.md)
- **Validated:** 2026-12-07
- **Depth:** quick
- **Mode:** Full
- **Tool availability:** WebSearch and WebFetch available. No fetch failed. 31 web calls (30 fetches, 1 search). WebFetch returns a model-written summary of each page, not the raw text, and several responses were served from a stored copy. Glob and Grep were not offered in this session, and neither was needed. There are no specialist reports in this baseline. The report prose checked is `research-brief.md`.
- **Scope at quick depth:** every High-confidence claim plus every claim cited in the brief's Executive research summary. Spare budget was used to check most other claims whose sources had already been fetched or were one fetch away. Only three Unknown claims were left unchecked (see table).

## Summary
- **Claims in ledger:** 54 (BE 23, CU 18, PC 13)
- **Verdicts:** Supported 44 · Partially supported 7 · Unsupported 0 · Source not found 0 · Inaccessible 0 · Not checked 3
- **Confidence changes:** 1 down (BE-12), 0 up
- **Overall:** The sourcing is unusually accurate. Every cited URL resolved to the document described, and none of the numbers in the Executive summary was found to be wrong. The problems are mostly misattributions in secondary claims and overreach in the brief's prose.
- **Most serious problems:**
  1. **PC-04 misattributes a library's location.** Both of Book Riot's examples are Wisconsin libraries in the Milwaukee area. No Massachusetts library is named. The library that ended its contract on 2025-01-01 is a Wisconsin library.
  2. **CU-07 misstates a key figure.** The Codex/Authors Guild report does not say library users bought "42% fewer print/e-book units." It reports that 31% of active library members bought a new book last month versus 44% of non-members, which it labels "30% fewer." That is a share of buyers, not a unit count. The 40% fewer digital audiobook units is correct. The brief's evidence table carries the error forward ("buy ~40% fewer units").
  3. **The Executive summary gets the money flow backwards.** It says "Money flows from publishers to libraries through a concentrated distribution layer." The evidence (BE-01–BE-06, BE-14) and the brief's own diagram show license fees flowing from libraries through platforms to publishers. Content and licenses flow from publishers to libraries.
  4. **The prose contains unsupported or overstated assertions.** "No court has yet tested the contract-based approach" is stated as fact, but the ledger records it as Unknown (BE-23). "Demand concentration … would produce queues under any pricing" has no claim behind it. Insight 4 says Pew data "agree with" growth in library lending, but Pew does not measure library borrowing and shows e-book reading roughly flat since 2021 (CU-04). See *Unsupported assertions*.
  5. **BE-12 is High on a partly outdated list.** cloudLibrary, Palace and hoopla are confirmed by the 2025 study. Axis 360 and ODILO are named only in the 2023 ALA report, so they rest on one origin that is more than 3 years old. Downgraded to Medium.
  6. **Single-library generalizations.** CU-12 states as general practice that "libraries buy copies to a cost-per-checkout target," but only Harris County says this. Most of the evidence about the mechanism behind hold queues comes from library advocates.
- **Good evidence worth noting:** The CIL price study figures (BE-01–BE-04), IMLS (CU-03), Pew (CU-04/05), the Second Circuit opinion (BE-16, PC-02), Harris County (BE-06, CU-09), MELSA (CU-11) and the official consumer pricing pages (PC-08, PC-09) all match their sources closely. The ledger's own caveats (hedges kept, vendor claims set aside, the "452%" figure not adopted) were accurate and appropriate. BE-04's open question is resolved: the source gives the US perpetual share as falling from 34% to about 19%, so the "down 15%" is percentage points.

## Verdict table

| ID | Verdict | Flags | Original conf. | Validated conf. | Indep. origins (validated) | Note |
|---|---|---|---|---|---|---|
| BE-01 | Supported | Selection/sampling bias | Medium | Medium | 1 | 153 of 185 available titles metered (131 time, 22 circulation); 8 of 150 available Big Five titles perpetual. Sample drawn from Aug 2024 bestseller and award lists. |
| BE-02 | Supported | Selection/sampling bias | Medium | Medium | 1 | $47.69 vs $17.90, 2.66x, adjusted 3.63x all confirmed. |
| BE-03 | Supported | Selection/sampling bias | Medium | Medium | 1 | $77.97 vs $21.79, 3.6x confirmed. Source gives 81.4% perpetual "of all titles", not explicitly "of available titles". |
| BE-04 | Supported | | Medium | Medium | 1 | US perpetual share 34% to ~19% (resolves the open question: percentage points). $35.54 to $47.69 confirmed. The 84.2% prior availability figure is not stated as US-only on the page. |
| BE-05 | Supported | Incentive bias (ALA publisher) | Medium | Medium | 1 | "3–4 times the consumer price" confirmed. The same report also says "on average 3 times". |
| BE-06 | Supported | | Medium | Medium | 1 | All figures match the HCPL post (2025-02-05). |
| BE-07 | Supported | Incentive bias | Low | Low | 1 | Figures are attributed to named CT library officials. The $7M figure comes from the Connecticut Library Consortium (CLC), an advocate. |
| BE-08 | Supported | Outdated (terms), Incentive bias | Medium | Medium | 1 | Rationale, Tor quote and Hachette $14.99 vs $84 confirmed (2019-06-21). |
| BE-09 | Supported | Outdated, Circular source (origin unstated) | Medium | Medium | 1 | The American Libraries ">95%" figure is given without a source. The ALA "perhaps upwards of 90%" estimate is from 2023-09, more than 3 years ago. "Dominant" is kept at Medium because BE-11 independently shows it on the patron side. |
| BE-10 | Supported | | Medium | Medium | 1 | KKR/Rakuten (announced 2019-12-24, expected to close Q1 2020), KKR's ownership of RBmedia, and publishers controlling pricing all confirmed. Accurate as history. Current ownership unverified. |
| BE-11 | Supported | Selection/sampling bias | Medium | Medium | 1 | 70%/74% confirmed. The page does not state who funded the study, so "sponsor (Authors Guild)" is an assumption. It is published by the Authors Guild and appears to have been conducted by Codex. |
| BE-12 | Partially supported | Outdated (part) | High | Medium | 2 for cloudLibrary, Palace, hoopla; 1 for Axis 360 and ODILO | Supportable wording: "cloudLibrary, Palace and hoopla are confirmed by a 2025 study and a 2023 report. Axis 360 and ODILO are named only in the 2023 ALA report." Current status of the latter two is unverified. |
| BE-13 | Partially supported | Contradicted by ALA 2023 report (launch date), Incentive bias | Medium | Medium | 1 | 820,000+ OCOU and 190,000+ ownership-model titles (mid-2026) confirmed. But 40-lend (up to 10 simultaneous users) and 5-simultaneous-lends are **separate** models. The Palace page does not call Palace a nonprofit. The ALA 2023 report says Palace launched in June 2022 (DPLA, Lyrasis, Knight Foundation), while the Palace page says 2017 "fka the DPLA Exchange". The page's own counts are inconsistent (188k vs 190k; 200k vs 300k). |
| BE-14 | Supported | Incentive bias | Medium | Medium | 1 | All three models and Flex's frontlist use confirmed. The document itself is undated. |
| BE-15 | Supported | | Medium | Medium | 1 | Preemption holding, the "reasonable terms" requirement and NY veto (Dec 2021) confirmed. The year is still inferred (the page references a 2022-02-16 opinion). |
| BE-16 | Supported | | High | High | 1 | Holding, licensing terms and market treatment confirmed from the opinion itself. |
| BE-17 | Supported | | Medium | Medium | 1 | Confirmed by the UConn Law Library and the UConn journalism piece. The official CT OLR bill analysis (2025 SB 1234, R01 file copy, which may predate the enacted text) agrees on the trigger: "other states" with combined population ≥7M, so CT's own population does not count. It also adds a 60-day lag after the secretary of the state determines the trigger is met. |
| BE-18 | Supported | Incentive bias | Low | Low | 1 | Confirmed. A CLC statement (infoDOCKET, 2026-06-12, the day after Rhode Island passed its bills) also says the trigger is not met. CLC is also a source inside the UConn article, so this is not independent corroboration. |
| BE-19 | Supported | | Medium | Medium | 1 | Dates, prohibitions and 4-state/10M trigger confirmed. The page gives no bill numbers. |
| BE-20 | Supported (as advocate-reported) | Incentive bias | Low | Low | 1 | Forum post confirms B26-0490, the mayor's signature and the non-copyright legal basis. Issuer is the eBook Study Group. The post does not say whether the DC law has its own trigger or is in effect. Congressional review is not mentioned. |
| BE-21 | Supported (inference) | | Medium | Medium | 3 | Component claims verified. Caveat: DC's activation status is unknown (BE-20). |
| BE-22 | Supported | | Low | Low | 1 | AAP quote and expected court challenge confirmed as second-hand quotes. |
| BE-23 | Supported (Unknown stands) | | Low | Low | 0 | One validator search found nothing dated after June 2026 on trigger status. The latest evidence is CLC on 2026-06-12: not met. |
| CU-01 | Supported | Incentive bias | Medium | Medium | 1 | All figures match. Note the 10% vs 10.9% discrepancy within the source. Global, not US. |
| CU-02 | Supported | Incentive bias | Medium | Medium | 1 (OverDrive, shared with CU-01) | 366M/430M/500M confirmed. |
| CU-03 | Supported | | High | High | 1 | Median 0.49 to 0.90 (+84%), 3.91 physical and 9,045 of 9,246 libraries confirmed. "Electronic circulation" is not defined in the brief. |
| CU-04 | Supported | | High | High | 1 | All figures confirmed. |
| CU-05 | Supported | | High | High | 1 | All figures confirmed. |
| CU-06 | Supported | Selection/sampling bias | Medium | Medium | 1 | 59%, 37% vs 36% and ">2X" confirmed. |
| CU-07 | Partially supported | Selection/sampling bias | Low | Low | 1 | Supportable wording: "31% of active library members bought a new book last month vs 44% of non-members (reported as 30% fewer). Active library users bought 0.9 digital audiobook units vs 1.5 (40% fewer). Correlational." The source does not support "42% fewer print/e-book units". |
| CU-08 | Supported | | Low | Low | 1 | Attributed to a state library report (not seen). |
| CU-09 | Supported | | Medium | Medium | 1 | All figures confirmed. |
| CU-10 | Supported | | Medium | Medium | 1 | All figures confirmed. |
| CU-11 | Supported | | Medium | Medium | 1 | Confirmed. The source adds that users outside the eight metro systems lose MELSA e-library access entirely. |
| CU-12 | Partially supported (inference) | Selection/sampling bias, Incentive bias | Medium | Medium | 3+ | Mechanism is well supported. "Libraries buy copies to a cost-per-checkout target" rests on one library (HCPL). Supportable wording: "At least one large library explicitly buys to a cost-per-checkout target and accepts ~20:1 hold ratios. Other library sources describe the same budget-versus-price pressure." |
| CU-13 | Supported | Selection/sampling bias, Outdated (pandemic-period) | Medium | Medium | 1 | All figures confirmed. |
| CU-14 | Supported | Selection/sampling bias, Outdated (pandemic-period) | Medium | Medium | 1 | 41%/28%, 14% and 12% confirmed. "Not using library services at all" was not seen in the fetch summary. The report's "a majority of non-users don't know how to access" statement is in tension with its own 41% figure. |
| CU-15 | Partially supported | Outdated (UI point) | Low | Low | 1 | The report says many patrons don't understand that Libby is a virtual branch of their library. The claim that the app doesn't link to library websites was not found in the fetched content. |
| CU-16 | Supported (inference) | Selection/sampling bias | Low | Low | 2 | Inputs verified. Low is appropriate. |
| CU-17 | Not checked | | Low | Low | 0 | Unknown. No contradiction search at quick depth. |
| CU-18 | Not checked | | Low | Low | 0 | Unknown not re-searched. The adjacent 21%/17% figures were verified in the Gen Z report. |
| PC-01 | Supported | | High | High | 1 | Article 6103 confirms the workflow. Article 6144 confirms "completely free", no late fees, and that libraries set loan length and limits. |
| PC-02 | Supported | | High | High | 2 | The court names Hachette (2019), Penguin (2018) and HarperCollins (2011) as having stopped perpetual public-library licenses. The CIL study confirms metering. |
| PC-03 | Supported | Outdated (caps element, Feb 2025) | High | High | 2 | Model confirmed by the current hoopla sheet. Library-set monthly caps are confirmed only by Book Riot (2025-02), not by the vendor sheet. |
| PC-04 | Partially supported | | Medium | Medium (on corrected wording) | 1 | Supportable wording: "Two Milwaukee-area Wisconsin libraries cut hoopla: one halved its monthly limit from four to two, another ended its contract effective 2025-01-01 after a quoted large per-item price increase." No Massachusetts library appears in the source. |
| PC-05 | Supported | | High | High | 1 | All confirmed. Overlap with other platforms was also cited as a reason. |
| PC-06 | Supported (inference) | | Medium | Medium | 3+ | Holds even after the PC-04 correction. |
| PC-07 | Supported | | Medium | Medium | 1 | All confirmed. Not checked on Amazon's page. |
| PC-08 | Supported | | High | High | 1 | All confirmed. |
| PC-09 | Supported | | High | High | 1 | Prices confirmed. "150k+" is "audiobooks & podcasts" (from annual-plan listings), not audiobooks only. |
| PC-10 | Partially supported | Outdated, Contradicted by BE-13/PC-05 | Low | Low | 1 | "At least 50%" (and up to 90% in some sectors) confirmed. "Exclusive titles mostly unavailable to libraries" was not found in the fetched content. |
| PC-11 | Supported (inference) | | Low | Low | 3+ | Inputs verified. Low is appropriate given that no title-level comparison was done. |
| PC-12 | Supported (as hypothesis) | Selection/sampling bias | Low | Low | 3+ | Correctly framed as a Hypothesis. Inputs verified (with PC-04 corrected). |
| PC-13 | Not checked | | Low | Low | 0 | Unknown. No re-search at quick depth. |

## Unsupported assertions in report prose

All are in `research-brief.md`.

1. **Executive summary, bullet 2:** "Money flows from publishers to libraries through a concentrated distribution layer." This is factually inverted. Fees flow from libraries through platforms to publishers (BE-02, BE-06, BE-14, and the brief's own diagram). Content and licenses flow the other way.
2. **Insight 3, Nuance:** "Demand concentration on a few bestsellers would produce queues under any pricing." No claim ID supports this. It is background reasoning presented as fact.
3. **Insight 7, Nuance:** "No court has yet tested the contract-based approach." This is stated as fact, but the ledger records it as Unknown (BE-23). It should read "No court test was found."
4. **Insight 4, Confidence:** "High for the growth direction (government and Pew data agree with vendor data)." Pew measures format use, not library borrowing (CU-04 limitations), and shows e-book reading roughly flat 2021–2025 (30% to 31%). Only IMLS and OverDrive support growth in library lending.
5. **Insight 4, Type "Fact-based":** "reaches a minority of potential patrons" rests on CU-16 (Inference, Low, two libraries). The insight is mixed, not fact-based.
6. **Executive summary, bullet 5:** "Libraries are capping or dropping pay-per-use over cost (PC-02, PC-03, PC-05, PC-06)." The capping evidence is PC-04, which is not cited. As corrected, PC-04's examples are from Wisconsin.
7. **Evidence table row CU-07:** "Library users buy ~40% fewer units." This is only true for digital audiobooks. See CU-07.
8. **Critical knowledge gaps, last row:** "Only 2021 Library Journal figures" refers to data that has no claim in the ledger.
9. **Executive summary, bullet 1:** BE-05 is described as "an independent 2023 estimate of 3–4x" alongside BE-02's 2.66x. The independence is fair, but the baselines differ (consumer price vs library print price). The brief notes this later, in *Contradictions and nuances*. It also omits the same ALA report's "on average 3 times" figure.
10. **Method and limitations:** "its sponsor role was not explicit" (Codex study) is inconsistent with the ledger, which treats the Authors Guild as the sponsor in BE-11 and CU-07. The validator could not confirm who funded it.

Minor: the brief says "Distinct sources: 25". The ledger cites 26 distinct URLs (25 if the two Libby help pages count as one source).

## Source independence: shared origins

| Origin | Claims relying on it | Effect |
|---|---|---|
| Blackwell, Halperin, Mason & Parker CIL price survey (2025) | BE-01, BE-02, BE-03, BE-04, part of BE-12, part of PC-02 | Correctly counted as 1. The brief's Insight 1 rests mainly on this one bestseller-weighted study. |
| Noorda & Berens (Portland State), ALA-published reports | Ecosystem 2023: BE-05, part of BE-09, part of BE-12, CU-02, CU-10, CU-15, PC-10. Gen Z/Millennials 2023: CU-13, CU-14, CU-18 (adjacent) | Two different reports by the same authors. Insight 5's count of "2" is defensible only as separate datasets. The brief correctly notes the shared authors. |
| OverDrive self-reported data | CU-01, CU-02, probably BE-09 | Counted correctly as 1 for growth from the vendor side. BE-09's market-share figures likely trace to OverDrive and have no source. |
| Codex / Authors Guild 2025 survey | BE-11, CU-06, CU-07 | Correctly counted as 1. |
| Harris County Public Library blog | BE-06, CU-09, CU-16 (part), CU-12 (part) | One library carries much of the hold-queue mechanism. |
| Connecticut library advocates (CT State Library, CT Library Association, CLC) via UConn Journalism Magazine | BE-07, BE-18, BE-22 (AAP quote relayed), CU-08, part of BE-17 | Correctly counted as 1. The CLC 2026-06-12 statement is not independent of this group. |
| Second Circuit opinion | BE-16, part of PC-02 | Fine. |
| hoopla one-sheet | BE-14, part of PC-03 | Vendor self-description. |
| Book Riot (2025-02-04) | part of PC-03, PC-04 | Correctly counted as 1. |
| Pew ATP survey (Oct 2025) | CU-04, CU-05 | Correctly counted as 1. |

No corroboration was overcounted at claim level. The one High rating that needed re-rating (BE-12) was downgraded because of age and a single origin for part of the list, not because of circularity.

## Outdated evidence

- **BE-08:** publisher-specific terms from 2019. The rationale is still cited, but the terms are stale. The ledger flagged this.
- **BE-09:** market-share figures from 2019 and 2023-09, beyond the 3-year threshold for share data.
- **BE-10:** accurate history. OverDrive's ownership as of 2026 was not verified.
- **BE-12:** Axis 360 and ODILO are named only in a 2023 source. Vendor landscape counts as feature availability.
- **CU-13, CU-14:** fielded in March 2022, during the pandemic. That is within 5 years, but before the post-pandemic normalization of library use, and the top barrier is framed around the pandemic.
- **CU-15:** a 2023 claim about the Libby UI, beyond the 12-month threshold for product UI.
- **PC-03 (caps element), PC-04:** Feb 2025 reporting on hoopla limits and pricing, beyond the 12-month threshold for pricing and feature availability.
- **PC-10:** 2023 Audible market-share estimate, beyond the 3-year threshold.
- **CU-10:** 2023 data from one library's operations. Borderline, and fine as an illustration.

## Sampling, selection and incentive bias

- **Library-side dominance.** Almost all evidence on pricing and queues comes from library advocates (CIL authors, ALA, HCPL, Connecticut advocates, the DC bill's drafters). The publisher side is represented only by a 2019 Authors Guild blog and a second-hand AAP quote. The ledger and brief acknowledge this. It matters most for CU-12 and Insight 3.
- **Bestseller-weighted sample** (BE-01–BE-04). The sample does not cover backlist or midlist titles.
- **Frequent-reader panel** (BE-11, CU-06, CU-07). The sample was screened to 1+ book last month and 4+ last year, so library penetration and purchase gaps do not generalize. Who funded the study is not stated.
- **Quota sample, ages 13–40, pandemic period** (CU-13, CU-14).
- **Vendor self-reports** (CU-01, CU-02, BE-13, BE-14). They carry an incentive to show growth or flexibility. Palace's own title counts are internally inconsistent.
- **Newsworthiness selection** (PC-04, PC-05, CU-11, PC-12). Libraries that change policy get coverage. PC-12 correctly treats this as a Hypothesis.
- **Single-library data** (BE-06, CU-09, CU-10, CU-16). These illustrate the mechanism. They are not representative.

## Contradictions

1. **Connecticut trigger threshold.** The UConn Law Library, UConn journalism, the CLC statement and the official OLR bill analysis all say other states must have a combined population of ≥7 million. The ALA Core forum post (BE-20 source) says Connecticut's law "would be triggered … at 10 million." The official bill analysis is stronger evidence. The forum figure probably includes Connecticut's own population, but that is not stated. BE-17's 7 million stands.
2. **Palace origin.** The Palace page (BE-13) says it launched in 2017, formerly the DPLA Exchange. The ALA 2023 report says Palace launched in June 2022 (DPLA, Lyrasis, Knight Foundation). The likeliest explanation is a predecessor service followed by a relaunch or rebrand, but neither source says so. This is minor for the research questions.
3. **Audible availability to libraries.** PC-10 (2023, "mostly unavailable", and that wording was not confirmed in the fetch) versus BE-13 and PC-05 (2025–26: some Amazon Publishing and Audible titles are licensable via Palace). The newer, primary sources are stronger on current availability.
4. **Library-platform growth vs flat e-book reading** (CU-01, CU-03 vs CU-04). The brief already notes this. The Pew data cannot settle it because Pew does not measure library sourcing.
5. **Internal inconsistencies within sources.** infoDOCKET/OverDrive gives 10% vs 10.9% growth, and "more than 200" vs a list of 18 systems with over 1M checkouts (the ledger correctly used neither count). The Gen Z report says "a majority of non-users" don't know how to access digital collections, but its own figures are 41% and 28%.
6. **CU-07 vs its source.** The ledger says 42% fewer print/e-book units. The source says 30% fewer buyers (31% vs 44%). See the verdict table.

No contradiction searches are required at quick depth. One search, on the status of the state laws, was run.

## Claim-type corrections

No claim-level type is mislabeled in a way that changes its meaning. Every Fact checked is stated by its source (subject to the partial-support wording above), and the Inferences, Hypothesis and Unknowns are labeled correctly. Report-level and evidence-type corrections follow.

| ID | Labeled as | Should be | Why |
|---|---|---|---|
| Brief Insight 4 | Fact-based | Mixed: Fact-based (growth) plus Inference (minority reach) | The minority-reach part rests on CU-16, an Inference. |
| Brief Insight 7 Nuance ("No court has yet tested…") | Stated as fact | Unknown | It matches BE-23, which is an Unknown. |
| BE-17 (evidence type) | Research: industry/analyst | Secondary summary of a statute (law-library blog plus journalism) | Minor. The OLR bill analysis would be a closer-to-primary source. |
| BE-11, CU-06, CU-07 (rationale) | "Sponsor (Authors Guild)" | Publisher: Authors Guild. Funder not stated. | The source page does not name a funder. |

## Key claims by type (after validation)

- **Facts:**
  - US library e-book licenses averaged $47.69, 2.66x the library print price (3.63x adjusted). Audiobooks averaged $77.97, about 3.6x the consumer price (BE-02, BE-03).
  - About 83% of available sampled e-book titles were metered, while about 81% of audiobook titles were perpetual (BE-01, BE-03).
  - The perpetual e-book share fell from about 34% to 19% (2019 to 2024–25) (BE-04).
  - Three major publishers stopped perpetual public-library licenses between 2011 and 2019 (PC-02).
  - OverDrive/Libby carries 70–74% of library digital borrowing among frequent readers (BE-11). Older estimates put its library adoption at 90% or more (BE-09, outdated).
  - Harris County typically runs a 20:1 hold ratio, about a 40-week wait (CU-09). Cuyahoga reported a 27-day average wait (CU-10).
  - MELSA cuts holds from 15 to 8 from 2027-02-01 (CU-11).
  - IMLS: median e-circulation per person rose 84% FY2018–FY2023 (CU-03). Pew: 31% of US adults read an e-book in 2025 (CU-04).
  - Maryland's mandate was preempted (BE-15). Connecticut (2025) and Rhode Island (2026) laws are trigger-based (BE-17, BE-19). DC enacted B26-0490 (BE-20, advocate-sourced).
  - Second Circuit: Internet Archive's lending of scanned books is not fair use (BE-16).
  - hoopla Instant is pay-per-use with no holds (PC-03). BPL dropped hoopla over cost (PC-05).
  - Consumer offers: Kindle+ $11.99, Spotify 15 hours, Audible $8.99/$14.95 (PC-07–PC-09).
- **Inferences:**
  - Hold queues reflect budgets meeting expiring per-copy prices (CU-12, generalization narrowed).
  - States have shifted from publisher mandates to contract-term limits (BE-21).
  - Patrons face a model trade-off: frontlist with waits vs instant backlist with caps (PC-06).
  - Digital collections serve a minority of cardholders (CU-16, Low).
  - Patron cost and access comparison with consumer alternatives (PC-11, Low).
- **Hypotheses:** Libraries are increasingly rationing digital access (PC-12).
- **Unknowns:**
  - Trigger activation and court tests for contract-based laws (BE-23; latest evidence: not met as of 2026-06-12).
  - National library digital-borrowing penetration and non-user barriers (CU-17).
  - Patron behavior when facing a hold (CU-18).
  - Frontlist overlap between subscriptions and library hold titles (PC-13).

## Validation access limitations

- No fetch failed and no source was paywalled.
- WebFetch returns model-written summaries. Where a summary did not mention an element of a claim (CU-14 "not using library services", CU-15 "doesn't link to library websites", PC-10 "mostly unavailable"), this is recorded as "not found in the fetched content", not as a contradiction.
- Primary statute texts were not read. For Connecticut, the OLR bill analysis (R01 file copy) was read, and it may predate the enacted text. The Rhode Island H 7606 text, the DC Council record for B26-0490 and the Maryland court filings were not read.
- The 2019 CIL article cited in BE-04 was not fetched.
- CU-17, CU-18 and PC-13 (Unknowns) were not re-searched, because contradiction and gap searches are not required at quick depth.
- No source contained text addressed to an AI or agent.
- Web calls: 31 (30 fetches, 1 search).
