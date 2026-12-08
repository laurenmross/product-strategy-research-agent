# Validation report

- **Run ID:** 2026-12-07-library-ebook-lending
- **Validated:** 2026-12-07
- **Depth:** quick
- **Mode:** Full
- **Tool availability:** WebFetch and WebSearch available. 27 fetches and 1 search, with no failed fetches. WebFetch returns model-summarized page content, not raw text, and several pages came from stored copies (retrieval dates noted where the tool gave them). Glob and Grep were not available, so files were located by known paths with Read. No Bash, per the agent's tool limits.

**Scope at quick depth:** every High-confidence claim plus every claim cited in a report Summary. The three Summaries cite 45 of the 46 claims, so in practice the whole ledger was in scope. BE-08 is the only claim outside scope. It was checked anyway, because its source was fetched for BE-05. The three Unknown claims (BE-12, CU-14, PC-14) were reviewed for reasoning but not re-searched, so they are marked `Not checked`. No contradiction searches are required at quick depth. One search was run, to check whether the state-law status in BE-16 had changed.

## Summary
- **Claims in ledger:** 46 (BE 17 · CU 14 · PC 15)
- **Verdicts:** Supported 36 · Partially supported 7 · Unsupported 0 · Source not found 0 · Inaccessible 0 · Not checked 3
- **Confidence changes:** 1 down (PC-09), 1 up (BE-15, for the corrected wording, after reading the statute)
- **Overall:** The evidence base is sound. Every cited URL resolved to the document described, and no fabricated sources, quotes or figures were found. The problems are scope, wording and overcounting, not fabrication.
- **Most serious problems:**
  1. **Big Five licensing share misattributed (BE-03, BE Summary).** In the CIL study, 185 is the number of available e-book titles across *all* publishers, and the 82.7% metered share is across all publishers. Of those titles, 150 were Big Five, and only 8 of the 150 were perpetual. The BE report's Summary says "82.7% of available Big Five e-book titles were metered." PC-08 states it correctly.
  2. **The library price premium has one research origin, counted as several.** BE-01–04, BE-09, PC-07 and PC-08 all come from one 2025 study. PC-09 comes from the same lead authors' 2024 study, seen second-hand. The authors hold library-advocacy roles (ReadersFirst, Library Futures, ALA eBooks Interest Group). The other price sources (ULC, Connecticut officials, ALA/PSU, HCPL) are also library-side, and ULC's figures are unsourced. So the per-copy premium is consistent across sources, but every source is on the library side. No publisher-side evidence was gathered.
  3. **BE-06's "3–5×" range is built on mixed bases.** It mixes print baselines with consumer e-book baselines, and its upper input of "$80" appears in no source (the maximum is $78). The BE Summary's "$13–$16 at consumer prices" treats Connecticut's ~$15 *print cost to libraries* as a consumer e-book price.
  4. **Connecticut law described more narrowly than the statute (BE-15, BE Q3 prose).** The validator read Public Act 25-9 directly. It prohibits nine kinds of contract terms. It does not use "repurchase" wording, and it does not regulate libraries "rather than publishers" in the way the prose implies. The trigger is a determination by the Secretary of the State in consultation with the State Librarian, and restrictions start 60 days later.
  5. **BE-16 may be outdated.** A Connecticut Library Consortium statement dated 2026-06-12 says Rhode Island's legislature passed similar legislation after the May 2026 article. Whether it was signed, and whether Connecticut's trigger has been met as of December 2026, was not established.
  6. **Pricing evidence is stale under the schema.** All title-level library price data is from August 2024 (PC-07/BE-01–04) or December 2023 (PC-09). That is past the 12-month pricing threshold.

## Verdict table

| ID | Verdict | Flags | Original conf. | Validated conf. | Indep. origins (validated) | Note |
|---|---|---|---|---|---|---|
| BE-01 | Supported | Outdated, Incentive bias, Duplicate evidence (PC-07) | Medium | Medium | 1 | $47.69 vs $17.90 (2.66×) and six-year "seven times" print confirmed. Data is August 2024 prices. Authors hold library-advocacy roles. |
| BE-02 | Supported | Outdated, Incentive bias, Duplicate evidence (PC-07) | Medium | Medium | 1 | $77.97 vs $21.79 (3.6×), six-year 5× confirmed. |
| BE-03 | Partially supported | Outdated, Duplicate evidence (PC-08) | Medium | Medium | 1 | 185 and 82.7% are across **all** publishers, not Big Five. Supportable: "Of 185 e-book titles available to US libraries (all publishers), 153 (82.7%) were metered (131 by time, 22 by circulations). 150 of the available titles were Big Five, and only 8 of those were perpetual (published 1985–2011). Smaller and independent publishers: 27 perpetual vs 9 metered. The article's counts do not fully reconcile (153 metered + 35 not = 188)." |
| BE-04 | Supported | Outdated, Duplicate evidence (PC-08) | Medium | Medium | 1 | 101 of 131 Big Five audiobooks perpetual, and 81.4% perpetual overall, confirmed. |
| BE-05 | Supported | Incentive bias | Low | Low | 1 (unnamed origin, not traceable) | ULC states "$13 in perpetuity" vs "$55 or more" for a single-user 2-year license, attributed only to "industry research." Undated. |
| BE-06 | Partially supported | Incentive bias, Contradicted by PC-10 (on the per-use basis) | Medium | Medium | 3 (all library-side) | Inference. The inputs give ~2.7× (vs print, CIL) to ~5.2× ($78 vs $15 print, CT), and ~4.2× ($55 vs $13, ULC, unsourced). "$80" is in no source. Supportable: "Per copy, library e-book licenses for popular Big Five titles cost roughly 2.7–5× the comparison price. The baselines are mixed (print and consumer e-book), and the only direct consumer e-book comparisons are ULC's unsourced figure and the older PC-09 dataset. Not tested per circulation." **Targeted 2026-12-07:** the open question on a publisher-side rationale is now partly answered (G01-BE-02, G01-BE-04 to G01-BE-07). None of the new claims disputes the per-copy figures. The "3 origins" are still all library-side. |
| BE-07 | Supported | Selection/sampling bias (one state) | Medium | Medium | 1 | All figures confirmed and attributed to state library, consortium and association officials. The AAP comment added later objects to the law in principle and does not dispute the cost figures. |
| BE-08 | Supported | Incentive bias | Low | Low | 1 | Outside quick scope, checked incidentally because the source was fetched for BE-05. "At least $300 million," "nearly 200" members, "$4.5 billion," "50% or more" confirmed. Unsourced. |
| BE-09 | Partially supported | Outdated | Medium | Medium | 1 | Confirmed: the four vendors (OverDrive, OCLC's cloudLibrary, Lyrasis's Palace, Midwest Tape's hoopla), OverDrive as "the market leader," and one vendor (Vendor 2) offering only 1-year PRH licenses. "Broadest title availability" was not confirmed in the validator's retrieval. Supportable wording drops it. |
| BE-10 | Supported | — | Medium | Medium | 1 | NISO: ReaderLink acquisition cancelled in September, shutdown planned for January 2026, OverDrive reaching out to libraries. The article is dated October 2025 (no exact day). |
| BE-11 | Supported | — | Medium | Medium | 1 | Post dated 2025-11-10. Boundless discontinued Dec 1, titles "transferred to Overdrive," checkouts, holds and history lost, no export. Silent on license terms. |
| BE-12 | Not checked | Claim type mislabeled | Low | Low | 0 | Unknown, not re-searched. Its second sentence (consolidation toward OverDrive) is a Hypothesis resting on one library's migration (BE-11), not an Unknown. NISO also links a trade report that Amazon may be expanding its library business (not fetched), which bears on the consolidation framing. |
| BE-13 | Supported | Incentive bias | Medium | Medium | 1 | Copyright Alliance: passed 2021-05-30, effective 2022-01-01, preliminary injunction 2022-02-16. AAP: 2022-06-13 final ruling, *AAP v. Frosh*, D. Md., preempted by the Copyright Act. AAP describes the law as requiring licensing "on terms set by the state." "Reasonable terms" is the advocates' framing. Appeal status still unconfirmed. |
| BE-14 | Supported | Incentive bias | Medium | Medium | 1 | A5837B veto on 2021-12-29 citing preemption, and the 2021–2022 bills in RI, MO, IL, TN and CT, confirmed. Historical. Later bills (CT 2025, RI 2026) aren't covered by this source. |
| BE-15 | Partially supported | — | Medium | High (for corrected wording) | 1 (primary statute now read) | Cited blog supports the claim as worded. Statute (PA 25-9, sSB 1234, approved 2025-05-29) read directly. Supportable: "Public Act 25-9 bars Connecticut libraries from entering or renewing e-book/audiobook contracts with nine listed kinds of terms. These include limits on loan counts combined with loan periods, and limits on contract duration unless a pay-per-use or perpetual option is offered on commercially reasonable terms. The restrictions take effect 60 days after the Secretary of the State, consulting the State Librarian, determines that other states with an aggregate population of at least 7 million have enacted substantially similar laws." |
| BE-16 | Supported | Outdated | Medium | Medium | 1 | Accurate as of 2026-05-27. A CLC statement dated 2026-06-12 reports Rhode Island legislative passage, with signature status and provisions not stated. Trigger status as of December 2026 unknown. |
| BE-17 | Supported | — | High | High | 1 | The Copyright Office summary confirms that the Second Circuit upheld rejection of IA's fair use defense and judgment for four publishers (127 books), with the copies working as a substitute for licensed editions. The summary gives only the year 2024. |
| CU-01 | Supported | — | High | High | 1 | 0.49 → 0.90, +84%, "continued to grow each year." 9,045 of 9,246 libraries. |
| CU-02 | Partially supported | Claim type mislabeled (second sentence) | Medium | Medium | 1 | Locale figures confirmed, including rural 0.74. "Largest relative gain" is not stated by IMLS. It is computable only for city (0.69→1.31), suburban (0.63→1.26) and town (0.48→0.82), because the brief gives no FY2018 rural value. Supportable: "Suburban median e-circulation doubled (0.63→1.26), the largest gain among the three locales with FY2018 values given." |
| CU-03 | Supported | — | Medium | Medium | 1 | 3.91 physical vs 0.90 electronic confirmed. Ratio ≈4.3:1. Correctly labeled Inference. |
| CU-04 | Supported | Incentive bias | Medium | Medium | 1 | All figures confirmed. Source inconsistencies: 2025 growth given as both 10.9% and 10%, and the 2019 base differs (see Contradictions). |
| CU-05 | Supported | Incentive bias | Medium | Medium | 1 | All figures confirmed. "Growing much faster" holds for 2024–2025. In 2020, e-books grew faster (+40%) than audiobooks (+20%). |
| CU-06 | Supported | Selection/sampling bias | Medium | Medium | 1 | Confirmed. The 58% and 57% figures apply among physical library patrons. Among all Black respondents the rate was 47%. Fielded March 2022 (pandemic-era, near the 5-year threshold). |
| CU-07 | Supported | Selection/sampling bias | Medium | Medium | 1 | 27 days, 6:1 vs 3:1, and "several weeks or even months" confirmed. Cuyahoga is also the ethnographic site of the same author team (CU-06), so it isn't an independent vantage point. |
| CU-08 | Supported | Outdated, Incentive bias | Low | Low | 1 | 187M holds, +44%, 2020 confirmed. A 2020 adoption metric is past the 3-year threshold. |
| CU-09 | Supported | Selection/sampling bias | Medium | Medium | 1 | Confirmed. The researcher's "internally inconsistent" note is probably mistaken: 83% not deterred is consistent with 17–21% deterred by generation. |
| CU-10 | Supported | Outdated | Medium | Medium | 2 | ALA/PSU: Audible exclusives mostly unavailable, about 400 libraries get some Amazon originals via Palace, "the only platform" with that access. HCPL: Amazon imprints, Brilliance, KU exclusivity. "None via OverDrive" follows from "only platform." Availability terms are over 12 months old. |
| CU-11 | Supported | Selection/sampling bias | Medium | Medium | 1 | "A majority" of non-users (no exact figure). 41% of physical visitors. Libby's consortium branding example (Oregon) confirmed. |
| CU-12 | Supported | (Historical; correctly labeled) | Low | Low | 1 | 62%, 56%, 52%, 18%. n=2,986, ±2 points, Nov–Dec 2011, partly Gates-funded. |
| CU-13 | Partially supported | Incentive bias, possible Circular source | Medium | Medium | 2 (possibly 1, see shared origins) | "3–4 times," "on average 3 times," HCPL "many times," and cost as largest barrier confirmed. The 27% is an estimate for **2021 from a Library Journal survey** cited by the report (30% for suburban and urban), not an ALA/PSU national figure. |
| CU-14 | Not checked | — | Medium | Medium | n/a | Unknown, not re-searched. The ALA/PSU statement that no "singular, comprehensive dataset" exists is confirmed. |
| PC-01 | Supported | — | High | High | 1 | 6103 (updated 2026-09-03) confirms the steps, the Holds place-in-line, the Wi-Fi offline default and "all you need is a library card." 6144 (updated 2026-12-07) says free to borrow with a valid card, with no subscriptions, in-app purchases or late fees. That conflicts with the PC report's note that 6144 only pointed to 6103. |
| PC-02 | Supported | Outdated | Medium | Medium | 1 | All terms confirmed. Last modified 2025-04-25, over 12 months for product terms. |
| PC-03 | Supported | — | High | High | 1 | Modified 2026-08-24. Patron message and midnight reset confirmed. |
| PC-04 | Supported | — | High | High | 1 | Confirmed, including the concurrent-user metered variant, CPC monthly budget and per-user limit, and subscriptions mostly expiring after a set period. The page also notes Libby doesn't show patrons remaining checkouts or time. |
| PC-05 | Supported | — | Medium | Medium | 2 | Inference follows from PC-02–04. |
| PC-06 | Supported | Outdated | Medium | Medium | 1 | Confirmed, including "usually 12 or 24 months." Evidence type is better labeled Primary: official/company (library) for the library's own practice. It is secondary on publisher policy. |
| PC-07 | Supported | Outdated, Incentive bias, Duplicate evidence (BE-01, BE-02, BE-09) | Medium | Medium | 1 | Confirmed. |
| PC-08 | Supported | Outdated, Duplicate evidence (BE-03, BE-04) | Medium | Medium | 1 | Correctly scoped to all 185 available titles. Source says "35 are not" metered, and the counts don't reconcile. |
| PC-09 | Supported | Outdated, Duplicate evidence (same lead authors as PC-07), Contradicted by G01-BE-07 (on price trend; G01-BE-07's claim is unquantified, see Targeted validation 2026-12-07) | Medium | **Low** | 1 (shared team with PC-07) | Coffman confirms $54.62 (almost 4× Kindle), $73.49 (3.85× Audible), +4.4% vs +1.8%. Lowered because it is second-hand (original not fetched), uses December 2023 prices (about 3 years old for pricing), and isn't independent of PC-07. |
| PC-10 | Supported | Incentive bias (minor) | Medium | Medium | 1 | 7,358 libraries, $0.93 vs $0.69 confirmed. That is about a 35% premium, falling to about $0.12 for libraries serving ≤50,000. Author is a retired LibraryIQ VP. The ledger's limitation that IMLS "electronic" spending includes databases is not in the article. Coffman cites the category as e-books, e-audiobooks and other circulating e-content. |
| PC-11 | Partially supported | — | Medium | Medium | 2 | "Small" understates a 35% median per-circulation premium. Supportable: "Per title, library licenses cost about 2.7–4× print or consumer prices (one research team, two datasets). Per checkout, one analyst's FY2022 IMLS calculation finds the median electronic cost about $0.24 (≈35%) higher than print, and he argues consortium access and staffing savings offset this." |
| PC-12 | Supported | — | Medium | Medium | 1 | Confirmed (2026-03-04; tool copy retrieved 2026-10-22). Standard also includes select Originals and Wondery+ streaming, which the article says is shutting down. Not checked on Audible's own page. |
| PC-13 | Supported | — | Medium | Medium | 1 | Confirmed. No prices given. |
| PC-14 | Not checked | — | Low | Low | 0 | Unknown, not re-searched. |
| PC-15 | Supported | — | Medium | Medium | 2+ | Inference follows from the cited claims. Audible Standard's "immediate access" is limited to one credit a month. |
| G01-BE-01 | Supported | Incentive bias | High | High (as a record of stated positions only) | 2 (both on the publisher/author side; AAP is also the origin of BE-13) | Targeted 2026-12-07. AAP release (2021-12-09) confirms the preemption, interstate commerce and due process grounds. It ties "timing, pricing, and formats" to "a return on their investments," and says the "vast majority" of members offer full digital catalogs. The Authors Guild post (2021-12-09) confirms preemption and harm to "small publishers, self-published authors." Neither gives sales data. AAP cites OverDrive checkout totals (same origin as CU-04). |
| G01-BE-02 | Supported | Outdated (policy withdrawn 2020-03-20), Incentive bias | Medium | Medium (as a 2019 historical statement) | 1 | Targeted 2026-12-07. LJ (undated, late July 2019) confirms "growing fears," "well under two dollars and dropping," the three growth drivers, and a $30 perpetual copy on release (down from $60) with more copies after eight weeks. The LJ quote leaves the scope of the 45% figure ambiguous. Publishers Weekly confirms it is 45% of **Macmillan's** US e-book reads. A second LJ article confirms the embargo ended 2020-03-20, with COVID-19 cited. Should be labeled historical. LJ's author disputes the memo's framing, citing a 2018 study (not traced). |
| G01-BE-03 | Supported | Incentive bias | High | High (as a record of the stated position only) | 1 (co-sponsor of the Secretariat study) | Targeted 2026-12-07. Confirmed (2026-09-01, updated 2026-09-21): not "an argument against" lending; opposes price-cap and simultaneous-copy bills; supports library funding, pay-per-read (citing OverDrive's existing model, i.e. CPC in PC-04), differential pricing, windowing "worth reconsidering for bestsellers," state tax credits, and assessing intermediaries. Slight reframing: the Guild says it commissioned the study "in connection with ongoing state legislative efforts," to assess impact. |
| G01-BE-04 | Supported | Incentive bias, Duplicate evidence (shares origin with G01-BE-05 to G01-BE-07) | Medium | Medium | 1 | Targeted 2026-12-07. All figures confirmed: print units −0.85% to −0.90%, revenue −0.83% to −0.88%. Adult fiction units −0.95% to −1.00%, revenue −0.89% to −0.94%. 50 states + DC, 2013–2023, IMLS + Circana BookScan, state and time effects, juvenile excluded. "Necessarily indirect" and "might not truly be exogenous" confirmed (the latter refers to "digital intensity"). The cover date is **August 2026**, not September (released 2026-09-01). The document doesn't state peer-review status. |
| G01-BE-05 | Supported | Incentive bias, Selection/sampling bias (one metro), Duplicate evidence (G01-BE-04) | Medium | Medium | 1 | Targeted 2026-12-07. About 122,000 titles (about 2.2M title-months), Jan 2017–Dec 2024, SPL + Seattle-Tacoma Circana. A 25-point rise goes with −2.1% (baseline), −3.5% (front-list adult fiction) and −7.0% (front-list YA), confirmed. The back-list figures that were missing: −5.1% adult fiction, −9.0% YA. The authors note it covers one library system, has possible attenuation, and reflects waitlist-constrained access. |
| G01-BE-06 | Partially supported | Incentive bias, Duplicate evidence (G01-BE-04) | Low | Medium (for corrected wording) | 1 | Targeted 2026-12-07. "Not serving as a channel for discovery" confirmed in the study's Executive Summary and the AAP release. Bestseller model now seen: 600 PubTrack fiction bestsellers, 2017–2024, national e-book sales against SPL availability, Google Trends demand control. Coefficients are about −0.19% to −0.28%, with no confidence intervals in the text read. "Especially early in a book's life" comes from the title-level (Seattle) finding, not the bestseller model. Supportable wording is in the Targeted section. Raised because the source and coefficients were verified. |
| G01-BE-07 | Supported | Incentive bias, Contradicted by PC-09 (price trend; different metric) | Medium | Medium (as a record of the argument). The factual premise is unsourced. | 1 | Targeted 2026-12-07. "Little evidence" of market failure and "costs per license have fallen" confirmed in the Executive Summary. Terms "reflect a market process." In both halves of the PDF read, **no metric, source, period or unit** is given for falling cost per license or growing holdings. The AAP release calls for fully funding libraries and market negotiation "free of government regulation by state or local governments." |
| G01-BE-08 | Supported (cited content). The Unknown was not re-searched. | — | Low | Low | 1 | Targeted 2026-12-07. NBER WP 30392 (Reimers and Waldfogel, August 2022) confirmed: IMLS data for 2013–2019, 8,418 systems, no sales-effect estimate, "patrons regard physical and ebooks as substitutes." A footnote cites the Japanese study ("a quarter to a half of a sale") and the Google Books study ("can stimulate demand"). The evidence-type label is self-contradictory (see Claim-type corrections). |
| G01-BE-09 | Partially supported | Confidence overstated (point 1) | Medium | Medium (for corrected wording) | 3+ claimed. The publisher side is effectively AAP + Authors Guild (who also commissioned the study) + Macmillan 2019 | Targeted 2026-12-07. Points 2 and 3 follow from the cited claims. Point 1: the library-side "discovery" position has no claim ID in the ledger. Point 4 overgeneralizes: pay-per-loan, differential pricing, windowing and tax credits are Authors Guild positions only. "State bills would cap prices" is the publisher-side description. Connecticut's PA 25-9 (BE-15 as validated) has no price cap. Supportable wording is in the Targeted section. |

## Unsupported assertions in report prose

1. **BE Summary, bullet 2:** "82.7% of available Big Five e-book titles were metered." The source applies 82.7% to all publishers (see BE-03).
2. **BE Summary, bullet 1, and BE Q1:** "typical library e-book licenses at $55–$80, against about $13–$16 at consumer prices (BE-05, BE-07)." No source gives $80 (BE-07 tops out at $78). BE-07's ~$15 is the *print cost to libraries*, not a consumer price, and no source gives $16.
3. **BE Summary, bullet 6:** the Internet Archive ruling "closed off one unlicensed alternative to publisher licensing." This is an interpretation with no claim behind it. BE-17's own limitation notes that the summary doesn't discuss library licensing. It should be labeled as an inference or a question.
4. **BE Q3:** Connecticut's law "bars libraries from signing contracts that require repurchase ... rather than regulating publishers directly." The statute's scope is broader (nine prohibited term types; see BE-15).
5. **BE report header:** "Claims recorded: 16." The report contains 17 (BE-01–BE-17).
6. **CU Summary, bullet 5:** "Hold queues are the most documented pain point." No claim ranks pain points by documentation. The one ranked dataset (CU-12, 2011) puts missing titles (56%) above waiting lists (52%).
7. **CU Contradictory evidence:** "print was Gen Z's top preferred format in the ALA survey (CU-06 source)." No claim ID, and not checked.
8. **PC Q1:** "Evidence is official and recent." PC-02 was last modified in April 2025, more than 12 months ago.
9. **PC Q3:** "Verified prices as of March 2026" and "one credit you keep." The prices come from secondary journalism only, not official pages, so "verified" overstates them. TechRadar says the credit is kept only as long as you don't cancel.
10. **PC Q2:** metered copies "can vanish from the catalog unless it buys them again." The author flags this as lacking direct evidence. It has no claim ID and should be an explicit Hypothesis.

The BE Gaps mention of the Macmillan 2019–2020 embargo is correctly labeled as unsourced background knowledge.

## Source independence: shared origins

| Origin | Claims relying on it | Effect |
|---|---|---|
| Blackwell, Halperin, Mason, Parker 2025 CIL study (August 2024 prices) | BE-01, BE-02, BE-03, BE-04, BE-09, PC-07, PC-08. Inputs to BE-06 and PC-11 | One origin counted across two streams (`Duplicate evidence`). |
| Blackwell & Parker 2024 (December 2023 prices), via Coffman | PC-09 | Same lead authors as above. Two datasets from one team, not independent corroboration. |
| ALA/PSU author team (Noorda & Inman Berens): Gen Z survey and Ecosystem report | CU-06, CU-07, CU-09, CU-11, part of CU-10, part of CU-13 | CU-11's two sources count as one origin (correctly recorded). CU-07's Cuyahoga data comes from the team's own fieldwork site. |
| ALA/PSU "3× / 3–4× consumer price" (underlying data not shown) | CU-13, input to BE-06 indirectly via the PM test | Possible `Circular source`. One study author chairs the ALA eBooks Interest Group, and the multiple matches the Blackwell/ReadersFirst data. Not confirmed. If so, CU-13's two origins and the premium's corroboration shrink further. |
| OverDrive annual press releases (infoDOCKET reprints) | CU-04, CU-05, CU-08. Also the Copyright Alliance's "record circulation" argument (BE-14 source) | infoDOCKET reprints are not independent of OverDrive. The rightsholder argument also rests on vendor self-report. |
| Urban Libraries Council "E-Book Pricing Crisis" (unnamed "industry research") | BE-05, BE-08, input to BE-06 | Untraceable origin. Advocacy incentive. |
| UConn Journalism, 2026-05-27 (state library officials) | BE-07, BE-16 | One article, one set of interested officials. |
| Harris County Public Library blog, 2024-11-24 | Part of CU-10, part of CU-13, PC-06 | One library's explainer used in two streams. |
| Copyright Alliance policy page | BE-13 (with AAP), BE-14 | Rightsholder-aligned. BE-13's two sources share one origin (correctly recorded). |
| IMLS Public Libraries Survey | CU-01, CU-02, CU-03, PC-10 (FY2022 via Coffman) | Same government dataset, different years and analysts. Consistent, not independent. |
| TechRadar, 2026-03-04 | PC-12, PC-13 | One secondary article. |
| **Library-side incentive across the price question** | BE-01–06, BE-07, CU-13, PC-07–09 | Every origin for "libraries pay more per copy" is on the library side. This doesn't make it wrong, and the figures are specific and mutually consistent. But "3 independent origins" in BE-06 should be read as three library-side origins, with no publisher-side check. |

## Outdated evidence

- **Pricing (12-month threshold):** BE-01–04, BE-09, PC-07, PC-08 use August 2024 prices. PC-09 uses December 2023 prices. No 2025–2026 title-level library price data was validated. The PC report notes a ULC 2026 document and a hoopla "Publisher Landscape 2026." The ULC document was fetched (BE-05/08) but has no title-level data.
- **Feature availability (12 months):** PC-02 (hoopla terms, April 2025), CU-10 and PC-06 (Amazon/Audible non-availability, 2023 and November 2024).
- **Adoption metrics (3 years):** CU-08 (2020 holds).
- **Regulation (superseded by a later change):** BE-16. Rhode Island legislative passage was reported 2026-06-12, after the claim's May 2026 date. BE-13: the appeal status of *AAP v. Frosh* is still unconfirmed.
- **Customer behavior (5 years):** CU-06, CU-09, CU-11 were fielded March 2022. They are just inside the threshold but carry pandemic-era framing. CU-12 (2011) is explicitly historical and correctly labeled.

## Sampling, selection and incentive bias

- **Incentive, library-side:** CIL study authors (library directors and advocacy roles), ULC, Connecticut officials, ALA/PSU, HCPL. All are on one side of an active pricing and legislative dispute.
- **Incentive, rightsholder-side:** AAP and the Copyright Alliance (BE-13, BE-14). Facts of public record check out, but the framing is partisan.
- **Incentive, vendor:** OverDrive self-reported records (CU-04, 05, 08). hoopla and OverDrive docs are reliable for their own product rules.
- **Incentive, analyst:** Coffman (PC-10) is a retired executive of a library analytics vendor. The direction of any incentive is unclear.
- **Sampling:** The CIL sample is bestseller- and award-skewed (about 69% fiction) and excludes pay-per-use prices. The ALA Gen Z survey is a non-probability online quota sample, ages 13–40 only. Wait-time data comes from one large, well-resourced system (CU-07). Cost figures are from one state (BE-07). Boundless migration evidence is from one library (BE-11).
- **Geography:** OverDrive figures are global and include schools (CU-04, 05, 08), not US public libraries only.

## Contradictions

1. **Per-copy premium vs per-circulation cost.** One side: BE-01/PC-07 (2.66× print, 7× over six years), PC-09 (~4× Kindle), BE-05, BE-07, CU-13. The other: PC-10 (median electronic cost per circulation $0.93 vs $0.69 print, author argues not overpriced). These measure different units, so it isn't a direct contradiction. Neither side is clearly stronger. The premium side is more specific but comes from one research team plus advocacy groups. The per-use side is one analyst's calculation on government data, with an "electronic" category broader than e-books.
2. **OverDrive 2019 baseline.** OverDrive's 2020 release ("430M, +33%") implies about 323M in 2019. The ALA/PSU report gives 366M for 2019 but also calls 366→430 "33% growth," which is arithmetically about 17.5%. The ALA/PSU figure is internally inconsistent, so OverDrive's own release is the stronger side.
3. **OverDrive 2025 growth.** The same infoDOCKET page says both 10.9% and 10%. Unresolved.
4. **Baker & Taylor end date.** NISO says operations end in January 2026 (planned). The SJPL FAQ says B&T "went out of business in December 2025." These may be reconcilable (Boundless off on 2025-12-01, wind-down into January). Unresolved.
5. **CIL internal counts.** 153 metered + 35 not = 188, and 150 Big Five + 36 indie = 186, against 185 available. The source doesn't explain the gap, so treat the counts as approximate.
6. **PC-01 access note.** The PC report says Libby article 6144 only pointed to 6103. The validator's fetch found 6144 stating free borrowing with a valid card. The claim is supported either way. The difference likely reflects model-summarized fetches.

## Claim-type corrections

| ID | Labeled as | Should be | Why |
|---|---|---|---|
| BE-12 | Unknown | Split: Unknown (market shares) + Hypothesis (consolidation toward OverDrive) | The consolidation sentence is a pattern inferred from one library's migration, not an unknown. |
| CU-02 | Fact | Fact (locale figures) + Inference (suburban "largest relative gain") | IMLS doesn't state the comparison, and the rural FY2018 baseline isn't given. |
| BE-06 | Inference | Inference (keep), with corrected range | The label is right. The range and inputs need correcting (see verdict table). |
| PC-06 | Fact / Journalism | Fact / Primary: official/company (library) | Evidence-type correction. A library's own patron explainer isn't journalism. |

## Key claims by type (after validation)

- **Facts:**
  - US public library e-circulation per person rose from 0.49 to 0.90 (median, FY2018–FY2023, +84%), rising every year. Physical circulation median was 3.91 in FY2023 (CU-01, CU-03 inputs).
  - In an August 2024 sample of 204 popular titles, library e-book licenses averaged $47.69 vs $17.90 print (2.66×), and audiobooks $77.97 vs $21.79 consumer (3.6×). 82.7% of available e-book titles (all publishers) were metered, and only 8 of 150 available Big Five e-book titles were perpetual. About 81% of audiobook titles were perpetual (BE-01–04 as corrected; PC-07, PC-08). One research team, library-aligned, pricing now over 2 years old.
  - Per the IMLS FY2022 data as analyzed by one author, median cost per circulation was $0.93 electronic vs $0.69 print (PC-10).
  - OverDrive defines four lending models (OC/OU, Metered Access, Cost Per Circ, Subscription), and hoopla uses Instant/Flex with library-set monthly and collective daily borrow limits (PC-02, PC-03, PC-04).
  - Libby and hoopla are free to patrons with a library card (PC-01, PC-02).
  - Maryland's 2021 law was held preempted (2022). New York's 2021 bill was vetoed. Connecticut's PA 25-9 was enacted in 2025 but is conditional on a 7-million-population trigger, not met as of May 2026 (BE-13–16, BE-15 as corrected).
  - The Second Circuit ruled the Internet Archive's scan-and-lend program was not fair use (BE-17).
  - Baker & Taylor closed and Boundless was discontinued on 2025-12-01 (BE-10, BE-11).
  - Amazon-imprint, Audible-exclusive and KU-exclusive titles are largely unavailable to libraries, as of 2023–2024 (CU-10).
  - One large system reports a 27-day average digital wait and a 6:1 e-book hold ratio (CU-07, single library).
  - Among US 13–40-year-olds in 2022, 37% had borrowed digitally, 83% said waits don't deter them, and a majority of non-users didn't know how to access digital collections (CU-06, CU-09, CU-11; non-probability sample).
- **Inferences:**
  - Per copy, library e-book licenses cost roughly 2.7–5× the comparison price, on mixed baselines (BE-06 corrected).
  - "Costs more" holds per title, while per checkout the median premium is about 35% in one analysis and contested (PC-11 corrected).
  - Single-user models produce holds, and pay-per-use models produce budget caps (PC-05).
  - The patron trades waiting for $0 vs monthly subscription fees (PC-15).
  - Physical circulation is about 4× electronic by median (CU-03).
- **Hypotheses:**
  - Digital lending platforms are consolidating toward OverDrive after Boundless's exit (from BE-12).
  - Expiring metered licenses make titles disappear from patrons' catalogs (PC report prose).
  - The ALA/PSU price multiple may trace to the same Blackwell/ReadersFirst data (shared-origin note, unconfirmed).
- **Unknowns:**
  - Quantified platform market shares (BE-12).
  - A representative post-2019 survey of US adult digital borrowers and national wait-time data (CU-14).
  - Kindle Unlimited's current price and terms (PC-14).
  - Publisher-side pricing rationale (BE Gaps).
  - Current (2025–2026) title-level library prices.
  - Whether Connecticut's trigger has been met after Rhode Island's 2026 action.

## Validation access limitations

- All 27 fetches succeeded, and none were paywalled or blocked. WebFetch returns model-generated summaries, so exact wording checks rely on the summarizer's quotations. Several pages were stored copies: TechRadar retrieved 2026-10-22, Pew 2026-11-05, OverDrive 2020 retrieval date unknown.
- Not fetched: the original Blackwell & Parker 2024 article (PC-09), the *AAP v. Frosh* docket, the Second Circuit opinion, the NY veto message, official Audible and Spotify pricing pages, the NISO-linked trade report on Amazon's library business, and details of the Rhode Island bill or its signature.
- One search was run (Connecticut trigger status). It surfaced the 2026-06-12 Connecticut Library Consortium statement on Rhode Island. Unknown claims were not re-searched, and no contrary-evidence searches were run, which is permitted at quick depth.
- Glob and Grep were not available in this session. Files were read by known paths. Bash was not used.
- No text addressed to AI agents was found in any fetched source.

## Targeted validation: 2026-12-07

Trigger: gap round 01 (business-ecosystem stream), started from the PM review checkpoint (see `pm-review.md`).

- **Mode:** Targeted. **Depth:** quick.
- **Scope:** G01-BE-01 to G01-BE-09. All nine are cited in the gap report's Summary, so all nine are in quick-depth scope and all were checked. Existing claims were checked for contradiction, duplication and shared origins, with a focus on BE-01 to BE-06 and PC-07 to PC-09. Existing verdicts were not re-validated. Only the BE-06 and PC-09 rows were annotated.
- **Tool availability:** WebFetch and WebSearch available. **13 web calls: 11 fetches and 2 searches**, with no failures, paywalls or blocks. WebFetch returns model-summarized content, so quoted wording relies on the summarizer. The Secretariat PDF (about 202,000 characters) was read in two parts: characters 0–100,000 (twice, with different prompts) and 100,000–200,000. The last ~1,900 characters were not read. The researcher had read only the first half. Stored copies: Library Journal and Publishers Weekly (retrieval time unknown) and NBER (2026-11-15). Glob and Grep were not available, and Bash was not used.

### PM input and validator conclusion

- **PM input (paraphrased from `pm-review.md`):** every pricing source is library-side. Before accepting the price premium as the explanation for hold queues, the PM wants to hear what publishers and their trade bodies say about why library licenses are priced and limited as they are.
- **Conclusion:** The gap round found genuine primary publisher-side material: AAP and Authors Guild statements, a 2019 Macmillan memo, and an AAP/Authors Guild-commissioned study. All of it checked out against its sources. It contests the *framing* of the library-side account: whether there is market failure, whether lending substitutes for sales or drives discovery, and who should set terms. It does **not** contest the *figures*. No publisher-side source disputes the per-title prices in BE-01 to BE-04 and PC-07 to PC-09, or explains how particular price points or metered terms (such as 24 months or 26 loans) are set. The one quantitative publisher-side counterpoint, that "costs per license have fallen" (G01-BE-07), comes with no metric, source, period or unit in the parts of the study read, so it cannot be weighed against PC-09.
- **Neither side's evidence tests whether price causes hold queues.** The study treats waitlists as a condition of its estimates ("constrained access"), not as an outcome. Problem 2 of the Full report is therefore **narrowed, not closed**. The per-copy premium still rests on one library-side research origin. A publisher-side rationale (substitution, return on investment, federal venue) now exists in the ledger, but the price-to-queue link is still untested.
- **Question for the PM:** the two sides argue in different units. Library sources use price per title, the publisher study uses cost per license and sales displacement, and Macmillan uses revenue per read. Which unit does your hold-queue question turn on?

### Summary

- **Claims checked:** 9 (G01-BE-01 to G01-BE-09)
- **Verdicts:** Supported 7 · Partially supported 2 (G01-BE-06, G01-BE-09) · Unsupported 0 · Source not found 0 · Inaccessible 0 · Not checked 0
- **Confidence changes:** 1 up (G01-BE-06, Low → Medium for the corrected wording, after the source wording and bestseller coefficients were verified), 0 down.
- **Existing rows annotated:** BE-06 (note) and PC-09 (contradiction flag). Their verdicts and confidence are unchanged.
- **Run totals after this pass (55 claims):** Supported 43 · Partially supported 9 · Unsupported 0 · Source not found 0 · Inaccessible 0 · Not checked 3. The Full-mode Summary above still shows the 46-claim totals.
- **Overall:** Every cited URL resolved to the document described. All quoted phrases checked (for example "growing fears," "vast majority," "not serving as a channel for discovery," "little evidence," "necessarily indirect") appear in their sources. No fabrication was found. The researcher reported the study's own causal caveats faithfully. The problems are scope and attribution.
- **Most serious problems:**
  1. **G01-BE-07's factual premise is unsourced in the study.** "Costs per license have fallen" and the growth in digital holdings are stated without a metric, source or period in either half of the PDF. The claim correctly records the argument, but the premise must not be used as evidence about prices. It is the only publisher-side quantitative point that bears on the library-side price figures.
  2. **The publisher side has fewer independent origins than it appears to.** AAP and the Authors Guild commissioned the Secretariat study. So G01-BE-01, G01-BE-03 and G01-BE-04 to G01-BE-07 all trace to two allied organizations, plus Macmillan's 2019 memo (policy withdrawn 2020). This mirrors the library-side concentration found in the Full pass.
  3. **G01-BE-09 overgeneralizes and has a one-sided gap.** It attributes Authors Guild-only positions (pay-per-loan, differential pricing, windowing, tax credits) to "publishers and authors' groups." Its library-side "discovery" position has no claim ID behind it.
  4. **G01-BE-06 attaches a qualifier to the wrong analysis.** "Especially early in a book's life" belongs to the title-level (Seattle) finding, not the bestseller model. The bestseller coefficients, now seen, are small (about −0.19% to −0.28%).
  5. **The gap report's prose overstates the conflict with BE-01** (see Unsupported assertions below).

### Supportable wording

- **G01-BE-06:** "For 600 fiction bestsellers (2017–2024), the study regresses national retail e-book sales on Seattle Public Library availability, with a Google Trends demand control. It reports small negative associations (about −0.19% to −0.28% for units and revenue) and concludes that, for bestsellers, library e-lending 'is not serving as a channel for discovery' but substitutes for national retail e-book sales. Its separate title-level analysis reports that substitution is strongest early in a book's lifecycle."
- **G01-BE-09:** "In this ledger, publisher-side and library-side accounts conflict on four points. (1) Price: library-side sources report per-title licenses at about 2.7× print, mostly on metered terms (BE-01, BE-03). The publisher-commissioned study says holdings grew and cost per license fell, without giving a metric (G01-BE-07). (2) Venue: AAP and the Authors Guild want terms set by private negotiation under federal copyright, while library advocates have pursued state laws (BE-13 to BE-15). (3) Remedy: AAP calls for more library funding and market negotiation. The Authors Guild also supports pay-per-loan, differential pricing, possible windowing of bestsellers and publisher tax credits. State laws restrict contract terms (Connecticut, BE-15), or, as the publisher side describes some bills, cap prices. (4) Sales effect: the publisher-commissioned study reports substitution, with no discovery effect for bestsellers (G01-BE-04 to G01-BE-06). A library-side discovery position is not documented in this ledger."

### Unsupported assertions in gap report prose (`reports/gap-01-business-ecosystem.md`)

1. **Summary, bullet 5:** "That cuts directly against the library-side pricing account in BE-01." BE-01 is a point-in-time per-title ratio against print. G01-BE-07 is an unquantified trend claim. The report's own G01-BE-07 limitation says the two may not conflict like for like. Supportable: the two accounts point in different directions, but on different, and in G01-BE-07's case unstated, metrics.
2. **Q3:** state bills would mandate terms, "but courts have struck them down on preemption grounds." The plural overstates the record. The ledger has one court ruling (Maryland, BE-13). New York's bill was vetoed (BE-14), not struck down. The Authors Guild's 2026 statement that many bills failed "on constitutional grounds" is its own characterization.
3. **Q1:** "The Secretariat study notes that the licenses are one-copy/one-user or time-limited." No claim ID is behind this. The validator's reading found that the study says terms "reflect a market process" and depend on each negotiation. The one-copy/time-limited description was not seen, though it may be in a part the summaries did not capture.
4. **Summary, bullet 2:** "'well under two dollars' net per library read." The source says "average revenue." "Net" is not in the source.
5. **Q3 and G01-BE-09:** the library side "supports discovery." No claim ID is behind this. Leads for a future round, not traced: a 2018 study cited by Library Journal's author in the Macmillan article, and Nagaraj & Reimers (2021), cited in the NBER paper.
6. **Contradictory evidence section:** Literary Hub (2026-09-14) has no claim ID and was not checked by the validator. The report labels it as directional opinion, which is appropriate.

The report's Access limitations and Gaps sections are accurate and candid, including the statement that only half the PDF was read.

### Source independence: shared origins (gap round 01)

| Origin | Claims relying on it | Effect |
|---|---|---|
| Secretariat Advisors study (Dutra and Stoner, cover dated August 2026), commissioned by AAP and the Authors Guild | G01-BE-04, G01-BE-05, G01-BE-06, G01-BE-07. The AAP release (publishers.org/?p=13865) and the Authors Guild's 2026 post restate it. | One origin (`Duplicate evidence` across four claims). The press release is an echo, which the researcher correctly counted as 1. |
| AAP and the Authors Guild as organizations | G01-BE-01 (2021 statements), G01-BE-03 (Authors Guild 2026), sponsors of the study above. BE-13 (AAP release) | G01-BE-01's count of 2 is correct for the two organizations, but they are allied parties to the dispute and co-commissioned the study. The publisher-side case rests on these two plus Macmillan. |
| Macmillan CEO memo, 2019 (via Library Journal; scope confirmed by Publishers Weekly) | G01-BE-02 | A separate company origin. Historical. |
| IMLS Public Libraries Survey | G01-BE-04 (state panel, 2013–2023), G01-BE-08 (NBER, 2013–2019), CU-01 to CU-03, PC-10 | One government dataset with different analysts and years. Consistent, but not independent on data quality or definitions. |
| OverDrive self-reported checkout totals | AAP 2021 release (G01-BE-01 source), CU-04, CU-05, CU-08 | Same vendor origin. |
| Seattle Public Library data | G01-BE-05 (title-level), G01-BE-06 (availability proxy for the bestseller model) | Both title-level analyses depend on one library system. |

**Duplication with round-1 claims:** none of the G01 claims duplicates an existing claim. G01-BE-01 and BE-13 concern the same lawsuit but different facts (grounds versus outcome), and both draw on AAP releases. None of the new claims shares an origin with the Blackwell et al. price studies (BE-01 to BE-04, PC-07 to PC-09), the ULC document (BE-05, BE-08) or the Connecticut officials (BE-07).

### Outdated evidence (gap round 01)

- **G01-BE-02:** superseded. A Library Journal article reports that Macmillan ended the embargo effective 2020-03-20, citing COVID-19, and returned to its pre-November 2019 library pricing. The memo's rationale and the 45% figure (2018–2019 data) are historical.
- **G01-BE-01:** 2021 statements, but not superseded. AAP's 2026 release restates the preemption position.
- **G01-BE-08:** NBER data runs from 2013 to 2019. It predates the pandemic and the 2020 surge in digital lending (CU-04).
- G01-BE-03 to G01-BE-07 are current (August and September 2026).

### Sampling, selection and incentive bias (gap round 01)

- **Incentive:** the Secretariat study was commissioned by two parties to the legislative dispute. The Authors Guild statement (G01-BE-03) comes from a co-sponsor. Macmillan's figures are company self-report with unpublished data. Library Journal is a library-side outlet, but here it relays Macmillan's words, and its author separately disputes the framing. This is the mirror image of the library-side incentive in the Full pass. Neither side has independent sales-effect evidence (G01-BE-08).
- **Sampling and method:** the state panel excludes juvenile titles. The title-level model covers one library system and metro. The bestseller model covers 600 fiction titles and uses one library's availability as a proxy for national access, which the authors say may attenuate estimates. All results are associations: the authors say the causal reading is "necessarily indirect," and the estimates reflect waitlist-constrained access.

### Contradictions (gap round 01)

1. **Price trend: G01-BE-07 against PC-09 (and the level gap in BE-01/PC-07).** Publisher side: "costs per license have fallen," with no metric shown. Library side: library e-book prices rose 4.4% from May to December 2023, against 1.8% for consumer e-books (PC-09, second-hand, Low), and per-title prices were 2.66× print in August 2024 (BE-01). The metrics and periods differ. PC-09 has data for a narrow window, and G01-BE-07 shows none. Neither establishes a multi-year per-title trend. The library side has the stronger evidence on what it measures. *Validator hypothesis, untested:* an average cost per license across whole collections could fall through a shift toward cheaper back-list and independent titles even if front-list prices rise. The researcher raised the same possibility.
2. **Discovery against substitution: G01-BE-06 against a library-side discovery position.** The library side has no claim in this ledger. Untraced leads: a 2018 study cited by Library Journal (2019), and Nagaraj & Reimers (2021) on Google Books availability, cited in the NBER paper. The scopes differ (national bestsellers against availability in general), so this cannot be settled from the ledger.
3. **Not a contradiction, but a unit cross-check.** Macmillan's "well under two dollars" per library read (G01-BE-02, 2019) is compatible with the round-1 per-copy premium. *Validator arithmetic, illustrative only:* BE-01's $47.69 average spread over a 26-checkout license is about $1.83 per checkout, and PC-10's median electronic cost is $0.93 per circulation. Most metered e-book titles expire by time, not by count (BE-03), so this is not a general per-read cost. The point is that the two sides measure different units, per copy against per read, which is the same unit problem noted in PC-11.
4. **G01-BE-01's "vast majority" of AAP members offering full catalogs against CU-10 (Amazon-imprint titles unavailable).** Not a direct conflict. AAP speaks for its members, and whether Amazon Publishing is a member was not checked.
5. **G01-BE-04/G01-BE-05 substitution in retail sales against G01-BE-08's substitution between formats within library circulation.** These are different questions and do not conflict.

**Contrary-evidence search:** one search for critiques of the Secretariat study returned only titles: Literary Hub, Alliance of Independent Authors pages, the National Diet Library's Current Awareness Portal and Publishers Lunch. None was fetched. No independent or library-association methodological rebuttal was identified. Contrary-evidence searches are not required at quick depth.

### Claim-type corrections (gap round 01)

| ID | Labeled as | Should be | Why |
|---|---|---|---|
| G01-BE-02 | Fact | Fact (historical) | A 2019 statement of a policy withdrawn in March 2020. |
| G01-BE-06 | Fact | Fact, with corrected scope (see Supportable wording) | The early-life qualifier belongs to the title-level analysis. |
| G01-BE-07 | Fact (what the study and sponsors argue) | Keep. The embedded premise ("cost per license fell") is an unsupported assertion by the study, not a Fact about prices. | The study gives no metric, source or period for it. |
| G01-BE-08 | Unknown; evidence type "Research: peer-reviewed (working paper, not yet peer-reviewed)" | Unknown; evidence type "Research: peer-reviewed category (NBER working paper; not peer-reviewed)" | The current label contradicts itself. The schema's category explicitly includes working papers. |
| G01-BE-09 | Inference | Inference (keep), with corrected wording | Point 1's library side has no claim behind it, and point 4 overgeneralizes Authors Guild positions. |

### Key claims by type (gap round 01, after validation)

- **Facts:**
  - AAP opposed Maryland's law on preemption, interstate commerce and due process grounds, citing publishers' need to control timing, pricing and formats for a return on investment. The Authors Guild backed it on preemption grounds and on harm to small and self-published authors (G01-BE-01, 2021).
  - In 2019, Macmillan attributed its library embargo to fears of cannibalization, saying 45% of its US e-book reads were library borrows at well under $2 average revenue per read. The policy was withdrawn in March 2020 (G01-BE-02, historical).
  - The Authors Guild (September 2026) opposes price-cap and copy-limit bills. It supports more library funding, pay-per-loan, differential pricing, possible bestseller windowing, publisher tax credits and a review of intermediaries (G01-BE-03).
  - An AAP/Authors Guild-commissioned study reports that a 1-point rise in the library e-book share is associated with roughly a 0.85–1.0% fall in print units (state panel, 2013–2023), and larger title-level associations in Seattle. It concludes there is substitution and no discovery effect for bestsellers, with small bestseller coefficients (G01-BE-04 to G01-BE-06, as corrected).
  - The study argues there is "little evidence" of market failure, because holdings grew and cost per license fell. It gives no data for that premise (G01-BE-07, as a record of the argument).
- **Inferences:**
  - The two sides conflict on price framing, venue, remedy and sales effect, and they argue in different units (G01-BE-09, corrected).
- **Hypotheses:**
  - A falling average cost per license, if real, may reflect a shift in collection mix rather than lower front-list prices (validator, untested).
  - Substitution estimates made under waitlist-constrained access may not hold under different access conditions (from the study authors' own caveat).
- **Unknowns:**
  - An independent US estimate of library lending's effect on consumer sales (G01-BE-08).
  - The metric and data behind "cost per license fell."
  - How publishers set specific library price points and metered terms.
  - An independent or library-side methodological assessment of the 2026 study.
  - Whether the per-copy price premium causes hold queues (untested by either side).

### Validation access limitations (gap round 01)

- Fetched (11): the AAP 2021 release, the Authors Guild 2021 post, the Library Journal Macmillan embargo article, the Authors Guild 2026 post, the AAP 2026 release, the NBER WP 30392 PDF, the Secretariat PDF (3 fetches), the Publishers Weekly Macmillan article and the Library Journal embargo-end article.
- Searches (2): on Macmillan's 45% wording and the end of the embargo, and on critiques of the Secretariat study.
- Not fetched: the original Macmillan memo, Literary Hub, the critique pages surfaced by search, Kawaguchi & Kanazawa (2022), Nagaraj & Reimers (2021), the 2018 study cited by Library Journal, and the final ~1,900 characters of the Secretariat PDF.
- The Publishers Weekly and Library Journal embargo-end pages showed no title or date in the fetched text. Their dates come from the events they describe (July 2019 memo; March 17, 2020 letter).
- No text addressed to AI agents was found in any fetched source. The unread final segment of the Secretariat PDF could not be checked.
