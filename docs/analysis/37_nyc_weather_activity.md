# 37: A New York rain day costs restaurant proxies 4% to 5%, and Kalshi's listed daily contracts would offset little of it

**Proposal cell:** none (follow-up research for the final paper, team)  |  **Status:** DRAFT, first data pass. Every number comes from `scripts/run_nyc_weather_activity.py`. A second reviewer reran the script on 2026-11-28, found and fixed one error in it (see "Reviewer checks"), reran it, and traced each number below to a CSV or to the script's printed output. An independent pass on 2026-11-29 compared about 2,000 numbers with the committed CSVs (no mismatch), recomputed the open series with its own code, and reviewed the method; its findings are in "Independent check" below and in [doc 39](39_fact_check_docs_35_37.md).  |  **Last updated:** 2026-11-29

Code: [`scripts/run_nyc_weather_activity.py`](../../scripts/run_nyc_weather_activity.py) (downloads, daily panel, regressions, hedge test, figures; prints its tables). It has no tests.
Data written: `data/processed/nyc_effects.csv`, `nyc_hedge_daily.csv`, `nyc_hedge_monthly.csv`, `nyc_payout_alignment.csv`, `nyc_rain_timing.csv`, `nyc_kalshi_contracts.csv`, `nyc_robustness.csv`, `nyc_checks.csv`, `nyc_data_inventory.csv`, `nyc_daily_weather_activity_panel.csv`. Figures: `docs/figures/nyc_rain_effect_by_series.png`, `docs/figures/nyc_hedge_effectiveness.png`.
Related: [R36](../research/36_outdoor_business_weather_cover.md) covers existing insurance products, published studies, the contracts' rules and order books, and the legal questions. [R35](../research/35_cost_of_capital.md) covers the cost of collateral locked at Kalshi. Neither is repeated here. The analyst's working notes are in [`research_notes/Outdoor business weather cover/nyc_daily_weather_activity_analysis.md`](../../research_notes/Outdoor%20business%20weather%20cover/nyc_daily_weather_activity_analysis.md). Their figures predate the fix and this document has the current ones. "Script output, section N" below means the tables the script prints.

**Short answer.** Rain and temperature move New York business activity by small amounts on an ordinary day, and the two daily contracts Kalshi lists for New York would offset little of that. No public source gives daily restaurant or shop sales, so every result here is measured on a proxy, mainly OpenTable's count of seated diners ("covers"). On a day with measurable rain, covers were 4.7% below a comparable dry day (95% interval -6.1 to -3.3; 239 rain days between 2021-07 and 2023). In the one series measured in dollars, card spending on food and accommodation, the rain-day effect is -1.0% [-3.1, +1.0], which is not distinguishable from zero. Kalshi's daily rain contract pays on any measurable precipitation at Central Park. Bought every day at a fair price, it would have removed 6.3% of the day-to-day variance of covers over the whole year (90% interval 3.9 to 9.4) and 9.7% [5.9, 13.4] in April to October. Those figures are fitted leaving one calendar year out of three, and they are before price, fees and liquidity. Kalshi's daily high-temperature contract removed none: -1.5% [-3.6, 0.6] on the 284 days the two series share, which is not distinguishable from zero.

Four results show where cover could work, and each rests on thin evidence. Amount matters more than occurrence: days with 0.5 inch or more were -8.7% [-11.6, -5.8] (70 days), and days with under 0.1 inch were not distinguishable from zero. Timing matters: rain days with rain between 11:00 and 22:00 were -6.6% [-8.2, -5.0], and rain days whose rain all fell outside those hours were +0.1% [-1.8, +2.1], not distinguishable from zero. Outdoor seating matters: while indoor dining was banned, summer 2020 rain days were -20.4% [-28.2, -12.7], on 29 rain days in a pandemic, and covers then rebounded over the next three days by enough that the four-day net is not distinguishable from zero. Snow and cold are the large days: -13.8% [-21.8, -5.9] on a snow day, on 11 days of which 7 fall in January to March 2022. The data point to a contract on rain amount during business hours. Kalshi's daily listing is a yes/no on the whole day. None of this is measured on sales.

**Terms used throughout.**

- **Proxy and rank.** Each activity series stands in for revenue it does not measure. The analyst ranked the series from 1 (closest to revenue) to 5 (people out and about). The section "Data" defines each one.
- **Covers.** Diners seated at restaurants that use OpenTable. A cover is a person, not a bill.
- **Rain day, snow day, dry day.** Weather is Central Park, the station both contracts settle on. A rain day has 0.01 inch or more of precipitation and under 0.1 inch of snowfall. A snow day has 0.1 inch or more of snowfall. A trace counts as dry. A dry day is any day that is neither.
- **Effect.** The percent difference between activity on a day with that weather and activity on comparable days without it. "Comparable" means the same weekday in the four weeks before and after, holidays removed. Effects are in percent of a normal day for that series.
- **Intervals.** Effects carry 95% intervals in square brackets. Hedge results carry 90% intervals. "Not distinguishable from zero" means the interval includes zero.
- **Daily rain contract** (Kalshi `KXRAIN`, New York market). One yes/no market per day. It pays $1 if Central Park's precipitation for the day is above 0 inches, which means 0.01 inch or more. Melted snow counts. A trace has counted as no rain since 2026-07-15 and counted as rain before. It is listed the day before.
- **Daily high ladder** (Kalshi `KXHIGHNY`). Six markets per day on Central Park's daily high: "X or below", four brackets two degrees wide, and "Y or above". Kalshi moves the brackets every day to sit around the forecast. It is listed the day before.
- **Monthly rain ladder** (Kalshi `KXRAINNYCM`). "Above X inches" for the calendar month at Central Park, X in one-inch steps. This is the contract family the farm project uses.
- **Hedge effectiveness (HE).** The share of the variance of the target that the hedge removes: 1 - Var(target - hedge) / Var(target). It is the farm project's definition. This document writes it in percent, so 6.3% here is 0.063 on the scale of the farm docs. The target is the daily deviation of the activity series from its baseline.
- **Leave one year out.** The size of the hedge for each calendar year is fitted on the other years, so every HE is out of sample. A series with fewer than three calendar years is scored leaving one quarter out. The tables give the number of years or quarters for each result.
- **Full weather model and weather-driven part.** The full weather model's score is the share of day-to-day variance that every weather term together predicts out of sample (rain amount, snowfall and the daily high). It shows how much of the series is weather at all. It is a reference level and not a bound: a simpler contract can score above it when the full model overfits. The weather-driven part is that model's prediction. "Share of the weather-driven part" is the HE of a contract against the prediction instead of against the series. This second number is the one to set beside the farm project's HE, whose target is a rain-index payout and so is entirely weather.
- **Before price, fees and liquidity.** The hedge test assumes the buyer can take any fraction of a contract every day at a premium equal to the contract's average payout. It ignores the forecast already in the price, the spread, Kalshi's fee, order-book depth and collateral. A hedge number therefore says how closely payouts track bad days. It does not say the hedge is worth buying.

## Key findings

- **An ordinary rain day is a single-digit day for the restaurant proxies.**
  - OpenTable covers, all channels (722 usable days, 239 rain days): -4.7% [-6.1, -3.3] on a rain day. April to October: -5.6% [-7.2, -3.9]. April to October weekends: -6.2% [-9.4, -3.0]. November to March: -2.8% [-5.3, -0.3].
  - Google mobility visits to retail and recreation places: -4.5% [-5.3, -3.8]. Evening subway entries in dining districts: -4.2% [-5.2, -3.2].
  - The people-outdoors series fall far more (ferry boardings -23.9% [-26.4, -21.4], bridge bike counts -23.9% [-26.1, -21.8]), but they are furthest from a till.
- **In the one dollar series, rain is not distinguishable from zero.** Card spending on food and accommodation: -1.0% [-3.1, +1.0] on a rain day and -2.1% [-5.4, +1.2] at 0.5 inch or more. Retail excluding grocery: -0.3% [-2.4, +1.8]. The intervals rule out a rain-day loss much above 3% in that aggregate. The aggregate counts spending by where the cardholder lives, so it mixes dining in with delivery and online spending, and all of it is pandemic-era.
- **Amount matters more than occurrence.** OpenTable covers by the day's rain: 0.01 to 0.09 inch -0.8% [-2.8, +1.3], not distinguishable from zero; 0.10 to 0.49 inch -4.5% [-6.0, -3.1]; 0.50 inch or more -8.7% [-11.6, -5.8]; 1 inch or more -13.5% [-18.0, -9.0] (27 days). The listed contract pays the same $1 on all of these.
- **Rain during business hours is what counts.** A rain day with any rain between 11:00 and 22:00 changed covers by -6.6% [-8.2, -5.0] (159 days). A rain day whose rain all fell outside those hours changed them by +0.1% [-1.8, +2.1] (73 days), not distinguishable from zero. Google mobility, evening subway entries and Brooklyn Bridge walkers show the same split. In the hourly record from 2013, the listed contract would have paid on 1,749 days, and on 35% of them no measurable rain fell between 11:00 and 22:00.
- **When only outdoor seating was legal the rain effect was several times larger, on very little data.** While indoor dining was banned in the city (110 usable days, 36 rain days, all in the pandemic): -13.3% [-24.0, -2.6] on a rain day; -20.4% [-28.2, -12.7] in the summer 2020 spell (29 rain days); -36.3% [-47.9, -24.6] at 0.5 inch or more in that spell (10 days). Over the next three days covers then gained +24.8% [+11.4, +38.2] (34 rain days), and the four-day net is +6.8% [-13.2, +26.9], not distinguishable from zero. On this few days the data cannot tell a lost day from a postponed one.
- **Reserved covers hardly react.** OpenTable from 2024 counts online reservations only: -1.2% [-3.3, +1.0] on a rain day, not distinguishable from zero. Set beside the all-channels figure, this suggests the weather-sensitive trade is walk-in. That is an inference from a change in OpenTable's method between two periods, not a controlled comparison.
- **Snow and cold are the large days.** OpenTable covers: -13.8% [-21.8, -5.9] on a snow day (11 days) and -7.1% [-12.7, -1.4] on a day with a high of 32F or below (14 days). Most of those days fall in January and February 2022. Series with more winters agree in sign: evening subway entries -10.0% [-15.8, -4.3] on 37 snow days. Snow also shows in the dollar series: card spending on food and accommodation -6.8% [-13.5, -0.1] (16 snow days).
- **Whether lost activity comes back is not settled.** OpenTable covers over the next three days: +0.9% [-2.0, +3.8], not distinguishable from zero. Net over four days: -3.5% [-7.3, +0.3], also not distinguishable from zero, so neither full recovery nor none can be rejected. In April to October alone the net is -4.9% [-8.8, -1.0].
- **The listed daily rain contract is a weak hedge of covers, before price, fees and liquidity.** HE 6.3% [3.9, 9.4] on all days, 9.7% [5.9, 13.4] in April to October and 9.6% [2.3, 14.7] on weekends, leaving one year out of three calendar years. All weather terms together predict only 10.7% of the series out of sample. Against online-reservation covers the HE is -0.3% [-1.5, 1.2], not distinguishable from zero, leaving one quarter out of six.
- **The listed daily high ladder hedges none of the restaurant proxies, before price, fees and liquidity.** OpenTable all channels: HE -1.5% [-3.6, 0.6] on 284 days of 2023, leaving one quarter out, not distinguishable from zero. Evening subway entries: 1.9% [0.1, 3.7] on four years. The ladder's centre correlates 0.984 with the high that then occurs, so the ladder pays on forecast error, not on hot or cold days.
- **A contract that pays by rain amount is not detectably better on covers.** A hypothetical contract paying by amount bin: HE 7.1% [3.4, 12.1] against 6.3% [3.9, 9.4] for the listed yes/no contract, on the same idealized terms. An earlier headline here, that it tracks 69.4% of the "weather-driven part" against 23.7%, is withdrawn: that score favours the amount contract by construction (see "Independent check"). Kalshi's whole-day markets have no amount strike; its point-settled class listed from 2026-11-20 does ([doc 40](40_point_settled_rain_contracts.md)).
- **Over a month the weather-driven swing in covers is small.** Summed to calendar months, the daily rain contract removed none of the month-to-month deviation of covers (HE 0.5% on 26 months; no interval was computed). The daily model applied to every month of weather since 1991 puts the weather-driven swing at 0.99% of a month's covers (one standard deviation) and 0.77% in April to October.
- **A rough cost line, which is an estimate and not part of the hedge test.** Payout frequency plus the taker fee plus half the spread comes to $1.07 to $1.17 paid per $1 of expected payout, and $1.66 to $1.81 per $1 of payout that lands on a day when covers were below baseline.
- **Reading.** For the average reservation restaurant a rain day is about 5% of covers (-4.7% [-6.1, -3.3]), and the listed rain contract would remove 6% to 10% of day-to-day variance before any cost (6.3% [3.9, 9.4] over the year, 9.7% [5.9, 13.4] in April to October). That is too little to carry a product. The exposure looks real where trade is outdoor or walk-in, in heavy rain, during business hours, and on snow days. The listed contracts are the wrong shape for it: a yes/no at any amount, a whole-day window, and a temperature ladder that follows the forecast. None of this is measured on sales.

## Independent check (2026-11-29)

A separate pass checked this document without using the team's script. Its full report and code
are in `docs/research/factcheck_notes/` and `scripts/experiments/nyc_factcheck/`.

**What was confirmed.**
- **Every number matches the committed CSVs.** About 2,000 numbers in this document and in doc
  36's sections C and D were compared with `data/processed/nyc_*.csv`: 418 table cells and 184
  value-and-interval triples by script, the rest by hand. None disagreed.
- **The script does what the Method section says.** Rewritten from the Method text alone, the
  estimator reproduced the committed effects, intervals, day counts and HE to every printed digit
  for the five series in the committed panel (citywide subway, evening subway, ferry, bridge
  bikes, Brooklyn Bridge walkers).
- **The rain effect does not depend on the baseline device.** With day-of-week and month-by-year
  fixed effects and no local baseline, all ten point estimates checked fall inside this
  document's intervals. Weekday and weekend effects are both negative in every series.
- **OpenTable, card spending and Google mobility could not be recomputed.** They are not in the
  committed panel and `data/raw/nyc/` is empty. Their numbers match the CSVs, and all 32 OpenTable
  day counts tried were reproduced from the calendar rules and the panel's weather.

**What is safe to quote, and how.**

| Result | Verdict |
|---|---|
| Rain day -4.7% [-6.1, -3.3]; light rain -0.8%; 0.5 inch or more -8.7%; 1 inch or more -13.5%; card spending -1.0% [-3.1, +1.0]; the timing counts (4,981 days, 35%, 55%); daily high ladder HE -1.5% [-3.6, 0.6] | Safe as written, as results on covers or card spending and not on sales |
| Daily rain contract HE 6.3% [3.9, 9.4] and 9.7% in April to October | Quote with the caveat that the test is idealised (item 3) and that the figure is 4.5% or 6.9% with a six-week or three-week baseline |
| Rain 11:00-22:00 -6.6% against +0.1% outside those hours | Quote with the caveat in item 5 |
| Snow day -13.8% | Quote as 11 days, seven of them in one winter |
| Outdoor-only summer 2020 -20.4% | Quote the sign and rough size only (item 2) |
| 69.4% against 23.7% of the "weather-driven part"; the 23.7% and 36.7% shares; "three to four times larger"; the outdoor-only all-days -13.3% as an established effect | Do not quote |

**Method problems, most serious first.**

1. **The "share of the weather-driven part" favours the amount contract by construction.** The
   target is the out-of-sample prediction of a 16-term weather model, and the amount contract is 9
   of those 16 terms fitted on the same folds. On simulated covers with a true effect of -4.7% on
   any wet day and no extra effect of amount, the score was 0.84 for the amount contract and 0.39
   for the yes/no contract. With no weather effect at all it was 0.71, which is the level this
   document reported for covers. The comparison is withdrawn above.
2. **The outdoor-only result cannot carry a number.** It uses 28 Newey-West lags on 80
   observations; with small-sample critical values the summer interval is roughly [-32, -8] and
   the all-days -13.3% is no longer distinguishable from zero. A third of the candidate rain days
   fall in the first four weeks of reopening, where the baseline is one-sided and the series was
   rising. Two of the heavy-rain days were tropical storms. The script also drops any day at -97%
   or below as a closure, which may have removed the worst days.
3. **The hedge test uses days a business could not have seen.** The baseline and the "fair
   premium" both use the four weeks after each day. On the open series, measuring each day
   against the previous four weeks only lowers HE by roughly 30% to 40% (evening subway 0.051 to
   0.035; ferry 0.188 to 0.110). The hedge ratio itself is fitted out of sample.
4. **Intervals on fitted contracts are too narrow.** The bootstrap holds the hedge fixed. That is
   harmless for the one-parameter yes/no contract and understates uncertainty for the 9-level and
   16-term fits in block E3. This was already disclosed.
5. **The timing split is partly an amount split.** 52% of the rain days with dry service hours
   had under 0.1 inch, against 20% of the others. Amount alone predicts about -3.6% against
   -5.1%, so timing still matters, but "no effect outside business hours" overstates it: evening
   subway entries at 0.10 to 0.49 inch outside those hours were -1.9% [-3.3, -0.5].
6. **No adjustment for multiple comparisons.** `nyc_effects.csv` holds 1,639 estimates. The
   covers headlines (|t| from 5.9 to 8.1) survive any correction. Several secondary results would
   not: card spending on a snow day, covers on a freezing day, online covers on a snow day, and
   the outdoor-only all-days and heat effects.
7. **The snow day rests on 11 days**, two of them storms of 5.8 and 7.3 inches.
8. **A rain-inclusive baseline.** Effects are a percent of a normal day that includes its usual
   share of rain days. Against a dry day the large-effect series (ferry, bikes, bridge walkers)
   are about 10% smaller; for covers the difference is about 0.1 point.
9. **Leave-one-year-out with three folds is cross-validation, not a forward test.** Already
   disclosed.

**Wording corrected in this document on 2026-11-29:** snow is larger than ordinary rain, not the
largest term, in three series; snow is the only same-day rain or snow term visible in card
spending; the listed contract misses 1 of 1,130 days with rain in business hours, not none; the
count in block B6 is the smallest of four day counts, not rain days with three following days in
the sample; the title's "restaurant proxies" means the three series at -4.2% to -4.7%, and online
covers and card spending on food show no detectable effect.

## Numbers table

Every number in this document is in one of the blocks below. Unless a block says otherwise, the values were read from the named CSV in `data/processed/` and agree with the script's printed output. Status tags: CONFIRMED (computed) = in a CSV the script wrote, re-read by the reviewer; OUTPUT = printed by the script but in no CSV; REVIEWER = computed by the reviewer with the script's own functions, in no CSV; ARITHMETIC = derived by hand from other rows.

Effect cells read "effect in percent [95% interval] (days with that weather)". Hedge cells read "HE in percent [90% interval]".

**A. Samples.** Source: periods from script output, section 1 ("Series as analysed"); day counts from `nyc_effects.csv`, model `occurrence`, sample `all`, columns `n_obs` (usable days) and `n_term_days` (terms `rain_day`, `snow_day`). CONFIRMED (computed). "Usable" means not a holiday, with at least four baseline days, and, for OpenTable, not within four weeks of a change of base year.

| Series (key in the CSVs) | Rank | Period in the sample | Usable days | Rain days | Snow days |
|---|---|---|---|---|---|
| Card spending, food and accommodation (`card_food`) | 1 | 2020-06-22 to 2022-06-05 | 577 | 189 | 16 |
| Card spending, retail excluding grocery (`card_retail`) | 1 | 2020-06-22 to 2022-06-05 | 577 | 189 | 16 |
| OpenTable covers, all channels (`ot_diners`) | 2 | 2021-07-01 to 2023-12-31 | 722 | 239 | 11 |
| OpenTable covers, indoor dining banned (`ot_outdoor_only`) | 2 | 2020-06-23 to 2021-02-11, two spells | 110 | 36 | under 5, term not estimated |
| OpenTable covers, online reservations only (`ot_online_only`) | 2 | 2024-01-01 to 2025-05-24 | 388 | 123 | 9 |
| Google mobility, retail and recreation (`gmob_retail_rec`) | 3 | 2020-06-22 to 2022-10-15 | 763 | 249 | 18 |
| Evening subway entries, dining districts (`subway_eve_dining`) | 4 | 2020-01-01 to 2026-10-31, without 2020-03-01 to 2021-06-30 | 1,804 | 587 | 37 |
| Brooklyn Bridge pedestrians (`bb_peds`) | 5 | 2017-10-01 to 2019-12-31 | 589 | 214 | 26 |
| NYC Ferry boardings (`ferry`) | 5 | 2017-07-01 to 2026-10-31, same gap | 2,615 | 886 | 63 |
| Subway ridership, citywide (`subway`) | 5 | 2021-07-01 to 2026-10-31 | 1,759 | 574 | 36 |
| East River bridge bike counts (`bike_bridges`) | 5 | 2013-12-06 to 2026-10-31, same gap | 3,649 | 1,169 | 112 |

Other counts: 11 series from 8 sources, 8 of them with a hedge test (`nyc_data_inventory.csv`; `nyc_hedge_daily.csv`, column `series`). The weather panel runs from 2013-01-01 to 2026-10-31 (script output, section 1, OUTPUT).

**B1. Rain day against a dry day.** Source: `nyc_effects.csv`, model `occurrence`, term `rain_day`, role `effect`, samples `all` and `apr_oct`; columns `pct`, `pct_lo`, `pct_hi`, `n_term_days`, `n_obs`. CONFIRMED (computed). Cells add the usable days after "of".

| Series | All days | April to October |
|---|---|---|
| Card spending, food and accommodation | -1.0 [-3.1, +1.0] (189 of 577) | -0.3 [-3.0, +2.3] (138 of 356) |
| Card spending, retail excluding grocery | -0.3 [-2.4, +1.8] (189 of 577) | -0.9 [-3.6, +1.8] (138 of 356) |
| OpenTable, all channels | -4.7 [-6.1, -3.3] (239 of 722) | -5.6 [-7.2, -3.9] (177 of 493) |
| OpenTable, indoor dining banned | -13.3 [-24.0, -2.6] (36 of 110) | -20.4 [-28.2, -12.7] (29 of 80) |
| OpenTable, online reservations only | -1.2 [-3.3, +1.0] (123 of 388) | -1.7 [-3.9, +0.4] (85 of 245) |
| Google mobility, retail and recreation | -4.5 [-5.3, -3.8] (249 of 763) | -4.6 [-5.3, -3.9] (187 of 505) |
| Evening subway entries, dining districts | -4.2 [-5.2, -3.2] (587 of 1,804) | -4.7 [-6.0, -3.5] (388 of 1,113) |
| Brooklyn Bridge pedestrians | -23.3 [-28.5, -18.1] (214 of 589) | -21.8 [-27.1, -16.5] (146 of 342) |
| NYC Ferry boardings | -23.9 [-26.4, -21.4] (886 of 2,615) | -29.6 [-32.4, -26.8] (597 of 1,636) |
| Subway ridership, citywide | -2.7 [-3.4, -2.0] (574 of 1,759) | -2.7 [-3.5, -1.8] (389 of 1,116) |
| East River bridge bike counts | -23.9 [-26.1, -21.8] (1,169 of 3,649) | -27.3 [-29.5, -25.0] (759 of 2,183) |

Other samples, same file and model. OpenTable all channels: November to March (`nov_mar`) -2.8 [-5.3, -0.3] (62 of 229); Monday to Friday (`weekday`) -4.3 [-6.0, -2.7] (168 of 536); Saturday and Sunday (`weekend`) -5.3 [-8.1, -2.5] (71 of 186); April to October weekends (`apr_oct_weekend`) -6.2 [-9.4, -3.0] (54 of 129). OpenTable, indoor dining banned, Monday to Friday: -11.5 [-25.4, +2.3] (30 of 84).

**B2. Rain amount.** Source: `nyc_effects.csv`, model `amount3`, sample `all`, terms `rain3 0.01 to 0.1 in`, `rain3 0.1 to 0.5 in`, `rain3 0.5+ in`. CONFIRMED (computed).

| Series | 0.01 to 0.09 inch | 0.10 to 0.49 inch | 0.50 inch or more |
|---|---|---|---|
| Card spending, food and accommodation | -0.4 [-3.2, +2.4] (69) | -0.9 [-3.9, +2.2] (70) | -2.1 [-5.4, +1.2] (50) |
| Card spending, retail excluding grocery | -0.5 [-3.4, +2.4] (69) | -0.1 [-2.9, +2.7] (70) | -0.5 [-3.8, +2.8] (50) |
| OpenTable, all channels | -0.8 [-2.8, +1.3] (74) | -4.5 [-6.0, -3.1] (95) | -8.7 [-11.6, -5.8] (70) |
| OpenTable, indoor dining banned | +0.8 [-12.5, +14.1] (10) | -12.1 [-22.2, -1.9] (15) | -25.6 [-45.5, -5.6] (11) |
| OpenTable, online reservations only | +1.1 [-1.3, +3.5] (44) | -1.6 [-5.1, +1.9] (46) | -3.6 [-5.6, -1.6] (33) |
| Google mobility, retail and recreation | -1.4 [-2.3, -0.5] (87) | -4.9 [-6.0, -3.8] (96) | -8.4 [-9.9, -6.8] (66) |
| Evening subway entries, dining districts | -0.5 [-1.6, +0.6] (209) | -4.3 [-5.4, -3.2] (232) | -9.7 [-11.6, -7.7] (146) |
| Brooklyn Bridge pedestrians | -4.6 [-11.6, +2.5] (87) | -23.1 [-30.4, -15.7] (70) | -53.4 [-62.8, -44.1] (57) |
| NYC Ferry boardings | -10.7 [-13.7, -7.8] (323) | -25.1 [-28.3, -22.0] (330) | -41.1 [-45.1, -37.2] (233) |
| Subway ridership, citywide | -0.8 [-1.6, +0.0] (207) | -2.6 [-3.4, -1.8] (222) | -5.6 [-7.0, -4.3] (145) |
| East River bridge bike counts | -7.9 [-10.5, -5.4] (434) | -25.8 [-28.5, -23.1] (427) | -44.4 [-47.9, -40.9] (308) |

One inch or more (model `amount`, sample `all`, term `rain 1+ in`): OpenTable all channels -13.5 [-18.0, -9.0] (27); OpenTable online reservations only -7.5 [-11.0, -4.0] (14). April to October, 0.50 inch or more (model `amount3`, sample `apr_oct`): OpenTable all channels -8.7 [-12.0, -5.4] (59); OpenTable, indoor dining banned -36.3 [-47.9, -24.6] (10).

**B3. Rain during business hours.** Source: `nyc_effects.csv`, model `timing`, sample `all`, terms `rain_in_bh` (a rain day with 0.01 inch or more between 11:00 and 22:00) and `rain_only_off_hours` (a rain day with none in those hours). CONFIRMED (computed). The model uses only days with at least 20 hourly records, so it has fewer days than B1 (704 for OpenTable all channels, 108 for the outdoor-only spells; column `n_obs`).

| Series | Rain between 11:00 and 22:00 | Rain only outside those hours |
|---|---|---|
| Card spending, food and accommodation | -1.1 [-3.4, +1.2] (125) | -0.6 [-3.3, +2.0] (62) |
| Card spending, retail excluding grocery | -0.8 [-3.0, +1.4] (125) | +0.9 [-2.2, +4.1] (62) |
| OpenTable, all channels | -6.6 [-8.2, -5.0] (159) | +0.1 [-1.8, +2.1] (73) |
| OpenTable, indoor dining banned | -19.7 [-28.2, -11.2] (24) | +3.5 [-9.6, +16.6] (12) |
| OpenTable, online reservations only | -1.2 [-3.3, +0.9] (78) | -0.9 [-4.5, +2.7] (41) |
| Google mobility, retail and recreation | -6.3 [-7.4, -5.3] (167) | -0.7 [-1.6, +0.2] (79) |
| Evening subway entries, dining districts | -6.1 [-7.4, -4.9] (376) | -0.7 [-1.6, +0.3] (204) |
| Brooklyn Bridge pedestrians | -36.9 [-43.4, -30.4] (136) | -1.4 [-6.3, +3.4] (78) |
| NYC Ferry boardings | -31.2 [-34.2, -28.2] (567) | -11.0 [-13.4, -8.5] (312) |
| Subway ridership, citywide | -3.5 [-4.3, -2.7] (365) | -1.2 [-2.1, -0.3] (202) |
| East River bridge bike counts | -31.7 [-34.3, -29.2] (733) | -10.0 [-12.5, -7.6] (420) |

April to October (sample `apr_oct`). OpenTable all channels: -7.4 [-9.2, -5.7] (123) in hours, -0.4 [-2.5, +1.7] (48) outside. OpenTable, indoor dining banned: -21.0 [-30.6, -11.4] (22) in hours, -9.4 [-18.8, -0.1] (7) outside.

**B4. Temperature.** Source: `nyc_effects.csv`; model, sample and term named in each row. CONFIRMED (computed).

| Quantity | Value | Model, sample, term |
|---|---|---|
| OpenTable, indoor dining banned: high of 90F or more against a high of 70 to 79F | -20.3 [-39.7, -1.0] (17 of 80) | `full_abs`, `apr_oct`, `tmax 90+F` |
| Same series: high of 80 to 89F | -1.3 [-20.8, +18.2] (42) | `full_abs`, `apr_oct`, `tmax 80 to 90F` |
| OpenTable all channels: high of 90F or more against 70 to 79F | -0.1 [-4.9, +4.8] (42 of 493) | `full_abs`, `apr_oct`, `tmax 90+F` |
| OpenTable all channels: high of 80 to 89F | +3.3 [+0.2, +6.3] (162) | `full_abs`, `apr_oct`, `tmax 80 to 90F` |
| OpenTable all channels: high below 32F against 40 to 49F | -9.5 [-14.7, -4.2] (12 of 229) | `full_abs_winter`, `nov_mar`, `tmax <32F` |
| Card spending, food and accommodation: per 10F the high is above normal | +2.4 [+1.2, +3.5] | `lags`, `all`, `anom_per10F` |
| Same series: high 15F or more below normal | -9.7 [-13.6, -5.7] (8) | `full_anom`, `all`, `anom <-15F` |
| Same series: high of 80 to 89F against 70 to 79F | +4.0 [+0.6, +7.4] (100) | `full_abs`, `apr_oct`, `tmax 80 to 90F` |
| Same series: 0.50 inch or more on a Saturday or Sunday | -4.6 [-9.0, -0.2] (9 of 140) | `amount3`, `weekend`, `rain3 0.5+ in` |

**B5. Snow and cold.** Source: `nyc_effects.csv`. Snow day: model `occurrence`, sample `all`, term `snow_day`. Freezing day (high of 32F or below): model `cold`, sample `nov_mar`, term `cold_day_le32`, estimated with the rain-day and snow-day terms in the model. CONFIRMED (computed). The outdoor-only spells have too few snow or freezing days for either term.

| Series | Snow day, all days | Freezing day, November to March |
|---|---|---|
| Card spending, food and accommodation | -6.8 [-13.5, -0.1] (16) | -0.5 [-3.0, +2.0] (24) |
| Card spending, retail excluding grocery | -6.0 [-10.2, -1.9] (16) | -1.5 [-5.9, +2.8] (24) |
| OpenTable, all channels | -13.8 [-21.8, -5.9] (11) | -7.1 [-12.7, -1.4] (14) |
| OpenTable, online reservations only | -8.0 [-14.5, -1.5] (9) | -5.9 [-10.4, -1.4] (8) |
| Google mobility, retail and recreation | -21.7 [-25.5, -17.8] (18) | -4.4 [-7.6, -1.3] (25) |
| Evening subway entries, dining districts | -10.0 [-15.8, -4.3] (37) | -5.5 [-9.4, -1.6] (52) |
| Brooklyn Bridge pedestrians | -38.9 [-54.0, -23.7] (26) | -33.4 [-44.2, -22.6] (22) |
| NYC Ferry boardings | -27.4 [-33.7, -21.2] (63) | -23.9 [-31.7, -16.1] (65) |
| Subway ridership, citywide | -10.2 [-15.8, -4.6] (36) | -4.1 [-7.0, -1.1] (51) |
| East River bridge bike counts | -47.1 [-54.5, -39.7] (112) | -46.4 [-54.7, -38.2] (144) |

**B6. Does activity come back?** Source: `nyc_effects.csv`, model `lags`, sample `all` unless the row says April to October (`apr_oct`). Terms: `rain_day` (same day), `rain_day lags 1-3` (sum of the next three days), `rain_day net over 4 days`, `rain_day_lead1` (the day before the rain, a placebo that should be near zero). CONFIRMED (computed). The count in the first column is the smallest of four day counts (sample days falling 0, 1, 2 or 3 days after a rain day) (`n_term_days` of the two summed terms).

| Series (rain days) | Same day | Next three days, summed | Net over four days | Day before (placebo) |
|---|---|---|---|---|
| OpenTable, all channels (229) | -4.5 [-5.8, -3.2] | +0.9 [-2.0, +3.8] | -3.5 [-7.3, +0.3] | -0.8 [-2.2, +0.5] |
| OpenTable, all channels, April to October (164) | -5.1 [-6.6, -3.6] | +0.1 [-2.7, +3.0] | -4.9 [-8.8, -1.0] | -1.1 [-2.6, +0.3] |
| OpenTable, indoor dining banned (34) | -18.0 [-26.7, -9.2] | +24.8 [+11.4, +38.2] | +6.8 [-13.2, +26.9] | +2.8 [-3.9, +9.5] |
| OpenTable, indoor dining banned, April to October (27) | -24.4 [-31.6, -17.2] | +20.0 [+0.1, +40.0] | -4.4 [-26.3, +17.5] | +3.4 [-1.5, +8.4] |
| OpenTable, online reservations only (120) | -1.4 [-3.3, +0.5] | -0.2 [-3.7, +3.3] | -1.6 [-5.9, +2.7] | +0.7 [-1.0, +2.4] |
| Card spending, food and accommodation (187) | -1.5 [-3.6, +0.6] | +2.6 [-0.3, +5.6] | +1.2 [-3.0, +5.3] | -0.5 [-2.2, +1.2] |
| Google mobility, retail and recreation (249) | -4.8 [-5.6, -4.0] | +1.8 [+0.5, +3.1] | -3.0 [-4.7, -1.2] | -0.4 [-1.0, +0.3] |
| Evening subway entries, dining districts (577) | -4.4 [-5.3, -3.5] | +2.9 [+1.2, +4.6] | -1.5 [-3.5, +0.5] | -0.7 [-1.7, +0.4] |
| Brooklyn Bridge pedestrians (214) | -26.5 [-32.6, -20.4] | +19.8 [+11.9, +27.8] | -6.7 [-15.1, +1.7] | +7.3 [+1.7, +12.8] |
| NYC Ferry boardings (876) | -24.0 [-25.8, -22.1] | +2.1 [-0.7, +5.0] | -21.8 [-25.1, -18.6] | +0.4 [-1.5, +2.3] |
| East River bridge bike counts (1,154) | -24.8 [-26.6, -23.1] | +2.3 [-0.9, +5.4] | -22.6 [-26.3, -18.9] | +0.2 [-1.2, +1.6] |

The three single days behind the outdoor-only rebound (terms `rain_day_lag1`, `rain_day_lag2`, `rain_day_lag3`, sample `all`): +8.2 [-3.3, +19.7], +9.3 [-1.1, +19.7], +7.3 [+1.2, +13.4].

**C. When the daily rain contract pays, against rain in business hours.** Source: `nyc_rain_timing.csv`, sample `all year` (4,981 days from 2013 to 2026 with at least 20 hourly records), columns `payout_days`, `payout_day_share`, `no_rain_11_22`, `no_rain_17_22`, `under_1mm_18_01`, `share_of_volume_11_22`, `bh_rain_days_without_payout`. CONFIRMED (computed). This block is weather only; no activity series enters it.

| Payout rule | Payout days (share of 4,981) | Of payout days: no measurable rain 11:00 to 22:00 | none 17:00 to 22:00 | under 1 mm 18:00 to 01:00 | Share of the day's rain that fell 11:00 to 22:00 | Days with rain 11:00 to 22:00 that it does not pay on |
|---|---|---|---|---|---|---|
| Listed now: above 0 inches, trace counts as none | 1,749 (35%) | 35% | 55% | 63% | 49% | 0% |
| Listed before 2026-07-15: trace also pays | 2,194 (44%) | 48% | 64% | 70% | 49% | 0% |
| Not listed: 0.10 inch or more | 1,096 (22%) | 24% | 45% | 52% | 49% | 26% |
| Not listed: 0.25 inch or more | 756 (15%) | 18% | 38% | 46% | 50% | 45% |
| Not listed: 0.50 inch or more | 458 (9%) | 14% | 34% | 41% | 51% | 65% |

Same file, other cells. Listed rule: 2.4 wet hours of the 11 between 11:00 and 22:00 on an average payout day (`mean_wet_hours_of_11`); 1,130 days had rain in those hours (`bh_rain_days`). Listed rule, sample `Apr-Oct`: 1,034 payout days of 2,972 (35%), with 35% / 55% / 62% in the three timing columns. Rule before 2026-07-15, sample `May-Sep`: 68% of payout days had under 1 mm between 18:00 and 01:00. For comparison, the study summarised in [doc 10](../research/10_literature_review.md) reports 69% for that window, season and rule (doc 10, numbers table; not script output).

**D. The contracts as listed.** Source: `nyc_kalshi_contracts.csv`, columns `item`, `value`, `note`. CONFIRMED (computed). Rule text: script output, section 4 (OUTPUT, from Kalshi's public API on 2026-11-28).

| Quantity | Value |
|---|---|
| Daily high events pulled | 1,936, from 2021-08-06 to 2026-11-27 |
| Events with the standard six-market ladder and one winner | 1,408, the first on 2022-12-22; 1,381 fall inside the panel, which ends 2026-10-31 (`nyc_data_inventory.csv`, column `days`) |
| Width of the four brackets | 8F |
| Share of days the high lands outside the four brackets, so a tail market pays | 16.6% |
| Settlement value equals the Central Park daily high in the station record | 99.5% of 1,313 days |
| Correlation of the ladder's centre with the high that occurred | 0.984 |
| Standard deviation of the high around the ladder's centre | 3.1F |
| Standard deviation of the high around the seasonal normal, same days | 8.2F |
| Share of that variance already in the ladder's centre when the market opens | 85% |
| Daily rain markets pulled | 999, from 2021-09-08 to 2026-11-27 |
| Share that settled Yes | 0.398 |
| Result matches the station record under the rule in force | 95.8% of 972 days |
| Markets that paid on a trace-only day (old rule) | 81 |
| Open New York rain markets with a two-sided quote at pull time; median spread | 2; $0.02 |

**E1. Hedge test, daily rain yes/no contract (listed). Before price, fees and liquidity.** Source: `nyc_hedge_daily.csv`, contract `daily rain yes/no`; columns `n_days`, `folds`, `weather_share_of_total` (the full weather model's score), `he_total` with `he_total_lo` and `he_total_hi`, `he_weather` with `he_weather_lo` and `he_weather_hi`, `shortfall_cut`. CONFIRMED (computed). "Folds" is the number of calendar years (or quarters) the leave-one-out fit rests on. "Shortfall cut" is the percent fall in the average shortfall below baseline once the hedge is added.

| Series | Sample | Days | Folds | Full weather model | HE [90%] | Share of the weather-driven part [90%] | Shortfall cut |
|---|---|---|---|---|---|---|---|
| OpenTable, all channels | all days | 722 | 3 years | 10.7% | 6.3% [3.9, 9.4] | 23.7% [16.5, 32.3] | 3.3% |
| OpenTable, all channels | April to October | 493 | 3 years | 10.4% | 9.7% [5.9, 13.4] | 36.7% [27.5, 46.2] | 4.9% |
| OpenTable, all channels | Saturday and Sunday | 186 | 3 years | 4.4% | 9.6% [2.3, 14.7] | 27.8% [18.1, 39.0] | 3.6% |
| OpenTable, online reservations only | all days | 388 | 6 quarters | -18.3% | -0.3% [-1.5, 1.2] | 2.7% [-2.9, 6.6] | 0.5% |
| OpenTable, online reservations only | April to October | 245 | 4 quarters | -19.3% | -0.6% [-2.5, 1.8] | 4.4% [-14.2, 10.2] | 0.1% |
| Google mobility, retail and recreation | all days | 763 | 3 years | 39.4% | 16.4% [13.4, 19.7] | 29.5% [24.0, 41.1] | 8.6% |
| Google mobility, retail and recreation | April to October | 505 | 3 years | 39.2% | 23.2% [17.7, 29.0] | 52.8% [46.3, 59.0] | 14.7% |
| Evening subway entries, dining districts | all days | 1,804 | 7 years | 15.7% | 5.1% [3.2, 6.9] | 27.0% [21.3, 34.3] | 2.1% |
| Evening subway entries, dining districts | April to October | 1,113 | 6 years | 16.7% | 6.8% [3.8, 9.7] | 38.2% [33.7, 42.5] | 3.6% |
| Brooklyn Bridge pedestrians | all days | 589 | 3 years | 30.7% | 13.2% [8.7, 19.0] | 28.4% [21.2, 38.2] | 8.1% |
| NYC Ferry boardings | all days | 2,615 | 10 years | 45.6% | 18.8% [15.9, 21.8] | 39.9% [36.1, 43.7] | 10.4% |
| Subway ridership, citywide | all days | 1,759 | 6 years | 18.6% | 4.9% [3.1, 6.5] | 23.9% [17.7, 35.9] | 2.0% |
| East River bridge bike counts | all days | 3,649 | 14 years | 62.5% | 20.2% [17.2, 23.5] | 31.9% [28.1, 35.9] | 13.1% |

Standard deviation of the daily deviation (column `sd_dev_pct`): OpenTable all channels 10.8% on all days and 9.3% in April to October; OpenTable online reservations only 9.1%. On the farm docs' scale an HE of 6.3% is 0.063. The farm figure quoted for comparison is the PRF Companion's holdout HE of 0.61 ([doc 21](21_prf_companion.md)).

**E2. Hedge test, daily high ladder (listed). Before price, fees and liquidity.** Source: `nyc_hedge_daily.csv`, sample `all` unless stated, contracts `daily high-temp ladder (6 markets)`, `daily rain yes/no (ladder days)` and `rain + high-temp ladder`; columns as in E1. CONFIRMED (computed). Only days with a standard ladder enter, so the test starts on 2022-12-22. Google mobility and Brooklyn Bridge pedestrians end before that date and are not tested.

| Series | Days | Folds | Ladder alone | Rain contract alone, same days | Rain contract plus ladder |
|---|---|---|---|---|---|
| OpenTable, all channels | 284 | 4 quarters | -1.5% [-3.6, 0.6] | 12.2% [7.2, 17.2] | 9.7% [5.3, 14.0] |
| OpenTable, all channels, April to October | 194 | 3 quarters | -6.8% [-12.2, -2.6] | 14.9% [7.7, 20.9] | 9.9% [2.6, 15.5] |
| OpenTable, online reservations only | 379 | 6 quarters | 0.7% [-4.4, 4.3] | -0.5% [-1.5, 0.7] | 0.4% [-4.2, 3.7] |
| Evening subway entries, dining districts | 1,232 | 4 years | 1.9% [0.1, 3.7] | 5.5% [3.2, 7.8] | 6.2% [3.5, 9.1] |
| NYC Ferry boardings | 1,221 | 4 years | 6.3% [3.1, 9.4] | 21.6% [17.9, 25.6] | 24.7% [21.2, 28.4] |
| Subway ridership, citywide | 1,236 | 4 years | 0.3% [-0.9, 1.3] | 4.8% [2.6, 6.9] | 4.4% [1.9, 6.7] |
| East River bridge bike counts | 1,097 | 4 years | 7.7% [3.3, 11.9] | 20.7% [13.7, 28.2] | 25.5% [18.2, 33.1] |

**E3. Hedge test, contracts Kalshi does not list (hypothetical). Before price, fees and liquidity.** Source: `nyc_hedge_daily.csv`, status `hypothetical`, contracts `rain amount contract, 5 rain bins + 4 snowfall bins (not listed)` and `fixed temperature thresholds (not listed)`; columns as in E1. CONFIRMED (computed). The rain-amount contract pays a separate fitted amount in each of five rain bins (from 0.01, 0.10, 0.25, 0.50 and 1.00 inch) and four snowfall bins (from 0.1, 1, 3 and 6 inches). The temperature contract pays at fixed thresholds on the high: 32F, 40F or 50F and below, 85F or 90F and above.

| Series | Sample | Rain amount: HE [90%] | Rain amount: share of the weather-driven part [90%] | Fixed temperature thresholds: HE [90%] |
|---|---|---|---|---|
| OpenTable, all channels | all days | 7.1% [3.4, 12.1] | 69.4% [62.5, 75.3] | 0.8% [-1.7, 2.9] |
| OpenTable, all channels | April to October | 11.8% [5.3, 17.6] | 72.1% [64.4, 80.4] | -2.3% [-4.7, -0.4] |
| OpenTable, online reservations only | all days | -3.6% [-11.8, 2.3] | 41.4% [28.4, 57.9] | -2.0% [-7.0, 2.1] |
| Google mobility, retail and recreation | all days | 38.0% [24.5, 48.5] | 87.2% [77.6, 91.6] | 7.3% [2.8, 10.1] |
| Evening subway entries, dining districts | all days | 12.8% [7.5, 18.0] | 80.9% [75.4, 85.2] | 2.2% [0.6, 3.6] |

**F. Monthly. Before price, fees and liquidity.** Source: `nyc_hedge_monthly.csv`. CONFIRMED (computed). No intervals were computed for either monthly table.

F1, daily deviations and daily hedges summed to calendar months (column `level` = `monthly sums of daily deviations`; months with at least 18 usable days; columns `n_months`, `sd_month_pct`, `he_total`):

| Series | Months | Standard deviation of the monthly mean deviation | Daily rain yes/no (listed) | Rain amount (not listed) | Fixed temperature thresholds (not listed) |
|---|---|---|---|---|---|
| OpenTable, all channels | 26 | 5.05% | 0.5% | 10.8% | 14.0% |
| OpenTable, online reservations only | 14 | 1.81% | 3.7% | 8.3% | 6.3% |
| Google mobility, retail and recreation | 27 | 2.63% | 9.4% | 29.9% | 24.8% |
| Evening subway entries, dining districts | 66 | 3.36% | -2.4% | 3.4% | 7.1% |

F2, the weather-driven month implied by the daily model, for every month since 1991 (column `level` = `model-implied weather month, 1991 on`; columns `months`, `n_months`, `sd_weather_month_pct`, `he_weather_implied`). Cells are the share of the modelled weather-driven month that each contract tracks, leaving one year out. They are not a share of actual monthly covers.

| Series | Months | Standard deviation of the weather-driven month | Strip of daily rain contracts (count of rain days) | Monthly rain ladder, above 1 to 8 inches | Both | Counts of days past fixed temperature thresholds (not listed) |
|---|---|---|---|---|---|---|
| OpenTable, all channels | 430, all months | 0.99% | 16.7% | 25.0% | 27.2% | 57.4% |
| OpenTable, all channels | 252, April to October | 0.77% | 45.0% | 48.5% | 58.7% | 25.0% |
| Evening subway entries, dining districts | 430, all months | 0.94% | 17.3% | 32.4% | 33.4% | 56.8% |
| Evening subway entries, dining districts | 252, April to October | 0.71% | 47.4% | 58.9% | 67.0% | 13.7% |

**G. Payout days against below-baseline days, and the rough cost line.**

| Quantity | Value | Source | Status |
|---|---|---|---|
| OpenTable all channels: days the rain contract pays | 250 of 722 | `nyc_payout_alignment.csv`, sample `all`, shortfall definition "more than 0%", `payout_days`, `n_days` | CONFIRMED (computed) |
| Share of all days with covers below baseline | 50% | same row, `share_days_with_shortfall` | CONFIRMED (computed) |
| Share of payout days with covers at or above baseline | 36% (33% in April to October) | `payout_days_without_shortfall`, samples `all`, `apr_oct` | CONFIRMED (computed) |
| Share of below-baseline days with no payout | 55% (50% in April to October) | `shortfall_days_without_payout` | CONFIRMED (computed) |
| Mean deviation of covers on payout days; on other days | -3.3%; +1.6% | `mean_dev_payout_days_pct`, `mean_dev_other_days_pct` | CONFIRMED (computed) |
| Share of those payout days with under 1 mm of rain between 18:00 and 01:00 | 59% | `payout_days_dry_evening` | CONFIRMED (computed) |
| Cost per $1 contract with the quoted spread: payout frequency 0.398 + taker fee 0.017 + half-spread 0.010 | $0.425, or $1.07 per $1 of expected payout and $1.66 per $1 landing on a below-baseline day | script output, section 5e | OUTPUT; an estimate |
| Same with a half-spread of 0.050 (the $0.10 median spread in [doc 10](../research/10_literature_review.md)) | $0.465, or $1.17 and $1.81 | script output, section 5e | OUTPUT; an estimate |
| Share of rain-day variance already in the day-ahead price | about 42% | 1 - 0.143 / (0.451 x 0.549), from doc 10's numbers table (Brier score 0.143, payout probability 0.451) | ARITHMETIC by the analyst, rechecked; not script output |
| Illustration: a restaurant with $4,100 of sales a day whose sales moved one for one with covers | $192 on a rain day; $357 at 0.5 inch or more | script output, section 5f | OUTPUT; assumptions, not data |

**H. Robustness and data checks.** Source: `nyc_robustness.csv` (columns `variant`, `rain_day_pct`, `rain_day_se`, `heavy_rain_pct`, `he_total_rain_contract`, `weather_share_of_total`), `nyc_checks.csv` and `nyc_effects.csv`. CONFIRMED (computed).

| Quantity | Value |
|---|---|
| OpenTable all channels, rain day, with the baseline 4 / 3 / 6 weeks each side | -4.7 / -4.7 / -4.3 (standard errors 0.7 / 0.7 / 0.8) |
| Same, 0.50 inch or more | -8.7 / -8.7 / -8.7 |
| Same, HE of the daily rain contract | 6.3% / 6.9% / 4.5% |
| Same, full weather model | 10.7% / 8.2% / -78.3% |
| Same, rain day, with 14 or 56 Newey-West lags instead of 28 | -4.7 in both; standard errors 0.7 and 0.6 |
| OpenTable, indoor dining banned, rain day, baseline 4 / 3 / 6 weeks | -13.3 / -12.5 / -13.4 |
| OpenTable base-day check: rain on the base-year day, all channels (`nyc_effects.csv`, role `base_day_check`) | +4.2 [+2.6, +5.9] |
| Same check, indoor dining banned | -4.8 [-10.7, +1.0] |
| Card series: autocorrelation of the recovered weekly change at 7 days (`nyc_checks.csv`) | -0.31 (food and accommodation), -0.28 (retail) |

**I. Reviewer checks.** REVIEWER: computed on 2026-11-28 with the script's own functions, or read from the CSVs saved before the fix, or read from public sources. None of these is in a current CSV.

| Check | Result |
|---|---|
| Rerun before the fix | all 10 CSVs and both figures byte-identical to the analyst's; printed output identical to the notes' appendix on every one of 764 lines except the line that prints the figure paths; 15 seconds |
| Rerun after the fix | two runs gave identical CSVs, figures and printed output. Five CSVs and both figures changed. Point estimates changed only for the two OpenTable series that cross a change of base year |
| OpenTable base year | 2019 for dates in 2020 to 2022; the previous year from 2023 |
| Published change around the first switch | mean -30.1% on 1 to 23 December 2022; mean +77.2% on 3 to 31 January 2023; covers in January 2022 averaged 0.33 of their 2019 level |
| Mean deviation in the two affected months before the fix | -23.3% in December 2022; +24.3% in January 2023 |
| Days the fix drops, OpenTable all channels | 774 usable days before, 722 after: the 40 usable days from 2022-12-04 to 2023-01-28, and 12 nearby days left with fewer than four baseline days |
| Days the fix drops, OpenTable online reservations only | 439 usable days before, 388 after: 42 usable days from 2024-12-04 to 2025-01-28, and 9 nearby days. This removed 5 of the 14 snow days and 8 of the 16 freezing days the series had |
| Headline figures for covers before the fix (from the CSVs saved before it) | rain day -4.1 [-5.7, -2.5]; HE of the daily rain contract 3.5% [1.4, 7.0]; HE of the daily high ladder -3.6% [-7.3, -2.1] |
| Largest monthly mean deviation of covers left after the fix | -20.2%, in January 2022 |
| Other series checked for a break | Evening subway entries across the change of MTA dataset on 2025-01-01: entries in early January to early February over entries in late November to late December were 0.92 that winter, against 0.87 to 0.92 in the three other winters since 2022. No break |
| Fold sizes behind "leave one year out" | OpenTable all channels: 153 usable days in 2021, 285 in 2022, 284 in 2023. Google mobility: 169 in 2020, 327 in 2021, 267 in 2022. Brooklyn Bridge: 72 in 2017, 196 in 2018, 321 in 2019 |
| Outdoor-only sample | 80 usable days in the summer spell and 30 in the winter spell; 29 and 7 rain days; 2 snow days stay in the comparison group. Dropping those 2 days gives a rain-day effect of -13.7 [-23.8, -3.6] on 108 days |
| Ratios behind "three to four times" | -13.3 / -4.7 = 2.8 (all days); -20.4 / -5.6 = 3.6 (April to October); -36.3 / -8.7 = 4.2 (0.50 inch or more, April to October) |
| Where the snow and freezing days fall, OpenTable all channels | Snow: 7 of 11 in January to March 2022 (5 in January), 4 in February and March 2023. Freezing: 13 of 14 in January and February 2022 (10 in January), 1 in February 2023 |
| Indoor-dining ban dates | confirmed from state and city sources: outdoor dining from 2020-06-22, indoor dining back at 25% capacity on 2020-09-30, suspended from 2020-12-14, back at 25% on 2021-02-12; see "Reviewer checks" |

**J. Settings of the method and the run.** Source: constants and default arguments in the script, and its docstring. OUTPUT.

| Setting | Value |
|---|---|
| Baseline | same weekday in the 4 weeks before and after (8 days); at least 4 must be usable |
| OpenTable days dropped at a change of base year | those within 4 weeks of the change, 4 December to 28 January |
| Newey-West lags | 28 days |
| Minimum days for a weather term to be estimated | 5 |
| Bootstrap for hedge intervals | 2,000 resamples of calendar months, seed 473 |
| Business hours | 11:00 to 22:00 local time (11 hours); a day needs at least 20 hourly records |
| Monthly sums | months with at least 18 usable days |
| OpenTable base day | 52 weeks back for each year between the date and its base year: 52, 104 or 156 weeks |
| Kalshi taker fee | 0.07 x p x (1 - p) per contract |
| Evening subway series | entries from 18:00 at 13 station complexes |
| Card series | published as a 7-day average |
| Central Park station in ACIS | 94728; normals from 1991 to 2020 |
| Run time and size | first run about 6 minutes and about 60 MB of downloads; reruns about 15 seconds |

## Data: eleven proxies, none of them sales

Daily restaurant and shop sales in New York are not public. The script uses 11 series from 8 public sources. The analyst ranked them by how close they are to revenue. No result in this document is a sales result.

| Rank | Series | Source | What it counts | Why it is only a proxy | Pandemic-era? |
|---|---|---|---|---|---|
| 1 | Card spending: accommodation and food services; retail excluding grocery | Opportunity Insights Economic Tracker, Affinity Solutions card data for New York City | Dollars spent by cardholders who live in the city | Published only as a 7-day average, so the script can recover only the change from the same weekday a week earlier. Counted where the cardholder lives, so it includes delivery, online and out-of-city spending and leaves out visitors | All of it |
| 2 | OpenTable seated diners, all channels | OpenTable "State of the Industry", city of New York, read from Internet Archive captures | Covers from online, phone and walk-in parties at restaurants that use OpenTable | Covers, not bills. Mostly full-service restaurants with mostly indoor seats. Published as a percent change from the same weekday of a base year, so the base day's own weather and noise are in the number | In part: 2021 and early 2022 |
| 2 | OpenTable, indoor dining banned | same | The same covers on the days when only outdoor seating was legal in the city: 2020-06-22 to 2020-09-29 and 2020-12-14 to 2021-02-11 | 110 usable days in a pandemic, with covers far below their 2019 level | All of it |
| 2 | OpenTable, online reservations only | same | Covers from online reservations, the method OpenTable has used since June 2024 according to the analyst's notes | Leaves out walk-ins and phone bookings | No |
| 3 | Google mobility, retail and recreation | Google COVID-19 Community Mobility Reports, mean of the five boroughs | Visits to restaurants, shops, museums and similar places | Visits, not spending | All of it |
| 4 | Evening subway entries, dining districts | MTA Subway Hourly Ridership | Entries from 18:00 at 13 station complexes in restaurant districts | People, not customers. The stations were chosen by the analyst's judgement (`DINING_COMPLEXES` in the script) | The gap 2020-03-01 to 2021-06-30 is removed |
| 5 | Brooklyn Bridge pedestrians | NYC DOT automated counter | Walkers on the bridge | People out and about, many of them tourists | No |
| 5 | NYC Ferry boardings | NYC Open Data | Boardings | Leisure-heavy waterfront transit | Gap removed |
| 5 | Subway ridership, citywide | MTA daily ridership | All subway trips | Mostly commuting | Starts after the gap |
| 5 | East River bridge bike counts | NYC DOT counters on the Williamsburg and Queensboro bridges | Bicycles | People out and about | Gap removed |

Periods and day counts for each series are in block A. Source addresses, download dates, frequency and licence for every series are in `nyc_data_inventory.csv`.

**Weather and contracts.** Daily high, precipitation and snowfall at Central Park come from the ACIS station record (station 94728), the site both contracts name. Normals use 1991 to 2020. Hourly precipitation at Central Park comes from the Iowa Environmental Mesonet, from 2013. The contracts' rules, every settled New York daily-high ladder and daily rain market, and the quotes open at pull time come from Kalshi's public API.

**Licensing.** OpenTable, Google and Opportunity Insights data are downloaded by the script and are not committed to the repository. OpenTable's data are proprietary, and Google's and Opportunity Insights' are free to use with attribution. The script saves all downloads under `data/raw/nyc/`, which is gitignored. The panel file it writes for the repository, `nyc_daily_weather_activity_panel.csv`, holds only weather and the open-data series (citywide subway, evening subway, ferry, bridge bike counts and Brooklyn Bridge pedestrians). The result CSVs hold estimates for every series but no source data.

**Checked and not used.** Times Square Alliance pedestrian counts (the daily file is on request only), Citi Bike and taxi trips (public daily totals need multi-gigabyte files), Parks beach attendance, the Staten Island Ferry, NYC DOT's pedestrian counters, and outdoor dining permits, which measure exposure and not daily activity. The list with reasons is in script output, section 1.

## Method

**Outcome.** For each series and day, activity is divided by a baseline and 1 is subtracted. The baseline is the mean of the same weekday in the four weeks before and the four weeks after, and at least four of those eight days must be usable. This removes weekday, season and trend without modelling them. Every weather term is filtered the same way, so an effect is identified from weather differences inside a nine-week window.

**Holidays.** Federal holidays and their observed days, 2 January, Valentine's Day, St Patrick's Day, Halloween, Easter and Good Friday, Mother's Day and Father's Day, Super Bowl Sunday, marathon Sunday, the Memorial Day and Labor Day weekends, Wednesday to Sunday of Thanksgiving week, and 24 to 31 December are dropped, both as observations and as baseline days.

**Three kinds of series.**
- The count series (subway, ferry, bridges, Google mobility) are used as described above.
- OpenTable publishes today's covers as a percent change from the same weekday of a base year, 52, 104 or 156 weeks earlier. Weather on that base day moves the published number in the opposite direction. The script adds the base day's weather as a second set of regressors and reads the effect from today's set only. The base-day rain coefficient for the all-channels series has the opposite sign and about the same size as the rain-day effect (block H), which supports the 52-week alignment.
- The card series is a 7-day average. Seven times its one-day change equals today's spending minus spending on the same weekday a week earlier. The script regresses that change, as a share of average daily spending, on the week-over-week change in each weather term. No local baseline is used for this series.

**Changes of base year.** OpenTable's ratio is to 2019 for dates through 2022 and to the previous year from 2023. Its level therefore shifts on 1 January 2023, inside the all-channels series, and on 1 January 2025, inside the online-reservations series. A baseline must not average across such a shift. The script drops every OpenTable day whose baseline window reaches a day of the same series on the other side of a change, both as an observation and as a baseline day. With four weeks each side, that is 4 December to 28 January around each change. No other series has a break of this kind (block I).

**Pandemic.** The period 2020-03-01 to 2021-06-30 is dropped for the subway, ferry and bike series. Card spending and Google mobility exist only in the pandemic. They are used from 2020-06-22 and rely on the local baseline to absorb the recovery. The outdoor-only OpenTable spells are pandemic by definition.

**Models.** Each is an ordinary least-squares regression of the outcome on weather terms, fitted for each series and sample. The CSV column `model` names them:
- `occurrence`: rain day and snow day.
- `amount3` and `amount`: rain in three or five amount bins, plus snow.
- `full_abs`, `full_abs_winter`, `full_anom`: rain and snow bins plus bins of the daily high, or of its departure from normal. The reference bin is 70 to 79F in April to October and 40 to 49F in November to March.
- `cold`: rain day, snow day and a day with a high of 32F or below.
- `lags`: the same day, each of the next three days, and the day before as a placebo.
- `timing`: rain days split by whether any rain fell between 11:00 and 22:00 local time.

Samples are all days, April to October, November to March, weekdays, weekends, and April to October weekends. A term is estimated only if at least five days in the sample have that weather.

**Intervals on effects.** 95%, from Newey-West standard errors with 28 daily lags. These allow for the day-to-day persistence left in the series.

**Hedge test.** The target is the daily deviation from baseline. A hedge is a fixed fraction of a contract bought every day. The fraction is fitted by least squares on the other calendar years (or quarters). The contract's payout enters net of its own same-weekday average over the surrounding eight weeks, which stands in for a fair premium with no loading. HE is then computed on the left-out days. The 90% interval comes from 2,000 resamples of whole calendar months with the fitted hedge held fixed, so it reflects which days were sampled and not the uncertainty in the hedge size. The test is run on 8 of the 11 series. It is not run on the card series or on the outdoor-only spells.

**Contracts tested.** Listed: the daily rain yes/no contract, scored on the station record as "0.01 inch or more of precipitation", so it pays on snow days as the real contract does; and the daily high ladder, using each day's actual strikes and the bracket that won. Not listed (hypothetical): the rain-amount and fixed-temperature contracts defined in block E3.

**Monthly.** Two versions. F1 sums each month's daily deviations and daily hedges. F2 builds a "weather-driven month" for all 430 months since 1991 from the daily model's coefficients and each month's weather relative to 1991 to 2020 averages, and asks how much of it the monthly rain ladder or a count of rain days would track, leaving one year out.

**Timing of payouts.** Block C uses hourly precipitation only. For each day it compares the daily total, which decides the contract, with rain in three clock windows. Kalshi's day runs from midnight to midnight in standard time, so the script totals hours on that day and applies the business-hour windows on the local clock.

**Cost line.** The share of 999 settled New York rain markets that paid, plus Kalshi's taker fee of 0.07 x p x (1 - p) at that share, plus half a spread taken either from the two quotes open at pull time or from doc 10.

## Results

### 1. Ordinary rain: a single-digit day close to revenue, a large one far from it

![Rain-day and heavy-rain effects by series](../figures/nyc_rain_effect_by_series.png)

*Figure 1. Change on a rain day (left) and on a day with 0.5 inch or more (right), for all 11 series, with 95% intervals. Circles are all days and diamonds are April to October weekends. The outdoor-only series has no weekend estimate because it has too few days. No series is sales. Source: `nyc_effects.csv`, models `occurrence` and `amount3`.*

The effect grows as the series moves away from a till (block B1). The two dollar series show nothing distinguishable from zero. The restaurant and visit proxies fall 4% to 5% (covers -4.7% [-6.1, -3.3], visits -4.5% [-5.3, -3.8], evening subway entries -4.2% [-5.2, -3.2]). Ferry boardings, bike counts and Brooklyn Bridge walkers fall by about a quarter (ferry -23.9% [-26.4, -21.4], bike counts -23.9% [-26.1, -21.8], walkers -23.3% [-28.5, -18.1]). The series that react most are the ones that say least about revenue.

For covers the effect is larger in the warm season and on weekends: -5.6% [-7.2, -3.9] in April to October against -2.8% [-5.3, -0.3] in November to March, and -5.3% [-8.1, -2.5] on Saturday and Sunday against -4.3% [-6.0, -2.7] from Monday to Friday. Both pairs of intervals overlap, so neither difference is established.

Changing the baseline to three or six weeks each side gives -4.7% or -4.3% for covers (standard errors 0.7 and 0.8), and changing the Newey-West lag length does not move the estimate (block H).

### 2. Amount against occurrence

In every series with a detectable rain effect, the effect rises with the amount (block B2). For covers, days under 0.10 inch are -0.8% [-2.8, +1.3], not distinguishable from zero, days with 0.10 to 0.49 inch are -4.5% [-6.0, -3.1], and days with 0.50 inch or more are -8.7% [-11.6, -5.8]. Evening subway entries give a similar three numbers: -0.5% [-1.6, +0.6], which is not distinguishable from zero, then -4.3% [-5.4, -3.2] and -9.7% [-11.6, -7.7]. Days with an inch or more were -13.5% [-18.0, -9.0], on 27 days.

Light-rain days are about a third of rain days (74 of 239 for covers). The listed contract pays on them in full, and on these days covers did not move by an amount that can be told from zero.

Online-reservation covers respond only to heavy rain: -3.6% [-5.6, -1.6] at 0.50 inch or more and -7.5% [-11.0, -4.0] at an inch or more (14 days). Card spending shows nothing distinguishable from zero in any bin on all days.

### 3. Rain timing against business hours

Covers fell on rain days when the rain came between 11:00 and 22:00, and did not when it came outside those hours: -6.6% [-8.2, -5.0] on 159 days against +0.1% [-1.8, +2.1] on 73 days (block B3). The same split appears in Google mobility (-6.3% [-7.4, -5.3] against -0.7% [-1.6, +0.2]), in evening subway entries (-6.1% [-7.4, -4.9] against -0.7% [-1.6, +0.3]) and in Brooklyn Bridge walkers (-36.9% [-43.4, -30.4] against -1.4% [-6.3, +3.4]). In all four, rain outside business hours is not distinguishable from zero. Ferry and bike counts fall on both kinds of day, by about a third as much when the rain is outside the window.

The contract does not know the hour. In the hourly record from 2013 (block C) the listed rule would have paid on 1,749 of 4,981 days, 35%. On 35% of those payout days no measurable rain fell between 11:00 and 22:00, on 55% none fell between 17:00 and 22:00, and on 63% under 1 mm fell between 18:00 and 01:00. Only 49% of the rain on payout days fell between 11:00 and 22:00, and the average payout day had 2.4 wet hours out of those 11. Under the rule in force before 2026-07-15, when a trace also paid, the 18:00 to 01:00 share is 70% over the year and 68% for May to September, which is close to the 69% reported by the study in doc 10 for that window and rule.

The error runs one way. Any rain in business hours makes the day a payout day, so the listed contract misses almost none of them (1 day of 1,130). A higher daily threshold trades one error for the other: a contract paying at 0.25 inch or more would still pay on days with dry business hours 18% of the time and would miss 45% of the days with rain in business hours.

### 4. Outdoor-only periods

Indoor dining was banned in New York City from 2020-06-22 to 2020-09-29 and from 2020-12-14 to 2021-02-11, so OpenTable's covers in those spells were seated outdoors. These are the only public data on outdoor seating. They give 110 usable days: 80 in the summer spell and 30 in the winter spell, with 29 and 7 rain days.

The point estimates are 2.8 to 4.2 times the same estimate for all channels in 2021 to 2023 (blocks B1, B2 and I). The ratio should not be quoted: the samples are different years, and the intervals below are too narrow for 29 days (see "Independent check"):

- All days: -13.3% [-24.0, -2.6] against -4.7% [-6.1, -3.3].
- April to October: -20.4% [-28.2, -12.7] against -5.6% [-7.2, -3.9].
- 0.50 inch or more, April to October: -36.3% [-47.9, -24.6] against -8.7% [-12.0, -5.4]. The outdoor-only figure rests on 10 days.

These are ratios of point estimates from two different periods, and the outdoor-only intervals are wide. On Monday to Friday alone the outdoor-only effect is -11.5% [-25.4, +2.3], not distinguishable from zero.

Timing shows the same pattern as in section 3, on fewer days: -19.7% [-28.2, -11.2] with rain in business hours (24 days) and +3.5% [-9.6, +16.6] with rain only outside them (12 days), not distinguishable from zero. Within the summer spell the second figure is -9.4% [-18.8, -0.1] on 7 days, so the clean split does not hold there.

Heat also shows up only in this series. Days with a high of 90F or more were -20.3% [-39.7, -1.0] against days in the 70s, on 17 days. For all channels in 2021 to 2023 the same comparison is -0.1% [-4.9, +4.8], not distinguishable from zero.

This is the strongest sign in the data that outdoor trade is exposed, and it is weak evidence. It comes from one pandemic summer and one winter, with covers far below normal, and the base-day check that works for the other OpenTable series does not show the expected sign here (block H: -4.8% [-10.7, +1.0], not distinguishable from zero). Section 6 adds that covers rebounded over the next three days, by enough that the net loss cannot be told from zero.

### 5. Snow and cold

Snow days are larger than ordinary rain days in every series that has a snow estimate (block B5). In three series the heaviest rain bin is larger still (Brooklyn Bridge walkers, ferry and evening subway). Covers were -13.8% [-21.8, -5.9] on a snow day and Google mobility visits -21.7% [-25.5, -17.8]. The longer series agree at a smaller size: evening subway entries -10.0% [-15.8, -4.3] on 37 snow days and citywide subway ridership -10.2% [-15.8, -4.6] on 36. Online-reservation covers were -8.0% [-14.5, -1.5], on 9 snow days.

A day with a high of 32F or below changed covers by a further -7.1% [-12.7, -1.4] in November to March, with the rain and snow terms in the model, and a day with a high below 32F was -9.5% [-14.7, -4.2] against a day in the 40s. Online-reservation covers were -5.9% [-10.4, -1.4] on freezing days, on 8 days, and evening subway entries -5.5% [-9.4, -1.6].

Snow is the only same-day rain or snow term that is distinguishable from zero in the dollar series on all days (two lagged rain terms are also distinguishable, both positive): card spending on food and accommodation -6.8% [-13.5, -0.1] and on retail -6.0% [-10.2, -1.9], both on 16 snow days. It is not the only weather term. Card spending on food and accommodation changes by +2.4% [+1.2, +3.5] for each 10F the high is above normal, by -9.7% [-13.6, -5.7] on days 15F or more below normal (8 days), and by -4.6% [-9.0, -0.2] on weekend days with 0.50 inch or more (9 days). The analyst's notes say snow is the only weather term that registers in the dollar series. The CSV does not support that wording (block B4).

The OpenTable snow and cold results rest on few days, most of them in one winter. Of the 11 snow days, 7 fall in January to March 2022, and of the 14 freezing days, 13 fall in January and February 2022 (block I). Covers in January 2022 averaged about a third of their 2019 level. The longer subway series are the firmer evidence that snow and cold days are large.

The daily rain contract pays on snow days, because melted snow counts as precipitation. Neither listed New York contract pays on a cold day as such.

### 6. Does lost activity come back?

If diners who stay home on a rain day come the next day instead, a per-day payout would overpay. The `lags` model estimates the same-day effect, the sum over the next three days, and their net (block B6).

For covers over the whole year the next three days sum to +0.9% [-2.0, +3.8], not distinguishable from zero, and the four-day net is -3.5% [-7.3, +0.3], also not distinguishable from zero. Full recovery and no recovery are both inside the interval. In April to October alone the rebound is +0.1% [-2.7, +3.0], not distinguishable from zero, and the net loss is -4.9% [-8.8, -1.0]. Google mobility visits recover +1.8% [+0.5, +3.1] and stay net -3.0% [-4.7, -1.2]. Evening subway entries recover +2.9% [+1.2, +4.6] and their net, -1.5% [-3.5, +0.5], is not distinguishable from zero. Ferry and bike counts show no rebound distinguishable from zero and stay net -21.8% [-25.1, -18.6] and -22.6% [-26.3, -18.9].

The outdoor-only spells show the largest rebound. The same-day effect in this model is -18.0% [-26.7, -9.2]. On the 34 rain days that have three following days in the sample, those days sum to +24.8% [+11.4, +38.2], and the net is +6.8% [-13.2, +26.9], not distinguishable from zero. In the summer spell alone, on 27 rain days, the rebound is +20.0% [+0.1, +40.0] and the net is -4.4% [-26.3, +17.5], again not distinguishable from zero. Only one of the three following days is individually distinguishable from zero (the third, +7.3% [+1.2, +13.4]). These rows are in `nyc_effects.csv` but not in the analyst's headline list; doc R36 quotes them, and the values there match.

The sample calls for a plain caveat. Thirty-four rain days in a pandemic cannot separate "outdoor diners came back when it dried" from "part of each rain day was lost for good". The net interval runs from -13.2% to +26.9%, so both readings fit. The result matters because it bears on the one place the exposure looks large: if outdoor trade is mostly postponed, the insurable loss is much smaller than the same-day effect.

The placebo, the effect of rain tomorrow on activity today, is near zero for every series except Brooklyn Bridge walkers (+7.3% [+1.7, +12.8]). That series' rebound of +19.8% [+11.9, +27.8] should therefore not be trusted.

### 7. Hedge test: the listed daily rain contract

![Hedge effectiveness of the daily rain contract](../figures/nyc_hedge_effectiveness.png)

*Figure 2. Share of each proxy's day-to-day variance that the daily rain yes/no contract removes out of sample (blue, with 90% interval), against the score of the full weather model (grey), on all days, for the eight series with a hedge test. The grey bar is a reference level, not a strict ceiling. Before price, fees and liquidity. Source: `nyc_hedge_daily.csv`.*

All hedge results in this section are before price, fees and liquidity (block E1).

For covers the contract removes 6.3% [3.9, 9.4] of day-to-day variance on all days, 9.7% [5.9, 13.4] in April to October and 9.6% [2.3, 14.7] on weekends. It lowers the average shortfall below baseline by 3.3%. These rest on three calendar years, one of them half a year (block I), so each fit uses about two years of data.

The low numbers have two causes. First, weather explains little of the series. Every weather term together predicts 10.7% of the daily variance of covers out of sample, and 10.4% in April to October. The daily deviation of covers has a standard deviation of 10.8% of a normal day, and most of that is not weather. Second, a yes/no on any rain captures only part of the weather effect: 23.7% [16.5, 32.3] of the weather-driven part over the year and 36.7% [27.5, 46.2] in April to October. That second figure is the one comparable to the farm project's HE, where the PRF Companion reaches 0.61 against a rain-index payout.

The full weather model's score is a reference level and not a bound. On weekends the rain contract alone scores 9.6% against 4.4% for the full model, and for online-reservation covers the full model does worse than nothing out of sample (-18.3%). With a six-week baseline its score for covers turns sharply negative (-78.3%, block H), a sign that the full model overfits three years of data.

Against online-reservation covers the contract's HE is -0.3% [-1.5, 1.2], not distinguishable from zero, on six quarters. Against the proxies further from revenue it is larger: Google mobility 16.4% [13.4, 19.7] (full weather model 39.4%, three calendar years, all pandemic-era), evening subway entries 5.1% [3.2, 6.9] (full weather model 15.7%, seven years), ferry 18.8% [15.9, 21.8] and bike counts 20.2% [17.2, 23.5].

### 8. Hedge test: the listed daily high ladder

Before price, fees and liquidity (block E2). The ladder exists in its standard form only from 2022-12-22, so this test covers four years at most and, for OpenTable all channels, the 284 usable days of 2023 scored leaving one quarter out.

The ladder hedges none of the restaurant proxies. OpenTable all channels: -1.5% [-3.6, 0.6], not distinguishable from zero. In April to October alone it is -6.8% [-12.2, -2.6] on 194 days and three quarters, so there the fitted position added variance out of sample. Online-reservation covers: 0.7% [-4.4, 4.3], not distinguishable from zero. Evening subway entries: 1.9% [0.1, 3.7], distinguishable from zero but small. Adding the ladder to the rain contract does not help either: for covers the pair scores 9.7% [5.3, 14.0] against 12.2% [7.2, 17.2] for the rain contract alone on the same days. The people-outdoors series reach 6% to 8% (ferry 6.3% [3.1, 9.4], bike counts 7.7% [3.3, 11.9]).

The reason is in the contract's design (block D). Kalshi re-centres the six markets on the forecast every day. Across 1,408 ladders the centre correlates 0.984 with the high that then occurred. The high lands 3.1F (one standard deviation) from the centre, while it sits 8.2F from the seasonal normal on the same days, so 85% of the variance a business is exposed to is already in the strikes when the market opens. A tail market pays on 16.6% of days. The ladder pays on forecast error. It does not pay on a cold day or a hot day.

### 9. Hedge test: contracts Kalshi does not list

Before price, fees and liquidity (block E3). These are hypothetical payouts scored the same way, to see what shape would track the proxies.

A contract that pays by rain-amount bin has HE 7.1% [3.4, 12.1] against the series, where the listed yes/no contract has 6.3% [3.9, 9.4]. Those two intervals overlap almost entirely, so the data do not show the amount contract doing better on covers. The "share of the weather-driven part" columns in blocks E1 and E3 (69.4% against 23.7%) should not be read as evidence that it does: the amount contract's nine levels are a subset of the model that defines the target, so it scores high whether or not amount matters ("Independent check", item 1). In April to October it reaches 11.8% [5.3, 17.6] and 72.1% [64.4, 80.4]. For evening subway entries it tracks 80.9% [75.4, 85.2] of the weather-driven part. The gain comes from paying nothing on light-rain days and more on heavy ones, which is what section 2 measured. This contract has nine fitted payout levels against one for the yes/no contract, so it has more room to overfit; for online-reservation covers its HE is -3.6% [-11.8, 2.3], not distinguishable from zero.

Fixed temperature thresholds do not hedge covers at the daily level: 0.8% [-1.7, 2.9], not distinguishable from zero. They do better for the visit and subway series (Google mobility 7.3% [2.8, 10.1], evening subway entries 2.2% [0.6, 3.6]).

No hypothetical contract was tested with a time-of-day window, which is the other shape the effect sizes point to.

### 10. Monthly

Before price, fees and liquidity (block F). Neither monthly table has intervals.

Summed to calendar months, the daily rain contract removed none of the month-to-month deviation of covers: HE 0.5% on 26 months. For online-reservation covers it is 3.7% on 14 months and for evening subway entries -2.4% on 66 months. No interval was computed, so none of these can be said to differ from zero. The local baseline also absorbs part of a persistently wet or cold month, which makes this version conservative. The covers series is also noisier from month to month than the others for reasons that are not weather: the standard deviation of its monthly mean deviation is 5.05% against 1.81% for the online-reservation series, and its largest month is January 2022 at -20.2% (block I).

The second version asks a different question: how large is the weather-driven part of a month, and which contracts follow it? Applying the daily model to every month since 1991, weather moves a month's covers by 0.99% (one standard deviation) over all months and by 0.77% in April to October. In April to October the monthly rain ladder tracks 48.5% of that modelled swing and a strip of daily rain contracts 45.0%. Over the whole year they track 25.0% and 16.7%, because much of the weather-driven month is then cold days: counts of days past fixed temperature thresholds, which Kalshi does not list, track 57.4%. These shares are of the model's weather-driven month, not of actual monthly covers, and the model behind them has the weaknesses listed in Limits, item 10.

The reading is that even a contract that followed the weather-driven month perfectly would be insuring a swing of about 1% of a month's covers for the average reservation restaurant.

### 11. Payout days against bad days, and a rough cost line

On the 250 days the rain contract would have paid in the covers sample, covers were at or above baseline on 36% (33% in April to October), against 50% of all days (block G). Covers averaged -3.3% on payout days and +1.6% on other days; these are simple means and have no interval. So a payout day is more likely to be a below-baseline day than an ordinary day is, but not by much, and 55% of below-baseline days had no payout. On 59% of those payout days under 1 mm of rain fell between 18:00 and 01:00.

**The cost line is an estimate and is not part of the hedge test.** Per $1 contract: a payout frequency of 0.398, a taker fee of 0.017 and a half-spread of 0.010 (from the two New York rain quotes open when the data were pulled) or 0.050 (half the $0.10 median spread reported in doc 10). That is $0.425 to $0.465 per contract, or $1.07 to $1.17 paid per $1 of expected payout, and $1.66 to $1.81 per $1 of payout that lands on a day when covers were below baseline. Three cautions apply. The 0.398 pools markets settled under both trace rules, and the station record under the current rule gives 35% (block C). The fee is evaluated at the average price, not day by day. And the line leaves out the largest cost, which is that the market opens the day before and its price already holds the forecast. The analyst's arithmetic on doc 10's figures puts about 42% of rain-day variance in the price before a buyer can act; that number is not script output. The line also ignores order-book depth, which R36 measures, and collateral, which R35 prices.

**One dollar illustration, on assumptions and not data.** A restaurant with $4,100 of sales on an average day, whose sales moved one for one with OpenTable covers, would lose about $192 on a rain day and about $357 on a day with 0.5 inch or more. Covers are not sales, and the citywide average is mostly indoor seats.

## Limits

1. **An error in the baseline was found in checking and fixed in the script on 2026-11-28**: the same-weekday baseline had averaged across OpenTable's change of base year on 1 January 2023, and dropping the days around each change moved the three headline figures for covers from -4.1% [-5.7, -2.5] to -4.7% [-6.1, -3.3] for a rain day, from 3.5% [1.4, 7.0] to 6.3% [3.9, 9.4] for the HE of the daily rain contract, and from -3.6% [-7.3, -2.1] to -1.5% [-3.6, 0.6], which is not distinguishable from zero, for the HE of the daily high ladder.
2. **The fix costs winter days.** The all-channels series loses 52 usable days around 1 January 2023 and the online-reservations series loses 51 around 1 January 2025 (block I). The online-reservations winter results now rest on 9 snow days and 8 freezing days.
3. **Nothing is measured on sales.** Whether any proxy moves one for one with revenue cannot be tested with public data. The dollar series is closest in units and furthest from the venue.
4. **Several results rest on pandemic-era data or on few days.** Card spending, Google mobility and the outdoor-only spells are entirely pandemic-era. The outdoor-only results rest on 36 rain days, the heavy-rain figure on 10, the heat figure on 17 and the recovery figure on 34. The OpenTable snow and cold results rest on 11 and 14 days, most of them in early 2022, when covers were depressed and the baseline follows them poorly: the mean deviation for January 2022 is -20.2%.
5. **The hedge test is idealized.** The buyer takes any fraction of a contract daily, at a premium equal to the contract's local average payout, with no spread, fee, position limit, thin book or collateral. The real price is set the day before from the forecast. Intervals hold the fitted hedge fixed.
6. **No hedge test was run where the exposure looks largest.** The outdoor-only spells and the card series are not in the hedge test, and no contract with a time-of-day window was tested.
7. **Leave one year out is a weak test with three years.** The OpenTable, Google mobility and Brooklyn Bridge results each rest on three calendar years, one of them partial. OpenTable online-only and the ladder test for covers are scored by quarter.
8. **OpenTable's ratio adds noise the hedge cannot reach.** The target includes the base-year day's own noise. The analyst's inference is that if that noise is as large as today's, the HE against today's covers alone is about twice the reported figure. The share of the weather-driven part is not affected. This was not computed.
9. **Days with rare weather stay in the comparison group.** A term with fewer than five days in a sample is left out of the model, and its days are then compared as if dry. For the outdoor-only spells this puts 2 snow days in the comparison group; dropping them moves the rain-day effect from -13.3% [-24.0, -2.6] to -13.7% [-23.8, -3.6] (block I).
10. **The monthly model is rough.** It applies the all-year fit of the daily model, which the script itself warns should not be read across seasons, and terms that could not be estimated enter as zero. For covers every snow day of 1 inch or more therefore has no effect in the modelled month.
11. **Central Park stands for the whole city**, business hours are taken as 11:00 to 22:00 for every business, and each hourly value is assigned to the hour starting at its timestamp, which may be off by up to an hour.
12. **The card series rests on an inversion that is supported but not documented.** The 7-day-difference identity assumes a trailing average dated at the window's end. The recovered changes have an autocorrelation of -0.31 and -0.28 at seven days, against -0.5 for independent days, which is consistent with it. The file is also described as seasonally adjusted, and how that adjustment is made was not checked.
13. **Effects are linear in percent of a normal day**, so a few intervals on the people-counting series extend below -100%.

## Reviewer checks

A second reviewer checked the analysis on 2026-11-28, fixed the script, and then wrote this document from the corrected output. These checks are not produced by the script.

- **Rerun before the fix.** The script was rerun from the cached downloads with its outputs redirected to a scratch folder. All 10 CSVs and both figures came out byte-identical to the analyst's files, and the printed output matched the appendix of the analyst's notes on all 764 lines except the one that prints the figure paths. The run took 15 seconds. Every headline number in the notes was in the CSV and column the notes name, or in the printed output for the cost line.
- **The error.** OpenTable's pages compare dates through 2022 with 2019 and dates in 2023 with 2022. The script handled the base day's weather correctly, but its baseline averaged the same weekday four weeks either side, and across 1 January 2023 that window mixed ratios to 2019 with ratios to 2022. The published change averages -30.1% on 1 to 23 December 2022 and +77.2% on 3 to 31 January 2023, because covers in January 2022, the new base month, averaged about a third of their 2019 level. The 40 usable days from 2022-12-04 to 2023-01-28 were therefore measured against a baseline on the wrong scale: their mean deviation was -23.3% in December 2022 and +24.3% in January 2023. This was noise with no connection to weather. It inflated the variance the hedge is scored against and widened the winter intervals.
- **The fix.** The script now drops OpenTable days whose baseline window reaches across a change of base year (Method, "Changes of base year"). Dropping was chosen over a one-sided baseline because the ratio falls steeply through January and February 2023 and a one-sided mean does not follow it. The same rule applies to the online-reservations series at 1 January 2025. No other series has such a break. The evening subway series was checked across its change of MTA dataset and shows none (block I).
- **What the fix changed.** For covers on all days: 774 usable days became 722; the rain-day effect went from -4.1% [-5.7, -2.5] to -4.7% [-6.1, -3.3]; the HE of the daily rain contract from 3.5% [1.4, 7.0] to 6.3% [3.9, 9.4]; the HE of the daily high ladder from -3.6% [-7.3, -2.1] to -1.5% [-3.6, 0.6], which is now not distinguishable from zero. The November to March rain-day effect became distinguishable from zero. The April to October results did not change, because no dropped day falls in those months. The other nine series kept their estimates. Their hedge intervals moved by small amounts, because all hedge intervals share one stream of random draws.
- **Labels corrected in the script at the same time.** The hypothetical rain-amount contract was labelled "0.25 in steps" and is five uneven rain bins plus four snowfall bins. The header of the monthly model said it used the seasonal temperature coefficients; it uses the all-year fit and sets unestimated terms to zero. The hedge-test header said leave one year out for every row; the `folds` column shows which rows are scored by quarter. The full weather model's score was called a ceiling; it is a reference level.
- **Rerun after the fix.** Two runs with the repository paths gave identical CSVs, figures and printed output. Every table cell and every interval in this document was then checked by script against the regenerated CSVs.
- **Figures.** Figure 1 shows the rain-day and heavy-rain effects with 95% intervals for all 11 series, and Figure 2 shows the daily rain contract's HE against the full weather model's score for the 8 hedge-tested series. Both match the CSV values.
- **Indoor-dining ban dates.** The analyst flagged these as from memory. They are confirmed. Outdoor dining began when the city entered Phase Two on 2020-06-22 (NYC Comptroller, 2020-08-03), and the city entered Phase Three on 2020-07-06 "without indoor dining" (Governor's office). Indoor dining resumed at 25% capacity on 2020-09-30 (Governor's office, 2020-09-09), was suspended from 2020-12-14 (Governor's office, 2020-12-11) and reopened on 2021-02-12 (Governor's office, 2021-02-08). The periods in the script, which end on the day before each reopening, are right. Links are under Sources.
- **Where the analyst's notes differ from this document.** The notes carry a banner saying their figures predate the fix. Beyond the numbers, four statements in them are not supported by the output:
  1. The notes say snow is the only weather term that registers in the dollar series. In `nyc_effects.csv` several temperature terms and weekend heavy rain also do (section 5).
  2. The notes describe both cold results as "high 32F or below". The 14-day term is 32F or below; the 12-day bin compared with the 40s is below 32F.
  3. The notes say outdoor-only seating multiplied the rain effect by three to five. Like-for-like ratios are 2.8 to 4.2 (block I).
  4. The notes count 1,408 ladder days from 2022-12-22. That count runs to 2026-11-27; 1,381 fall inside the panel.
- **Not checked.** The contents of the raw downloads against their sources; OpenTable's June 2024 change of method.

## What a proper follow-up needs

1. **Venue data.** Daily, and better hourly, sales from a point-of-sale or reservation partner, by venue, flagged for outdoor seats, covered patio and walk-in share. A few dozen venues over two outdoor seasons would settle the outdoor exposure (section 4), the walk-in inference and the recovery question (section 6). Nothing public can.
2. **A hedge test where the exposure is largest:** the outdoor-only spells and the card series.
3. **Day-ahead prices.** Hourly price history for the New York rain and daily-high markets from Kalshi's API, to redo the hedge test net of price and to measure how much of each payout is a forecast surprise.
4. **A window contract.** Price a payout on rain amount between set hours from the hourly record, test it against the proxies, and find out who would write it. R36 describes the season-long count contracts Kalshi listed in November 2026, which are the nearest listed shape and were not tested here.
5. **Hourly activity.** The MTA hourly file and the hourly rain file already allow an hour-by-hour version of the evening subway series. It was not built.
6. **A second city**, to see whether the amount and timing results travel.
7. **A longer OpenTable history** on one method and one base year. The series splits into three periods with different methods, changes base year twice, and the last archived capture ends on 2025-05-24 because OpenTable's live page refused scripted requests.

## Reproduce

On Windows:

```
.venv\Scripts\python.exe -I scripts\run_nyc_weather_activity.py
```

On macOS or Linux:

```
.venv/bin/python -I scripts/run_nyc_weather_activity.py
```

The first run downloads about 60 MB and takes about 6 minutes; it needs internet, including the Internet Archive for OpenTable. Reruns use the files saved under `data/raw/nyc/` and take about 15 seconds. `--offline` uses only saved files. `--refresh` downloads everything again, which changes the open-quote snapshot and so the first row of the cost line. Other flags: `--end`, `--only`, `--baseline-weeks`, `--hac-lags`, `--n-boot`, `--seed`, `--no-figures`, `--out-dir`. The script prints every table in this document's source list and rewrites the ten CSVs and two figures. It edits no doc.

## Unverified claims and open questions

- A teammate's parallel draft (doc 25, unmerged branch `research/expansion-options`, 2026-11-20) has its own estimate of rain against OpenTable seated diners: -4.4% (95% interval 3.3% to 5.5%) at 0.10 inch or more, and -6.5% for dinner-hour rain. This analysis was done without it and the two have not been reconciled; [R36](../research/36_outdoor_business_weather_cover.md) says more under its open questions.
- That the proxies move with revenue at all. This is the analysis's first assumption.
- OpenTable's method: that "the same day of the same week" means 52 weeks back per year (supported by the base-day check and by the pattern around Valentine's Day in `nyc_checks.csv`, not stated by OpenTable in those words), and that every 2024 figure is on the online-reservations-only method.
- The trace rule change date of 2026-07-15 is taken from doc 10 and was not checked against Kalshi here.
- The "about twice" understatement of HE from base-year noise (Limits, item 8) and the 42% figure for the forecast already in the price are the analyst's inferences, not script output.
- How the card series is seasonally adjusted.
- The licence terms of the NYC and New York State open-data portals were not read in full by the analyst.
- Whether the outdoor-only rebound is real recovery (section 6).
- The fix to the script and the reviewer's figures in block I were made by one person on 2026-11-28 and have not been checked by anyone else.

## Sources

- Script, CSVs and notes: listed at the top of this document. Source addresses for every data series: `data/processed/nyc_data_inventory.csv`, column `url`.
- Kalshi public API, series `KXHIGHNY`, `KXRAIN`, `KXRAINNYC`, `KXRAINNYCM`: https://api.elections.kalshi.com/trade-api/v2 (pulled 2026-11-28).
- Doc 10 figures used in the cost line: [10_literature_review.md](../research/10_literature_review.md), numbers table.
- Indoor-dining dates (read 2026-11-28):
  - NYC Comptroller, "New York by the Numbers" No. 12, 2020-08-03 (outdoor seating allowed since Phase Two began on June 22): https://comptroller.nyc.gov/newsroom/new-york-by-the-numbers-weekly-economic-and-fiscal-outlook-no-12-august-3-2020/
  - New York Governor's office, 2020-07-06 (Phase Three "without indoor dining"): https://www.governor.ny.gov/news/video-photos-audio-rush-transcript-governor-cuomo-announces-new-york-city-enters-phase-iii
  - New York Governor's office, 2020-09-09 (indoor dining resumes September 30 at 25%): https://www.governor.ny.gov/news/governor-cuomo-announces-indoor-dining-new-york-city-allowed-resume-beginning-september-30-25
  - New York Governor's office, 2020-12-11 (indoor dining suspended from Monday, December 14): https://www.governor.ny.gov/news/governor-cuomo-announces-updated-zone-metrics-hospital-directives-and-business-guidelines
  - New York Governor's office, 2021-02-08 (indoor dining reopens February 12 at 25%): https://www.governor.ny.gov/news/governor-cuomo-announces-new-york-city-indoor-dining-can-reopen-early-february-12
