# 41: Kalshi Cover sells rain at any address for one day; it fixes where our contracts settled, not how long they run

**Proposal cell:** none (follow-up to doc 40 for the final paper, team)  |  **Status:** first look, 2026-12-02. Product terms read in Kalshi's API, docs and filings on 2026-12-02; prices measured from every settled traded market (`scripts/run_rfq_pricing.py`); farm base rates from committed MRMS data (`scripts/run_short_window_cover.py`). A three-reviewer adversarial check of the first draft is in [`cover_notes/review_of_synthesis.md`](../research/cover_notes/review_of_synthesis.md), and its findings are applied here.  |  **Last updated:** 2026-12-02

**Short answer.** Kalshi now runs a consumer page, "Cover" (kalshi.com/weather), on top of the point-settled rain contracts in [doc 40](40_point_settled_rain_contracts.md). The buyer types an address and picks a day, a part of the day and a rain threshold. A market maker then quotes a price for a contract that pays if NOAA's MRMS rainfall estimate for that 1 km cell crosses the threshold. A sister page covers concert cancellations. There is no product for cancelled markets or businesses.

The release answers three of the project's objections:
- **Settlement distance.** The contract settles at the buyer's cell, not at an airport 29 to 55 miles away (doc 40).
- **Pre-listing.** Markets are created on request, so 36,000 pre-listed grid series are not needed.
- **Thin books.** A maker quotes each request, so no resting order book is needed.

It does not answer the one that matters for drought:
- **Window length.** Kalshi's market-creation API accepts at most one local day (24 hours, or 25 on the night clocks fall back). The rulebook sets no maximum, but a month of rain at the farm cannot be requested today.

So the project's farm conclusion stands: Kalshi cannot carry PRF-style drought cover yet. What Kalshi changed is the buyer, the horizon and the market structure. It sells forecast-priced day cover and aims it at consumers with no subsidized alternative, a combination the project never modelled.

The first 14 days of prices (5,068 settled markets that traded) are too thin to estimate a load:
- About 5 settlement days carry most of the contract weight.
- 98.5% of contracts first traded before the consumer page was first reported, on 30 November.
- In those days, the side that took the quotes (taken to be the requesters; the API does not say) came out ahead. Those who bought rain cover paid $0.88 per dollar they received.
- Some of the requesters' gain came from sister contracts on the same rain that were quoted far apart.

## Terms

- **Cover.** Kalshi's name for its request-for-quote (RFQ) event contracts: "Weather Cover Markets" (series KXRFQRAIN, rain total; KXRFQRAINHOURS, rain hours) and "Concert Cover Markets" (KXRFQCONCERT, -C, -P).
- **RFQ.** The buyer names the point, the window and the threshold, a maker answers with a price, and the market is created for that request. There is no resting order book.
- **Requester.** The trade API marks the aggressor of each trade as `taker_side`. This doc takes the taker to be the person who asked for the quote. The API does not say so; this is an inference.
- **Load.** Premium paid divided by payout received, minus one, for one side of the trades. A load of +0.10 means that side paid $1.10 per dollar it got back; a negative load means that side received more than it paid. This is not the "rate on line" (premium divided by the limit) that insurers quote, which doc 36 uses.
- **Wide sister pair.** A "rain total above 0.00 in" market and a "rain hours above 0" market at the same point and window, priced more than 30 cents apart. The two settle on the same MRMS hours and agreed on 99.6% of pairs.

## Key findings

- **Cover is a consumer page on doc 40's contracts, and we found no announcement from Kalshi.** It was first reported on 2026-11-30 at kalshi.com/cover, with sub-pages /weather and /concerts. The steps before it:
  - **2026-11-09:** a rain-hours class settled on the HRRR weather model was filed (USPRECIP). The first rain-hours test markets opened on 2026-11-10 (18 markets, none traded).
  - **2026-11-12:** the API endpoints were documented.
  - **2026-11-19:** the MRMS-settled classes in doc 40 were filed.
  - **2026-11-24:** the first concert markets opened.
  - **2026-11-26:** Kalshi allowed windows that cross midnight.
- **What a buyer can request today.** Live API, 2026-12-02:
  - Rain total or rain hours, at a point in the contiguous US.
  - A window of whole hours of at most one local day, starting at least 6 hours ahead and at most 365 days ahead, with up to 40 thresholds per event.
  - The map's "MRMS CARIBBEAN" layer is radar imagery only: the Caribbean, Alaska, Hawaii and Guam domains have no variables.
  - Temperature at a point exists on the demo exchange only, and would settle on the HRRR model with no measurement.
  - Flight-disruption cover is switched on in the API, but no rulebook for it has been posted.
- **Settlement is MRMS, with a model fallback.**
  - Kalshi names Sensible Weather as the settlement source. Sensible Weather sells weather guarantees through booking platforms such as campground sites (doc 36; sensibleweather.com).
  - An hour MRMS has still not published 24 hours after the window is taken from NOAA's HRRR model analysis.
  - Makers on an allowlist can read a reference probability from a licensed provider, built from the GEFS ensemble forecast or, for some windows, from climatology. That the provider is Sensible Weather is our inference.
- **The window cap is the binding constraint for this project.** Doc 40's month-long MRMS test (HE 0.47 at the airport against 0.71 at the farm, nothing fitted) describes a contract nobody can request yet. Doc 40's next step, "ask for a month", is refused by the API as written.
- **Requests grew after the page appeared, and trades barely did.** From 2026-11-29 to 2026-12-02, rain-total markets grew from 148,746 to 234,464 and requested points from 44,196 to 72,286. Contracts traded rose only from 385,496 to 442,874, and the median traded market fell from 50 to 30 contracts. About 2% of requested markets trade. Near the study farms there were still 96 contracts.
- **Prices, first 14 days** (5,068 settled traded markets, 739,285 contracts, 2,781 points):
  - **Requesters (the taker side, an inference) came out ahead overall.** They received $1.45 per dollar paid (load -0.31 [-0.35, -0.21]).
  - **Those who bought rain cover paid $0.88 per dollar received** (load -0.12 [-0.20, -0.04]). Those who bought NO paid $0.60 (load -0.40).
  - **All YES holders, makers included, paid $1.05 per dollar received per market** (load +0.05 [-0.07, +0.23]), and $1.31 weighted by contracts. The second figure is driven by a few dozen large markets that settled dry: without the largest 1% of markets it is $1.19.
  - **Sister pairs explain about 28% of the requesters' gain.** 251 wide pairs hold 26% of contracts. Buying the cheaper leg of each pair cost $59,605 and paid $95,834. Without those pairs, requesters were still ahead (load -0.29 [-0.34, -0.18]).
  - **Makers' prices were too extreme at the ends.** Priced at 0.9 to 1.0, yes came 55% of the time; priced under 0.1, it came 19% of the time.
  - **They beat climatology but not the sample's own rain rate.** Their Brier score beat the 28 study points' November climatology (skill 0.38 [0.25, 0.45]). Against the sample's own rain rate, skill is 0.04 [-0.04, +0.10].
- **The sample is too thin to estimate a load.**
  - **Few independent days.** Contracts settled on 14 days, but by contract weight they are worth about 5 independent days (9 by market).
  - **The trades predate the consumer page.** 98.5% of contracts first traded before 30 November, so they describe API-era trading, not consumer Cover tickets.
  - **What this means for our price assumption.** It neither confirms nor replaces the project's $1.09 per dollar of expected payout for monthly contracts (doc 9).
- **For farms, a one-day window fits harvest weather, not drought.** Rain on cut hay costs dry matter and quality: 22% dry matter for 1 inch after a day of curing in a Wisconsin trial. At the four hay farms, the chance of at least 0.25 inch in a 3-day curing window in May is 0.36 to 0.54 at climatology. Cover priced at that rate is close to self-insurance. If the farmer cuts only on forecast-dry days, the chance falls to about 0.07 to 0.09, under an assumed forecast skill of 0.42 (doc 37's estimate of the share of New York rain-day variance already in the day-ahead price, the analyst's arithmetic rather than script output, used here as a stand-in). That makes a small, cheap product that complements the PRF Companion, not one that replaces it. A 3-day window has to be bought as three one-day contracts under the cap.

## What Kalshi released

| Date (2026) | What | Source | Status |
|---|---|---|---|
| 11-09 | Rain-hours class settled on the HRRR model analysis, data via Sensible Weather (USPRECIP, USPRECIPA) | Kalshi certification bucket, `USPRECIP.pdf`, LastModified 2026-11-09T12:29:31Z; terms at assets.kalshi.com/contract_terms/USPRECIP.pdf | READ (bucket listing); terms read by reviewer 1 |
| 11-10 | First rain-hours markets open (18 before 11-19, none traded) | `kalshi_rfq_rain_summary.csv`, `first_open_utc`; tracker raw snapshot | Kalshi API |
| 11-12 | `POST /weather_point_markets` and `/availability` documented | docs.kalshi.com/changelog.md | READ |
| 11-16 | First rain-total filing (USPRECIPTOTAL, USPRECIPTOTALA) | certification bucket | READ |
| 11-19 | MRMS Pass 2 classes (USPRECIPTOTAL2, USPRECIPHOURS2); doc 40's subject. Finance Magnates reports the feature as API-only | certification bucket; doc 40; financemagnates.com, 2026-11-19 | READ |
| 11-20 | Concert cancellation and postponement class (CONCERTCANCEL) posted; settles on JamBase | certification bucket; assets.kalshi.com/contract_terms/CONCERTCANCEL.pdf | READ (posting date; the image-only certification's own date was not read) |
| 11-24 | First concert markets | Kalshi API, series KXRFQCONCERT | READ |
| 11-26 | Windows may cross midnight (`end_date`, `max_window_days`, `max_window_hours`); requester ID hidden on KXRFQ quotes | changelog | READ |
| 11-30 | Consumer page "Kalshi Cover" first reported; we found no announcement from Kalshi | The Event Horizon (D. Gouker), 2026-11-30; Beinsure, 2026-11-30 | READ |
| 12-01 | New station-based count class (PRECIPDAYS): days with precipitation above a value | certification bucket | READ (bucket timestamp) |

**What the page sells (2026-12-02):**

| Item | Value | Source |
|---|---|---|
| Variables | `precip_total` and `precip_hours`, contiguous US only | `GET /trade-api/v2/weather_point_markets/availability` |
| Window | Whole local hours. On one calendar day, 0 to 24 is the whole day (24 hours, 25 on the night clocks fall back). Across midnight, at most 24 hours (`max_window_hours` 24, `max_window_days` 2) | same; docs.kalshi.com/getting_started/weather_rfqs.md |
| Lead | Window starts at least 6 hours and at most 365 days ahead | weather_rfqs.md |
| Thresholds | Up to 40 per event; a rain hour counts at 0.01 inch or more | weather_rfqs.md |
| Settlement | MRMS; an hour still missing 24 hours after the window comes from NOAA's HRRR analysis; settlement source listed as Sensible Weather | weather_rfqs.md; `GET /series/KXRFQRAIN` |
| Fees | `fee_type` quadratic, `fee_multiplier` 1, which we take to be the standard taker fee 0.07 x C x P(1-P) (`src/agri_hedge/pricing.py`) | `GET /series/KXRFQRAIN`; Kalshi's fee page was not read |
| Size | Position accountability $25,000 per strike per member. The page's "$20 max payout" is from a user's screenshot only | doc 40; screenshot (UNVERIFIED) |
| Incentives | None posted on any KXRFQ series on 2026-12-02. Whether one ran during the 22-24 November volume is unknown | `GET /incentive_schedules`; `incentive_programs?series_ticker=KXRFQRAIN` |
| Concerts | Postponed, cancelled, or either; shows 7 to 180 days out at larger venues in 10 metros; 249 markets, 3 traded, 30.4 contracts | docs.kalshi.com/getting_started/concert_rfqs.md; `/concert_cancellation_markets/availability`; Kalshi API |

**What the screenshot shows.** The user's 2026-12-02 screenshot of kalshi.com/weather shows:
- "Where will it rain? Pick a place and time. Get paid if it rains."
- An address field, day chips, and Morning, Afternoon, Evening and custom windows.
- A threshold set to "Light rain · over 0.10 in".
- A forecast probability map with MRMS radar overlays.

The page is the consumer front end of the RFQ contracts described above.

**There is no "markets" cancellation product.** The only cancellation cover is for concerts. A farmers' market or outdoor business can cover a rained-out day only as rain at its address during its hours. Nothing pays on the closure itself.

## How Kalshi did it, claim by claim

Kalshi changed four things the project held fixed:
- **Where it settles:** MRMS at the buyer's cell.
- **How markets are made:** on request, quoted by a maker, with no resting book.
- **How long it runs:** at most a day, priced off a forecast.
- **Who it targets:** consumers with small tickets and no subsidized alternative. The trades measured so far are API-era, and who placed them is unknown.

The table takes the 25 negative findings collected in [`cover_notes/claim_ledger.md`](../research/cover_notes/claim_ledger.md), grouped. "Holds" means the finding is still right for the population it was about.

| Finding (ledger #) | Doc | What Cover does | Verdict |
|---|---|---|---|
| Kalshi copy of PRF costs $1.09 per $1 against $0.61 subsidized (1); a grid index "is PRF without the subsidy" (8) | 09, 17 | Nothing; no month-long window can be requested, so no farm drought price exists | **Holds.** Cover sells where there is no subsidized product |
| Distance and gauge settlement are the largest loss (2, 3); stations cover 7.4% of PRF grids (4) | 07, 16 | Settles at the cell containing any point in the contiguous US; 72,286 points requested by 12-02 | **Settlement fixed, for day windows only.** Doc 40's month gain (+0.15 to +0.23 HE) needs a window the API refuses |
| Summer windows cannot be copied (5) | 17 | Same | **Not usable** until windows exceed a day; on monthly data the fitted summer gain is small (0.56 to 0.60, doc 40) |
| No two-month contracts (6); one month listed at a time, a winter cannot be locked in (11) | 16, 17, 25 | Windows up to a day; a day window may start up to 365 days ahead | **Holds for length.** Lead time is now long, but only for one day at a time |
| Whole-inch strikes (7) | 08 | Thresholds in hundredths of an inch | **Fixed.** MRMS's wet bias at Denver and Albuquerque (doc 40) means strikes would need site calibration |
| A grid index needs about 36,000 series (8) | 17 | Markets created on request: 234,464 rain-total markets by 12-02 | **Fixed by RFQ** |
| Resting depth is thin and vanishes with rewards; the Companion needs 5 to 10 times the depth (9, 10) | 12, 22, 35 | No book is needed for a small day ticket; a maker quotes each request | **Sidestepped for small tickets; untested at farm size.** No one has asked for a quote at the Companion's size ($134,251 of cover, doc 35) |
| New listings often do not trade (21) | 25, 40 | About 2% of requested markets trade; 96 contracts near the farms | **Holds.** RFQ removes the need for a book, but most requests get no fill |
| Collateral is costly over long lock-ups; a maker on the ranch book breaks even near a 14% load; pairing buys only diversification (12, 13, 22) | 26, 35, 38 | A daily contract's lock-up (about two days from listing to settlement) costs about 0.04% of fair premium (doc 36, an inference there) | **Sidestepped by horizon.** The ranch-book results were not rerun and still hold for drought |
| History-priced books lose to climate drift (14) | 26 | Priced off a forecast; drift does not matter for a day | **Sidestepped.** Forecast skill matters instead; see the price results |
| Rational firms pay almost nothing for rain cover (15) | 25 | 830,112 contracts across both series in two weeks. On rain total, 72% of requested contracts bought NO (mostly "no rain"), and 26% sit in wide sister pairs; that looks like trading rather than hedging (an inference) | **Not tested.** The firm-demand result was about firms with measured losses; nothing here measures hedging demand |
| Daily contracts are forecast-priced and hedge only forecast misses (16) | 25, 37 | That is the product | **Holds.** Kalshi sells exactly that, to buyers for whom a forecast miss is the risk |
| New York restaurants: the wrong shape and too small an exposure (17, 18) | 36, 37 | The buyer chooses the hours at the address | **Shape addressed, untested; exposure still small.** No HE was recomputed with service-hour windows |
| Packaging Kalshi contracts as "cover" risks insurance law (19) | 25, 36 | The exchange brands the contracts "Cover" itself | **Sidestepped for Kalshi; unchanged for us.** Press on Kalshi's business "microinsurance" pitch raises insurable-interest questions that apply equally here; no regulator action found |
| Settlement-source risk (20) | 25 | One provider (Sensible Weather) supplies the data and probably the makers' reference price; HRRR fills hours MRMS never publishes | **Changed, not removed** |
| Row crops (23), bridge insurance abroad (24), lenders (25) | 14, 25 | Not affected; contiguous US only | **Holds** |

**Where the project's modelling was too narrow:**
- **One product.** We modelled month-long drought cover for PRF ranchers, settled at airports, filled from resting books, priced on climatology, and collateralized for months.
- **Day contracts only for New York firms.** We looked at day contracts only for New York businesses on listed station contracts (docs 36-37).
- **No on-demand markets, no consumers.** We did not propose markets created on request, and we did not model consumers as buyers.

**Where it was right:**
- Drought cover through Cover is impossible today.
- The subsidy gap stands.
- Doc 36 said the constraint for non-farm buyers had moved from geography to contract shape and exposure size. Kalshi fixed the shape, and exposures are still small.
- Docs 16-17 named point or grid settlement and finer strikes. Kalshi built both, and the RFQ design removed the series-count objection we had raised against a grid contract.

**"Kalshi found a business" is not the same as "our conclusion was wrong":**
- What Kalshi has shown so far is volume and a stream of quote requests.
- In its first 14 days the quoting side lost $132,541 to requesters before fees, concentrated on three days. That is too short to judge whether making these markets pays.

## What the first 14 days of prices show

All rows are from `data/processed/kalshi_rfq_pricing_summary.csv` (full output in [`cover_notes/rfq_pricing_output.md`](../research/cover_notes/rfq_pricing_output.md)).
- **Sample:** every market in the two rain series that settled and traded, from 2026-11-19 to 2026-12-02. That is 5,068 markets, 8,604 trades, 739,285 contracts and 2,781 points.
- **Pull:** trades were pulled 2026-12-02 19:27 to 20:39 UTC. The summed trade counts match the API's volume in every market.
- **Intervals:** 90%, resampling whole settlement days (2,000 draws).

**Table A. Who paid what, contract-weighted unless stated.**

| Side | Contracts | Paid per $1 received | Load [90%] |
|---|---|---|---|
| All YES holders, makers included | 739,285 | 1.31 | +0.31 [+0.06, +0.48] |
| Same, weighting each market once | 5,068 markets | 1.05 | +0.05 [-0.07, +0.23] |
| Same, contract-weighted without the largest 1% of markets | | 1.19 | +0.19 |
| All requesters (taker side) | 739,285 | 0.69 | -0.31 [-0.35, -0.21] |
| Requesters who bought rain cover (YES on a market where YES pays on rain) | 320,290 | 0.88 | -0.12 [-0.20, -0.04] |
| Requesters who bought NO | 401,802 | 0.60 | -0.40 [-0.48, -0.25] |
| All requesters, without wide sister pairs | 545,521 | 0.71 | -0.29 [-0.34, -0.18] |
| All requesters, wide sister pairs only | 193,764 | 0.62 | -0.38 [-0.39, -0.36] |
| Rain-hours series, YES holders | 343,563 | 1.09 | +0.09 [-0.01, +0.22] |
| Rain-total series, YES holders | 395,721 | 1.49 | +0.49 [+0.07, +0.74] |

**How to read it:**
- **The quoting side lost.** Requesters gained $132,541 on $296,044 paid (Table A, taker row; the gain is payout minus premium).
- **Sister pairs are a quarter of that.** Requesters gained $36,551 in the wide pairs, 28% of their gain. Separately, someone buying only the cheaper of the two legs in every wide pair would have paid $59,605 and received $95,834 (+61%), because the two legs almost always settle the same way.
- **The rest is unexplained.** The remaining gain ($95,990) cannot be split into luck, better information or quoting error with this sample.
- **The contract-weighted YES figure is not a price of cover.** Its +0.31 comes from makers holding YES against requesters who bought NO, in a few large markets that settled dry. Eight of the ten largest markets are four sister pairs of equal or near-equal size, all settled dry.

**Table B. Calibration and skill (market-weighted).**

| Quoted YES price | Markets | Mean price | Rained (yes) [90%] |
|---|---|---|---|
| 0.0 to 0.1 | 59 | 0.08 | 0.19 [0.11, 0.29] |
| 0.1 to 0.2 | 412 | 0.14 | 0.16 [0.11, 0.25] |
| 0.3 to 0.4 | 741 | 0.34 | 0.41 [0.33, 0.47] |
| 0.5 to 0.6 | 809 | 0.55 | 0.57 [0.47, 0.66] |
| 0.8 to 0.9 | 340 | 0.84 | 0.71 [0.62, 0.81] |
| 0.9 to 1.0 | 179 | 0.92 | 0.55 [0.30, 0.70] |

- **Prices were too extreme at the ends.** The middle of the range is close to calibrated, but the lowest and the top two buckets exclude their own mean price.
- **Against November climatology,** for the 24-hour "any rain" markets (1,522 markets, 10 days), makers' Brier score is 0.237, against 0.380 for a constant climatological price of 0.194. Skill is 0.38 [0.25, 0.45].
- **Against the sample's own rain rate,** which was a wet 0.56, skill is only 0.04 [-0.04, +0.10]. The quotes beat climatology, but they did little to sort which points would get rain within those days.

**Why these numbers cannot stand in for a load:**
- **Few effective days.** Weighted by contracts, the sample is worth about 5.3 independent settlement days, and 9.4 weighting each market once (Kish's effective cluster count). Two thirds of contracts settled on 22-24 November. With so few clusters the percentile intervals are, if anything, too narrow.
- **The trades predate the consumer page.** 98.5% of contracts first traded before 30 November, and 96.6% settled before it. These are API-era trades, by whoever had API access, not consumer tickets. The earliest market in the sample opened on 2026-11-19 at 22:00 UTC, after the MRMS rulebooks were posted that morning, so none of the sample falls under the earlier HRRR-settled rain-hours filing.
- **Fees are an estimate.** Under the standard taker fee, fees were about $10,300, or 3.5% of what requesters paid. Whether makers pay a fee on these fills is not stated.
- **What this means for the project's price assumption.**
  - Keep $1.09 per dollar of expected payout (range 0.89 to 1.31) for monthly contracts (doc 9).
  - Keep the 20% load in doc 24's utility work.
  - Neither can be tested until a month-long window can be quoted.
- **Rate on line is not a load.** Doc 36's 2% to 12% of limit for commercial event rain insurance is a rate on line, so it cannot be set beside these loads.

## Farm short windows: where a one-day contract fits

`scripts/run_short_window_cover.py` computes base rates from the committed MRMS daily values at the farm points, 2020-11 to 2026-10 (six years). Sourced losses are in [`cover_notes/farm_short_windows.md`](../research/cover_notes/farm_short_windows.md).

**Table C. Chance of at least 0.25 inch in a 3-day window (window total), hay months.** Fair price of a $100 payout is 100 times the chance.

| Site | May | Jun | Jul | Aug | Sep |
|---|---|---|---|---|---|
| DFW | 0.49 | 0.23 | 0.16 | 0.18 | 0.20 |
| OKC | 0.44 | 0.32 | 0.21 | 0.20 | 0.08 |
| SGF | 0.54 | 0.49 | 0.31 | 0.25 | 0.30 |
| TPA | 0.36 | 0.63 | 0.63 | 0.72 | 0.68 |

**Hay farms, May (`short_window_cover_hay_value.csv`).**
- **Value at stake.** One cutting is worth $7,435 to $16,320 (farms.yaml acres, yield and price, four cuttings a year assumed).
- **Loss if it rains.** An assumed 8% of value is lost when the event happens, from a sourced range of about 1% to 25% (UNVERIFIED as a single figure).
- **At climatology,** the expected loss per cutting is $262 to $470. Cover priced at that rate is close to self-insurance.
- **If the farmer cuts only on days a forecast calls dry** (10% to 42% of May windows, depending on the site and the skill), the event chance in the windows actually cut falls to:
  - 0.07 to 0.09, and $46 to $87 per cutting, at a forecast skill of 0.42.
  - 0.10 to 0.12 at a skill of 0.25.
- **These skills are assumptions.** 0.42 is doc 37's estimate of the share of New York rain-day variance in the day-ahead price (the analyst's arithmetic, not script output; doc 37 is DRAFT), and the RFQ prices above show little skill beyond the sample's rain rate. A forecast archive for the farm points would replace both.

**What this means:**
- **One-day cover fits harvest weather.** Rain on cut hay, a rain-free spray window or a market day are the decisions it suits, and they complement the PRF Companion, which covers dry months.
- **The cap shapes the product.** A 3-day curing window has to be bought as three one-day contracts. That pays per wet day rather than on the 3-day total.
- **Day cover does not replace drought cover.** In November to February, the chance of 0.10 inch on any given day at the study farms is 3% to 20%. Drought is a month of such days not happening, and no strip of day contracts pays on a monthly total.

## What this changes in the project and the final report

**Corrections made on this branch (2026-12-02):**
- **[Doc 40](40_point_settled_rain_contracts.md).**
  - It now says the creation API caps windows at one local day, so "ask for a month" cannot be done through the API.
  - Sensible Weather is the listed settlement source, with the HRRR fallback for missing hours.
  - No incentive is posted on the series.
  - Prices are now measured here.
- **Final paper (`docs/final/final_paper.tex`).**
  - Section 1, item 5 and Section 7: the window cap and the Cover page.
  - Section 2: the trade data and the test count.
  - Section 8: the "settle at the farm" item; one sentence on the first two weeks of prices under Limits; the first next step, which now asks for longer windows rather than a month-long quote.
  - The conclusion's last sentence, and the Figure 2 caption.
  - The README source table gains the new rows.
- **Overview, demo guide and handoff.** `docs/00_OVERVIEW.md`, `docs/DEMO.md` and `AGENTS.md` point at doc 41. Their "ask for a month" items are reworded.

**How the paper's argument changes.** It changes little, and gets sharper:
- **The paper's chain still holds.** It runs: replacement fails, the complement fits, liquidity binds, and settlement location is the largest fixable loss. Kalshi has now fixed settlement location for one day at a time.
- **What changes is which gap is left.** The paper's Section 8 lists four changes; "settle at the farm" is now available but only for windows too short for drought. The remaining market gaps for a forage producer are window length (Section 8's "List two-month contracts", now one step earlier: any window over a day), a seller of drought-side size (Section 8's "Bring a drought-side market maker") and, against PRF, the subsidy.
- **The Cover launch fits the paper's diagnosis without proving the product works.** Kalshi removed the geography and order-book barriers and went first to buyers with no subsidized rival and short horizons. For those buyers the paper's New York case found that the binding limits are contract shape and exposure size, not geography (Section 6). Kalshi has addressed the shape; whether small day cover pays off for buyers is untested.

**New code, data and tests (this branch):**
- `scripts/run_rfq_pricing.py`:
  - Pulls every settled traded market's trades into a gitignored cache and runs `--offline` from that cache.
  - Writes `kalshi_rfq_pricing_markets.csv` and `kalshi_rfq_pricing_summary.csv`.
  - Covers loads by side, strike class, window and lead; requesters; calibration; Brier skill; sister pairs; concentration; and effective days.
  - Tests: `tests/test_rfq_pricing.py`, 13 tests.
- `scripts/run_short_window_cover.py`:
  - Writes `short_window_cover_rates.csv` and `short_window_cover_hay_value.csv`.
  - Tests: `tests/test_short_window_cover.py`, 5 tests.
- A tracker snapshot for 2026-12-02 (`kalshi_rfq_rain_summary.csv` and related files).

**Product ideas for the app, ranked:**
1. **Day cover at the farm point.** Quote a Cover-style contract at the farm's own MRMS cell from the short-window base rates, label it a hedge and not insurance (doc 36), and link out to Kalshi.
2. **Hay-curing cover.** A strip of one-day contracts over the curing days at a 0.25-inch threshold, offered only on forecast-dry cutting days, sized from the cutting's value.
3. **A rain-free spray window.** A dry-pays contract for the hours after an application. Daily data overstate the chance; this needs hourly MRMS.
4. **Companion on MRMS, ready for longer windows.** Rerun doc 21's Companion with MRMS at the farm, so the app can switch over the day Kalshi accepts month-long windows.

## Limits

- **Fourteen settlement days, about five effective,** almost all before the consumer page. The price results describe Kalshi's API-era trading, not consumer Cover tickets, and cannot estimate a lasting load.
- **Taker = requester is an inference.** If makers sometimes take, the requester rows mix both.
- **The window cap is an API setting read on one day.** It was loosened on 2026-11-26, and the rulebook sets no maximum, so it can change without a new filing.
- **The farm values rest on several assumptions.** The loss shares are rough, the forecast skill is assumed, the base rates come from six years at one point per site, and MRMS reads wet at Denver and Albuquerque.
- **Press sources.** Two press pieces were read (The Event Horizon, Beinsure). Others (RG.org, GamingToday, PredictionNews, the Financial Times) could not be opened. Statements about Kalshi's business clients (about 500 firms, Susquehanna and Jump as counterparties) concern business hedging generally; none ties them to Cover.

## What to do next

1. **Ask Kalshi for longer windows.**
   - Who: the user, by email to Kalshi's institutional contact. We place no orders and use no account.
   - What to ask: whether windows longer than a day are planned, and for read access to the `/pricing` reference probability.
   - Why: a month-long quote is still the one-step test of drought cover.
2. **Track it weekly.**
   - Rerun `scripts/track_kalshi_weather.py` and `scripts/run_rfq_pricing.py` (online).
   - Record `max_window_hours` from the availability endpoint, and watch Kalshi's certification bucket for new filings.
   - Requoting the price results after four more weeks would put the sample on post-page trades.
3. **Rerun the Companion on MRMS** (doc 40, next step 2).
4. **Get a forecast archive for the farm points.** NWS probability-of-precipitation forecasts would replace the assumed forecast skill in the hay numbers.

## Numbers table

| Quantity | Value | Source | Status |
|---|---|---|---|
| Consumer page first reported; no announcement found | 2026-11-30; kalshi.com/cover, /weather, /concerts | The Event Horizon (Gouker), https://nexteventhorizon.substack.com/p/kalshi-cover ; Beinsure, https://beinsure.com/news/kalshi-targets-microinsurance-as-500-firms-buy-event-contracts/ | READ 2026-12-02 |
| Variables and domains | `precip_total`, `precip_hours`; conus only; alaska, hawaii, carib, guam with none | https://api.elections.kalshi.com/trade-api/v2/weather_point_markets/availability | READ 2026-12-02 (main session) |
| Window cap | `max_window_hours` 24, `max_window_days` 2; one calendar day may run 25 hours on fall-back night | same; https://docs.kalshi.com/getting_started/weather_rfqs.md lines 40-41 | READ 2026-12-02 |
| Lead and thresholds | at least 6 hours and at most 365 days ahead; up to 40 thresholds per event; a rain hour is 0.01 inch or more | weather_rfqs.md lines 29, 38 | READ |
| Docs page lag | the page still says production offers only rain hours; the live endpoint lists both | weather_rfqs.md line 11 | READ |
| Missing MRMS hours | from 24 hours after the window, taken from NOAA's HRRR analysis | weather_rfqs.md line 183 | READ |
| Reference probability for makers | GEFS ensemble forecast or, for some windows, climatology; allowlisted; licensed | weather_rfqs.md lines 226-237 | READ; the provider being Sensible Weather is an inference |
| Settlement source; fee | Sensible Weather; quadratic, multiplier 1 | https://api.elections.kalshi.com/trade-api/v2/series/KXRFQRAIN | READ 2026-12-02 (main session) |
| Filings (posting times) | USPRECIP 2026-11-09; USPRECIPTOTAL 11-16; USPRECIPTOTAL2 and USPRECIPHOURS2 11-19; CONCERTCANCEL 11-20; PRECIPDAYS 12-01 | https://kalshi-public-docs.s3.amazonaws.com/?list-type=2&prefix=regulatory/product-certifications/ | READ (LastModified) |
| USPRECIP settles on HRRR | count of hours on the HRRR analysis | https://assets.kalshi.com/contract_terms/USPRECIP.pdf | read by reviewer 1 |
| First rain-hours markets; markets before 11-19 | 2026-11-10 20:00 UTC; 18, none traded | `kalshi_rfq_rain_summary.csv` `first_open_utc`; tracker raw snapshot | Kalshi API |
| Cross-midnight windows and hidden requester ID | 2026-11-26 | https://docs.kalshi.com/changelog.md | READ |
| Concert cover | 7 to 180 days out, larger venues, 10 metros; 124 + 62 + 63 markets, 3 traded, 30.4 contracts | docs.kalshi.com/getting_started/concert_rfqs.md; `/concert_cancellation_markets/availability`; `/markets?series_ticker=KXRFQCONCERT` (and C, P) | READ 2026-12-02 |
| Incentives | none of 636 schedules is a KXRFQ series | `/incentive_schedules`; `/incentive_programs?series_ticker=KXRFQRAIN` | READ 2026-12-02 |
| Tracker, 2026-12-02 19:22 UTC, rain total | 234,464 markets; 72,286 points; 4,849 traded; 442,873.64 contracts; median traded market 30; longest window 25 h; 84% of contracts on strike zero; 433 markets and 96 contracts within 25 mi of a farm | `kalshi_rfq_rain_summary.csv`, snapshot 20261202T192231Z | Kalshi API |
| Same, rain hours | 153,291 markets; 68,023 points; 3,332 traded; 387,238.3 contracts | same | Kalshi API |
| Same, 2026-11-29 | 148,746; 44,196; 2,755; 385,495.81 (rain total); 96,642; 1,921; 344,645.3 (rain hours) | same, snapshot 20261129T145950Z | Kalshi API |
| Share of requested rain-total markets traded | 2.1% (4,849 / 234,464) | same | arithmetic |
| Earliest market in the pricing sample | opened 2026-11-19 22:00 UTC (rain total); 2026-11-20 08:13 UTC (rain hours) | `kalshi_rfq_pricing_markets.csv`, `open_time` | computed |
| Pricing sample | 5,068 settled traded markets; 8,604 trades; 739,284.57 contracts; 2,781 points; 14 settlement days 2026-11-19 to 12-02; trade counts match API volume in all markets | `kalshi_rfq_pricing_summary.csv`; script log | computed |
| All YES holders, load | +0.306 [0.056, 0.475] contract-weighted; +0.052 [-0.069, 0.228] market-weighted | same, section `overall`, both series | computed |
| Requesters, load and gain | -0.309 [-0.354, -0.211]; premium $296,044, payout $428,585, gain $132,541 | same, `overall` taker row (`premium`, `payout`) | computed |
| Requesters who bought rain cover | -0.116 [-0.201, -0.043]; 320,290 contracts | section `requesters` | computed |
| Requesters who bought NO | -0.400 [-0.477, -0.246]; 401,802 contracts | same | computed |
| Requesters without wide pairs; wide pairs only | -0.289 [-0.344, -0.184], gain $95,990; -0.378, gain $36,551 | same | computed |
| Share of requested contracts buying NO, rain total | 72% (`share_taker_yes` 0.281) | section `overall`, KXRFQRAIN taker row | computed |
| Sister pairs | 1,207 pairs; outcome agreement 0.996; 251 priced more than 0.30 apart, 26.2% of contracts, 92% equal-size legs; cheap side cost $59,605, paid $95,834 (+60.8%) | section `sister-class pairs and concentration` | computed |
| Concentration | largest 1% of markets hold 17.4% of contracts; YES load without them +0.190; without wide pairs +0.258 | same | computed |
| By series, YES holders, contract-weighted | rain hours +0.087 [-0.013, 0.220]; rain total +0.490 [0.070, 0.743] | section `overall` | computed |
| Calibration buckets | Table B | section `calibration`, both series | computed |
| Brier, 24-hour any-rain markets | 1,522 markets, 10 days; makers 0.237; climatology 0.380 at price 0.194; skill 0.375 [0.254, 0.454]; against the sample rate (0.559): 0.037 [-0.041, 0.103] | section `brier` | computed |
| Effective settlement days | 5.25 contract-weighted; 9.40 market-weighted | section `requesters` | computed |
| Contracts first traded / settled before 2026-11-30 | 98.5% / 96.6% | same | computed |
| Contracts settled 22-24 November | 69.8% | `kalshi_rfq_pricing_markets.csv`, `settlement_day`, `contracts` | computed |
| Fee estimate | about $10,300, 3.5% of requesters' premium, assuming the standard taker fee on every trade and none for makers | `kalshi_rfq_pricing_markets.csv` and trade cache; `pricing.py` fee formula | computed by reviewer 3; assumption stated |
| Base rates | Table C; 0.10-inch day in Nov-Feb 0.03 to 0.20 by site | `short_window_cover_rates.csv` (`threshold_in`, `window_days`, `rule`, `prob`) | computed; six years |
| Hay cutting value; expected loss in May | $7,435 to $16,320; $262 to $470 at climatology; $46 to $87 and chance 0.07 to 0.09 at skill 0.42; chance 0.10 to 0.12 at skill 0.25 | `short_window_cover_hay_value.csv` | computed; loss share and skill assumed |
| Rain on cut hay | 22% dry matter for 1 inch after one day of curing (6.3% with no rain) | Rankin and Undersander, UW Focus on Forage 2:4, https://fyi.extension.wisc.edu/forage/files/2014/01/Raindam.pdf | READ by the farm researcher |
| Commercial event rain insurance | 2% to 12% of limit (rate on line) | doc 36 | repo doc |
| Daily contract lock-up cost | about 0.04% of fair premium, for about two days from listing to settlement | doc 36 | repo doc; an inference there; doc 36 is DRAFT |
| Companion size | $134,251 of cover | doc 35; `cost_of_capital_companion_legs.csv` | repo doc |
| Airport to farm distance | 29 to 55 miles at the PRF sites | final paper Section 2; doc 04 | repo doc |
| Monthly Kalshi cost per $1 of expected payout | $1.09 (0.89 to 1.31) | doc 09 | repo doc |
| Doc 40 month HE | 0.47 airport, 0.71 MRMS at the farm (ratio of one); 0.58 and 0.73 (fitted) | doc 40, Table B | repo doc |
| Tests | 461 passed, 2026-12-02 | `.venv/bin/python -m pytest` | run |

## Reproduce

```bash
.venv/bin/python scripts/run_rfq_pricing.py --offline     # a few seconds; needs data/raw/kalshi_rfq/ (gitignored)
.venv/bin/python scripts/run_rfq_pricing.py               # online: repages settled markets, pulls new trades (rate-limited; about an hour from empty)
.venv/bin/python scripts/run_short_window_cover.py        # about 1 s, committed data only
.venv/bin/python scripts/track_kalshi_weather.py          # dated tracker snapshot; needs internet
.venv/bin/python -m pytest tests/test_rfq_pricing.py tests/test_short_window_cover.py
```

## Sources

- KalshiEX LLC, Trade API v2: `weather_point_markets/availability`, `series/KXRFQRAIN`, `series/KXRFQRAINHOURS`, `markets` and `markets/trades` for both series, `incentive_schedules`, `concert_cancellation_markets/availability`, read 2026-12-02: https://api.elections.kalshi.com/trade-api/v2
- Kalshi API documentation, "Weather Cover Markets" and "Concert Cover Markets", and the changelog: https://docs.kalshi.com/getting_started/weather_rfqs.md ; https://docs.kalshi.com/getting_started/concert_rfqs.md ; https://docs.kalshi.com/changelog.md
- Kalshi product certifications (USPRECIP, USPRECIPTOTAL, USPRECIPTOTAL2, USPRECIPHOURS2, CONCERTCANCEL, PRECIPDAYS): https://kalshi-public-docs.s3.amazonaws.com/?list-type=2&prefix=regulatory/product-certifications/
- D. Gouker, "Kalshi Cover", The Event Horizon, 2026-11-30: https://nexteventhorizon.substack.com/p/kalshi-cover
- Beinsure, 2026-11-30: https://beinsure.com/news/kalshi-targets-microinsurance-as-500-firms-buy-event-contracts/
- Finance Magnates, 2026-11-19: https://www.financemagnates.com/fintech/kalshi-rolls-out-on-demand-event-contracts-starting-with-custom-weather-and-concert-rfqs/
- M. Sellers, Insurance Business, 2026-11-30 (Kalshi's business "microinsurance"; not specific to Cover): https://www.insurancebusinessmag.com/us/news/breaking-news/kalshi-is-selling-small-businesses-microinsurance--agents-should-look-at-the-fine-print-599262.aspx
- Sensible Weather: https://www.sensibleweather.com/
- P. Rankin and D. Undersander, "Rain damage to forage during hay and silage making", UW Focus on Forage 2:4 (2000): https://fyi.extension.wisc.edu/forage/files/2014/01/Raindam.pdf
- Research notes for this doc: [`docs/research/cover_notes/`](../research/cover_notes/) (web research, claim ledger, farm short windows, pricing output, synthesis draft and its review)
