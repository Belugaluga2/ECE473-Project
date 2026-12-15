# 39: Check of docs 35 to 37: the team's numbers hold, one comparison is withdrawn, and most outside facts could only be re-checked against search summaries

**Proposal cell:** none (check of the follow-up research before the final paper, team)  |  **Status:** done 2026-11-29, with the limits stated below  |  **Last updated:** 2026-11-29

**Short answer.** Docs [35](../research/35_cost_of_capital.md),
[36](../research/36_outdoor_business_weather_cover.md) and
[37](37_nyc_weather_activity.md) were drafts with no independent check. Four independent passes
on 2026-11-29 checked them. Three things came out.

1. **Every number the team computed matches the committed outputs.** Doc 35's model re-runs to
   within 1e-9. About 2,000 numbers in docs 36 and 37 were compared with the committed CSVs and
   none disagreed. For the five activity series in the committed panel, the effects and hedge
   scores were reproduced to every printed digit by code written from doc 37's Method text alone.
2. **One comparison in docs 36 and 37 was wrong in kind and is withdrawn, and three results now
   carry caveats.** The claim that a rain-amount contract "tracks 69% of the weather-driven part
   of diners, against 24% for the yes/no contract" used a score that favours the amount contract
   by construction. It returns 0.71 on simulated data with no weather effect at all.
3. **Outside facts are only partly checked.** The session's network blocked every source site
   except Kalshi's file bucket and market-data API. Kalshi's own filings, rulebooks and market
   data were opened and read. Everything else was compared with search-result summaries, which is
   a second look and not a confirmation. No headline number was contradicted. Several facts were
   out of date, and a few statements were worded more firmly than their sources support.

This is a weaker check than [doc 11](11_fact_check_summary.md), where the pages were opened. Docs
35 to 37 stay marked DRAFT for that reason. The numbers the final paper takes from them are the
team-computed ones and the facts read in Kalshi's own documents.

## What was checked, and how far

| Pass | Scope | Rows | Confirmed on a primary source or by arithmetic | Agrees with a search summary | Corrected or out of date | Could not be checked |
|---|---|---|---|---|---|---|
| Doc 35, outside facts (numbers table A, C, D, E) | Kalshi's rules, insurer capital, catastrophe bonds, block trades | 70 | 21 (13 on Kalshi documents or data, 8 arithmetic) | 23 | 4 | 22 |
| Doc 36, products, published studies, the two articles (A, B, H) | event rain insurance, WeatherBill, retail and restaurant studies, the JFK and coaching trades | 83 | 6 (arithmetic or a local file) | 58 | 7 | 11, and 1 not attempted |
| Doc 36, Kalshi's New York contracts, Central Park, law (E, F, G) | contract rules, order books, distances, New York and federal law | 64 | 18 (12 against the researcher's saved pulls, 6 arithmetic or geometry) | 29 | 10 | 7 |
| Doc 37, and doc 36 sections C and D | every team-computed number; an independent recomputation; a method review | about 2,000 numbers | all match the CSVs | n/a | 7 wording or label problems | OpenTable, card and Google series could not be recomputed (not in the committed panel) |
| Doc 35, section B (model outputs) | re-run of `scripts/run_cost_of_capital.py` and a re-read of each figure | all rows | all | n/a | 0 | 0 |

The four reports are in [`docs/research/factcheck_notes/`](../research/factcheck_notes/), one
table row per claim, with the page each search surfaced. The code for the doc 37 pass is in
[`scripts/experiments/nyc_factcheck/`](../../scripts/experiments/nyc_factcheck/).

After the passes finished, Kalshi's market-data API became reachable from this session. The
claims that had depended on it were then re-pulled directly (the season-long count contracts and
their books), and the pull found a contract class the three docs had missed
([doc 40](40_point_settled_rain_contracts.md)).

## Findings that change what can be quoted

**1. The "69% against 24%" comparison is withdrawn (docs 36 and 37).** Doc 37 scored each
contract against the out-of-sample prediction of a 16-term weather model. The hypothetical
rain-amount contract is 9 of those 16 terms, fitted on the same folds, so it shares the target's
estimation noise and the yes/no contract does not. The check reproduced the score exactly for
evening subway entries, then ran two placebos on the same weather: covers with a true effect of
-4.7% on any wet day and no extra effect of amount scored 0.84 for the amount contract and 0.39
for the yes/no contract; covers that were pure noise still scored 0.71 for the amount contract.
Doc 37 reported 0.694 for restaurant covers. The direct comparison is unaffected: hedge
effectiveness 0.071 [0.034, 0.121] for the amount contract against 0.063 [0.039, 0.094] for the
listed one, which is no detectable difference. Both docs now say so. The shares of 23.7% and
36.7%, and their comparison with the farm case's 0.61, are withdrawn with it.

**2. Three results in doc 37 need a caveat when quoted.**
- **Outdoor-only seating, -20.4% on summer 2020 rain days.** 29 rain days in one pandemic summer.
  A third fall in the first four weeks of reopening, where the baseline is one-sided and the
  series was rising. Two heavy-rain days were tropical storms. With small-sample critical values
  the interval widens to roughly [-32, -8], and the all-days figure of -13.3% is no longer
  distinguishable from zero. The sign and rough size stand. "Three to four times larger" does not.
- **Rain in service hours, -6.6% against +0.1% outside them.** 52% of the rain days with dry
  service hours had under 0.1 inch, against 20% of the others. Amount alone predicts about -3.6%
  against -5.1%. Timing still matters, but "no effect outside service hours" overstates it.
- **Hedge effectiveness of the daily rain contract, 0.063.** The test measures each day against a
  baseline that includes the next four weeks and nets a premium computed the same way. On the
  open series, using only the previous four weeks lowers the score by 30% to 40%. With a baseline
  of six or three weeks in place of four, the covers figure is 0.045 or 0.069.

**3. Doc 26's "12%" and doc 35's "1%" are different quantities.** This was the open conflict the
drafts flagged. [Doc 38](38_capital_cost_reconciliation.md) rebuilds both from one formula.

**4. Kalshi listed a point-settled rain contract class on 2026-11-20.** Docs 36 and 37 concluded
that the listed contracts were the wrong shape (any rain in a whole day, at Central Park) and that
a contract on rain during service hours was the open version. Kalshi's filing of 2026-11-19
defines exactly that for a single day, at any address. The three docs now carry an update.
[Doc 40](40_point_settled_rain_contracts.md) has the terms, a snapshot of trading, and a test of
what settling at the farm would be worth.

## Corrections applied

**Doc 35.**

| Was | Now | Basis |
|---|---|---|
| No CFTC action on the margin filing found as of 2026-11-28 | A 90-day review from 2026-11-04 is reported, ending about 2026-12-21; no approval; Klear's posted rulebook v1.6 lacks the margin text | one newsletter (search summary); Klear rulebook v1.6 (read) |
| Full-collateral rule quoted from rulebook v1.18 (2025); current version not retrieved | Quoted from Rule 6.1(b) of v1.32, posted 2026-11-20 | Kalshi's posted rulebook (read) |
| Chief executive: positions "tie up substantial capital for months or years" | "Fully collateralizing long-dated contracts ties up substantial capital for months or years" | Deadspin (search summary) |
| JFK trade announced 28 July; cash locked 85 days | Executed 27 July (86 days); announced 28 July | Kalshi's block-trade record (read) |
| Catastrophe bonds "end of Q3 2026" | Lane Financial note of 28 September 2026 | search summary |
| Polymarket pays 3.25% | Its docs page states 4.00%; 3.25% is the rate in a worked example on its help page | search summary |
| The rate "has sat" 50 bp below the Fed's upper bound | It has tracked it with a lag of days to weeks | the doc's own capture of 2026-09-18 |
| "Customary" loading of 20% to 25% of standard deviation | A loading one paper describes as the practitioner convention | the doc's own numbers table |
| Early close applies to the older ladders (Dallas, Denver, Chicago) | A filing of 2026-11-10 extends early expiry to every monthly rain market | Kalshi's posted amendment (read) |
| Not mentioned | Klear's Treasury-collateral framework, effective 2026-11-04, applies only against initial margin | Kalshi's posted filing (read) |
| Not mentioned | The perpetual-futures filing implies clearing members are paid a base interest rate | Kalshi's posted filing (read) |
| Coaching hedge: a $3 million payout | Up to $3 million across five nested milestones; five block trades on 2026-08-13 summing to $662,050 | Kalshi's block-trade record (read) |

**Doc 36.**

| Was | Now | Basis |
|---|---|---|
| About $500 to $1,000 of payout near the quote | 410 contracts rested within 5 cents of the ask and 507 within 7 cents; $500 to $1,000 could be bought at an average price 5 to 8 cents above the ask | the researcher's saved book (re-read) |
| A rain-amount contract tracks 69% of the weather-driven part against 24% | Withdrawn; HE 0.071 against 0.063, no detectable difference | finding 1 above |
| Outdoor-only seating multiplied the effect by three to four | Several times larger on thin evidence; do not quote a ratio | finding 2 above |
| The first count-contract listing misses April to October | It covers April and May | the doc's own table |
| Count markets opened 2026-11-26 | Opened 03:00 UTC on 2026-11-26, which is 10 PM Eastern on 2026-11-25 | Kalshi API (read) |
| Count books empty on 2026-11-28 | Also empty when re-pulled on 2026-11-29 | Kalshi API (read) |
| Neither article mentions New York | Neither discusses a New York restaurant or shop; the Schulman post's example is a conference hedging JFK cancellations | the project's own articles note |
| How the JFK contract settled was not found | It is reported to have resolved No | search summary |
| No product for a restaurant patio or shop was found | No US product; a German seller and a French broker market rain cover to restaurants | search summary; the project's products note |
| A firm packaging contracts "is, on the sources read, selling insurance" | It risks, on the researchers' reading of the statute, being treated as selling insurance; no opinion or case was found | wording outran the sources |
| The buyer "holds a derivative, not insurance" | The buyer holds what Kalshi certifies as a swap, which New York's regulator said in 2000 is not insurance | the 2000 opinion is informal and predates exchange contracts |
| "The federal line agrees"; a loss-linked product "has to come from a licensed insurer" | The safe harbor is unavailable; whether such a product is insurance or a swap would turn on its facts | the 2012 safe harbor is not exclusive |
| New York's dispute with Kalshi, to April 2026 | Adds the Attorney General's suit (2026-07-31), the Second Circuit's refusal of an injunction pending appeal (2026-11-03), the denied restraining order (2026-11-23), a hearing expected in January 2027, and the Fourth Circuit's ruling for Maryland (2026-11-17) | search summaries, several outlets |
| New York's parametric perils are "catastrophe-type events" | Mostly so, but the list includes snow | the project's own note |
| Temperature spreads over 44 days | Over the 30 settled events sampled | the researcher's saved output |
| "Weather ceiling" | "Reference level", as doc 37 already said | consistency with doc 37 |

**Doc 37.** Seven wording or label problems, none changing a number: snow is not the largest
term in three series; snow is the only same-day term visible in card spending (two lagged rain
terms are also distinguishable from zero); the listed contract misses 1 of 1,130 days with rain in
business hours, not none; the day count in block B6 was mislabelled; "restaurant proxies" in the
title means the three series at -4.2% to -4.7%. The method review and the list of what is safe to
quote are in doc 37, "Independent check".

## What remains unchecked

- **Doc 35.** The interest-rate history from archived captures; NAIC's exact surplus and yield;
  the catastrophe-bond figures for 2023 and 2024; Bodoff and Gan's constants; Weagley's margin
  figure; Page and Clemen's discount rates; the Kalshi returns study; ForecastEx's coupon; the
  Solvency II standard. The CFTC's own status page for the margin filing was not opened.
- **Doc 36.** The Schulman post in any form (not indexed by search); the WeatherBill white
  paper's priced examples, which carry the top of the 2% to 12% range and the only loading
  figure; policy wordings; every statute, opinion and docket in section G; the ACIS station-pair
  figures in section F.
- **Doc 37.** The OpenTable, card-spending and Google-mobility effects could be compared with the
  CSVs but not recomputed, because those series are not in the committed panel and the raw
  downloads are not in the repository.
- **To finish the job:** open the source pages from a machine with ordinary web access, starting
  with help.kalshi.com, cftc.gov, content.naic.org, artemis.bm, gao.gov, nysenate.gov and the two
  articles. A request to allow those hosts in this session's environment was not accepted.

## Numbers table

| Quantity | Value | Source | Status |
|---|---|---|---|
| Rows checked and verdict counts, doc 35 | 70 rows: 21 confirmed, 2 corrected, 2 out of date, 23 search summary only, 22 unverifiable | [factcheck_35_sources.md](../research/factcheck_notes/factcheck_35_sources.md), section (c) | counted in the report |
| Same, doc 36 sections A, B, H | 83 rows: 6 confirmed by arithmetic or a local file, 7 corrected, 58 search summary only, 11 unverifiable, 1 not attempted | [factcheck_36_products_studies_articles.md](../research/factcheck_notes/factcheck_36_products_studies_articles.md), section (c) | counted in the report |
| Same, doc 36 sections E, F, G | 64 rows: 12 confirmed against saved pulls, 6 by calculation, 6 corrected, 4 out of date, 29 search summary only, 7 unverifiable | [factcheck_36_kalshi_law.md](../research/factcheck_notes/factcheck_36_kalshi_law.md), section (c) | counted in the report |
| Numbers compared for docs 37 and 36 (C, D) | about 2,000; 418 table cells and 184 value-and-interval triples by script; 0 mismatches | [factcheck_37_numbers_method.md](../research/factcheck_notes/factcheck_37_numbers_method.md), part 1 | counted in the report |
| Placebo scores for the "weather-driven part" metric | 0.84 (amount) and 0.39 (yes/no) with a true any-rain effect; 0.71 for the amount contract on pure noise; 400 draws | `scripts/experiments/nyc_factcheck/weatherpart.py`, `output_weatherpart.txt`; re-run on 2026-11-29 | computed, re-run |
| HE on open series with a past-only baseline | evening subway 0.051 to 0.035; ferry 0.188 to 0.110 | `scripts/experiments/nyc_factcheck/extra.py`, `output_extra.txt` | computed, re-run |
| Daily rain contract HE on covers by baseline window | 0.045 (six weeks), 0.063 (four), 0.069 (three) | `nyc_robustness.csv`, `he_total_rain_contract`, OpenTable all channels | computed by the team's script |
| Doc 35 model re-run | all four `cost_of_capital_*.csv` regenerate with a largest relative difference under 1e-9 | re-run on 2026-11-29 | computed |
| Searches available to the four passes | a shared limit of 200, reached before the passes finished | the reports' opening notes | stated in the reports |
