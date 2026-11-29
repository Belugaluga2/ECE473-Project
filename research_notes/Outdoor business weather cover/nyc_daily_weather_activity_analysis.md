> **These figures are superseded.** The numbers and the appendix in these notes predate a fix to the baseline in `scripts/run_nyc_weather_activity.py`, made on 2026-11-28. The current numbers are in `docs/analysis/37_nyc_weather_activity.md`.

# NYC daily weather and business activity: effect sizes and a Kalshi hedge test (analysis notes, 2026-11-28)

Working notes for whoever writes the doc. Every number comes from `scripts/run_nyc_weather_activity.py`; the script's full output is the appendix, and each number below names the appendix table (A2a, A5c, ...) and the CSV in `data/processed/` it sits in. Intervals on effects are 95% (Newey-West); intervals on hedge effectiveness are 90% (month-block bootstrap).

**Nothing here is a sales result.** Daily restaurant and shop sales in New York are not public. Every activity series is a proxy, ranked by how close it is to revenue:

| Rank | Series (key in the tables) | What it is | Why it is not revenue |
|---|---|---|---|
| 1 | Card spending, accommodation and food services (`card_food`); retail excluding grocery (`card_retail`) | Dollars spent by NYC cardholders, Opportunity Insights / Affinity, 2020-06-22 to 2022-06-05 | Published as a 7-day average, so only week-over-week same-weekday changes can be recovered; counted by cardholder home, so it includes delivery, online and spending outside the city; pandemic period |
| 2 | OpenTable seated diners, all channels (`ot_diners`), 2021-07 to 2023 | Covers from online, phone and walk-in at reservation restaurants | Covers, not checks; mostly full-service, mostly indoor seats; reported as a ratio to a base-year day |
| 2 | OpenTable, indoor dining banned (`ot_outdoor_only`), 2020-06-22 to 09-29 and 2020-12-14 to 2021-02-11 | The same covers when only outdoor seating was legal | 110 usable days in a pandemic, covers far below normal |
| 2 | OpenTable, online reservations only (`ot_online_only`), 2024-01 to 2025-05-24 | Covers from online reservations (OpenTable's June 2024 method) | Leaves out walk-ins |
| 3 | Google mobility, retail and recreation (`gmob_retail_rec`), 2020-06-22 to 2022-10-15 | Visits to restaurants, shops, museums and similar, five-borough mean | Visits, not spending; pandemic period |
| 4 | Evening subway entries, dining districts (`subway_eve_dining`), 2020-01 to 2026-10 without 2020-03 to 2021-06 | Entries from 18:00 at 13 station complexes in restaurant districts | People, not customers |
| 5 | Brooklyn Bridge pedestrians (`bb_peds`), NYC Ferry boardings (`ferry`), citywide subway (`subway`), East River bridge bike counts (`bike_bridges`) | People out and about | Far from a till |

## 1. The numbers that matter for the decision

1. **Ordinary rain is a single-digit day for restaurant covers.** OpenTable all channels (774 usable days, 261 rain days): a day with measurable rain is -4.1% [-5.7, -2.5] against a dry day; April to October -5.6% [-7.2, -3.9]; April to October weekends -6.2% [-9.4, -3.0]; Monday to Friday -3.5% [-5.6, -1.4]; Saturday and Sunday -5.3% [-8.2, -2.4]. (A2a; `nyc_effects.csv`, model `occurrence`, term `rain_day`, column `pct`.)
2. **Amount matters much more than occurrence.** Same series, all days: 0.01 to 0.09 in +0.4% [-2.5, +3.4]; 0.10 to 0.49 in -3.5% [-5.3, -1.6]; 0.5 in or more -9.3% [-12.2, -6.3]; 1 in or more -13.3% [-17.7, -8.9]. (A2b, A2c; models `amount3`, `amount`.) This matches the vendor range the literature notes report (about -2% light, -7% to -13% above 0.5 in).
3. **When the rain falls matters as much as how much.** A rain day with any rain between 11:00 and 22:00: -6.8% [-8.3, -5.2] (170 days). A rain day whose rain all fell outside those hours: +1.9% [-1.2, +5.0] (82 days). The same split appears in Google mobility (-6.3% against -0.7%), evening subway entries (-6.1% against -0.7%) and Brooklyn Bridge walkers (-36.9% against -1.4%). (A2h; model `timing`.)
4. **Outdoor-only seating multiplied the rain effect by three to five.** While indoor dining was banned (110 usable days, 36 rain days): rain day -13.3% [-24.0, -2.6]; in the summer 2020 spell -20.4% [-28.2, -12.7] (29 rain days); 0.5 in or more in that spell -36.3% [-47.9, -24.6] (10 days); rain during business hours -19.7% [-28.2, -11.2] against +3.5% [-9.6, +16.6] for rain outside them; days of 90F or more -20.3% [-39.7, -1.0] against days in the 70s (17 days). This is the closest public evidence on patio exposure, and it is weak evidence: one pandemic summer and one winter, covers at a small fraction of normal. (A2a, A2b, A2d, A2h.)
5. **Reserved covers hardly react.** OpenTable from 2024, online reservations only: rain day -1.3% [-3.2, +0.6]; 0.5 in or more -3.9% [-5.8, -1.9]. Read with item 1, the weather-sensitive part looks like walk-ins. That is an inference from OpenTable's change of method, not a controlled comparison. (A2a, A2b.)
6. **Snow and cold are the large days.** OpenTable all channels: snow day (0.1 in or more) -16.2% [-23.5, -8.8] (11 days); a freezing day (high 32F or below) in November to March -9.9% [-17.7, -2.1] on top of the rain and snow terms (14 days), or -14.8% [-23.8, -5.7] against a day in the 40s (12 days). Google mobility snow day -21.7% [-25.5, -17.8]. Snow is the only weather term that registers in the dollar series: card spending on accommodation and food -6.8% [-13.5, -0.1] (16 snow days). (A2a, A2f, A2d.)
7. **In the one dollar series, rain is not detectable.** Card spending on accommodation and food: rain day -1.0% [-3.1, +1.0]; 0.5 in or more -2.1% [-5.4, +1.2]. Retail excluding grocery: rain day -0.3% [-2.4, +1.8]. The interval rules out a rain-day loss much above 3% in that aggregate, which mixes dine-in with delivery and online. (A2a, A2b.)
8. **Whether lost covers come back is not settled.** OpenTable: +2.8% [-1.3, +6.8] over the next three days, net over four days -1.2% [-6.3, +3.9], so neither full recovery nor none can be rejected. Google mobility recovers +1.8% [+0.5, +3.1] and stays net -3.0% [-4.7, -1.2]. Evening subway recovers +2.9% [+1.2, +4.6], net -1.5% [-3.5, +0.5]. Ferry and bike counts recover nothing (net -21.8% and -22.6%). The day-before placebo is near zero except for Brooklyn Bridge walkers. (A2g; model `lags`.)
9. **The contract's own timing mismatch (hourly data, 2013 to 2026, 4,981 days).** The listed daily rain contract (pays on any measurable precipitation, trace = no rain) would have paid on 1,749 days, 35%. On 35% of those days no measurable rain fell between 11:00 and 22:00; on 55% none between 17:00 and 22:00; on 63% under 1 mm between 18:00 and 01:00. Only 49% of the rain volume on payout days fell 11:00 to 22:00, and the average payout day had 2.4 wet hours out of 11. Under the rule before 2026-07-15 (trace also pays) the 18:00 to 01:00 share is 70% all year and 68% for May to September, which reproduces Iturbide's 69%. The reverse is zero by construction: any rain in business hours makes the day a payout day. A 0.10 in strike would have missed 26% of days with business-hours rain. (A3; `nyc_rain_timing.csv`.)
10. **Hedge test, daily rain yes/no contract, leave-one-year-out, before price, fees and liquidity.** Share of day-to-day variance removed (HE): OpenTable all channels 3.5% [1.4, 7.0] on all days, 9.7% [6.1, 13.6] in April to October, 6.1% [1.4, 11.6] on weekends. All weather terms together predict only 8.2% of that series out of sample (10.4% in April to October), which is the ceiling for any weather contract. The rain contract captures 14.8% [7.5, 25.6] of the weather-driven part all year and 36.7% [27.3, 46.2] in April to October, and cuts the expected shortfall below baseline by 2.8%. OpenTable online-only: -0.2% [-1.5, 1.1]. Google mobility 16.4% [13.4, 20.2] (ceiling 39.4%); evening subway 5.1% [3.2, 7.0] (ceiling 15.7%); ferry 18.8% [16.0, 21.9]; bike counts 20.2% [17.3, 23.5]. (A5a; `nyc_hedge_daily.csv`, columns `he_total`, `he_weather`, `weather_share_of_total`, `shortfall_cut`.)
11. **The daily high-temperature ladder hedges none of the restaurant-type series.** With Kalshi's real ladders (1,408 days from 2022-12-22): HE -3.6% [-7.3, -2.1] for OpenTable all channels (311 days, leave-one-quarter-out), +1.9% [0.1, 3.7] for evening subway, +0.3% for citywide subway, +6.3% for ferry, +7.7% for bike counts. The ladder is re-centred on the forecast every day: its centre correlates 0.984 with the realised high, the high lands 3.1F (one standard deviation) from the centre while the high sits 8.2F from the seasonal normal, so 85% of the anomaly variance is already in the ladder when the market opens, and a tail market pays on 16.6% of days. It pays on forecast error, not on cold or hot days. (A4, A5a; `nyc_kalshi_contracts.csv`.)
12. **A contract on rain amount would track the weather-driven part much better, and Kalshi does not list one for a day.** Steps of 0.25 in: OpenTable HE 5.9% [3.4, 9.7], and 52.1% of the weather-driven part against 14.8% for the yes/no contract. (A5a, rows marked hypothetical.)
13. **Monthly.** Summed to calendar months, the daily rain contract removes none of OpenTable's month-to-month deviation (-1.0%, 29 months; A5b). Using the daily model with every month of weather since 1991: weather moves a month's covers by 1.42% (one standard deviation, all months) or 0.82% (April to October). The monthly "above X inches" ladder tracks 14.8% of that all year and 48.6% in April to October; a strip of daily rain contracts tracks 7.2% and 43.0%. Over the whole year the weather-driven month is mostly cold days, which no NYC contract pays on in advance. (A5c; `nyc_hedge_monthly.csv`, column `he_weather_implied`.)
14. **Payout days against below-baseline days (the comparison with Iturbide's 69%).** On days the rain contract pays, OpenTable diners were at or above baseline on 36% (33% in April to October), against about half of all days; 56% of below-baseline days had no payout; mean deviation -3.1% on payout days against +1.3% on other days. Using Iturbide's rain-defined loss instead, 60% of the payout days in the OpenTable sample had under 1 mm of rain between 18:00 and 01:00. (A5d; `nyc_payout_alignment.csv`.)
15. **Rough cost line (an estimate, not part of the hedge test).** Per $1 daily rain contract: payout frequency 0.398 (999 settled NYC rain markets) + taker fee 0.017 + half-spread 0.01 (two open quotes at pull time) or 0.05 (Iturbide's median) = $1.07 to $1.17 paid per dollar of expected payout, and $1.67 to $1.83 per dollar of payout landing on a below-baseline day for OpenTable diners. Separately, the market opens the day before, so the price already holds the forecast. For rain, doc 10's figures (Brier score 0.143, payout probability 0.451) imply the price resolves about 42% of rain-day variance before the buyer can act (my arithmetic on doc 10's table: 1 - 0.143 / (0.451 x 0.549); not script output). (A5e.)

**Plain reading.** For the average reservation restaurant, a rain day is about -4% of covers and the listed rain contract would remove 3% to 10% of day-to-day variance before any cost. That is too little to carry a product. The exposure is real where trade is outdoor or walk-in (about -20% on a summer rain day and -36% on a heavy one when only outdoor seating existed), but the listed contracts are the wrong shape for it: yes/no at any amount, a whole-day window, no amount threshold, and a temperature ladder that pays on forecast error. A contract on rain amount during service hours is what the data point to. None of this is measured on sales.

**The one dollar illustration (assumptions, not data; A5f).** A restaurant with $4,100 of sales on an average day whose sales moved one-for-one with OpenTable covers would lose about $167 on a rain day and about $380 on a day with 0.5 in or more.

## 2. How the NYC contracts settle (Kalshi public API, pulled 2026-11-28; A4)

- **Daily high temperature, `KXHIGHNY`.** Rule text: "If the maximum temperature recorded at New York City (CLINYC) for [date] is less than 52 fahrenheit according to The Weather Company, then the market resolves to Yes." CLINYC is the NWS Daily Climate Report site for Central Park. Six markets a day: "X or below", four two-degree brackets, "Y or above"; the four brackets span 8F. Markets open at 15:00 UTC (10:00 Eastern) the day before; last trade 11:59 PM local on the day. Terms: `GLOBALTEMPERATURE.pdf`. Fee type quadratic, multiplier 1. Check: the settlement value equals the ACIS Central Park maximum on 99.5% of 1,313 days.
- **Daily rain, `KXRAIN-[date]-NYC`.** "If the total precipitation at CLINYC in New York City in [date] is strictly greater than 0 inches, then the market resolves to Yes"; trace and missing values count as 0; source The Weather Company; "This market will close and expire early if the event occurs." Opens about 10:10 UTC the day before. Total precipitation includes melted snow, so the contract pays on snow days.
- **Before 2026-07-15, `KXRAINNYC`.** Central Park, NWS Climatological Report; the series note says a trace value resolves Yes. 81 of the pulled markets paid on a trace-only day. Results match the ACIS record under the rule in force on 95.8% of 972 days.
- **Monthly rain, `KXRAINNYCM`.** "If the total precipitation at Central Park, New York City in [month] is strictly greater than X inches"; strikes in 1 in steps; NWS Climatological Report; closes at 10am Eastern the day after the event occurs.
- **Measurement window.** The climate day is midnight to midnight local standard time (doc 06), so 01:00 to 01:00 on the clock in summer. The script uses that day for hourly totals and the clock for business hours.

## 3. Data inventory

Full table with URLs, dates obtained, frequency, smoothing, licence and bytes: appendix A1 and `nyc_data_inventory.csv`. Raw files are under `data/raw/nyc/<source>/` (gitignored, about 60 MB).

- Used: the nine series in the table above; Central Park daily weather from ACIS station 94728 (1991 on, for normals); hourly precipitation from the Iowa Environmental Mesonet (120,248 hourly rows, 2013 on); Kalshi's API (1,936 high-temperature events, 999 rain markets, open quotes).
- Smoothing: only the card series is smoothed (7-day moving average, seasonally adjusted). It is used through the identity 7 x (m_t - m_{t-1}) = s_t - s_{t-7}; see method and assumptions.
- Committed panel: `nyc_daily_weather_activity_panel.csv` (457 KB) holds weather and the open-data series only (subway, evening subway, ferry, bike counts, Brooklyn Bridge). NOAA data are public domain. The NYC and New York State series come from the two open-data portals under their terms of use; the dataset pages state no restriction on reuse, and I did not read the full terms. OpenTable (proprietary, asks for citation and a link), Google mobility (free with attribution) and the Opportunity Insights file (free with attribution, no licence file) are not redistributed.
- Checked and not used: Times Square Alliance pedestrian counts (monthly PDFs public, daily file on request); Citi Bike (trip files only, several GB); taxi and for-hire trips (public aggregates are monthly); Parks beach attendance (summer lifeguard estimates); Staten Island Ferry; NYC DOT pedestrian counters (four outer-borough paths from 2022); outdoor dining permits (exposure only: 14,428 Open Restaurants application rows on the portal; no daily activity).

## 4. Method

- **Outcome.** Activity divided by a same-weekday local baseline, minus one. The baseline is the mean of the same weekday in the four weeks before and after (at least four of the eight must be usable). Holidays and special days are dropped as observations and as baseline days: federal holidays and observed days, January 2, Valentine's Day, St Patrick's Day, Halloween, Easter and Good Friday, Mother's and Father's Day, Super Bowl Sunday, marathon Sunday, the Memorial Day and Labor Day weekends, Wednesday to Sunday of Thanksgiving week, December 24 to 31. This removes weekday, season and trend without modelling them.
- **Weather terms** get the same filter, so an effect is identified from weather differences inside a nine-week window. Rain day = 0.01 in or more with under 0.1 in of snowfall; snow day = 0.1 in or more of snowfall; trace = dry. Temperature bins are on the daily high; the anomaly is against a three-harmonic fit to 1991-2020.
- **Three kinds of series.** Level series: as above. OpenTable: the published number is today's covers over the same weekday 52, 104 or 156 weeks earlier, so the base day's weather is added as its own block of regressors and the effect is read from today's block. The base-day rain coefficient is +3.8% [+2.2, +5.4], the mirror of -4.1%, which confirms the 364-day alignment; so does the pattern around Valentine's Day (A7). Card spending: the series is a 7-day average m, so 7 x (m_t - m_{t-1}) / (1 + m_{t-1}) is the same-weekday change from a week earlier as a share of average daily spending, regressed on the week-over-week change in the weather terms.
- **Pandemic.** 2020-03-01 to 2021-06-30 is dropped for subway, evening subway, ferry and bike counts. Card spending and Google mobility exist only in the pandemic and are used from 2020-06-22 with the local baseline; the OpenTable outdoor-only spells are pandemic by definition.
- **Models** (`nyc_effects.csv`, column `model`): `occurrence` (rain day, snow day); `amount3` and `amount` (rain and snow bins); `full_abs` and `full_abs_winter` (rain and snow bins plus high-temperature bins, reference 70-79F in April to October and 40-49F in November to March); `full_anom` (bins of the anomaly); `cold` (freezing day); `lags` (lags 1 to 3, a one-day lead as placebo, and sums); `timing` (rain in 11:00-22:00 or only outside). Samples: all, April to October, November to March, weekday, weekend, April to October weekends. A term needs at least five days in a sample.
- **Standard errors.** Newey-West with a Bartlett kernel and 28 daily lags, calendar gaps kept as gaps. Results barely move with 14 or 56 lags or with a baseline of three or six weeks (A6; `nyc_robustness.csv`).
- **Hedge test.** HE = 1 - Var(target - hedge) / Var(target), the project's definition. The target is the daily deviation. Hedge ratios are fitted by least squares leaving one calendar year out (one quarter when a series has fewer than three years). Payouts enter net of their own local mean, which is a fair premium with no loading. `he_weather` uses the leave-one-out prediction of the full weather model as the target; `weather_share_of_total` is that prediction's own HE. `shortfall_cut` is the fall in mean shortfall below baseline. Intervals: 2,000 resamples of calendar months, seed 473.
- **Contracts tested.** Listed: daily rain yes/no; the six-market high-temperature ladder using each day's real strikes and winner; both together. Not listed (marked hypothetical): fixed thresholds on the high (32, 40, 50, 85, 90F); rain amount in 0.25 in steps. Monthly: the "above 1 to 8 inches" ladder and the count of rain days.
- **Monthly.** Two versions. A5b sums daily deviations and daily hedges to months. A5c builds the weather-driven month from the daily coefficients and each month's weather against 1991-2020 calendar-month means, for all 430 months since 1991, and fits the contracts leave-one-year-out.

## 5. Assumptions

1. The proxies move with revenue at all. Not testable here.
2. Indoor-dining ban dates (2020-06-22 to 09-29, 2020-12-14 to 2021-02-11) are from memory of the state orders and should be checked against the orders before publication.
3. OpenTable's "same day of the same week" means 364 days per year back. Supported by the data (method), not stated by OpenTable in those words.
4. The whole 2024 OpenTable series is on the online-reservations-only method, because every 2024 capture was taken after the June 2024 change. The captures agree on the typical date (median difference 0.00 points over 366 dates, largest 7.79; A7); the latest capture is used.
5. The Opportunity Insights series is a trailing 7-day average dated at the window's end. Supported by large snow days showing up on the day itself and by the lag-7 autocorrelation of the recovered changes (-0.31 and -0.28, against -0.5 for independent days and about zero at lags 1 and 14; A7); not documented at that level of detail. Rounding in the published file adds noise.
6. Business hours are 11:00 to 22:00 local; the hourly value is taken as the hour starting at its timestamp, which may be off by up to an hour.
7. Trace precipitation is dry in the regressions. Kalshi's current rule agrees; the old rule did not.
8. A local baseline is the right "normal". It absorbs part of a persistently wet or cold spell, which makes monthly sums in A5b conservative; A5c avoids this but relies on the model.
9. Leave-one-year-out with three or four years is a weak out-of-sample test. With six weeks of baseline the OpenTable weather ceiling turns negative (A6), a sign of overfitting in the full weather model, not of a real change.
10. For OpenTable the target includes noise from the base-year day, which a hedge on today's weather cannot remove. If base-day noise equals today's, the HE on today's covers alone is about twice the reported figure. `he_weather` is not affected.
11. The hedger can buy any fraction of a contract at a fair price with no spread, fee, position limit or thin book. A5e relaxes this roughly.
12. Effects are linear in percent of a normal day, so a few intervals on the people-counting series pass -100%.
13. Central Park weather stands for the whole city.
14. The evening subway station set (13 complexes, listed in the script) was chosen by judgement as restaurant districts.
15. The dollar illustration assumes $4,100 of daily sales and sales proportional to covers.

## 6. What failed or could not be obtained

- OpenTable's live page refused scripted requests. Archived captures were used and the last one is dated 2025-05-26, so the series ends 2025-05-24. One capture (2023-10-03) was truncated and is skipped. The Internet Archive was briefly offline during the work.
- No public daily sales, checks or covers by venue, by seating type, or by neighbourhood. Nothing public separates patio from indoor trade outside the 2020-21 ban.
- Times Square Alliance daily counts, Citi Bike and taxi daily totals were not obtained (inventory).
- Day-ahead Kalshi prices were not pulled (one request per market). The cost line uses settlement frequencies, the fee formula, two open quotes and Iturbide's spread instead, and the hedge test is before price.
- Temperature ladders exist only from 2022-12-22, so the ladder test covers at most four years and one year for OpenTable all channels.
- The test suite: 377 passed, 2 failed, both in `tests/test_advisor.py` because the `anthropic` package is not installed in `.venv` (not related to this work; nothing under `src/` or `tests/` was changed).

## 7. What a proper follow-up needs

- A point-of-sale or reservation partner with daily (better, hourly) sales by venue, flagged for outdoor seats, covered patio and walk-in share. A few dozen venues over two outdoor seasons would settle items 4, 5 and 8.
- Hourly activity. The MTA hourly file and the hourly rain file already allow an hour-by-hour version of the evening subway series; it was not built here.
- Day-ahead prices for the NYC rain and temperature markets (hourly candlesticks from the API) to redo the hedge test net of price and to measure how much of the payout is a forecast surprise.
- A window contract (rain amount between set hours) priced from the hourly record, and a check of who would write it.
- The same analysis for a second city to see whether the amount and timing results travel.

## 8. Reproduce

```
.venv\Scripts\python.exe -I scripts\run_nyc_weather_activity.py
```

First run about 6 minutes (downloads); reruns from the saved raw files about 15 seconds. `--offline` uses only saved files; `--refresh` downloads again (the open-quote snapshot, and therefore the first cost-line row, will change). Other flags: `--end`, `--only`, `--baseline-weeks`, `--hac-lags`, `--n-boot`, `--seed`, `--no-figures`, `--out-dir`. The appendix is the output of the command above on 2026-11-28.

## 9. Files

- `scripts/run_nyc_weather_activity.py`
- `data/processed/nyc_data_inventory.csv`, `nyc_daily_weather_activity_panel.csv`, `nyc_effects.csv`, `nyc_hedge_daily.csv`, `nyc_hedge_monthly.csv`, `nyc_payout_alignment.csv`, `nyc_rain_timing.csv`, `nyc_kalshi_contracts.csv`, `nyc_robustness.csv`, `nyc_checks.csv`
- `docs/figures/nyc_rain_effect_by_series.png` (rain-day and heavy-rain effects by series), `docs/figures/nyc_hedge_effectiveness.png` (rain contract against the weather ceiling)
- `data/raw/nyc/` (downloads, gitignored)

Reading the appendix tables: a cell such as `-4.1* [-5.7, -2.5] (n=261)` is the effect in percent of a normal day, its 95% interval, and the number of days with that weather in the sample; `*` marks |t| of at least 1.96. A bin label such as `rain 0.1 to 0.25 in` means at least 0.10 and under 0.25. `tmaxref 70 to 80F` is the 70-79F bin in the winter table, where 40-49F is the reference. In section 5, `status` says whether Kalshi lists the contract.

---

# Appendix: full output of `scripts/run_nyc_weather_activity.py` (2026-11-28)

# NYC daily weather and activity (panel 2013-01-01 to 2026-10-31; station NY CITY CENTRAL PARK, ids ['94728 1', '305801 2', 'NYC 3', '72506 4', 'KNYC 5', 'USW00094728 6', 'NYC 7', 'USW00094728 32'])

## 1. Data inventory (rank 1 = closest to revenue; 0 = weather and contracts)

| rank | series | dates_obtained | days | frequency | smoothing | licence | raw_bytes | used | note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Opportunity Insights Economic Tracker, Affinity card spending, NYC (accommodation and food; retail excl. grocery) | 2020-01-13 to 2022-06-05 | 875 | daily to 2022-06-05, weekly after | 7-day moving average, seasonally adjusted, indexed to January 2020 | free use with attribution to Opportunity Insights and Affinity Solutions; no formal licence file | 5,619,429 | yes, as week-over-week changes | by cardholder home ZIP, so it includes spending outside the city and online |
| 2 | OpenTable State of the Industry, seated diners, New York (city) | 2020-02-18 to 2025-05-24 | 1,923 | daily | none (daily value); percent change from the same weekday of a base year; whole percents after 2021-04 | proprietary; OpenTable asks for citation and a link back; not redistributed here | 18,839,328 | yes | walk-ins and phone included until the June 2024 change to online reservations only |
| 3 | Google COVID-19 Community Mobility Reports, retail and recreation, five NYC counties | 2020-02-15 to 2022-10-15 | 974 | daily | none; percent change from the median of the same weekday in 2020-01-03 to 02-06 | Google terms: free use with attribution; not redistributed here | 533,296 | yes | ended 2022-10-15; pandemic period only |
| 4 | MTA Subway Hourly Ridership, evening entries at 13 dining-district station complexes | 2020-01-01 to 2026-10-31 | 2,485 | hourly, aggregated server side to days | none | New York State open data terms of use (public data, no restriction stated) | 103,295 | yes | entries only; people leaving these districts or residents going out |
| 5 | Brooklyn Bridge Automated Pedestrian Counts | 2017-10-01 to 2019-12-31 | 667 | hourly, aggregated to days | none | NYC Open Data terms of use (public data) | 25,958 | yes | demonstration project, 2017-10 to 2019-12 |
| 5 | NYC Ferry ridership | 2017-07-01 to 2026-10-31 | 3,393 | hourly by stop, aggregated to days | none | NYC Open Data terms of use (public data) | 114,531 | yes | system grew over time; the local baseline absorbs it |
| 5 | MTA Daily Ridership and Traffic, subway | 2020-03-01 to 2026-10-31 | 2,436 | daily | none | New York State open data terms of use (public data) | 775,530 | yes | starts 2020-03-01 |
| 5 | NYC DOT Bicycle and Pedestrian Counts, Williamsburg and Queensboro bridge bike counters | 2013-12-06 to 2026-10-31 | 4,593 | 15-minute, aggregated to days | none | NYC Open Data terms of use (public data) | 366,070 | yes | DOT's pedestrian counters are four outer-borough paths from 2022; not used |
| 0 | Weather: Central Park daily (ACIS, station 94728) | 2013-01-01 to 2026-10-31 | 5,052 | daily | none | NOAA, public domain | 558,652 | yes | same site as Kalshi's CLINYC |
| 0 | Weather: Central Park hourly precipitation (Iowa Environmental Mesonet) | 2013-01-01 to 2026-10-31 | 5,022 | hourly | none | IEM / NOAA, public | 3,990,447 | yes | 120,248 hourly rows |
| 0 | Kalshi public API: NYC high-temperature ladders, rain markets, open quotes | 2022-12-22 to 2026-10-31 | 1,381 | daily markets | n/a | Kalshi API terms | 31,664,711 | yes | no key needed |

Checked and not used:

| source | url | why not |
|---|---|---|
| Times Square Alliance pedestrian counts | https://www.timessquarenyc.org/do-business/market-research-data | monthly dashboards (PDF) are public; the daily file is on request only |
| Citi Bike trips | https://citibikenyc.com/system-data | trip files only, several GB; no small daily aggregate on the open-data portal |
| NYC taxi and for-hire trips | https://data.cityofnewyork.us/d/v6kb-cqej | public aggregates are monthly; daily counts need the multi-GB trip files |
| NYC Parks swimming beach attendance | https://data.cityofnewyork.us/d/fxgv-ba35 | daily lifeguard estimates in summer only; far from restaurants or shops, not used |
| Staten Island Ferry daily counts | https://data.cityofnewyork.us/d/6eng-46dm | commuter ferry; NYC Ferry used instead |
| NYC DOT pedestrian counters | https://data.cityofnewyork.us/d/ct66-47at | four outer-borough park paths from 2022-09; no commercial street |
| Outdoor dining permits (Open Restaurants applications, Dining Out NYC) | https://data.cityofnewyork.us/d/pitm-atqc | exposure counts, not daily activity; counted in the run log only |
| OpenTable live page | https://www.opentable.com/state-of-industry | refused the scripted request; archived copies used, the last one dated 2025-05-26 |

Open Restaurants applications on the portal (exposure, not activity): 14,428 rows (pitm-atqc).

Series as analysed (before holidays and baseline availability are applied):

| series | rank | kind | days_in_sample | first | last | label | measures |
|---|---|---|---|---|---|---|---|
| subway_eve_dining | 4 | level | 2,004 | 2020-01-01 | 2026-10-31 | Evening subway entries, dining districts | entries from 18:00 at 13 station complexes |
| bb_peds | 5 | level | 667 | 2017-10-01 | 2019-12-31 | Brooklyn Bridge pedestrians | walkers, tourist heavy, 2017-10 to 2019-12 |
| ferry | 5 | level | 2,907 | 2017-07-01 | 2026-10-31 | NYC Ferry boardings | leisure-heavy waterfront transit |
| subway | 5 | level | 1,949 | 2021-07-01 | 2026-10-31 | Subway ridership, citywide | all trips, commuter heavy |
| bike_bridges | 5 | level | 4,107 | 2013-12-06 | 2026-10-31 | East River bridge bike counts | Williamsburg plus Queensboro counters |
| gmob_retail_rec | 3 | level | 846 | 2020-06-22 | 2022-10-15 | Google mobility, retail and recreation | visits to restaurants, shops, museums and similar; five-borough mean |
| card_food | 1 | diff7 | 714 | 2020-06-22 | 2022-06-05 | Card spending, accommodation and food services | dollars spent by NYC cardholders; 7-day average un-smoothed to week-over-week changes |
| card_retail | 1 | diff7 | 714 | 2020-06-22 | 2022-06-05 | Card spending, retail excl. grocery | dollars spent by NYC cardholders, includes online; same un-smoothing |
| ot_diners | 2 | ratio | 914 | 2021-07-01 | 2023-12-31 | OpenTable seated diners, all channels (2021-07 to 2023) | covers from online, phone and walk-in at reservation restaurants, ratio to the same weekday 52 weeks (or 104, 156) earlier |
| ot_online_only | 2 | ratio | 510 | 2024-01-01 | 2025-05-24 | OpenTable seated diners, online reservations only (2024 on) | covers from online reservations only (OpenTable's June 2024 method), ratio to the same weekday 52 weeks earlier |
| ot_outdoor_only | 2 | ratio | 154 | 2020-06-23 | 2021-02-11 | OpenTable seated diners, indoor dining banned | covers when only outdoor seating was legal (2020-06-22 to 09-29, 2020-12-14 to 2021-02-11) |

Weather days in the panel: 5,052; rain days (0.01 in or more, no snow) 1,619; snow days (0.1 in or more) 152; days with tmax 90F or more 237; 32F or less 207; trace-only days 448.

## 2. Effect sizes: percent change in the proxy, [95% interval], n = days with that weather in the sample; * = |t| at least 1.96

Not sales. Rank 1-2 are the closest to restaurant or shop revenue; rank 5 is people out and about.

### 2a. Rain day and snow day versus a dry day, all days

| series | rank | days | rain_day | snow_day |
|---|---|---|---|---|
| card_food | 1 | 577 | -1.0 [-3.1, +1.0] (n=189) | -6.8* [-13.5, -0.1] (n=16) |
| card_retail | 1 | 577 | -0.3 [-2.4, +1.8] (n=189) | -6.0* [-10.2, -1.9] (n=16) |
| ot_diners | 2 | 774 | -4.1* [-5.7, -2.5] (n=261) | -16.2* [-23.5, -8.8] (n=11) |
| ot_outdoor_only | 2 | 110 | -13.3* [-24.0, -2.6] (n=36) | n/a |
| ot_online_only | 2 | 439 | -1.3 [-3.2, +0.6] (n=136) | -4.4 [-10.6, +1.8] (n=14) |
| gmob_retail_rec | 3 | 763 | -4.5* [-5.3, -3.8] (n=249) | -21.7* [-25.5, -17.8] (n=18) |
| subway_eve_dining | 4 | 1,804 | -4.2* [-5.2, -3.2] (n=587) | -10.0* [-15.8, -4.3] (n=37) |
| bb_peds | 5 | 589 | -23.3* [-28.5, -18.1] (n=214) | -38.9* [-54.0, -23.7] (n=26) |
| ferry | 5 | 2,615 | -23.9* [-26.4, -21.4] (n=886) | -27.4* [-33.7, -21.2] (n=63) |
| subway | 5 | 1,759 | -2.7* [-3.4, -2.0] (n=574) | -10.2* [-15.8, -4.6] (n=36) |
| bike_bridges | 5 | 3,649 | -23.9* [-26.1, -21.8] (n=1169) | -47.1* [-54.5, -39.7] (n=112) |

### 2a. Rain day and snow day versus a dry day, April to October

| series | rank | days | rain_day |
|---|---|---|---|
| card_food | 1 | 356 | -0.3 [-3.0, +2.3] (n=138) |
| card_retail | 1 | 356 | -0.9 [-3.6, +1.8] (n=138) |
| ot_diners | 2 | 493 | -5.6* [-7.2, -3.9] (n=177) |
| ot_outdoor_only | 2 | 80 | -20.4* [-28.2, -12.7] (n=29) |
| ot_online_only | 2 | 245 | -1.7 [-3.9, +0.4] (n=85) |
| gmob_retail_rec | 3 | 505 | -4.6* [-5.3, -3.9] (n=187) |
| subway_eve_dining | 4 | 1,113 | -4.7* [-6.0, -3.5] (n=388) |
| bb_peds | 5 | 342 | -21.8* [-27.1, -16.5] (n=146) |
| ferry | 5 | 1,636 | -29.6* [-32.4, -26.8] (n=597) |
| subway | 5 | 1,116 | -2.7* [-3.5, -1.8] (n=389) |
| bike_bridges | 5 | 2,183 | -27.3* [-29.5, -25.0] (n=759) |

### 2a. Rain day and snow day versus a dry day, November to March

| series | rank | days | rain_day | snow_day |
|---|---|---|---|---|
| card_food | 1 | 221 | -2.5 [-5.4, +0.5] (n=51) | -7.1* [-13.7, -0.6] (n=16) |
| card_retail | 1 | 221 | +0.8 [-2.1, +3.7] (n=51) | -5.7* [-9.9, -1.6] (n=16) |
| ot_diners | 2 | 281 | -1.2 [-4.3, +2.0] (n=84) | -14.7* [-22.3, -7.1] (n=11) |
| ot_online_only | 2 | 194 | -0.6 [-4.0, +2.7] (n=51) | -4.1 [-10.3, +2.2] (n=14) |
| gmob_retail_rec | 3 | 258 | -4.4* [-6.6, -2.3] (n=62) | -21.7* [-25.5, -17.8] (n=18) |
| subway_eve_dining | 4 | 691 | -3.3* [-5.0, -1.6] (n=199) | -9.7* [-15.5, -4.0] (n=37) |
| bb_peds | 5 | 247 | -26.6* [-38.1, -15.0] (n=68) | -41.0* [-57.5, -24.4] (n=25) |
| ferry | 5 | 979 | -13.3* [-16.5, -10.1] (n=289) | -24.4* [-30.7, -18.1] (n=62) |
| subway | 5 | 643 | -2.8* [-4.0, -1.5] (n=185) | -10.2* [-15.9, -4.6] (n=36) |
| bike_bridges | 5 | 1,466 | -18.3* [-22.1, -14.5] (n=410) | -45.5* [-53.2, -37.9] (n=111) |

### 2a. Rain day and snow day versus a dry day, Monday to Friday

| series | rank | days | rain_day | snow_day |
|---|---|---|---|---|
| card_food | 1 | 437 | -0.7 [-3.1, +1.7] (n=145) | -8.3* [-15.4, -1.2] (n=12) |
| card_retail | 1 | 437 | -0.6 [-3.3, +2.1] (n=145) | -9.0* [-12.7, -5.4] (n=12) |
| ot_diners | 2 | 572 | -3.5* [-5.6, -1.4] (n=186) | -14.3* [-20.4, -8.2] (n=8) |
| ot_outdoor_only | 2 | 84 | -11.5 [-25.4, +2.3] (n=30) | n/a |
| ot_online_only | 2 | 320 | -0.9 [-3.5, +1.8] (n=100) | -4.5 [-12.7, +3.7] (n=6) |
| gmob_retail_rec | 3 | 560 | -4.0* [-4.8, -3.2] (n=188) | -23.2* [-28.9, -17.5] (n=14) |
| subway_eve_dining | 4 | 1,316 | -3.7* [-4.6, -2.7] (n=421) | -10.7* [-18.4, -3.1] (n=19) |
| bb_peds | 5 | 431 | -22.6* [-28.5, -16.7] (n=160) | -46.8* [-64.0, -29.6] (n=21) |
| ferry | 5 | 1,902 | -19.3* [-21.7, -16.9] (n=641) | -25.4* [-33.3, -17.6] (n=41) |
| subway | 5 | 1,281 | -1.8* [-2.5, -1.0] (n=409) | -10.5* [-18.9, -2.2] (n=19) |
| bike_bridges | 5 | 2,662 | -24.1* [-26.4, -21.8] (n=850) | -51.8* [-61.0, -42.6] (n=75) |

### 2a. Rain day and snow day versus a dry day, Saturday and Sunday

| series | rank | days | rain_day | snow_day |
|---|---|---|---|---|
| card_food | 1 | 140 | -2.2 [-6.5, +2.0] (n=44) | n/a |
| card_retail | 1 | 140 | +0.3 [-2.2, +2.8] (n=44) | n/a |
| ot_diners | 2 | 202 | -5.3* [-8.2, -2.4] (n=75) | n/a |
| ot_online_only | 2 | 119 | -2.4 [-5.2, +0.3] (n=36) | -4.3 [-11.9, +3.2] (n=8) |
| gmob_retail_rec | 3 | 203 | -5.7* [-7.7, -3.8] (n=61) | n/a |
| subway_eve_dining | 4 | 488 | -5.8* [-8.2, -3.4] (n=166) | -9.2* [-16.2, -2.3] (n=18) |
| bb_peds | 5 | 158 | -25.2* [-33.6, -16.7] (n=54) | -8.4 [-38.2, +21.5] (n=5) |
| ferry | 5 | 713 | -36.1* [-41.6, -30.6] (n=245) | -32.0* [-43.3, -20.7] (n=22) |
| subway | 5 | 478 | -5.2* [-6.4, -3.9] (n=165) | -9.9* [-15.6, -4.1] (n=17) |
| bike_bridges | 5 | 987 | -23.6* [-27.5, -19.8] (n=319) | -37.3* [-45.5, -29.0] (n=37) |

### 2a. Rain day and snow day versus a dry day, April to October, Saturday and Sunday

| series | rank | days | rain_day |
|---|---|---|---|
| card_food | 1 | 84 | -2.3 [-8.1, +3.5] (n=30) |
| card_retail | 1 | 84 | +0.2 [-2.5, +2.9] (n=30) |
| ot_diners | 2 | 129 | -6.2* [-9.4, -3.0] (n=54) |
| ot_online_only | 2 | 64 | -1.7 [-5.1, +1.8] (n=24) |
| gmob_retail_rec | 3 | 134 | -5.4* [-7.6, -3.3] (n=43) |
| subway_eve_dining | 4 | 298 | -6.4* [-9.5, -3.3] (n=116) |
| bb_peds | 5 | 92 | -19.3* [-29.0, -9.6] (n=35) |
| ferry | 5 | 442 | -43.3* [-50.2, -36.5] (n=167) |
| subway | 5 | 301 | -5.5* [-7.2, -3.9] (n=117) |
| bike_bridges | 5 | 584 | -27.6* [-31.4, -23.9] (n=211) |

Check on the OpenTable ratio: the same weather on the base-year day (the denominator) should enter with the opposite sign.

| series | term | effect_pct |
|---|---|---|
| ot_diners | rain_day | +3.8* [+2.2, +5.4] (n=261) |
| ot_diners | snow_day | +10.6* [+2.2, +19.1] (n=11) |
| ot_online_only | rain_day | +2.9* [+0.4, +5.4] (n=136) |
| ot_online_only | snow_day | +13.2* [+7.5, +18.9] (n=14) |
| ot_outdoor_only | rain_day | -4.8 [-10.7, +1.0] (n=36) |

### 2b. Rain amount in three bins, all days

| series | rank | days | rain3 0.01 to 0.1 in | rain3 0.1 to 0.5 in | rain3 0.5+ in | snow_day |
|---|---|---|---|---|---|---|
| card_food | 1 | 577 | -0.4 [-3.2, +2.4] (n=69) | -0.9 [-3.9, +2.2] (n=70) | -2.1 [-5.4, +1.2] (n=50) | -6.8* [-13.5, -0.1] (n=16) |
| card_retail | 1 | 577 | -0.5 [-3.4, +2.4] (n=69) | -0.1 [-2.9, +2.7] (n=70) | -0.5 [-3.8, +2.8] (n=50) | -6.0* [-10.2, -1.9] (n=16) |
| ot_diners | 2 | 774 | +0.4 [-2.5, +3.4] (n=82) | -3.5* [-5.3, -1.6] (n=102) | -9.3* [-12.2, -6.3] (n=77) | -16.2* [-23.6, -8.9] (n=11) |
| ot_outdoor_only | 2 | 110 | +0.8 [-12.5, +14.1] (n=10) | -12.1* [-22.2, -1.9] (n=15) | -25.6* [-45.5, -5.6] (n=11) | n/a |
| ot_online_only | 2 | 439 | +0.9 [-1.3, +3.0] (n=51) | -2.0 [-5.1, +1.1] (n=50) | -3.9* [-5.8, -1.9] (n=35) | -4.6 [-11.0, +1.9] (n=14) |
| gmob_retail_rec | 3 | 763 | -1.4* [-2.3, -0.5] (n=87) | -4.9* [-6.0, -3.8] (n=96) | -8.4* [-9.9, -6.8] (n=66) | -21.6* [-25.4, -17.9] (n=18) |
| subway_eve_dining | 4 | 1,804 | -0.5 [-1.6, +0.6] (n=209) | -4.3* [-5.4, -3.2] (n=232) | -9.7* [-11.6, -7.7] (n=146) | -10.0* [-15.7, -4.2] (n=37) |
| bb_peds | 5 | 589 | -4.6 [-11.6, +2.5] (n=87) | -23.1* [-30.4, -15.7] (n=70) | -53.4* [-62.8, -44.1] (n=57) | -37.9* [-51.9, -24.0] (n=26) |
| ferry | 5 | 2,615 | -10.7* [-13.7, -7.8] (n=323) | -25.1* [-28.3, -22.0] (n=330) | -41.1* [-45.1, -37.2] (n=233) | -27.0* [-32.9, -21.2] (n=63) |
| subway | 5 | 1,759 | -0.8 [-1.6, +0.0] (n=207) | -2.6* [-3.4, -1.8] (n=222) | -5.6* [-7.0, -4.3] (n=145) | -10.2* [-15.7, -4.6] (n=36) |
| bike_bridges | 5 | 3,649 | -7.9* [-10.5, -5.4] (n=434) | -25.8* [-28.5, -23.1] (n=427) | -44.4* [-47.9, -40.9] (n=308) | -46.8* [-54.1, -39.5] (n=112) |

### 2b. Rain amount in three bins, April to October

| series | rank | days | rain3 0.01 to 0.1 in | rain3 0.1 to 0.5 in | rain3 0.5+ in |
|---|---|---|---|---|---|
| card_food | 1 | 356 | +1.8 [-1.1, +4.7] (n=46) | -0.7 [-4.7, +3.3] (n=50) | -2.0 [-5.9, +1.8] (n=42) |
| card_retail | 1 | 356 | -0.7 [-4.6, +3.2] (n=46) | -1.4 [-4.3, +1.4] (n=50) | -0.5 [-4.1, +3.1] (n=42) |
| ot_diners | 2 | 493 | -2.1* [-4.0, -0.3] (n=46) | -4.7* [-6.4, -3.1] (n=72) | -8.7* [-12.0, -5.4] (n=59) |
| ot_outdoor_only | 2 | 80 | -10.2* [-17.5, -2.9] (n=6) | -13.9* [-23.6, -4.1] (n=13) | -36.3* [-47.9, -24.6] (n=10) |
| ot_online_only | 2 | 245 | -0.2 [-2.9, +2.5] (n=30) | -2.2 [-5.2, +0.8] (n=35) | -2.8* [-4.9, -0.7] (n=20) |
| gmob_retail_rec | 3 | 505 | -1.6* [-2.5, -0.7] (n=60) | -4.6* [-5.8, -3.5] (n=72) | -7.9* [-9.5, -6.4] (n=55) |
| subway_eve_dining | 4 | 1,113 | -0.2 [-1.3, +1.0] (n=125) | -4.6* [-5.8, -3.4] (n=159) | -10.5* [-13.1, -8.0] (n=104) |
| bb_peds | 5 | 342 | -5.3 [-11.6, +0.9] (n=60) | -24.9* [-32.9, -16.9] (n=47) | -45.8* [-56.6, -34.9] (n=39) |
| ferry | 5 | 1,636 | -16.2* [-19.4, -12.9] (n=206) | -31.2* [-34.6, -27.7] (n=227) | -45.2* [-50.3, -40.0] (n=164) |
| subway | 5 | 1,116 | -0.4 [-1.2, +0.3] (n=126) | -2.2* [-3.1, -1.4] (n=159) | -6.1* [-7.9, -4.3] (n=104) |
| bike_bridges | 5 | 2,183 | -12.9* [-15.1, -10.7] (n=268) | -27.9* [-30.8, -24.9] (n=282) | -45.3* [-49.9, -40.7] (n=209) |

### 2b. Rain amount in three bins, Saturday and Sunday

| series | rank | days | rain3 0.01 to 0.1 in | rain3 0.1 to 0.5 in | rain3 0.5+ in | snow_day |
|---|---|---|---|---|---|---|
| card_food | 1 | 140 | -1.0 [-7.3, +5.2] (n=21) | -1.8 [-9.4, +5.7] (n=14) | -4.6* [-9.0, -0.2] (n=9) | n/a |
| card_retail | 1 | 140 | +1.8 [-2.6, +6.2] (n=21) | -0.6 [-6.0, +4.9] (n=14) | -0.8 [-6.2, +4.6] (n=9) | n/a |
| ot_diners | 2 | 202 | -0.9 [-4.2, +2.5] (n=26) | -6.3* [-9.8, -2.9] (n=22) | -9.6* [-14.7, -4.6] (n=27) | n/a |
| ot_online_only | 2 | 119 | +1.3 [-1.8, +4.4] (n=12) | -4.1 [-9.4, +1.2] (n=10) | -5.1* [-8.3, -2.0] (n=14) | -4.3 [-12.2, +3.6] (n=8) |
| gmob_retail_rec | 3 | 203 | -1.3 [-3.2, +0.7] (n=26) | -6.9* [-9.7, -4.2] (n=21) | -11.3* [-16.0, -6.6] (n=14) | n/a |
| subway_eve_dining | 4 | 488 | +0.1 [-2.8, +2.9] (n=61) | -4.7* [-8.1, -1.4] (n=51) | -13.5* [-17.2, -9.9] (n=54) | -8.9* [-16.0, -1.8] (n=18) |
| bb_peds | 5 | 158 | -1.4 [-11.7, +9.0] (n=22) | -23.5* [-34.8, -12.2] (n=13) | -55.0* [-70.5, -39.5] (n=19) | -8.7 [-38.1, +20.7] (n=5) |
| ferry | 5 | 713 | -15.4* [-22.5, -8.4] (n=93) | -38.1* [-45.3, -30.9] (n=71) | -59.2* [-67.1, -51.3] (n=81) | -30.8* [-41.8, -19.9] (n=22) |
| subway | 5 | 478 | -1.3* [-2.6, -0.0] (n=61) | -4.8* [-6.6, -3.0] (n=50) | -9.9* [-12.3, -7.4] (n=54) | -9.6* [-15.4, -3.9] (n=17) |
| bike_bridges | 5 | 987 | -6.9* [-12.5, -1.3] (n=123) | -26.2* [-31.4, -20.9] (n=100) | -43.1* [-49.0, -37.2] (n=96) | -36.7* [-44.9, -28.5] (n=37) |

### 2b. Rain amount in three bins, April to October weekends

| series | rank | days | rain3 0.01 to 0.1 in | rain3 0.1 to 0.5 in | rain3 0.5+ in |
|---|---|---|---|---|---|
| card_food | 1 | 84 | +1.0 [-6.8, +8.8] (n=14) | -3.6 [-13.8, +6.6] (n=10) | -6.8* [-13.3, -0.2] (n=6) |
| card_retail | 1 | 84 | +2.1 [-2.3, +6.6] (n=14) | -1.8 [-8.1, +4.6] (n=10) | -0.7 [-5.3, +3.9] (n=6) |
| ot_diners | 2 | 129 | -2.0 [-4.8, +0.9] (n=17) | -6.3* [-9.1, -3.5] (n=15) | -9.6* [-15.5, -3.8] (n=22) |
| ot_online_only | 2 | 64 | +0.4 [-4.1, +4.9] (n=7) | -1.7 [-6.0, +2.7] (n=9) | -3.3 [-6.7, +0.2] (n=8) |
| gmob_retail_rec | 3 | 134 | -2.1* [-3.9, -0.2] (n=18) | -6.0* [-8.9, -3.0] (n=15) | -10.0* [-15.7, -4.3] (n=10) |
| subway_eve_dining | 4 | 298 | -0.2 [-3.0, +2.6] (n=37) | -4.7* [-9.0, -0.5] (n=36) | -13.2* [-17.4, -9.0] (n=43) |
| bb_peds | 5 | 92 | -2.7 [-12.7, +7.3] (n=15) | -15.7* [-28.5, -2.9] (n=9) | -48.4* [-71.2, -25.5] (n=11) |
| ferry | 5 | 442 | -24.5* [-32.4, -16.7] (n=59) | -44.1* [-53.1, -35.1] (n=50) | -63.5* [-73.9, -53.2] (n=58) |
| subway | 5 | 301 | -1.8* [-3.3, -0.3] (n=38) | -4.3* [-6.4, -2.3] (n=36) | -10.0* [-12.9, -7.1] (n=43) |
| bike_bridges | 5 | 584 | -12.9* [-17.4, -8.3] (n=76) | -28.6* [-33.9, -23.4] (n=70) | -45.4* [-52.4, -38.3] (n=65) |

### 2c. Rain and snow amount bins, all days

| weather term | card_food | card_retail | ot_diners | ot_outdoor_only | ot_online_only | gmob_retail_rec | subway_eve_dining | bb_peds | ferry | subway | bike_bridges |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rain 0.01 to 0.1 in | -0.2 [-2.9, +2.6] (n=69) | -0.4 [-3.3, +2.5] (n=69) | +0.5 [-2.5, +3.5] (n=82) | +0.7 [-12.0, +13.4] (n=10) | +1.0 [-1.2, +3.3] (n=51) | -1.1* [-2.0, -0.2] (n=87) | -0.4 [-1.4, +0.7] (n=209) | -4.3 [-11.5, +3.0] (n=87) | -11.1* [-14.0, -8.2] (n=323) | -0.6 [-1.3, +0.2] (n=207) | -8.1* [-10.6, -5.5] (n=434) |
| rain 0.1 to 0.25 in | -2.0 [-6.6, +2.5] (n=35) | +0.7 [-3.2, +4.6] (n=35) | -5.1* [-7.9, -2.4] (n=47) | -6.9 [-23.3, +9.4] (n=10) | -1.9 [-6.1, +2.3] (n=34) | -3.9* [-5.5, -2.3] (n=52) | -3.7* [-5.2, -2.1] (n=120) | -17.7* [-26.6, -8.7] (n=42) | -22.4* [-26.1, -18.7] (n=177) | -2.6* [-3.7, -1.5] (n=116) | -21.6* [-24.8, -18.4] (n=223) |
| rain 0.25 to 0.5 in | +0.8 [-2.9, +4.4] (n=35) | -0.8 [-4.4, +2.9] (n=35) | -1.8 [-4.6, +1.0] (n=55) | -16.9 [-37.9, +4.2] (n=5) | -2.0 [-5.3, +1.4] (n=16) | -5.4* [-6.7, -4.1] (n=44) | -4.4* [-5.9, -2.9] (n=112) | -30.2* [-42.2, -18.3] (n=28) | -27.9* [-31.8, -24.1] (n=153) | -2.2* [-3.3, -1.1] (n=106) | -30.1* [-33.7, -26.4] (n=204) |
| rain 0.5 to 1 in | -2.7 [-7.7, +2.2] (n=33) | -1.1 [-5.2, +3.1] (n=33) | -7.2* [-10.5, -3.9] (n=49) | -21.6 [-43.6, +0.3] (n=8) | -1.5 [-4.0, +0.9] (n=21) | -6.4* [-8.3, -4.5] (n=41) | -6.6* [-8.5, -4.7] (n=88) | -47.3* [-56.7, -37.9] (n=39) | -36.1* [-40.0, -32.3] (n=148) | -3.8* [-5.1, -2.5] (n=87) | -39.1* [-42.9, -35.2] (n=185) |
| rain 1+ in | -0.6 [-3.0, +1.8] (n=17) | +0.7 [-3.3, +4.6] (n=17) | -13.3* [-17.7, -8.9] (n=28) | n/a | -7.2* [-10.7, -3.7] (n=14) | -10.9* [-13.6, -8.3] (n=25) | -13.9* [-17.5, -10.3] (n=58) | -64.9* [-79.6, -50.3] (n=18) | -49.7* [-56.3, -43.2] (n=85) | -7.9* [-10.3, -5.6] (n=58) | -52.3* [-57.0, -47.7] (n=123) |
| snow 0.1 to 1 in | -1.0 [-9.3, +7.2] (n=7) | -0.7 [-4.3, +2.8] (n=7) | -10.3* [-15.5, -5.1] (n=8) | n/a | -12.8* [-17.7, -7.9] (n=7) | -11.7* [-17.7, -5.6] (n=8) | -2.1 [-9.5, +5.2] (n=18) | -24.2* [-43.8, -4.6] (n=11) | -18.0* [-24.3, -11.8] (n=30) | -3.5 [-8.2, +1.3] (n=18) | -29.8* [-38.6, -21.0] (n=43) |
| snow 1 to 3 in | n/a | n/a | n/a | n/a | +6.8 [-4.2, +17.9] (n=6) | n/a | -1.4 [-9.8, +6.9] (n=12) | -41.2* [-61.2, -21.2] (n=7) | -25.2* [-32.8, -17.6] (n=19) | -1.0 [-3.9, +2.0] (n=11) | -46.2* [-54.3, -38.2] (n=34) |
| snow 3 to 6 in | n/a | n/a | n/a | n/a | n/a | n/a | n/a | -34.2* [-55.1, -13.2] (n=6) | -35.1* [-49.4, -20.8] (n=9) | n/a | -57.9* [-70.3, -45.6] (n=21) |
| snow 6+ in | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | -84.9* [-110.5, -59.3] (n=5) | n/a | -84.0* [-95.1, -72.9] (n=14) |

### 2d. Daily high temperature bins, April to October (reference 70-79F), rain and snow bins held fixed

| weather term | card_food | card_retail | ot_diners | ot_outdoor_only | ot_online_only | gmob_retail_rec | subway_eve_dining | bb_peds | ferry | subway | bike_bridges |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tmax 40 to 50F | n/a | n/a | n/a | n/a | -4.1 [-9.8, +1.6] (n=6) | n/a | -7.6* [-11.0, -4.2] (n=7) | -50.2* [-68.0, -32.4] (n=12) | -49.7* [-58.5, -40.9] (n=19) | -2.0 [-5.0, +1.0] (n=7) | -56.7* [-62.6, -50.8] (n=29) |
| tmax 50 to 60F | -0.1 [-5.8, +5.6] (n=33) | +1.2 [-3.9, +6.4] (n=33) | -2.7 [-5.7, +0.4] (n=42) | n/a | +1.3 [-2.2, +4.8] (n=24) | -2.8* [-4.3, -1.2] (n=39) | -2.1* [-4.1, -0.1] (n=90) | -33.7* [-44.7, -22.7] (n=26) | -30.4* [-36.1, -24.7] (n=128) | -0.9 [-2.7, +0.9] (n=90) | -34.0* [-37.6, -30.4] (n=188) |
| tmax 60 to 70F | -2.7 [-6.0, +0.5] (n=70) | -1.8 [-7.4, +3.8] (n=70) | -1.3 [-4.8, +2.3] (n=93) | n/a | -1.3 [-5.6, +3.0] (n=50) | -1.4* [-2.1, -0.7] (n=84) | -2.1* [-3.6, -0.5] (n=220) | -9.2 [-19.1, +0.7] (n=68) | -17.0* [-21.7, -12.3] (n=304) | -1.2 [-2.5, +0.0] (n=220) | -15.5* [-17.4, -13.5] (n=413) |
| tmax 80 to 90F | +4.0* [+0.6, +7.4] (n=100) | +0.4 [-2.6, +3.5] (n=100) | +3.3* [+0.2, +6.3] (n=162) | -1.3 [-20.8, +18.2] (n=42) | -0.2 [-3.8, +3.4] (n=70) | +1.8* [+0.5, +3.2] (n=164) | +0.4 [-0.9, +1.8] (n=378) | -1.0 [-6.2, +4.3] (n=109) | +14.0* [+11.4, +16.6] (n=561) | +0.2 [-1.0, +1.5] (n=381) | +6.0* [+4.6, +7.4] (n=747) |
| tmax 90+F | +3.1 [-1.3, +7.5] (n=34) | +0.5 [-3.0, +4.1] (n=34) | -0.1 [-4.9, +4.8] (n=42) | -20.3* [-39.7, -1.0] (n=17) | -3.4 [-11.2, +4.4] (n=21) | -0.4 [-1.8, +1.0] (n=60) | -2.5* [-4.2, -0.9] (n=90) | -17.5* [-26.4, -8.7] (n=24) | +11.5* [+7.0, +16.0] (n=130) | -1.2 [-2.9, +0.4] (n=90) | +0.3 [-2.5, +3.0] (n=176) |

### 2d. Daily high temperature bins, November to March (reference 40-49F), rain and snow bins held fixed

| weather term | card_food | card_retail | ot_diners | ot_online_only | gmob_retail_rec | subway_eve_dining | bb_peds | ferry | subway | bike_bridges |
|---|---|---|---|---|---|---|---|---|---|---|
| tmax <32F | -2.4 [-7.3, +2.5] (n=18) | -2.0 [-7.7, +3.7] (n=18) | -14.8* [-23.8, -5.7] (n=12) | -6.5* [-12.7, -0.4] (n=13) | -11.2* [-15.7, -6.7] (n=19) | -8.1* [-11.7, -4.4] (n=44) | -47.6* [-68.5, -26.7] (n=16) | -29.7* [-37.3, -22.2] (n=52) | -6.0* [-8.6, -3.4] (n=43) | -55.7* [-65.3, -46.1] (n=119) |
| tmax 32 to 40F | -2.5 [-6.2, +1.1] (n=43) | -3.4 [-8.8, +2.0] (n=43) | -4.5 [-11.2, +2.2] (n=33) | -0.0 [-5.1, +5.0] (n=37) | -6.6* [-10.7, -2.5] (n=56) | -4.5* [-7.8, -1.2] (n=113) | -21.9* [-41.8, -2.1] (n=56) | -10.6* [-14.1, -7.0] (n=172) | -2.2 [-4.5, +0.1] (n=104) | -22.6* [-27.3, -18.0] (n=280) |
| tmax 50 to 60F | +3.5* [+0.7, +6.4] (n=44) | -1.9 [-5.9, +2.1] (n=44) | +3.4 [-2.3, +9.1] (n=78) | +1.2 [-5.5, +7.8] (n=54) | +3.0* [+0.6, +5.4] (n=48) | +2.6* [+0.3, +5.0] (n=181) | +8.3 [-1.9, +18.4] (n=64) | +9.3* [+6.0, +12.7] (n=258) | +1.5 [-0.1, +3.1] (n=171) | +17.6* [+14.3, +20.9] (n=359) |
| tmax 60 to 70F | +4.2* [+0.0, +8.3] (n=40) | -0.4 [-5.6, +4.8] (n=40) | +4.0 [-1.2, +9.3] (n=42) | +0.1 [-5.6, +5.9] (n=20) | +4.5* [+2.1, +6.8] (n=41) | +3.9* [+1.3, +6.5] (n=78) | +28.3* [+13.6, +42.9] (n=17) | +23.1* [+16.3, +29.8] (n=98) | +1.8* [+0.1, +3.6] (n=75) | +36.1* [+30.7, +41.6] (n=156) |
| tmaxref 70 to 80F | +3.3 [-1.1, +7.8] (n=7) | -3.0 [-10.1, +4.1] (n=7) | +0.5 [-6.1, +7.1] (n=7) | -7.7 [-16.8, +1.3] (n=5) | +7.2* [+5.1, +9.2] (n=9) | +5.1* [+1.0, +9.1] (n=18) | +69.9* [+22.7, +117.1] (n=6) | +42.7* [+31.9, +53.6] (n=26) | +1.1 [-1.7, +4.0] (n=18) | +53.0* [+43.9, +62.1] (n=40) |

Bins are compared inside a nine-week window, so each table is read against a reference that occurs in that season. The all-year fit (model full_abs, sample all, in nyc_effects.csv) chains bins across seasons and its far-apart bins should not be read as one percentage.

### 2e. Daily high relative to the 1991-2020 normal (reference within 5F), rain and snow bins held fixed, all

| weather term | card_food | card_retail | ot_diners | ot_outdoor_only | ot_online_only | gmob_retail_rec | subway_eve_dining | bb_peds | ferry | subway | bike_bridges |
|---|---|---|---|---|---|---|---|---|---|---|---|
| anom <-15F | -9.7* [-13.6, -5.7] (n=8) | -0.3 [-6.5, +5.9] (n=8) | -10.5* [-16.7, -4.3] (n=8) | n/a | -12.5* [-23.0, -1.9] (n=7) | -7.3* [-9.6, -5.1] (n=9) | -7.7* [-11.4, -4.0] (n=27) | -52.4* [-65.0, -39.7] (n=18) | -38.4* [-45.0, -31.7] (n=42) | -4.2* [-6.7, -1.6] (n=27) | -51.6* [-58.1, -45.1] (n=95) |
| anom -15 to -10F | -4.3* [-8.5, -0.1] (n=33) | -1.1 [-6.2, +4.0] (n=33) | -3.6 [-7.8, +0.7] (n=35) | n/a | +1.4 [-1.7, +4.5] (n=24) | -6.5* [-10.1, -2.8] (n=40) | -2.9* [-5.1, -0.8] (n=95) | -24.9* [-33.0, -16.7] (n=35) | -19.6* [-23.0, -16.3] (n=147) | -2.5* [-4.4, -0.7] (n=93) | -26.3* [-29.2, -23.3] (n=235) |
| anom -10 to -5F | -3.4* [-6.3, -0.6] (n=86) | -2.3 [-5.2, +0.7] (n=86) | -3.0* [-5.5, -0.5] (n=123) | -15.3* [-29.9, -0.8] (n=11) | -1.6 [-4.9, +1.8] (n=58) | -3.1* [-5.2, -1.0] (n=111) | -2.8* [-3.9, -1.7] (n=280) | -14.8* [-22.6, -7.0] (n=117) | -12.7* [-14.8, -10.6] (n=436) | -1.1* [-1.9, -0.3] (n=275) | -13.9* [-15.9, -11.9] (n=592) |
| anom 5 to 10F | +0.7 [-1.6, +3.1] (n=99) | -0.6 [-2.9, +1.7] (n=99) | +0.2 [-2.0, +2.4] (n=112) | -1.3 [-18.8, +16.2] (n=27) | -0.5 [-2.8, +1.7] (n=73) | -0.4 [-1.2, +0.3] (n=134) | -0.0 [-1.3, +1.2] (n=266) | +1.7 [-6.9, +10.3] (n=68) | +7.6* [+5.0, +10.3] (n=368) | +0.1 [-0.7, +0.9] (n=254) | +6.4* [+4.3, +8.6] (n=524) |
| anom 10 to 15F | -1.1 [-5.7, +3.6] (n=46) | -1.2 [-4.5, +2.0] (n=46) | +3.9 [-0.3, +8.1] (n=49) | n/a | -1.0 [-5.1, +3.1] (n=35) | +0.9 [-1.1, +3.0] (n=50) | +2.0 [-0.0, +4.0] (n=118) | +8.0 [-0.8, +16.7] (n=45) | +12.5* [+8.5, +16.6] (n=176) | +1.3 [-0.1, +2.7] (n=112) | +14.5* [+10.7, +18.3] (n=268) |
| anom 15+F | +4.4 [-0.5, +9.4] (n=29) | -1.1 [-6.4, +4.2] (n=29) | +4.4* [+0.4, +8.4] (n=40) | n/a | -1.4 [-6.2, +3.4] (n=30) | +5.1* [+3.3, +6.9] (n=32) | +1.5 [-0.9, +3.8] (n=101) | +10.2 [-4.9, +25.2] (n=29) | +28.9* [+22.4, +35.3] (n=133) | +0.1 [-1.6, +1.8] (n=96) | +27.9* [+22.5, +33.4] (n=197) |

### 2e. Daily high relative to the 1991-2020 normal (reference within 5F), rain and snow bins held fixed, apr_oct

| weather term | card_food | card_retail | ot_diners | ot_outdoor_only | ot_online_only | gmob_retail_rec | subway_eve_dining | bb_peds | ferry | subway | bike_bridges |
|---|---|---|---|---|---|---|---|---|---|---|---|
| anom <-15F | n/a | n/a | n/a | n/a | n/a | n/a | -9.2* [-13.6, -4.8] (n=7) | -47.7* [-56.5, -39.0] (n=7) | -43.2* [-53.6, -32.8] (n=15) | -6.0* [-10.2, -1.8] (n=7) | -44.1* [-48.0, -40.2] (n=25) |
| anom -15 to -10F | -9.1* [-15.9, -2.3] (n=9) | +2.8 [-3.9, +9.6] (n=9) | -0.6 [-3.5, +2.3] (n=17) | n/a | +3.5 [-0.4, +7.4] (n=13) | -2.0 [-4.3, +0.4] (n=15) | -2.2* [-3.9, -0.5] (n=47) | -24.0* [-35.3, -12.6] (n=17) | -21.7* [-25.7, -17.7] (n=78) | -2.2* [-3.7, -0.6] (n=47) | -24.3* [-28.0, -20.6] (n=110) |
| anom -10 to -5F | -1.2 [-4.4, +2.0] (n=47) | -2.8* [-5.3, -0.4] (n=47) | -2.7* [-5.2, -0.2] (n=77) | -6.5 [-20.2, +7.1] (n=7) | -0.4 [-2.9, +2.2] (n=29) | -2.2* [-3.5, -0.8] (n=63) | -2.2* [-3.7, -0.8] (n=170) | -10.1* [-17.6, -2.7] (n=59) | -13.7* [-16.8, -10.7] (n=258) | -1.0* [-1.9, -0.1] (n=170) | -11.8* [-13.9, -9.8] (n=330) |
| anom 5 to 10F | +0.5 [-2.1, +3.1] (n=62) | -0.3 [-2.9, +2.2] (n=62) | -0.9 [-3.3, +1.5] (n=66) | -12.9* [-21.2, -4.6] (n=22) | -2.1 [-5.1, +0.9] (n=38) | -0.5 [-1.3, +0.2] (n=95) | -1.0 [-2.5, +0.5] (n=153) | -4.4 [-14.1, +5.3] (n=48) | +6.2* [+2.7, +9.7] (n=227) | -0.4 [-1.5, +0.7] (n=153) | +2.5* [+0.4, +4.7] (n=325) |
| anom 10 to 15F | -0.3 [-6.6, +6.0] (n=25) | -1.9 [-6.4, +2.6] (n=25) | +2.7 [-0.3, +5.6] (n=23) | n/a | +1.6 [-3.7, +6.9] (n=19) | +1.2 [-0.4, +2.8] (n=29) | -0.5 [-2.9, +2.0] (n=58) | +2.4 [-8.8, +13.6] (n=26) | +12.7* [+6.3, +19.1] (n=94) | -0.4 [-2.2, +1.4] (n=58) | +6.2* [+2.8, +9.7] (n=146) |
| anom 15+F | +1.0 [-5.4, +7.3] (n=6) | -10.8 [-26.4, +4.9] (n=6) | -1.8 [-10.1, +6.5] (n=11) | n/a | +3.6 [-2.2, +9.4] (n=12) | +1.5 [-1.0, +4.0] (n=6) | -0.8 [-3.3, +1.7] (n=38) | -1.6 [-11.4, +8.2] (n=10) | +28.1* [+16.9, +39.3] (n=50) | -1.2 [-3.8, +1.4] (n=38) | +18.4* [+12.8, +23.9] (n=70) |

### 2e. Daily high relative to the 1991-2020 normal (reference within 5F), rain and snow bins held fixed, nov_mar

| weather term | card_food | card_retail | ot_diners | ot_online_only | gmob_retail_rec | subway_eve_dining | bb_peds | ferry | subway | bike_bridges |
|---|---|---|---|---|---|---|---|---|---|---|
| anom <-15F | -5.7* [-11.0, -0.4] (n=5) | -7.6* [-12.9, -2.3] (n=5) | -13.5* [-23.0, -4.0] (n=5) | n/a | -8.5* [-11.2, -5.7] (n=6) | -6.6* [-11.6, -1.6] (n=20) | -57.3* [-80.2, -34.5] (n=11) | -33.1* [-41.6, -24.6] (n=27) | -3.2 [-6.5, +0.1] (n=20) | -55.9* [-64.4, -47.3] (n=70) |
| anom -15 to -10F | -3.5 [-8.6, +1.7] (n=24) | -3.0 [-9.4, +3.4] (n=24) | -5.4 [-13.6, +2.7] (n=18) | -1.6 [-4.6, +1.4] (n=11) | -9.8* [-14.4, -5.2] (n=25) | -3.6 [-7.5, +0.4] (n=48) | -32.0* [-46.8, -17.1] (n=18) | -15.8* [-21.1, -10.4] (n=69) | -3.0 [-6.6, +0.6] (n=46) | -30.5* [-34.9, -26.1] (n=125) |
| anom -10 to -5F | -6.8* [-10.1, -3.4] (n=39) | -1.8 [-7.4, +3.9] (n=39) | -2.8 [-7.9, +2.4] (n=46) | -2.3 [-9.5, +4.9] (n=29) | -4.4 [-9.1, +0.3] (n=48) | -3.6* [-5.4, -1.7] (n=110) | -20.6* [-35.9, -5.3] (n=58) | -9.8* [-12.2, -7.5] (n=178) | -1.2 [-2.6, +0.1] (n=105) | -18.0* [-21.9, -14.1] (n=262) |
| anom 5 to 10F | +1.7 [-3.7, +7.2] (n=37) | -2.3 [-8.2, +3.6] (n=37) | +1.8 [-2.8, +6.5] (n=46) | +1.8 [-0.7, +4.2] (n=35) | +0.8 [-1.2, +2.8] (n=39) | +1.8 [-0.3, +3.9] (n=113) | +17.7* [+5.2, +30.3] (n=20) | +10.0* [+6.5, +13.5] (n=141) | +1.3 [-0.0, +2.5] (n=101) | +14.5* [+11.0, +18.1] (n=199) |
| anom 10 to 15F | -1.0 [-5.3, +3.3] (n=21) | -0.4 [-5.2, +4.4] (n=21) | +4.3 [-3.6, +12.3] (n=26) | -3.1 [-9.2, +3.0] (n=16) | +1.7 [-2.3, +5.8] (n=21) | +4.5* [+1.7, +7.4] (n=60) | +19.8* [+6.8, +32.9] (n=19) | +12.9* [+8.6, +17.2] (n=82) | +3.2* [+1.4, +5.1] (n=54) | +26.7* [+20.5, +33.0] (n=122) |
| anom 15+F | +5.0* [+0.6, +9.5] (n=23) | -0.2 [-6.3, +5.8] (n=23) | +6.4* [+0.6, +12.3] (n=29) | -2.9 [-9.0, +3.3] (n=18) | +6.3* [+4.1, +8.5] (n=26) | +3.5* [+0.2, +6.8] (n=63) | +24.2* [+6.9, +41.5] (n=19) | +29.6* [+21.3, +37.8] (n=83) | +1.5 [-0.7, +3.7] (n=58) | +37.1* [+29.9, +44.3] (n=127) |

### 2f. Freezing days (high 32F or below), with rain-day and snow-day terms, November to March

| series | rank | days | rain_day | snow_day | cold_day_le32 |
|---|---|---|---|---|---|
| card_food | 1 | 221 | -2.5 [-5.6, +0.5] (n=51) | -7.1* [-13.7, -0.6] (n=16) | -0.5 [-3.0, +2.0] (n=24) |
| card_retail | 1 | 221 | +0.7 [-2.4, +3.7] (n=51) | -5.7* [-9.8, -1.7] (n=16) | -1.5 [-5.9, +2.8] (n=24) |
| ot_diners | 2 | 281 | -1.5 [-4.8, +1.8] (n=84) | -15.1* [-22.0, -8.1] (n=11) | -9.9* [-17.7, -2.1] (n=14) |
| ot_online_only | 2 | 194 | -0.9 [-4.3, +2.5] (n=51) | -1.1 [-7.2, +5.1] (n=14) | -7.7* [-11.9, -3.6] (n=16) |
| gmob_retail_rec | 3 | 258 | -4.9* [-7.2, -2.6] (n=62) | -21.3* [-24.8, -17.7] (n=18) | -4.4* [-7.6, -1.3] (n=25) |
| subway_eve_dining | 4 | 691 | -3.7* [-5.3, -2.0] (n=199) | -9.8* [-15.7, -3.9] (n=37) | -5.5* [-9.4, -1.6] (n=52) |
| bb_peds | 5 | 247 | -29.1* [-39.7, -18.6] (n=68) | -42.2* [-56.0, -28.3] (n=25) | -33.4* [-44.2, -22.6] (n=22) |
| ferry | 5 | 979 | -14.8* [-18.0, -11.7] (n=289) | -24.4* [-30.9, -18.0] (n=62) | -23.9* [-31.7, -16.1] (n=65) |
| subway | 5 | 643 | -3.0* [-4.3, -1.7] (n=185) | -10.3* [-16.2, -4.4] (n=36) | -4.1* [-7.0, -1.1] (n=51) |
| bike_bridges | 5 | 1,466 | -22.3* [-26.0, -18.6] (n=410) | -44.7* [-52.2, -37.2] (n=111) | -46.4* [-54.7, -38.2] (n=144) |

### 2g. Does activity come back? Same-day effect, the next three days, and the day before (placebo), all

| weather term | card_food | card_retail | ot_diners | ot_outdoor_only | ot_online_only | gmob_retail_rec | subway_eve_dining | bb_peds | ferry | subway | bike_bridges |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rain_day | -1.5 [-3.6, +0.6] (n=189) | -1.2 [-3.0, +0.7] (n=189) | -4.0* [-5.4, -2.6] (n=261) | -18.0* [-26.7, -9.2] (n=36) | -1.6 [-3.2, +0.0] (n=136) | -4.8* [-5.6, -4.0] (n=249) | -4.4* [-5.3, -3.5] (n=587) | -26.5* [-32.6, -20.4] (n=214) | -24.0* [-25.8, -22.1] (n=886) | -2.8* [-3.4, -2.2] (n=574) | -24.8* [-26.6, -23.1] (n=1169) |
| rain_day_lag1 | +0.9 [-0.8, +2.7] (n=195) | +2.4* [+0.5, +4.4] (n=195) | +0.6 [-1.0, +2.2] (n=261) | +8.2 [-3.3, +19.7] (n=37) | +0.5 [-1.4, +2.3] (n=135) | +0.8* [+0.1, +1.5] (n=253) | +1.1* [+0.2, +2.1] (n=582) | +5.2* [+0.5, +10.0] (n=214) | -0.8 [-2.4, +0.9] (n=881) | +0.1 [-0.5, +0.7] (n=570) | -0.9 [-2.3, +0.6] (n=1165) |
| rain_day_lag2 | +2.3* [+0.4, +4.2] (n=188) | -1.4 [-3.5, +0.7] (n=188) | +1.1 [-0.4, +2.6] (n=261) | +9.3 [-1.1, +19.7] (n=34) | +0.3 [-1.2, +1.7] (n=131) | +0.7* [+0.1, +1.3] (n=249) | +1.2* [+0.3, +2.0] (n=578) | +7.1* [+2.0, +12.2] (n=215) | +1.2 [-0.5, +2.9] (n=879) | +0.8* [+0.3, +1.3] (n=566) | +2.1* [+0.6, +3.6] (n=1154) |
| rain_day_lag3 | -0.6 [-2.6, +1.5] (n=187) | +1.4 [-0.7, +3.6] (n=187) | +1.1 [-0.6, +2.9] (n=253) | +7.3* [+1.2, +13.4] (n=34) | -0.4 [-3.2, +2.4] (n=135) | +0.3 [-0.4, +1.1] (n=249) | +0.6 [-0.2, +1.4] (n=577) | +7.5* [+2.3, +12.7] (n=214) | +1.7* [+0.0, +3.3] (n=876) | +0.2 [-0.3, +0.8] (n=566) | +1.0 [-0.7, +2.7] (n=1156) |
| rain_day lags 1-3 | +2.6 [-0.3, +5.6] (n=187) | +2.4 [-1.2, +6.0] (n=187) | +2.8 [-1.3, +6.8] (n=253) | +24.8* [+11.4, +38.2] (n=34) | +0.3 [-2.9, +3.6] (n=131) | +1.8* [+0.5, +3.1] (n=249) | +2.9* [+1.2, +4.6] (n=577) | +19.8* [+11.9, +27.8] (n=214) | +2.1 [-0.7, +5.0] (n=876) | +1.1 [-0.1, +2.3] (n=566) | +2.3 [-0.9, +5.4] (n=1154) |
| rain_day net over 4 days | +1.2 [-3.0, +5.3] (n=187) | +1.2 [-2.7, +5.2] (n=187) | -1.2 [-6.3, +3.9] (n=253) | +6.8 [-13.2, +26.9] (n=34) | -1.2 [-5.2, +2.7] (n=131) | -3.0* [-4.7, -1.2] (n=249) | -1.5 [-3.5, +0.5] (n=577) | -6.7 [-15.1, +1.7] (n=214) | -21.8* [-25.1, -18.6] (n=876) | -1.7* [-3.2, -0.2] (n=566) | -22.6* [-26.3, -18.9] (n=1154) |
| rain_day_lead1 | -0.5 [-2.2, +1.2] (n=189) | +0.8 [-0.9, +2.5] (n=189) | -0.6 [-2.0, +0.7] (n=252) | +2.8 [-3.9, +9.5] (n=33) | +0.4 [-1.2, +2.1] (n=137) | -0.4 [-1.0, +0.3] (n=244) | -0.7 [-1.7, +0.4] (n=587) | +7.3* [+1.7, +12.8] (n=221) | +0.4 [-1.5, +2.3] (n=889) | +0.3 [-0.4, +1.0] (n=574) | +0.2 [-1.2, +1.6] (n=1177) |
| snow_day | -5.4 [-12.3, +1.5] (n=16) | -5.8* [-10.1, -1.6] (n=16) | -14.6* [-20.8, -8.4] (n=11) | n/a | -3.6 [-10.2, +3.1] (n=14) | -18.2* [-20.9, -15.4] (n=18) | -8.6* [-14.0, -3.1] (n=37) | -30.9* [-41.5, -20.2] (n=26) | -16.5* [-22.2, -10.9] (n=63) | -9.2* [-14.5, -4.0] (n=36) | -34.4* [-41.3, -27.5] (n=112) |
| snow_day net over 4 days | -10.2* [-16.4, -3.9] (n=16) | -10.2* [-18.8, -1.6] (n=16) | -35.0* [-54.5, -15.4] (n=9) | n/a | -12.7 [-26.9, +1.4] (n=12) | -27.7* [-34.9, -20.4] (n=18) | -15.6* [-27.1, -4.1] (n=35) | +2.8 [-11.7, +17.3] (n=23) | -13.8* [-24.0, -3.6] (n=59) | -16.9* [-27.9, -6.0] (n=33) | -73.8* [-93.3, -54.4] (n=107) |

### 2g. Does activity come back? Same-day effect, the next three days, and the day before (placebo), apr_oct

| weather term | card_food | card_retail | ot_diners | ot_outdoor_only | ot_online_only | gmob_retail_rec | subway_eve_dining | bb_peds | ferry | subway | bike_bridges |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rain_day | -0.1 [-2.6, +2.4] (n=138) | -1.5 [-3.9, +0.9] (n=138) | -5.1* [-6.6, -3.6] (n=177) | -24.4* [-31.6, -17.2] (n=29) | -1.7 [-3.7, +0.4] (n=85) | -4.4* [-4.9, -3.8] (n=187) | -4.6* [-5.8, -3.4] (n=388) | -21.1* [-26.9, -15.3] (n=146) | -25.5* [-27.8, -23.1] (n=597) | -2.6* [-3.3, -1.9] (n=389) | -23.5* [-25.1, -21.8] (n=759) |
| rain_day_lag1 | +1.2 [-0.7, +3.1] (n=136) | +2.3 [-0.2, +4.7] (n=136) | -0.4 [-1.8, +1.0] (n=169) | +1.3 [-10.4, +13.1] (n=30) | +0.2 [-2.3, +2.7] (n=88) | +0.5 [-0.4, +1.3] (n=184) | +1.4* [+0.2, +2.6] (n=387) | +8.1* [+3.5, +12.8] (n=146) | -0.4 [-2.4, +1.5] (n=593) | -0.1 [-0.9, +0.8] (n=387) | -1.1 [-2.5, +0.2] (n=762) |
| rain_day_lag2 | +1.8 [-0.5, +4.0] (n=133) | -2.3 [-4.5, +0.0] (n=133) | +0.7 [-0.6, +2.0] (n=170) | +10.1* [+2.1, +18.0] (n=28) | -0.7 [-2.7, +1.3] (n=82) | +0.8* [+0.2, +1.5] (n=182) | +1.5* [+0.5, +2.5] (n=381) | +2.9 [-1.8, +7.6] (n=145) | +1.2 [-0.8, +3.2] (n=588) | +0.9* [+0.4, +1.5] (n=381) | +1.0 [-0.5, +2.5] (n=753) |
| rain_day_lag3 | +0.2 [-2.1, +2.6] (n=130) | +1.5 [-1.2, +4.2] (n=130) | -0.1 [-1.5, +1.3] (n=164) | +8.6 [-0.2, +17.5] (n=27) | -1.3 [-3.8, +1.1] (n=82) | +0.3 [-0.6, +1.1] (n=179) | +0.6 [-0.4, +1.6] (n=377) | +4.3 [-1.0, +9.6] (n=146) | +1.6 [-0.6, +3.8] (n=585) | +0.5 [-0.2, +1.2] (n=379) | +1.1 [-0.7, +2.8] (n=752) |
| rain_day lags 1-3 | +3.3 [-0.1, +6.6] (n=130) | +1.5 [-2.7, +5.8] (n=130) | +0.1 [-2.7, +3.0] (n=164) | +20.0* [+0.1, +40.0] (n=27) | -1.8 [-6.0, +2.3] (n=82) | +1.6* [+0.0, +3.1] (n=179) | +3.4* [+1.3, +5.6] (n=377) | +15.3* [+6.7, +24.0] (n=145) | +2.3 [-1.5, +6.2] (n=585) | +1.4 [-0.0, +2.7] (n=379) | +0.9 [-2.1, +3.9] (n=752) |
| rain_day net over 4 days | +3.2 [-1.5, +7.8] (n=130) | +0.0 [-4.9, +5.0] (n=130) | -4.9* [-8.8, -1.0] (n=164) | -4.4 [-26.3, +17.5] (n=27) | -3.5 [-8.3, +1.3] (n=82) | -2.8* [-4.7, -0.9] (n=179) | -1.1 [-3.7, +1.4] (n=377) | -5.8 [-15.0, +3.5] (n=145) | -23.1* [-27.4, -18.8] (n=585) | -1.3 [-3.1, +0.6] (n=379) | -22.6* [-26.0, -19.1] (n=752) |
| rain_day_lead1 | -1.2 [-2.9, +0.6] (n=138) | +0.7 [-1.2, +2.6] (n=138) | -1.1 [-2.6, +0.3] (n=170) | +3.4 [-1.5, +8.4] (n=28) | +0.8 [-1.6, +3.1] (n=85) | -0.7* [-1.4, -0.0] (n=182) | -0.6 [-1.7, +0.4] (n=384) | +2.3 [-3.3, +7.9] (n=147) | -1.7 [-3.8, +0.4] (n=593) | +0.4 [-0.3, +1.0] (n=385) | -1.2 [-2.6, +0.2] (n=764) |

### 2h. Rain days split by whether any rain fell 11:00-22:00 local, all

| series | rank | days | rain_in_bh | rain_only_off_hours | snow_day |
|---|---|---|---|---|---|
| card_food | 1 | 573 | -1.1 [-3.4, +1.2] (n=125) | -0.6 [-3.3, +2.0] (n=62) | -6.8* [-13.5, -0.0] (n=16) |
| card_retail | 1 | 573 | -0.8 [-3.0, +1.4] (n=125) | +0.9 [-2.2, +4.1] (n=62) | -5.9* [-10.1, -1.8] (n=16) |
| ot_diners | 2 | 754 | -6.8* [-8.3, -5.2] (n=170) | +1.9 [-1.2, +5.0] (n=82) | -16.2* [-23.7, -8.7] (n=11) |
| ot_outdoor_only | 2 | 108 | -19.7* [-28.2, -11.2] (n=24) | +3.5 [-9.6, +16.6] (n=12) | n/a |
| ot_online_only | 2 | 425 | -1.6 [-3.5, +0.4] (n=85) | -1.3 [-4.1, +1.6] (n=46) | -4.2 [-10.5, +2.1] (n=14) |
| gmob_retail_rec | 3 | 757 | -6.3* [-7.4, -5.3] (n=167) | -0.7 [-1.6, +0.2] (n=79) | -21.5* [-25.2, -17.7] (n=18) |
| subway_eve_dining | 4 | 1,789 | -6.1* [-7.4, -4.9] (n=376) | -0.7 [-1.6, +0.3] (n=204) | -10.3* [-15.9, -4.6] (n=37) |
| bb_peds | 5 | 582 | -36.9* [-43.4, -30.4] (n=136) | -1.4 [-6.3, +3.4] (n=78) | -40.6* [-56.5, -24.6] (n=25) |
| ferry | 5 | 2,594 | -31.2* [-34.2, -28.2] (n=567) | -11.0* [-13.4, -8.5] (n=312) | -27.6* [-33.8, -21.4] (n=63) |
| subway | 5 | 1,744 | -3.5* [-4.3, -2.7] (n=365) | -1.2* [-2.1, -0.3] (n=202) | -10.3* [-15.8, -4.7] (n=36) |
| bike_bridges | 5 | 3,579 | -31.7* [-34.3, -29.2] (n=733) | -10.0* [-12.5, -7.6] (n=420) | -45.5* [-53.4, -37.6] (n=106) |

### 2h. Rain days split by whether any rain fell 11:00-22:00 local, apr_oct

| series | rank | days | rain_in_bh | rain_only_off_hours |
|---|---|---|---|---|
| card_food | 1 | 352 | -0.2 [-3.1, +2.8] (n=94) | -0.4 [-3.6, +2.8] (n=42) |
| card_retail | 1 | 352 | -1.2 [-3.8, +1.4] (n=94) | +0.2 [-4.0, +4.3] (n=42) |
| ot_diners | 2 | 482 | -7.4* [-9.2, -5.7] (n=123) | -0.4 [-2.5, +1.7] (n=48) |
| ot_outdoor_only | 2 | 78 | -21.0* [-30.6, -11.4] (n=22) | -9.4* [-18.8, -0.1] (n=7) |
| ot_online_only | 2 | 243 | -1.6 [-3.9, +0.6] (n=55) | -2.3 [-5.6, +0.9] (n=29) |
| gmob_retail_rec | 3 | 499 | -6.0* [-7.0, -5.1] (n=129) | -1.1* [-2.1, -0.0] (n=55) |
| subway_eve_dining | 4 | 1,107 | -6.9* [-8.4, -5.3] (n=254) | -0.4 [-1.4, +0.6] (n=129) |
| bb_peds | 5 | 338 | -36.0* [-44.2, -27.7] (n=89) | -1.5 [-6.2, +3.3] (n=57) |
| ferry | 5 | 1,626 | -37.8* [-41.1, -34.5] (n=384) | -14.7* [-17.6, -11.8] (n=208) |
| subway | 5 | 1,110 | -3.4* [-4.4, -2.5] (n=255) | -1.0* [-1.9, -0.1] (n=129) |
| bike_bridges | 5 | 2,162 | -35.1* [-38.1, -32.2] (n=473) | -13.9* [-16.3, -11.6] (n=278) |

## 3. Timing mismatch: calendar-day rain versus rain in business hours (hourly data)

Of the days on which the contract pays: share with no measurable rain 11:00-22:00 local, none 17:00-22:00, and under 1 mm 18:00-01:00 (Iturbide's loss window). The reverse, bh_rain_days_without_payout, is the share of days with rain 11:00-22:00 on which the contract does not pay.

| sample | payout_rule | n_days | payout_days | payout_day_share | no_rain_11_22 | no_rain_17_22 | under_1mm_18_01 | share_of_volume_11_22 | mean_wet_hours_of_11 | bh_rain_days | bh_rain_days_without_payout | hourly_vs_daily_wet_agree |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all year | listed: pays above 0 in, trace = no rain (since 2026-07-15) | 4,981 | 1,749 | 35% | 35% | 55% | 63% | 49% | 2.4 | 1,130 | 0% | 100% |
| all year | listed before 2026-07-15: trace also pays | 4,981 | 2,194 | 44% | 48% | 64% | 70% | 49% | 1.9 | 1,130 | 0% | 100% |
| all year | not listed: pays at 0.10 in or more | 4,981 | 1,096 | 22% | 24% | 45% | 52% | 49% | 3.4 | 1,130 | 26% | 100% |
| all year | not listed: pays at 0.25 in or more | 4,981 | 756 | 15% | 18% | 38% | 46% | 50% | 4.1 | 1,130 | 45% | 100% |
| all year | not listed: pays at 0.50 in or more | 4,981 | 458 | 9% | 14% | 34% | 41% | 51% | 4.8 | 1,130 | 65% | 100% |
| Apr-Oct | listed: pays above 0 in, trace = no rain (since 2026-07-15) | 2,972 | 1,034 | 35% | 35% | 55% | 62% | 51% | 2.2 | 669 | 0% | 99% |
| Apr-Oct | listed before 2026-07-15: trace also pays | 2,972 | 1,309 | 44% | 49% | 64% | 70% | 51% | 1.7 | 669 | 0% | 99% |
| Apr-Oct | not listed: pays at 0.10 in or more | 2,972 | 661 | 22% | 25% | 45% | 51% | 51% | 3.0 | 669 | 26% | 99% |
| Apr-Oct | not listed: pays at 0.25 in or more | 2,972 | 453 | 15% | 21% | 39% | 44% | 52% | 3.5 | 669 | 46% | 99% |
| Apr-Oct | not listed: pays at 0.50 in or more | 2,972 | 279 | 9% | 17% | 35% | 39% | 53% | 4.1 | 669 | 65% | 99% |
| May-Sep | listed: pays above 0 in, trace = no rain (since 2026-07-15) | 2,124 | 746 | 35% | 34% | 53% | 60% | 53% | 2.1 | 490 | 0% | 99% |
| May-Sep | listed before 2026-07-15: trace also pays | 2,124 | 947 | 45% | 48% | 63% | 68% | 53% | 1.6 | 490 | 0% | 99% |
| May-Sep | not listed: pays at 0.10 in or more | 2,124 | 500 | 24% | 27% | 45% | 50% | 53% | 2.7 | 490 | 25% | 99% |
| May-Sep | not listed: pays at 0.25 in or more | 2,124 | 345 | 16% | 22% | 39% | 44% | 54% | 3.3 | 490 | 45% | 99% |
| May-Sep | not listed: pays at 0.50 in or more | 2,124 | 206 | 10% | 18% | 35% | 39% | 55% | 3.7 | 490 | 66% | 99% |
| Apr-Oct, Fri-Sun | listed: pays above 0 in, trace = no rain (since 2026-07-15) | 1,274 | 445 | 35% | 35% | 54% | 62% | 49% | 2.2 | 291 | 0% | 100% |
| Apr-Oct, Fri-Sun | listed before 2026-07-15: trace also pays | 1,274 | 553 | 43% | 47% | 63% | 70% | 49% | 1.8 | 291 | 0% | 100% |
| Apr-Oct, Fri-Sun | not listed: pays at 0.10 in or more | 1,274 | 285 | 22% | 25% | 45% | 50% | 49% | 3.1 | 291 | 26% | 100% |
| Apr-Oct, Fri-Sun | not listed: pays at 0.25 in or more | 1,274 | 195 | 15% | 22% | 39% | 43% | 49% | 3.6 | 291 | 48% | 100% |
| Apr-Oct, Fri-Sun | not listed: pays at 0.50 in or more | 1,274 | 123 | 10% | 16% | 36% | 39% | 51% | 4.2 | 291 | 65% | 100% |

## 4. Kalshi NYC contracts as listed (public API)

- KXHIGHNY: "Highest temperature in NYC", daily, settlement source ['The Weather Company'], fee quadratic x1, terms https://assets.kalshi.com/contract_terms/GLOBALTEMPERATURE.pdf
- KXRAIN: "Where will it rain daily", daily, settlement source ['The Weather Company'], fee quadratic x1, terms https://assets.kalshi.com/contract_terms/RAINGLOBALPERIOD.pdf
- KXRAINNYC: "NYC rain", daily, settlement source ['NWS Climatological Report NY'], fee quadratic x1, terms https://assets.kalshi.com/contract_terms/RAINNYC.pdf
- KXRAINNYCM: "Monthly rain in New York", monthly, settlement source ['NWS Climatological Report NY'], fee quadratic x1, terms https://assets.kalshi.com/contract_terms/RAINNYCM.pdf

Open NYC markets at pull time:

| series | ticker | sub_title | strike_type | floor | cap | yes_bid | yes_ask | volume | open_time | close_time |
|---|---|---|---|---|---|---|---|---|---|---|
| KXHIGHNY | KXHIGHNY-26NOV28-T52 | 51° or below | less | n/a | 52 | 0.22 | 0.25 | 30781.71 | 2026-11-27T15:00:00Z | 2026-11-29T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV28-B52.5 | 52° to 53° | between | 52 | 53 | 0.74 | 0.75 | 22805.17 | 2026-11-27T15:00:00Z | 2026-11-29T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV28-B54.5 | 54° to 55° | between | 54 | 55 | 0.01 | 0.02 | 10691.98 | 2026-11-27T15:00:00Z | 2026-11-29T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV28-B56.5 | 56° to 57° | between | 56 | 57 | 0.00 | 0.01 | 4162.71 | 2026-11-27T15:00:00Z | 2026-11-29T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV28-B58.5 | 58° to 59° | between | 58 | 59 | 0.00 | 0.01 | 411.87 | 2026-11-27T15:00:00Z | 2026-11-29T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV28-T59 | 60° or above | greater | 59 | n/a | 0.00 | 0.01 | 412.87 | 2026-11-27T15:00:00Z | 2026-11-29T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV29-T53 | 52° or below | less | n/a | 53 | 0.01 | 0.02 | 328.95 | 2026-11-28T15:00:00Z | 2026-11-30T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV29-B53.5 | 53° to 54° | between | 53 | 54 | 0.08 | 0.09 | 413.64 | 2026-11-28T15:00:00Z | 2026-11-30T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV29-B55.5 | 55° to 56° | between | 55 | 56 | 0.41 | 0.42 | 267.18 | 2026-11-28T15:00:00Z | 2026-11-30T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV29-B57.5 | 57° to 58° | between | 57 | 58 | 0.48 | 0.49 | 672.72 | 2026-11-28T15:00:00Z | 2026-11-30T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV29-B59.5 | 59° to 60° | between | 59 | 60 | 0.03 | 0.04 | 416.91 | 2026-11-28T15:00:00Z | 2026-11-30T06:00:00Z |
| KXHIGHNY | KXHIGHNY-26NOV29-T60 | 61° or above | greater | 60 | n/a | 0.00 | 0.01 | 440 | 2026-11-28T15:00:00Z | 2026-11-30T06:00:00Z |
| KXRAIN | KXRAIN-26NOV28-NYC | New York City | greater | 0.00 | n/a | 0.01 | 0.03 | 9187.14 | 2026-11-27T10:11:00Z | 2026-11-29T05:00:00Z |
| KXRAIN | KXRAIN-26NOV29-NYC | New York City | greater | 0.00 | n/a | 0.07 | 0.09 | 5364.09 | 2026-11-28T10:10:00Z | 2026-11-30T05:00:00Z |

KXHIGHNY rule text: If the maximum temperature recorded at New York City (CLINYC) for Nov 28, 2026, is less than 52° fahrenheit according to The Weather Company, then the market resolves to Yes. Early close: The Last Trading Time will be 11:59 PM local time on November 28, 2026 regardless of any data releases or events occurring. Expiration will occur on the sooner of the first 7:00 or 8:00
AM ET following the release of the data for November 28, 2026, or one week after November 28, 2026.

KXRAIN rule text: If the total precipitation at CLINYC in New York City in Nov 28, 2026 is strictly greater than 0 inches, then the market resolves to Yes. Early close: This market will close and expire early if the event occurs.

| item | value | note |
|---|---|---|
| KXHIGHNY events pulled | 1,936 | 2021-08-06 to 2026-11-27 |
| KXHIGHNY events with the standard ladder (2 tails + 4 two-degree brackets) and one winner | 1,408 | used in the hedge test |
| ladder width, low-tail cap to high-tail floor (F), median | 8 | the four brackets span 8F |
| share of days settling in low tail | 0.085 |  |
| share of days settling in bracket 1 | 0.154 |  |
| share of days settling in bracket 2 | 0.261 |  |
| share of days settling in bracket 3 | 0.261 |  |
| share of days settling in bracket 4 | 0.158 |  |
| share of days settling in high tail | 0.082 |  |
| KXHIGHNY settlement value equals ACIS Central Park tmax, share of days | 0.995 | n=1313 |
| KXHIGHNY settlement minus ACIS tmax, mean absolute (F) | 0.008 |  |
| corr(ladder centre, same-day ACIS tmax) | 0.984 | the ladder is re-centred on the forecast every day |
| sd of ACIS tmax minus ladder centre (F) | 3.131 | what the ladder can pay on |
| sd of ACIS tmax anomaly from normal on the same days (F) | 8.194 | what a business is exposed to |
| share of the anomaly variance already in the ladder centre when the market opens | 0.854 | 1 - Var(tmax - centre) / Var(anomaly): the part no day-ahead contract can pay on at a fair price |
| share of days the high lands outside the four brackets (a tail pays) | 0.166 |  |
| NYC daily rain markets pulled (KXRAINNYC, legacy RAINNYC, KXRAIN-NYC) | 999 | 2021-09-08 to 2026-11-27 |
| share settled Yes | 0.398 | payout frequency = fair premium per $1 before any loading |
| rain market result matches the ACIS record under the rule in force, share | 0.958 | trace counted as rain before 2026-07-15; n=972 |
| days where the result was Yes on a trace-only day | 81 | old rule |
| KXHIGHNY NYC open markets with a two-sided quote at pull time | 8 | snapshot, not a history |
| KXHIGHNY NYC median quoted spread ($ per $1 contract) | 0.010 | snapshot |
| KXRAIN NYC open markets with a two-sided quote at pull time | 2 | snapshot, not a history |
| KXRAIN NYC median quoted spread ($ per $1 contract) | 0.020 | snapshot |

## 5. Hedge test, leave-one-year-out. PRICE, FEES AND LIQUIDITY ARE IGNORED: payouts are net of a locally fair premium with no loading.

weather_share_of_total = variance share that all weather terms together predict out of sample (the ceiling for any weather contract). he_total = share of total day-to-day variance the contract removes; he_weather = share of the weather-driven part. 90% intervals from month blocks.

### 5a. Daily level, all days, every contract

| series | rank | contract | status | n_days | folds | sd_dev_pct | weather_share_of_total | he_total_90 | he_weather_90 | shortfall_cut | rain_coef_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ot_diners | 2 | daily rain yes/no | listed | 774 | 3 years | 13.0 | 8.2% | 3.5% [1.4, 7.0] | 14.8% [7.5, 25.6] | 2.8% | -4.5 |
| ot_diners | 2 | daily rain yes/no (ladder days) | listed | 311 | 4 quarters | 10.4 | -1.6% | 5.6% [2.7, 13.3] | 24.3% [18.1, 37.1] | 5.1% | -4.9 |
| ot_diners | 2 | daily high-temp ladder (6 markets) | listed | 311 | 4 quarters | 10.4 | -1.6% | -3.6% [-7.3, -2.1] | -4.1% [-11.2, 1.4] | -2.5% | n/a |
| ot_diners | 2 | rain + high-temp ladder | listed | 311 | 4 quarters | 10.4 | -1.6% | 2.2% [0.1, 6.0] | 19.2% [13.9, 27.9] | 2.5% | -5.0 |
| ot_diners | 2 | fixed temperature thresholds (not listed) | hypothetical | 774 | 3 years | 13.0 | 8.2% | 0.5% [-6.6, 5.5] | 9.1% [-4.0, 22.7] | -0.7% | n/a |
| ot_diners | 2 | rain + fixed thresholds (not listed) | hypothetical | 774 | 3 years | 13.0 | 8.2% | 4.8% [-1.6, 10.1] | 27.4% [13.0, 44.2] | 2.3% | -5.1 |
| ot_diners | 2 | rain amount contract, 0.25 in steps (not listed) | hypothetical | 774 | 3 years | 13.0 | 8.2% | 5.9% [3.4, 9.7] | 52.1% [39.4, 72.5] | 3.0% | n/a |
| ot_online_only | 2 | daily rain yes/no | listed | 439 | 6 quarters | 9.5 | -14.4% | -0.2% [-1.5, 1.1] | 4.0% [-0.2, 7.0] | 0.4% | -1.3 |
| ot_online_only | 2 | daily rain yes/no (ladder days) | listed | 403 | 6 quarters | 9.1 | -15.7% | -0.4% [-1.6, 0.9] | 3.5% [-0.4, 6.8] | 0.2% | -1.2 |
| ot_online_only | 2 | daily high-temp ladder (6 markets) | listed | 403 | 6 quarters | 9.1 | -15.7% | 0.5% [-4.4, 4.3] | -26.7% [-57.0, -10.6] | -0.4% | n/a |
| ot_online_only | 2 | rain + high-temp ladder | listed | 403 | 6 quarters | 9.1 | -15.7% | 0.3% [-4.8, 4.0] | -23.9% [-57.4, -5.6] | -0.1% | -1.0 |
| ot_online_only | 2 | fixed temperature thresholds (not listed) | hypothetical | 439 | 6 quarters | 9.5 | -14.4% | -1.8% [-6.0, 1.5] | 26.8% [0.6, 45.7] | -1.2% | n/a |
| ot_online_only | 2 | rain + fixed thresholds (not listed) | hypothetical | 439 | 6 quarters | 9.5 | -14.4% | -2.1% [-5.8, 1.0] | 32.8% [3.7, 53.0] | -1.1% | -1.3 |
| ot_online_only | 2 | rain amount contract, 0.25 in steps (not listed) | hypothetical | 439 | 6 quarters | 9.5 | -14.4% | -2.0% [-5.8, 1.4] | 51.9% [43.2, 62.6] | -1.2% | n/a |
| gmob_retail_rec | 3 | daily rain yes/no | listed | 763 | 3 years | 7.4 | 39.4% | 16.4% [13.4, 20.2] | 29.5% [23.8, 40.9] | 8.6% | -5.8 |
| gmob_retail_rec | 3 | fixed temperature thresholds (not listed) | hypothetical | 763 | 3 years | 7.4 | 39.4% | 7.3% [2.8, 10.1] | 10.0% [3.4, 14.4] | 3.8% | n/a |
| gmob_retail_rec | 3 | rain + fixed thresholds (not listed) | hypothetical | 763 | 3 years | 7.4 | 39.4% | 25.9% [21.5, 29.8] | 42.0% [36.8, 53.8] | 14.4% | -6.0 |
| gmob_retail_rec | 3 | rain amount contract, 0.25 in steps (not listed) | hypothetical | 763 | 3 years | 7.4 | 39.4% | 38.0% [23.2, 48.7] | 87.2% [77.6, 91.5] | 17.0% | n/a |
| subway_eve_dining | 4 | daily rain yes/no | listed | 1,804 | 7 years | 10.0 | 15.7% | 5.1% [3.2, 7.0] | 27.0% [21.5, 34.4] | 2.1% | -4.5 |
| subway_eve_dining | 4 | daily rain yes/no (ladder days) | listed | 1,232 | 4 years | 9.8 | 11.9% | 5.5% [3.0, 8.0] | 33.8% [25.9, 40.9] | 2.5% | -4.7 |
| subway_eve_dining | 4 | daily high-temp ladder (6 markets) | listed | 1,232 | 4 years | 9.8 | 11.9% | 1.9% [0.1, 3.7] | -6.2% [-12.2, -0.4] | 1.1% | n/a |
| subway_eve_dining | 4 | rain + high-temp ladder | listed | 1,232 | 4 years | 9.8 | 11.9% | 6.2% [3.7, 9.1] | 23.6% [15.5, 30.4] | 2.1% | -4.3 |
| subway_eve_dining | 4 | fixed temperature thresholds (not listed) | hypothetical | 1,804 | 7 years | 10.0 | 15.7% | 2.2% [0.5, 3.7] | 11.6% [8.2, 15.9] | 1.4% | n/a |
| subway_eve_dining | 4 | rain + fixed thresholds (not listed) | hypothetical | 1,804 | 7 years | 10.0 | 15.7% | 7.8% [5.6, 10.0] | 41.4% [35.1, 49.0] | 3.5% | -4.8 |
| subway_eve_dining | 4 | rain amount contract, 0.25 in steps (not listed) | hypothetical | 1,804 | 7 years | 10.0 | 15.7% | 12.8% [7.4, 18.1] | 80.9% [75.2, 85.1] | 4.3% | n/a |
| bb_peds | 5 | daily rain yes/no | listed | 589 | 3 years | 35.9 | 30.7% | 13.2% [8.5, 19.3] | 28.4% [21.3, 37.9] | 8.1% | -25.1 |
| bb_peds | 5 | fixed temperature thresholds (not listed) | hypothetical | 589 | 3 years | 35.9 | 30.7% | 5.9% [3.6, 8.3] | 13.1% [4.6, 19.8] | 3.4% | n/a |
| bb_peds | 5 | rain + fixed thresholds (not listed) | hypothetical | 589 | 3 years | 35.9 | 30.7% | 20.8% [16.7, 26.0] | 46.2% [40.7, 52.2] | 12.9% | -26.6 |
| bb_peds | 5 | rain amount contract, 0.25 in steps (not listed) | hypothetical | 589 | 3 years | 35.9 | 30.7% | 23.9% [17.6, 31.4] | 73.5% [66.5, 80.0] | 14.4% | n/a |
| ferry | 5 | daily rain yes/no | listed | 2,615 | 10 years | 28.0 | 45.6% | 18.8% [16.0, 21.9] | 39.9% [36.2, 43.7] | 10.4% | -24.1 |
| ferry | 5 | daily rain yes/no (ladder days) | listed | 1,221 | 4 years | 29.3 | 43.8% | 21.6% [18.0, 25.4] | 46.9% [41.5, 52.1] | 12.7% | -27.5 |
| ferry | 5 | daily high-temp ladder (6 markets) | listed | 1,221 | 4 years | 29.3 | 43.8% | 6.3% [3.0, 9.5] | 10.4% [5.4, 14.7] | 3.0% | n/a |
| ferry | 5 | rain + high-temp ladder | listed | 1,221 | 4 years | 29.3 | 43.8% | 24.7% [21.3, 28.5] | 51.7% [46.8, 56.0] | 14.2% | -25.7 |
| ferry | 5 | fixed temperature thresholds (not listed) | hypothetical | 2,615 | 10 years | 28.0 | 45.6% | 6.9% [5.0, 8.8] | 13.0% [9.7, 16.1] | 3.9% | n/a |
| ferry | 5 | rain + fixed thresholds (not listed) | hypothetical | 2,615 | 10 years | 28.0 | 45.6% | 26.8% [24.0, 29.5] | 55.4% [52.9, 57.8] | 14.8% | -25.0 |
| ferry | 5 | rain amount contract, 0.25 in steps (not listed) | hypothetical | 2,615 | 10 years | 28.0 | 45.6% | 26.8% [23.8, 29.8] | 59.0% [55.1, 62.8] | 14.6% | n/a |
| subway | 5 | daily rain yes/no | listed | 1,759 | 6 years | 6.9 | 18.6% | 4.9% [3.2, 6.5] | 23.9% [18.0, 35.2] | 2.0% | -3.1 |
| subway | 5 | daily rain yes/no (ladder days) | listed | 1,236 | 4 years | 6.7 | 7.2% | 4.8% [2.6, 6.9] | 41.0% [31.1, 50.1] | 2.5% | -3.1 |
| subway | 5 | daily high-temp ladder (6 markets) | listed | 1,236 | 4 years | 6.7 | 7.2% | 0.3% [-0.9, 1.3] | -3.2% [-8.0, 1.2] | -0.2% | n/a |
| subway | 5 | rain + high-temp ladder | listed | 1,236 | 4 years | 6.7 | 7.2% | 4.4% [2.1, 6.6] | 34.3% [24.3, 43.4] | 1.9% | -2.9 |
| subway | 5 | fixed temperature thresholds (not listed) | hypothetical | 1,759 | 6 years | 6.9 | 18.6% | 1.4% [0.3, 2.5] | 7.1% [3.9, 11.1] | 0.5% | n/a |
| subway | 5 | rain + fixed thresholds (not listed) | hypothetical | 1,759 | 6 years | 6.9 | 18.6% | 6.8% [4.6, 8.8] | 33.2% [26.7, 46.2] | 2.6% | -3.3 |
| subway | 5 | rain amount contract, 0.25 in steps (not listed) | hypothetical | 1,759 | 6 years | 6.9 | 18.6% | 17.6% [9.1, 26.1] | 89.3% [84.9, 92.0] | 5.2% | n/a |
| bike_bridges | 5 | daily rain yes/no | listed | 3,649 | 14 years | 29.0 | 62.5% | 20.2% [17.3, 23.5] | 31.9% [28.2, 35.7] | 13.1% | -26.0 |
| bike_bridges | 5 | daily rain yes/no (ladder days) | listed | 1,097 | 4 years | 24.4 | 65.4% | 20.7% [14.0, 28.2] | 29.7% [22.6, 36.8] | 12.5% | -22.4 |
| bike_bridges | 5 | daily high-temp ladder (6 markets) | listed | 1,097 | 4 years | 24.4 | 65.4% | 7.7% [3.1, 12.0] | 11.7% [6.4, 16.4] | 2.5% | n/a |
| bike_bridges | 5 | rain + high-temp ladder | listed | 1,097 | 4 years | 24.4 | 65.4% | 25.5% [17.8, 32.6] | 37.4% [30.6, 44.1] | 14.0% | -21.1 |
| bike_bridges | 5 | fixed temperature thresholds (not listed) | hypothetical | 3,649 | 14 years | 29.0 | 62.5% | 18.9% [15.1, 22.4] | 27.1% [22.5, 31.4] | 9.6% | n/a |
| bike_bridges | 5 | rain + fixed thresholds (not listed) | hypothetical | 3,649 | 14 years | 29.0 | 62.5% | 43.3% [40.8, 45.5] | 65.2% [62.7, 67.7] | 24.7% | -28.7 |
| bike_bridges | 5 | rain amount contract, 0.25 in steps (not listed) | hypothetical | 3,649 | 14 years | 29.0 | 62.5% | 32.7% [29.1, 36.4] | 52.1% [48.0, 56.1] | 20.9% | n/a |

### 5a. Daily level, apr_oct, listed contracts (the rest are in nyc_hedge_daily.csv)

| series | rank | contract | status | n_days | folds | sd_dev_pct | weather_share_of_total | he_total_90 | he_weather_90 | shortfall_cut | rain_coef_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ot_diners | 2 | daily rain yes/no | listed | 493 | 3 years | 9.3 | 10.4% | 9.7% [6.1, 13.6] | 36.7% [27.3, 46.2] | 4.9% | -5.6 |
| ot_diners | 2 | daily rain yes/no (ladder days) | listed | 194 | 3 quarters | 7.4 | 11.9% | 14.9% [7.8, 21.0] | 32.6% [19.9, 42.8] | 6.9% | -5.7 |
| ot_diners | 2 | daily high-temp ladder (6 markets) | listed | 194 | 3 quarters | 7.4 | 11.9% | -6.8% [-12.2, -2.6] | -19.9% [-35.1, -6.0] | -2.5% | n/a |
| ot_diners | 2 | rain + high-temp ladder | listed | 194 | 3 quarters | 7.4 | 11.9% | 9.9% [2.4, 15.4] | 18.9% [3.7, 33.2] | 4.4% | -5.5 |
| ot_online_only | 2 | daily rain yes/no | listed | 245 | 4 quarters | 8.1 | -19.3% | -0.6% [-2.5, 1.8] | 4.4% [-12.0, 10.4] | 0.1% | -1.7 |
| ot_online_only | 2 | daily rain yes/no (ladder days) | listed | 245 | 4 quarters | 8.1 | -19.3% | -0.6% [-2.5, 1.7] | 4.4% [-14.7, 10.2] | 0.1% | -1.7 |
| ot_online_only | 2 | daily high-temp ladder (6 markets) | listed | 245 | 4 quarters | 8.1 | -19.3% | -5.0% [-14.0, 1.5] | -49.0% [-200.7, -5.9] | -2.4% | n/a |
| ot_online_only | 2 | rain + high-temp ladder | listed | 245 | 4 quarters | 8.1 | -19.3% | -4.2% [-13.5, 2.5] | -43.8% [-220.6, 1.9] | -1.8% | -1.3 |
| gmob_retail_rec | 3 | daily rain yes/no | listed | 505 | 3 years | 5.0 | 39.2% | 23.2% [17.7, 28.8] | 52.8% [46.5, 58.7] | 14.7% | -4.6 |
| subway_eve_dining | 4 | daily rain yes/no | listed | 1,113 | 6 years | 8.9 | 16.7% | 6.8% [3.8, 9.9] | 38.2% [33.9, 42.4] | 3.6% | -4.7 |
| subway_eve_dining | 4 | daily rain yes/no (ladder days) | listed | 797 | 4 years | 8.7 | 15.6% | 6.2% [1.8, 10.3] | 37.2% [31.4, 42.1] | 3.4% | -4.6 |
| subway_eve_dining | 4 | daily high-temp ladder (6 markets) | listed | 797 | 4 years | 8.7 | 15.6% | 2.7% [0.0, 5.5] | -7.6% [-13.9, -1.4] | 1.8% | n/a |
| subway_eve_dining | 4 | rain + high-temp ladder | listed | 797 | 4 years | 8.7 | 15.6% | 7.6% [3.1, 11.9] | 25.5% [16.9, 31.9] | 3.7% | -4.2 |
| bb_peds | 5 | daily rain yes/no | listed | 342 | 3 years | 28.4 | 39.1% | 16.1% [9.8, 22.0] | 33.6% [24.2, 44.5] | 11.3% | -21.7 |
| ferry | 5 | daily rain yes/no | listed | 1,636 | 9 years | 29.3 | 46.4% | 25.9% [22.4, 29.8] | 54.4% [50.3, 58.5] | 17.7% | -29.5 |
| ferry | 5 | daily rain yes/no (ladder days) | listed | 800 | 4 years | 31.2 | 42.7% | 26.6% [21.9, 31.3] | 56.9% [50.1, 63.2] | 18.4% | -32.7 |
| ferry | 5 | daily high-temp ladder (6 markets) | listed | 800 | 4 years | 31.2 | 42.7% | 5.4% [1.0, 9.4] | 8.2% [1.9, 13.5] | 2.7% | n/a |
| ferry | 5 | rain + high-temp ladder | listed | 800 | 4 years | 31.2 | 42.7% | 28.3% [24.2, 33.3] | 59.1% [53.3, 64.3] | 19.1% | -30.9 |
| subway | 5 | daily rain yes/no | listed | 1,116 | 6 years | 6.0 | 8.9% | 4.6% [2.1, 6.8] | 37.8% [32.9, 43.0] | 1.9% | -2.7 |
| subway | 5 | daily rain yes/no (ladder days) | listed | 800 | 4 years | 5.7 | 8.6% | 4.5% [1.3, 7.3] | 35.8% [28.1, 42.4] | 2.0% | -2.6 |
| subway | 5 | daily high-temp ladder (6 markets) | listed | 800 | 4 years | 5.7 | 8.6% | 0.1% [-1.7, 1.6] | -8.6% [-15.9, -2.6] | -0.4% | n/a |
| subway | 5 | rain + high-temp ladder | listed | 800 | 4 years | 5.7 | 8.6% | 3.8% [0.2, 6.7] | 24.2% [15.7, 32.4] | 1.2% | -2.4 |
| bike_bridges | 5 | daily rain yes/no | listed | 2,183 | 12 years | 23.2 | 63.3% | 34.6% [32.1, 37.2] | 48.7% [43.0, 54.3] | 22.7% | -27.3 |
| bike_bridges | 5 | daily rain yes/no (ladder days) | listed | 661 | 4 years | 20.4 | 69.7% | 35.3% [29.1, 41.0] | 50.1% [43.6, 57.1] | 21.5% | -24.6 |
| bike_bridges | 5 | daily high-temp ladder (6 markets) | listed | 661 | 4 years | 20.4 | 69.7% | 6.9% [-0.4, 12.8] | 9.7% [0.8, 16.6] | 2.5% | n/a |
| bike_bridges | 5 | rain + high-temp ladder | listed | 661 | 4 years | 20.4 | 69.7% | 38.5% [32.0, 43.9] | 54.9% [49.5, 59.7] | 22.0% | -23.6 |

### 5a. Daily level, weekend, listed contracts (the rest are in nyc_hedge_daily.csv)

| series | rank | contract | status | n_days | folds | sd_dev_pct | weather_share_of_total | he_total_90 | he_weather_90 | shortfall_cut | rain_coef_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ot_diners | 2 | daily rain yes/no | listed | 202 | 3 years | 14.3 | 10.4% | 6.1% [1.4, 11.6] | 26.5% [15.6, 39.5] | 3.4% | -6.2 |
| gmob_retail_rec | 3 | daily rain yes/no | listed | 203 | 3 years | 8.1 | -26.6% | 16.5% [9.8, 23.8] | 21.7% [12.6, 41.8] | 6.4% | -6.6 |
| subway_eve_dining | 4 | daily rain yes/no | listed | 488 | 7 years | 13.5 | 18.5% | 5.1% [1.3, 8.7] | 20.5% [14.1, 27.3] | 2.3% | -6.1 |
| subway_eve_dining | 4 | daily rain yes/no (ladder days) | listed | 333 | 4 years | 14.1 | 16.9% | 4.7% [0.2, 9.6] | 19.5% [8.4, 30.0] | 2.6% | -6.1 |
| subway_eve_dining | 4 | daily high-temp ladder (6 markets) | listed | 333 | 4 years | 14.1 | 16.9% | 4.3% [-1.0, 9.1] | -14.7% [-29.3, -1.7] | 1.6% | n/a |
| subway_eve_dining | 4 | rain + high-temp ladder | listed | 333 | 4 years | 14.1 | 16.9% | 4.8% [-1.3, 11.2] | -5.2% [-22.2, 9.3] | 1.3% | -4.6 |
| bb_peds | 5 | daily rain yes/no | listed | 158 | 3 years | 32.8 | 38.8% | 12.9% [4.4, 21.8] | 31.8% [20.5, 41.6] | 4.7% | -23.7 |
| ferry | 5 | daily rain yes/no | listed | 713 | 10 years | 38.3 | 55.6% | 22.3% [17.5, 27.0] | 39.3% [33.5, 44.7] | 13.2% | -35.8 |
| ferry | 5 | daily rain yes/no (ladder days) | listed | 334 | 4 years | 39.3 | 59.8% | 29.9% [21.5, 37.3] | 46.1% [39.3, 52.4] | 19.3% | -42.4 |
| ferry | 5 | daily high-temp ladder (6 markets) | listed | 334 | 4 years | 39.3 | 59.8% | 11.7% [5.4, 18.1] | 13.4% [5.1, 21.0] | 5.7% | n/a |
| ferry | 5 | rain + high-temp ladder | listed | 334 | 4 years | 39.3 | 59.8% | 33.3% [25.9, 40.2] | 50.7% [42.9, 57.4] | 19.5% | -38.3 |
| subway | 5 | daily rain yes/no | listed | 478 | 6 years | 8.3 | 34.2% | 11.6% [7.6, 15.9] | 32.5% [24.7, 43.4] | 6.9% | -5.6 |
| subway | 5 | daily rain yes/no (ladder days) | listed | 337 | 4 years | 8.1 | 22.3% | 10.7% [5.5, 16.6] | 36.9% [24.4, 47.5] | 8.3% | -5.3 |
| subway | 5 | daily high-temp ladder (6 markets) | listed | 337 | 4 years | 8.1 | 22.3% | 6.2% [1.5, 10.1] | -6.4% [-17.7, 4.8] | 2.3% | n/a |
| subway | 5 | rain + high-temp ladder | listed | 337 | 4 years | 8.1 | 22.3% | 11.3% [5.2, 17.9] | 20.2% [4.2, 32.8] | 6.2% | -4.4 |
| bike_bridges | 5 | daily rain yes/no | listed | 987 | 14 years | 31.6 | 62.8% | 16.4% [12.4, 20.4] | 25.6% [20.3, 30.6] | 10.9% | -25.1 |
| bike_bridges | 5 | daily rain yes/no (ladder days) | listed | 297 | 4 years | 28.1 | 64.9% | 20.6% [10.4, 31.1] | 28.8% [19.0, 38.3] | 14.4% | -24.9 |
| bike_bridges | 5 | daily high-temp ladder (6 markets) | listed | 297 | 4 years | 28.1 | 64.9% | 12.4% [6.1, 18.3] | 15.2% [7.4, 23.2] | 5.4% | n/a |
| bike_bridges | 5 | rain + high-temp ladder | listed | 297 | 4 years | 28.1 | 64.9% | 25.7% [14.9, 35.9] | 36.0% [25.6, 45.8] | 15.1% | -21.7 |

### 5b. Summed to calendar months (months with at least 18 usable days; a local baseline absorbs part of a persistently wet month)

| series | rank | target | contract | status | n_months | sd_month_pct | he_total | he_weather | weather_share_of_total |
|---|---|---|---|---|---|---|---|---|---|
| ot_diners | 2 | sum of daily deviations | daily rain yes/no | listed | 29 | 8.16 | -1.0% | 15.7% | 16.7% |
| ot_diners | 2 | sum of daily deviations | fixed temperature thresholds (not listed) | hypothetical | 29 | 8.16 | 23.0% | 42.0% | 16.7% |
| ot_diners | 2 | sum of daily deviations | rain + fixed thresholds (not listed) | hypothetical | 29 | 8.16 | 23.6% | 59.9% | 16.7% |
| ot_diners | 2 | sum of daily deviations | rain amount contract, 0.25 in steps (not listed) | hypothetical | 29 | 8.16 | 7.7% | 56.6% | 16.7% |
| ot_online_only | 2 | sum of daily deviations | daily rain yes/no | listed | 16 | 1.81 | 6.8% | -3.4% | -6.4% |
| ot_online_only | 2 | sum of daily deviations | daily rain yes/no (ladder days) | listed | 14 | 1.98 | 5.4% | 5.2% | -1.8% |
| ot_online_only | 2 | sum of daily deviations | daily high-temp ladder (6 markets) | listed | 14 | 1.98 | 1.6% | 4.1% | -1.8% |
| ot_online_only | 2 | sum of daily deviations | rain + high-temp ladder | listed | 14 | 1.98 | 5.1% | -1.6% | -1.8% |
| ot_online_only | 2 | sum of daily deviations | fixed temperature thresholds (not listed) | hypothetical | 16 | 1.81 | -2.2% | 37.4% | -6.4% |
| ot_online_only | 2 | sum of daily deviations | rain + fixed thresholds (not listed) | hypothetical | 16 | 1.81 | 5.9% | 40.9% | -6.4% |
| ot_online_only | 2 | sum of daily deviations | rain amount contract, 0.25 in steps (not listed) | hypothetical | 16 | 1.81 | 4.3% | 39.6% | -6.4% |
| gmob_retail_rec | 3 | sum of daily deviations | daily rain yes/no | listed | 27 | 2.63 | 9.4% | 37.9% | 34.3% |
| gmob_retail_rec | 3 | sum of daily deviations | fixed temperature thresholds (not listed) | hypothetical | 27 | 2.63 | 24.8% | 54.8% | 34.3% |
| gmob_retail_rec | 3 | sum of daily deviations | rain + fixed thresholds (not listed) | hypothetical | 27 | 2.63 | 35.3% | 85.2% | 34.3% |
| gmob_retail_rec | 3 | sum of daily deviations | rain amount contract, 0.25 in steps (not listed) | hypothetical | 27 | 2.63 | 29.9% | 89.6% | 34.3% |
| subway_eve_dining | 4 | sum of daily deviations | daily rain yes/no | listed | 66 | 3.36 | -2.4% | 17.9% | 9.7% |
| subway_eve_dining | 4 | sum of daily deviations | daily rain yes/no (ladder days) | listed | 44 | 2.99 | -0.0% | 35.2% | 4.1% |
| subway_eve_dining | 4 | sum of daily deviations | daily high-temp ladder (6 markets) | listed | 44 | 2.99 | -3.3% | -10.4% | 4.1% |
| subway_eve_dining | 4 | sum of daily deviations | rain + high-temp ladder | listed | 44 | 2.99 | -2.7% | 32.2% | 4.1% |
| subway_eve_dining | 4 | sum of daily deviations | fixed temperature thresholds (not listed) | hypothetical | 66 | 3.36 | 7.1% | 43.8% | 9.7% |
| subway_eve_dining | 4 | sum of daily deviations | rain + fixed thresholds (not listed) | hypothetical | 66 | 3.36 | 5.6% | 59.6% | 9.7% |
| subway_eve_dining | 4 | sum of daily deviations | rain amount contract, 0.25 in steps (not listed) | hypothetical | 66 | 3.36 | 3.4% | 70.3% | 9.7% |
| bb_peds | 5 | sum of daily deviations | daily rain yes/no | listed | 21 | 6.76 | -35.8% | -13.9% | -3.3% |
| bb_peds | 5 | sum of daily deviations | fixed temperature thresholds (not listed) | hypothetical | 21 | 6.76 | 16.7% | 29.3% | -3.3% |
| bb_peds | 5 | sum of daily deviations | rain + fixed thresholds (not listed) | hypothetical | 21 | 6.76 | -7.1% | 39.8% | -3.3% |
| bb_peds | 5 | sum of daily deviations | rain amount contract, 0.25 in steps (not listed) | hypothetical | 21 | 6.76 | -31.7% | 34.1% | -3.3% |
| ferry | 5 | sum of daily deviations | daily rain yes/no | listed | 95 | 7.52 | 4.5% | 29.5% | 25.5% |
| ferry | 5 | sum of daily deviations | daily rain yes/no (ladder days) | listed | 43 | 9.12 | 19.0% | 47.8% | 26.4% |
| ferry | 5 | sum of daily deviations | daily high-temp ladder (6 markets) | listed | 43 | 9.12 | -3.6% | -8.7% | 26.4% |
| ferry | 5 | sum of daily deviations | rain + high-temp ladder | listed | 43 | 9.12 | 16.7% | 46.2% | 26.4% |
| ferry | 5 | sum of daily deviations | fixed temperature thresholds (not listed) | hypothetical | 95 | 7.52 | 14.1% | 19.9% | 25.5% |
| ferry | 5 | sum of daily deviations | rain + fixed thresholds (not listed) | hypothetical | 95 | 7.52 | 19.2% | 49.1% | 25.5% |
| ferry | 5 | sum of daily deviations | rain amount contract, 0.25 in steps (not listed) | hypothetical | 95 | 7.52 | 9.2% | 40.3% | 25.5% |
| subway | 5 | sum of daily deviations | daily rain yes/no | listed | 64 | 2.72 | -2.7% | 16.2% | 11.3% |
| subway | 5 | sum of daily deviations | daily rain yes/no (ladder days) | listed | 44 | 2.39 | -2.3% | 48.2% | 3.7% |
| subway | 5 | sum of daily deviations | daily high-temp ladder (6 markets) | listed | 44 | 2.39 | -1.0% | -11.8% | 3.7% |
| subway | 5 | sum of daily deviations | rain + high-temp ladder | listed | 44 | 2.39 | -2.8% | 43.8% | 3.7% |
| subway | 5 | sum of daily deviations | fixed temperature thresholds (not listed) | hypothetical | 64 | 2.72 | 5.7% | 38.9% | 11.3% |
| subway | 5 | sum of daily deviations | rain + fixed thresholds (not listed) | hypothetical | 64 | 2.72 | 3.8% | 54.3% | 11.3% |
| subway | 5 | sum of daily deviations | rain amount contract, 0.25 in steps (not listed) | hypothetical | 64 | 2.72 | 6.5% | 87.0% | 11.3% |
| bike_bridges | 5 | sum of daily deviations | daily rain yes/no | listed | 133 | 7.36 | 6.0% | 18.3% | 65.7% |
| bike_bridges | 5 | sum of daily deviations | daily rain yes/no (ladder days) | listed | 39 | 6.26 | 10.4% | 36.0% | 56.5% |
| bike_bridges | 5 | sum of daily deviations | daily high-temp ladder (6 markets) | listed | 39 | 6.26 | -5.8% | -10.8% | 56.5% |
| bike_bridges | 5 | sum of daily deviations | rain + high-temp ladder | listed | 39 | 6.26 | 9.0% | 31.2% | 56.5% |
| bike_bridges | 5 | sum of daily deviations | fixed temperature thresholds (not listed) | hypothetical | 133 | 7.36 | 37.8% | 45.8% | 65.7% |
| bike_bridges | 5 | sum of daily deviations | rain + fixed thresholds (not listed) | hypothetical | 133 | 7.36 | 48.5% | 68.5% | 65.7% |
| bike_bridges | 5 | sum of daily deviations | rain amount contract, 0.25 in steps (not listed) | hypothetical | 133 | 7.36 | 15.7% | 32.0% | 65.7% |

### 5c. Model-implied weather-driven month against 1991-2020 normals, every month since 1991 (weather only; uses the section 2d coefficients)

sd_weather_month_pct = one standard deviation of the weather-driven change in a month's activity, in percent of the month. Cells = share of that variance each contract tracks, leave-one-year-out.

| series | months | n_months | sd_weather_month_pct | strip of daily rain contracts (rain-day count) | monthly rain ladder, above 1-8 in | rain-day count + monthly ladder | fixed temperature day counts (not listed) | rain-day count + fixed temperature counts (not listed) |
|---|---|---|---|---|---|---|---|---|
| ot_diners | all months | 430 | 1.42 | 7.2% | 14.8% | 14.9% | 77.5% | 84.9% |
| ot_diners | apr_oct | 252 | 0.82 | 43.0% | 48.6% | 57.5% | 26.8% | 56.8% |
| ot_online_only | all months | 430 | 0.52 | 4.5% | 14.3% | 13.8% | 34.2% | 43.4% |
| ot_online_only | apr_oct | 252 | 0.38 | 10.9% | 32.6% | 32.1% | 20.7% | 41.4% |
| gmob_retail_rec | all months | 430 | 1.18 | 15.6% | 18.3% | 21.3% | 71.2% | 86.8% |
| gmob_retail_rec | apr_oct | 252 | 0.73 | 61.2% | 47.5% | 68.2% | 21.7% | 69.5% |
| subway_eve_dining | all months | 430 | 0.94 | 17.3% | 32.4% | 33.4% | 56.8% | 75.4% |
| subway_eve_dining | apr_oct | 252 | 0.71 | 47.4% | 58.9% | 67.0% | 13.7% | 58.5% |
| bb_peds | all months | 430 | 5.84 | 20.9% | 26.9% | 30.4% | 55.0% | 76.8% |
| bb_peds | apr_oct | 252 | 4.50 | 48.4% | 45.1% | 57.7% | 17.0% | 62.9% |
| ferry | all months | 430 | 5.36 | 28.0% | 25.6% | 33.9% | 55.5% | 76.5% |
| ferry | apr_oct | 252 | 4.79 | 55.0% | 33.1% | 56.8% | 32.8% | 66.8% |
| subway | all months | 430 | 0.55 | 17.7% | 29.3% | 30.9% | 59.5% | 80.0% |
| subway | apr_oct | 252 | 0.40 | 53.7% | 62.7% | 73.2% | 10.5% | 61.9% |
| bike_bridges | all months | 430 | 7.09 | 15.5% | 17.5% | 20.7% | 72.1% | 86.4% |
| bike_bridges | apr_oct | 252 | 4.55 | 57.8% | 38.7% | 61.3% | 27.2% | 69.0% |

### 5d. Do rain-contract payout days line up with below-baseline days? Shortfall = activity below its baseline at all (2% and 5% cut-offs are in nyc_payout_alignment.csv). Iturbide: 69% of payouts on evenings with no rain-defined loss.

| series | rank | sample | n_days | payout_days | share_days_with_shortfall | payout_days_without_shortfall | shortfall_days_without_payout | mean_dev_payout_days_pct | mean_dev_other_days_pct | payout_days_dry_evening |
|---|---|---|---|---|---|---|---|---|---|---|
| ot_diners | 2 | all | 774 | 272 | 51% | 36% | 56% | -3.1 | +1.3 | 60% |
| ot_diners | 2 | apr_oct | 493 | 177 | 49% | 33% | 50% | -3.7 | +2.0 | 56% |
| ot_diners | 2 | weekend | 202 | 78 | 50% | 37% | 52% | -4.2 | +2.6 | 60% |
| ot_online_only | 2 | all | 439 | 150 | 51% | 40% | 60% | -0.9 | +0.5 | 61% |
| ot_online_only | 2 | apr_oct | 245 | 85 | 51% | 40% | 60% | -1.1 | +0.8 | 65% |
| gmob_retail_rec | 3 | all | 763 | 267 | 40% | 34% | 43% | -3.9 | +2.1 | 60% |
| gmob_retail_rec | 3 | apr_oct | 505 | 187 | 39% | 33% | 36% | -2.9 | +1.8 | 57% |
| gmob_retail_rec | 3 | weekend | 203 | 65 | 36% | 40% | 47% | -4.3 | +2.1 | 62% |
| subway_eve_dining | 4 | all | 1,804 | 624 | 46% | 42% | 57% | -2.8 | +1.6 | 61% |
| subway_eve_dining | 4 | apr_oct | 1,113 | 388 | 45% | 41% | 54% | -2.8 | +1.9 | 60% |
| subway_eve_dining | 4 | weekend | 488 | 184 | 48% | 43% | 56% | -3.3 | +2.4 | 57% |
| bb_peds | 5 | all | 589 | 239 | 49% | 30% | 42% | -13.6 | +11.3 | 62% |
| bb_peds | 5 | apr_oct | 342 | 147 | 44% | 33% | 35% | -9.2 | +12.8 | 61% |
| bb_peds | 5 | weekend | 158 | 59 | 46% | 32% | 45% | -14.2 | +9.5 | 59% |
| ferry | 5 | all | 2,615 | 948 | 51% | 25% | 47% | -14.9 | +8.1 | 61% |
| ferry | 5 | apr_oct | 1,636 | 598 | 46% | 25% | 41% | -15.8 | +12.3 | 60% |
| ferry | 5 | weekend | 713 | 267 | 51% | 23% | 44% | -22.4 | +12.3 | 58% |
| subway | 5 | all | 1,759 | 610 | 43% | 45% | 55% | -2.0 | +1.1 | 60% |
| subway | 5 | apr_oct | 1,116 | 389 | 42% | 46% | 55% | -1.7 | +1.0 | 60% |
| subway | 5 | weekend | 478 | 182 | 45% | 38% | 48% | -3.2 | +2.2 | 57% |
| bike_bridges | 5 | all | 3,649 | 1,280 | 45% | 27% | 43% | -16.6 | +8.8 | 62% |
| bike_bridges | 5 | apr_oct | 2,183 | 760 | 39% | 27% | 34% | -15.3 | +11.0 | 61% |
| bike_bridges | 5 | weekend | 987 | 356 | 47% | 29% | 45% | -15.8 | +8.8 | 60% |

### 5e. ROUGH COST LINE (labelled estimate, not part of the hedge test)

| spread_assumption | payout_frequency | taker_fee | half_spread | cost_per_contract | cost_per_dollar_of_payout | cost_per_dollar_landing_on_a_below_baseline_day |
|---|---|---|---|---|---|---|
| quoted spread of the 2 open NYC rain markets at pull time | 0.398 | 0.017 | 0.010 | 0.425 | 1.067 | 1.668 |
| Iturbide's median spread at noon the day before, $0.10 (doc 10) | 0.398 | 0.017 | 0.050 | 0.465 | 1.168 | 1.825 |

Payout frequency = share of 999 settled NYC daily rain markets that paid. Fee = 0.07 p (1 - p) per contract (doc 05). The last column divides by the 64% of payout days on which OpenTable diners (all channels) were below baseline. The market opens the day before, so its price already contains the forecast: a buyer pays close to $1 for a day that is forecast wet and can only be compensated for the day-ahead surprise.

### 5f. ONE DOLLAR ILLUSTRATION (assumptions, not data)

Assume a restaurant with $4,100 of sales on an average day ($1.5 million a year, the example in weather_sales_sensitivity.md) whose sales move one-for-one with OpenTable seated diners (all channels, 2021-07 to 2023). A rain day at -4.1% would be about -167 dollars of sales; a day with 0.5 inch or more at -9.3% about -380 dollars. Covers are not sales, the city-wide average is mostly indoor seats, and a patio-heavy venue would differ.

Figures: docs/figures/nyc_rain_effect_by_series.png, docs/figures/nyc_hedge_effectiveness.png

## 6. Robustness: rain-day and heavy-rain effects (percent, standard error) and the rain contract's daily HE under other settings

| variant | series | rain_day_pct | rain_day_se | heavy_rain_pct | heavy_rain_se | he_total_rain_contract | weather_share_of_total |
|---|---|---|---|---|---|---|---|
| default | card_food | -1.0 | 1.0 | -2.1 | 1.7 | n/a | n/a |
| baseline 3 weeks each side | card_food | -1.0 | 1.0 | -2.1 | 1.7 | n/a | n/a |
| baseline 6 weeks each side | card_food | -1.0 | 1.0 | -2.1 | 1.7 | n/a | n/a |
| Newey-West 14 lags | card_food | -1.0 | 1.0 | -2.1 | 1.6 | n/a | n/a |
| Newey-West 56 lags | card_food | -1.0 | 1.0 | -2.1 | 1.9 | n/a | n/a |
| default | card_retail | -0.3 | 1.1 | -0.5 | 1.7 | n/a | n/a |
| baseline 3 weeks each side | card_retail | -0.3 | 1.1 | -0.5 | 1.7 | n/a | n/a |
| baseline 6 weeks each side | card_retail | -0.3 | 1.1 | -0.5 | 1.7 | n/a | n/a |
| Newey-West 14 lags | card_retail | -0.3 | 1.1 | -0.5 | 1.7 | n/a | n/a |
| Newey-West 56 lags | card_retail | -0.3 | 1.0 | -0.5 | 1.6 | n/a | n/a |
| default | ot_diners | -4.1 | 0.8 | -9.3 | 1.5 | 3.5% | 8.2% |
| baseline 3 weeks each side | ot_diners | -4.3 | 0.8 | -8.9 | 1.5 | 5.2% | 7.3% |
| baseline 6 weeks each side | ot_diners | -3.5 | 1.0 | -9.5 | 1.5 | 2.0% | -21.2% |
| Newey-West 14 lags | ot_diners | -4.1 | 0.8 | -9.3 | 1.5 | 3.5% | 8.2% |
| Newey-West 56 lags | ot_diners | -4.1 | 0.8 | -9.3 | 1.4 | 3.5% | 8.2% |
| default | ot_outdoor_only | -13.3 | 5.5 | -25.6 | 10.2 | n/a | n/a |
| baseline 3 weeks each side | ot_outdoor_only | -12.5 | 5.5 | -24.2 | 9.1 | n/a | n/a |
| baseline 6 weeks each side | ot_outdoor_only | -13.4 | 4.2 | -23.9 | 10.5 | n/a | n/a |
| Newey-West 14 lags | ot_outdoor_only | -13.3 | 5.3 | -25.6 | 9.8 | n/a | n/a |
| Newey-West 56 lags | ot_outdoor_only | -13.3 | 6.0 | -25.6 | 11.0 | n/a | n/a |
| default | ot_online_only | -1.3 | 1.0 | -3.9 | 1.0 | -0.2% | -14.4% |
| baseline 3 weeks each side | ot_online_only | -1.3 | 1.0 | -3.7 | 0.9 | -0.3% | -17.7% |
| baseline 6 weeks each side | ot_online_only | -1.5 | 1.0 | -4.5 | 1.0 | -0.1% | -11.9% |
| Newey-West 14 lags | ot_online_only | -1.3 | 0.9 | -3.9 | 1.0 | -0.2% | -14.4% |
| Newey-West 56 lags | ot_online_only | -1.3 | 0.9 | -3.9 | 1.0 | -0.2% | -14.4% |
| default | gmob_retail_rec | -4.5 | 0.4 | -8.4 | 0.8 | 16.4% | 39.4% |
| baseline 3 weeks each side | gmob_retail_rec | -4.9 | 0.4 | -8.5 | 0.8 | 18.7% | 39.2% |
| baseline 6 weeks each side | gmob_retail_rec | -4.5 | 0.4 | -8.5 | 0.8 | 15.9% | 40.4% |
| Newey-West 14 lags | gmob_retail_rec | -4.5 | 0.4 | -8.4 | 0.8 | 16.4% | 39.4% |
| Newey-West 56 lags | gmob_retail_rec | -4.5 | 0.4 | -8.4 | 0.8 | 16.4% | 39.4% |
| default | subway_eve_dining | -4.2 | 0.5 | -9.7 | 1.0 | 5.1% | 15.7% |
| baseline 3 weeks each side | subway_eve_dining | -4.2 | 0.5 | -9.6 | 1.0 | 5.2% | 18.5% |
| baseline 6 weeks each side | subway_eve_dining | -4.1 | 0.5 | -9.6 | 1.0 | 4.8% | 16.8% |
| Newey-West 14 lags | subway_eve_dining | -4.2 | 0.5 | -9.7 | 1.0 | 5.1% | 15.7% |
| Newey-West 56 lags | subway_eve_dining | -4.2 | 0.5 | -9.7 | 1.0 | 5.1% | 15.7% |
| default | bb_peds | -23.3 | 2.7 | -53.4 | 4.8 | 13.2% | 30.7% |
| baseline 3 weeks each side | bb_peds | -23.6 | 3.0 | -54.2 | 5.2 | 14.1% | 38.3% |
| baseline 6 weeks each side | bb_peds | -24.1 | 2.6 | -50.5 | 4.7 | 14.4% | 29.1% |
| Newey-West 14 lags | bb_peds | -23.3 | 2.5 | -53.4 | 4.5 | 13.2% | 30.7% |
| Newey-West 56 lags | bb_peds | -23.3 | 2.8 | -53.4 | 5.4 | 13.2% | 30.7% |
| default | ferry | -23.9 | 1.3 | -41.1 | 2.0 | 18.8% | 45.6% |
| baseline 3 weeks each side | ferry | -23.2 | 1.3 | -40.5 | 2.0 | 18.2% | 45.7% |
| baseline 6 weeks each side | ferry | -22.8 | 1.3 | -39.8 | 1.9 | 17.5% | 45.6% |
| Newey-West 14 lags | ferry | -23.9 | 1.2 | -41.1 | 1.9 | 18.8% | 45.6% |
| Newey-West 56 lags | ferry | -23.9 | 1.5 | -41.1 | 1.9 | 18.8% | 45.6% |
| default | subway | -2.7 | 0.4 | -5.6 | 0.7 | 4.9% | 18.6% |
| baseline 3 weeks each side | subway | -2.8 | 0.4 | -5.8 | 0.7 | 5.2% | 23.1% |
| baseline 6 weeks each side | subway | -2.7 | 0.4 | -5.9 | 0.7 | 4.6% | 19.8% |
| Newey-West 14 lags | subway | -2.7 | 0.3 | -5.6 | 0.7 | 4.9% | 18.6% |
| Newey-West 56 lags | subway | -2.7 | 0.4 | -5.6 | 0.6 | 4.9% | 18.6% |
| default | bike_bridges | -23.9 | 1.1 | -44.4 | 1.8 | 20.2% | 62.5% |
| baseline 3 weeks each side | bike_bridges | -23.6 | 1.1 | -44.8 | 1.9 | 19.1% | 60.8% |
| baseline 6 weeks each side | bike_bridges | -23.7 | 1.1 | -43.6 | 1.8 | 20.5% | 64.6% |
| Newey-West 14 lags | bike_bridges | -23.9 | 1.0 | -44.4 | 1.6 | 20.2% | 62.5% |
| Newey-West 56 lags | bike_bridges | -23.9 | 1.2 | -44.4 | 2.0 | 20.2% | 62.5% |

## 7. Checks behind two data assumptions (card series un-smoothing; OpenTable base day)

| check | value | note |
|---|---|---|
| OpenTable capture 20231003082059 could not be parsed (truncated page) | 1.00 | skipped |
| OpenTable: dates present in more than one capture | 615 | later captures win |
| OpenTable 2023: largest and median difference between captures on the same date (percentage points) | 0.00 | median 0.00 over 243 dates; 0 = captures agree exactly |
| OpenTable 2024: largest and median difference between captures on the same date (percentage points) | 7.79 | median 0.00 over 366 dates; 0 = captures agree exactly |
| OpenTable 2025: largest and median difference between captures on the same date (percentage points) | 0.00 | median 0.00 over 6 dates; 0 = captures agree exactly |
| card_food: autocorrelation of the recovered week-over-week change at lag 1 days | 0.03 | a trailing 7-day average of independent days gives 0 at lags 1 and 14 and -0.5 at lag 7 |
| card_food: autocorrelation of the recovered week-over-week change at lag 7 days | -0.31 | a trailing 7-day average of independent days gives 0 at lags 1 and 14 and -0.5 at lag 7 |
| card_food: autocorrelation of the recovered week-over-week change at lag 14 days | 0.03 | a trailing 7-day average of independent days gives 0 at lags 1 and 14 and -0.5 at lag 7 |
| card_retail: autocorrelation of the recovered week-over-week change at lag 1 days | 0.02 | a trailing 7-day average of independent days gives 0 at lags 1 and 14 and -0.5 at lag 7 |
| card_retail: autocorrelation of the recovered week-over-week change at lag 7 days | -0.28 | a trailing 7-day average of independent days gives 0 at lags 1 and 14 and -0.5 at lag 7 |
| card_retail: autocorrelation of the recovered week-over-week change at lag 14 days | -0.07 | a trailing 7-day average of independent days gives 0 at lags 1 and 14 and -0.5 at lag 7 |
| OpenTable change on 2022-02-14 (Valentine's Day), percent | -16.79 | numerator is Valentine's Day |
| OpenTable change on 2023-02-14 (Valentine's Day), percent | 123.53 | numerator is Valentine's Day |
| OpenTable change on 2024-02-14 (Valentine's Day), percent | 112.31 | numerator is Valentine's Day |
| OpenTable change on 2025-02-14 (Valentine's Day), percent | 89.38 | numerator is Valentine's Day |
| OpenTable change on 2022-02-10, whose base day under the 364-day rule is 2019-02-14, percent | -64.19 | strongly negative if the rule is right: the denominator is a Valentine's Day |
| OpenTable change on 2023-02-13, whose base day under the 364-day rule is 2022-02-14, percent | -30.11 | strongly negative if the rule is right: the denominator is a Valentine's Day |
| OpenTable change on 2024-02-13, whose base day under the 364-day rule is 2023-02-14, percent | -72.75 | strongly negative if the rule is right: the denominator is a Valentine's Day |
| OpenTable change on 2025-02-12, whose base day under the 364-day rule is 2024-02-14, percent | -60.34 | strongly negative if the rule is right: the denominator is a Valentine's Day |

Outputs: nyc_checks.csv, nyc_daily_weather_activity_panel.csv, nyc_data_inventory.csv, nyc_effects.csv, nyc_hedge_daily.csv, nyc_hedge_monthly.csv, nyc_kalshi_contracts.csv, nyc_payout_alignment.csv, nyc_rain_timing.csv, nyc_robustness.csv
