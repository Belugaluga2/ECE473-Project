# Web research: Kalshi "Cover" (kalshi.com/weather), for doc 41

Access date for every source: 2026-12-02. API pulls were run at about 19:23 UTC on 2026-12-02. Scratch copies of the docs and filings were kept only in the session scratchpad. No repo files were edited or committed. Doc 36 already cites Sensible Weather's scale, WeatherPromise's 3-8% price, Vortex, TMHCC, Beazley, Eventsured, Blanket and the Insurance Business insurable-interest piece. Doc 40 already has the USPRECIPTOTAL2/HOURS2 terms, the Sensible Weather data route and the $25,000 accountability level. Below is only what is new.

## 1. What Cover is, when it launched, and what it covers

**There was no public launch announcement. The first press was 2026-11-30.**
- The Event Horizon (Dustin Gouker) says Kalshi "quietly" rolled out a "consumer-facing insurance-like product" at kalshi.com/cover. It has sub-pages kalshi.com/weather (rain only, contiguous US) and kalshi.com/concerts. kalshi.com/flights returns 404. The author got a quote on an Olivia Rodrigo show and found no ticket was needed. https://nexteventhorizon.substack.com/p/kalshi-cover (2026-11-30). READ
- Beinsure repeats this and adds Kalshi's "microinsurance" pitch to businesses. https://beinsure.com/news/kalshi-targets-microinsurance-as-500-firms-buy-event-contracts/ (2026-11-30). READ
- Gouker's X post: https://x.com/DustinGouker/status/2127390749914456504. UNVERIFIED (search snippet only)
- RG.org: https://rg.org/news/prediction-markets/kalshi-cover-rain-concert-cancellation-event-contracts-cftc-filings. UNVERIFIED (403; snippet says Kalshi self-certified the classes "on Nov. 19")
- GamingToday: https://www.gamingtoday.com/news/kalshi-cover-launches-with-weather-and-concert-contracts/. UNVERIFIED (403; snippet says concert cover "pays one dollar a contract if a show is postponed, canceled or either")
- CriptoTendencia: https://criptotendencia.com/2026/12/01/kalshi-cover-contratos-lluvia-cancelacion-conciertos. UNVERIFIED (timed out)

**The pieces arrived in this order:**
- 2026-11-12: Kalshi's API changelog adds the on-request weather endpoints (`POST /weather_point_markets`, `/availability`). https://docs.kalshi.com/changelog.md. READ
- 2026-11-19: Finance Magnates reports on-request markets as API-only, with rain live in the contiguous US and concerts "will launch soon". The first maker access was through Talos. https://www.financemagnates.com/fintech/kalshi-rolls-out-on-demand-event-contracts-starting-with-custom-weather-and-concert-rfqs/. READ
- About 2026-11-20: Deadspin says on-request markets have "yet to go live". https://deadspin.com/prediction-markets/legal-news/kalshi-to-launch-on-request-markets-for-weather-and-concerts/. READ, but the page shows no date
- 2026-11-24: the first concert-cover markets were created (API, below).
- 2026-11-30: the consumer Cover pages are reported.
- The docs now title these "Weather Cover Markets" and "Concert Cover Markets" and use the WebSocket channel `cover_market_lifecycle`. So "Cover" is Kalshi's own name for the whole `KXRFQ*` family. https://docs.kalshi.com/getting_started/weather_rfqs.md, https://docs.kalshi.com/getting_started/concert_rfqs.md, https://docs.kalshi.com/websockets/cover-market-and-event-lifecycle.md. READ

**What can be covered.** The user called this a feature for "cancellations for markets and weather". In fact it is rain at a point plus concert cancellation. There is no market or business-closure cancellation product. Flights are switched on in the API but have no filed rulebook.

1. **Rain at a point (live).** The production availability endpoint returns two variables, `precip_total` and `precip_hours`, both limited to the `conus` domain. The other limits:
   - windows are whole hours, at most 24, and may cross midnight (`max_window_days: 2`, `max_window_hours: 24`)
   - a window must start at least 6 hours ahead and within 365 days
   - an event can hold at most 40 strikes
   - each account has a rolling 24-hour creation limit, and there is a second limit across all users. Neither number is published.

   Sources: https://api.elections.kalshi.com/trade-api/v2/weather_point_markets/availability (READ, live JSON) and weather_rfqs.md (READ). The docs page still says production offers only `precip_hours`. The live endpoint contradicts it, and the UI's "Light rain · over 0.10 in" is a `precip_total` strike.

   **This matters for doc 40, which says the terms set no maximum window.** The rulebook may have no maximum, but the creation API caps windows at 24 hours. Month-long drought cover cannot be requested through this endpoint today.
2. **Temperature (demo only).** `max_temp` and `min_temp` are offered only on the demo exchange, conus only. They would settle on NOAA's HRRR model alone, with no observation behind them. Source: demo availability JSON and weather_rfqs.md. READ. There is no snow variable.
3. **Concert cancellation or postponement (live, almost no trades).**
   - Rulebook CONCERTCANCEL; contract terms at https://assets.kalshi.com/contract_terms/CONCERTCANCEL.pdf. READ. The certification PDF (https://kalshi-public-docs.s3.amazonaws.com/regulatory/product-certifications/CONCERTCANCEL.pdf) was posted 2026-11-20, but it is image-only and the certification date could not be read from it.
   - Settlement source: JamBase. Three covers: `postponed` (KXRFQCONCERTP), `cancelled` (KXRFQCONCERTC), `either` (KXRFQCONCERT). Each settles at $1.
   - Shows must start more than 7 days out and at most 180 days out, at larger venues in 10 metros.
   - Excluded: festivals, online shows, youth acts, and shows with no start time. A start-time change of 6 hours or less is not a postponement. A move of more than 50 miles is a cancellation.
   - "Excluded Disruptions" (sabotage, violence, cyber attacks, security closures) resolve to the last fair price. Weather, illness, low ticket sales and labour actions do pay.
   - Fee type quadratic, multiplier 1. Position accountability $25,000 per strike per member.
   - Series metadata at https://api.elections.kalshi.com/trade-api/v2/series/KXRFQCONCERT lists a long insider-prohibition list: artist, crew, venue, promoter, event-cancellation insurers, JamBase staff, and anyone who can edit the JamBase listing. READ
4. **Flights (enabled in the API, not filed).**
   - `GET /flight_disruption_markets/availability` on production returns `enabled: true`. It offers covers cancelled, delayed or either; departure or arrival delay in 30-minute steps up to 360 minutes; US departures only; 60 days ahead; at least 120 minutes before the flight. https://api.elections.kalshi.com/trade-api/v2/flight_disruption_markets/availability. READ
   - The flight docs page was removed, and no flight rulebook appears among Kalshi's posted filings since 2026-11-10 (S3 listing below). Kalshi's earlier JFK flight market is in doc 36 (Fortune, 2026-07-27).

**"MRMS CARIBBEAN" is a radar overlay, not coverage there.** The availability endpoint lists five MRMS domains:

| Domain | Box |
|---|---|
| conus | 20-55N, 60-130W |
| alaska | |
| hawaii | |
| carib | 10-25N, 60-90W (contains Puerto Rico and the USVI) |
| guam | |

Both rain variables are offered only in `conus`. The land rule says a cell must touch "US state or territory land", so Puerto Rico could be switched on without new code. That last point is an inference. Source: availability JSON, READ.

**No new weather rulebook after USPRECIPTOTAL2/HOURS2.** Kalshi's public S3 bucket can be listed (https://kalshi-public-docs.s3.amazonaws.com/?list-type=2&prefix=regulatory/product-certifications/, READ, 6,243 objects). This is a new, repeatable way to watch for filings. Weather-related postings since 2026-11-10:
- RAININCHESSCALAR(A) and PRECIPDAYSSCALAR(A), 11-12
- SNOWDAYSSCALAR(A), 11-12
- TEMPDAYCOUNTSCALAR, 11-13
- USPRECIPTOTAL and USPRECIPTOTALA, 11-16 (a first version before "2")
- RAINAVGPERIOD(A), 11-17
- USPRECIPTOTAL2 and USPRECIPHOURS2, 11-19
- CONCERTCANCEL(A), 11-20
- PRECIPDAYSSCALAR amendment, 11-25
- **PRECIPDAYS / PRECIPDAYSA, 12-01.** This is a new station-based class: "Will the number of <weekdays/weeknights/weekend days/weekend nights/days/nights> on which the precipitation recorded in <area> <time range> is … <value> inches be <comparator> <count>". The source agencies are The Weather Company, then NWS. It is listed from 2026-12-01. This is the season-count product doc 36 discussed, now as a class. https://kalshi-public-docs.s3.amazonaws.com/regulatory/product-certifications/PRECIPDAYS.pdf (READ, cover letter dated 2026-12-01)
- SNOWOVERTIME Amendment 4, 12-02

Nothing names Puerto Rico, the Caribbean, flights or temperature-at-a-point.

## 2. Who quotes, and Sensible Weather's role

- **Kalshi names Sensible Weather as the settlement source for both rain cover series.** `GET /series/KXRFQRAIN` and `/series/KXRFQRAINHOURS` return `"settlement_sources":[{"name":"Sensible Weather"}]`, scope CONUS, fee_type quadratic, multiplier 1. READ (live JSON). Doc 40 had only "MRMS received through Sensible Weather". No press source has reported a Kalshi–Sensible relationship: searches found Sensible only as a "comparable product". No partnership announcement was found.
- **Makers get a reference price from a licensed provider, almost certainly Sensible.** `GET /weather_point_markets/{ticker}/pricing` returns the "weather data provider's probability" that a rain market settles Yes. It is built from GEFS ensemble forecasts, or from climatology for windows beyond forecast range. Access is allowlisted (institutional@kalshi.com). The data is "licensed from the provider", may be used only for quoting on Kalshi, and may not be redistributed. Source: weather_rfqs.md, READ. That the provider is Sensible is an INFERENCE from the series settlement source. So the same firm that prices consumer weather guarantees probably supplies the fair-value anchor makers quote around.
- **Maker identity is not public.**
  - Makers have 3 seconds to confirm an accepted quote; RFQs arrive on the `communications` channel (weather_rfqs.md, READ).
  - From 2026-11-26, an RFQ on any `KXRFQ` market hides the requester's ID (changelog, READ).
  - For business hedges generally, Insurance Business and Beinsure say "Susquehanna and Jump Trading mostly take the other side", Jump is an investor in the broker Castle, and Kalshi pays cash liquidity incentives. https://www.insurancebusinessmag.com/us/news/breaking-news/kalshi-is-selling-small-businesses-microinsurance--agents-should-look-at-the-fine-print-599262.aspx (Matthew Sellers, 2026-11-30, READ). Neither article ties these firms to Cover.
- **No liquidity incentive is posted on any `KXRFQ` series.** `GET /incentive_schedules` returns 636 schedules and none is a KXRFQ series. `GET /incentive_programs?series_ticker=KXRFQRAIN` (and the RAINHOURS and CONCERT versions) returns empty. Station rain series such as KXPRECIPDAYSWEEKDAYS and KXSNOWDAYS do carry schedules. READ (live JSON)
- **Sensible Weather itself:**
  - Founded 2019, Santa Monica.
  - Guarantees for rain, heat and heavy snow, sold at checkout through KOA, Hipcamp, Campspot, PGA of America, Noble House and Inntopia; it also has film-production and "For Insurance Companies" lines. https://www.sensibleweather.com/ (READ)
  - Payout is automatic, triggered by weather during booked hours, from "multiple trusted data sources". https://sensiblehelp.zendesk.com/hc/en-us/articles/40877082840211-How-do-Weather-Guarantees-work (READ, updated 2026-02-07)
  - Its help pages reportedly say the guarantee is "not insurance", and partners are not liable for payouts (KOA FAQ). UNVERIFIED (snippet)
  - Funding: a $12M Series A (2022, Infinity Ventures), EP Golf Ventures (2023), American Express Ventures; about $22M total per CB Insights. UNVERIFIED (snippets/aggregators)
  - The TCP Insurance film-shoot product (2026-07-13): https://fintech.global/2026/07/13/sensible-weather-and-tcp-insurance-protect-film-shoots/. UNVERIFIED (not opened)
  - No reinsurer or underwriter of Sensible's guarantees was found.

## 3. Pricing, fees, limits, promotions

- **Fees.** Every Cover series is `fee_type: quadratic`, `fee_multiplier: 1` (series JSON, READ). That matches the standard taker fee the repo uses, 0.07 × C × P × (1−P) (`src/agri_hedge/pricing.py`). On a $20 max payout at a 30-cent price that is 0.07 × 20 × 0.21 = $0.29, rounded up to $0.30, or 1.5% of the payout. That figure is an INFERENCE: Kalshi's fee-schedule page was not opened (kalshi.com returns a Vercel bot checkpoint, 429). The August 2026 maker-fee rules (multiplier 0.25, and a quoter swap for combos) are in the changelog. Whether RFQ makers pay a maker fee on Cover fills is not stated.
- **No published load or example Cover price was found.** Insurance Business's "15% rate on line" is the rice-tariff trade, not Cover; some search summaries mix the two up. Your repo's `scripts/run_rfq_pricing.py` already measures realized loads from settled RFQ trades, so that is the place for price evidence.
- **The "$20 max payout" default and the "Paid from your predictions account" wording come only from your user's photo.** No source gives a per-user dollar cap. Known limits are the API creation limits above and the $25,000 per strike per member accountability level. UNVERIFIED
- **No launch promotion was found**, and there are no incentive schedules on KXRFQ series.
- **Concert-cover activity in the API** (`/markets?series_ticker=…`, limit 1000, single pages): 124 "either", 62 "cancelled" and 63 "postponed" markets, first created 2026-11-24 21:52 UTC. Only 3 have traded, 30.4 contracts in total. Last prices were $0.10, $0.20 and $0.10. READ (live JSON)
- **The rain-market count since doc 40's 2026-11-29 snapshot was not refreshed.** The API returned 429 when I paged it. The repo has `data/processed/kalshi_rfq_rain_traded_*_20261202.csv` (not inspected by me) and the tracker can be rerun.

## 4. Press, regulatory and critical commentary

- **Kalshi frames it as "microinsurance".** Nicolas Hull, Kalshi's director of business development, says "almost a form of microinsurance" and that about 500 businesses have hedged on Kalshi. Kalshi turned down an insurer that wanted to hedge wildfire risk. Lockton's Sarah Downey says commercial adoption is limited. Pew is cited for sports being 80% of Kalshi volume from July 2024 to April 2026. Kalshi stopped serving Utah after an appeals court declined to halt state enforcement (late November 2026), and more than 20 states are litigating. Insurance Business and Beinsure, 2026-11-30, READ. Both credit the Financial Times. The FT article itself was not found: UNVERIFIED.
- **The insurance critique** in those pieces: no insurable interest, no policy forms filed with state insurance departments, no guaranty fund, no unfair-claims protection, and a possible "unlicensed insurance" challenge. **No state insurance department, NAIC or CFTC action specific to Cover was found.**
- **ASIC.** The headline "ASIC has already shut the pitch" (https://predictionnews.com/story/kalshi-pitches-tariff-and-weather-cover-to-small-firms-asic-has-already-shut-the) is UNVERIFIED (403). What can be confirmed is general: ASIC's 2026 statement that no prediction market is licensed in Australia and that such contracts resemble binary options. https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2026-releases/26-261mr-asic-statement-prediction-markets/ UNVERIFIED (not opened; snippet). Kalshi lists Australia as restricted.
- **The Weather Company partnership** (2026-08-27; settlement data and odds on weather.com) is already in repo docs 05, 06 and 36. Nothing new about Cover was found there.

## 5. Comparable products (what is new beyond docs 25 and 36)

- **WeatherPromise.**
  - Dynamic price of 3-8% of trip cost, depending on destination, dates and length (Skift, 2026-02-25; Vrbo add-on). https://skift.com/es/2026/02/25/vrbo-guests-can-pay-fees-to-get-refunds-when-rain-ruins-a-stay/ UNVERIFIED (snippet)
  - JetBlue's FAQ says thresholds are set from location and season history, and a looser trigger (days with more than 2 hours of rain) is cheaper. https://www.jetbluevacations.com/why-jetblue-vacations/weatherpromise UNVERIFIED (snippet)
  - The payout is all-or-nothing: one rainy day refunds the whole trip. The Travel + Leisure example is $262-$307 to cover a 7-day, $5,000 trip, about 5-6% of the trip cost (a ratio I computed from the snippet's figures). UNVERIFIED (snippet)
- **Concert-ticket protection.** Allianz Event Ticket Protector costs about 10% of the ticket price (CNBC, https://www.cnbc.com/select/event-ticket-insurance-worth-it/). UNVERIFIED (snippet). Unlike Kalshi's concert cover, it is licensed insurance, needs a ticket, and covers the buyer's own illness and travel. Kalshi's cover pays on a JamBase status alone.
- **Vortex.** HailSafe went direct to buyers in March 2026 (https://rss.globenewswire.com/news-release/2026/03/24/3261262/0/en/Vortex-Weather-Insurance-Launches-Direct-Access-to-HailSafe-Parametric-Hail-Insurance.html). RainSure pays from 0.01 in. UNVERIFIED (snippets). RainSure itself is already in doc 36.
- **WeatherCheck and Arbol.** Nothing new found for WeatherCheck. Arbol is already in docs 02 and 25.

## Open questions

1. Who are Cover's makers, and does Sensible Weather (or an affiliate) quote as well as supply settlement data and the reference probability? If it does, what conflict rules apply?
2. Is the `/pricing` provider Sensible? How far is its GEFS or climatology probability from the prices makers actually fill? This is testable with run_rfq_pricing.py output if the main session can get allowlisted.
3. Is the $20 max payout a default or a cap? Are there per-user or per-day limits on the consumer page? Do Cover fills pay the standard taker fee, and does the maker pay a fee?
4. Will Kalshi raise the 24-hour `max_window_hours` limit? The rulebook allows any whole number of hours, but the API caps windows at 24. A month-long window is the condition for drought cover (doc 40).
5. When will the `carib`, `alaska`, `hawaii` and `guam` domains get variables, and would Puerto Rico need a rulebook amendment?
6. Will temperature-at-a-point launch, settling on HRRR model output alone? That is a basis-risk question for a model-settled contract.
7. Will flight disruption cover be filed? The endpoint is enabled but no rulebook is posted.
8. Will any state insurance regulator act on Cover, given there is no ticket or insurable-interest requirement?
9. What do the RG.org, GamingToday, PredictionNews and FT pieces add? I could not open them (403).
10. How did RFQ rain volume move from 2026-11-29 to now, once Cover put a consumer front end on it? Rerun `scripts/track_kalshi_weather.py` and compare.

Note: the docs changelog already carries entries dated "December 3, 2026" as of 2026-12-02 (KalshiRFQ sharding and others).