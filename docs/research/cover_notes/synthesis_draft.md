# Doc 41 analysis: Kalshi "Cover" (point rain and concert cover), 2026-12-02

Conventions used below:
- **Load** = premium / realised payout − 1, for one side. A negative load means that side received more than it paid.
- **Taker** = the trade API's `taker_side`. That this is the RFQ requester is our inference.
- Intervals are 90% intervals from a cluster bootstrap that resamples whole settlement days.
- Numbers marked "(computed here)" were calculated in this session from the committed trade cache using the script's own functions. They are not yet columns in a CSV. See D3.

---

## A. What Kalshi released (all accessed 2026-12-02)

- **2026-11-12: the API came first.** The changelog added `POST /weather_point_markets` and `/availability` (https://docs.kalshi.com/changelog.md).
- **2026-11-19: the classes were certified.** USPRECIPTOTAL2 and USPRECIPHOURS2 cover rain total and rain hours on NOAA MRMS Pass 2, in the cell containing any CONUS point, over whole-hour windows. The S3 filing listing shows both on 11-19, and doc 40:37-45 has the terms. Finance Magnates (2026-11-19) reported that rain was live through the API only, with Talos as the first maker channel. Concert cover was certified 2026-11-20 (rulebook CONCERTCANCEL), and the first concert markets were created 2026-11-24.
- **2026-11-30: the consumer front end was first reported.** It lives at kalshi.com/cover, with sub-pages kalshi.com/weather and kalshi.com/concerts. Kalshi made no launch announcement. Sources: The Event Horizon, D. Gouker, 2026-11-30, https://nexteventhorizon.substack.com/p/kalshi-cover, and Beinsure the same day. Kalshi's own docs now call the family "Weather Cover Markets" and "Concert Cover Markets" (WebSocket channel `cover_market_lifecycle`).
- **Live API caps, verified by the main session on 2026-12-02** (`GET /trade-api/v2/weather_point_markets/availability`):
  - `max_window_hours` 24, `max_window_days` 2 (a window may cross midnight but cannot exceed 24 h)
  - variables `precip_total` and `precip_hours`, domain `conus` only
  - the alaska, hawaii, carib and guam domains are listed with no variables, so "MRMS CARIBBEAN" on the page is a radar overlay, not coverage there
  - per weather_rfqs.md: a window must start at least 6 h ahead and within 365 days, and an event can hold at most 40 strikes
- **Settlement and fees.** `GET /series/KXRFQRAIN` returns `settlement_sources: Sensible Weather`, `fee_type: quadratic` and `fee_multiplier: 1`. That is the standard 0.07·C·P(1−P) taker fee in `src/agri_hedge/pricing.py:172`. Position accountability is $25,000 per strike per member (doc 40:321).
- **Pricing reference.** `GET /weather_point_markets/{ticker}/pricing` gives allowlisted makers a licensed provider's probability, built from GEFS ensemble forecasts or from climatology beyond forecast range (weather_rfqs.md). That the provider is Sensible Weather is an inference. Since 2026-11-26 the requester's ID is hidden on KXRFQ RFQs (changelog).
- **No liquidity incentive.** None of the 636 incentive schedules is a KXRFQ series, and `incentive_programs?series_ticker=KXRFQRAIN` returns empty. This answers doc 40:292-293, "none was checked".
- **Scale through snapshot 20261202T192231Z** (`data/processed/kalshi_rfq_rain_summary.csv`):

  | Series | Markets | Points | Traded | Contracts | Notes |
  |---|---|---|---|---|---|
  | KXRFQRAIN | 234,464 | 72,286 | 4,849 | 442,873.64 | median traded market 30 contracts; longest window 25 h; 84% of contracts on strike zero |
  | KXRFQRAINHOURS | 153,291 | | 3,332 | 387,238.3 | |

  On 2026-11-29 the same rows read 148,746 / 2,755 / 385,495.81 and 96,642 / 1,921 / 344,645.3. Near the study farms there are still only 433 markets and 96 contracts within 25 mi.
- **Concert cover is live but almost untraded.** Three covers settle at $1 on a JamBase status: postponed, cancelled, either. Shows must be 7-180 days out at larger venues in 10 metros. There are 249 markets (124 + 62 + 63), of which 3 traded, 30.4 contracts in all. Kalshi.com/flights returns 404; `flight_disruption_markets/availability` returns `enabled: true`, but no flight rulebook is filed.
- **A new station-based class appeared on 2026-12-01.** PRECIPDAYS/PRECIPDAYSA counts days with precipitation above a value over a time range (S3 certification PDF, cover letter dated 2026-12-01).
- **Correcting the user's framing.** The release is rain at a point plus concert cancellation or postponement. There is no "markets" cancellation product. "Markets" could mean any of three things, and none exists as cover:
  1. Farmers' markets: a rained-out market day can only be covered as rain at that address and hours. There is no closure trigger.
  2. Prediction markets being voided.
  3. A business or venue closure.

  The only cancellation cover is concerts. Flights are enabled in the API but not filed.

## B. How Kalshi did it despite our findings

**What Kalshi changed.** It moved four things at once:
- the **settlement** (MRMS at the buyer's cell, data via Sensible Weather)
- the **market structure** (RFQ markets created on demand, with no resting book)
- the **horizon** (at most 24 h, priced off the forecast with a provider reference probability)
- the **buyer** (consumers with $20-scale tickets, no subsidized incumbent, no insurable-interest test). The exchange itself carries the "cover" brand under self-certification.

None of our models covered that combination.

| # (ledger) | Claim | Class | Evidence |
|---|---|---|---|
| 1, 8 (cost half) | Kalshi copy of PRF costs $1.09 against $0.61 subsidized; a grid index "is PRF without the subsidy" | **STILL HOLDS for farmers** | No monthly drought window can be requested (API cap 24 h), so no farm drought price exists. The subsidy gap (09:16-17) is untouched. Cover sidesteps it by selling where no subsidized product exists. |
| 2, 3 | Ladder fits poorly; distance and gauge are the largest loss, "no strike set or optimizer can fix that" | **SOLVED by design (settlement)**, as our diagnosis said it must be. **STILL HOLDS for drought** until windows exceed 24 h | MRMS at the farm: HE 0.47→0.71 unfitted, 0.58→0.73 fitted (doc 40). The claim pointed at the contract, and Kalshi changed the contract. |
| 4 | Stations cover 7.4% of PRF grids | **SOLVED by design** | Any CONUS point. 72,286 points requested by 12-02. |
| 5 | Summer windows cannot be copied | **Partly solved** | Fitted June-Sept HE only 0.56→0.60, because a single cell is noisy (doc 40). |
| 7 | Whole-inch strikes break arid sites | **SOLVED by design** | Strikes in hundredths. New caveat: MRMS reads 35-36% wet at DEN and ABQ, with only 6 years for normals. |
| 8 (series count) | A grid index needs about 36,000 series | **SOLVED by design (RFQ)** | 234,464 markets created on request. |
| 6, 11 | No two-month contracts; listed one month ahead; cannot lock in a winter or hedge ENSO | **STILL HOLDS for farmers** for length. **Partly solved for lead time**: day windows may start up to 365 days ahead | `max_window_hours` 24. The rulebook states no maximum, so the cap is an API choice (UNKNOWN whether it will change). Median first trade is about 20 h before the window (`hours_first_trade_to_window_start`). |
| 9, 10, 21 | Resting depth too thin and vanishes with rewards; the Companion needs 5-10x; new listings do not trade | **SIDESTEPPED (RFQ)** for small day tickets. **UNKNOWN for farm size** | No book is needed: a maker quotes per request. Only 2.1% of rain-total markets trade (4,849/234,464), at a median of 30 contracts. Accountability is $25,000 per strike per member. Nobody has priced a $134,251 Companion-size book (doc 35). Count contracts (doc 40:84-86) still do not trade. |
| 12, 13, 22 | Collateral is costly for long lock-ups; intermediaries lose on the ranch book (14% break-even); pairing buys only diversification | **SIDESTEPPED by horizon** | A day window's lock-up is about 0.04% of fair premium (doc 36:374). Doc 26's 12-14% is a season-long drought reserve that day makers do not hold. 13 and 22 STILL HOLD for the ranch book; neither was re-run. |
| 14 | History-priced books lose to drift and ENSO | **SIDESTEPPED** | Priced on the forecast (GEFS reference). Drift is irrelevant at 24 h; forecast skill matters instead (see C). |
| 15 | Rational firms pay almost nothing for rain cover at 1.2x | **Our model was too narrow (wrong population and frame)**; the firm conclusion is UNKNOWN | 830,112 contracts across both series in 2 weeks, but small, and 26% of contracts sit in cross-class pairs priced more than 30 c apart (C). That is trading, not hedging. Our CARA/CRRA cash frame excluded consumers, and doc 25's own narrow-frame case was about $134M (25:223). |
| 16 | Daily contracts are forecast-priced and hedge only surprises | **STILL HOLDS, and Kalshi made it the product** | Cover sells forecast-miss protection for a day out. Our description was right; our verdict that it is a weakness applied to venues with large seasonal exposure, not consumers. |
| 17, 18 | NYC restaurant cover not viable; the constraint moved to shape and exposure size | **Shape SOLVED by design; exposure size STILL HOLDS** | Hours at the address are now choosable. The $20 default payout and 30-contract median fit a person's evening, not a restaurant's book. Only about 737 contracts within 25 mi of Central Park. |
| 19 | Packaging Kalshi as "cover" or "insurance" risks insurance-law treatment | **SIDESTEPPED (who sells)**; legal question UNKNOWN | Kalshi brands it itself as a DCM under self-certification. Press raises insurable-interest and unlicensed-insurance critiques, but no state, NAIC or CFTC action was found. Our caution for our own app (36:1015-1019) still applies. |
| 20 | Settlement-source risk | **Partly changed; new UNKNOWN** | A single provider (Sensible Weather) supplies settlement data and probably the makers' reference probability. The MRMS missing-data rule is undocumented in the repo. |
| 23 | Row-crop rain hedges remove no yield variance | **STILL HOLDS** | Not affected. |
| 24 | Bridge insurance abroad fails | **STILL HOLDS** | CONUS only. |
| 25 | Lenders are distributors | **STILL HOLDS** | Not affected. |

**Where our modeling was too narrow:**
- We modeled one product: month-long drought cover for PRF ranchers, settled at airports, filled from resting CLOB books, priced on 1951-2025 climatology, with full collateral over months.
- We never modeled forecast-priced day cover, RFQ market creation, consumer buyers, or the exchange as the product designer.
- Demand was modeled only for firms with measured losses (doc 25).

**Where it was right:**
- Drought cover via Cover is impossible today because of the 24 h API cap.
- The subsidy gap stands.
- The settlement diagnosis (docs 16-17) named the exact fix Kalshi shipped: point or grid settlement, finer strikes, on-demand series.
- Doc 36's conclusion that the constraint moved to contract shape and exposure size is borne out. Kalshi fixed the shape; exposure is still $20-scale.

**"Kalshi found a business" is not "our conclusion was wrong."**
- Kalshi found volume and a consumer funnel. It has not shown a profitable maker business: in the first 14 days takers won $132,541 before fees (C).
- Kalshi's fee take on these trades is roughly $10k (computed here).
- Our conclusions were about whether a forage producer can use Kalshi in place of PRF. They are still right for that population.
- We were wrong only where we generalized beyond it: "rain cover demand is near zero", "new listings do not trade".

## C. What the pricing data say

Sample: 5,068 settled traded markets, 8,604 trades and 739,284.57 contracts at 2,781 points, over **14 settlement days** (2026-11-19 to 2026-12-02). Source: `kalshi_rfq_pricing_summary.csv`, section `overall`.

**1. YES side (rain cover, all holders including makers), both series:**
- Contract-weighted load +0.306 [0.056, 0.475]: YES holders paid $1.31 per $1 they received.
- Market-weighted load +0.052 [−0.069, 0.228]: about $1.05, with the interval spanning fair.
- By series, KXRFQRAIN is +0.490 [0.070, 0.743] contract-weighted and +0.106 [−0.072, 0.359] market-weighted. KXRFQRAINHOURS is +0.087 [−0.013, 0.220] and −0.019 [−0.081, 0.065].
- The gap between the weightings is concentration. 69.8% of contracts settled on three days (11-22 to 11-24, from `kalshi_rfq_pricing_markets.csv` `settlement_day` and `contracts`). The largest 1% of markets hold 17.4% of contracts. Without them, the contract-weighted YES load is 0.190.
- Read the market-weighted figure as the typical Cover ticket: about fair before fees.

**2. Takers (inferred requesters) won; makers lost.**
- Taker contract-weighted load −0.309 [−0.354, −0.211]: takers got $1.45 per $1 paid, a net $132,541 on $296,044 of premium.
- By taker side (computed here): YES-takers −0.148 [−0.209, −0.087] on 337,482 contracts; NO-takers −0.400 [−0.477, −0.246] on 401,802 contracts.
- Requesters were 45.6% YES by contracts overall, 28% on rain-total and 66% on rain-hours (`share_taker_yes`). So the main flow was not consumers buying rain cover; on rain-total, most requesters bet dry.
- **Sister-class mispricing explains part of this.** 1,207 point-and-window pairs of "rain total above 0" and "rain hours above 0" settle the same way 99.6% of the time, yet their prices differ by 0.19 on average. 251 pairs priced more than 30 c apart hold 26.2% of all contracts, and 92% of those pairs have equal-size legs. That pattern is deliberate cross-class trading. Buying the cheap side of each returned 60.8% ($59,605 cost, $95,834 payout; section `sister-class pairs and concentration`).
- **These results cannot tell luck from informed requesters from an inconsistent maker quote surface.** With 14 clusters the percentile intervals are, if anything, too narrow.

**3. Calibration (`calibration`, market-weighted).** Prices are too extreme at both ends, mainly on KXRFQRAIN:

| Price bucket | Mean price | Realised rate [90%] |
|---|---|---|
| [0.0, 0.1) | 0.076 | 0.186 [0.113, 0.286] |
| [0.6, 0.7) | 0.648 | 0.513 [0.372, 0.660] |
| [0.8, 0.9) | 0.839 | 0.712 [0.624, 0.810] |
| [0.9, 1.0) | 0.922 | 0.547 [0.304, 0.698] |

KXRFQRAINHOURS tracks the diagonal more closely.

**4. Brier score** (`brier`, KXRFQRAIN any-rain 24 h markets, 1,522 markets, 10 days):
- Makers 0.237 against Nov climatology 0.380 (rate 0.194 from 28 study points). Skill 0.375 [0.254, 0.454]; for all windows, 0.263 [0.144, 0.346].
- Most of that "skill" is that these days were wet: the realised rate was 0.559. Against the hindsight base rate (Brier 0.2465), makers improve by only 3.7% (1 − 0.237/0.2465, computed here).
- On the same construct, doc 37 puts NYC's day-ahead listed price at about 42% (1 − 0.143/(0.451 × 0.549), analyst arithmetic).
- So in 14 days, maker prices barely separated which points would get rain.
- Caveats: the climatology is not location-matched (NYC Nov is 0.289), and 10 days is very short.

**5. Comparison with our cost figures. These are different quantities:**
- **Doc 9 ($1.09 per $1 expected; range 0.89-1.31, 09:45)** is a modeled all-in price for month ladders: fair odds, a 4.5 c half-spread, taker fee and capital. The RFQ YES figures (1.05 market-weighted, 1.31 contract-weighted) are realised price per realised payout, for day windows, before fees, over 14 days. They are consistent with 1.09 but too noisy to confirm or replace it.
- **Doc 26.** Its current direct-Kalshi reference is 1.09 (26:10, 26:124). "1.15" is the two-way balanced-book maker without collateral return (26:132). The ranch-only maker breaks even at a 14.2% seller load (hedger pays 1.20, 26:125). That is a season-long drought maker with a reserve. Day makers carry about 0.04% lock-up, so the 14% does not transfer either way.
- **Doc 36 (2-12% of limit; 0.25-in covers 8-12%; 36:109, 378, 406)** is a **rate on line**, premium / limit. It is not a load. Load = rate on line / P(payout) − 1, which needs the event probability. The short-window script's fair rate on line for a 3-day 0.25-in window at DFW in May is 0.49 with zero load. Do not set 2-12% beside the RFQ loads.
- **Fees.** 0.07·C·P(1−P) summed over every trade is about $10,310, or 2.8% of the $369,731 YES premium (computed here; rounding ignored; whether makers pay is not stated).

**6. What this means for the price assumption in our model:**
- Keep 1.09 (range 0.89-1.31) for month ladders, and the 20% load used in doc 24's utility work, unchanged. No month-window price exists to test them.
- Day-window evidence says makers price off a forecast. In the first two weeks their price surface was internally inconsistent and the requesting side profited. A persistent load cannot be estimated from 14 days.
- Rerun `run_rfq_pricing.py` weekly before quoting any RFQ load as a parameter.

## D. Effects on the project

**1. Corrections:**
- **`docs/analysis/40_point_settled_rain_contracts.md`:**
  - :12-13, :44-45, :256 and :319: "terms set/state no maximum" → add "the creation API caps windows at 24 h (`max_window_hours` 24, read 2026-12-02)"
  - :292-293: incentive now checked, none found
  - :294-295: Sensible Weather named as settlement source
  - :258: day loads are now measured (doc 41); the month price is unknown and cannot be requested
  - :299-302 ("Ask for a month"): not possible through the API
- **`docs/final/final_paper.tex`:** :64, :217-224, :253-255 and :283-284 (see E). :105 says "442 automated tests"; the farm agent reports 455 passed, but rerun before quoting (I ran only the 13 new tests: all pass).
- **`docs/final/README.md`:** :55, the :89 row (update to 2026-12-02 or keep dated), and the "Certification…no stated maximum" row → add the API cap. Add rows (E).
- **`docs/00_OVERVIEW.md`:** :308 "The terms state no maximum window"; :333 "Ask for a month"; :290; add a doc 41 entry and headline numbers.
- **`docs/DEMO.md`:** :61 (roadmap item 10, "ask for a month-long quote"); key numbers :89; add a doc 41 row.
- **`AGENTS.md`:** :133 (good first task 1 is now impossible as written); add a doc 41 bullet near :17. Pre-existing: :56 and DEMO:29 say "1.8x" while doc 09:16 says 1.9.
- **Doc 36:** the §10 row at :951 ("Replaced by the clock") is now also solved by window choice. :966 still quotes the withdrawn 69.4%/23.7% figure (pre-existing, per doc 39).
- **Doc 25:** add a caveat to the demand section that observed consumer RFQ volume sits outside its firm-only frame.

**2. New doc 41** (`docs/analysis/41_kalshi_cover.md`): sections A-C above, the hay results, and the numbers table (F).

**3. Already written, uncommitted:**
- **`scripts/run_rfq_pricing.py`, `tests/test_rfq_pricing.py`** (8 tests), and `data/processed/kalshi_rfq_pricing_markets.csv` / `_summary.csv`.
  - Suggest adding a taker-split row (YES-takers and NO-takers separately), since the figures in C2 were computed ad hoc.
  - The raw cache `data/raw/kalshi_rfq/` is gitignored, so `--offline` needs it locally.
- **`scripts/run_short_window_cover.py`, `tests/test_short_window_cover.py`** (5 tests), and `short_window_cover_rates.csv` (1,560 rows) / `_hay_value.csv` (20 rows).
  - Its 72 h `window_total` cannot be bought under the 24 h cap. Add a rule for a strip of three 24 h contracts, which pays per wet day and is not one payout.
- Updated tracker CSVs (`kalshi_rfq_rain_summary.csv` and others) and `kalshi_rfq_rain_traded_*_20261202.csv`.
- Before committing, run the full `.venv/bin/python -m pytest`.

**4. Tracker extension.** `scripts/track_kalshi_weather.py` should also record availability fields (`max_window_hours`, `max_window_days`, variables per domain) and the S3 certification listing (new objects since the last run). A change to the 24 h cap, or a Puerto Rico or temperature launch, would then be dated automatically.

**5. App ideas:**
- **Cover-style day quote at the farm point.** Use the MRMS point and `short_window_cover_rates.csv` as the climatology anchor, with a forecast hook later.
- **Hay-curing cover.** A strip of 24 h windows over the 3-5 curing days at a 0.25-in strike, quoted only for forecast-dry cutting days.
  - At climatology it is self-insurance: DFW May P = 0.49, $370 expected loss per cutting.
  - Forecast-conditioned (BSS 0.42, modeled) it falls to P = 0.082, $62 per cutting.
- **A "rain-free spray window" (dry-pays) quote.**
- Label all of these as hedges, not insurance (36:1015-1019).

**6. Next steps:**
- **User-only actions:**
  - A 720-hour quote is now known to be impossible through the API.
  - Ask Kalshi (institutional@kalshi.com, the pricing-allowlist contact) whether longer windows are planned.
  - Request `/pricing` access to compare provider probabilities with fills.
- **Repo tasks:**
  - Poll `max_window_hours` weekly.
  - Rerun the tracker and `run_rfq_pricing.py` weekly, so the 14 days grow.
  - Watch the S3 listing for filings.
  - Add an NWS PoP archive at the farm points to replace the assumed forecast skill.
  - Rerun the Companion on MRMS (unchanged).

## E. Proposed final-paper edits (net about +8 lines)

**1. Line 64 (§1 item 5), replace** `No such contract longer than 25 hours has been listed.` **with:**
```latex
Kalshi's system accepts windows of at most 24 hours, so it sells rain for a
day, not drought for a month.
```

**2. Lines 220-224 (§7), replace** from `In ten days it listed` through `is a contract the exchange could list.` **with:**
```latex
By 2 December it had listed 234,464 such markets at 72,286 points; 4,849
traded 442,874 contracts, 84\% of them on ``any rain''. On 30 November Kalshi
put a consumer page on them, ``Cover'': pick an address and part of a day, and
get paid if it rains~\cite{horizon}. The terms state no maximum window, but
the system that creates markets caps one at 24 hours~\cite{kalshiapi}, so a
month of rain at the farm cannot be requested today.
```

**3. After line 247 (end of §7), add:**
```latex
\textbf{What a day of cover costs.} On the 5,068 settled markets that traded
in the first 14 days, the price of rain cover matched how often it rained:
per market, the ``yes'' side paid \$1.05 per dollar it received (90\% interval
0.93 to 1.23, resampling whole days)\doc{41}. Weighted by contracts it paid
\$1.31 (1.06 to 1.48), because 70\% of contracts settled on three days. The
side that requested quotes came out ahead, partly by buying sister contracts
priced far apart on the same rain. Fourteen days cannot measure a load; our
\$1.09 for monthly contracts stands untested.
```

**4. Lines 254-255 (§8), replace** `The contract class exists; a month-long listing does not.` **with:**
```latex
The contract class exists, but its windows are capped at 24 hours.
```

**5. Lines 283-284 (next steps), replace the first item with:**
```latex
\item Ask Kalshi to accept windows longer than 24 hours, and record its
  window limit weekly; a month-long quote is the one-step test of drought cover.
```

**6. Bibliography, add** (references do not count toward the 4 pages):
```latex
\bibitem{kalshiapi} KalshiEX LLC, Trade API v2,
  \texttt{weather\_point\_markets/availability} and \texttt{series/KXRFQRAIN},
  read 2 December 2026.
\bibitem{horizon} D.~Gouker, ``Kalshi Cover,'' \emph{The Event Horizon},
  30 November 2026.
```

**`docs/final/README.md` rows** (replace the :55 and :89 rows, and add the rest):

| Section | Statement | Value | Source | Status |
|---|---|---|---|---|
| 1, 7, 8 | Longest window the creation API accepts | 24 hours | Kalshi API `weather_point_markets/availability`, `max_window_hours` | read 2026-12-02 |
| 7 | Markets, points, traded markets, contracts by 2 December | 234,464; 72,286; 4,849; 442,874 | `kalshi_rfq_rain_summary.csv`, snapshot 20261202T192231Z, KXRFQRAIN | Kalshi API, 2026-12-02 |
| 7 | Share of contracts on "any rain" | 84% | same, `share_contracts_strike_zero` | computed |
| 7 | Consumer "Cover" page reported | 30 November 2026 | The Event Horizon (Gouker) | read 2026-12-02 |
| 7 | Settled traded markets; settlement days | 5,068; 14 | doc 41; `kalshi_rfq_pricing_summary.csv` | computed |
| 7 | YES-side price per $1 received, market-weighted; contract-weighted | 1.05 [0.93, 1.23]; 1.31 [1.06, 1.48] | same, section `overall`, both series, `load`+1, `lo90`, `hi90` | computed; day-cluster bootstrap |
| 7 | Share of contracts on the three busiest settlement days | 70% | `kalshi_rfq_pricing_markets.csv`, `settlement_day`, `contracts` | computed |
| 7 | Requesters ahead; sister pairs priced >0.30 apart | taker load −0.31 [−0.35, −0.21]; 26% of contracts | `overall` taker row; `sister-class pairs and concentration` | computed; taker = requester is an inference |

## F. Numbers used, with sources (for doc 41's numbers table)

**API and filings, read 2026-12-02:**

| Number | Source |
|---|---|
| max_window_hours 24, max_window_days 2, precip_total and precip_hours in conus; alaska/hawaii/carib/guam no variables | https://api.elections.kalshi.com/trade-api/v2/weather_point_markets/availability |
| Window start ≥6 h ahead, ≤365 days; ≤40 strikes | https://docs.kalshi.com/getting_started/weather_rfqs.md |
| Settlement source Sensible Weather; fee quadratic, multiplier 1 | `/trade-api/v2/series/KXRFQRAIN` and `/series/KXRFQRAINHOURS` |
| Fee formula 0.07·C·P(1−P) | `src/agri_hedge/pricing.py:172` |
| Accountability $25,000 per strike per member | doc 40:321 |
| Endpoints added 11-12; requester ID hidden from 11-26 | https://docs.kalshi.com/changelog.md |
| Certifications: USPRECIPTOTAL2/HOURS2 11-19; CONCERTCANCEL 11-20; PRECIPDAYS 12-01; 6,243 objects | https://kalshi-public-docs.s3.amazonaws.com/?list-type=2&prefix=regulatory/product-certifications/ |
| Concert markets 124/62/63; 3 traded, 30.4 contracts; first created 2026-11-24 21:52 UTC | `/markets?series_ticker=KXRFQCONCERT`, `KXRFQCONCERTC`, `KXRFQCONCERTP` |
| Concert terms: 7-180 days, 10 metros, JamBase | https://assets.kalshi.com/contract_terms/CONCERTCANCEL.pdf |
| Flights enabled, no rulebook | `/flight_disruption_markets/availability` |
| 636 incentive schedules, none KXRFQ | `/incentive_schedules`; `/incentive_programs?series_ticker=KXRFQRAIN` |
| Cover page reported 2026-11-30 | https://nexteventhorizon.substack.com/p/kalshi-cover |
| Rain live via API, Talos (2026-11-19) | https://www.financemagnates.com/fintech/kalshi-rolls-out-on-demand-event-contracts-starting-with-custom-weather-and-concert-rfqs/ |
| "$20 max payout", "Light rain · over 0.10 in" | user's photo; UNVERIFIED |

**Tracker** (`data/processed/kalshi_rfq_rain_summary.csv`):

| Number | Column(s) |
|---|---|
| 234,464 markets, 72,286 points, 4,849 traded, 442,873.64 contracts (20261202T192231Z, KXRFQRAIN) | `markets`, `points`, `markets_traded`, `contracts_traded` |
| Max window 25 h | `window_hours_max` |
| Median traded market 30 contracts | `median_traded_market_contracts` |
| 84% of contracts on strike zero | `share_contracts_strike_zero` 0.8398 |
| 433 markets / 96 contracts near the farms; 1,396 / 736.88 near Central Park | `*_within_25mi_*` |
| KXRFQRAINHOURS 153,291 / 3,332 / 387,238.3 | same columns |
| 20261129T145950Z rows: 148,746 / 2,755 / 385,495.81 and 96,642 / 1,921 / 344,645.3 | same columns |
| 830,112 contracts across both series | 442,873.64 + 387,238.3 (arithmetic) |
| 2.1% of rain-total markets traded | 4,849/234,464 (arithmetic) |

**Pricing** (`data/processed/kalshi_rfq_pricing_summary.csv`):
- Section `overall`, group `both series`:
  - 5,068 markets; 14 days; 739,285 contracts
  - YES contract-weighted 0.306 [0.056, 0.475], `premium` 369,731, `payout` 283,124
  - YES market-weighted 0.052 [−0.069, 0.228]
  - NO −0.190 [−0.239, −0.049] contract-weighted; −0.048 market-weighted
  - Taker −0.309 [−0.354, −0.211], `premium` 296,044, `payout` 428,585, `share_taker_yes` 0.456. The $132,541 gain is the arithmetic difference.
- Section `overall` by series:
  - KXRFQRAIN: YES 0.490 / 0.106, taker −0.447, `share_taker_yes` 0.281
  - KXRFQRAINHOURS: YES 0.087 / −0.019, taker −0.057, `share_taker_yes` 0.659
- Section `calibration`: the bucket values in C3.
- Section `climatology`: Nov any-rain rate 0.194 (all 28 points), NYC Nov 0.289.
- Section `brier`, "KXRFQRAIN: above 0, 24 h or more":
  - 1,522 markets, 10 days
  - `brier_makers` 0.237, `brier_climatology` 0.380, `brier_sample_base_rate` 0.2465
  - `skill_vs_climatology` 0.375 [0.254, 0.454]; `yes_rate` 0.559
  - all-window skill 0.263 [0.144, 0.346]
- Section `sister-class pairs and concentration`:
  - 1,207 pairs, `outcome_agreement` 0.996, `mean_abs_gap` 0.192
  - 251 wide pairs, `share_of_all_contracts` 0.262, `share_equal_size_legs` 0.920
  - cheap side 59,604.8 → 95,834, `cheap_side_return` 0.608
  - largest 1% hold 0.174 of contracts
  - YES load without them 0.190; without wide pairs 0.258

**Computed here** (same functions, raw cache `data/raw/kalshi_rfq/`):
- YES-taker load −0.148 [−0.209, −0.087] on 337,482 contracts; NO-taker −0.400 [−0.477, −0.246] on 401,802.
- Fee estimate $10,310, 2.8% of YES premium.
- Skill against the hindsight base rate 0.037 (1 − 0.237/0.2465).

**Markets file** (`kalshi_rfq_pricing_markets.csv`):
- 69.8% of contracts on 2026-11-22 to 11-24 (`settlement_day`, `contracts`).
- 2,781 points; median 50 contracts per settled traded market; max window 24 h.
- First trade to window start: median about 20 h, 10th percentile 7.1 h, 90th 55.7 h (`hours_first_trade_to_window_start`).

**Short windows:**

| Number | Source |
|---|---|
| DFW May ≥0.25 in over 3 days: P 0.4946 (range across years 0.19-0.68) | `short_window_cover_rates.csv` (`site`=DFW, `month_name`=May, `threshold_in`=0.25, `rule`=window_total, `window_days`=3; `prob`, `prob_year_min/max`) |
| DFW_hay May: cutting $9,360; loss if event $749; expected $370; forecast-conditioned P 0.082 and $62 (BSS 0.42); P 0.118 (BSS 0.25) | `short_window_cover_hay_value.csv` (`cutting_value_usd`, `loss_if_event_central_usd`, `expected_loss_central_usd`, `p_event_if_cut_bss42`, `expected_loss_central_if_cut_bss42_usd`, `p_event_if_cut_bss25`). Loss shares are UNVERIFIED assumptions. |

**Docs:**

| Number | Source |
|---|---|
| $1.09 per $1 expected, range 0.89-1.31; $0.61; $1.28; 1.9x | doc 09:16-17, 09:45 |
| Direct-Kalshi reference 1.09; balanced maker without collateral return 1.15; ranch-only maker break-even 14.2% (hedger 1.20); fronted 1.49-1.59; 33% of premium | doc 26:10-11, 124-132, 140 |
| Event rain insurance 2-12% of limit (1.9-12.4%); 0.25-in covers 8-12% | doc 36:109, 378, 406 |
| Day lock-up about 0.04% of fair premium | doc 36:374 |
| 42% of rain-day variance in the NYC day-ahead price | doc 37:352 (analyst arithmetic) |
| HE 0.47→0.71 unfitted, 0.58→0.73 fitted; June-Sept fitted 0.56→0.60; MRMS 35-36% wet at DEN/ABQ | doc 40, Table B / Table A |
| "No maximum stated" | doc 40:44, 319 |
| Companion cover $134,251 | doc 35 |
| Narrow-frame demand about $134M | doc 25:223 |
| Tests: 13 new tests pass | run 2026-12-02; full suite 455 reported by the farm agent, not rerun here |