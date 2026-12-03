# Final report: draft and sources

**Status:** complete draft, 2026-11-29, updated 2026-12-02 for Kalshi Cover (doc 41), for the team to edit before the 2026-12-15 deadline.
Research track. The course limit is four pages of text, excluding figures and references; the
text runs to about 3.4 pages, followed by the references and three figures (six pages in all).

- [`final_paper.tex`](final_paper.tex) and [`final_paper.pdf`](final_paper.pdf)
- Figures in [`figures/`](figures/), copied from `docs/milestone2/figures/m2_error_waterfall.png`,
  `docs/figures/mrms_basis.png` and `docs/figures/nyc_rain_effect_by_series.png`. Regenerate the
  second with `scripts/run_mrms_basis.py` and copy it again if doc 40 changes.

Build:

```bash
cd docs/final && pdflatex final_paper.tex && pdflatex final_paper.tex
```

It needs `texlive-latex-base`, `texlive-latex-recommended`, `texlive-latex-extra`,
`texlive-fonts-recommended` and `lmodern`, or Overleaf.

## What the team should decide before submitting

1. **Names.** The byline reads "Maya, Evan, and Jack", as in the Milestone II update. Add surnames
   if the course wants them.
2. **How much weight Section 7 carries.** The point-settlement test is six years at eight sites
   and was added on 2026-11-29. An independent recomputation reproduced it and showed that the
   gain narrows from +0.23 to +0.15 when the airport hedge gets a fitted ratio, and nearly
   vanishes in summer for a single farm point; the paper states both. No teammate has read it
   yet. The text calls it a first test. Since 2026-12-02 (doc 41) the paper also says Kalshi's
   system accepts windows of at most one day, so the month-long contract Section 7 tests cannot
   be bought yet; Section 1 item 5, Section 2 (trade data, test count), Section 7, the Section 8
   lists (including a "Day prices" limit), the conclusion and the Figure 2 caption were edited for
   that, with two new references. The PDF was rebuilt with
   tectonic; rebuild with pdflatex before submitting if fonts or sizes look different.
3. **Section 6.** New York is kept as a short contrast case with one figure. Docs 36 and 37 stay
   DRAFT because their outside sources could not be opened (doc 39). The paper uses only the
   team-computed figures from that work.
4. **Supplementary pages.** The Paper Evidence Guide notes that the rubric does not say whether
   tables count as text. Table 1 is inside the four pages, so the question does not arise here.

## Source of every number in the paper

"Doc" is the numbered document under `docs/analysis/` or `docs/research/`; each has its own
numbers table with the file and column. Status is that document's status.

| Section | Statement in the paper | Value | Source | Status of the source |
|---|---|---|---|---|
| 1 | PRF acres, 2025 | 298 million | doc 02 | fact-checked 2026-11-01 (doc 11) |
| 1 | Subsidy share of PRF premium | 51% to 59% | doc 02 | fact-checked (doc 11) |
| 1 | PRF grid cell size | 0.25 degree, about 17 miles | doc 01; 0.25 x 69 miles | fact-checked (doc 11); arithmetic |
| 1, 3 | Cost per $1 of expected payout: Kalshi; PRF after subsidy; PRF before subsidy | 1.09; 0.61; 1.28 | doc 09 | computed |
| 1, 3 | Best portfolio for the farms' own PRF intervals, HE leaving one year out | 0.37 | doc 15 | computed |
| 1, 4 | Companion HE on the 2001-2025 holdout; leaving one year out; same for PRF intervals | 0.61; 0.66; 0.23 and 0.38 | doc 21 | computed |
| 1, 4 | Companion HE with unlimited depth and at the saved depth; depth that restores it | 0.67; 0.18; 5 to 10 times | doc 22 | computed |
| 1, 5 | Seller's lock-up load, monthly roll, 8% to 15% required return; with no interest | 0.6% to 1.6%; 1.1% to 2.1% | doc 35, numbers table B; `cost_of_capital_project.csv` | computed; model re-run 2026-11-29 |
| 1, 5, 8 | Same, whole year sold at PRF's sign-up | 3.9% to 9.3% | doc 35 | computed |
| 1, 7 | HE settled on the airport gauge and on MRMS at the farm, nothing fitted | 0.47 [0.38, 0.57]; 0.71 [0.65, 0.76] | doc 40, Table B; `mrms_basis_scores.csv`, `he_unit` | computed 2026-11-29; independently recomputed |
| 1, 7, Table 1 | Same with a hedge ratio fitted per site, leave one year out | 0.58; 0.73 | doc 40, Table B; `he_site_loyo` | computed; matches the independent recomputation |
| 7 | Sites where MRMS beats the airport; gain with one site or year left out | 8 of 8; +0.20 to +0.27 and +0.18 to +0.27 | doc 40, Tables D and E | computed |
| 1, 7, 8, Fig. 2 | Longest window Kalshi's market-creation API accepts | one local day (`max_window_hours` 24; 25 hours on the night clocks fall back) | doc 41; `weather_point_markets/availability`; `kalshi_cover_availability.csv` | Kalshi API, read 2026-12-02 |
| 1, 7 | Point-settled contracts sold to the public as "Cover"; first reported | 30 November 2026 | doc 41; The Event Horizon (Gouker) | read 2026-12-02 |
| Table 1 | Two-month contracts: HE for PRF intervals | 0.34 to 0.48 | doc 17 | computed |
| Table 1 | New York daily rain contract against diners | 0.063, shown as 0.06 | doc 37; `nyc_hedge_daily.csv` | computed; checked against the CSV (doc 39) |
| 2 | Farms and sites; station distances | 11 farms, 7 PRF sites and Chicago; 29 to 55 miles at the PRF sites | doc 04; overview "Study sites" | fact-checked (doc 11) |
| 2 | Settled Kalshi outcomes reproduced from station data | 922 | doc 06c | computed |
| 2 | In-sample HE overstates out-of-sample HE | about 40% | doc 15 | computed |
| 2 | Order-book snapshots | 2026-10-29, 2026-11-02, 2026-11-29 | doc 12 | computed |
| 2 | Automated tests | 461 | `python -m pytest`, 2026-12-02 | run |
| 2 | Trades in the point-settled markets | every settled traded market to 2 December | doc 41; `kalshi_rfq_pricing_markets.csv` | Kalshi API, pulled 2026-12-02 |
| 3 | Fees as a share of premium | 1.6% to 4.2%, shown as 2% to 4% | doc 09 | computed |
| 3 | Waterfall: geography; settlement source; monthly contracts; strikes; depth; end point | -0.35; -0.13; -0.19; about 0; -0.16; 0.17 | doc 16; Figure 1 | computed |
| 3 | PRF grids within 50 miles of a Kalshi rain station | 7.4% | doc 07 | computed |
| 3 | Two-month windows that copy well | 3 of 36 | doc 17 | computed |
| 3 | Chicago corn, July and August rain hedge | no variance removed (HE about -0.06) | doc 14 | computed |
| 4 | Unselected months: median HE; December | 0.52; 0.68 | doc 20 | computed |
| 4 | Farms where the Companion is recommended | 9 of 11 | doc 21 | computed |
| 4 | Drought cover at five new cities before and after rewards ended | $89,391 to $5,776 (-94%), 21.6 hours after | doc 12 | computed |
| 4 | Median drought cover per city, December ladder, 2026-11-29 | $3,746 | doc 12, third snapshot; `kalshi_post_rewards_second_snapshot.csv` | computed 2026-11-29 |
| 5 | Whole-inch and half-inch strikes: share of variance spanned, linear / quadratic / exponential | 89 / 80 / 63%; 97 / 94 / 86% | doc 23 | computed |
| 5 | Convex shapes beating linear at equal premium | 0 of 36 windows | doc 24 | computed |
| 5 | Share of the optimal contract's modeled value: exponential / quadratic / linear | 93% / 90% / 67% (risk aversion 2, 20% load) | doc 24 | computed; modeled preferences |
| 5 | Fixed-budget tests at three farms | no improvement in worst-year protection from reallocating 20%; a modest gain at one farm from spending 20% more | docs 30, 32, 34 | exploratory; years already inspected |
| 5 | Kalshi's interest rate | 3.5% | doc 35 | search summary (doc 39); the rate page was read by the original researcher |
| 5 | Companion book: cover; fair premium; seller cash | $134,251; $51,006; $83,245 | doc 35; `cost_of_capital_companion_legs.csv` | computed |
| 5 | Taker fee and half-spread on the Companion hedges | 3.9%; 5.9% | doc 35 | computed |
| 5, 8 | A maker's season capital cost; share that is loss reserve | 12% of premium at a 12% required return; 60% | docs 26 and 38; `capital_reconciliation_profile.csv` | computed; reconciled 2026-11-29 |
| 5 | Out-of-sample payout of south-central winter books priced on 1951-1995 | 1.18 to 1.22 per $1 of expected payout | doc 26 | computed |
| 5 | Fronted insurer's added cost | about 33% of premium | doc 26 | modeled from secondary cost inputs |
| 6 | Central Park to the dining districts | 2 to 8 miles | doc 36; re-derived in the 2026-11-29 check | computed |
| 6 | Seated diners on a rain day; days | -4.7% [-6.1, -3.3]; 239 of 722 | doc 37; `nyc_effects.csv` | computed; matches the CSV (doc 39) |
| 6 | Seated diners at 0.5 inch or more | -8.7% | doc 37 | computed; matches the CSV |
| 6 | Card spending on food | -1.0% [-3.1, +1.0], no detectable change | doc 37 | computed; matches the CSV |
| 6 | Daily rain contract HE; daily temperature contract | 0.063 [0.039, 0.094]; -0.015 [-0.036, 0.006] | doc 37; `nyc_hedge_daily.csv` | computed; idealised test (doc 39, finding 2) |
| 6 | Payout days with no rain 11:00 to 22:00 | 35% | doc 37; `nyc_rain_timing.csv` | computed; reproduced independently (doc 39) |
| 7 | Certification date and terms of the point-settled class | 2026-11-19; MRMS; any point; whole-hour windows with no stated maximum in the terms | doc 40; Kalshi's posted filing | read 2026-11-29 |
| 7 | Rain-total markets, points, traded markets, contracts by 2 December | 234,464; 72,286; 4,849; 442,874 | doc 41; `kalshi_rfq_rain_summary.csv`, snapshot 20261202T192231Z | Kalshi API, 2026-12-02 |
| 7 | Share of contracts on "any rain" | 84% | doc 41; same file, `share_contracts_strike_zero` | computed |
| 8 | Requesters who bought rain cover: received per dollar paid | $1.13 (load -0.12 [-0.20, -0.04]); 14 settlement days, about 5 effective; 98.5% of contracts first traded before 30 November | doc 41; `kalshi_rfq_pricing_summary.csv`, section `requesters` | computed; requester = taker side is an inference |
| 7 | Sample for the MRMS test | 8 sites, 568 site-months, 2020-11 to 2026-09 | doc 40 | computed |
| 7 | June to September; November to February; two-month windows (nothing fitted) | 0.21 to 0.58; 0.59 to 0.74; 0.48 to 0.68 | doc 40, Table B | computed |
| 7 | June to September with fitted ratios; MRMS averaged over the PRF cell | 0.56 to 0.60; 0.70 | doc 40, Table B, `he_site_loyo` | computed |
| 7 | MRMS against the PRF grid at Denver and Albuquerque | 35% wetter; up to 36% wetter | doc 40, Table A | computed |
| 8 | Gain from settling at the farm | +0.15 (ratio per site) to +0.23 [+0.13, +0.34] (nothing fitted) | doc 40, Table C | computed |
| 8 | PRF against modeled forage loss at replacement-hay value | about 58% | doc 13 | computed; modeled loss |

## What the paper leaves out, on purpose

- The interest-rate history, the margin filing and the insurer comparisons of doc 35: most of
  their outside sources could not be opened (doc 39).
- Doc 36's survey of existing rain insurance and New York law: same reason, and it is outside
  the farm question.
- The comparison of a rain-amount contract with the yes/no contract in New York: withdrawn
  (doc 39, finding 1).
- Doc 25's ranking of expansion strategies and doc 31's Zambia pilot: outside the four pages.
