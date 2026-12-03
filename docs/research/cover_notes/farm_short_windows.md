# Short-window rain cover for the study farms: base rates, sourced losses and rough value (input for doc 41)

A 3-day curing window has about a 50% chance of 0.25 in at Dallas and Springfield in May, so cover priced at climatology costs about half its payout. Cover is only cheap for the windows a grower actually cuts, which are forecast-dry. There the residual risk is about 4% to 13% under an assumed forecast skill. That range matches the 2% to 12% of limit that commercial event rain insurance charges (doc 36).

## How Kalshi's design avoids what our modelling ruled out

Our work rejected **monthly drought** cover settled at an **airport gauge**, sold through **order books**, against **subsidized PRF**. Kalshi's Cover changes each of those:

| Our finding | What Cover does |
|---|---|
| Airport gauge 26-55 mi from the farm (docs 07, 16) | Settles on the MRMS 1 km cell at the buyer's own address (doc 40) |
| Competes with PRF, which is 51-59% subsidized | Day-scale excess-rain risk has no federal product (doc 36 found only private event insurance at 2-12% of limit) |
| Thin order books (docs 12, 22) | Request for quote to a market maker, no resting depth needed |
| Seller's collateral load grows with lock-up (doc 35) | A day-long window: about 0.04% of fair premium (doc 36, from doc 35's proportionality) |
| Prices hard to set for months | At 1-3 days a public forecast sets the price, so maker and buyer share the same information |

## 1. Farm decisions where a day-to-week rain window is the risk (sourced)

| Use case | Window | Loss or number | Source | Status |
|---|---|---|---|---|
| Rain on cut hay, alfalfa (Collins, Wisconsin) | days of curing | 22% dry-matter loss for 1 in after 1 day of curing, against 6.3% with no rain; 44% for 1.6 in over several days; 54% maximum for 2.5 in on nearly cured hay | Rankin & Undersander, UW *Focus on Forage* 2:4 (2000), https://fyi.extension.wisc.edu/forage/files/2014/01/Raindam.pdf | READ (PDF text extracted) |
| Same, Michigan (Rotz) | 0.7 in spread over 1-7 h | 4-13% dry matter, highest when rain is spread longest; maximum 34% in an earlier study | same | READ |
| Same, digestibility and leaf loss | | Digestibility falls 6-40%; leaf loss 8 to over 20% (WI) against 0.5-4.2% (MI); respiration loss without rain 3-4% | same | READ |
| Forecast reliability note in the same source | | "weather forecasts are less reliable beyond two days"; rain late in drying does more damage than rain early | same, Table 1 | READ |
| Grass hay in windrows (Purdue) | per inch | 3.5% dry matter per inch on undried windrowed hay; TDN down 5 points per inch; losses larger on drier hay | Corriher-Olson, TAMU Forage Fax, 2023-05-26, https://foragefax.tamu.edu/rained-on-hay | READ (Purdue is cited secondhand) |
| Coastal bermudagrass (Overton) | 2 days | Crude protein 11.1% to 8.9% and TDN 51.6% to 42% after 2 days of drying | same | READ |
| Days needed to cut, dry and bale | 3-5 days | "typically takes 3 to 5 days" | UGA Forages, https://georgiaforages.caes.uga.edu/management/harvest-management.html | READ |
| Bermudagrass cutting interval | | Harvest every 30-35 days | TAMU AgriLife, *Hay Production in Texas*, https://overton.tamu.edu/files/2012/08/viewpdf_2853_94340.pdf | search snippet, UNVERIFIED |
| Rain-damaged round bale | | Discoloured outer 6 in is about 30% of the biomass of a 66-in bale | Lemus, MSU Forage News 16(7), 2023, https://extension.msstate.edu/newsletters/forage-news/2023/impact-rainfall-hay-production-volume-16-issue-7 | READ |
| Price of one grade drop | | TX bermudagrass large rounds: fair $65-80/t against utility $50-65/t, roughly 15-25% | USDA AMS Texas Direct Hay (AMS_2707), 2025 issues | search snippet, UNVERIFIED |
| Herbicide rain-free period | hours | Glyphosate 1-6 h; 2,4-D amine 6-8 h; 2,4-D ester 1 h; heavy rain within 2 h may force a repeat application | MSU Weed Control Guide 2025, Table 11, https://www.canr.msu.edu/weeds/extension/2025-Weed-Guide/2025_Weed_Guide_Web_Table11.pdf ; UF/IFAS AG359 | search snippet (fetch returned empty), UNVERIFIED |
| Cotton weathering | days to weeks | Boll weight loss 0.09%/day (Mid-South) to 0.50%/day (Australia); field losses of 10-15% in one Mississippi storm year; 20% lint value in one South Texas case | NCC *Cotton Physiology Today*, Nov 1992, https://www.cotton.org/tech/physiology/cpt/fiberquality/upload/CPT-Nov92-REPOP.pdf ; Farm Progress 2016 | search snippet, UNVERIFIED; no study farm grows cotton |
| Peanuts in windrows | 3-5 days | Field losses, loose-shelled kernels and damage rise past 3-5 days in the windrow; pod suture strength drops after one rain | UGA B1087; NCSU peanut notes | snippet; no percent per rain found |
| Cattle shipping | hours | Shrink 3.3% (8 h dry lot) to 8.9% (24 h on a truck); feeder calves 2-8%; "extreme temperature and moisture conditions" raise it. No rain-specific figure | Parish & Rhinehart, MSU P2577, https://extension.msstate.edu/publications/understanding-and-managing-cattle-shrink | READ |
| Farmers' market vendors | market day | Surveyed vendors reported 2018 season sales down 10-40%, blamed on rainy market days (self-reported, small sample) | Myers, UMD Extension (updated 2021-06-08), https://extension.umd.edu/resource/be-or-not-be-farmers-market-vendor-your-question | READ |
| Custom harvest down days | days | No standby or rain-delay rate found. Rates are per acre, e.g. WI wheat combining $48.18/ac (2025) | UW custom rates 2025, https://farms.extension.wisc.edu/articles/custom-rates-for-2025-wisconsin-farm-operations/ | snippet; gap |
| Planting windows | days | No numeric source collected | | gap |

Hay is the strongest case: the loss is sourced, the window is 3-5 days, and four of the study farms are hay farms.

## 2. Base rates from committed MRMS data

**Script:** `scripts/run_short_window_cover.py`. It runs in about 0.9 s on committed data only, and two runs give identical outputs.
- A file ending 06:00 UTC on date D is assigned to local rain day D-1, the alignment doc 40's independent check confirmed.
- Rain days run 2020-11-01 to 2026-10-31: 2,191 days, 2,188 complete at all sites. 2026-10-31 and the files for 2021-07-19 and 2021-09-29 are missing.
- Each site has one farm point (DFW_hay and DFW_graze share a county point). ORD has a farm point but no farm in farms.yaml.
- Thresholds are "at least" 0.10, 0.25 and 0.50 in. Kalshi's page says "over 0.10 in"; the rounding difference is tiny.
- Window rules:
  - `day` (1 day)
  - `any_day`: some day in the 3- or 5-day window reaches the threshold (as you asked)
  - `window_total`: the window's total reaches the threshold, which is what a 72-h or 120-h Kalshi contract settles on
- Each row also gives the fair price of a $100 payout and the range of the rate across calendar years.

All months pooled (probability):

| Site | ≥0.10 in, 1 day | ≥0.10 in, 3-day total | ≥0.10 in, 5-day total | ≥0.25 in, 1 day | ≥0.25 in, 3-day total | ≥0.25 in, 5-day total |
|---|---|---|---|---|---|---|
| ABQ | 0.104 | 0.240 | 0.344 | 0.054 | 0.159 | 0.241 |
| DEN | 0.144 | 0.352 | 0.515 | 0.075 | 0.214 | 0.334 |
| DFW | 0.128 | 0.306 | 0.434 | 0.095 | 0.241 | 0.358 |
| OKC | 0.131 | 0.310 | 0.449 | 0.091 | 0.235 | 0.361 |
| ORD | 0.207 | 0.473 | 0.645 | 0.130 | 0.348 | 0.518 |
| SAT | 0.097 | 0.229 | 0.335 | 0.064 | 0.170 | 0.261 |
| SGF | 0.202 | 0.455 | 0.623 | 0.134 | 0.345 | 0.514 |
| TPA | 0.232 | 0.470 | 0.614 | 0.155 | 0.368 | 0.507 |

The fair price of a $100 payout is 100 times the probability. For example, a 3-day 0.25-in window at DFW is $24 over the year.

**Hay months, ≥0.25 in over a 3-day window (fair $ per $100 payout):**

| Site | May | Jun | Jul | Aug | Sep |
|---|---|---|---|---|---|
| DFW | 49 | 23 | 16 | 18 | 20 |
| OKC | 44 | 32 | 21 | 20 | 8 |
| SGF | 54 | 49 | 31 | 25 | 30 |
| TPA | 36 | 63 | 63 | 72 | 68 |

- **Year-to-year spread is wide.** For example, DFW in May ranges from 0.19 to 0.68 across years, and TPA in May from 0.03 to 0.61.
- **Daily rates by month:** in the Companion's November-February months, the chance of 0.10 in on a given day is 4-17%. In hay season it is 9-49% (TPA in August is 0.49).
- **Denver and Albuquerque** inherit MRMS's wet bias there (doc 40: 1.35x and 1.19-1.36x the PRF grid), so their rates are probably overstated.

## 3. Rough value: hay (second output, `short_window_cover_hay_value.csv`)

**Inputs:**
- Acres, yield and price come from farms.yaml.
- Four cuttings a year is our assumption, taken from the 30-35 day interval.
- The event is at least 0.25 in over the 3-day curing window (window total).
- The share of a cutting's value lost is rough and UNVERIFIED: 3% low, 8% central, 20% high. It is bracketed by:
  - Purdue's 3.5% dry matter and 5 TDN points per inch (about 1-3% for 0.25 in)
  - Collins/Rotz: 4-22% for 0.7-1 in
  - a one-grade price drop of about 15-25%

**Example: DFW_hay**, 150 ac × 1.92 t/ac ÷ 4 = 72 t per cutting at $130/t, so one cutting is worth $9,360.
- The central loss if the event happens is $749 (range $281-$1,872).
- In May, P = 0.49, so the expected loss is $370 (central). Climatological cover costs half its limit, which is self-insurance, not insurance.

| Farm | Cutting value | Loss if event, central | Expected loss, May / Jul (central) |
|---|---|---|---|
| OKC_hay | $7,435 | $595 | $262 / $124 |
| SGF_hay | $8,051 | $644 | $350 / $197 |
| TPA_hay | $16,320 | $1,306 | $470 / $828 (P = 0.36 / 0.63) |

**Against observed loads:**
- Commercial event rain insurance runs 2-12% of the limit, and 0.25-in covers 8-12% (doc 36). Those are mostly hour windows.
- A 3-day 0.25-in window at climatology needs 8-72% of the limit before any load.
- So a farm-scale 3-day cover can only be priced near the insurance range once it is conditioned on the forecast (section 4).
- The committed RFQ files hold last-trade prices, not entry quotes, so no Kalshi load could be measured from them. I left that out.

## 4. Forecast skill changes the pricing

This part is a model, not a measurement.
- At a 1-3 day lead, the forecast already explains a large share of rain-day variance. Doc 37 puts the day-ahead Kalshi price at about 42% of New York's rain-day variance (1 - 0.143 / (0.451 × 0.549)).
- The script models a calibrated forecast f ~ Beta with mean p and variance BSS × p(1-p). The grower cuts only when f ≤ 20%; the rain rate in those windows is E[f | f ≤ 0.2]. A test checks that this adds back to the climatological rate.
- **With BSS 0.42 (doc 37's figure):**
  - DFW in May: 26% of windows can be cut, and the event rate in them is 8.2% (expected central loss $62, against $370 at climatology).
  - TPA in August: 9% of windows, rate 10.2%.
- **With BSS 0.25** (our assumption for a 3-day window): rates of 12-14% in the wettest months.
- Across all hay farm-months, the rate in cut windows is 2-10% (BSS 0.42) or 3.5-14% (BSS 0.25). That overlaps the 2-12% of limit charged by commercial event insurance.

**What this implies:**
1. **The fair price is the forecast, not climatology.** A day-ahead quote from a maker will track the public forecast. Our monthly climatology pricing does not carry over, and the price moves day to day.
2. **Adverse selection is mostly neutralised by public forecasts.** The farmer checks the forecast before cutting, and so does the maker. What is left:
   - private nowcasting (watching radar in the hours before a window opens)
   - timing the request after a model update, before the maker reprices
   - a maker will answer with short quote lives, stop quoting as the window opens, and add a load on convective summer days.
   - The Wisconsin source's "less reliable beyond two days" means the 3-5 day curing window carries real forecast-miss risk on days 3-5. That is what the cover would insure.
3. **The insurance value is the forecast miss.** Cover is small and cheap per window: tens of dollars expected per cutting. That fits Cover's $20-and-up payouts and the RFQ data's median traded market of $50 (doc 40), not a monthly drought book.
4. **The product fits hay, spraying and market days, not drought.** It complements the Companion rather than replacing it: the Companion covers dry months, and this covers wet days at harvest.

**Limits:**
- Six years of data.
- A point is not the field.
- Loss shares are rough.
- Forecast skill at the farms is assumed, not measured; a NWS PoP archive for the farm points would replace that assumption.
- Herbicide rain-free periods are hours long, which daily data cannot resolve; the daily rate is an upper bound.
- No price was quoted and no orders were placed.

## Files written

- `/Users/jackhasker04/Code/ECE473-Project/scripts/run_short_window_cover.py`
- `/Users/jackhasker04/Code/ECE473-Project/data/processed/short_window_cover_rates.csv` (1,560 rows: 8 sites × 13 month groups (12 months plus all months) × 3 thresholds × 5 window rules)
- `/Users/jackhasker04/Code/ECE473-Project/data/processed/short_window_cover_hay_value.csv` (20 rows: 4 hay farms × May-Sep)
- `/Users/jackhasker04/Code/ECE473-Project/tests/test_short_window_cover.py` (5 tests: window logic and missing days, the D-1 date shift, forecast-conditioning consistency, ordering properties on committed data, committed CSV equals a fresh run)

Nothing was committed, and no docs were edited.

## Test results

- `tests/test_short_window_cover.py`: 5 passed (0.9 s).
- Full suite `.venv/bin/python -m pytest`: **455 passed** in 13.7 s.
  - The working tree also has files I did not write, presumably from parallel workflow steps: `scripts/run_rfq_pricing.py`, `tests/test_rfq_pricing.py`, the 20261202 RFQ CSVs, and modified tracker CSVs. Their tests are included in that count.