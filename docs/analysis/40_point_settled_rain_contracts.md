# 40: Kalshi now lists rain contracts that settle at any point, and settling at the farm lifts fit by 0.15 to 0.23

**Proposal cell:** none (follow-up for the final paper, team)  |  **Status:** first look, 2026-11-29. Contract terms read in Kalshi's own filing; market data pulled from Kalshi's API on 2026-11-29; the rainfall test runs from committed data (`scripts/run_mrms_basis.py`) and was recomputed independently on 2026-11-29 ("Independent check" below).  |  **Last updated:** 2026-12-02 (window-cap correction from [doc 41](41_kalshi_cover.md))

**Short answer.** The project's largest measured loss of hedge fit was distance: Kalshi's monthly
rain contracts settle on an airport gauge 26 to 55 miles from the farm
([docs 07](07_geographic_basis_risk.md) and [16](16_error_budget.md)). On 2026-11-19 Kalshi
certified a class of custom rain contracts that settle on NOAA's radar-and-gauge rainfall product
(MRMS) for the grid cell, about 1 km across, that contains any point in the contiguous United
States, over any window of whole hours. In the ten days to 2026-11-29 it listed 148,746 such
markets at 44,196 points, and 2,755 of them traded 385,496 contracts. Every window listed so far
is 25 hours or shorter, so today the class serves a rain day or an evening and not a month of
drought. The terms set no maximum window, but Kalshi's market-creation API accepts at most one
local day (24 hours, 25 on the night clocks fall back; read 2026-12-02, [doc 41](41_kalshi_cover.md)),
so a month-long window cannot be requested today. To see what a month-long version would be worth, this
doc settles a PRF-style payout on MRMS at each study farm for November 2020 to September 2026 and
compares it with the same payout settled on the airport gauge. With nothing fitted, hedge
effectiveness against the farm's PRF-grid payout rises from 0.47 to 0.71 (0.75 if MRMS is averaged
over the farm's PRF cell). Part of that gap is the airport payout being the wrong size at some
sites: when each source gets a hedge ratio fitted on other years, the scores are 0.58 and 0.73, a
gain of 0.15. The gain holds at all eight sites and with any one site or year left out. In June
to September it depends on the treatment: 0.21 to 0.58 with nothing fitted, but only 0.56 to 0.60
with fitted ratios, because a single one-kilometre cell is itself a noisy stand-in for a 17-mile
grid cell in storm season. This is six years of data at eight sites. It compares settlement sources and says nothing
about price, depth or whether anyone would quote a month-long window.

**Update, 2026-12-02 ([doc 41](41_kalshi_cover.md)).** Kalshi has put a consumer page, "Cover"
(kalshi.com/weather), on these contracts, first reported on 2026-11-30. The live availability
endpoint caps a window at one local day, so the month-long contract this doc tests cannot be
requested; the rulebook still sets no maximum, so the cap can change without a new filing. Doc 41
also measures the first 14 days of prices, names Sensible Weather as the listed settlement source,
records that MRMS hours still missing 24 hours after the window are filled from NOAA's HRRR model,
and finds no liquidity incentive posted on these series.

**Terms.**
- **MRMS.** NOAA's Multi-Radar/Multi-Sensor system. The contracts use its Multi-Sensor QPE Pass 2
  one-hour accumulation: radar rainfall corrected with gauges, on a 0.01-degree grid.
- **Request for quote (RFQ).** The buyer names the point, the window and the strike, and a market
  maker answers with a price. There is no resting order book to read.
- **HE, hedge effectiveness.** 1 - Var(target payout - hedge payout) / Var(target payout). The
  target here is PRF's payout factor at 90% coverage on the farm's own PRF grid cell.
- **Hedge ratio of one.** The hedge payout is used as is. No ratio is fitted, so nothing can
  overfit.

## Key findings

- **Kalshi's new class settles where the buyer is.** The class "Will precipitation at <location>
  be <above/below/at least/at most/between> <value> inches in <time period>?" (rulebook
  USPRECIPTOTAL2, certified 2026-11-19, listed after the close on 2026-11-20; the tracker's first
  rain-total market opened 2026-11-19 at 18:51 UTC, doc 41) sums MRMS hourly
  values for the cell containing a point given to three decimals of latitude and longitude. A
  sister class counts hours with rain (USPRECIPHOURS2). The contract named in the filing is at
  40.779°N, 73.969°W, which is Central Park, from 8:00 a.m. to 8:00 p.m. Eastern.
- **The window can be any whole number of hours, and none listed is longer than 25.** The terms
  require a window that "is no shorter than one hour" and state no maximum; the creation API caps a window at one local day (doc 41). Of 148,746 rain-total
  markets, every one has a window of 25 hours or less, and the median is 24.
- **Trading is real but small, and mostly on "any rain".** 2,755 rain-total markets traded 385,496
  contracts, and 1,921 rain-hours markets traded 344,645. The median traded market is 50
  contracts ($50 of payout) and the largest is 3,911. 86% of rain-total contracts are on the
  strike "above 0.00 inches". 84% of them were in markets opened on 21 to 23 November.
- **Near the project's farms and near Central Park there is almost nothing yet.** 263 markets sit
  within 25 miles of a study farm (96 contracts traded) and 1,024 within 25 miles of Central Park
  (720 contracts).
- **MRMS agrees with the airport gauge where both measure the same place.** In the gauge's own
  cell the monthly correlation is 0.96 to 0.99 at all eight stations. MRMS totals run from 0.88
  to 1.28 times the gauge.
- **Settled at the farm, MRMS tracks the farm's PRF payout much better than the airport does.**
  Pooled over eight sites and 568 site-months, HE at a hedge ratio of one is 0.47 [0.38, 0.57]
  for the airport gauge, 0.71 [0.65, 0.76] for MRMS at the farm point and 0.75 [0.71, 0.80] for
  MRMS averaged over the farm's PRF cell (90% intervals). The gain is +0.23 [+0.13, +0.34] for
  the point and +0.28 [+0.18, +0.38] for the cell.
- **A fitted hedge ratio narrows the gain to about +0.15, and it stays positive.** The airport's
  payout is the wrong size at several sites, so fitting a ratio helps it more than it helps MRMS.
  With one ratio fitted on the other years the scores are 0.57 and 0.74 (+0.16); with a ratio for
  each site, 0.58 and 0.73 (+0.15). MRMS with nothing fitted still beats the airport's best
  out-of-sample treatment by 0.12.
- **The summer gain depends on the treatment.** In June to September the airport gauge scores
  0.21 [-0.12, 0.41] and MRMS at the farm 0.58 [0.42, 0.69] with nothing fitted, a gain of +0.38
  [+0.21, +0.59]. With a ratio fitted for each site the airport reaches 0.56 and the farm point
  0.60, a gain of +0.05. Averaging MRMS over the PRF cell keeps a gain of +0.15 (0.70). A single
  one-kilometre cell is a noisy stand-in for a 17-mile grid cell when rain comes in storms.
- **In the Companion's months the gain is steady.** In November to February it is +0.15
  [+0.06, +0.24] with nothing fitted and +0.21 with a ratio for each site.
- **No one site or year carries it.** MRMS at the farm beats the airport at all eight sites.
  Leaving out any one site the gain is +0.20 to +0.27, and leaving out any one year +0.18 to
  +0.27. In the nine months of 2026 alone there is no gain (0.69 against 0.68).
- **Two-month windows give the same picture.** For PRF's two-month intervals HE is 0.48 for the
  airport, 0.68 for MRMS at the farm and 0.74 for the cell mean with nothing fitted, and 0.59,
  0.70 and 0.75 with a ratio for each site. For November-to-February two-month windows the gain
  is not distinguishable from zero (+0.09 [-0.03, +0.22]).
- **Strikes would need calibrating by site.** At six farms MRMS reads 0% to 8% wetter than the PRF
  grid over the six years. At Denver it reads 35% to 37% wetter and at Albuquerque 19% to 36%.
  A strike copied from the PRF grid's normal would pay too rarely there, and MRMS Pass 2 has only
  six years of history from which to set its own normals.
- **Kalshi's season-long count contracts still had no market on 2026-11-29.** The New York
  weekday contract (17 to 29 rainy days, 1 December to 1 June) showed no bid, one contract
  offered at $0.99 and no trades. Across the 33 cities, 5 weekday markets had traded 6 contracts.

## Results

<!-- BEGIN AUTO: mrms basis (scripts/run_mrms_basis.py) -->
**Table A. MRMS against the gauge in the gauge's own cell.** 2020-11 to 2026-09. A check that MRMS measures rain where a gauge can confirm it. "Wet gauge days MRMS calls dry" counts days with at least 0.01 inch at the gauge and under 0.01 inch in MRMS. The last two columns are at the farm: total MRMS rain over total PRF-grid rain, which shows how far strikes set from the PRF grid's normals would be off.

| Site | Months | Monthly correlation | MRMS total / gauge total | Days | Daily correlation | Wet gauge days MRMS calls dry | At the farm: MRMS cell mean / PRF grid | At the farm: MRMS point / PRF grid |
|---|---|---|---|---|---|---|---|---|
| DFW | 71 | 0.99 | 1.03 | 2,173 | 0.99 | 7% | 1.06 | 1.05 |
| SAT | 71 | 0.99 | 1.11 | 2,174 | 0.99 | 11% | 1.05 | 1.02 |
| OKC | 71 | 0.99 | 1.06 | 2,175 | 0.98 | 9% | 1.08 | 0.98 |
| SGF | 71 | 0.96 | 0.88 | 2,174 | 0.96 | 12% | 1.07 | 1.06 |
| DEN | 71 | 0.98 | 1.08 | 2,175 | 0.96 | 10% | 1.35 | 1.37 |
| ABQ | 71 | 0.96 | 1.28 | 2,175 | 0.91 | 6% | 1.19 | 1.36 |
| TPA | 71 | 0.99 | 1.02 | 2,175 | 0.98 | 9% | 1.11 | 1.08 |
| ORD | 71 | 0.98 | 1.02 | 2,175 | 0.98 | 9% | 1.01 | 1.00 |

**Table B. Tracking the farm's PRF-grid rain, all eight sites pooled.** Index = rain as a share of normal. Payout = PRF's factor at 90% coverage. HE at a hedge ratio of one fits nothing; the next column fits one ratio for all sites on the other years; the one after fits a ratio for each site on that site's other years. Brackets are 90% intervals from resampling whole years.

| Window | Season | Source | n | Correlation of the index | Gap (index points, RMS) | HE, ratio of one | HE, one fitted ratio, leave one year out | HE, a fitted ratio per site, leave one year out | Target pays, hedge pays nothing | Hedge pays, target does not |
|---|---|---|---|---|---|---|---|---|---|---|
| one month | all months | Airport gauge (today's contract) | 568 | 0.77 [0.74, 0.81] | 50 | 0.47 [0.38, 0.57] | 0.57 | 0.58 | 16% | 19% |
| one month | all months | MRMS at the farm point | 568 | 0.81 [0.77, 0.87] | 55 | 0.71 [0.65, 0.76] | 0.74 | 0.73 | 17% | 11% |
| one month | all months | MRMS averaged over the farm's PRF cell | 568 | 0.90 [0.88, 0.92] | 35 | 0.75 [0.71, 0.80] | 0.77 | 0.78 | 17% | 7% |
| one month | Nov-Feb | Airport gauge (today's contract) | 192 | 0.84 [0.79, 0.87] | 43 | 0.59 [0.52, 0.64] | 0.62 | 0.56 | 10% | 16% |
| one month | Nov-Feb | MRMS at the farm point | 192 | 0.89 [0.87, 0.90] | 36 | 0.74 [0.67, 0.79] | 0.76 | 0.78 | 12% | 14% |
| one month | Nov-Feb | MRMS averaged over the farm's PRF cell | 192 | 0.90 [0.87, 0.91] | 35 | 0.75 [0.69, 0.79] | 0.77 | 0.79 | 9% | 11% |
| one month | Mar-May | Airport gauge (today's contract) | 144 | 0.74 [0.68, 0.81] | 50 | 0.56 [0.32, 0.75] | 0.61 | 0.53 | 26% | 23% |
| one month | Mar-May | MRMS at the farm point | 144 | 0.84 [0.76, 0.92] | 40 | 0.78 [0.74, 0.82] | 0.79 | 0.79 | 19% | 12% |
| one month | Mar-May | MRMS averaged over the farm's PRF cell | 144 | 0.90 [0.85, 0.94] | 32 | 0.80 [0.74, 0.86] | 0.81 | 0.78 | 19% | 3% |
| one month | Jun-Sep | Airport gauge (today's contract) | 192 | 0.75 [0.67, 0.83] | 52 | 0.21 [-0.12, 0.41] | 0.46 | 0.56 | 17% | 19% |
| one month | Jun-Sep | MRMS at the farm point | 192 | 0.78 [0.71, 0.87] | 79 | 0.58 [0.42, 0.69] | 0.64 | 0.60 | 23% | 7% |
| one month | Jun-Sep | MRMS averaged over the farm's PRF cell | 192 | 0.90 [0.87, 0.93] | 40 | 0.72 [0.58, 0.81] | 0.72 | 0.70 | 25% | 4% |
| two months | all months | Airport gauge (today's contract) | 512 | 0.76 [0.72, 0.81] | 35 | 0.48 [0.39, 0.56] | 0.58 | 0.59 | 15% | 16% |
| two months | all months | MRMS at the farm point | 512 | 0.80 [0.75, 0.86] | 38 | 0.68 [0.65, 0.73] | 0.72 | 0.70 | 23% | 9% |
| two months | all months | MRMS averaged over the farm's PRF cell | 512 | 0.89 [0.86, 0.90] | 27 | 0.74 [0.72, 0.77] | 0.76 | 0.75 | 22% | 7% |
| two months | Nov-Feb | Airport gauge (today's contract) | 144 | 0.87 [0.83, 0.89] | 27 | 0.63 [0.53, 0.69] | 0.65 | 0.61 | 9% | 9% |
| two months | Nov-Feb | MRMS at the farm point | 144 | 0.88 [0.86, 0.89] | 25 | 0.72 [0.64, 0.78] | 0.74 | 0.75 | 14% | 5% |
| two months | Nov-Feb | MRMS averaged over the farm's PRF cell | 144 | 0.89 [0.87, 0.91] | 25 | 0.73 [0.64, 0.80] | 0.75 | 0.77 | 14% | 6% |
| two months | Mar-May | Airport gauge (today's contract) | 144 | 0.78 [0.72, 0.83] | 34 | 0.52 [0.25, 0.70] | 0.57 | 0.30 | 25% | 19% |
| two months | Mar-May | MRMS at the farm point | 144 | 0.77 [0.68, 0.89] | 50 | 0.72 [0.63, 0.79] | 0.73 | 0.64 | 28% | 9% |
| two months | Mar-May | MRMS averaged over the farm's PRF cell | 144 | 0.90 [0.84, 0.94] | 28 | 0.78 [0.75, 0.81] | 0.78 | 0.78 | 27% | 4% |
| two months | Jun-Sep | Airport gauge (today's contract) | 184 | 0.69 [0.58, 0.80] | 37 | 0.25 [-0.01, 0.44] | 0.50 | 0.53 | 13% | 19% |
| two months | Jun-Sep | MRMS at the farm point | 184 | 0.78 [0.72, 0.83] | 38 | 0.59 [0.42, 0.71] | 0.64 | 0.57 | 28% | 13% |
| two months | Jun-Sep | MRMS averaged over the farm's PRF cell | 184 | 0.86 [0.82, 0.89] | 28 | 0.72 [0.61, 0.80] | 0.72 | 0.62 | 28% | 11% |

**Table C. Gain from settling at the farm, under three treatments of the hedge ratio.** MRMS minus the airport gauge. At a ratio of one, with a 90% interval from resampling whole years; then with one fitted ratio, and with a fitted ratio per site, both leave one year out and applied to both sources. The airport's payout is mis-scaled at several sites, so fitting helps it more than it helps MRMS.

| Window | Season | Farm point, ratio of one | PRF cell, ratio of one | Farm point, one fitted ratio | PRF cell, one fitted ratio | Farm point, ratio per site | PRF cell, ratio per site |
|---|---|---|---|---|---|---|---|
| one month | all months | +0.23 [+0.13, +0.34] | +0.28 [+0.18, +0.38] | +0.16 | +0.20 | +0.15 | +0.19 |
| one month | Nov-Feb | +0.15 [+0.06, +0.24] | +0.16 [+0.06, +0.26] | +0.14 | +0.15 | +0.21 | +0.22 |
| one month | Mar-May | +0.22 [+0.05, +0.46] | +0.24 [+0.07, +0.49] | +0.18 | +0.20 | +0.26 | +0.25 |
| one month | Jun-Sep | +0.38 [+0.21, +0.59] | +0.51 [+0.34, +0.72] | +0.18 | +0.27 | +0.05 | +0.15 |
| two months | all months | +0.21 [+0.10, +0.33] | +0.27 [+0.17, +0.37] | +0.13 | +0.17 | +0.12 | +0.17 |
| two months | Nov-Feb | +0.09 [-0.03, +0.22] | +0.10 [-0.03, +0.23] | +0.09 | +0.10 | +0.13 | +0.15 |
| two months | Mar-May | +0.20 [+0.05, +0.41] | +0.26 [+0.10, +0.51] | +0.16 | +0.21 | +0.34 | +0.48 |
| two months | Jun-Sep | +0.34 [+0.21, +0.52] | +0.47 [+0.34, +0.64] | +0.14 | +0.22 | +0.04 | +0.09 |

**Table D. By site, all months.** HE at a ratio of one.

| Site | Window | n | Airport gauge | MRMS at the farm point | MRMS over the PRF cell | Correlation: airport | Correlation: MRMS at farm | Correlation: MRMS cell |
|---|---|---|---|---|---|---|---|---|
| DFW | one month | 71 | 0.41 | 0.70 | 0.76 | 0.67 | 0.84 | 0.93 |
| SAT | one month | 71 | 0.42 | 0.46 | 0.54 | 0.61 | 0.85 | 0.87 |
| OKC | one month | 71 | 0.78 | 0.87 | 0.85 | 0.92 | 0.96 | 0.96 |
| SGF | one month | 71 | 0.68 | 0.86 | 0.90 | 0.88 | 0.95 | 0.98 |
| DEN | one month | 71 | 0.21 | 0.69 | 0.73 | 0.85 | 0.84 | 0.89 |
| ABQ | one month | 71 | 0.26 | 0.63 | 0.67 | 0.81 | 0.78 | 0.90 |
| TPA | one month | 71 | 0.47 | 0.80 | 0.87 | 0.72 | 0.87 | 0.90 |
| ORD | one month | 71 | 0.70 | 0.76 | 0.87 | 0.89 | 0.88 | 0.94 |
| DFW | two months | 64 | 0.34 | 0.70 | 0.80 | 0.64 | 0.90 | 0.93 |
| SAT | two months | 64 | 0.28 | 0.62 | 0.64 | 0.67 | 0.89 | 0.89 |
| OKC | two months | 64 | 0.88 | 0.86 | 0.88 | 0.92 | 0.96 | 0.97 |
| SGF | two months | 64 | 0.61 | 0.85 | 0.91 | 0.86 | 0.95 | 0.98 |
| DEN | two months | 64 | 0.11 | 0.47 | 0.50 | 0.86 | 0.82 | 0.85 |
| ABQ | two months | 64 | 0.45 | 0.62 | 0.68 | 0.80 | 0.73 | 0.85 |
| TPA | two months | 64 | 0.56 | 0.73 | 0.86 | 0.68 | 0.87 | 0.91 |
| ORD | two months | 64 | 0.72 | 0.72 | 0.87 | 0.90 | 0.85 | 0.94 |

**Table E. Does one site or one year carry it?** One-month HE at a ratio of one with each site, and then each calendar year, left out.

| Left out | n | Airport gauge | MRMS at the farm point | MRMS over the PRF cell | Gain, farm point |
|---|---|---|---|---|---|
| site ABQ | 497 | 0.52 | 0.72 | 0.78 | +0.20 |
| site DEN | 497 | 0.51 | 0.71 | 0.76 | +0.21 |
| site DFW | 497 | 0.48 | 0.71 | 0.75 | +0.22 |
| site OKC | 497 | 0.43 | 0.68 | 0.74 | +0.25 |
| site ORD | 497 | 0.45 | 0.70 | 0.74 | +0.25 |
| site SAT | 497 | 0.47 | 0.74 | 0.79 | +0.27 |
| site SGF | 497 | 0.45 | 0.69 | 0.74 | +0.24 |
| site TPA | 497 | 0.48 | 0.69 | 0.74 | +0.22 |
| year 2020 | 552 | 0.47 | 0.70 | 0.75 | +0.23 |
| year 2021 | 472 | 0.51 | 0.74 | 0.78 | +0.22 |
| year 2022 | 472 | 0.46 | 0.71 | 0.76 | +0.25 |
| year 2023 | 472 | 0.47 | 0.70 | 0.74 | +0.23 |
| year 2024 | 472 | 0.50 | 0.68 | 0.74 | +0.18 |
| year 2025 | 472 | 0.46 | 0.70 | 0.74 | +0.24 |
| year 2026 | 496 | 0.44 | 0.71 | 0.76 | +0.27 |
<!-- END AUTO: mrms basis (scripts/run_mrms_basis.py) -->

![HE of a PRF-style payout settled on the airport gauge, on MRMS at the farm point and on MRMS averaged over the farm's PRF cell, by season, for one-month and two-month windows](../figures/mrms_basis.png)

## Independent check (2026-11-29)

A separate pass recomputed this analysis with its own code, without importing
`scripts/run_mrms_basis.py`, and tried to break it. It ran out of usage before writing a report;
its code and saved outputs are in
[`scripts/experiments/mrms_check/`](../../scripts/experiments/mrms_check/), and this section was
written from them by the analysis's author.

- **The numbers reproduce.** The pooled, seasonal, two-month and per-site scores came out the same
  to three decimals (0.473, 0.705 and 0.754 for one month, all months).
- **The day alignment is right.** Daily MRMS at each station correlates 0.91 to 0.99 with the
  gauge when the file is assigned to the previous local day, and about 0.15 at any other lag.
- **The geometry is right.** Every farm and station point lies inside the grid cell it is paired
  with, the farm points equal those in `farms.yaml`, and the station distances match
  `study_grids.csv`.
- **The result survives a different target.** Against USDA's official two-month index the scores
  are 0.43 and 0.68. Against the CPC index that PRF paid on through 2026 they are 0.39 and 0.65.
  With 1951-2025 normals in place of 1991-2020 they are 0.46 and 0.70.
- **The result survives giving the airport every advantage.** The check tried the airport's inches
  over the PRF cell's normal, a pooled fitted ratio, a ratio per site, a ratio and intercept per
  site, an index rescaled to the target's mean, and a trigger and ratio chosen in sample. The
  airport's best out-of-sample score is 0.58, against 0.71 for MRMS with nothing fitted. This is
  the origin of the fitted-ratio columns now in Tables B and C.
- **The intervals are not an artefact of seven calendar years.** Resampling site-years, sites, or
  years, and a jackknife over years, all give a gain of roughly +0.10 to +0.36 for one month.
- **The month boundary matters a little.** Moving the airport's month window by a day changes its
  score from 0.47 to 0.43 or 0.50. Assigning MRMS files to the same day instead of the previous
  one raises the farm score from 0.71 to 0.73. Neither changes the comparison.
- **What the check changed in this document.** The first draft said the gain is largest where the
  airport is worst and quoted the summer figures with nothing fitted. That is true only at a hedge
  ratio of one. The key findings now give all three treatments.

## Method

**Target.** For each of the eight study sites, the monthly rain on the farm's 0.25-degree PRF
grid cell from NCEI nClimGrid (`ncei_monthly_precip_grids.parquet`), divided by that cell's
1991-2020 normal for the calendar month. PRF pays on this index from crop year 2027
([doc 06b](06b_index_validation.md)). The target payout is PRF's factor at 90% coverage,
max(0, (0.9 - index) / 0.9).

**Three settlement sources.**
- **Airport gauge.** The Kalshi settlement station's monthly total over the station's own
  1991-2020 normal. This is what a contract on today's monthly ladder can at best pay on.
- **MRMS at the farm point.** MRMS in the cell containing the farm, over the PRF cell's normal.
  This is the single-cell contract Kalshi's class defines.
- **MRMS over the PRF cell.** The mean of the 625 MRMS cells inside the farm's PRF cell. Kalshi
  does not list an area average; a buyer could approximate one with several points.

**MRMS data.** `scripts/pull_mrms_points.py` downloads one file a day from NOAA's public archive:
the 24-hour Pass 2 accumulation ending 06:00 UTC, which is midnight Central Standard Time and one
hour off at the Mountain and Eastern sites. 2,208 days from 2020-10-15 to 2026-10-31 were read
and 3 had no file. A month with one or two missing days is scaled up; a month with more is
dropped. The daily values at the 28 points are committed in `mrms_daily_points.csv`.

**Scores.** Correlation and root-mean-square gap of the index; HE with a hedge ratio of one; HE
with one ratio fitted on the other years and applied to the held-out year; the share of target
payouts the hedge misses entirely; the share of hedge payouts that come when the target pays
nothing. Intervals resample whole calendar years 2,000 times (seed 473). Two-month windows are
PRF's eleven intervals, built by summing inches and normals. A two-month window is assigned to a
season by its first month.

## What the new contracts change, and what they do not

| The project's diagnosis | What Kalshi's point-settled class does | What is still missing |
|---|---|---|
| Distance from the airport to the farm is the largest loss (doc 16: -0.35, plus -0.13 for the settlement source) | Settles on the cell containing the farm. On 2020-2026 that is worth +0.15 to +0.23 of HE for one month, depending on whether a hedge ratio is fitted | A month-long window cannot be requested (the creation API caps windows at one local day, doc 41); the test here is on rainfall, not on a traded contract |
| Monthly contracts against PRF's two-month intervals (doc 16: -0.19; doc 17 proposes two-month contracts) | Any window of whole hours is allowed by the terms | Every listed window is 25 hours or shorter, and the creation API refuses longer ones (doc 41) |
| Whole-inch strikes; no strike below 1 inch (docs 05, 08, 17) | The strike is any value in hundredths of an inch | 86% of traded contracts are on "any rain" |
| Thin order books (docs 12, 22) | Quotes on request from a market maker, with a position accountability level of $25,000 per strike per member | No public depth to measure; the price a maker would quote for a month of drought cover is unknown. Day prices in the first 14 days are measured in doc 41 |
| Rain day against rain in service hours for a New York business (docs 36-37) | The window is the buyer's hours, at the buyer's address | Only 720 contracts had traded within 25 miles of Central Park |
| The seller's locked collateral grows with the lock-up (doc 35) | Day-long windows lock cash for a day | A month-long or season-long window brings doc 35's load back |

Doc 17 proposed two-month contracts, finer strikes and a grid-index contract, and noted that a
contract on the farm grid's own PRF index "is PRF without the subsidy". The point-settled class is
close to that last proposal with a different data source. The result here says the data source is
good enough to be worth testing as a product. It does not say the product exists.

## Limits

- **The size of the gain depends on the hedge ratio.** It is +0.23 with nothing fitted and
  about +0.15 when each source gets a ratio fitted on other years. In summer the range is +0.38
  to +0.05 for a single farm point. Quote the treatment with the number.
- **Six years.** MRMS Pass 2 is archived from October 2020. Every other HE in the project uses
  1951-2025 with a holdout. The levels here cannot be set beside those; only the airport-against-
  MRMS comparison on the same months holds. The six years include the 2022 southern Plains
  drought and the wet 2024 season, and a different six years could give different levels.
- **A rainfall comparison, not a trade.** No price, fee, spread, depth or collateral is in these
  numbers. No month-long MRMS contract has been listed or quoted.
- **The target is the PRF index, not farm income.** As everywhere in the project, HE measures fit
  to a rain-index payout.
- **MRMS is not independent of gauges.** Pass 2 is corrected with hourly gauges, and nClimGrid is
  interpolated from daily gauges. Both may use some of the same stations near a farm. That is a
  reason the two agree, and it is also how the contract would actually settle.
- **Radar coverage is uneven.** In the mountain West MRMS relies more on gauges and climatology.
  Albuquerque's daily correlation with its gauge is 0.91 against 0.96 to 0.99 elsewhere, and
  Denver and Albuquerque carry the large wet bias in Table A.
- **Normals.** The MRMS indexes are divided by the PRF cell's normal, so the wet bias lowers the
  hedge's payouts at the biased sites. A fitted ratio (the leave-one-year-out column) absorbs part
  of this. A real contract would set strikes in inches from an MRMS climatology that is only six
  years long.
- **Day boundary.** Days end at 06:00 UTC at every site, an hour off local midnight at Denver,
  Albuquerque, Tampa and New York. This moves at most one hour of rain across a month boundary.
- **Market data are one snapshot.** The request-for-quote counts are from 2026-11-29 14:59 UTC,
  ten days after launch. Volume may come from a launch incentive; on 2026-12-02 none was posted on
  either series, and whether one ran during the 22-24 November volume is unknown (doc 41).
- **Who quotes.** The filing's appendices on risk and pricing are confidential. The identity and
  capital of the market maker behind the quotes is not public.

## What to do next

1. **Ask for longer windows.** (Rewritten 2026-12-02.) The creation API refuses windows longer than
   one local day (doc 41), so a month-long quote cannot be requested yet. Ask Kalshi whether longer
   windows are planned (the user's step; the project places no orders), and track
   `max_window_hours` weekly with `scripts/track_kalshi_weather.py`. Once the cap is lifted:
   request a quote for total rain at a study farm over a calendar month,
   with a strike near 50% of normal, and record whether a price comes back and at what load. This
   is the one-step test of whether the class can carry drought cover. It needs a funded Kalshi
   account; the project has not placed orders.
2. **Rerun the companion on MRMS.** Replace the airport gauge with MRMS at the farm in doc 21's
   companion months and doc 16's waterfall, on 2020-2026, and report the airport figure on the
   same years beside it.
3. **Extend the MRMS record.** NOAA's reanalysis of MRMS and the Stage IV product reach back
   further. A longer record would allow a holdout and an MRMS climatology for strikes.
4. **Track the class.** `scripts/track_kalshi_weather.py` appends a dated snapshot each time it
   runs: markets, trades, window lengths, and counts near the farms and Central Park. Run it
   weekly and watch for the first window longer than a day.

## Numbers table

| Quantity | Value | Source | Status |
|---|---|---|---|
| Class certification: date; first listing; rulebook | 2026-11-19; after close of business 2026-11-20; USPRECIPTOTAL2 | [Kalshi class certification, posted copy](https://kalshi-public-docs.s3.amazonaws.com/regulatory/product-certifications/USPRECIPTOTAL2.pdf), cover letter and Appendix A | READ (Kalshi's posted filing, opened 2026-11-29) |
| Underlying | sum of MRMS Multi-Sensor QPE Pass 2 one-hour accumulations for the grid cell containing the point, in inches to the hundredth | same, Appendix A "Underlying" | READ |
| Location | latitude and longitude to three decimal places, anywhere in the MRMS contiguous-US domain | same, "<location>" | READ |
| Window | begins and ends on a UTC hour, "is no shorter than one hour"; no maximum stated | same, "<time period>" | READ |
| Window the creation API accepts | at most one local day: `max_window_hours` 24, `max_window_days` 2 (25 hours on the night clocks fall back) | `GET /trade-api/v2/weather_point_markets/availability`; docs.kalshi.com/getting_started/weather_rfqs.md | READ 2026-12-02 (doc 41) |
| Data route | the exchange receives MRMS through Sensible Weather; NCEP's published file governs | same, "Source Agency" | READ |
| Listed settlement source; missing hours | Sensible Weather (`settlement_sources` on `/series/KXRFQRAIN`); an MRMS hour still missing 24 hours after the window is taken from NOAA's HRRR analysis | Kalshi API; weather_rfqs.md | READ 2026-12-02 (doc 41) |
| Position accountability level | $25,000 per strike, per member | same | READ |
| Referenced contract | 40.779°N, 73.969°W, 1:00 PM UTC 28 November to 1:00 AM UTC 29 November 2026 | same, cover letter | READ; 8:00 a.m. to 8:00 p.m. Eastern is this doc's conversion |
| Rain-hours class | hours with precipitation at or above (or below) a value, at a point, in a window; rulebook USPRECIPHOURS2 | [posted copy](https://kalshi-public-docs.s3.amazonaws.com/regulatory/product-certifications/USPRECIPHOURS2.pdf) | READ |
| MRMS grid | 7,000 by 3,500 cells of 0.01 degree | header of the NOAA file decoded by `pull_mrms_points.py` | computed |
| Rain-total markets, points, traded markets, contracts | 148,746; 44,196; 2,755; 385,496 | `kalshi_rfq_rain_summary.csv`, series KXRFQRAIN, snapshot 20261129T145950Z | Kalshi API, pulled 2026-11-29 |
| Rain-hours markets, traded markets, contracts | 96,642; 1,921; 344,645 | same file, series KXRFQRAINHOURS | Kalshi API |
| Window length: median; longest listed | 24 hours; 25 hours | same file, `window_hours_median`, `window_hours_max` | Kalshi API; parsed from tickers |
| Share of rain-total contracts on "above 0.00 inches" | 86% | same file, `share_contracts_strike_zero` | computed |
| Median and largest traded market | 50 and 3,911 contracts | same file | computed |
| Share of rain-total contracts in markets opened 21 to 23 November | 84% (324,692 of 385,496) | `kalshi_rfq_rain_traded_kxrfqrain_20261129.csv`, `open_time`, `volume` | computed |
| Markets and contracts within 25 miles of a study farm | 263; 96 | `kalshi_rfq_rain_summary.csv` | computed |
| Markets and contracts within 25 miles of Central Park | 1,024; 720 | same | computed |
| New York weekday count contract on 2026-11-29 | 17 to 29 rainy days; 1 December 2026 to 1 June 2027; no bid; 1 contract offered at $0.99; no volume | `kalshi_weather_tracker.csv`, ticker KXPRECIPDAYSWEEKDAYS-01DEC26-01JUN27-NYC | Kalshi API |
| Count classes across cities | 33 weekday markets, 5 traded, 6 contracts; 33 weekend-evening markets, 4 traded, 4 contracts | same file | Kalshi API |
| MRMS days read; days with no file | 2,208; 3 | `mrms_daily_points.csv`, `status` | computed |
| Sample | 8 sites; 568 site-months (71 each), 2020-11 to 2026-09; 512 two-month intervals | script output | computed |
| MRMS against the gauge in the gauge's cell | monthly correlation 0.96 to 0.99; total ratio 0.88 to 1.28 | Table A; `mrms_basis_check.csv` | computed |
| MRMS against the PRF grid at the farm, total ratio | 1.00 to 1.08 at six sites; 1.35 to 1.37 at Denver; 1.19 to 1.36 at Albuquerque | Table A, last two columns | computed |
| HE at a ratio of one, one month, all months | airport 0.47 [0.38, 0.57]; MRMS at farm 0.71 [0.65, 0.76]; MRMS cell 0.75 [0.71, 0.80] | Table B; `mrms_basis_scores.csv`, `he_unit` | computed |
| Same, one fitted ratio, leave one year out | 0.57; 0.74; 0.77 | Table B, `he_loyo` | computed |
| Same, a fitted ratio per site, leave one year out | 0.58; 0.73; 0.78 | Table B, `he_site_loyo` | computed; matches the independent recomputation |
| June to September, a fitted ratio per site | 0.56; 0.60; 0.70 | Table B | computed |
| November to February, a fitted ratio per site | 0.56; 0.78; 0.79 | Table B | computed |
| Two months, a fitted ratio per site | 0.59; 0.70; 0.75 | Table B | computed |
| Gain under a fitted ratio: one ratio; a ratio per site | +0.16; +0.15 (farm point, one month, all months) | Table C | computed |
| MRMS with nothing fitted against the airport's best out-of-sample treatment | 0.705 against 0.583, +0.12 | `scripts/experiments/mrms_check/output_robust.txt` | computed by the independent check |
| Sites where MRMS at the farm beats the airport, one month | 8 of 8 | Table D | computed |
| Gain with one site left out; with one year left out | +0.20 to +0.27; +0.18 to +0.27 | Table E; `mrms_basis_leave_out.csv` | computed |
| 2026 alone (January to September) | airport 0.69, MRMS at farm 0.68 | `scripts/experiments/mrms_check/output_robust.txt` | computed by the independent check |
| Other targets, ratio of one: official two-month index; CPC index; 1951-2025 normals | 0.43 and 0.68; 0.39 and 0.65; 0.46 and 0.70 | `scripts/experiments/mrms_check/output_target.txt` | computed by the independent check |
| Daily MRMS against the gauge by lag | 0.91 to 0.99 at the previous local day; about 0.15 at other lags | `scripts/experiments/mrms_check/dayshift.py` | computed by the independent check |
| Same, June to September | airport 0.21 [-0.12, 0.41]; MRMS at farm 0.58 [0.42, 0.69]; cell 0.72 [0.58, 0.81] | Table B | computed |
| Same, November to February | 0.59; 0.74; 0.75 | Table B | computed |
| Two months, all months, ratio of one | 0.48; 0.68; 0.74 | Table B | computed |
| Two months, November to February, gain at a ratio of one | +0.09 [-0.03, +0.22] | Table C | computed |
| Gain, MRMS at farm minus airport | +0.23 [+0.13, +0.34] all months; +0.38 [+0.21, +0.59] June to September; +0.15 [+0.06, +0.24] November to February | Table C; `mrms_basis_gain.csv` | computed |
| Gain, MRMS cell minus airport, all months | +0.28 [+0.18, +0.38] | Table C | computed |
| Doc 16's losses for geography and settlement source | -0.35 and -0.13 | [doc 16](16_error_budget.md) | repo doc |

## Reproduce

```bash
.venv/bin/python scripts/run_mrms_basis.py            # about 6 s, committed data only
.venv/bin/python scripts/track_kalshi_weather.py      # a new dated snapshot; needs internet
pip install eccodes                                    # only to redo the MRMS download
python scripts/pull_mrms_points.py                     # about 5 minutes with 8 workers, 6.5 GB of transfer
.venv/bin/python -m pytest tests/test_mrms_basis.py tests/test_kalshi_tracker.py
.venv/bin/python scripts/experiments/mrms_check/recompute.py   # the independent recomputation
```

## Sources

- KalshiEX LLC, class certification of the "Will precipitation at <location> be ... <value>
  inches in <time period>?" contracts, 19 November 2026 (rulebook USPRECIPTOTAL2):
  https://kalshi-public-docs.s3.amazonaws.com/regulatory/product-certifications/USPRECIPTOTAL2.pdf
- KalshiEX LLC, class certification of the rain-hours contracts, 19 November 2026 (rulebook
  USPRECIPHOURS2):
  https://kalshi-public-docs.s3.amazonaws.com/regulatory/product-certifications/USPRECIPHOURS2.pdf
- Kalshi public market-data API, series KXRFQRAIN, KXRFQRAINHOURS, KXPRECIPDAYSWEEKDAYS,
  KXPRECIPNIGHTSWEEKENDS, pulled 2026-11-29: https://api.elections.kalshi.com/trade-api/v2
- NOAA MRMS archive (Open Data Dissemination), product MultiSensor_QPE_24H_Pass2:
  https://noaa-mrms-pds.s3.amazonaws.com/index.html
