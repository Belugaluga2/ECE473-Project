# Kalshi (and similar) event contracts as weather cover for an outdoor restaurant or shop: feasibility as of 2026-11-28

Reading notes for the report writer (not a section):

- **Order.** The four New York City questions come first, as the coordinator asked (scope update: NYC, daily high temperature and daily rain, both settled on Central Park). The original, wider questions follow and keep everything gathered on other cities and contract families.
- **Where my own numbers come from.** "My pull" means Kalshi's public, unauthenticated API (`https://api.elections.kalshi.com/trade-api/v2`) on 2026-11-28. Times: series catalog and all open weather markets 05:32-05:36 UTC; order-book snapshot A 05:37 UTC (00:37 EST); snapshot B 05:54 UTC (00:54 EST); snapshot C 19:07-19:08 UTC (2:07 PM EST, a Saturday); settled-market history pulled 05:38-05:40 UTC, covering event dates 2026-10-13 to 2026-11-26. Station comparisons use ACIS (`https://data.rcc-acis.org/StnData`) daily data 2006-2025 and Iowa Environmental Mesonet hourly precipitation 2016-2025. All are my computations, not published results.
- **Raw files.** The small scripts, their printed outputs and the order-book snapshots were copied to `computations/kalshi_fit/` beside this note. The larger raw downloads were not kept and can be re-pulled with those scripts.
- **Search limit.** The shared web-search budget ran out partway through. After that I could only open pages whose address I already had. Gaps caused by this are marked.
- **Two articles left to another researcher.** I read the insurancebusinessmag.com article ("Is a Kalshi-style weather contract insurance? Look to insurable interest", 2026-11-09) once, before the instruction to skip it; I did not read the jayschulman.com article. Both are covered in `research_notes/Outdoor business weather cover/user_supplied_articles.md`, so I cite them only in passing.
- **Not legal advice.** Legal and tax points report what the sources say.

## NYC 1. What exactly do the New York daily high-temperature and daily rain contracts settle on?

### Takeaway
Both settle on Central Park (station code CLINYC / KNYC) as published by The Weather Company at weather.com/kalshi, for a day that runs midnight to midnight in standard time (1:00 AM to 1:00 AM on the clock in summer). The rain contract is one yes/no question (any measurable rain, at least 0.01 inch); the temperature contract is six bins around the forecast (four 2°F brackets and two open tails). Both are listed only the day before and pay the next morning at about 7 AM Eastern.

### Cited Findings

**Daily high temperature (series KXHIGHNY)**
- Rule text of a live market: "If the maximum temperature recorded at New York City (CLINYC) for Nov 28, 2026, is between 52-53° fahrenheit according to The Weather Company, then the market resolves to Yes." — [Kalshi API, market KXHIGHNY-26NOV28-B52.5, read 2026-11-28 05:52 UTC](https://api.elections.kalshi.com/trade-api/v2/markets/KXHIGHNY-26NOV28-B52.5)
- Structure: six markets per day. One "X° or below" tail, four brackets each 2°F wide (for example 52-53, 54-55, 56-57, 58-59), one "Y° or above" tail. All 44 settled events from 2026-10-14 to 2026-11-26 had exactly six markets and 2°F brackets. — [Kalshi API, settled KXHIGHNY markets, my pull](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHNY&status=settled)
- The ladder moves every day with the forecast (Nov 27: 56-or-below to 65-or-above; Nov 28: 51-or-below to 60-or-above; Nov 29: 52-or-below to 61-or-above). — [Kalshi API, open KXHIGHNY markets, my pull](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHNY&status=open)
- The realized high fell in a tail bin (outside the four brackets) in 9 of 44 events (20%), all in the low tail. This is close to the 17% Luo reports for Kalshi temperature ladders (abstract only, unverified, `docs/research/10_literature_review.md` section 1.1). — [Kalshi API, settled KXHIGHNY markets, my computation](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHNY&status=settled)
- Listing: every event opened at 10:00 AM Eastern the day before (14:00 UTC during daylight time, 15:00 UTC during standard time), 14-15 hours before the measured day begins. Nothing is listed further ahead in this series. — [same source, my computation on 264 settled markets](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHNY&status=settled)
- Close: the API `close_time` is 1:00 AM on the local clock after the day (05:00 UTC in the daylight-time period, 06:00 UTC in the standard-time period). The market's own text says "The Last Trading Time will be 11:59 PM local time on November 28, 2026"; the two do not agree. — [Kalshi API, market KXHIGHNY-26NOV28-B52.5, fields `close_time` and `early_close_condition`](https://api.elections.kalshi.com/trade-api/v2/markets/KXHIGHNY-26NOV28-B52.5)
- Settlement: text says "Expiration will occur on the sooner of the first 7:00 or 8:00 AM ET following the release of the data ..., or one week after". Observed: median 7.1 hours after midnight EST (about 7:06 AM), 90th percentile 7.3 hours, one event took 156 hours. Settlement timer 300 seconds. — [same market object](https://api.elections.kalshi.com/trade-api/v2/markets/KXHIGHNY-26NOV28-B52.5); [settled markets, my computation](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHNY&status=settled)
- Data-error clause on every market: "If it is determined in the sole discretion of the Exchange that there is a material error in the initial non-preliminary publication, Expiration may be held ... If no data is available at the end of this period, all markets will resolve to the last fair price determined by Kalshi." — [Kalshi API, series KXHIGHNY, `product_metadata`](https://api.elections.kalshi.com/trade-api/v2/series/KXHIGHNY)
- Binding terms (GLOBALTEMPERATURE): Source Agencies "in hierarchical order, The Weather Company (TWC), National Weather Service"; "Only the first official non-preliminary report ... will be used for resolution"; "Position Accountability Level ... $25,000 per strike, per Member"; latest expiration three months after the day. — [Kalshi contract terms GLOBALTEMPERATURE, pp. 1-2, downloaded 2026-11-28](https://assets.kalshi.com/contract_terms/GLOBALTEMPERATURE.pdf)

**Daily rain (series KXRAIN, New York market)**
- Rule text: "If the total precipitation at CLINYC in New York City in Nov 28, 2026 is strictly greater than 0 inches, then the market resolves to Yes." And: "'Trace' amounts (T) and missing daily precipitation values are counted as 0 inches." So the trigger is 0.01 inch or more at Central Park on that day. — [Kalshi API, market KXRAIN-26NOV28-NYC, read 2026-11-28 05:52 UTC](https://api.elections.kalshi.com/trade-api/v2/markets/KXRAIN-26NOV28-NYC)
- Source: "the official and final value used to determine this market as reported by the Weather Company", data at weather.com/kalshi. — [same market object](https://api.elections.kalshi.com/trade-api/v2/markets/KXRAIN-26NOV28-NYC)
- Structure: one binary market per city per day; no amount brackets and no time-of-day condition. New York is one of 37 cities in the Nov 28 event. — [Kalshi API, open KXRAIN markets, my pull](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXRAIN&status=open)
- Listing: every New York market opened at about 5:10 AM Eastern the day before (09:10 UTC in daylight time, 10:10 UTC in standard time), about 19 hours before the day begins. — [Kalshi API, settled KXRAIN markets, my computation on 44 New York markets](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXRAIN&status=settled)
- Close: 05:00 UTC in all 44 markets, which is midnight Eastern Standard Time whether or not daylight time is in force. The flag `can_close_early` is true ("This market will close and expire early if the event occurs"), but none of the 44 closed early, including the 8 rain days. — [same source, my computation](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXRAIN&status=settled)
- Settlement: median 7.5 hours after midnight EST (about 7:30 AM), 90th percentile 7.7 hours, maximum 12.7 hours. Settlement timer 1,800 seconds. — [same source, my computation](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXRAIN&status=settled)
- Binding terms (RAINGLOBALPERIOD): total precipitation is "the sum of all liquid-equivalent rainfall and melted frozen precipitation (including snow, sleet, and hail)", so winter snow counts as "rain"; "'Trace' amounts (T) are counted as 0.00"; "Only initial non-preliminary reported values shall be used"; "$25,000 per strike, per Member"; latest expiration one week after the period. — [Kalshi contract terms RAINGLOBALPERIOD, pp. 1-2, downloaded 2026-11-28](https://assets.kalshi.com/contract_terms/RAINGLOBALPERIOD.pdf)
- The trace rule dates from 2026-07-15; before that a trace counted as rain in the New York daily contract. — `docs/research/10_literature_review.md` (Numbers table, Iturbide rows)

**The measured day**
- Kalshi: "The NWS Climate Reports (used for daily temperature markets) use local standard time"; "During Daylight Saving Time, the high temperature will be recorded between 1:00 AM and 12:59 AM local time the following day". The article is dated 2026-07-22 and still names the NWS report as the settlement source; the live rules name The Weather Company. — [Kalshi Help, "Weather markets"](https://help.kalshi.com/en/articles/13823837-weather-markets)
- A newer Kalshi weather contract states the same convention in its own rules: "Days run midnight-midnight in CST (UTC-06:00), fixed standard time". — [Kalshi API, market KXSNOWDAYS-01DEC26-01APR27-STL, my pull](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXSNOWDAYS&status=open)
- The Weather Company's values match the NWS daily values in the project's own check of monthly rain settlement. — `docs/research/05_kalshi_weather_markets.md` section 4 (citing R6 sections 4.5 and 5.1)
- Station: Central Park, "NY CITY CENTRAL PARK", at 40.77898 N, 73.96925 W. — [ACIS station metadata](https://data.rcc-acis.org/StnData); [NWS station KNYC](https://api.weather.gov/stations/KNYC)

**Other New York rain and temperature listings (for context)**
| Series | What it pays on | Listed how far ahead | Seen on 2026-11-28 |
|---|---|---|---|
| KXRAINWKND (New York market) | any measurable rain at Central Park on Saturday or Sunday | opened Monday 2026-11-23, 5 days ahead | 0.05 bid / 0.11 ask at 19:07 UTC |
| KXRAINDNYC ("Daily Rain - NYC") | same rule as daily rain, for hand-picked dates | Dec 31, 2026 market opened 2026-10-29, 63 days ahead | 0.28 / 0.48, 50 contracts each side, volume 0 |
| KXRAINSNYC ("Rainstorm in NYC") | multi-day total above 2.50 or 3.00 inches, Nov 25-29 | opened 2026-11-24 | volume about 10,000 contracts per strike |
| KXPRECIPDAYSWEEKDAYS (New York) | count of weekdays Dec 1, 2026 to Jun 1, 2027 with more than 0.01 inch between 9 AM and 5 PM; pays linearly from $0 at 17 days to $1 at 29 days | opened 2026-11-26, about six months | no bids; 1 contract offered at 0.99 |
| KXPRECIPNIGHTSWEEKENDS (New York) | count of Fridays, Saturdays and Sundays Dec 1, 2026 to Jun 1, 2027 with more than 0.01 inch between 5 PM and 10 PM; $0 at 7 nights to $1 at 16 | opened 2026-11-26 | empty book, volume 0 (read 19:07 UTC) |
| KXLOWTNYC | daily low, same six-bin design | day before | Nov 29 middle bins quoted 13-20 cents wide at 19:07 UTC (volume 11-148 contracts per bin) |
| KXTEMPNYCHS | temperature at a stated hour ("above 44.99° at 1am EST"), Synoptic Data / Kalshi index, 10 strikes | one hour | 1,384 contracts in 24 h |

Sources for the table: [Kalshi API, markets by series, my pulls at 05:33-05:42 and 19:07 UTC](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXPRECIPNIGHTSWEEKENDS); rule text for the two day-count contracts is in [Kalshi's PRECIPDAYSSCALAR certification, 2026-11-12, pp. 11-17](https://assets.kalshi.com/regulatory/product-certifications/PRECIPDAYSSCALAR.pdf).

### Inferences
- Because the two daily contracts are listed only the day before, they insure the gap between the forecast and the outcome, not the weather itself. When rain is 80% likely tomorrow, cover costs about 80 cents per dollar.
- A cold-day or hot-day hedge has to be assembled from that day's bins. The owner cannot choose "below 55°F": the only thresholds on offer are the edges of a ladder that Kalshi re-centres each day.
- In summer a bar open past midnight has rain between midnight and 1:00 AM counted on the previous day's contract.
- The two weekend-evening and weekday-hours count contracts are Kalshi's first products that match business hours. They were two days old and untraded when sampled.

### Gaps
- I could not open weather.com/kalshi beyond its landing page, so I did not read The Weather Company's own description of its reporting day or when a value becomes "Final".
- The NWS directive that defines the standard-time climate day was not read; the statement rests on Kalshi's help article and the snow-day contract's rule text.
- I did not find why the API close time (1:00 AM) differs from the stated last trading time (11:59 PM) for the temperature market.

## NYC 2. How deep and how costly are the New York daily temperature and rain markets, and how much cover could a business buy?

### Takeaway
Spreads are tight (about 1-2 cents) and daily volume is real (median about 168,000 contracts a day across the six temperature bins, about 10,700 for rain), but the size on offer near the quoted price is small: roughly $500-$1,000 of payout per contract before the price moves 5-7 cents. For tomorrow's rain at 2 PM on a Saturday, $1,000 of payout cost 16.5 cents per dollar against a 9-cent quote.

### Cited Findings

**Typical volume and quotes, 2026-10-14 to 2026-11-26**
- Daily high temperature: median 168,397 contracts per day across the six bins (10th-90th percentile 117,576-282,997), median 26,176 per bin, 44 days. — [Kalshi API, settled KXHIGHNY markets, my computation](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHNY&status=settled)
- Daily rain, New York: median 10,678 contracts per day (10th-90th percentile 2,752-76,419; range 636-131,565), 44 days. Median 18,475 on the 8 rain days and 7,317 on the 36 dry days. Rain occurred on 18% of days. — [Kalshi API, settled KXRAIN markets, my computation](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXRAIN&status=settled)
- Temperature spreads from hourly candles on 30 days (Oct 14-31 and Nov 15-26), bins priced between 10 and 90 cents: median 1 cent at noon and 6 PM the day before and at 9 AM and noon on the day; 90th percentile 2-4 cents. — [Kalshi API, candlesticks for KXHIGHNY markets, my computation](https://api.elections.kalshi.com/trade-api/v2/series/KXHIGHNY/markets/KXHIGHNY-26NOV28-B52.5/candlesticks)
- Open interest builds late. Median open contracts across the six temperature bins: 1,356 at noon the day before, 5,008 at 6 PM the day before, 24,229 at 9 AM on the day, 41,660 at noon on the day. — [same source, my computation](https://api.elections.kalshi.com/trade-api/v2/series/KXHIGHNY/markets/KXHIGHNY-26NOV28-B52.5/candlesticks)
- Rain spreads from hourly candles, 44 New York days: median 1 cent at every sampled time. A two-sided quote existed on 45% of days at noon the day before and 25% at 9 AM on the day; on the other days the market was pinned at 0-1 cent. Median open contracts: 474 at noon the day before, 784 at 6 PM the day before, 2,917 at 9 AM on the day, 4,220 at noon on the day. — [Kalshi API, candlesticks for KXRAIN New York markets, my computation](https://api.elections.kalshi.com/trade-api/v2/series/KXRAIN/markets/KXRAIN-26NOV26-NYC/candlesticks)
- Average rain quote at noon the day before was 0.192 (ask) against an 18% rain rate, so no sign of a large markup in 44 days. — [same source, my computation](https://api.elections.kalshi.com/trade-api/v2/series/KXRAIN/markets/KXRAIN-26NOV26-NYC/candlesticks)
- Trade sizes are retail. Temperature, Oct 30 and Oct 31 events: 7,746 and 11,369 trades, median 4 contracts, 90th percentile 33-34, 99th percentile 125-239, only 4-6 trades of 1,000 or more per day. Rain, Nov 25: 101 trades, median 68 contracts, 90th percentile 467, largest 975. — [Kalshi API, trades, my pull](https://api.elections.kalshi.com/trade-api/v2/markets/trades?ticker=KXRAIN-26NOV25-NYC)

**Order books, snapshot C, 2026-11-28 19:07-19:08 UTC (2:07 PM EST)**
Average price per contract when buying YES as a taker, including the 7% fee. Source for all rows: [Kalshi API order books, e.g. KXRAIN-26NOV29-NYC](https://api.elections.kalshi.com/trade-api/v2/markets/KXRAIN-26NOV29-NYC/orderbook), my computation.

| Market (YES side) | Bid / ask | Contracts within 5 cents of the ask | 100 | 500 | 1,000 | 2,500 | 5,000 |
|---|---|---|---|---|---|---|---|
| Rain, Sun Nov 29 (listed 9 h earlier; volume 5,364) | 0.07 / 0.09 | 410 (6 at the ask) | 0.123 | 0.142 | 0.165 | 0.384 | 0.681 |
| High Nov 29, 55-56° (listed 4 h earlier) | 0.43 / 0.44 | 585 | 0.460 | 0.487 | 0.504 | 0.603 | 0.756 |
| High Nov 29, 57-58° | 0.47 / 0.49 | 606 | 0.512 | 0.538 | 0.554 | 0.656 | 0.793 |
| High Nov 29, 53-54° | 0.08 / 0.09 | 460 | 0.099 | 0.135 | 0.151 | 0.307 | 0.560 |
| High Nov 28 (today), 51° or below (volume 29,977) | 0.33 / 0.35 | 315 | 0.390 | 0.416 | 0.507 | 0.665 | 0.813 |
| High Nov 28 (today), 52-53° (volume 21,805) | 0.62 / 0.64 | 151 | 0.673 | 0.724 | 0.743 | 0.836 | 0.908 |
| Weekend rain Nov 28-29 (volume 4,936) | 0.05 / 0.11 | 166 | 0.125 | 0.335 | 0.618 | 0.819 | 0.903 |

- The rain book was lopsided: 1,296 contracts were bid at 7 cents to buy YES, but only 6 were offered at 9 cents. A hedger who wants rain cover is on the crowded side. — [Kalshi API order book KXRAIN-26NOV29-NYC, 19:07 UTC](https://api.elections.kalshi.com/trade-api/v2/markets/KXRAIN-26NOV29-NYC/orderbook)

**Order books, snapshot B, 2026-11-28 05:54 UTC (00:54 EST)**
- High Nov 28, 52-53°: 0.20 / 0.23; average price 0.243 for 100, 0.271 for 500, 0.303 for 1,000, 0.427 for 2,500. 51° or below: 0.74 / 0.79; 0.808, 0.830, 0.850, 0.892. — [Kalshi API order book KXHIGHNY-26NOV28-B52.5](https://api.elections.kalshi.com/trade-api/v2/markets/KXHIGHNY-26NOV28-B52.5/orderbook)
- Rain Nov 28 was uncontested (no bid, 0.01 ask), so the night snapshot says nothing about a contested New York rain book. Contested rain books in other cities at 05:37 UTC held 384-868 contracts within 5 cents of the ask (Chicago 815, Boston 868, Milwaukee 697, Denver 384, Pittsburgh 512, New Orleans 737). — [Kalshi API order books, e.g. KXRAIN-26NOV28-CHI](https://api.elections.kalshi.com/trade-api/v2/markets/KXRAIN-26NOV28-CHI/orderbook)

**Fees**
- All 547 Climate and Weather series report `fee_type = quadratic`, `fee_multiplier = 1` (taker fee 0.07 x price x (1 - price), no maker fee). — [Kalshi API series catalog, my pull 05:32 UTC](https://api.elections.kalshi.com/trade-api/v2/series?category=Climate%20and%20Weather); formula source `docs/research/05_kalshi_weather_markets.md` section 3
- Computed from that formula: 0.57 cents per contract at 9 cents (6.4% of premium); 1.72 cents at 44 cents (3.9%).
- Kalshi's help article confirms maker fees exist only "in some cases" and gives no formula. — [Kalshi Help, "Fees", 2026-04-19](https://help.kalshi.com/en/articles/13823805-fees)

**Earlier study of the same contract**
- Iturbide measured a median spread of $0.10 and median open interest of 2 contracts at noon the day before for the New York daily rain contract over 2021-2026, and median daily volume of 3,227. For Miami and Chicago in summer 2026 the median spread was 3-3.5 cents and median volume 23,018 and 14,874. — [Iturbide replication files, `results/price.csv` and `results/liquidity.csv`, read 2026-11-28](https://github.com/pauliturbide21-blip/kalshi-rain-basis-risk)

### Inferences
- A sensible single-day ticket is about $500-$1,000 of payout per contract. Above that the buyer pays 5-30 cents over the quote. $5,000 of rain payout for Nov 29 would have cost $3,405 against a fair value near $400.
- Liquidity arrives on the day itself, after the forecast has firmed. A business that needs to decide the day before finds a few hundred to a few thousand open contracts.
- A restaurant wanting $2,000-$5,000 of cover for one evening would be 20-50% of a typical day's whole New York rain volume.
- Posting a resting bid avoids the fee and the spread, but in the sampled book 1,296 contracts were already queued at the best bid.
- The market is far more active than in Iturbide's sample, so his liquidity numbers for New York are out of date; his fit numbers are not.

### Gaps
- One daytime snapshot on a dry late-November Saturday. I have no book for a contested New York rain day or for the outdoor-dining season (May-September).
- History covers 44 autumn days only.
- I did not test Kalshi's request-for-quote route. Block trades need 25,000 contracts and both sides to be eligible contract participants, so they are out of reach for a small business. — [Kalshi Help, "Block trades", 2026-05-20](https://help.kalshi.com/en/articles/15165864-block-trades)
- The current fee schedule PDF on kalshi.com returned HTTP 429, as it did for the project in October.

## NYC 3. How well does Central Park stand in for Manhattan, Brooklyn and Queens dining districts?

### Takeaway
Distance is not the main problem in New York: the dining districts are 2-8 miles from the gauge, and at that range rain days agree about 90% of the time and daily highs within 2°F on about 84% of days. The main mismatch is the clock: only 69% of Central Park rain days have any rain between 11 AM and 11 PM and only about half have rain at dinner time. For temperature, the 2°F brackets are too narrow to transfer to another site (same bracket on 25-41% of days), but a threshold such as "below 50°F" transfers well.

### Cited Findings

**Distances from the Central Park station** (great-circle, station coordinates from NWS, district coordinates from OpenStreetMap)
- Times Square 2.1 miles; Astoria 2.1; East Village 3.9; Williamsburg 4.8; Financial District 5.7; Downtown Brooklyn 6.4; Flushing 7.9. — [NWS station KNYC](https://api.weather.gov/stations/KNYC); [OpenStreetMap Nominatim](https://nominatim.openstreetmap.org/); my computation 2026-11-28

**Daily rain: Central Park against nearby official stations, 2006-2025** (rain day = 0.01 inch or more; 7,305 days). Source for all rows: [ACIS StnData](https://data.rcc-acis.org/StnData), my computation.

| Other station | Miles | Season | Other wet when Central Park wet | Central Park dry when other wet | Occurrence correlation | Amount correlation |
|---|---|---|---|---|---|---|
| LaGuardia (Queens) | 4.7 | all year | 92% | 5% | 0.90 | 0.96 |
| LaGuardia | 4.7 | Jun-Aug | 90% | 7% | 0.87 | 0.92 |
| LaGuardia | 4.7 | Dec-Feb | 95% | 3% | 0.93 | 0.98 |
| Teterboro, NJ | 7.2 | all year | 91% | 9% | 0.86 | 0.91 |
| Newark | 12.4 | all year | 90% | 8% | 0.86 | 0.91 |
| JFK (south Queens) | 14.5 | all year | 88% | 9% | 0.84 | 0.85 |
| JFK | 14.5 | Jun-Aug | 84% | 12% | 0.78 | 0.75 |
| JFK | 14.5 | Dec-Feb | 92% | 5% | 0.89 | 0.94 |

**Daily rain against business hours: Central Park hourly data, 2016-2025** (3,651 days; a day is "wet" if hourly totals sum to 0.01 inch or more). Source: [Iowa Environmental Mesonet hourly precipitation service](https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py?help), my computation.

| Business window | Share of wet days with any rain in the window | Share of payouts with no rain in the window | Same, counting only 1 mm (0.04 in) or more in the window | Correlation of payout with rain in window (any / 1 mm) |
|---|---|---|---|---|
| 11 AM-11 PM (lunch and dinner) | 69% | 31% | 48% | 0.77 / 0.64 |
| 10 AM-8 PM (shop hours) | 61% | 39% | 55% | 0.71 / 0.59 |
| 5 PM-11 PM (dinner) | 49% | 51% | 65% | 0.62 / 0.50 |
| 6 PM-1 AM (bar evening) | 47% | 53% | 64% | 0.58 / 0.51 |
| 9 AM-5 PM | 51% | 49% | 62% | 0.63 / 0.53 |

- May-September only: 11 AM-11 PM 71% of wet days have rain in the window; 6 PM-1 AM 50% (39% at the 1 mm level). — [same source, my computation](https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py?help)
- A second researcher's independent count gives the same picture for New York: 67% of wet days have rain between 11 AM and 10 PM and 47% between 5 PM and 10 PM. — `research_notes/Outdoor business weather cover/computations/hourly_rain.json`
- Iturbide, same contract, May-September 2021-2026, loss defined as 1 mm or more from 6 PM to 1 AM: 69% of payouts fell on evenings with no loss under the old trace rule and 60% under the current rule; payout-loss correlation 0.44 and 0.55; no lost evening went unpaid. My 61% and 0.52 for the same window and season agree with his current-rule figures. — [Iturbide replication files, `results/trigger.csv` and `results/trigger_trace_rule.csv`](https://github.com/pauliturbide21-blip/kalshi-rain-basis-risk)

**Daily high temperature: Central Park against nearby stations, 2006-2025.** Source: [ACIS StnData](https://data.rcc-acis.org/StnData), my computation. "Same bracket" uses fixed even-odd 2°F bins such as 52-53.

| Other station | Miles | Season | Mean difference (other minus Central Park) | Mean absolute difference | Within 1°F | Within 2°F | 5°F or more apart | Same 2°F bracket |
|---|---|---|---|---|---|---|---|---|
| LaGuardia | 4.7 | all year | +0.6°F | 1.4°F | 60% | 84% | 2% | 41% |
| LaGuardia | 4.7 | Jun-Aug | +1.3°F | 1.8°F | 48% | 73% | 4% | 33% |
| LaGuardia | 4.7 | Dec-Feb | +0.6°F | 1.2°F | 70% | 93% | 1% | 48% |
| JFK | 14.5 | all year | -0.5°F | 2.3°F | 44% | 66% | 13% | 29% |
| JFK | 14.5 | Jun-Aug | -0.7°F | 2.4°F | 36% | 60% | 11% | 24% |
| Newark | 12.4 | all year | +1.6°F | 2.1°F | 41% | 66% | 7% | 28% |
| Downtown Manhattan heliport (KJRB), 2021-11-13 to 2026-11-26, 1,437 days | 5.8 | all year | +1.6°F | 2.4°F | 38% | 58% | 14% | 25% |

- Correlation of daily highs with LaGuardia is 0.995 over the year and 0.96 in summer; day-to-day changes correlate 0.97. — [ACIS StnData, my computation](https://data.rcc-acis.org/StnData)
- Threshold events transfer better than brackets. With LaGuardia: "high below 50°F" in April-May and October-November agrees with correlation 0.89 (LaGuardia also below 50 on 85% of Central Park's such days); "high of 32°F or lower" in winter 0.89; "high of 70°F or more" in spring 0.89. With JFK: 0.86, 0.87 and 0.73. — [same source](https://data.rcc-acis.org/StnData)
- Heat is the exception. Central Park reached 90°F on 15.9% of summer days and LaGuardia on 23.2%; when LaGuardia hit 90, Central Park did so only 65% of the time (correlation 0.74; with JFK 0.56). — [same source](https://data.rcc-acis.org/StnData)

**Station coverage**
- ACIS lists no long-record official station in Brooklyn or Midtown. Brooklyn has two volunteer rain gauges (2013-2024 and 2022-present); the World Trade Center record ended 2024-06-17; the downtown heliport reports temperature only, from 2021. — [ACIS StnMeta, bounding box over the five boroughs, my pull](https://data.rcc-acis.org/StnMeta)

### Inferences
- For a New York restaurant the spatial part of basis risk is small next to the farm case (30-55 miles). The time-of-day part is large and cannot be traded away with the daily contract: a third to two thirds of payouts land on days when the business hours were dry.
- The daily maximum usually occurs in the afternoon, inside trading hours, so the temperature contract has no comparable clock problem. Its problem is the bracket design and the one-day listing.
- A temperature hedge should be built as a threshold (the tail plus the brackets below a level), not a single bracket. A business a few miles away matches Central Park's bracket less than half the time.
- Central Park runs cooler than the built-up sites around it in summer by 1-2.5°F, so a heat trigger set on Central Park under-pays a business in a hotter neighbourhood.
- The daily rain contract counts melted snow, so in winter a "rain" payout can be a snow day.

### Gaps
- No Brooklyn or Midtown station with a long, same-clock record, so Brooklyn rain is inferred from LaGuardia and JFK. New York State Mesonet borough stations were not obtained.
- The heliport is an automated airport-type station of unknown siting quality with about 22% of days missing.
- The hourly data use clock time with daylight saving, and the service does not state whether an hour stamp marks the start or the end of the hour; this can shift window edges by up to an hour.
- I found no published study of neighbourhood-scale rainfall or temperature differences inside New York City (search budget exhausted).
- I did not model sales. Whether a 2°F or a 0.01-inch difference matters to revenue is in `research_notes/Outdoor business weather cover/weather_sales_sensitivity.md`.

## NYC 4. New York access and law: section 3416, the state's position on event contracts, and whether New Yorkers can trade

### Takeaway
New York now treats parametric weather cover as a kind of insurance (definition in Insurance Law 1113(a)(34), disclosures in 3416), and its 2000 regulator opinion says a weather derivative is not insurance only because it pays whether or not the buyer loses. So a platform that promises a New York restaurant a payment tied to its rainy day looks like insurance, while the bare Kalshi contract does not. New York's fight with prediction markets is about sports contracts; I found nothing saying weather contracts are closed to New Yorkers, but I could not confirm availability from a primary source.

### Cited Findings

**Insurance Law**
- Section 1113(a)(34) (the second paragraph numbered 34): "Parametric insurance" means "insurance against the occurrence of a weather-related event, such as windstorm, flood, snow, wildfire, tornado, cyclone, or earthquake, where the indemnification is based on the proximity and magnitude of the event as measured and reported by a state or federal government agency." (The fetch tool returned the sentence in four segments; I joined them.) — [NY Senate, Insurance Law 1113, read 2026-11-28](https://www.nysenate.gov/legislation/laws/ISC/1113)
- Section 3416, "Parametric insurance": the insurer must disclose in the application and "a prominent writing upon policy issuance and renewal" that "the policy is not a substitute for property insurance or flood insurance, as relevant, which generally provide more comprehensive coverage in the event of a loss" and that "a mortgagee or loss payee may not accept a parametric insurance policy." An excess line broker placing the policy gives the disclosures for the insurer. Page version dated 2025-01-17. — [NY Senate, Insurance Law 3416, read 2026-11-28](https://www.nysenate.gov/legislation/laws/ISC/3416)
- Neither section, as read, requires proof of loss or mentions insurable interest. — [NY Senate 1113](https://www.nysenate.gov/legislation/laws/ISC/1113); [NY Senate 3416](https://www.nysenate.gov/legislation/laws/ISC/3416)
- Enactment (Assembly Bill A10344, signed 2024-12-13, effective 2025-01-12) and law-firm commentary are in the companion notes. — `research_notes/Outdoor business weather cover/existing_products_and_pricing.md` section 8
- Section 1101(a)(1): an "insurance contract" is an agreement where the insurer "is obligated to confer benefit of pecuniary value upon another party ... dependent upon the happening of a fortuitous event in which the insured or beneficiary has, or is expected to have at the time of such happening, a material interest which will be adversely affected by the happening of such event." — [NY Senate, Insurance Law 1101, read 2026-11-28](https://www.nysenate.gov/legislation/laws/ISC/1101)
- Section 1101(b)(1): "doing an insurance business in this state" includes "making, or proposing to make, as insurer, any insurance contract", "collecting any premium, membership fee, assessment or other consideration for any policy or contract of insurance", and "doing or proposing to do any business in substance equivalent to any of the foregoing in a manner designed to evade the provisions of this chapter." — [same source](https://www.nysenate.gov/legislation/laws/ISC/1101)
- New York Insurance Department, Office of General Counsel opinion 00-02-05, 2000-02-15 (informal): "Weather derivatives do not constitute insurance under New York Insurance Law", because "the issuer is obligated to pay the purchaser whether or not that purchaser suffers a loss" and neither the amount nor the trigger "bears a relationship to the purchaser's loss". It adds that "unique circumstances" could make such a transaction an insurance contract. — [NY DFS, OGC opinion 00-02-05](https://www.dfs.ny.gov/insurance/ogco2000/rg000205.htm)

**New York and event contracts**
- Kalshi received a New York cease-and-desist letter in October 2025 (the sources point to the State Gaming Commission as sender without saying so outright). Kalshi sued the commission on 2025-10-27, arguing states are "preempted by federal law from regulating its sports-related offerings". — [Bloomberg Law, 2025-10-27 (paywalled excerpt)](https://news.bloomberglaw.com/securities-law/kalshi-sues-new-york-over-sports-event-contract-gaming-crackdown); [Holland & Knight in Law360, 2026-05-12](https://www.hklaw.com/-/media/files/insights/publications/2026/05/law360_wherethepreemptionfightoverpredictionmarketsstands.pdf)
- "On April 24, the CFTC and DOJ filed a complaint in the U.S. District Court for the Southern District of New York against New York Gov. Kathy Hochul, Attorney General Letitia James and the New York State Gaming Commission, challenging both a cease-and-desist letter sent to Kalshi in October 2025 and civil enforcement actions filed by the state against Coinbase and Gemini." — [Holland & Knight in Law360, 2026-05-12, p. 6](https://www.hklaw.com/-/media/files/insights/publications/2026/05/law360_wherethepreemptionfightoverpredictionmarketsstands.pdf)
- Every source I read frames the New York dispute, and the wider state-versus-CFTC litigation, around sports event contracts. None mentions weather contracts. — [Pillsbury, 2026-09-24](https://www.pillsburylaw.com/en/news-and-insights/indian-gaming-prediction-markets-circuit-split.html); [Withers, 2026-09-24](https://www.withersworldwide.com/en-gb/insight/read/the-preemption-gap-in-prediction-market-high-court-petitions)
- New York is in the Second Circuit, which had not ruled in any source I read. The Third Circuit ruled for Kalshi (2026-04-06); the Ninth (2026-08-28) and Sixth (2026-09-25) ruled for the states; New Jersey's Supreme Court petition (No. 26-299) was pending with a response due 2026-12-07. — [Pillsbury, 2026-09-24](https://www.pillsburylaw.com/en/news-and-insights/indian-gaming-prediction-markets-circuit-split.html); `research_notes/Outdoor business weather cover/user_supplied_articles.md` (Key Question 4, Source 3)

**Can New York residents and businesses trade today**
- A New York City bar is reported to have used Kalshi "during the NBA Finals to help run a promotion", and Kalshi's own examples include New York's Utopia Bagels. — [CBS News, 2026-09-24](https://cbsnews.com/news/kalshi-small-business-hedge-financial-risk); [Fortune, 2026-08-07](https://fortune.com/2026/08/07/exclusive-kalshi-blanket-small-business-hedge-hypergamblification/)
- Kalshi's help pages list no restricted US states. Geographic restrictions are said to be in the Member Agreement. — [Kalshi Help, "Can I trade on Kalshi from outside the United States?", 2026-03-20](https://help.kalshi.com/en/articles/14026044-can-i-trade-on-kalshi-from-outside-the-united-states)
- A business applies for an "institutional account"; it "cannot maintain both a personal account and an entity account simultaneously". — [Kalshi Help, "Signing Up as an Entity", 2026-06-15](https://help.kalshi.com/en/articles/13823784-signing-up-as-an-entity)
- Robinhood's prediction-markets page listed rain contracts ("Where will it rain on Nov 27, 2026") on 2026-11-28, so the daily rain market is also reachable through a broker. The page names no exchange and no state limits. — [Robinhood prediction markets page, read 2026-11-28](https://robinhood.com/us/en/prediction-markets/)

### Inferences
- A New York business buying the Kalshi contract in its own account holds a derivative, not insurance: the payment does not depend on its loss. That is the 2000 opinion's reasoning applied to today's contract.
- A New York platform that takes a fee and itself promises "we pay you $X if it rains on your Saturday" is at risk of "doing an insurance business" under 1101(b)(1): the customer has a material interest and the platform is the obligor. Clause (E), on arrangements designed to evade the chapter, is the specific hazard of wrapping exchange contracts in insurance language.
- The parametric definition requires measurement "by a state or federal government agency". A licensed New York parametric policy could cite the NWS Central Park record, but not The Weather Company's feed that Kalshi now names.
- The listed examples in the definition are catastrophe-type events; "weather-related event, such as" is open-ended, so rain or cold days are not excluded by the words, but I found no filing or guidance on everyday rain cover.
- On the evidence read, New Yorkers could trade weather contracts in November 2026. That is an inference from the absence of any reported restriction and from reported New York business users, not a confirmed fact.

### Gaps
- Kalshi's Member Agreement (kalshi.com) returned HTTP 429, so the list of restricted jurisdictions was not read.
- I could not search for developments after May 2026 in the two New York federal cases, for New York legislation on prediction markets, or for any Department of Financial Services statement on event contracts.
- I did not find DFS guidance applying 3416 to small-business rain or temperature cover.

## 5. Which weather contracts does Kalshi list in November 2026 (all cities and families)?

### Takeaway
Kalshi's weather catalog grew from 458 to 547 series in a month and now covers daily rain in 37 cities and daily highs and lows in 24, all settled on airport or city climate stations through The Weather Company. In mid-to-late November 2026 it added season-long "count of days" contracts with sloped payouts, including rain during weekday business hours and weekend evenings; these are the first business-shaped weather contracts and had no trading when sampled.

### Cited Findings
- Catalog: 547 series in "Climate and Weather" (458 on 2026-10-29), 191 with open markets, 1,883 open markets, 1.75 million contracts traded in the prior 24 hours, 3.3 million open. — [Kalshi API series catalog and open markets, my pull 05:32-05:36 UTC](https://api.elections.kalshi.com/trade-api/v2/series?category=Climate%20and%20Weather); October count from `docs/research/05_kalshi_weather_markets.md`
- Most active series by 24-hour volume: daily rain (KXRAIN) 523,810; NYC daily low 155,953; NYC daily high 121,237; Los Angeles high 110,849; Philadelphia high 99,292; Miami high 66,948. — [same pull](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXRAIN&status=open)

| Family | Cities | Settlement source and station | Window | Strikes | Listed how far ahead |
|---|---|---|---|---|---|
| Daily high, daily low | 24 US cities each (New York, Chicago, Los Angeles, Miami, Philadelphia, Austin, Denver, Atlanta, Boston, Dallas, Washington, Newark, Houston, Las Vegas, Minneapolis, New Orleans, Oklahoma City, Phoenix, San Diego, San Antonio, Louisville, Seattle, San Francisco, Trenton) | The Weather Company; city climate station (Central Park for New York; Midway for Chicago; airports elsewhere) | standard-time calendar day | 2 tails + four 2°F brackets | 10 AM Eastern the day before |
| Daily rain (KXRAIN) | 37 cities on Nov 28 | The Weather Company; same stations except Chicago, which uses O'Hare | standard-time calendar day | one binary, more than 0 inches, trace = 0 | about 5:10 AM Eastern the day before |
| Weekend rain | 36 cities | same | Saturday and Sunday | one binary | Monday of that week |
| Holiday and event rain or snow | 51 places for rain on Christmas and New Year's Eve; 23 for snow; Thanksgiving, Election Day, July 4; Coachella | The Weather Company; airport stations | the named day(s) | one binary | 5 days to 5 months (Coachella April 2027 opened 2026-11-18) |
| Hourly temperature | New York, Chicago metro, Miami, coastal Los Angeles | Synoptic Data or a Kalshi index | one stated hour | ten 1°F thresholds | one hour |
| Monthly rain | 36-38 cities | The Weather Company or first complete NWS report | calendar month | whole inches | current and next month |
| Monthly snow | 12 cities with December 2026 ladders | The Weather Company | calendar month | 2-inch or 4-inch steps | opened 2026-10-02, two to three months |
| Snow-day count (KXSNOWDAYS) | 23 cities | The Weather Company, then NWS | Dec 1, 2026 to Apr 1, 2027, days with 0.1 inch or more | sloped payout, e.g. New York $0 at 2 days to $1 at 19 | opened 2026-11-21 |
| Rain-day counts (KXPRECIPDAYSWEEKDAYS, KXPRECIPNIGHTSWEEKENDS) | 33 cities each | The Weather Company hourly observations, then NWS | weekdays 9 AM-5 PM; Fri-Sun 5 PM-10 PM; Dec 1, 2026 to Jun 1, 2027 | sloped payout between two day counts | opened 2026-11-26 |
| Hurricanes, tornado counts, ski openings, global climate | varied | NOAA, NHC, resorts | varied | varied | weeks to years |

Sources for the table: [Kalshi API open markets by series, my pulls](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXSNOWDAYS&status=open); monthly rain details from `docs/research/05_kalshi_weather_markets.md` sections 2 and 4.

- New contract class, certified 2026-11-12 and amended 2026-11-25: "How many <weekdays/weeknights/weekend days/weekend nights/days> will the precipitation recorded in <area> <time range> be ... <value> inches <time period>? (Scalar)". The time range may be "a window of whole hours in local time", for a night "between 7:00 PM and 7:00 AM". "Contract iterations will generally correspond to each calendar week and calendar month for each <area>." Payout shapes allowed: linear, power and exponential, "Directional" or "Proximity". — [Kalshi PRECIPDAYSSCALAR certification, 2026-11-12, pp. 1, 11-13, 18](https://assets.kalshi.com/regulatory/product-certifications/PRECIPDAYSSCALAR.pdf); [amendment notice, 2026-11-25, p. 1](https://kalshi-public-docs.s3.amazonaws.com/regulatory/notices/PRECIPDAYSSCALAR%20Amendment%20(for%20posting).pdf)
- A matching temperature class was certified 2026-11-13: "How many days will the official daily <minimum/maximum/average> temperature in <area> be ... <value> degrees Fahrenheit <time period>? (Scalar)", limited to US stations with an NWS Daily Climate Report; referenced contract is New York (Central Park). — [Kalshi filing with the CFTC, 2026-11-13, pp. 1-6](https://www.cftc.gov/filings/ptc/ptc11132652359.pdf)
- A "Will <event> have a weather delay?" contract was certified 2026-07-06 for events "held substantially or entirely outdoors", including "sporting events, concerts, festivals, parades, air shows ... fairs, races". — [Kalshi filing with the CFTC, 2026-07-06, pp. 1, 8](https://www.cftc.gov/filings/ptc/ptc0706268901.pdf)
- Books on the new day-count contracts at 05:42-05:54 UTC and 19:07 UTC: rain-day counts had no bids and one contract offered at 0.99 in almost every city; the snow-day count for New York was quoted 0.372 / 0.373 with 1,600-2,600 contracts each side. — [Kalshi API, KXPRECIPDAYSWEEKDAYS and KXSNOWDAYS markets, my pull](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXPRECIPDAYSWEEKDAYS)
- Longer-dated single-day rain markets exist but barely trade: Thanksgiving rain opened 13.5 days ahead and traded 3,000-13,000 contracts per city; Christmas rain (opened 2026-11-26) showed quotes about 50 cents wide for 5-10 contracts and zero volume. — [Kalshi API, KXRAINTHANKSGIVING and KXRAINCHRISTMAS markets, my pull](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXRAINCHRISTMAS)

### Inferences
- Kalshi appears to be answering the "wrong hours" criticism itself: the new class permits evening and weekend windows and weekly or monthly terms. Liquidity, not contract design, is now the open question for those products.
- The payout shapes in Kalshi's "Payout Shape Methodology, Version 1.2" (linear, power, exponential) overlap the shapes the project studied in docs 23-24.
- The deep two-sided snow-day book sits oddly beside empty rain-day books listed five days later; it may reflect a liquidity reward. I did not check the incentive-program endpoint.

### Gaps
- I did not see any listed market from the temperature day-count class or the weather-delay contract.
- International daily temperature series are in the catalog; only two had open markets, and I did not examine them.
- I did not re-pull liquidity-reward programs.

## 6. Do other venues list comparable contracts, and can a small business use them?

### Takeaway
No other venue I could check lists daily city rain. Polymarket lists daily highs and lows for dozens of cities but settles New York on LaGuardia, not Central Park, and its main site is not a US-regulated venue; ForecastEx lists daily highs only; CME lists degree-day futures built for utilities. Robinhood shows Kalshi-style rain contracts to retail customers.

### Cited Findings
- Polymarket, 2026-11-28 05:45 UTC: 311 active weather events. Daily highest temperature for 51 cities (148 events), daily lowest for 30 cities (90 events), monthly precipitation for 5 cities (New York, London, Seattle, Hong Kong, Seoul), no daily rain. — [Polymarket gamma API](https://gamma-api.polymarket.com/events?tag_slug=weather&active=true&closed=false), my tally
- Polymarket's New York high settles on "the highest temperature reported at LaGuardia Airport (KLGA)" from routine METAR observations, in 11 brackets; the Nov 27 event traded $8,708 and the Nov 28 event $4,449 by the time of the pull. Its New York monthly rain settles on NOAA's Central Park figure. — [same source](https://gamma-api.polymarket.com/events?tag_slug=weather&active=true&closed=false)
- Polymarket US (a CFTC-regulated exchange) raised its taker coefficient to 0.06 from 2026-07-01. — `docs/research/05_kalshi_weather_markets.md` (Numbers table)
- ForecastEx (Interactive Brokers): daily high temperature markets launched in November 2025 with 10 US cities, more added 2026-02-12, settled on NWS stations; no rain contracts appeared. UNVERIFIED: this comes from search-result summaries; the pages themselves returned HTTP 403. — [IBKR Campus](https://www.interactivebrokers.com/campus/traders-insight/prediction-market/new-us-cities-added-to-daily-high-temperature-contract-list/)
- CME: rainfall, snowfall and frost futures were delisted on 2014-10-20 with zero open interest; heating and cooling degree-day futures remain, reported at $20 per index point (unverified). — `docs/research/05_kalshi_weather_markets.md` section 6
- Robinhood: a "Climate" category showed "Where will it rain on Nov 27, 2026" and "Snow in Philadelphia in Dec 2026"; contracts are offered by Robinhood Derivatives, LLC, "a registered futures commission merchant and swap firm". — [Robinhood prediction markets page, read 2026-11-28](https://robinhood.com/us/en/prediction-markets/)
- Kalshi's partner brokers include Webull, Robinhood Derivatives and Direct Access USA. — `docs/research/05_kalshi_weather_markets.md` section 1

### Inferences
- For a New York business, Kalshi is the only venue with a daily rain contract and the only one whose temperature contract uses Central Park.
- Polymarket's LaGuardia settlement would suit a Queens waterfront business slightly better than Central Park does, but the venue and volume rule it out as a hedge.
- CME degree-day futures are monthly or seasonal index contracts; they do not address a rained-out evening.

### Gaps
- CME's weather page timed out; current cities, contract sizes and minimums were not confirmed.
- ForecastEx's city list, stations and whether a business entity can trade there were not confirmed.
- Crypto.com, Polymarket US listings, and whether Robinhood accepts business accounts were not checked (search budget exhausted).

## 7. Fit outside New York, and what prior studies found

### Takeaway
New York, Boston, Washington and San Diego have the settlement station within 2-6 miles of their dining districts; Chicago, Dallas, Denver and Seattle are 12-19 miles away. Rain-day agreement at 9-15 miles is good in frontal climates (0.80-0.86) and poor in convective ones (Miami 0.51-0.64, Houston 0.54 in summer). The one study of a business hedge, Iturbide's, finds the price fair and the hours wrong.

### Cited Findings

**Station-to-district distances** (my computation from [NWS station coordinates](https://api.weather.gov/stations/KMDW) and [OpenStreetMap Nominatim](https://nominatim.openstreetmap.org/), 2026-11-28)
| City (settlement station) | Districts and miles |
|---|---|
| Boston (Logan) | North End 2.3, Back Bay 3.6 |
| San Diego (airport) | Gaslamp Quarter 2.0 |
| Las Vegas (Harry Reid) | the Strip 3.3 |
| Washington (Reagan National) | Georgetown 4.2, Dupont Circle 4.4 |
| Phoenix (Sky Harbor) | Downtown 4.6, Old Town Scottsdale 7.2 |
| Austin (Bergstrom) | South Congress 5.7, Sixth Street 6.9 |
| Philadelphia (airport) | Rittenhouse Square 6.0, Fishtown 8.6 |
| Miami (airport) | Coconut Grove 6.5, Wynwood 7.3, Brickell 7.9, South Beach 11.4 |
| Minneapolis (airport) | North Loop 7.5 |
| Los Angeles (LAX) | Venice 6.0, Santa Monica 8.1, West Hollywood 10.7, Downtown 11.5, Pasadena 20.2 |
| Chicago temperature (Midway) | West Loop 8.6, Wicker Park 9.7, River North 9.8, Lincoln Park 11.0 |
| Houston (Hobby) | Downtown 9.8, Montrose 9.9 |
| Atlanta (airport) | Midtown 10.1 |
| San Francisco (SFO) | Mission 10.4, North Beach 12.8 |
| New Orleans (airport) | French Quarter 11.3 |
| Seattle (Sea-Tac) | Pike Place 11.5, Capitol Hill 12.4 |
| Chicago rain (O'Hare) | Wicker Park 12.6, Lincoln Park 13.8, West Loop 14.6, River North 15.3 |
| Dallas (DFW) | Uptown 14.5, Deep Ellum 16.1 |
| Denver (DIA) | LoDo 19.4 |

**Rain-day agreement between the settlement station and a nearby official station, 2006-2025** ([ACIS StnData](https://data.rcc-acis.org/StnData), my computation; occurrence correlation, all year / June-August)
| Pair | Miles | All year | Jun-Aug | Amount correlation, all year / Jun-Aug |
|---|---|---|---|---|
| Miami airport - Opa-locka | 8.7 | 0.64 | 0.51 | 0.61 / 0.50 |
| Miami airport - Kendall-Tamiami | 12.5 | 0.61 | 0.52 | 0.60 / 0.55 |
| San Francisco airport - Downtown SF | 11.0 | 0.85 | 0.37 (rare summer drizzle) | 0.93 / 0.95 |
| LAX - Downtown Los Angeles | 12.2 | 0.85 | 0.62 | 0.94 / 0.99 |
| O'Hare - Midway | 15.2 | 0.80 | 0.75 | 0.78 / 0.65 |
| Boston Logan - Norwood | 14.4 | 0.81 | 0.73 | 0.86 / 0.79 |
| Reagan National - Dulles | 23.0 | 0.80 | 0.68 | 0.78 / 0.63 |
| Houston Hobby - Intercontinental | 23.9 | 0.69 | 0.54 | 0.71 / 0.70 |

- Kalshi settles Chicago daily rain on O'Hare (CLIORD) and Chicago daily temperature on Midway (CLIMDW). — [Kalshi API rule text, my pull](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHCHI&status=open)

**Whole-day trigger against business hours, 2016-2025** ([Iowa Environmental Mesonet hourly precipitation](https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py?help), my computation; share of wet days with any rain in the window)
| Station | 11 AM-11 PM, all year | 11 AM-11 PM, May-Sep | 6 PM-1 AM, all year | 6 PM-1 AM, May-Sep |
|---|---|---|---|---|
| New York Central Park | 69% | 71% | 47% | 50% |
| Chicago O'Hare | 66% | 63% | 48% | 43% |
| Miami airport | 75% | 78% | 45% | 45% |
| Houston Hobby | 71% | 82% | 36% | 35% |
| Boston Logan | 68% | 67% | 48% | 45% |
| Seattle-Tacoma | 72% | 57% | 56% | 41% |
| Los Angeles (LAX) | 59% | 31% | 45% | 14% |

**Iturbide (2026), "Basis Risk in Prediction Markets: Can a Rain Contract Hedge New York Rooftop Bars?"** (SSRN working paper; I read the public replication repository, not the PDF)
- Method: definitions pre-registered 2026-09-16; season May 1-Sep 30; loss evening = at least 1 mm of rain from 6 PM to 1 AM at the settlement station; price = last trade before noon the day before; fee 0.07 x p x (1 - p); ten reconstructed venue revenue profiles; 7-day block bootstrap. — [repository README and `preregistration.md`](https://github.com/pauliturbide21-blip/kalshi-rain-basis-risk); `docs/research/10_literature_review.md` section 1.2
- New York, 355 days (2021, 2022, 2025, 2026): contract paid on 45.1% of days, evening lost on 13.8%; 69% of payouts on evenings with no loss (95% interval 62-75%); correlation 0.44; cost per dollar of useful payout $2.75; Brier score 0.143 against 0.146 for the NWS forecast; best achievable variance reduction 0.195 under the old rule and 0.302 under the no-trace rule. — [`results/trigger.csv`, `results/price.csv`, `results/optimal_program_bound.csv`](https://github.com/pauliturbide21-blip/kalshi-rain-basis-risk)
- Miami, 57 days in 2026: 82% of payouts on evenings with no loss; correlation 0.29; cost per useful dollar $5.05. Chicago, 57 days: 71%; 0.48; $4.90. — [`results/trigger.csv`, `results/price.csv`](https://github.com/pauliturbide21-blip/kalshi-rain-basis-risk)
- Summary in the author's words: "As a result, 69% of payouts fall on evenings that were not lost, and the contract barely protects cash flow. A contract with the same market and fees, but paying on the evening window, does." — [repository README](https://github.com/pauliturbide21-blip/kalshi-rain-basis-risk)
- Luo (2026), Kalshi daily temperature: mean residual basis risk 0.386 across 30 station pairs, rising with distance; building a degree-day payoff from the bins costs about 1% of exposure variance. Abstract only, unverified. — `docs/research/10_literature_review.md` section 1.1

**Meteorology literature**
- A dense network of 150 gauges over about 300 km2 in Austria: at short timescales a one-gauge network "exhibits large overestimation errors for both total and peak rainfall"; low-density gauges "are likely to miss the core of storm"; the warm season shows higher spatial variability because of convective events; at the daily scale "more than one gauge per 300 km2 would be sufficient" for an area-average error under 20%. — [O and Foelsche, Hydrology and Earth System Sciences 23, 2863-2875, 2019](https://hess.copernicus.org/articles/23/2863/2019/)
- UNVERIFIED (search-result summary only; I did not open the source pages): daily rainfall correlation lengths of about 94 km in mostly stratiform Belgium against about 33 km daily and 10 km hourly in convective Singapore; 30-minute correlation lengths of 8-13 km in summer and 51-85 km in winter in Delaware; an urban-hydrology review giving correlation distances from under 10 km for 10-minute events to several hundred km for daily data. Candidate sources: [MSWEP V3 preprint](https://arxiv.org/pdf/2602.01436); [NSF repository item](https://par.nsf.gov/servlets/purl/10479707); [TU Delft repository item](https://repository.tudelft.nl/file/File_da821c32-215a-4b85-99a6-88f02e6dccce)

### Inferences
- City targets do remove most of the distance problem that sank the farm case, but only in cities where the station is close and rain is frontal: New York, Boston, Washington, Philadelphia.
- In Miami and Houston a gauge 9-12 miles away disagrees on one summer rain day in four or five, and the afternoon storm pattern also puts most rain before dinner.
- Lunch-and-dinner businesses fit the daily trigger much better than evening-only ones (about 70% against 45-50% of payouts useful).
- Winter comparisons at small airports under-count snow water (Chicago Executive shows 23% wet days in winter against O'Hare's 36%), so winter station-pair figures for snowy cities understate true agreement.

### Gaps
- I could not open the Iturbide or Luo PDFs on SSRN, and found no other study of a business hedging with these contracts.
- The literature summary is thin; I could not search further for urban gauge-network studies or papers on sub-daily rain in US cities.
- Station-pair agreement uses a second airport as a stand-in for the business; no gauge sits in the dining districts themselves.

## 8. Did Kalshi name restaurants, venues or outdoor businesses as hedgers in its CFTC certifications?

### Takeaway
No. In every public weather certification I opened, the hedging analysis is withheld as confidential; the public text only says contracts are sized so members can "match the size of the contracts purchased to their economic risks". Kalshi names hedgers in marketing instead (ice cream shops, logistics firms), not restaurants.

### Cited Findings
- The same sentence appears in each filing, with only capitalization differences: "Further information about the Contract, including an analysis of its risk mitigation and price basing utility, as well as additional considerations related to the Contract, is included in Confidential Appendices B, C, and D." Locations: daily and period rain (RAINGLOBALPERIOD), original 2026-06-04, package p. 14, and amendment 2026-09-02, package p. 3; temperature (GLOBALTEMPERATURE), 2025-12-08, p. 3; monthly rain (RAINM), 2026-02-04, p. 2; New York daily rain (RAINNYC), 2021-09-02, p. 2; snow (SNOWOVERTIME), 2026-09-02, p. 2; snow-day count (SNOWDAYSSCALAR), 2026-11-12, p. 3; hourly temperature (LOCALTEMPERATURE), 2026-03-05, p. 3. — [RAINGLOBALPERIOD](https://assets.kalshi.com/regulatory/product-certifications/RAINGLOBALPERIOD.pdf); [GLOBALTEMPERATURE](https://assets.kalshi.com/regulatory/product-certifications/GLOBALTEMPERATURE.pdf); [RAINM](https://assets.kalshi.com/regulatory/product-certifications/RAINM.pdf); [RAINNYC](https://assets.kalshi.com/regulatory/product-certifications/RAINNYC.pdf); [SNOWOVERTIME](https://assets.kalshi.com/regulatory/product-certifications/SNOWOVERTIME.pdf); [SNOWDAYSSCALAR](https://assets.kalshi.com/regulatory/product-certifications/SNOWDAYSSCALAR.pdf); [LOCALTEMPERATURE](https://assets.kalshi.com/regulatory/product-certifications/LOCALTEMPERATURE.pdf)
- The two November 2026 class certifications say the same with Appendices D, E and F (rain-day counts p. 4; temperature-day counts p. 4). — [PRECIPDAYSSCALAR](https://assets.kalshi.com/regulatory/product-certifications/PRECIPDAYSSCALAR.pdf); [CFTC copy of the temperature filing](https://www.cftc.gov/filings/ptc/ptc11132652359.pdf)
- Public sizing language (rain package pp. 3 and 14; temperature p. 3): "the Contract is sized with a one-dollar notional value and has a minimum price fluctuation of $0.01 to enable Members to match the size of the contracts purchased to their economic risks." — [RAINGLOBALPERIOD](https://assets.kalshi.com/regulatory/product-certifications/RAINGLOBALPERIOD.pdf)
- Public issuance language (rain package pp. 8 and 19; temperature p. 8): "Contract iterations will be listed on an as-needed basis at the discretion of the Exchange and corresponding to the risk management needs of Members." — [same](https://assets.kalshi.com/regulatory/product-certifications/RAINGLOBALPERIOD.pdf)
- The 2021 Chicago high-temperature filing adds: "The Exchange takes the view that maximizing the commercial usefulness of any product dictates that the contract size should conform to commercial norms." (p. 3). — [Kalshi CHIHIGH filing, 2021-08-16](https://www.cftc.gov/sites/default/files/filings/ptc/21/08/ptc081821kexdcm009.pdf)
- One "Appendix B (Confidential) - Further Considerations" is readable on the CFTC site (PDF created 2023-09-05) for a natural-disaster contract, not rain, temperature or snow. It shows the form such text takes: the contract allows "businesses and individuals to hedge the risk that their residence is affected by one of these disasters" (p. 1), and "many small businesses, lacking the necessary insurance or funds to recover, shut down permanently" (p. 2). It does not name restaurants or venues. — [CFTC filing ptc0905235970](https://www.cftc.gov/filings/ptc/ptc0905235970.pdf)
- Marketing: "businesses are using Kalshi to hedge on weather events", with "ice cream shops managing unseasonably cool summers" and "logistics firms managing precipitation impacts". — [Kalshi, 2026-08-27](https://news.kalshi.com/p/kalshi-weather-company-partnership)
- Press examples: a Los Angeles ice cream shop that loses about 20% of business when it is below 70°F or rains buys Kalshi contracts that pay under those conditions; "More than 200 businesses used Kalshi for hedging last month"; Kalshi plans to offer tools to more than 5 million small businesses through the U.S. Hispanic Chamber of Commerce. — [KBTX, 2026-10-02](https://www.kbtx.com/2026/10/02/small-businesses-use-kalshi-hedge-financial-risks/); [CBS News, 2026-09-24](https://cbsnews.com/news/kalshi-small-business-hedge-financial-risk)

### Inferences
- The specific hedger analysis exists but can only be obtained from the CFTC or Kalshi. Anyone quoting "Kalshi told the CFTC restaurants would hedge" has no public filing behind the claim.

### Gaps
- kalshi.com/hedging and Kalshi's "Hedging climate risk" research note returned HTTP 429; they may name more business types.
- I could not search the CFTC site further for other released confidential appendices.

## 9. Cost and size

### Takeaway
The explicit costs are low (fee 4-7% of premium, spread 1-2 cents), but the price a business actually pays rises quickly with size, and the cost per dollar of payout that lands on a real loss is $2.75 or more because so many payouts miss. Parametric insurers start at a few hundred dollars of premium per policy; a Kalshi ticket can be a few dollars, but cannot be made large.

### Cited Findings
- Fee and spread: see NYC 2. Taker fee 0.07 x price x (1 - price); median spread 1 cent on contested New York temperature bins and New York rain. — [Kalshi API, my pulls](https://api.elections.kalshi.com/trade-api/v2/series?category=Climate%20and%20Weather)
- Minimum ticket: contracts pay $1 and can be bought in hundredths of a contract; minimum non-wire deposit $10. — `docs/research/05_kalshi_weather_markets.md` (Numbers table)
- Size at a sensible price: about $500-$1,000 of payout per New York contract within 5-7 cents of the quote (NYC 2 tables). In other cities' contested daily rain books, 384-868 contracts sat within 5 cents of the ask at 05:37 UTC. — [Kalshi API order books, my pull](https://api.elections.kalshi.com/trade-api/v2/markets/KXRAIN-26NOV28-CHI/orderbook)
- Daily rain volume across all cities, 2026-10-13 to 2026-11-26: median 9,142 contracts per city-day (1,561 markets); Miami 57,879, Seattle 27,922, Tampa 26,873, New York 10,678, Chicago 11,150. — [Kalshi API, settled KXRAIN markets, my computation](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXRAIN&status=settled)
- Daily high volume, median contracts per day: New York 168,397; Los Angeles 174,271; Miami 111,462; Chicago 65,729. — [Kalshi API, settled markets, my computation](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHLAX&status=settled)
- Cost per dollar of useful payout (premium plus fee divided by the chance the payout coincides with a lost evening): New York $2.75, Miami $5.05, Chicago $4.90. — [Iturbide `results/price.csv`](https://github.com/pauliturbide21-blip/kalshi-rain-basis-risk)
- Capital: positions are fully pre-funded and Kalshi pays a variable 3.50% on cash and open positions for balances of $250 or more. — `docs/research/05_kalshi_weather_markets.md` sections 1-2
- Parametric insurers: published minimums found by the companion researcher are "as little as $150" (Tokio Marine HCC) and $250 per policy (Vortex hurricane product); none found for hourly rain cover. — `research_notes/Outdoor business weather cover/existing_products_and_pricing.md` (section 1 and Gaps)
- Average result for users: a Citizens study found a median return of -8% for prediction-market users from July 2025 to March 2026. — [CBS News, 2026-09-24](https://cbsnews.com/news/kalshi-small-business-hedge-financial-risk)

### Inferences
- Kalshi wins on minimum size and loses on maximum size. It suits a business testing a $100-$500 nightly hedge, not one protecting a $5,000 Saturday.
- With rain on about a third of days and a third to two thirds of payouts wasted, a season of daily hedging costs two to three times the premium of a contract that paid only on wet business hours.
- Because the contract is listed a day ahead at the forecast price, expected cost before fees is close to zero; the hedge reduces variance only for the forecast surprise.

### Gaps
- No summer or rain-day order book; no test of resting orders or fills.
- No direct quote from a parametric insurer for a comparable New York rain-evening policy (covered, where available, in the companion file).

## 10. Access: entity accounts, limits, tax

### Takeaway
A small business can open a Kalshi entity account with ordinary formation and bank documents, and the $25,000-per-strike accountability level is far above anything the books can fill. Tax treatment is unsettled: the IRS has not classified event contracts, and the business-hedge rule covers price, interest-rate and currency risk, not lost sales from weather.

### Cited Findings
- "Businesses, funds, and other entities can trade on Kalshi through an institutional account." Kalshi may ask for formation documents, a recent bank statement for the entity's own account, ID for authorized signers, proof of address and source of funds. "Entity accounts include Advanced API access by default." A member cannot hold personal and entity accounts at once. No minimum balance, timing or US-only rule is stated. — [Kalshi Help, "Signing Up as an Entity", 2026-06-15](https://help.kalshi.com/en/articles/13823784-signing-up-as-an-entity)
- Limits: "Position Accountability Level ... $25,000 per strike, per Member" for daily temperature, daily rain and the new day-count contracts. — [GLOBALTEMPERATURE terms p. 2](https://assets.kalshi.com/contract_terms/GLOBALTEMPERATURE.pdf); [RAINGLOBALPERIOD terms p. 2](https://assets.kalshi.com/contract_terms/RAINGLOBALPERIOD.pdf); [PRECIPDAYSSCALAR certification p. 16](https://assets.kalshi.com/regulatory/product-certifications/PRECIPDAYSSCALAR.pdf)
- An accountability level is a soft cap: above it a member must explain its position on request and may be told to stop adding. — `docs/research/05_kalshi_weather_markets.md` section 1 (citing 17 CFR 150.1)
- What the dollar figure measures: the 2021 Chicago temperature filing says "The Exchange has imposed position limits (defined as maximum loss exposure) of $25,000 USD on the contract." (p. 3). — [Kalshi CHIHIGH filing, 2021-08-16](https://www.cftc.gov/sites/default/files/filings/ptc/21/08/ptc081821kexdcm009.pdf)
- Block trades: both parties must be Eligible Contract Participants; minimum 25,000 contracts. — [Kalshi Help, "Block trades", 2026-05-20](https://help.kalshi.com/en/articles/15165864-block-trades)
- Tax forms: Kalshi issues 1099-INT (interest), 1099-MISC (credits and rewards), 1099-B (described for crypto transfers) and 1099-DA; profit and loss is computed first-in first-out and "includes fees and any rebates"; the information is "not tax advice". The article does not say how event-contract gains are characterized. — [Kalshi Help, "What Tax Documentation Does Kalshi Provide?"](https://help.kalshi.com/en/articles/13823849-what-tax-documentation-does-kalshi-provide)
- "some CFTC regulated platforms have argued that event contracts are 'swap' or 'futures' type derivatives ... as opposed to traditional gambling wagers, but the IRS has not yet provided definitive classification guidance"; reporting "practices currently vary among platforms". Depending on classification the income is "a capital gain, ordinary income, or wagering income". — [KPMG, "The State of Information Reporting for Event-Based Contracts", 2026, pp. 3-4](https://kpmg.com/kpmg-us/content/dam/kpmg/pdf/2026/event-based-contract-reporting.pdf)
- Business hedging rule: a hedging transaction is one entered "in the normal course of the taxpayer's trade or business primarily" to manage risk of price changes or currency fluctuations on ordinary property, or interest-rate, price or currency risk on borrowings and ordinary obligations. The taxpayer "must clearly identify it as a hedging transaction before the close of the day" in its books; without identification the transaction is treated as not a hedge, though gain can still be ordinary. — [26 CFR 1.1221-2, paragraphs (b), (f), (g)](https://www.law.cornell.edu/cfr/text/26/1.1221-2)

### Inferences
- Access is not the barrier. A restaurant LLC can open an account; the owner must then choose between a personal and a business account.
- A rain or temperature contract hedges sales volume, not a price, rate or currency, so it does not obviously fit the tax definition of a hedging transaction. Ordinary-loss treatment as a hedge is therefore uncertain. This reading is mine and unverified by any source I read.
- Daily trading creates hundreds of small taxable positions a year and a bookkeeping load a small restaurant will notice.
- Hedge accounting under financial-reporting standards is a separate question I did not research; most small restaurants do not prepare audited statements.

### Gaps
- No authority found on weather-contract hedges under section 1221, and no IRS guidance on event contracts as of the sources read.
- The American Bar Association tax article on prediction-market contracts returned HTTP 403.
- Whether a sole proprietor without a separate business bank account can open an entity account is not stated.

## 11. Regulation of an intermediary that packages the contracts as "rain-day cover"

### Takeaway
An app that only points a business to a Kalshi contract and moves no money (the Blanket model) sits closest to an exempt adviser or publisher. One that tailors advice to each client for pay, solicits orders, or itself promises the payout crosses into commodity-adviser, introducing-broker or insurance territory respectively. State challenges to event contracts in 2025-2026 concern sports and have produced a split among federal appeals courts.

### Cited Findings

**Insurance side**
- New York's tests are in NYC 4: an insurance contract needs a "material interest which will be adversely affected" (1101(a)(1)); "doing an insurance business" includes collecting consideration for such a contract and doing something "in substance equivalent ... in a manner designed to evade" (1101(b)(1)); a weather derivative is outside only because it pays "whether or not that purchaser suffers a loss". — [NY Insurance Law 1101](https://www.nysenate.gov/legislation/laws/ISC/1101); [NY DFS OGC opinion 00-02-05](https://www.dfs.ny.gov/insurance/ogco2000/rg000205.htm)
- Federal law: a swap "shall not be considered to be insurance" and "may not be regulated as an insurance contract under the law of any State"; the 2012 CFTC/SEC safe harbor for insurance requires an insurable interest, a proved loss, payment limited to that interest, no separate trading, and a state-supervised provider. — `research_notes/Outdoor business weather cover/user_supplied_articles.md` (Key Question 4, Sources 1-2, citing 7 U.S.C. 16(h) and 17 CFR 1.3)
- A law professor's rule of thumb: "If it's a specific insured's lost sales, then that sounds like insurance." — [Insurance Business, 2026-11-09](https://www.insurancebusinessmag.com/us/news/catastrophe/is-a-kalshistyle-weather-contract-insurance-look-to-insurable-interest-596536.aspx) (covered in full in the companion file)

**Commodity-law side**
- A commodity trading advisor is any person who, "for compensation or profit, engages in the business of advising others, either directly or through publications", on trading in futures, swaps or commodity options. Excluded if "solely incidental to the conduct of their business or profession": news media, lawyers, accountants, teachers, and "the publisher or producer of any print or electronic data of general and regular dissemination". — [7 U.S.C. 1a(12)](https://www.law.cornell.edu/uscode/text/7/1a)
- Registration exemptions: a person who does not engage in "Directing client accounts" or "Providing commodity trading advice based on, or tailored to, the commodity interest or cash market positions" of clients (17 CFR 4.14(a)(9)); or who in the past 12 months "has not furnished commodity trading advice to more than 15 persons" and "does not hold itself out generally to the public as a commodity trading advisor" (4.14(a)(10)). — [17 CFR 4.14](https://www.law.cornell.edu/cfr/text/17/4.14)
- An introducing broker is a person "engaged in soliciting or in accepting orders for" futures or swaps who "does not accept any money, securities, or property (or extend credit in lieu thereof)" to margin the trades. — [7 U.S.C. 1a(31)](https://www.law.cornell.edu/uscode/text/7/1a)
- Kalshi's weather contracts are certified as swaps on an excluded commodity: each is "based upon an 'occurrence, extent of an occurrence, or contingency' within the meaning of Section 1a(19)(iv) of the Act ... which is beyond the control of the parties ... and is associated with a financial, commercial, or economic consequence." — [Kalshi filing with the CFTC, 2026-11-13, p. 5](https://www.cftc.gov/filings/ptc/ptc11132652359.pdf)

**How an existing tool structures itself**
- Blanket, launched August 2026, is an AI tool that suggests Kalshi markets matching a described business risk. Its founder calls it "not a trading app": "There's no money moving through that application or system at all"; it is "a discovery tool that funnels you towards Kalshi". Kalshi calls it "a fully external project" and says its compliance team was not involved. The article does not say whether Blanket holds any registration. — [Fortune, 2026-08-07](https://fortune.com/2026/08/07/exclusive-kalshi-blanket-small-business-hedge-hypergamblification/)
- Brokers that carry customers into Kalshi markets (Robinhood Derivatives) are registered futures commission merchants. — [Robinhood prediction markets page, read 2026-11-28](https://robinhood.com/us/en/prediction-markets/)
- Structures used by parametric insurers and weather-guarantee sellers are in the companion file. — `research_notes/Outdoor business weather cover/existing_products_and_pricing.md` (sections 1, 3 and 8)

**State-versus-CFTC disputes, 2025-2026**
- Third Circuit, 2026-04-06, *KalshiEX v. Flaherty*: preliminary injunction against New Jersey affirmed 2-1; sports event contracts likely swaps; state law likely preempted. — [Pillsbury, 2026-09-24](https://www.pillsburylaw.com/en/news-and-insights/indian-gaming-prediction-markets-circuit-split.html)
- Ninth Circuit, 2026-08-28, *KalshiEX v. Assad*: Kalshi unlikely to show its sports contracts are swaps; Nevada law not preempted. A second panel, 2026-09-16, held tribes likely to succeed under the Indian gaming statute. — [same](https://www.pillsburylaw.com/en/news-and-insights/indian-gaming-prediction-markets-circuit-split.html)
- Sixth Circuit: denied Kalshi a stay on 2026-04-24 and ruled against it on 2026-09-25 (Ohio and Tennessee). — [Withers, 2026-09-24](https://www.withersworldwide.com/en-gb/insight/read/the-preemption-gap-in-prediction-market-high-court-petitions); `research_notes/Outdoor business weather cover/user_supplied_articles.md`
- The CFTC and Justice Department sued Arizona, Connecticut and Illinois (2026-04-02), New York (2026-04-24) and Wisconsin (2026-04-28); an Arizona federal court enjoined that state on 2026-05-05 from enforcing gambling laws "against event contracts listed on CFTC-regulated DCMs". A Massachusetts state case drew 38 state attorneys general in support of state authority. — [Holland & Knight in Law360, 2026-05-12, pp. 5-6](https://www.hklaw.com/-/media/files/insights/publications/2026/05/law360_wherethepreemptionfightoverpredictionmarketsstands.pdf)
- Three Supreme Court petitions were pending in September 2026 (Nos. 26-299, 26-338, 26-344). — [Pillsbury, 2026-09-24](https://www.pillsburylaw.com/en/news-and-insights/indian-gaming-prediction-markets-circuit-split.html)
- These cases concern sports event contracts. No source I read reports a state restricting weather contracts. — [Withers, 2026-09-24](https://www.withersworldwide.com/en-gb/insight/read/the-preemption-gap-in-prediction-market-high-court-petitions)

### Inferences
- Three lines matter for a platform. (1) If the platform is the party that owes the payout, and the payout is tied to that customer's loss, it is selling insurance. (2) If it gives paid, client-specific trading advice or directs accounts, it needs commodity-trading-advisor registration or an exemption. (3) If it solicits or takes orders, it is acting as an introducing broker.
- The lowest-risk design is the one Blanket describes: general, non-tailored discovery, no order handling, no custody, the customer trading in its own Kalshi account. The trade-off is that the platform cannot fix the customer's basis risk or pool customers.
- Describing the service as "cover" or "insurance" is itself a risk in New York, because the 2000 opinion turned on the absence of any link to the buyer's loss.
- The appeals-court split turns on whether sports contracts are swaps. A weather contract tied to a commercial consequence is a much easier case for swap status, but availability in states that win against Kalshi could still be affected in practice.

### Gaps
- I did not read CFTC Staff Letter 26-08 or Staff Advisory 26-22 (both cited in Kalshi's November filing), any CFTC statement on tools like Blanket, or National Futures Association guidance.
- No source read lists states where Kalshi has stopped serving residents.
- I could not check outcomes after September 2026 beyond what the companion file records (Supreme Court response due 2026-12-07).

## 12. Bottom-line inputs: where the match looks best and why it would still fail

### Takeaway
The best candidates are New York lunch-and-dinner outdoor venues on daily rain, and temperature-sensitive daytime sellers (frozen desserts, beer gardens) in New York or Los Angeles on the daily high. Both still fail as real cover mainly because the contracts appear only a day ahead at the forecast price, the fillable size is a few hundred to a thousand dollars, and a third or more of rain payouts miss the business's hours.

### Cited Findings
- Best rain fit: New York. Station 2-8 miles from the districts; rain-day correlation 0.90 at 4.7 miles; 69% of payouts coincide with rain between 11 AM and 11 PM; spread about 1 cent; median 10,678 contracts a day. — NYC 2 and NYC 3 above
- Also close on distance: Boston (2.3-3.6 miles), Washington (4.2-4.4), San Diego (2.0), Philadelphia (6.0-8.6). — section 7 distance table
- Best temperature fit: New York and Los Angeles daily highs, the two most traded (medians 168,397 and 174,271 contracts a day); New York highs correlate 0.995 with LaGuardia and cool-day thresholds agree at 0.86-0.89. — NYC 3 and section 9
- Worst fits: Miami and Houston for rain (summer rain-day correlation 0.51-0.54 at 9-24 miles; 45% and 36% of payouts coincide with evening rain); Denver, Dallas and Chicago rain on distance (13-19 miles). — section 7
- Reasons it still fails, each documented above: one-day-ahead listing (NYC 1); size of $500-$1,000 per contract near the quote (NYC 2); whole-day trigger against business hours (NYC 3); 2°F brackets that match another site 25-41% of the time (NYC 3); $2.75 or more per dollar of useful payout (section 9); unsettled tax treatment (section 10); insurance and registration exposure for any packager, and unresolved state litigation (NYC 4, section 11).
- The contracts that would fix the hours problem exist on paper since 2026-11-26 (weekend evenings 5-10 PM, weekdays 9 AM-5 PM) and had empty books. — NYC 1 and section 5

### Inferences
- The city setting solves the farm project's distance problem and leaves the other two (thin books, cost per useful dollar) in place, then adds a time-of-day problem farms did not have.
- A fair test of the idea would track the two new New York day-count contracts through winter and spring 2027: whether anyone quotes them decides whether a restaurant-shaped Kalshi hedge exists.
- An evening-only venue should not use the daily rain contract at all; a lunch-and-dinner venue gets roughly two useful payouts in three.
- For temperature, the realistic use is a small threshold position on days when the forecast sits near a level that matters to the business, not a standing programme.

### Gaps
- Nothing here measures the dollar loss of a rainy or cold day for a real business; that is the companion researcher's topic.
- All market evidence is from 45 autumn days and three snapshots on one day.
- Whether liquidity providers would quote larger size to a known hedger was not tested.
