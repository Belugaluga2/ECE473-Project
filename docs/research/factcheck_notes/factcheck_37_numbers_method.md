# Fact-check of doc 37 (NYC weather and activity) and its quotes in doc 36

Checked 2026-11-29 against the committed files at commit `fdf0342`. Nothing in the repository was modified.
Code is in this directory as `factcheck_37_*.py`; each script's printed output is saved as `factcheck_37_out_*.txt`.

## 0. What could and could not be recomputed

The committed panel (`nyc_daily_weather_activity_panel.csv`) holds weather, the holiday flag and five open series:
citywide subway, evening subway entries, ferry, bridge bikes, Brooklyn Bridge walkers. OpenTable, card spending and
Google mobility are not in it, and `data/raw/nyc/` is empty.

| Headline number | Matches the CSV | Recomputed from the panel with my own code |
|---|---|---|
| Any rain -4.7% [-6.1, -3.3]; light rain -0.8%; 0.5 inch -8.7%; 1 inch -13.5%; rain 11:00-22:00 -6.6%; outside +0.1%; snow day -13.8% | yes | no (OpenTable not committed) |
| 239 rain days of 722; 74 / 95 / 70 by amount; 27 at 1 inch; 11 snow days; 159 and 73 of 704 timing days; 250 payout days; folds 153 / 285 / 284 | yes | yes, all 32 OpenTable day counts I tried, exactly, from the calendar rules and panel weather (`factcheck_37_otcal.py`) |
| Outdoor-only summer 2020 -20.4% [-28.2, -12.7] on 29 days | yes | no. Calendar rules alone give 82 usable days and 30 rain days; the doc has 80 and 29 (see Part 3, item 2) |
| Card spending on food -1.0% [-3.1, +1.0] | yes | no (not committed) |
| Daily rain contract HE 0.063 [0.039, 0.094]; 0.097 April-October | yes | no for covers. Yes for the five open series, exactly |
| Daily high ladder HE -0.015 [-0.036, 0.006] | yes | no (covers and the Kalshi ladder columns are not in the panel) |
| Rain-amount contract 69% of the weather-driven part against 24% | yes | no for covers. I reproduced the metric exactly for evening subway and tested it (Part 3, item 1) |
| 4,981 timing days; 1,749 payout days; 35% with no rain 11:00-22:00 | yes | yes, exactly |
| 55% with no rain 17:00-22:00 | yes | no (the 17:00-22:00 column is not in the panel) |

## 1. Part 1: table check

Result: about 2,000 numbers compared across the two docs. No number disagrees with the committed CSVs. Seven prose or
label problems were found; none changes a headline number.

### 1a. Doc 37 numbers table

| Block | Compared | Result |
|---|---|---|
| A | 44 values (rank, usable days, rain days, snow days) by script; 11 periods against `nyc_data_inventory.csv` by hand | all match. Periods of the three OpenTable series and the card start date come from script output and cannot be checked |
| B1 | 22 cells, 110 numbers, plus 5 cells in the "Other samples" line | all match |
| B2 | 33 cells, 132 numbers, plus 4 cells below the table | all match |
| B3 | 22 cells, 88 numbers, plus 4 cells and the two `n_obs` (704, 108) | all match |
| B4 | 9 rows, 36 numbers | all match |
| B5 | 20 cells, 80 numbers | all match |
| B6 | 11 rows, 143 numbers, plus 3 single-day cells | all match (label problem, row 3 below) |
| C | 5 rows, 35 numbers, plus 12 in the text below | all match |
| D | 16 rows, 25 numbers | all match |
| E1 | 13 rows, 130 numbers, plus 3 standard deviations | all match |
| E2 | 7 rows, 77 numbers | all match |
| E3 | 5 rows, 45 numbers | all match |
| F1, F2 | 8 rows, 44 numbers | all match |
| G | 10 rows, 22 numbers; cost arithmetic redone (0.398 + 0.017 + 0.010 = 0.425; 1.07; 1.66; 0.465; 1.17; 1.81; 42%; $192; $357) | all match |
| H | 9 rows, 24 numbers | all match |
| I | 15 rows, reviewer-only, in no CSV | see 1c |
| J | 13 settings against the script's constants | all match |

Script check: 418 table cells, 0 mismatches (`factcheck_37_out_tables.txt`). Rounding was checked by formatting the
CSV value the way the doc prints it; no value rounds the wrong way.

### 1b. Doc 37 prose (short answer, key findings, results, limits, reviewer checks)

184 value-and-interval triples (552 numbers) were matched by script and their context read line by line. 176 are in
the CSVs under the series, model, sample and term the sentence names. The other 8 are not in any current CSV by
design: 6 pre-fix values (they match the analyst's notes, lines 21, 30, 31), the reviewer's -13.7 [-23.8, -3.6], and
the quote from doc 25. About 90 further scalar claims (day counts, shares, ratios, dollars) were checked by hand.

### 1c. Block I (reviewer checks)

| Item | Status |
|---|---|
| Fold sizes, OpenTable 153 / 285 / 284 | confirmed from calendar rules and panel weather |
| Fold sizes, Brooklyn Bridge 72 / 196 / 321 | confirmed from the panel |
| Fold sizes, Google mobility 169 / 327 / 267 | sums to 763; not checkable |
| Snow days: 7 of 11 in January-March 2022 (5 in January), 4 in February-March 2023 | confirmed from panel weather |
| Freezing days: 13 of 14 in January-February 2022, 1 in February 2023 | consistent (15 candidate days, 14 used) |
| 774 to 722 and 439 to 388 usable days; 40 + 12 and 42 + 9 | arithmetic consistent; 722 and 388 confirmed |
| Ratios 2.8, 3.6, 4.2 | arithmetic correct |
| Pre-fix headline values | match the analyst's notes |
| -30.1%, +77.2%, -23.3%, +24.3%, -20.2%, 0.92, byte-identical reruns | not checkable from committed files |

### 1d. Doc 36 (sections C and D, Detail 3 and 4, short answer, key findings)

64 triples by script plus about 60 scalars by hand. Every number matches doc 37 and the CSVs, including the ten HE
values printed to three decimals (0.063 [0.039, 0.094], 0.097 [0.059, 0.134], 0.096 [0.023, 0.147], 0.237, 0.367,
-0.003, 0.164, 0.051, -0.015 [-0.036, 0.006], 0.071 [0.034, 0.121]) and the May-September row 34% / 53% / 60%.

### 1e. Mismatches (all prose or labels)

| # | Doc, line | Claim | What the CSV says | CSV, column |
|---|---|---|---|---|
| 1 | 37, L445 | "Snow days are the largest effects in every series" | False for three series. Brooklyn Bridge: 0.5 inch or more -53.4 against snow day -38.9. Ferry: -41.1 against -27.4. Evening subway: 1 inch or more -13.9 against -10.0. The outdoor-only series has no snow estimate. True only against the any-rain term | `nyc_effects.csv`, `pct`; models `amount3`, `amount`, `occurrence` |
| 2 | 37, L449; 36, L81 and L522 | "Snow is the only rain or snow term that is distinguishable from zero in the dollar series on all days" | Two lagged rain terms are: card food, two days after rain, +2.3 [+0.4, +4.2]; card retail, one day after rain, +2.4 [+0.5, +4.4]. True for same-day terms only | `nyc_effects.csv`, model `lags`, sample `all`, terms `rain_day_lag2`, `rain_day_lag1` |
| 3 | 37, L155, L37, L461 | The B6 count is "the rain days that have all three following days in the sample" (229, 34, 577 ...) | The number is the smallest of four day counts: sample days that fall 0, 1, 2 or 3 days after a rain day. For evening subway that is 577; rain days whose next three days are all in the sample number 490 | `nyc_effects.csv`, `n_term_days` of the summed terms |
| 4 | 37, L423; 36, L575 | The listed contract "misses none" of the days with rain 11:00-22:00; "zero by construction" | 1 day of 1,130 is missed (0.09%); zero under the old rule | `nyc_rain_timing.csv`, `bh_rain_days_without_payout` |
| 5 | 36, L205, L207 | "Weather ceiling", "(ceiling 0.394)", "(ceiling 0.157)" | Doc 37 (L25, L543) says this label was corrected to "reference level, not a bound". On weekends the rain contract scores 0.096 against 0.044 for the full model | `nyc_hedge_daily.csv`, `weather_share_of_total`, `he_total` |
| 6 | 36, L484 (heading) | "about -20% when seating was outdoor only" | -20.4 is the summer 2020 subsample. All outdoor-only days: -13.3 [-24.0, -2.6] | `nyc_effects.csv`, `occurrence`, samples `apr_oct` and `all` |
| 7 | 37, title, L30, L403 | "restaurant proxies" fall 4% to 5% | True for three series (-4.7, -4.5, -4.2). Two other restaurant series do not: online-reservation covers -1.2 [-3.3, +1.0], card spending on food -1.0 [-3.1, +1.0]. The body says so; the title does not | `nyc_effects.csv`, `occurrence`, `all` |

## 2. Part 2: independent recomputation

Own code, pandas and numpy only. Inference two ways: my own Newey-West (Bartlett, 28 lags, calendar time) and a
calendar-month block bootstrap that refits the model. An independently written holiday list agrees with the panel's
flag on all 489 days.

Three estimators:

- **A**: the doc's specification rewritten from the Method section (same-weekday baseline four weeks each side,
  weather filtered the same way).
- **B**: a different one. The baseline uses only dry same-weekday neighbours, so no rain or snow day enters it; the
  effect is the mean deviation on rain days minus that on dry days; intervals from the block bootstrap.
- **FE**: extra check (a), below.

"Pass" means my point estimate lies inside the doc's interval.

| Series | Statistic | Doc | A (my code) | B (dry baseline) | Verdict |
|---|---|---|---|---|---|
| Evening subway | any rain | -4.22 [-5.23, -3.21] | -4.22 [-5.23, -3.21] | -4.26 [-5.32, -3.20] | pass; 0.04 apart |
| Evening subway | 0.5 inch or more | -9.65 [-11.64, -7.66] | -9.65 [-11.64, -7.66] | -10.07 [-12.01, -7.98] | pass; 0.4 apart |
| Evening subway | HE, yes/no payout | 0.0507 [0.032, 0.069] | 0.0507 [0.032, 0.070] | n/a | pass; identical |
| Citywide subway | any rain | -2.69 [-3.38, -2.00] | -2.69 [-3.38, -2.00] | -2.73 [-3.49, -1.97] | pass; 0.04 apart |
| Citywide subway | 0.5 inch or more | -5.63 [-6.98, -4.28] | -5.63 [-6.98, -4.28] | -5.95 [-7.48, -4.45] | pass; 0.3 apart |
| Citywide subway | HE | 0.0485 [0.031, 0.065] | 0.0485 [0.030, 0.066] | n/a | pass; identical |
| Brooklyn Bridge walkers | any rain | -23.30 [-28.55, -18.06] | -23.30 [-28.55, -18.06] | -21.63 [-25.99, -17.39] | pass; 1.7 apart |
| Brooklyn Bridge walkers | 0.5 inch or more | -53.42 [-62.75, -44.09] | -53.42 [-62.75, -44.09] | -44.53 [-52.72, -37.42] | pass, barely; 8.9 apart |
| Brooklyn Bridge walkers | HE | 0.1318 [0.087, 0.190] | 0.1318 [0.090, 0.188] | n/a | pass; identical |
| Ferry | any rain | -23.89 [-26.43, -21.36] | -23.89 [-26.43, -21.36] | -21.59 [-24.19, -19.16] | pass, barely; 2.3 apart |
| Ferry | 0.5 inch or more | -41.12 [-45.05, -37.19] | -41.12 [-45.05, -37.19] | -36.97 [-40.47, -33.40] | A pass; B fail by 0.2 |
| Ferry | HE | 0.1878 [0.159, 0.218] | 0.1878 [0.161, 0.216] | n/a | pass; identical |
| Bridge bikes | any rain | -23.92 [-26.08, -21.77] | -23.92 [-26.08, -21.77] | -21.06 [-23.48, -18.01] | A pass; B fail by 0.7 |
| Bridge bikes | 0.5 inch or more | -44.39 [-47.89, -40.89] | -44.39 [-47.89, -40.89] | -40.35 [-43.37, -37.55] | A pass; B fail by 0.5 |
| Bridge bikes | HE | 0.2018 [0.172, 0.235] | 0.2018 [0.173, 0.233] | n/a | pass; identical |

Reading:

- Estimator A reproduces the committed CSV to every printed digit for all five series: effects, Newey-West
  intervals, usable-day and rain-day counts, snow-day and light-rain cells, and HE. The script does what the Method
  section says, and the CSVs follow from the committed panel.
- Estimator B agrees for the two small-effect series to 0.04 points. For the three large-effect series the doc's
  figure is 2 to 3 points (about 10%) larger in size than the drop against a dry day. The cause is that the doc's
  baseline is a normal day that includes its usual share of rain days. For an effect near -5%, such as covers, this
  is worth about 0.1 point.
- B is sensitive to how many dry neighbours it requires. With at least three (which drops about 8% of days, those in
  wet spells) evening subway is -3.78 and citywide subway -2.51, both still inside the doc's intervals.

**Extra (a): day-of-week and month-by-year fixed effects, log outcome, no local baseline, errors clustered by month.**

| Series | Any rain, FE | Doc | 0.5 inch or more, FE | Doc |
|---|---|---|---|---|
| Evening subway | -4.40 [-5.41, -3.39] | -4.22 | -10.16 [-12.03, -8.25] | -9.65 |
| Citywide subway | -3.11 [-3.83, -2.38] | -2.69 | -6.22 [-7.51, -4.92] | -5.63 |
| Brooklyn Bridge walkers | -28.07 [-32.94, -22.84] | -23.30 | -51.58 [-60.07, -41.29] | -53.42 |
| Ferry | -24.28 [-26.73, -21.75] | -23.89 | -41.35 [-45.18, -37.25] | -41.12 |
| Bridge bikes | -24.34 [-26.30, -22.33] | -23.92 | -43.06 [-46.06, -39.89] | -44.39 |

All ten point estimates fall inside the doc's intervals. The rain effect does not depend on the local-baseline device.
One difference: light rain under 0.1 inch is distinguishable from zero for Brooklyn Bridge walkers under FE
(-8.4 [-14.2, -2.2]) where the doc has -4.6 [-11.6, +2.5].

**Extra (b): weekday against weekend.** These rows are in `nyc_effects.csv`; the doc prints the split only for covers.

| Series | Monday to Friday | Saturday and Sunday |
|---|---|---|
| Evening subway | -3.65 [-4.60, -2.70] | -5.77 [-8.16, -3.37] |
| Citywide subway | -1.77 [-2.49, -1.04] | -5.16 [-6.42, -3.89] |
| Brooklyn Bridge walkers | -22.57 [-28.46, -16.68] | -25.17 [-33.63, -16.72] |
| Ferry | -19.30 [-21.72, -16.87] | -36.14 [-41.63, -30.64] |
| Bridge bikes | -24.07 [-26.35, -21.79] | -23.63 [-27.45, -19.80] |
| OpenTable covers (CSV only) | -4.3 [-6.0, -2.7] | -5.3 [-8.1, -2.5] |

The effect is negative in every cell. It is larger on weekends for four of the five open series, clearly so for ferry
and citywide subway. For covers the doc's own split overlaps. The headline is not fragile to this split.

**Other things tried.**

- Evening subway on the OpenTable window (2021-07 to 2023, 818 days, three year folds): any rain
  -4.87 [-6.30, -3.45]; HE 0.054 [0.035, 0.075]. That is close to the covers figures (-4.7; 0.063) from an unrelated
  series over the same months.
- By calendar year, evening subway: rain effect from -2.7% (2024) to -5.7% (2021); HE from 0.031 to 0.069. Three
  years cannot pin either number tightly.
- Median instead of mean (dry baseline, same days): evening subway -3.1% against -3.8%; citywide subway -1.9%
  against -2.5%. The typical rain day is milder than the mean, which heavy days pull down.
- Requiring at least two baseline days on each side: changes of 0.1 point or less on all five series.
- Timing block: 4,981 days, 1,749 payout days, 35.4% with no rain 11:00-22:00, 63.0% under 1 mm 18:00-01:00,
  1,130 days with rain 11:00-22:00, all reproduced from the panel.

## 3. Part 3: method review, most serious first

1. **The "share of the weather-driven part" (69% against 24%; also 23.7% and 36.7%) is a model-against-model score
   that favours the rain-amount contract mechanically.**
   - The target is the leave-one-year-out prediction of a 16-term weather model. The rain-amount contract is 9 of
     those 16 terms, fitted on the same training folds, so it shares the target's estimation noise. The yes/no
     contract does not.
   - I reproduced the metric exactly for evening subway (0.270 and 0.809). Then a placebo on the OpenTable-window
     weather: a true effect of -4.7% on any wet day plus noise with the covers' standard deviation, so the amount
     contract has no true advantage. The metric gave 0.84 for the amount contract and 0.39 for the yes/no payout
     (400 draws). The amount contract "won" in 100% of draws; its HE on the series itself was higher in 1%.
   - With pure noise and no weather effect the amount contract still scored 0.71. The doc's 69.4% for covers is at
     that level.
   - On the covers series itself the amount contract's edge is 0.071 [0.034, 0.121] against 0.063 [0.039, 0.094],
     and on weekends it is worse (0.041 [-0.079, 0.125] against 0.096).
   - The metric is also inconsistent with the HE columns: the yes/no contract removes 0.063 of a series whose full
     weather model scores 0.107, which is 59%, not 24%.
   - Disclosed in doc: partly. It says the intervals overlap, that nine levels can overfit and that the full model is
     "not a bound". It does not say the contract is nested in the target, and the 69% remains a key finding.

2. **The outdoor-only result (-20.4% on 29 days; -36.3% on 10) cannot carry a quantitative claim.**
   - Inference: 28 Newey-West lags on 80 observations. With fixed-bandwidth critical values (Kiefer and Vogelsang
     2005, quoted from memory, so indicative) the summer interval is roughly [-32, -8] and the all-days -13.3% is no
     longer distinguishable from zero, roughly [-28, +2].
   - Reopening: the spell is 14 weeks. The baseline is one-sided for its first and last four weeks, and the first
     four weeks are the Phase Two to Phase Four ramp. 10 of the 30 candidate rain days, and 4 of the 11 with 0.5 inch
     or more, fall in those first four weeks. A fast-rising series measured against a future-only baseline reads low
     whatever the weather. I cannot test this without the OpenTable data.
   - Storms: two of the heavy-rain days are tropical storms (10 July 2020, 2.54 inches; 4 August 2020), which bring
     wind and outages, not ordinary rain.
   - Truncation on the outcome: the script drops any OpenTable day at -97% or below as a "closure". Calendar rules
     alone keep 82 summer and 34 winter days; the doc has 80 and 30. One of the two missing summer days is a rain day
     with 0.5 inch or more, and two of the four winter snow days are missing. I could not see which rule removed
     them. The first day of the spell, 22 June, is also usable by the calendar rules and absent from the sample. If
     it was the closure rule, the worst days were removed and the estimate is biased toward zero.
   - Disclosed in doc: partly. Pandemic, few days, wide intervals, wrong-sign base-day check and the rebound: yes.
     Small-sample inference, one-sided baselines in the ramp, storms and the closure rule: no.

3. **The hedge test uses information from after each day, and its point estimate moves with the specification.**
   - The hedge ratio is not fitted on the test year. It is leave-one-year-out, though training years include later
     years and the four-week windows straddle the 1 January boundary.
   - Both the target (two-sided baseline) and the "fair premium" (the payout's own two-sided local mean) use the four
     weeks after each day of the test year.
   - On the open series, a premium known in advance (other years' wet frequency for that month) with a clean dry-day
     baseline lowers HE a little: evening subway 0.051 to 0.048, citywide subway 0.049 to 0.047, ferry 0.188 to 0.161.
   - Measuring the target against the previous four weeks only, which is what a business can observe, lowers it by roughly
     30% to 40%: evening subway 0.035, citywide subway 0.035, ferry 0.110, bikes 0.118.
   - The covers figure has also been 3.5% (before the fix), 4.5% (six-week baseline) and 6.9% (three-week baseline).
     The interval [3.9, 9.4] covers none of that spread.
   - Disclosed in doc: partly. The idealised premium and the specification range are stated. That the premium and
     baseline use future days is not.

4. **HE intervals with the hedge held fixed.** Harmless for the one-parameter yes/no contract, too narrow for the
   fitted hypothetical contracts. On the 818-day, three-fold evening-subway sample: yes/no [0.035, 0.075] fixed
   against [0.032, 0.075] refitted; rain amount (9 parameters) [0.036, 0.152] against [-0.002, 0.143]; full weather
   model (16 parameters) [0.018, 0.157] against [-0.72, 0.13]. So the intervals in block E3 and on the full-model
   score understate the uncertainty. Disclosed in doc: yes.

5. **The timing split is confounded with amount.** In the exact covers timing sample, 38 of the 73 rain days with
   rain only outside 11:00-22:00 (52%) had under 0.1 inch, against 32 of 159 (20%); median daily totals are 0.08 and
   0.28 inch. The `timing` model has no amount term. Timing still matters: the amount mix alone predicts about -3.6%
   against -5.1%, far less than the reported +0.1% against -6.6%, and within amount bins evening subway shows it
   (0.5 inch or more: -11.5 with rain in hours, -0.3 outside). But "no effect outside business hours" is overstated;
   evening subway at 0.10 to 0.49 inch outside hours is -1.9 [-3.3, -0.5]. Disclosed in doc: no.

6. **Multiple comparisons.** `nyc_effects.csv` has 1,639 estimated effects and no adjustment. The covers headlines
   have |t| from 5.9 to 8.1 and survive any correction. Several quoted results would not survive one within their own
   series: card spending on a snow day (t = -1.98), covers on a freezing day (-2.44), online covers on a snow day
   (-2.41), outdoor-only rain on all days (-2.43), outdoor-only heat (-2.06), card spending on heavy-rain weekends
   (-2.04), covers at 80 to 89F (+2.09). Disclosed in doc: no.

7. **Snow day -13.8% rests on 11 days**, two of them storms of 5.8 and 7.3 inches, seven in January to March 2022.
   Robust standard errors with 11 treated days are unreliable. Disclosed in doc: yes for the concentration in one
   winter, no for the inference.

8. **Baseline including the rain day's neighbours.** Not a material bias. Weather is filtered with the same window,
   and rain-day autocorrelation at 7, 14, 21 and 28 days is 0.03, 0.04, 0.03 and 0.01. Estimator B confirms it for
   small effects. For large effects the figure is a percent of a rain-inclusive normal day and overstates the drop
   against a dry day by about 10%. Disclosed in doc: yes for the filter; partly for the definition.

9. **Days next to the dropped base-year window keep one-sided baselines** (about 6 November to 3 December 2022 and
   29 January to 25 February 2023), while the ratio, in the doc's words, "falls steeply through January and February
   2023". This leaves non-weather noise in the variance HE is scored against. Not testable without the OpenTable
   data. Disclosed in doc: no.

10. **Leave-one-year-out with three folds (153, 285, 284 days) is cross-validation, not a forward test.** Disclosed in
    doc: yes.

Direct answers to the questions asked:

- Can 29 pandemic days support -20.4%? The sign and a rough size, yes (t = -5.2, and it survives the wider critical
  value). The interval, the "three to four times" ratio and any reading as a normal-year patio loss, no.
- Does it confound rain with reopening? Possibly; a third of the rain days sit in the ramp with a one-sided baseline.
  The doc does not discuss it.

## 4. Verdict

- **Safe to quote as written, as results on covers or spending and not on sales:** any rain -4.7% [-6.1, -3.3] on 239 of
  722 days; light rain -0.8% [-2.8, +1.3]; 0.5 inch -8.7% [-11.6, -5.8]; 1 inch -13.5% [-18.0, -9.0]; card spending
  -1.0% [-3.1, +1.0]; the timing counts (4,981 days; 35%; 55%); daily high ladder HE -0.015 [-0.036, 0.006].
- **Quote only with a caveat:** rain contract HE 0.063 [0.039, 0.094] and 0.097 (idealised, two-sided baseline and
  premium, 3.5% to 6.9% across the team's own specifications); rain 11:00-22:00 -6.6% against +0.1% (half the
  off-hours days had under 0.1 inch); snow day -13.8% (11 days, one winter); outdoor-only -20.4% (29 days in one
  pandemic summer, interval too narrow, rebound not ruled out).
- **Do not quote:** the 69% against 24% "weather-driven part" comparison, the 23.7% and 36.7% shares and their
  comparison with the farm HE of 0.61; "three to four times larger"; the outdoor-only all-days -13.3% as an
  established effect.

## Files

All in `(session scratch directory)/`:

- `factcheck_37_tables.py`: table cells against the CSVs.
- `factcheck_37_prose.py`: prose triples in docs 37 and 36 against the CSVs.
- `factcheck_37_recompute.py`: estimators A, B, FE, weekday and weekend, HE.
- `factcheck_37_gap.py`: why A and B differ.
- `factcheck_37_extra.py`: timing block, look-ahead variants, short-window and by-year runs, timing against amount, multiple comparisons.
- `factcheck_37_weatherpart.py`: the "weather-driven part" metric and its placebo.
- `factcheck_37_otcal.py`: OpenTable day counts from calendar rules.
- `factcheck_37_misc.py`: fixed against refitted bootstrap; the B6 count.
- `factcheck_37_out_*.txt`: printed output of each script.
