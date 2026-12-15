# Fact-check of docs/research/35_cost_of_capital.md (sections A, C, D, E)

Checked 2026-11-29. Section B (model outputs) was skipped as instructed, except where an outside fact changes a premise.

## How to read this report

**What I could and could not open.** This matters for every verdict below.

- **WebFetch reached only `*.amazonaws.com`.** Every other host failed at DNS (`help.kalshi.com`, `news.kalshi.com`, `www.cftc.gov`, `cdn.cboe.com`, `content.naic.org`, `pages.stern.nyu.edu`, `www.gao.gov`, `www.reinsurancene.ws`, `www.artemis.bm`). `web.archive.org` is refused by the tool itself. The session's environment allows package registries only. To open the rest, those hosts have to be allowed in the session's network settings.
- **Kalshi's public S3 bucket is open and listable**, so I read Kalshi's own posted copies of its filings, both current rulebooks, and its public exchange data. Those rows are the only CONFIRMED ones that rest on a primary source.
- **WebSearch ran out.** I made 38 searches; the next 5 were refused because the turn's shared limit of 200 was used up. Rows marked "not reached" were queued behind that limit.
- **SNIPPET-ONLY means exactly that**: a search summary quoted the page, and I did not open it.
- **Two caveats on the primary reads.** PDFs I read directly (page images or `pdftotext`). JSON files and bucket listings were relayed by the fetch tool's summarising model, not seen raw. "Posted" dates are S3 `LastModified` stamps, not effective dates.

Extracted text of the PDFs I opened is in `(session scratch directory)/fc35txt/`.

Short names for sources opened (all under `https://kalshi-public-docs.s3.amazonaws.com/`):

| Short name | Path |
|---|---|
| MARGIN | `regulatory/notices/Klear%2040.5%28a%29%20Event%20Contract%20Margin%20-%20PUBLIC.pdf` (the doc's own URL) |
| PERPINT | `regulatory/notices/DCO%20-%20Perpetual%20Interest%20Program.docx.pdf` |
| DCM132 | `regulatory/rulebook/Kalshi%20DCM%20Rulebook%20v.1.32.docx.pdf` (posted 2026-11-20) |
| DCO16 | `regulatory/rulebook/DCO%20Rulebook%201.6.docx.pdf` (posted 2026-11-04) |
| TSY | `regulatory/notices/Klear%20Treasury%20Collateral%20Framework%20-%20Rule%2040.6%20Self-Certification.pdf` |
| CLARIF | `regulatory/notices/Klear%20Rulebook%20Clarification%20-%2040.6%20Submission.pdf` |
| PRECIP | `regulatory/product-certifications/PRECIPDAYSSCALAR.pdf` |
| PRECIP-AM | `regulatory/notices/PRECIPDAYSSCALAR%20Amendment%20(for%20posting).pdf` |
| RAINM-AM | `regulatory/notices/RAINM%20Amendment%20(for%20posting).pdf` |
| DLP | `regulatory/notices/Designated%20Liquidity%20Provider%20Market%20Making%20Program%20Amendment.pdf` |
| BLOCKS | `exchange-data/v1/blocks.json` (generated 2026-11-29) |
| SERIES | `exchange-data/v1/series.json` (generated 2026-11-29) |
| RATEJSON | `interest_rate.json` (modified 2024-10-11) |
| LIST | bucket listings, `?list-type=2&prefix=regulatory/notices/` and `regulatory/rulebook/` |

## Claims checked

| # | Doc line(s) | Claim as written | Verdict | What the source actually says | Source URL you opened | Suggested replacement text |
|---|---|---|---|---|---|---|
| **A** | | **Kalshi's rules** | | | | |
| 1 | 9, 69, 134, 355 | Kalshi pays 3.50% APY, variable, on cash and open positions | SNIPPET-ONLY | Search summary of the help page: "3.50% APY ... variable and can change at any time"; "you earn interest on your cash and open positions, including the collateral behind your positions". One third-party site cites 3.75% and Finder (Jan 2026) cites 3.25%; both look like older rates. | None (help.kalshi.com blocked) | Keep. Tag as snippet-confirmed until the page is opened. |
| 2 | 135, 359 | Base is available funds plus positions at last traded prices, snapshot at 12am ET | SNIPPET-ONLY | Summary: "Your portfolio value at the end of the day, based on last traded prices". The 12am ET time was not in the snippet. | None | Keep. |
| 3 | 136, 360 | Accrues daily, paid monthly, normally first week of next month, up to 10 business days | UNVERIFIABLE | Only "calculated daily and paid monthly" surfaced (2024 launch post, snippet). First-week and 10-business-day details not seen. Wayback blocked. | None | Keep the tag as the researcher's read. |
| 4 | 137, 361 | Eligibility: $250 average monthly balance; US and territories; SSN above $10 a year | SNIPPET-ONLY | Summary: "average monthly predictions balance, including cash and positions, must be at least $250"; "eligible users in the United States and its territories". SSN threshold not seen. | None | Keep. |
| 5 | 138, 372 | Interest launched 2024-10-10 at 4.05% | SNIPPET-ONLY | Kalshi blog (snippet): starting October 10 it pays 4.05% APY on cash and open positions. Help FAQ (snippet): accrual began "Thursday, October 10". Weak primary support: RATEJSON holds the value `405`, modified 2024-10-11. A sibling file `current_interest_rate.json` holds `419` (modified 2024-10-20); I could not tell what that measures. | RATEJSON | Keep. |
| 6 | 139, 373 | Rate ranged 3.25% to 4.05%; at least seven changes | UNVERIFIABLE | Rests on Wayback captures, which I could not open. Snippets are consistent with 4.05 (2024), 3.75 (undated), 3.25 (Jan 2026), 3.50 (now). | None | Keep as tagged. |
| 7 | 140, 141, 374 | 3.25% from December 2025 to September 2026; 3.50% first seen 2026-10-18 | UNVERIFIABLE | Same Wayback dependence. Finder's January 2026 review gives 3.25% (snippet). | None | Keep as tagged. |
| 8 | 142, 375 | Since August 2025 the rate has sat 50 bp below the Fed's upper bound | SNIPPET-ONLY | Arithmetic fits the snippet inputs: upper bound 3.75% gives 3.25%; 4.00% gives 3.50%. But the doc's own 2026-09-18 capture shows 3.25% one day after the upper bound became 4.00%. | None | "Since August 2025 it has tracked the upper bound minus 50 bp, with a lag of days to weeks after a Fed move." |
| 9 | 143, 375 | Fed funds target range 3.75% to 4.00% since 2026-09-17 | SNIPPET-ONLY | Fed statements (snippets): 2026-09-16 "raised the target range ... to 3-3/4 to 4 percent"; 2026-10-28 held, with two dissents for a further 1/4 point. | None (federalreserve.gov not tried after the DNS failures) | Keep. The next meeting is 8-9 December 2026. |
| 10 | 74, 144, 392 | One prediction-market rate, no maturity tiers | SNIPPET-ONLY | Summary lists one 3.50% rate plus the separate 7% perpetuals programme; no tiers mentioned. | None | Keep. |
| 11 | 75, 145, 393 | 7% on funds backing qualifying perpetual-futures positions; capped at $7 million; ends by 2027-08-28 | CONFIRMED | Klear 40.6(a) letter dated August 14, 2026: "the equivalent of 7% APY on Eligible Positions"; "capped at $7m in total payments"; in effect "until the earlier of August 28, 2027" or amendment. Eligible Positions = min(OI/2, margin deposits). Eligible: clearing members "not transacting through an FCM". Start no earlier than 5 PM ET 2026-08-28. | PERPINT (Kalshi's posted copy; the cftc.gov copy was not opened) | Optional precision: "7% on the lesser of half a member's perpetuals open interest and its margin deposits". |
| 12 | 146, 396, 708 | Polymarket Holding Rewards: 3.25% on the help page, 4.00% on the docs page, 4% at launch, 18 events | SNIPPET-ONLY | Both pages surfaced and disagree. Docs page: "4.00% annualized", variable. Help page: its worked example uses a 3.25% annual rate. Launch at 4% matches press headlines. The count of 18 events was not seen. | None | "Polymarket's docs page states 4.00%; its help page's worked example uses 3.25%." Do not present 3.25% as the stated current rate. |
| 13 | 147, 398 | ForecastEx coupon: benchmark minus 50 bp; 3.38% displayed | UNVERIFIABLE | Not reached (search limit). | None | None. |
| 14 | 148, 416, 789 | Rule 6.1(b): "All Trader positions are fully cash collateralized" (rulebook v1.18) | STALE | Current rulebook is v1.32. Rule 6.1(b) now reads: "All Trader positions in Fully Collateralized Contracts are fully cash collateralized, and no Member can take positions in Fully Collateralized Contracts that would lead to an exposure that exceeds the funds deposited in the relevant Member Account." I could not open v1.18 to confirm the old wording. | DCM132 | Quote the v1.32 text and cite v1.32 (posted 2026-11-20). Drop "current rulebook version not retrieved" from lines 148 and 789. |
| 15 | 79, 149, 407 | Margin filing dated 2026-09-22 under Regulation 40.5(a) | CONFIRMED | Letter dated "September 22, 2026", "Commission Regulation 40.5(a) — Adoption of the Event Contract Margin Framework". | MARGIN | None. |
| 16 | 150, 415 | Earliest effective date: first business day after the 45th calendar day, 2026-11-09 | CONFIRMED | "no earlier than the first business day following the forty-fifth calendar day after this submission". Day 45 is Friday 2026-11-06, so Monday 2026-11-09. | MARGIN | None for the arithmetic. See row 20 for what happened next. |
| 17 | 151, 409 | One-day margin period of risk; target above 99%; rates redacted | CONFIRMED | "a one-day (24-hour) margin period of risk"; "The model target exceeds the 99% confidence level"; Sections 2 to 4 "[Redacted ...]". | MARGIN | None. |
| 18 | 80, 409-412 | Available only through a futures broker or an approved institutional self-clearing member; new products default to full collateral; margin ramps to full collateral near resolution | CONFIRMED | "only through a futures commission merchant (“FCM”) or to an eligible contract participant (“ECP”) approved by Klear as a Self-Clearing Member"; "new products defaulting to full collateral until reviewed and approved"; "ramps margin toward full collateralization as a contract approaches resolution". Sports contracts are excluded. Klear's 2026-10-30 filing refers to "natural-person ECPs" clearing margined contracts, so "institutional" is Kalshi's framing, not the rule text. | MARGIN; CLARIF | Optional: "an eligible contract participant approved as a self-clearing member" in place of "institutional". |
| 19 | 152, 414 | Cboe letter dated 2026-11-04: one day is one-fifth of the five-day standard for swaps | SNIPPET-ONLY | Summary of the letter: swaps "are subject to a standard five-day MPOR"; "a liquidation period one-fifth the standard length for swaps"; Cboe's policy page lists it under November 4, 2026. Cboe also asked the CFTC to "extend its review period and solicit public comment". Klear's own Rule 7.3.D confirms the five-day floor for swaps. | DCO16 for the five-day rule; the letter itself not opened (cdn.cboe.com blocked) | Keep. |
| 20 | 18, 79-81, 153, 415-417, 773 | No CFTC approval, extension or rejection found as of 2026-11-28 | STALE | One newsletter (PredictionMarketPulse, "PMP Weekly — November 9, 2026", snippet only) reports that on November 4 the filing's status on cftc.gov changed to "Approval Pending (90)", with no extension letter posted. That is a 90-day review, which by my count ends Monday 2026-12-21. Single source; I could not check cftc.gov. Primary evidence that the rules are not in force: DCO16 lacks the proposed text in Rules 1.1 and 7.3.D, and no later Klear rulebook or margin notice is in Kalshi's bucket as of 2026-11-29. | DCO16; LIST | "The CFTC's review was reportedly extended to 90 days on 2026-11-04 (status 'Approval Pending (90)'; one newsletter, not checked on cftc.gov), which would put a decision around 2026-12-21. No approval is reported, and Klear's posted rulebook (v1.6) does not contain the margin amendments." |
| 21 | 77, 154, 404 | Chief executive said fully collateralized positions "tie up substantial capital for months or years" | CORRECTED | Deadspin, dated 09/23/2026 (snippet), quotes Tarek Mansour: "Fully collateralizing long-dated contracts ties up substantial capital for months or years, making participation impractical for many institutions." The verb inside the doc's quotation marks is changed. The "feature institutions asked for most" line was not seen. | None | Quote as: fully collateralizing long-dated contracts "ties up substantial capital for months or years". |
| 22 | 155, 156, 711, 758 | Collateral Return announcement dated 2022-12-01; help article archived 2024-09-10 | UNVERIFIABLE | Hosts blocked. | None | None. |
| 23 | 157, 424 | Liquidity-provider reward is set by auction at the provider's own estimate of its cost | CONFIRMED | Kalshi letter dated October 19, 2026: "Eligible Participants submit the minimum reward they would accept to meet the Incentive Period Requirements." Kalshi's posted copy is dated 19 October and effective 30 October; the doc cites a 14 October CFTC file, which may be an earlier version. | DLP | Optional: cite the 19 October amendment. |
| 24 | 157, 424 | 1 paid provider in the "Daily Rain" series | UNVERIFIABLE | Help page blocked. The filing's example table shows "Hourly Weather", target 2 providers, and is marked as an illustration. | DLP (does not settle it) | None. |
| 25 | 158, 428 | Determination takes one hour to more than twelve hours | UNVERIFIABLE | Help page blocked. | None | None. |
| 26 | 377, 385 | Rulebook says only that the clearinghouse "may pay interest" at a floating rate; broker customers' interest is left to the broker's agreements | CONFIRMED | "Klear may pay interest to Members’ accounts at a floating rate to be determined by Clearing House on funds in Participant’s accounts in excess of an amount to be determined by Clearing House. For FCM Customer’s funds, the distribution of such interest, if any, will be governed by the agreements ..." Same clause in Klear Rule 7.9.D. | DCM132; DCO16 | None. |
| 27 | 423 | Market-maker terms give lower fees, higher position limits and rewards, but no capital relief | CONFIRMED | Rule 4.3: "financial benefits, reduced fees, differing Position Limits and Position Accountability Levels, and enhanced access". Rule 4.5: accountability levels "10 times" those of others. Rule 6.1(b) has no market-maker exception. | DCM132 | None. |
| 28 | 416-417 | Every Kalshi event contract is still fully cash collateralized | CONFIRMED | Holds on the rulebooks posted in November 2026 (rows 14 and 20). One new fact belongs beside it: see "Facts the doc misses", item 1. | DCM132; DCO16 | Add the Treasury-collateral sentence from item 1 below. |
| **C** | | **Insurers** | | | | |
| 29 | 232, 519 | US P&C surplus $1,266B; net premiums written $976.8B; net writings leverage 77.3% | SNIPPET-ONLY | NAIC report text (snippets): surplus "increased 11.9% ... to a new all-time high of $1.27 trillion"; "net writings leverage ratio to 77.3%". $976.8B appeared only on a secondary site that credits NAIC. The exact $1,266B was not seen. | None (content.naic.org blocked) | Keep. |
| 30 | 20, 86, 233, 520 | $1.29 of surplus per $1 of annual net premium | CONFIRMED | 1 / 0.773 = 1.294. Dividing the row's own inputs gives 1,266 / 976.8 = 1.296, which rounds to $1.30, and 976.8 / 1,266 = 77.2%, not 77.3%. The two inputs are slightly inconsistent with each other. | Arithmetic | "about $1.3" or keep $1.29 and state that it is 1 / 0.773. |
| 31 | 234, 508 | Investment yield 3.56% (report text says 3.7%) | UNVERIFIABLE | Not in any snippet. | None | None. |
| 32 | 235, 511 | Underwriting margin averaged 1.3% over 2021-2025; investment income 9.3% of earned premium in 2025 | SNIPPET-ONLY | Combined ratios in snippets: 99.6, 102.5, 101.7, 96.9, 92.9. Their mean is 98.72, a margin of 1.28%. Column years were not all labelled in the snippet. The 9.3% was not seen. | None | Keep 1.3%. |
| 33 | 86-88, 236, 522 | Damodaran cost of equity for US P&C insurers 6.11% (January 2026) | SNIPPET-ONLY | Table row in the search summary: "Insurance (Prop/Cas.) \| 57 \| 0.48 \| 6.11% \| ... \| 5.78%", data as of January 2026. | None (pages.stern.nyu.edu blocked) | Keep. |
| 34 | 237, 525 | Guy Carpenter: reinsurer cost of equity 10.5% for 2026 | SNIPPET-ONLY | Reinsurance News (snippet): "10.5% cost of equity for 2026, up from 9.7% in 2025, 10.2% in 2024". | None | Keep. |
| 35 | 238, 529 | Reinsurers earned 16.4% to 21.9% on equity in 2023-2025 | SNIPPET-ONLY | Same article: 21.9% (2023), 16.4% (2024), 18.9% (2025). Guy Carpenter's January 2026 report had 2025 at 17.6%, still inside the range. | None | Keep. |
| 36 | 239, 527 | Required return is about 2 to 6 points over risk-free | CONFIRMED | 6.11 − 4.05 = 2.1; 10.5 − 4.05 = 6.5. | Arithmetic on rows 33-34 | None. |
| 37 | 240, 528 | EU cost-of-capital rate 6%, cut to 4.75% from 30 January 2027 | SNIPPET-ONLY | Several sources (snippets): "reduction in the cost-of-capital rate from 6% to 4.75%" in the amended Directive. The 30 January 2027 date was not in any snippet. | None | Keep; leave the date tagged secondary. |
| 38 | 241, 527, 786 | UK rate 4% (snippet only) | SNIPPET-ONLY | UK SI 2023/1346 (snippet): 'for "6%" substitute "4%"'. Norton Rose (snippet): "the PRA has reduced the cost of capital rate to 4%". Two sources now agree, one of them the legislation. | None | Keep. |
| 39 | 242, 504, 786 | Solvency II standard is 99.5% over one year | UNVERIFIABLE | Not searched before the limit. | None | None. |
| 40 | 243, 529 | Crop insurers: 14.5% target, 16.8% actual (2011-2022), 10.2% benchmark | SNIPPET-ONLY | GAO-24-106086 coverage (snippets): "average annual return on retained premiums was 16.8 percent"; "market-based rate of return of 10.2 percent"; "14.5 percent target rate". | None (gao.gov blocked) | Keep. |
| 41 | 244, 546 | Alternative capital $136B of $785B, 17% | SNIPPET-ONLY | Reinsurance News and Artemis (snippets): "record $785 billion"; "new high of $136 billion in 2025". 136 / 785 = 17.3%. | None | Keep. |
| 42 | 246, 706 | 3-month Treasury 4.35% on 2026-11-27; 3.87% average for 2026 | UNVERIFIABLE | Not reached (search limit). | None | None. |
| 43 | 247, 633 | Index insurance paid out 30% to 65% of premium; 3.3 to 1.5 times expected payout | UNVERIFIABLE | Sources not reached. The conversion is right: 1 / 0.30 = 3.3; 1 / 0.65 = 1.5. | Arithmetic only | None. |
| 44 | 102, 248, 630 | Weather-derivative loading of 20% to 25% of the payoff's standard deviation | UNVERIFIABLE | Not reached (search limit). | None | None. |
| 45 | 103, 249, 632 | Standard deviation 0.30; 6 to 7.5 cents; 60% to 75% | CONFIRMED | sqrt(0.1 × 0.9) = 0.30; 0.20 × 0.30 = 0.060; 0.25 × 0.30 = 0.075. | Arithmetic | None. |
| **D** | | **Other markets** | | | | |
| 46 | 98, 255, 595 | Cat bonds, 30 October 2026: spread 4.33%, expected loss 2.55%, collateral yield about 4.08%, difference 1.78 | SNIPPET-ONLY | Resonanz Capital, citing Plenum via Artemis (snippet): spread 4.33%, "lowest since 2017"; expected loss "rose to 2.55% from 2.25%". Artemis (snippet): overall yield 8.41%. 8.41 − 4.33 = 4.08; 4.33 − 2.55 = 1.78. | None (artemis.bm blocked) | Keep. |
| 47 | 256, 595 | Cat bonds, end of Q3 2026: yield over collateral 4.89%, expected loss 2.61%, difference 2.3 | SNIPPET-ONLY | Lane Financial note dated 9/28/2026 (snippet): "the spread has fallen to a low of 4.89% against a weighted average expected loss [EL] of 2.61%. That gives a “MULTIPLE” of 1.9". 4.89 − 2.61 = 2.28. The note predates quarter-end, and its as-of date was not shown. | None | Replace "end of Q3 2026" with "Lane Financial note of 28 September 2026". |
| 48 | 257, 595 | Cat bonds, late May 2026: spread 5.72%, expected loss 2.39%, difference 3.33 | SNIPPET-ONLY | Plenum (snippet): 5.72% "as of May 20, 2026". The 2.39% was not found; Plenum's 1 May reading was 5.61% and 2.38%. | None | Keep 3.3; note the expected loss is unconfirmed. |
| 49 | 258, 596 | Hard-market spread above expected loss 7.16 (Q3 2023), 7.63 (Q3 2024) | UNVERIFIABLE | Not reached (search limit). | None | None. |
| 50 | 259, 601 | Issuance multiples 3.71 (2024), 3.0 (2025), 2.4 (2026 to date) | SNIPPET-ONLY | Artemis on AM Best (snippet): "tracking at 2.4x, a notable decrease from 2025's 3.0x and 2024's 3.71x". AM Best's own 2025 figure is 2.97. | None | Keep. |
| 51 | 260, 609 | Bodoff and Gan constant: 1.26% to 3.78% of limit a year | UNVERIFIABLE | Snippets confirm the form only (price is "a linear function of expected loss, with parameters that vary by peril and zone"). Neither number was seen. | None | None. |
| 52 | 261, 616 | Yardstick Re 2026-1: spread 1.95% on expected loss 0.19%, about 10 times | UNVERIFIABLE | Deal confirmed by snippets (€100m, German flood, priced "at lower pricing"). Neither figure was seen. 1.95 / 0.19 = 10.3. | None | None. |
| 53 | 262, 263, 645 | Trapped collateral about $15B, 16%; extension spread about 0.5% | UNVERIFIABLE | Not reached (search limit). | None | None. |
| 54 | 264, 265, 626 | Bank hurdle 10%; funding spread 50 bp | UNVERIFIABLE | Not reached (search limit). | None | None. |
| 55 | 266, 637 | CME temperature futures maintenance margin 5.38% of notional | UNVERIFIABLE | Not in snippets. | None | None. |
| 56 | 267, 638 | Weagley: 26% annualized premium in 2008-2009; about zero otherwise | SNIPPET-ONLY | Working paper (snippet): prices one month before maturity fall "2.2% during the crisis window", converted to an annualized risk premium of 26%; window is September 2008 to December 2009. Published version: contracts "typically priced near their actuarially fair value". The 2014 dissertation abstract cites 31%. | None | Keep; say "2015 draft". |
| 57 | 268, 642 | Page and Clemen: bias arbitraged only by traders with discount rates below 15% to 25% | UNVERIFIABLE | Snippet gives only the direction: excess returns "only when the trader has a relatively low discount rate". | None | None. |
| 58 | 269, 650 | Kalshi contracts at 10 cents or less lose over 60%; makers at 50 cents or more earn 2.6% | UNVERIFIABLE | Snippets give the pattern only: low-price contracts "win far less often than required to break even"; takers lose about 32% and makers about 10% on average. Neither figure nor the sample window was seen. | None | None. |
| 59 | 270, 622 | Cross-check loads 0.10 / 0.19 / 0.49 cents | CONFIRMED | 0.9 × rate / 12 gives 0.098, 0.188, 0.488. The model's 0.15 and 0.48 also reproduce from the formula. | Arithmetic | None. |
| **E** | | **Block trades and season-long listings** | | | | |
| 60 | 276, 664 | JFK trade: $12,000 for $3M; 3 million contracts at $0.004; announced 28 July 2026 for 21 October 2026 | CONFIRMED | Kalshi block-trade record: ticker `KXFLYCANCJFK-JFK-ALL-26OCT21-T50`, count 3,000,000, price 0.004, taker side yes, yes_value 12,000, timestamp 2026-07-27T20:14:32Z. Press release dated July 28, 2026 names Susquehanna as market maker (snippet). | BLOCKS | Add that the trade executed on 27 July. |
| 61 | 277, 668 | Seller locked $2,988,000 for 85 days | CORRECTED | 3,000,000 × 0.996 = 2,988,000 is right. 85 days runs from the announcement. From execution (27 July) to 21 October is 86 days. | BLOCKS; arithmetic | "86 days from execution". The annualized 1.7% is unchanged. |
| 62 | 278, 669 | Premium is 0.40% for the period, about 1.7% a year | CONFIRMED | 12,000 / 2,988,000 = 0.402%; × 365 / 85 = 1.72% (1.70% on 86 days). | Arithmetic | None. |
| 63 | 279, 671 | Formula gives about 1.0 cent per $1 (1.8 with no interest) | CONFIRMED | Doc's formula, p = 0.004, T = 85 / 365: 1.03 and 1.82 cents. | Arithmetic | None. |
| 64 | 280, 677 | Coaching hedge: $662,050 across five contracts for a $3M payout; counterparties posted $2,337,950; August 2026 | CONFIRMED | Five block trades on 2026-08-13, all taker-side yes, on LSU contracts: playoff 837,500 at 0.41; quarterfinal 367,500 at 0.29; semifinal 470,000 at 0.18; finalist 537,500 at 0.12; champion 787,500 at 0.08. Contracts sum to 3,000,000; yes_value sums to exactly 662,050. The buyer being an "insurer" is snippet-only (Insurance Business, 7 Sept 2026, "third-party insurance company", unnamed). The $3M is the maximum, paid only if LSU wins the title. | BLOCKS | Say "up to $3 million across five nested milestones". The article's headline is now "Insurer hedges LSU's $3 million coaching bonus through Kalshi at half the reinsurance market rate". |
| 65 | 281, 680 | Collateral per $1 of premium: 249 (JFK), 3.53 (coaching); premium 22.1% of limit | CONFIRMED | 2,988,000 / 12,000 = 249.0; 2,337,950 / 662,050 = 3.53; 662,050 / 3,000,000 = 22.07%. | Arithmetic | None. |
| 66 | 282, 686 | Rain-day class certified 2026-11-12 | CONFIRMED | Letter dated November 12, 2026: "CFTC Regulation 40.2(d) Class Certification"; contracts "initially be listed after close-of-business on November 12, 2026". | PRECIP | None. |
| 67 | 282, 687 | Opened 2026-11-26 | CONFIRMED | Kalshi's series data shows the first trade in `KXPRECIPDAYSWEEKDAYS` on 2026-11-26. This is a first-trade date; the API's open time was not seen. | SERIES | None. |
| 68 | 282, 283, 688 | Period 1 December 2026 to 1 June 2027; 33 cities; New York pays $0 at 17 days to $1 at 29 | UNVERIFIABLE | These come from the Kalshi API, which I could not reach. The certified terms allow such a listing but say iterations "will generally correspond to each calendar week and calendar month". | PRECIP (does not settle it) | None. |
| 69 | 284, 689 | New York book: no bids, 1 contract offered at 0.99 | UNVERIFIABLE | API blocked. Series-wide, 6 contracts had traded by 2026-11-28. | SERIES (does not settle it) | None. |
| 70 | 285, 690 | Lock-up 187 days | CONFIRMED | 2026-11-26 to 2027-06-01 is 187 days. | Arithmetic | None. |

## Facts the doc misses

These are in Kalshi's own posted filings and none appears in the doc or its working notes.

1. **Klear now has a rule for Treasury collateral.** Klear self-certified a non-cash collateral framework on 2026-10-20, effective 2026-11-04, with US Treasury bills, notes and bonds as the first admitted type (TSY; now in DCO16 Rules 1.1, 7.2.C, 7.6.A and 7.6.H).
   - Bills carry a 0.5% haircut, and "A coupon paid on a posted security is credited to the Member."
   - It applies "only against initial margin obligations". Fully collateralized positions are governed by Rule 7.5, which speaks of "sufficient funds", so on its face this does not reach today's rain contracts.
   - Klear "will not accept Treasury collateral before the supporting custody and procedural arrangements are in place".
   - It bears on lines 68-73, 382-390 and 509-510: if margin reaches event contracts, a member could post bills and keep the bill yield, so neither the 3.50% case nor the no-interest case would describe it.
2. **Monthly rain contracts now close early everywhere.** A filing dated 2026-11-10 amends the monthly rain contract (RAINM-AM): an "above" or "at least" market "expires early" once a Daily Climate Report shows the month-to-date total past the strike. Line 476 limits early close to the older ladders (Dallas, Denver, Chicago). That premise feeds the model's early-close row, which you are re-running.
3. **The rain-day class was amended on 2026-11-25** (PRECIP-AM), the day before the listings: revised weeknight and weekend-night definitions, arbitrary day combinations, and new last-trading times.
4. **Clearing members are paid a base rate.** The perpetuals filing says the 7% is "in lieu of any lesser interest payment that would otherwise be made by the Clearing House" to clearing members (PERPINT). That is mild public evidence on the doc's open question of whether non-retail members receive interest. It does not settle market-maker accounts.
5. **Two new rain series are trading in size.** `KXRFQRAIN` (385,005 contracts since 2026-11-19) and `KXRFQRAINHOURS` (339,525 since 2026-11-20) appear in SERIES. Outside this doc's scope, but relevant to the liquidity work.

## Where the prose disagrees with the doc's own Numbers table

1. **Lines 374-376 against line 140.** The prose says the rate "has sat 50 bp below the upper bound" since August 2025. The table's own 2026-09-18 capture shows 3.25% when the upper bound was already 4.00%.
2. **Lines 20, 86 and 520 against line 232.** "$1.29" is 1 / 0.773. The surplus and premium in the same row give $1.30 and a leverage of 77.2%.
3. **Lines 102-103 against line 248.** The key finding calls the 20% to 25% loading "customary". The table says the paper gives no citation for it and one researcher saw only a snippet.
4. **Lines 396-398 and 708 against the source.** The prose treats 3.25% as the help page's rate; per the search summary it is the rate in a worked example.

I found no other disagreement. The headline ranges, dollar figures, cents per contract, capital ratios and grid values in the Short answer, Key findings and sections 3 to 6 all match the table.

## (a) Corrections that change a key finding or headline number

1. **Margin status (row 20).** "No approval, extension or rejection found" is out of date. An extension to a 90-day review from 2026-11-04 is reported, which moves the earliest decision from 2026-11-09 to about 2026-12-21. The evidence is one newsletter seen as a snippet, so confirm on cftc.gov. The key finding's substance (filed, not approved) survives; its dates and wording should change.
2. **No headline number I could check was wrong.** The 3.50% rate, $1.29, 6.1% to 10.5%, 1.8% to 3.3%, and both block trades all held up, though most only at snippet level.
3. **Two missed facts bear on key findings** without overturning them: Treasury collateral (item 1 above) and early close on all monthly rain markets (item 2 above).

## (b) Corrections that do not

- Rule 6.1(b) quote is from v1.18; the current v1.32 wording differs (row 14).
- The chief executive's quote has a changed verb (row 21).
- JFK lock-up is 86 days from execution, not 85 (row 61).
- "End of Q3 2026" for the Lane Financial figures should be the note's date, 28 September 2026 (row 47).
- The May 2026 expected loss of 2.39% is unconfirmed; 2.38% is the nearest Plenum reading (row 48).
- $1.29 against $1.30 (row 30).
- Polymarket's 3.25% is a worked-example rate (row 12).
- The 7% perpetuals rate applies to a capped measure of positions, not all backing funds (row 11).
- "Institutional" is Kalshi's framing; the rule text says eligible contract participant (row 18).
- The coaching hedge's $3M is a maximum across nested contracts, and the article has a new headline (row 64).
- The rate rule holds with a lag (row 8).

## (c) Counts by verdict

| Verdict | Count | Rows |
|---|---|---|
| CONFIRMED | 21 | 11, 15, 16, 17, 18, 23, 26, 27, 28, 30, 36, 45, 59, 60, 62, 63, 64, 65, 66, 67, 70 |
| CONFIRMED-SECONDARY | 0 | |
| CORRECTED | 2 | 21, 61 |
| STALE | 2 | 14, 20 |
| SNIPPET-ONLY | 23 | 1, 2, 4, 5, 8, 9, 10, 12, 19, 29, 32, 33, 34, 35, 37, 38, 40, 41, 46, 47, 48, 50, 56 |
| UNVERIFIABLE | 22 | 3, 6, 7, 13, 22, 24, 25, 31, 39, 42, 43, 44, 49, 51, 52, 53, 54, 55, 57, 58, 68, 69 |
| Total | 70 | |

Of the 21 CONFIRMED rows, 8 are arithmetic only (30, 36, 45, 59, 62, 63, 65, 70) and 13 rest on a Kalshi document or dataset I opened.

## (d) What I did not get to

- **Not reached because the search limit ran out:** ForecastEx 3.38%; Solvency II 99.5%; 3-month Treasury 4.35%; Giné et al. payout ratios; the 20% to 25% loading paper; Artemis Q3 2025 report (7.16 / 7.63); trapped collateral and the 0.5% extension spread; Green, Kenyon and Dennis; the JPMorgan funding spread; AM Best's crop-insurance quote (line 534); GAO's "reinsurance arrangement" quote (line 542); Moody's quotes (lines 612-614).
- **Searched but the figure never surfaced:** NAIC yield 3.56% and exact surplus; Bodoff and Gan constants; Yardstick Re spread and expected loss; Weagley's 5.38% margin; Page and Clemen's 15% to 25%; the Kalshi study's 60% and 2.6%.
- **Blocked at the source:** everything resting on Wayback captures (rate history), the Kalshi help pages, the Kalshi API (33 cities, payout bounds, period, book), the Cboe letter, and the CFTC's own status page.
- **Not attempted:** section B, and any repo-doc row.

To finish the job, allow these hosts for WebFetch: `www.cftc.gov`, `help.kalshi.com`, `api.elections.kalshi.com`, `cdn.cboe.com`, `content.naic.org`, `www.artemis.bm`, `www.gao.gov`, `pages.stern.nyu.edu`, `www.reinsurancene.ws`, `www.karlwhelan.com`, `variancejournal.org`.
