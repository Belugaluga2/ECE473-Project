# R36: Kalshi's New York weather contracts do not yet cover an outdoor business

**Proposal cell:** none (follow-up research for the final paper, team)  |  **Status:** DRAFT, checked 2026-11-29 ([doc 39](../analysis/39_fact_check_docs_35_37.md)): every team-computed number matches the committed outputs; outside facts were re-checked against search summaries only, because the source pages could not be opened  |  **Last updated:** 2026-11-29

**Short answer.** No, not with the contracts that trade today and not for the typical New York
restaurant or shop. One narrow version of the idea is still open. In the team's own data pass a day
with measurable rain lowers New York restaurant covers by about 4.7%, and rain cannot be detected at
all in the one dollar series (card spending on food and accommodation: -1.0%, with an interval that
spans zero). Kalshi's daily rain contract would have removed about 6.3% of the day-to-day variance
of covers (9.7% in April to October) before any price, fee or order-book limit. The daily
high-temperature contract removes none, because its strikes are re-centred on the forecast every
morning, so it pays on forecast error and not on hot or cold days. The rain contract also pays on
the wrong hours: on 35% of the days it pays, no measurable rain fell between 11:00 and 22:00, and on
55% none fell at dinner. Place and price are the parts that work. Central Park is 2 to 8 miles from
the dining districts, spreads are about 1 cent and the price looks fair, but only about $400 to
$500 of payout rested within 5 to 7 cents of the quote. The open version is rain cover for venues whose trade
is outdoor or walk-in (covers fell about 20% on summer rain days when only outdoor seating was
legal), in April to October, on a contract that pays on rain during service hours. Kalshi listed
season-long counts of rainy business hours on 2026-11-26, and their books were empty when sampled.
On 2026-11-20 it also began listing custom contracts on rain at any point over any window of
hours ([doc 40](../analysis/40_point_settled_rain_contracts.md)), which is that shape for a single
day; almost none had traded near New York by 2026-11-29. A business that
buys these contracts holds what Kalshi certifies as a swap, which New York's insurance regulator
said in 2000 is not insurance. A firm that packages them into a promise to pay a New York business
for its rainy day risks, on the researchers' reading of the statute, being treated as selling
insurance; no opinion or case on that was found. The two
articles the team pointed to do not show a weather hedge by any small business: one is an interview
with a law professor who calls the basis risk "massive", the other an opinion post about one
pre-arranged flight-cancellation trade. None of the activity evidence is sales data, and none of the
researchers is a lawyer.

**Update and check, 2026-11-29.** An independent pass re-checked this document
([doc 39](../analysis/39_fact_check_docs_35_37.md)). What changed:

- **A new contract class answers the "wrong shape" finding for a single day.** Kalshi certified
  on 2026-11-19, and listed from 2026-11-20, custom contracts on total rain, and on hours with
  rain, at any latitude and longitude over any window of whole hours, settled on NOAA's MRMS
  radar-and-gauge product. The contract named in the filing is Central Park from 8:00 a.m. to
  8:00 p.m. Eastern. By 2026-11-29 the rain-total class had 148,746 markets and 385,496 contracts
  traded nationally, with 1,024 markets and 720 contracts within 25 miles of Central Park. Every
  window was 25 hours or shorter (the creation API caps a window at one local day; doc 41), 86% of contracts were on "any rain", and traded markets opened
  a median 22 hours before their window. So time of day and place are now choosable; the small
  exposure, the forecast already in the price and the size available are unchanged. Details and
  sources are in [doc 40](../analysis/40_point_settled_rain_contracts.md).
- **The season-long count contracts still had no market.** Re-pulled at 15:00 UTC on 2026-11-29,
  the New York weekday contract had no bid, one contract offered at $0.99 and no trades.
- **One comparison is withdrawn.** Earlier versions said a contract paying by rain amount would
  track 69% of the weather-driven part of covers against 24% for the yes/no contract. The check
  found that score favours the amount contract by construction: it returned 0.71 on simulated
  data with no weather effect at all (doc 39). The direct comparison stands: HE 0.071
  [0.034, 0.121] for the hypothetical amount contract against 0.063 [0.039, 0.094] for the listed
  one, which is no detectable difference.
- **Three results now carry caveats** (doc 37, "Independent check"): the outdoor-only figure of
  -20.4% rests on 29 days in one pandemic summer, a third of them during the reopening ramp; half
  of the rain days with dry service hours had under 0.1 inch, so "no effect outside service
  hours" overstates the timing result; and the hedge test measures each day against a baseline
  that includes the following four weeks, which a business cannot observe.
- **New York's dispute with Kalshi has moved since May 2026.** Search summaries from several
  outlets (not opened) report that the Attorney General sued Kalshi on 2026-07-31 seeking to bar
  its contracts on "sports, culture, elections and other events" in the state, that the Second
  Circuit refused Kalshi an injunction pending appeal on 2026-11-03, that a state judge denied a
  restraining order on 2026-11-23, and that an injunction hearing is expected in January 2027.
  No source reports a restriction on weather contracts.
- **Smaller corrections applied below:** the resting size near the quote ($400 to $500, not $500
  to $1,000); the count contracts' first listing covers April and May; the count markets opened
  at 10 PM Eastern on 2026-11-25; the JFK flight contract is reported to have resolved No; the
  Schulman post's one example is in New York (a conference hedging JFK cancellations); New York's
  parametric-insurance list of perils includes snow; and "no product for a patio was found"
  means no US product (a German seller and a French broker market rain cover to restaurants,
  per search summaries).

**What this document is.** It synthesizes five working notes in
`research_notes/Outdoor business weather cover/` (linked under Sources): what weather cover exists
and what it costs; published evidence on how weather moves sales; Kalshi's New York contracts, their
order books on 2026-11-28, and New York law; a check of the two articles against primary sources;
and the team's first data pass on public New York activity series
([`scripts/run_nyc_weather_activity.py`](../../scripts/run_nyc_weather_activity.py)). The data pass
has its own analysis doc, [doc 37](../analysis/37_nyc_weather_activity.md); this report gives its
headline results only, as corrected on 2026-11-28 after a fix to the script's baseline (doc 37,
"Reviewer checks"). An independent pass on 2026-11-29 is summarized above and in doc 39. Each number carries the researcher's own tag (read, snippet only, or calculation).
Legal, tax and accounting points report what the sources say and are not advice.

**Terms used throughout.**
- **Cover.** A contract that pays when bad weather happens. **Parametric** cover pays on a measured
  weather value (inches of rain at a gauge), not on the buyer's proven loss.
- **Event-style rain insurance.** An insurance policy that pays if rain reaches a chosen amount
  during chosen hours on a chosen date. It was built for fairs, festivals and golf tournaments.
- **Daily rain contract.** Kalshi's New York market that pays $1 if Central Park records any
  measurable precipitation (0.01 inch or more) on one calendar day.
- **Daily high ladder.** Kalshi's six markets on one day's highest temperature at Central Park: four
  brackets 2°F wide and two open tails.
- **Count-of-days contract.** A new Kalshi contract class that pays on how many days in a season had
  rain in a set window of hours.
- **Covers.** Guests seated at a restaurant. **Walk-in:** a guest with no reservation.
- **Proxy.** A public series that should move with a business's trade but is not its sales. Every
  activity series in this report is a proxy.
- **Payout day.** A day on which the daily rain contract pays. **Service hours:** the hours a
  business is open to customers.
- **Hedge effectiveness (HE).** The share of the variance of a target that a hedge removes, out of
  sample, as in the rest of the project. **Basis risk:** the part the hedge does not remove.

## Key findings

- **Verdict for New York.** Exchange-traded daily rain and daily high-temperature contracts are not
  viable weather cover for the typical restaurant with outdoor seating or the typical street-level
  shop today. What drives the verdict, in order: the average exposure is small, the contracts pay on
  the wrong thing (any rain in a whole day; forecast error in temperature), they are listed only a
  day ahead, and about $400 to $500 of payout rests within 5 to 7 cents of the quote.
- **Cover exists today, as event insurance, at roughly 2% to 12% of the limit.**
  - Vortex, Tokio Marine HCC, Beazley and Eventsured sell rain cover for chosen hours, on insurance
    paper, with amount thresholds; Vortex has settled on a 2.5-mile grid box around the insured
    address.
  - No US product, pilot or software integration built for a restaurant patio or a shop was found.
  - The one data point on loading (a 2009 demo screen) puts premium at 3.07 times expected payout.
    The products note found no current quote with both premium and limit.
- **Ordinary rain is a small day; amount, timing and outdoor seating make it a large one.**
  - Vendor data: light rain -1.6% of restaurant foot traffic, heavy rain about -10% to -11%.
  - Peer-reviewed retail study: the median wet day costs 0.16% of sales, while the worst 2% of
    weather days cost about 40% of a day's sales, not recovered within three weeks.
  - Team data pass, New York restaurant covers: rain day -4.7% [-6.1, -3.3]; light rain -0.8%;
    0.5 inch or more -8.7%; rain during 11:00-22:00 -6.6% against +0.1% when it all fell outside
    those hours.
  - When only outdoor seating was legal: -20.4% on a summer rain day and -36.3% at 0.5 inch or
    more. This is the only measured patio exposure and it comes from one pandemic summer.
  - Snow is the large day and the only rain or snow term visible in dollars (card spending -6.8%).
    Temperature shows in the dollar series too.
- **A third to a half of rain payouts land on days with dry service hours.** Over 2013-2026 the
  listed contract would have paid on 35% of days. On 35% of those no measurable rain fell
  11:00-22:00, on 55% none 17:00-22:00, and on 63% under 1 mm fell 18:00-01:00. Three independent
  counts and Iturbide's study agree once their definitions are aligned.
- **The hedge test is weak for rain and null for temperature.**
  - Daily rain contract against restaurant covers: HE 0.063 all days, 0.097 in April to October,
    before price, fees and depth. All weather together predicts only 10.7% of the series out of
    sample. The test is idealised: with a baseline window of six or three weeks in place of four
    the figure is 4.5% or 6.9%.
  - Daily high ladder: HE -0.015, not distinguishable from zero. The ladder's centre correlates
    0.984 with the realised high, and 85% of the temperature anomaly is already in the ladder when
    the market opens.
  - No hedge test exists for the outdoor-only series, where the exposure is largest.
- **Kalshi's New York market is close, cheap and fairly priced, and small.**
  - Central Park is 2.1 to 7.9 miles from the dining districts; rain days agree with LaGuardia
    (4.7 miles) at a correlation of 0.90.
  - Median spread 1 cent; median 10,678 rain contracts and 168,397 temperature contracts a day;
    average rain ask 0.192 against an 18% rain rate over 44 days.
  - On 2026-11-28, $1,000 of next-day rain payout cost 16.5 cents per dollar against a 9-cent
    quote, and $5,000 would have cost $3,405 against a fair value near $400.
- **Kalshi's season-long count contracts are the possible answer to the hours problem, and they
  are untested.** Certified 2026-11-12 and opened at 03:00 UTC on 2026-11-26 (10 PM Eastern on
  2026-11-25) for New York, they count Friday to
  Sunday evenings (5 PM to 10 PM) and weekday business hours (9 AM to 5 PM) with rain from
  1 December 2026 to 1 June 2027. The books were empty on 2026-11-28 and again on 2026-11-29. The
  first listing covers only April and May of the April-to-October season.
- **Kalshi's point-settled contracts are the single-day answer, and they have barely traded in
  New York.** Listed from 2026-11-20, they pay on rain total or rain hours at a chosen point over a
  chosen window of hours (doc 40). Within 25 miles of Central Park 720 contracts had traded by
  2026-11-29.
- **Law.** A New York business buying the contract in its own account holds what Kalshi certifies
  as a swap, with no insurance-law protections. A platform that itself promises a payment tied to
  the customer's rainy day risks, on the researchers' reading of New York's definition of an
  insurance contract, being treated as an insurer; no opinion or case on this was found. Tax and
  accounting treatment are unsettled. No source reports a state restricting weather contracts,
  but New York's Attorney General is suing to bar Kalshi's event contracts in the state, with an
  injunction hearing expected in January 2027 (search summaries, not opened). Availability to New
  Yorkers is inferred, not confirmed.
- **The two articles.** Neither discusses a New York restaurant or shop, or a rain or temperature
  contract. The Insurance Business interview is sceptical on the economics. The Schulman post rests
  on one negotiated $12,000 block trade for a 0.4% tail event, and the same contract traded at
  about seven times that price in public the day after the announcement.
- **Against the farm case.** There is no subsidized incumbent (PRF's subsidy is 51% to 59% of
  premium), and the gauge is 2 to 8 miles away instead of about 30 to 55. Thin books remain, and
  two new problems appear: time of day, and a price that already holds the forecast.

## Numbers table

Every number used in this document appears here with its source. Verification labels:

- **READ:** a researcher opened the page, PDF or API response and the fact is in it.
- **READ (secondary):** read, but in press, a secondary write-up or a party's own disclosure.
- **UNVERIFIED (snippet):** taken from a search-result summary; the page was not opened.
- **vendor data** (added to a label): produced by a vendor or trade association with a marketing
  interest; methods usually undisclosed.
- **COMPUTED (researcher):** a researcher's own calculation on public data. A file under
  `research_notes/Outdoor business weather cover/computations/` is named where one was saved.
- **COMPUTED (script):** printed by `scripts/run_nyc_weather_activity.py`; the CSV in
  `data/processed/` is named. "Re-read" means this document re-read the value in that CSV.
- **INFERENCE:** arithmetic or a reading by a researcher or by this document on sourced inputs.
- **ASSUMPTION:** a parameter that was chosen, not sourced.
- **REPO DOC:** taken from an existing project doc, with that doc's own verification.

Short names: "products note", "sensitivity note", "feasibility note", "articles note" and
"data-pass note" are the five files listed under Sources. A1 is the Insurance Business article and
A2 the Schulman blog post. Intervals in section C are 95% for effects and 90% for HE.

**A. Cover a business can buy today, and its price**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| Vortex hourly rain cover: carrier | Mitsui Sumitomo Insurance USA; admitted in all 50 states; AM Best A+ | | US, 2025 | [Insurance Journal, 2025-08-18](https://www.insurancejournal.com/news/national/2025/08/18/836055.htm) | READ |
| Vortex RainSure payout steps | each 0.01 inch up to a cap of 0.25, 0.5 or 1 inch; launched August 2025 | inches | US | same | READ |
| Vortex settlement area | gridded rainfall in a 2.5-mile square box containing the insured address | miles | continental US, 2020 quote portal | [Reinsurance News, 2020-11-12](https://www.reinsurancene.ws/vortex-develops-online-portal-for-parametric-rain-quotes/) | READ |
| Vortex quotes created; claim payment | more than 1,500 quotes (not policies) from the 2023 portal launch to May 2024; check in about two weeks | | US | [PR Newswire, 2024-05-22](https://www.prnewswire.com/news-releases/new-guest-checkout-means-direct-access-to-supplemental-hurricane-and-hourly-rain-insurance-302153096.html) | READ |
| Vortex minimum premium, hurricane product | 250 | $ per policy | US | [Reinsurance News](https://www.reinsurancene.ws/vortex-increases-parametric-hurricane-insurance-limit-to-500000/) | UNVERIFIED (snippet) |
| Tokio Marine HCC: example trigger; payment time; minimum | 0.2 inch between 4:00 and 9:00 p.m.; check within three business days; "as little as $150" | | US, page live 2026-11-28 | [TMHCC Event Weather](https://www.tmhcc.com/en-us/products/event-weather) | READ |
| Beazley Weather Guard data | over 4,400 stations | stations | worldwide, page live 2026-11-28 | [Beazley](https://www.beazley.com/en-US/products/contingency-usa/weather) | READ |
| Eventsured rain thresholds | 0.10 to 1.0 inch during buyer-chosen hours | inches | US | [Eventsured](https://www.eventsured.com/?p=6039) | READ |
| Priced rain examples (premium / maximum payout) | $63,000 / $750,000 = 8.4% (golf, 2008, 0.25 inch in a day); $370.64 / $3,000 = 12.4% (2007 quote, 0.25 inch); $263.26 / $4,000 = 6.6% (2009 quote, 0.5 inch) | | US, WeatherBill 2007-2009 | [WeatherBill white paper, 2009](https://www.climate.com/assets/WBWhiteLabelWhitePaper.pdf); [TechCrunch, 2007-01-02](https://techcrunch.com/2007/01/02/use-weatherbill-to-bet-on-the-weather/) | READ; ratios INFERENCE |
| Eventsured case-study premiums | $3,845 (0.25 inch, 4pm-9pm); $970 (0.33 inch, 7am-5pm); $2,265 (0.50 inch, 10am-8pm); 7.7% / 1.9% / 4.5% of $50,000 | | US, undated | Eventsured | READ; percentages INFERENCE (assumes the $50,000 is the limit) |
| Range of the verified examples | 1.9 to 12.4 ("roughly 2 to 12") | % of maximum payout | rows above | products note, section 2 | INFERENCE |
| Price by threshold | 0.25-inch covers 8 to 12; 0.33 to 0.5-inch covers 2 to 7 | % of limit | same examples | products note, section 2 | INFERENCE |
| Broker rule of thumb | 2 to 10 | % of amount insured, one-day event | US | [broker page](https://productionin.powweb.com/weather.htm) | UNVERIFIED (snippet) |
| Premium against expected payout, one data point | $11,887.21 / $3,877.00 = 3.07 times; 16.1% of the $74,000 limit | | WeatherBill demo account, 2009 | WeatherBill white paper, p. 12 | READ (a demo screen, not audited); ratios INFERENCE |
| Consumer weather guarantees: price | 3 to 8% of vacation cost (2026); 8 to 12% of the booking (2023) | % | US | [Frommer's, 2026-02-09](https://www.frommers.com/tips/money-and-currency/weather-insurance-guarantees-sunny-days-or-your-money-back-but-is-it-worth-the-cost/); [Digital Insurance, 2023-03-31](https://www.dig-in.com/articles/rainy-weather-spoil-a-vacation-get-your-money-back) | READ |
| Sensible Weather scale | over one million guarantees, 8,000 locations | | as of May 2026 | [Business Wire, 2026-05-13](https://www.businesswire.com/news/home/20260513493495/en/Sensible-Weather-Expands-to-Offer-Weather-Guarantees-Across-Europe-and-the-Caribbean-This-Summer) | UNVERIFIED (snippet) |
| Consumer attach rate | about 30% at one partner (2022); approaching 50% in early channels | % of guests offered | US | [PhocusWire](https://www.phocuswire.com/amex-ventures-strategic-investment-travel-risk-platform-sensible-weather) and search summaries | UNVERIFIED (snippet) |
| WeatherBill: launch; smallest contract; buyer net-worth test | January 2007; $1; $1 million | | US | TechCrunch, 2007-01-02; [Wired, 2008-08-07, via mirror](https://wirednews.pages.dev/2008/08/doing-something-about-the-weather-financially-at-least) | READ |
| WeatherBill: stations replaced; cash position | about 400 stations replaced by 14,000 grid cells; nearly out of money by late 2009 | | US | [Full Stack Researcher](https://fullstackresearcher.substack.com/p/deconstructing-a-successful-startup-pivot) | READ (secondary) |
| Restaurant owners with no business insurance | 38 | % of 1,500 surveyed | US, January 2025 | [NEXT Insurance, 2025-01-31](https://www.nextinsurance.com/blog/survey-weather-related-damage-restaurant-insurance/) | READ, vendor data |
| Small businesses with no business-interruption insurance | 66 | % | US, 2015 | [Insurance Journal, 2015-09-02](https://amp.insurancejournal.com/news/national/2015/09/02/380367.htm) | READ, vendor data |

**B. Published evidence on weather and trade; exposure sizing**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| Restaurant foot traffic by rain amount | light rain -1.6; medium-to-heavy -7.4; heavy (over 0.5 inch) up to -11 in winter, -10 in summer, -1 in fall | % | New York, Chicago, Atlanta, 2018 | [Foursquare and AccuWeather](https://foursquare.com/?p=8611) | READ, vendor data |
| Same data, New York only | heavy rain -13; light rain +2 | % | New York, 2018 | [FastCasual](https://www.fastcasual.com/blogs/its-raining-catfish-and-hot-dogs/) | UNVERIFIED (snippet), vendor data |
| Retail sales and weather (Roth Tran) | median wet day (0.09 inch) -0.16% of sales; net loss three weeks later about 10% / 20% / 40% of one day's sales for a bad-weather day of 1 SD / 1 to 2 SD / worse than 2 SD (the worst 2% of days) | | over 100 US stores of one apparel brand, April 2010 to December 2013 | [FRBSF working paper 2022-02](https://www.frbsf.org/wp-content/uploads/wp2022-02.pdf) (published in Management Science) | READ |
| British pubs on two wet bank-holiday days | -13 and -10 | % drinks sales against 2024 | Great Britain, May 2025 | [Morning Advertiser, 2025-06-16](https://www.morningadvertiser.co.uk/Article/2025/06/16/wet-weather-dampens-sales-at-pubs-and-bars-in-may) | READ, vendor data |
| Winter Storm Fern, New York restaurant sales | -48.3 (Sunday 2026-01-25); -45.7 (Monday) | % against the same weekday a year earlier | New York metro | [Fiserv special report, 2026-01-28](https://www.fiserv.com/content/dam/fiserv-ent/final-files/marketing-collateral/documents-handouts-flyers/fsbi-special-report-winter-storm-fern-impact-overview-0126.pdf) | READ, vendor data |
| Hurricane Matthew, restaurant card spending | -4.1 net for the month; "no pre-storm ramp-up and no quick post-storm make-up" | % | Florida, October 2016 | [Federal Reserve FEDS Notes, 2016-12-02](https://www.federalreserve.gov/econresdata/notes/feds-notes/2016/effect-of-hurricane-matthew-on-consumer-spending-20161202.html) | READ |
| Bujisic restaurant-sales study sample | 47 days, one hotel restaurant | | Central Florida | [Restaurant Dive, 2019-02](https://www.restaurantdive.com/news/fair-weather-diners-how-temperature-influences-consumer-cravings/549897/) | READ (secondary) |
| Operators offering outdoor dining; its share of sales | 65% offered it (September 2021); of those, 35% said it was more than 40% of daily sales | | US | [National Restaurant Association, 2021-10-06](https://www.restaurant.org/articles/news/customer-demand-for-outdoor-dining-rose) | READ, vendor data |
| Patio share of sales; operators with outdoor dining | about 20% on average; more than 81% | | US and Canada, full-service, survey October 2025 | [TouchBistro, 2026-05-05](https://www.touchbistro.com/?p=40485) | READ, vendor data |
| New York outdoor dining licences | 2,314 issued by 2026-08-20 | licences | New York City | [NYC Comptroller, 2026-10-27](https://comptroller.nyc.gov/reports/investigation-of-processing-times-in-dots-dining-out-nyc-program/) | READ |
| Pandemic-peak participants | more than 12,000 (6sqft) or about 6,000 to 8,000 active (Streetsblog) | restaurants | New York City | [6sqft](https://www.6sqft.com/nyc-outdoor-dining-shrinks-by-80-percent/); [Streetsblog NYC, 2026-05-14](https://nyc.streetsblog.org/2026/05/14/almost-1000-outdoor-dining-permits-stuck-in-bureaucratic-backlog) | READ (secondary); the two disagree |
| Restaurant pre-tax margin | 2.8% median, full-service, 2024; 1.1% for full-service under $2 million in sales | % of sales | US | [National Restaurant Association, 2025-08-20](https://restaurant.org/research-and-media/media/press-releases/new-resource-from-national-restaurant-association-provides-insights-into-operational-realities/); [association analysis](https://restaurant.org/research-and-media/research/restaurant-economic-insights/analysis-commentary/new-association-report-helps-operators-gauge-their-restaurant-performance/) | READ, vendor data (2.8); UNVERIFIED (snippet), vendor data (1.1) |
| Cash buffer of the median small restaurant | 16 | days | US, 2015 data | [JPMorgan Chase Institute](https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/report-cash-flows-balances-and-buffer-days) | READ |
| Example restaurant | $1.5 million a year, about $4,100 a day; $42,000 pre-tax profit at 2.8% | $ | illustration | sensitivity note, section 5; the $1.5 million comes from an [association cost example](https://www.restaurant.org/research-and-media/research/restaurant-economic-insights/analysis-commentary/elevated-costs-continue-to-pressure-restaurant-profitability/) | INFERENCE |
| Sales lost on a day when a patio worth 20% / 40% of sales is fully lost | 820 / 1,640 | $ | same example | sensitivity note, section 5 | INFERENCE |
| Rain days per May-September season at Central Park | 52.3 ± 9.0 with 0.01 inch or more; 34.5 ± 6.8 with 0.10 inch or more; Friday-Sunday with 0.10 inch or more 14.5 ± 4.4 | days, mean ± year-to-year SD | 1996-2025 | [ACIS](https://data.rcc-acis.org/StnData); [`computations/rain_days.json`](../../research_notes/Outdoor%20business%20weather%20cover/computations/rain_days.json) | COMPUTED (researcher); file re-read |
| Profit swing from a one-SD wet season | $1,700 to $6,700, or 4% to 16% of $42,000 | $ | same example | sensitivity note, section 5 | INFERENCE; rests on an ASSUMPTION that 60% of lost sales is lost profit |

**C. The team's data pass (headline results; method and full tables in [doc 37](../analysis/37_nyc_weather_activity.md))**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| Series analysed; series with a hedge test | 11 series from 8 public sources; 8 with a hedge test (none for the outdoor-only spells or the card series) | | New York City | data-pass note, appendix section 1; `nyc_hedge_daily.csv`, `series` | COMPUTED (script); counts by this document |
| Series definitions | card spending 2020-06-22 to 2022-06-05, published as a 7-day average; OpenTable all channels 2021-07 to 2023; outdoor-only spells 2020-06-22 to 09-29 and 2020-12-14 to 2021-02-11; online-only from 2024; evening subway entries from 18:00 at 13 station complexes | | New York City | data-pass note, table at top and sections 3-5 | COMPUTED (script); the ban dates were confirmed on 2026-11-28 from the New York Governor's office and the NYC Comptroller (links under Sources) |
| OpenTable all channels: sample | 722 usable days, 239 rain days | days | 2021-07 to 2023 | `nyc_effects.csv`, `n_obs`, `n_term_days` | COMPUTED (script); re-read |
| Same: rain day against a dry day | -4.7 [-6.1, -3.3]; April to October -5.6 [-7.2, -3.9]; April-October weekends -6.2 [-9.4, -3.0] | % of a normal day | same | `nyc_effects.csv`, model `occurrence`, term `rain_day`, `pct` | COMPUTED (script); re-read |
| Same: by amount | 0.01 to 0.09 inch -0.8 [-2.8, +1.3]; 0.5 inch or more -8.7 [-11.6, -5.8]; 1 inch or more -13.5 [-18.0, -9.0] | % | same | same file, models `amount3`, `amount` | COMPUTED (script); re-read |
| Same: by timing | rain during 11:00-22:00 -6.6 [-8.2, -5.0] (159 days); rain only outside those hours +0.1 [-1.8, +2.1] (73 days) | % | same | same file, model `timing` | COMPUTED (script); re-read |
| OpenTable, indoor dining banned | rain day -13.3 [-24.0, -2.6] (110 usable days, 36 rain days); summer 2020 -20.4 [-28.2, -12.7] (29 rain days); 0.5 inch or more in summer 2020 -36.3 [-47.9, -24.6] (10 days); 90°F or more -20.3 [-39.7, -1.0] against days in the 70s (17 days); about three to four times the all-channels rain effect (2.8 to 4.2 like for like) | % | 2020-2021 spells | same file, series `ot_outdoor_only` | COMPUTED (script); re-read |
| OpenTable, online reservations only | rain day -1.2 [-3.3, +1.0] | % | 2024-01 to 2025-05-24 | same file, series `ot_online_only` | COMPUTED (script); re-read |
| Card spending | food and accommodation: rain day -1.0 [-3.1, +1.0]; 0.5 inch or more -2.1 [-5.4, +1.2]; retail excluding grocery: rain day -0.3 [-2.4, +1.8] | % of average daily spending | 2020-06-22 to 2022-06-05 | same file, series `card_food`, `card_retail` | COMPUTED (script); re-read |
| Google mobility, retail and recreation | rain day -4.5 [-5.3, -3.8] | % of visits | 2020-06-22 to 2022-10-15 | same file, series `gmob_retail_rec` | COMPUTED (script); re-read |
| Snow and cold | snow day -13.8 [-21.8, -5.9] (covers, 11 days); card spending on food -6.8 [-13.5, -0.1] (16 snow days); freezing day -7.1 [-12.7, -1.4] (covers, 14 days) | % | as above | same file, terms `snow_day`, `cold_day_le32` | COMPUTED (script); re-read |
| Recovery after a rain day | OpenTable all channels: next three days +0.9 [-2.0, +3.8], net over four days -3.5 [-7.3, +0.3]; Google mobility net -3.0 [-4.7, -1.2]; outdoor-only spells: next three days +24.8 [+11.4, +38.2], net +6.8 [-13.2, +26.9] (34 rain days) | % | as above | same file, model `lags` | COMPUTED (script); re-read. The outdoor-only figures are in the CSV but not in the data-pass note's headline list |
| Hedge test, daily rain contract against OpenTable all channels | HE 0.063 [0.039, 0.094] all days; 0.097 [0.059, 0.134] April to October; 0.096 [0.023, 0.147] weekends (that is 6.3%, 9.7% and 9.6% of variance) | share of day-to-day variance | leave-one-year-out, before price, fees and depth | `nyc_hedge_daily.csv`, `he_total` | COMPUTED (script); re-read |
| Weather reference level for that series | 0.107 all days; 0.104 April to October (10.7% and 10.4%) | share of variance all weather terms predict out of sample (a reference level, not a bound) | same | same file, `weather_share_of_total` | COMPUTED (script); re-read |
| Share of the weather-driven part the rain contract captures | 0.237 [0.165, 0.323] all year; 0.367 [0.275, 0.462] April to October (23.7% and 36.7%) | share | same | same file, `he_weather` | COMPUTED (script); re-read |
| Same test on other proxies | online-only covers -0.003 [-0.015, 0.012]; Google mobility 0.164 [0.134, 0.197] (reference level 0.394); evening subway 0.051 [0.032, 0.069] (reference level 0.157) | HE | same, except online-only covers, which are scored leave-one-quarter-out | same file | COMPUTED (script); re-read |
| Hedge test, daily high ladder | HE -0.015 [-0.036, 0.006], not distinguishable from zero | share | OpenTable all channels, 284 days, leave-one-quarter-out | same file, contract `daily high-temp ladder (6 markets)` | COMPUTED (script); re-read |
| Ladder against the forecast | 1,408 days with the standard ladder from 2022-12-22; centre correlates 0.984 with the realised high; the high lands 3.1°F (one SD) from the centre and 8.2°F from the seasonal normal; 85% of anomaly variance already in the centre; a tail pays on 16.6% of days | | Kalshi KXHIGHNY | `nyc_kalshi_contracts.csv` | COMPUTED (script); re-read |
| Hypothetical rain-amount contract, five rain bins and four snowfall bins | HE 0.071 [0.034, 0.121], not distinguishable from the listed contract's 0.063 (the "share of the weather-driven part" printed here before is withdrawn; see the update at the top) | | OpenTable all channels; hypothetical | `nyc_hedge_daily.csv`, status `hypothetical` | COMPUTED (script); re-read |
| Monthly view | weather moves a month's covers by 0.99% (one SD, all months) or 0.77% (April to October); a strip of daily rain contracts tracks 16.7% / 45.0% of that; hypothetical counts of fixed-temperature days track 57.4% over all months | | model-implied, 430 months since 1991 | `nyc_hedge_monthly.csv`, `sd_weather_month_pct`, `he_weather_implied` | COMPUTED (script); re-read |
| Payout days against below-baseline days | covers at or above baseline on 36% of payout days, against about half of all days | % | OpenTable all channels | `nyc_payout_alignment.csv`, `payout_days_without_shortfall` | COMPUTED (script); re-read |
| Rough cost line | $1.07 to $1.17 paid per $1 of expected payout; $1.66 to $1.81 per $1 of payout landing on a below-baseline day | $ | New York daily rain contract | script output, section 5e (doc 37, block G) | COMPUTED (script), labelled an estimate by the researcher |
| Rain-day variance resolved in the price before the buyer can act | about 42% | % | New York daily rain contract | 1 - 0.143 / (0.451 x 0.549), from doc 10's Iturbide rows; data-pass note item 15 | INFERENCE |
| Understatement from base-year noise | HE on today's covers alone could be about twice the reported figure | | OpenTable ratio series | data-pass note, assumption 10 | INFERENCE |
| Dollar illustration | $192 of sales on a rain day; $357 at 0.5 inch or more | $ | example restaurant with $4,100 a day | script output, section 5f (doc 37, block G) | INFERENCE on ASSUMPTIONS (sales move one-for-one with covers) |

**D. Rain day against rain in service hours**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| Team script, listed rule (trace = no rain) | 4,981 days; pays on 1,749 (35%); of payout days, 35% had no measurable rain 11:00-22:00, 55% none 17:00-22:00, 63% under 1 mm 18:00-01:00; 49% of rain volume fell 11:00-22:00; 2.4 wet hours of 11 | | Central Park, 2013-2026, all year | `nyc_rain_timing.csv` | COMPUTED (script); re-read |
| Same, rule before 2026-07-15 (trace also pays) | 48% / 64% / 70% | % of payout days | same | same file | COMPUTED (script); re-read |
| Same, listed rule, May-September | 34% / 53% / 60% | % of payout days | same | same file | COMPUTED (script); re-read |
| Effect of a higher strike (not listed) | at 0.10 inch: misses 26% of days with rain in 11:00-22:00; at 0.25 inch: 18% of payouts still have no rain 11:00-22:00 and 45% of such days are missed | % | same | same file, `bh_rain_days_without_payout`, `no_rain_11_22` | COMPUTED (script) |
| Feasibility researcher's count | 3,651 days; share of wet days with no rain in the window: 31% (11 AM-11 PM), 39% (10 AM-8 PM), 51% (5-11 PM), 53% (6 PM-1 AM); requiring 1 mm in the window: 48% / 55% / 65% / 64%; May-September, 6 PM-1 AM at 1 mm: 61% | % | Central Park, 2016-2025, all year unless stated | [IEM hourly precipitation](https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py?help); [`computations/kalshi_fit/iem_windows_out.txt`](../../research_notes/Outdoor%20business%20weather%20cover/computations/kalshi_fit/iem_windows_out.txt) | COMPUTED (researcher); file re-read |
| Sensitivity researcher's count | days with 0.10 inch or more: 25% no rain 11am-10pm, 45% none 5-10pm; days with 0.01 inch or more: 33% and 53% | % | Central Park, May-September 2010-2025 | [`computations/hourly_rain.json`](../../research_notes/Outdoor%20business%20weather%20cover/computations/hourly_rain.json) | COMPUTED (researcher); file re-read |
| Iturbide (2026) | 355 season days; 69% (interval 62-75) of payouts on evenings with no loss under the old rule, 60% under the current rule; payout-loss correlation 0.44 and 0.55; no lost evening unpaid | | New York, May-September 2021, 2022, 2025, 2026; loss = 1 mm or more, 18:00-01:00 | [doc 10](10_literature_review.md), Numbers table (from the [replication files](https://github.com/pauliturbide21-blip/kalshi-rain-basis-risk)) | REPO DOC (confirmed there from the CSVs; the paper's text was not read) |

**E. Kalshi's New York contracts: rules, liquidity, cost**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| Settlement station and source | Central Park (CLINYC / KNYC), as reported by The Weather Company; the day runs midnight to midnight in standard time | | New York | [Kalshi API, market KXRAIN-26NOV28-NYC](https://api.elections.kalshi.com/trade-api/v2/markets/KXRAIN-26NOV28-NYC); [Kalshi Help, Weather markets](https://help.kalshi.com/en/articles/13823837-weather-markets) | READ |
| Rain trigger | "strictly greater than 0 inches"; trace and missing values count as 0, so 0.01 inch or more; melted snow counts; trace rule in force since 2026-07-15 | | New York daily rain | same market; [RAINGLOBALPERIOD terms](https://assets.kalshi.com/contract_terms/RAINGLOBALPERIOD.pdf); date from doc 10 | READ; date REPO DOC |
| Temperature ladder | six markets a day: two tails and four 2°F brackets, in all 44 settled events from 2026-10-14 to 2026-11-26 | | KXHIGHNY | [Kalshi API, settled KXHIGHNY markets](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHNY&status=settled) | COMPUTED (researcher) |
| Listing and settlement times | rain lists about 5:10 AM Eastern the day before and settles about 7:30 AM the next morning; temperature lists 10:00 AM Eastern the day before and settles about 7:06 AM | | same 44 days | Kalshi API, settled markets | COMPUTED (researcher) |
| Illustration of day-ahead pricing | a day forecast 80% likely to rain costs about 80 cents per $1 of payout | | New York daily rain | feasibility note, NYC 1 | INFERENCE (an illustration, not an observed price) |
| Daily volume | temperature: median 168,397 contracts across the six bins; rain: median 10,678 (range 636 to 131,565) | contracts a day | 2026-10-14 to 2026-11-26 | same; [`computations/kalshi_fit/nyc_liq_out.txt`](../../research_notes/Outdoor%20business%20weather%20cover/computations/kalshi_fit/nyc_liq_out.txt) | COMPUTED (researcher) |
| Spread and open interest | median spread 1 cent (rain, and temperature bins priced 10 to 90 cents); a two-sided rain quote on 45% of days at noon the day before; median rain open interest 474 contracts at that time | | same | Kalshi API candlesticks | COMPUTED (researcher) |
| Rain frequency and price in that sample | rain on 18% of days (8 of 44); average ask at noon the day before 0.192 | | same | same | COMPUTED (researcher) |
| Payout frequency in longer samples | 35% (hourly record 2013-2026, current rule); 39.8% of 999 settled markets (2021-09 to 2026-11, mostly the old rule); 45.1% (Iturbide, May-September, old rule) | % of days | New York | `nyc_rain_timing.csv`; `nyc_kalshi_contracts.csv`; doc 10 | COMPUTED (script); REPO DOC |
| Order book, next-day rain (market for Sunday 2026-11-29) | bid 0.07, ask 0.09; 410 contracts within 5 cents of the ask, 6 at the ask; 1,296 contracts bid at 7 cents; average price including fee 0.123 / 0.142 / 0.165 / 0.384 / 0.681 for 100 / 500 / 1,000 / 2,500 / 5,000 contracts (so $1,000 of payout cost 16.5 cents per dollar against the 9-cent ask) | $ per $1 of payout | 2026-11-28 19:07 UTC (2:07 PM Eastern, a Saturday) | [Kalshi API order book](https://api.elections.kalshi.com/trade-api/v2/markets/KXRAIN-26NOV29-NYC/orderbook) | COMPUTED (researcher) |
| Cost of $5,000 of rain payout in that book | $3,405 against a fair value near $400 | $ | same snapshot | feasibility note, NYC 2 | INFERENCE |
| Order book, one temperature bin (high 55-56°F, 2026-11-29) | bid 0.43, ask 0.44; 585 contracts within 5 cents; 0.504 average for 1,000 | | same snapshot | Kalshi API order book | COMPUTED (researcher) |
| Size at a sensible price | 410 contracts rested within 5 cents of the ask and 507 within 7 cents; $500 to $1,000 could be bought at an average price, fee included, 5 to 8 cents above the ask | $ | same snapshot | saved book `nyc_books_day.json`; corrected in the 2026-11-29 check | INFERENCE; re-derived from the saved book |
| Ticket sizes compared | suits a $100 to $500 nightly hedge; $2,000 to $5,000 for one evening would be 20% to 50% of a typical day's New York rain volume | | New York | feasibility note, NYC 2 and section 9 | INFERENCE |
| Fee | 0.07 x price x (1 - price), takers only: 0.57 cents at 9 cents (6.4% of premium), 1.72 cents at 44 cents (3.9%) | | all 547 Climate and Weather series | [Kalshi API series catalog](https://api.elections.kalshi.com/trade-api/v2/series?category=Climate%20and%20Weather); formula from [doc 05](05_kalshi_weather_markets.md) | READ (fee type); INFERENCE (cents) |
| Iturbide: pricing | Brier score 0.143 against 0.146 for the NWS forecast; raw loading -7.8% (interval -16.7% to +2.8%); $2.75 (interval 2.14 to 3.60) per $1 of useful payout | | New York, 237 priced days | doc 10, Numbers table | REPO DOC |
| Iturbide: liquidity | median spread $0.10; median open interest 2 contracts at noon the day before; median daily volume 3,227 | | New York, 2021-2026 | doc 10, Numbers table | REPO DOC |
| High outside the four brackets | 9 of 44 events (20%) | | 2026-10-14 to 2026-11-26 | Kalshi API, settled KXHIGHNY markets | COMPUTED (researcher) |
| Position accountability level | $25,000 per strike, per member | $ | daily temperature, daily rain, count contracts | [GLOBALTEMPERATURE terms](https://assets.kalshi.com/contract_terms/GLOBALTEMPERATURE.pdf); RAINGLOBALPERIOD terms | READ |
| Block trades | minimum 25,000 contracts; both parties eligible contract participants | | Kalshi | [Kalshi Help, Block trades, 2026-05-20](https://help.kalshi.com/en/articles/15165864-block-trades) | READ |
| Catalog | 547 Climate and Weather series (458 on 2026-10-29); daily rain in 37 cities | | 2026-11-28 | Kalshi API series catalog; doc 05 | READ; REPO DOC |
| Paid liquidity providers in the "Daily Rain" series | 1 | provider | 2026-11-28 | [doc 35](35_cost_of_capital.md), Numbers table A | REPO DOC |
| Other New York rain listings | weekend rain quoted 0.05 / 0.11; a single-day rain market for 2026-12-31 opened 63 days ahead, quoted 0.28 / 0.48 with 50 contracts a side and volume 0 | | 2026-11-28 | Kalshi API, markets by series | READ |
| Count-of-days contracts: class and listing | certified 2026-11-12, amended 2026-11-25; New York markets opened 2026-11-26; period 1 December 2026 to 1 June 2027; 33 cities each; weekly and monthly terms and linear, power or exponential payouts are permitted | | Kalshi | [PRECIPDAYSSCALAR certification](https://assets.kalshi.com/regulatory/product-certifications/PRECIPDAYSSCALAR.pdf), pp. 1, 11-18; [amendment notice](https://kalshi-public-docs.s3.amazonaws.com/regulatory/notices/PRECIPDAYSSCALAR%20Amendment%20%28for%20posting%29.pdf); [Kalshi API](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXPRECIPNIGHTSWEEKENDS) | READ |
| Count-of-days contracts: New York terms | weekend evenings: Fridays, Saturdays and Sundays with more than 0.01 inch between 5 PM and 10 PM, paying $0 at 7 nights rising to $1 at 16; weekdays: more than 0.01 inch between 9 AM and 5 PM, $0 at 17 days rising to $1 at 29 | | New York | same | READ |
| Count-of-days contracts: books | weekdays: no bids, 1 contract offered at 0.99; weekend evenings: empty book, volume 0 | | 2026-11-28, 19:07 UTC | Kalshi API | READ |
| Temperature count-of-days class | certified 2026-11-13; no listed market seen | | Kalshi | [Kalshi filing with the CFTC, 2026-11-13](https://www.cftc.gov/filings/ptc/ptc11132652359.pdf) | READ |
| Weather-delay contract for outdoor events | certified 2026-07-06; no listed market seen | | Kalshi | [Kalshi filing with the CFTC, 2026-07-06](https://www.cftc.gov/filings/ptc/ptc0706268901.pdf) | READ |
| Snow-day count, New York | 1 December 2026 to 1 April 2027; days with 0.1 inch or more of snow; $0 at 2 days rising to $1 at 19; opened 2026-11-21; quoted 0.372 / 0.373 with 1,600 to 2,600 contracts a side | | New York | [Kalshi API, KXSNOWDAYS](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXSNOWDAYS&status=open) | READ |
| Polymarket weather listings | 311 active weather events, none on daily rain; its New York daily high settles on LaGuardia | | 2026-11-28 | [Polymarket API](https://gamma-api.polymarket.com/events?tag_slug=weather&active=true&closed=false) | COMPUTED (researcher's tally) |
| Businesses hedging on Kalshi | "More than 200 businesses used Kalshi for hedging last month" | | reported 2026-10-02 | [KBTX](https://www.kbtx.com/2026/10/02/small-businesses-use-kalshi-hedge-financial-risks/) | READ (secondary; Kalshi's own claim) |

**F. How well Central Park stands in for the city**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| Distance from the Central Park station | Times Square 2.1; Astoria 2.1; East Village 3.9; Williamsburg 4.8; Financial District 5.7; Downtown Brooklyn 6.4; Flushing 7.9 ("2 to 8") | miles | New York | [NWS station KNYC](https://api.weather.gov/stations/KNYC); OpenStreetMap coordinates | COMPUTED (researcher) |
| Rain days against LaGuardia (4.7 miles) | LaGuardia wet on 92% of Central Park's wet days; occurrence correlation 0.90 all year, 0.87 June-August | | 2006-2025 | [ACIS](https://data.rcc-acis.org/StnData) | COMPUTED (researcher) |
| Rain days against JFK (14.5 miles) | occurrence correlation 0.84 all year, 0.78 June-August | | 2006-2025 | ACIS | COMPUTED (researcher) |
| Daily highs against LaGuardia | within 2°F on 84% of days; in the same 2°F bracket on 41%; correlation 0.995 | | 2006-2025 | ACIS | COMPUTED (researcher) |
| A threshold transfers better than a bracket | "high below 50°F" agrees with LaGuardia at a correlation of 0.89 | | April-May and October-November, 2006-2025 | ACIS | COMPUTED (researcher) |
| Heat | Central Park reached 90°F on 15.9% of summer days, LaGuardia on 23.2% | % of June-August days | 2006-2025 | ACIS | COMPUTED (researcher) |

**G. Law, tax and accounting**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| New York parametric insurance | defined in Insurance Law 1113(a)(34); disclosures in 3416; Assembly Bill A10344 signed 2024-12-13, effective 2025-01-12 | | New York | [Insurance Law 1113](https://www.nysenate.gov/legislation/laws/ISC/1113); [3416](https://www.nysenate.gov/legislation/laws/ISC/3416); [Clark Hill, 2025-01-07](https://www.clarkhill.com/news-events/news/new-york-enacts-parametric-insurance-law/) | READ |
| New York "insurance contract" and "doing an insurance business" | Insurance Law 1101(a)(1) and 1101(b)(1) | | New York | [Insurance Law 1101](https://www.nysenate.gov/legislation/laws/ISC/1101) | READ |
| Regulator opinion on weather derivatives | Office of General Counsel opinion 00-02-05, dated 2000-02-15 (informal) | | New York | [NY DFS](https://www.dfs.ny.gov/insurance/ogco2000/rg000205.htm) | READ by the feasibility researcher; the articles researcher could not open the page |
| Federal rule that a swap is not insurance | 7 U.S.C. 16(h) | | US | [Cornell LII](https://www.law.cornell.edu/uscode/text/7/16) | READ |
| Insurance safe harbor in the swap definition | 17 CFR 1.3, from the 2012 joint CFTC and SEC rule | | US | [Cornell LII](https://www.law.cornell.edu/cfr/text/17/1.3); [CFTC fact sheet](https://www.cftc.gov/sites/default/files/idc/groups/public/@newsroom/documents/file/fd_factsheet_final.pdf) | READ |
| Commodity trading advisor and introducing broker | definitions at 7 U.S.C. 1a(12) and 1a(31); exemptions at 17 CFR 4.14(a)(9) and (a)(10), the second for advice to no more than 15 persons in 12 months | | US | [7 U.S.C. 1a](https://www.law.cornell.edu/uscode/text/7/1a); [17 CFR 4.14](https://www.law.cornell.edu/cfr/text/17/4.14) | READ |
| New York and event contracts | cease-and-desist letter to Kalshi in October 2025; Kalshi sued 2025-10-27; the CFTC and Justice Department sued New York on 2026-04-24 | | New York | [Holland & Knight in Law360, 2026-05-12](https://www.hklaw.com/-/media/files/insights/publications/2026/05/law360_wherethepreemptionfightoverpredictionmarketsstands.pdf); [Bloomberg Law, 2025-10-27](https://news.bloomberglaw.com/securities-law/kalshi-sues-new-york-over-sports-event-contract-gaming-crackdown) | READ (secondary) |
| Appeals-court split on sports contracts | Third Circuit for Kalshi, 2-1, 2026-04-06; Ninth Circuit for Nevada, 2026-08-28; Sixth Circuit for Ohio and Tennessee, 2026-09-25 | | US | [Pillsbury, 2026-09-24](https://www.pillsburylaw.com/en/news-and-insights/indian-gaming-prediction-markets-circuit-split.html); articles note, Key Question 4 | READ (secondary) for the Third and Ninth; the Sixth Circuit ruling is from search summaries, UNVERIFIED (snippet) |
| Supreme Court petition | No. 26-299; Kalshi's response due 2026-12-07 after an extension granted 2026-10-30 | | US | [Supreme Court docket 26-299](https://www.supremecourt.gov/search.aspx?filename=/docket/docketfiles/html/public/26-299.html) | READ |
| Tax hedging rule; IRS position | 26 CFR 1.1221-2 covers price, interest-rate and currency risk; "the IRS has not yet provided definitive classification guidance" on event contracts | | US | [Cornell LII](https://www.law.cornell.edu/cfr/text/26/1.1221-2); [KPMG, 2026](https://kpmg.com/kpmg-us/content/dam/kpmg/pdf/2026/event-based-contract-reporting.pdf), pp. 3-4 | READ |
| Accounting scope exception | ASC 815-10-15-59 exempts weather contracts "that are not exchange-traded" | | US GAAP | [IFRS Foundation staff paper, October 2024](https://www.ifrs.org/content/dam/ifrs/meetings/2024/october/fasb-iasb/ap36-dsr.pdf) | READ (lead-in text only, as reproduced in a staff paper) |
| Blanket | launched August 2026; "no money moving through that application" | | US | [Fortune, 2026-08-07](https://fortune.com/2026/08/07/exclusive-kalshi-blanket-small-business-hedge-hypergamblification/) | READ (secondary) |

**H. The two articles and the trades behind them**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| A1: publication | Insurance Business, by Kiernan Green, 2026-11-09; one person quoted | | US | [A1](https://www.insurancebusinessmag.com/us/news/catastrophe/is-a-kalshistyle-weather-contract-insurance-look-to-insurable-interest-596536.aspx) | READ |
| A1: its weather example | a contract paying when "a snowstorm shuts 20% of businesses in its area" (hypothetical) | | | A1 | READ |
| A1: court deadline as printed | "Kalshi's response is due November 9"; the deadline had moved to 2026-12-07 on 2026-10-30 | | | A1; Supreme Court docket 26-299 | READ |
| A2: publication | Jay Schulman's personal blog, displayed date 2026-10-19; the site's feed lists posts dated as late as 2026-12-14 | | US | [A2](https://jayschulman.com/blog/prediction-markets-as-insurance-the-kalshi-hedge); [feed](https://jayschulman.com/rss.xml) | READ |
| A2: the one hedge | 3 million contracts at 0.4 cents = $12,000 for a $3 million payout if more than half of JFK's flights were cancelled on 2026-10-21; "priced in public at 250-to-1" | | Kalshi | A2; [NEXTPredict press release, 2026-07-28](https://nextpredict.io/market-news/industry/nextpredict-executes-first-ever-conference-hedge-through-kalshi/); [CryptoBriefing, 2026-10-12](https://cryptobriefing.com/nextpredict-hedges-conference-flight-cancellations-kalshi/) | READ (party's own disclosure and press) |
| How that trade was done | contract self-certified 2026-07-14 and listed "on a custom basis"; a block trade on or around 2026-07-27, announced 2026-07-28; available to about 1,000 institutional users at launch | | Kalshi | [Kalshi filing with the CFTC, 2026-07-14](https://www.cftc.gov/filings/ptc/ptc0714269602.pdf); [Fortune, 2026-07-27](https://fortune.com/2026/07/27/kalshi-tiptoes-back-into-canceled-flight-markets-with-jfk-airport-wager/); CryptoBriefing | READ |
| Public price the next day | 2.9 cents, about seven times the block price; less than $30,000 traded by other users | | 2026-07-29 | [Gaming America, 2026-07-29](https://gamingamerica.com/news/1091577/flight-cancellation-markets-kalshi-institutional-hedge-publicity-stunt) | READ (secondary); the multiple is INFERENCE |
| Implied probability of the A2 trade | 0.4% | | | 0.4 cents per $1 | INFERENCE |
| Coaching-bonus hedge (linked from A1) | buyer paid $662,050 for a $3 million payout; counterparty put up $2,337,950; two earlier hedges priced at 6% against 12% to 13% and 2% against 7% to 8% in the reinsurance market | | Kalshi, August 2026 | [Insurance Business, 2026-09-07](https://www.insurancebusinessmag.com/us/news/breaking-news/prediction-markets-are-becoming-a-cheaper-reinsurance-alternative-for-sports-bonus-risk-588946.aspx) | READ (secondary; the buyer is not named) |

**I. Farm-case comparators and the cost of locked collateral (from project docs)**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| PRF subsidy | 51 to 59 | % of premium | US | [00_OVERVIEW.md](../00_OVERVIEW.md), headline finding 1 | REPO DOC |
| Cost per $1 of expected payout | PRF 0.61 after subsidy; Kalshi hedge 1.09 | $ | 11 farms | [doc 09](../analysis/09_payout_comparison.md) | REPO DOC |
| Station-to-farm distance | about 30 to 55 (the study-site table lists 29 to 55) | miles | seven PRF sites | [AGENTS.md](../../AGENTS.md); 00_OVERVIEW.md, study sites | REPO DOC |
| Station against farm-grid rainfall | correlation 0.74 to 0.89 | | 24-58 miles apart | [doc 07](../analysis/07_geographic_basis_risk.md) | REPO DOC |
| Depth in the farm case | Dallas's November 2026 book held about $436 of drought payout; all 11 farms can fill 20% of their hedge at a sensible price | | 2026-10-29 and 2026-11-02 | doc 05; [doc 12](../analysis/12_post_rewards_liquidity.md) | REPO DOC |
| PRF Companion fit | holdout HE 0.61; 0.67 falling to 0.18 when capped at the saved book's depth | HE against a rain-index payout | 11 farms | [doc 21](../analysis/21_prf_companion.md); [doc 22](../analysis/22_making_it_better.md) | REPO DOC |
| Seller's lock-up load, monthly roll | 0.6% to 0.9% of fair premium at required returns of 8% to 10%, with Kalshi's 3.50% interest; 0.63% at 8% for 31.6 days | % of fair premium | PRF Companion book | [doc 35](35_cost_of_capital.md) | REPO DOC |
| Seller's lock-up load, six-month column | 5.1% at an expected payout of 0.30 per $1; 19.6% at 0.10; 9.0% and 34.6% with no interest; lock-up 187 days for the count contracts | % of fair premium, 8% required return | generic grid | doc 35, Detail 6 | REPO DOC (an illustration; the count contracts were not run through doc 35's model) |
| Lock-up of a daily contract; implied load | about 2 days from listing to settlement; about 0.04% of fair premium | | New York daily rain | listing and settlement times above; 0.63% x 2 / 31.6 | INFERENCE by this document, using doc 35's proportionality |

## Detail

### 1. A business can buy hourly rain insurance today, at roughly 2% to 12% of the limit, but nothing built for a patio

**Who sells it.** A New York restaurant can buy rain cover for chosen hours today. It is insurance,
and it was built for fairs, festivals and golf. Vortex sells it online with no agent, on the paper
of Mitsui Sumitomo Insurance USA (admitted in all 50 states, AM Best A+). The buyer enters an
address, dates, hours and "revenue to insure", and the policy pays when recorded rain reaches a
chosen threshold in those hours, whether or not the event is cancelled
([Insurance Journal](https://www.insurancejournal.com/news/national/2025/08/18/836055.htm);
[PR Newswire](https://www.prnewswire.com/news-releases/new-guest-checkout-means-direct-access-to-supplemental-hurricane-and-hourly-rain-insurance-302153096.html)).
Its RainSure product, launched in August 2025, pays for each 0.01 inch up to a cap of 0.25, 0.5 or
1 inch. Tokio Marine HCC gives 0.2 inch between 4:00 and 9:00 p.m. as an example trigger, mails a
check within three business days and says rain cover "can cost as little as $150"
([TMHCC](https://www.tmhcc.com/en-us/products/event-weather)). Beazley's Weather Guard is quoted
through brokers and draws on over 4,400 stations; Eventsured offers thresholds from 0.10 to 1.0 inch
in buyer-chosen hours. None of these pages names restaurants. Several differently worded searches
found no US product, pilot or software integration built for a restaurant patio or a shop, including
nothing embedded in Toast, Square, OpenTable or Resy. That is absence of evidence from a limited
search: the restaurant trade press was not searched directly.

**What the incumbents settle on.** Vortex's 2020 quote portal settled on gridded rainfall in a
2.5-mile box around the insured address
([Reinsurance News](https://www.reinsurancene.ws/vortex-develops-online-portal-for-parametric-rain-quotes/)),
and Vortex and Beazley use a third-party verifier. So the existing insurance product already has
the three features the Kalshi daily contract lacks: the customer's own location, the customer's own
hours, and a rain amount. Policy wordings were not obtained, so exact trigger definitions are
confirmed only for Vortex's 2020 description.

**What it costs.** Nobody publishes a rate card. The examples the products researcher could verify
run from 1.9% to 12.4% of the maximum payout. The 0.25-inch covers sit at 8% to 12% of the limit
and the 0.33 to 0.5-inch covers at 2% to 7%, and a patio is hurt by lighter rain, so its price
point is the expensive end (researcher's inference). All of the verified examples are old
(WeatherBill, 2007-2009) or undated (Eventsured, where the percentages assume the $50,000 in each
case study is the policy limit). A broker's rule of thumb of 2% to 10% for a one-day event is from
a search summary and unverified. The researcher's inference is that the published floor prices,
$150 at Tokio Marine HCC and $250 for Vortex's hurricane product (unverified), would bind on
single-evening purchases, and that covering a season of patio evenings would mean many single-date
policies or a negotiated seasonal structure.

**The loading.** The only glimpse of premium against expected payout is a risk-report screenshot in
WeatherBill's 2009 white paper: $11,887.21 of premium against a mean payout of $3,877.00, or 3.07
times ([white paper, p. 12](https://www.climate.com/assets/WBWhiteLabelWhitePaper.pdf)). It is a
demo account, not audited results, and it is weak evidence. If it is anywhere near typical, small
weather insurance carries a far heavier load than Kalshi's daily rain contract, which section 5
shows is priced close to its payout frequency.

**The product that has scale is sold to the guest, not the venue.** Sensible Weather and
WeatherPromise sell a weather guarantee to travelers at checkout for 3% to 8% of the vacation cost
([Frommer's](https://www.frommers.com/tips/money-and-currency/weather-insurance-guarantees-sunny-days-or-your-money-back-but-is-it-worth-the-cost/)).
Sensible Weather is reported at over one million guarantees across 8,000 locations, with attach
rates of about 30% to 50%; both figures are from search summaries and unverified. The products
researcher's inference is that this works because a prepaid booking exists at checkout. A restaurant
has walk-ins and free-to-cancel reservations, so there is nothing prepaid to guarantee.

**History says demand and distribution, not product design, were the binding constraints.**
WeatherBill offered instant, customizable weather contracts to small businesses from January 2007,
in sizes down to $1. Buyers had to certify a net worth of at least $1 million because the contracts
were off-exchange derivatives
([TechCrunch](https://techcrunch.com/2007/01/02/use-weatherbill-to-bet-on-the-weather/);
[Wired](https://wirednews.pages.dev/2008/08/doing-something-about-the-weather-financially-at-least)).
A secondary account drawing on the founder's talks says cold-called prospects did not buy, each
industry needed its own pitch, and by late 2009 the company was nearly out of money. It survived by
choosing one segment (corn and soybean farmers), moving to insurance paper and replacing about 400
stations with 14,000 grid cells
([Full Stack Researcher](https://fullstackresearcher.substack.com/p/deconstructing-a-successful-startup-pivot)).
The researcher reads four separate failure causes in that record: weak demand, a costly
industry-by-industry sale, the derivative form, and coarse stations. A Kalshi contract removes the
net-worth test and, in New York, most of the station problem. It does nothing for the first two,
and it is still not insurance paper. Outside the US the notes found scattered products and no
take-up figures; the clearest precedent, small standardized weather contracts sold through Japanese
regional bank branches in the early 2000s, comes from paywalled sources seen only as search
summaries.

**Why ordinary policies do not respond, and whether owners want more cover.** Business-interruption
insurance pays only when operations stop because of direct physical loss or damage, so a rainy slow
day is not covered. This is cited from trade and case-law summaries; the policy form itself was not
read. No survey of restaurant or shop owners on rain-revenue cover was found. Indirect evidence
points to weak demand for anything extra: 38% of surveyed restaurant owners reported no business
insurance at all, and 66% of small businesses had no business-interruption cover in 2015 (both
vendor surveys). Underwriters quoted in
[Risk & Insurance](https://riskandinsurance.com/betting-on-the-weather/) describe weather buyers as
"a minority" who "often buy cover only after a damaging loss".

### 2. Published studies: ordinary rain is a single-digit day, and storms, snow and outdoor seating are the large ones

No peer-reviewed US study reports the percent of daily restaurant sales lost on a rain day, and
none isolates patio revenue. The notes hold three kinds of rain-day evidence that look alike and
are measured differently. They are set side by side here, not averaged.

| Source | What is measured | Light rain | A rain day | Heavy rain | Tag |
|---|---|---|---|---|---|
| Foursquare and AccuWeather, 2018 | Restaurant visits from a phone panel; New York, Chicago, Atlanta | -1.6% | medium-to-heavy -7.4% | over 0.5 inch: up to -11% (winter), -10% (summer), -1% (fall) | vendor data, read |
| Same data, New York only (trade write-up) | same | +2% | | -13% | vendor data, snippet, unverified |
| Roth Tran (2023) | Daily sales at over 100 stores of one apparel and sporting-goods brand | median wet day (0.09 inch): -0.16% | | worst 2% of weather days: about -40% of a day's sales, net after three weeks | peer-reviewed, read |
| Team data pass, OpenTable all channels | Covers at New York reservation restaurants, against a same-weekday local baseline | 0.01-0.09 inch: -0.8% [-2.8, +1.3] | -4.7% [-6.1, -3.3] | 0.5 inch or more: -8.7% [-11.6, -5.8]; 1 inch or more: -13.5% [-18.0, -9.0] | team script |
| Team data pass, outdoor seating only | The same covers while indoor dining was banned | | -13.3% [-24.0, -2.6]; summer 2020: -20.4% [-28.2, -12.7] | 0.5 inch or more, summer 2020: -36.3% [-47.9, -24.6] | team script |
| Team data pass, card spending | Dollars spent by New York cardholders on food and accommodation | | -1.0% [-3.1, +1.0] | 0.5 inch or more: -2.1% [-5.4, +1.2] | team script |

**Which figure this report relies on, and why.** For New York restaurants in general it relies on
the team's OpenTable all-channels figures. They are local and daily, they carry intervals, and they
can be reproduced from a committed script. They also agree with the vendor ordering (light rain near
zero, heavy rain about -10%), which is some reassurance about a vendor dataset with no stated panel
size. For patio exposure it relies on the outdoor-only spells, because nothing else measures it;
section 3 gives the caveats. For street-level shops it relies on Roth Tran, the only peer-reviewed
source, with one caution: its figures are a three-week net effect on a combined weather index for
one apparel brand. They are not a same-day rain effect and should not be read against the restaurant
rows. The card-spending row is the only one in dollars and the only one where rain is not
detectable. That is a real disagreement between proxies, not noise to be averaged away. The series
counts spending by where the cardholder lives, so it mixes dine-in with delivery, online orders and
spending outside the city.

**Shops.** For retail the published evidence says ordinary rain barely matters and extreme days
matter a great deal, with street and strip-mall stores more sensitive than enclosed-mall stores and
no recovery of bad-weather losses within three weeks
([Roth Tran](https://www.frbsf.org/wp-content/uploads/wp2022-02.pdf)). The team's card series for
retail excluding grocery shows -0.3% [-2.4, +1.8] on a rain day; it includes online purchases. A
contract that pays on any measurable rain is aimed at the wrong days for a shop.

**Storms, snow and cold.** The large days are winter days. Fiserv's small-business sales index put
New York restaurant sales at -48.3% on the Sunday of Winter Storm Fern (2026-01-25) and -45.7% on
the Monday, against the same weekday a year earlier (vendor data). The team's series agree in direction: section 3 has the figures.

**Temperature.** Published effect sizes for temperature are thin. The Foursquare study gives
directions without percentages. The one restaurant-sales study that names temperature as "the
number one factor" used 47 days of data from one hotel restaurant in Central Florida, most of whose
diners were hotel guests, and should not be generalized.

**Outdoor seating.** Vendor surveys say 65% of operators offered outdoor dining in September 2021
and more than 81% of full-service operators in late 2025, with the patio at about 20% of sales on
average; 35% of those offering it in 2021 said it was more than 40% of daily sales. New York had
issued 2,314 outdoor dining licences by 2026-08-20
([NYC Comptroller](https://comptroller.nyc.gov/reports/investigation-of-processing-times-in-dots-dining-out-nyc-program/)),
far below the pandemic peak, for which press sources disagree (more than 12,000 participants, or
about 6,000 to 8,000 active). Licence counts cover public sidewalk and roadway seating only; private
patios, rooftops and courtyards are not counted anywhere the researcher found.

**Size in dollars (all inference).** The sensitivity researcher's example is a restaurant with $1.5
million of annual sales, about $4,100 a day, earning $42,000 before tax at the 2.8% median
full-service margin (1.1% for full-service restaurants under $2 million, from a snippet). If a patio
worth 20% of sales is fully lost on a wet day, that is $820 of sales, or $1,640 if the patio is 40%
of sales. The average number of wet days is already in a normal year; the risk worth covering is the
deviation. Central Park averages 34.5 days with 0.10 inch or more in May to September, with a
year-to-year standard deviation of 6.8 days. On the researcher's assumption that 60% of lost sales
is lost profit, a one-standard-deviation wet season costs about $1,700 to $6,700, or 4% to 16% of
that $42,000. Summer rain is therefore a noticeable but not existential swing for an ordinary
restaurant. It matters for patio-heavy venues with thin margins and little cash; the median small
restaurant holds 16 days of cash buffer.

**Are lost sales made up later?** The notes disagree. Published evidence says mostly not: Federal
Reserve card data on Hurricane Matthew found restaurants down a net 4.1% for the month with "no
pre-storm ramp-up and no quick post-storm make-up"
([FEDS Notes](https://www.federalreserve.gov/econresdata/notes/feds-notes/2016/effect-of-hurricane-matthew-on-consumer-spending-20161202.html)),
and Roth Tran finds bad-weather retail losses are not offset. The team's New York data cannot settle
it for ordinary rain days: covers recover +0.9% [-2.0, +3.8] over the next three days, and the
four-day net of -3.5% [-7.3, +0.3] rejects neither full recovery nor none. In the outdoor-only
spells the next three days recover +24.8% [+11.4, +38.2] and the four-day net is +6.8%
[-13.2, +26.9]. This document read those two figures from `nyc_effects.csv`; they are not in the
data-pass note's headline list and rest on 34 rain days in a pandemic. If outdoor diners simply came
back on the next dry day, a per-day payout would over-compensate. This is one of the questions only
venue data can answer.

### 3. The team's own data: about -5% of covers on a rain day, about -20% on summer 2020 rain days when seating was outdoor only

Method, assumptions and all tables are in [doc 37](../analysis/37_nyc_weather_activity.md). The
script is [`scripts/run_nyc_weather_activity.py`](../../scripts/run_nyc_weather_activity.py), the
results are in `data/processed/nyc_*.csv`, and two figures are in `docs/figures/`
([rain effect by series](../figures/nyc_rain_effect_by_series.png),
[hedge effectiveness](../figures/nyc_hedge_effectiveness.png)).

**What the series are.** Daily restaurant and shop sales in New York are not public. The data pass
uses 11 series from 8 public sources, measured against Central Park weather. Every one is a proxy
for business activity. None is sales.

| Series | What it counts | Why it is not sales |
|---|---|---|
| Card spending, food and accommodation; retail excluding grocery (2020-06-22 to 2022-06-05) | Dollars spent by New York cardholders | Published as a 7-day average; counted by cardholder home, so it includes delivery, online and out-of-city spending; pandemic period. It is spending by New Yorkers, not the takings of New York venues |
| OpenTable seated diners, all channels (2021-07 to 2023) | Covers at reservation restaurants, including phone and walk-in | Covers, not checks; mostly full-service and mostly indoor seats |
| OpenTable, indoor dining banned (2020-06-22 to 09-29 and 2020-12-14 to 2021-02-11) | The same covers when only outdoor seating was legal | A pandemic, with covers far below normal |
| OpenTable, online reservations only (from 2024) | Covers from online reservations | Leaves out walk-ins |
| Google mobility, retail and recreation | Visits to restaurants, shops, museums and similar | Visits, not spending; pandemic period |
| Evening subway entries at 13 station complexes in dining districts | People entering the subway from 18:00 | People, not customers |
| Brooklyn Bridge pedestrians, NYC Ferry, citywide subway, bridge bike counts | People out and about | Far from a till |

**Headline results.**

- **Rain occurrence is a single-digit day for covers.** OpenTable all channels (722 usable days, 239
  rain days): -4.7% [-6.1, -3.3] on a rain day, -5.6% in April to October and -6.2% on
  April-October weekends. Google mobility visits fall -4.5% [-5.3, -3.8].
- **Amount and timing matter more than occurrence.** Light rain (0.01 to 0.09 inch) is -0.8%; 0.5
  inch or more is -8.7%. A rain day with rain between 11:00 and 22:00 is -6.6% [-8.2, -5.0]; a rain
  day whose rain all fell outside those hours is +0.1% [-1.8, +2.1].
- **Outdoor-only seating made the effect several times larger, on thin evidence.** While indoor
  dining was banned:
  -13.3% on a rain day, -20.4% in summer 2020 and -36.3% at 0.5 inch or more in that summer; days of
  90°F or more were -20.3% [-39.7, -1.0] against days in the 70s. This is the closest public
  evidence on patio exposure and it is weak: 110 usable days and 36 rain days in a pandemic. The
  2026-11-29 check adds that a third of the summer rain days fell in the first four weeks of
  reopening, two heavy-rain days were tropical storms, and with small-sample critical values the
  all-days figure of -13.3% is no longer distinguishable from zero. Read the sign and rough size,
  not the interval or a ratio to the all-channels effect.
- **Reserved covers hardly react.** Online-reservation covers from 2024: -1.2% [-3.3, +1.0]. Read
  with the all-channels figure, the weather-sensitive part looks like walk-ins. That is the
  researcher's inference from OpenTable's change of method, not a controlled comparison.
- **In dollars, rain is not detectable and snow is.** Card spending on food and accommodation: rain
  day -1.0% [-3.1, +1.0]; snow day -6.8% [-13.5, -0.1] on 16 snow days. Covers fall -13.8%
  [-21.8, -5.9] on a snow day (11 days) and -7.1% [-12.7, -1.4] on a freezing day (14 days).
- **The listed rain contract is a weak hedge of covers.** HE 0.063 [0.039, 0.094] on all days,
  0.097 [0.059, 0.134] in April to October and 0.096 [0.023, 0.147] on weekends, before price, fees
  and depth. Against online-only covers it is -0.003, scored leave-one-quarter-out.
- **The listed temperature ladder hedges nothing.** HE -0.015 [-0.036, 0.006] over 284 days, not
  distinguishable from zero.
- **A contract on rain amount is not detectably better on this series.** A hypothetical contract
  paying by amount bin (five rain bins and four snowfall bins) has HE 0.071 [0.034, 0.121] against
  0.063 [0.039, 0.094] for the listed yes/no contract, and on weekends it does worse. An earlier
  comparison of "shares of the weather-driven part" (69% against 24%) is withdrawn: that score
  favours the amount contract by construction (doc 39). Kalshi's whole-day markets have no amount
  strike; the point-settled class listed from 2026-11-20 does (doc 40).
- **Over a month the weather-driven swing is small.** Using the daily model with every month of
  weather since 1991, weather moves a month's covers by 0.99% (one standard deviation) over all
  months and 0.77% in April to October.

**How to read the hedge numbers next to the farm numbers.** The farm project's HE (0.61 for the PRF
Companion) is measured against a rain-index payout, a target that is entirely weather. Here the
target is the activity proxy itself, and all weather terms together predict only 10.7% of it out of
sample (10.4% in April to October). The like-for-like figure is the share of the weather-driven part
that the rain contract captures: 23.7% all year and 36.7% in April to October. Two cautions run in
opposite directions. The OpenTable series is a ratio to a base-year day, so the reported HE could
understate the hedge of today's covers by a factor of about two. And the test ignores price, fees
and depth entirely. The data-pass note's rough cost line is $1.07 to $1.17 paid per $1 of expected
payout.

**What was not tested.** No hedge test was run on the outdoor-only spells or the card series, so
the place where the exposure is largest has no hedge result. Three or four years of data make
leave-one-year-out a weak out-of-sample test. Central Park weather stands for the whole city.

### 4. A third to a half of rain-day payouts land on days with dry service hours

The daily rain contract pays on any measurable precipitation between midnight and midnight. A
business cares about rain while it is open. Four counts of how often those differ appear in the
notes. They use different periods, seasons, hour windows and rain thresholds, so they are set side
by side.

| Who | Period and season | "Rain day" means | Share of rain days with no rain in the window |
|---|---|---|---|
| Team script (`nyc_rain_timing.csv`) | 2013-2026, all year, 4,981 days | the listed rule: 0.01 inch or more, trace = no rain | 11:00-22:00: 35%; 17:00-22:00: 55%; under 1 mm in 18:00-01:00: 63% |
| Team script, old rule | same | trace also pays (the rule before 2026-07-15) | 48%; 64%; 70% |
| Team script, May-September | same years | the listed rule | 34%; 53%; 60% |
| Feasibility researcher | 2016-2025, all year, 3,651 days | hourly totals sum to 0.01 inch or more | 11 AM-11 PM: 31%; 10 AM-8 PM: 39%; 5-11 PM: 51%; 6 PM-1 AM: 53% (under 1 mm in the window: 48%; 55%; 65%; 64%) |
| Sensitivity researcher | 2010-2025, May-September | daily total 0.10 inch or more | 11am-10pm: 25%; 5-10pm: 45% (with 0.01 inch or more: 33%; 53%) |
| Iturbide (2026) | 2021, 2022, 2025, 2026, May-September, 355 days | the contract paid | evening with under 1 mm, 18:00-01:00: 69% under the old rule, 60% under the current rule |

**Which figure this report relies on, and why.** The first row. It has the longest record, applies
the rule the listed contract uses now, and is in a committed CSV. The other counts agree with it
within a few points once the window and threshold are matched. The feasibility researcher's 31% for
11 AM to 11 PM is consistent with 35% for 11:00 to 22:00, given the extra hour and the shorter
period. The sensitivity researcher's lower 25% uses a 0.10-inch day, which drops the lightest days. For an evening-only
venue, three counts land on the same number for May to September under the current rule: 60% (team
script), 61% (feasibility researcher) and 60% (Iturbide). Iturbide's headline 69% belongs to the
old rule, which paid on a trace. The reverse error is zero by construction: any rain in business
hours makes the day a payout day.

**What it means.** About a third of payouts miss a lunch-and-dinner business entirely, and more
than half miss a dinner-only one. Across all payout days only 49% of the rain volume falls between
11:00 and 22:00, and the average payout day has 2.4 wet hours out of those 11. Section 3
shows why this matters for trade and not only for meteorology: covers fall when the rain is in
service hours and do not fall when it is outside them. A higher strike does not fix the clock. A
0.25-inch daily strike would still pay on dry service hours 18% of the time and would miss 45% of
the days with rain in service hours. The fix is a window, which is how insurers already write the
cover (section 1) and what Kalshi's new count contracts do (section 6).

### 5. Kalshi's New York contracts are close, cheap and fairly priced, but small, one day ahead and the wrong shape

**What they settle on.** Both contracts settle on Central Park as published by The Weather Company,
for a day that runs midnight to midnight in standard time. The rain market is one yes/no question,
"strictly greater than 0 inches", with trace counted as zero since 2026-07-15. Melted snow counts,
so the "rain" contract pays on snow days. The temperature market is six bins: four brackets 2°F wide
and two open tails. Rain lists at about 5:10 AM Eastern the day before and temperature at 10:00 AM
the day before; both settle the next morning. Nothing in either series is listed further ahead
([Kalshi API](https://api.elections.kalshi.com/trade-api/v2/markets/KXRAIN-26NOV28-NYC), feasibility
researcher's pull of 44 settled days).

**Place: distance is not the problem in New York.** The dining districts are 2.1 to 7.9 miles from
the gauge. Against LaGuardia, 4.7 miles away, rain-day occurrence correlates 0.90 over the year and
0.87 in June to August, and LaGuardia is wet on 92% of Central Park's wet days. JFK, 14.5 miles
away, correlates 0.84 (0.78 in summer). Daily highs are within 2°F of LaGuardia's on 84% of days and
correlate 0.995. Two cautions on temperature. A single 2°F bracket does not transfer (the same
bracket on only 41% of days), though a threshold such as "high below 50°F" does (correlation 0.89).
And Central Park runs cool in summer: it reached 90°F on 15.9% of summer days against 23.2% at
LaGuardia, so a heat trigger on Central Park under-pays a hotter neighbourhood. No long-record
official station exists in Brooklyn or Midtown, so the districts themselves are inferred from
airports.

**Price: fees and spread are low, and the price looks fair.** The taker fee is 0.07 x price x
(1 - price), which is 0.57 cents at a 9-cent price. The median quoted spread was 1 cent on New York
rain and on contested temperature bins over the 44 days, although a two-sided rain quote existed on
only 45% of days at noon the day before. The average rain ask at that time was 0.192 against an 18%
rain rate. Iturbide's longer sample gives the same reading: a Brier score of 0.143 against 0.146 for
the NWS forecast and a raw loading of -7.8% with an interval that includes zero
([doc 10](10_literature_review.md)). His liquidity figures (median spread $0.10, median open
interest 2 contracts) describe 2021-2026 and are out of date; the market is far more active now.
Doc 35 records one paid liquidity provider in Kalshi's "Daily Rain" series, so today's tight spread
may depend on that payment.

**Size: about $400 to $500 of payout within 5 to 7 cents of the quote.** By resting size the saved
book held 410 contracts within 5 cents of the ask and 507 within 7 cents; $500 to $1,000 could be
bought at an average price, fee included, 5 to 8 cents above the ask. Volume is real (a median 10,678 rain
contracts and 168,397 temperature contracts a day), but trade sizes are retail and the resting size
is small. In the one daytime snapshot, taken at 2:07 PM Eastern on Saturday 2026-11-28 for the next
day's rain:

| Contracts bought (YES, as taker, fee included) | 100 | 500 | 1,000 | 2,500 | 5,000 |
|---|---|---|---|---|---|
| Average price per $1 of payout (quote: 0.07 bid, 0.09 ask) | 0.123 | 0.142 | 0.165 | 0.384 | 0.681 |

Only 6 contracts were offered at the ask and 410 within 5 cents of it, while 1,296 were bid at 7
cents. A hedger who wants rain cover is on the crowded side of the book. $5,000 of payout would have
cost $3,405 against a fair value near $400. The researcher's reading is that Kalshi suits a business
testing a $100 to $500 nightly hedge and not one protecting a Saturday: $2,000 to $5,000 of cover
for one evening would be 20% to 50% of a typical day's New York rain volume. The $25,000 per-strike
accountability level is far above anything the book can fill, and block trades (25,000 contracts,
both sides eligible contract participants) are out of reach for a small business. This is one
snapshot on a dry late-November Saturday. There is no book for a contested New York rain day or for
the outdoor-dining season.

**Horizon: the price already holds the forecast.** Because both contracts list the day before, the
buyer pays the forecast probability. When rain is 80% likely tomorrow the cover costs about 80 cents
per dollar, so the contract insures the gap between forecast and outcome, not the weather. The
data-pass note estimates that the day-ahead price resolves about 42% of rain-day variance before a
buyer can act (arithmetic on doc 10's figures, not script output). For temperature the effect is
close to total: the ladder's centre correlates 0.984 with the realised high, the high lands 3.1°F
from the centre while it sits 8.2°F from the seasonal normal, and 85% of the anomaly is already in
the ladder when the market opens. A tail market pays on 16.6% of days in the long sample, and on 9
of the 44 recent events. A business cannot choose "below 55°F"; the only strikes are the edges of a
ladder that Kalshi re-centres each day.

**Cost per useful dollar: two figures, two definitions.** Iturbide's $2.75 is premium plus fee per
dollar of payout that lands on an evening with 1 mm or more of rain between 18:00 and 01:00, at
observed prices, mostly under the old trace rule. The data pass's $1.66 to $1.81 is an estimate
per dollar landing on a day when OpenTable covers were below baseline, built from settlement
frequencies. They are not comparable. Both say the same thing in different units: a buyer pays
close to a fair price for the payout, and a large share of it lands where it is no use. How large
depends on the business's hours and on how a bad day is defined: about a third to two thirds by the
rain-timing counts in section 4. By the activity measure, covers were at or above baseline on 36%
of payout days, against about half of all days, so a payout day is only modestly more likely than
an ordinary day to be a bad one.

**Payout frequency also differs by sample.** The contract paid on 18% of the 44 autumn days sampled,
on 35% of days in the 2013-2026 hourly record under the current rule, on 39.8% of the 999 settled
markets since 2021 (most under the old rule) and on 45.1% of Iturbide's summer days (old rule). The
35% is the figure for the contract as listed now.

**Other listings and other venues.** Kalshi's catalog grew from 458 to 547 weather series in a
month and lists daily rain in 37 cities. Longer-dated New York rain markets exist and barely trade:
a single-day market for 2026-12-31 opened 63 days ahead and showed a quote of 0.28 / 0.48 for 50
contracts a side with no volume. Polymarket listed 311 weather events and none on daily rain, and
its New York temperature market settles on LaGuardia. For a New York business Kalshi is the only
venue with a daily rain contract.

### 6. The season-long count contracts answer the hours problem on paper and had not traded

**What is known.** Kalshi certified a new class on 2026-11-12 (amended 2026-11-25) that asks how
many days in a period had precipitation above a value within "a window of whole hours in local
time"
([certification](https://assets.kalshi.com/regulatory/product-certifications/PRECIPDAYSSCALAR.pdf)).
Two New York markets opened on 2026-11-26, both running from 1 December 2026 to 1 June 2027:

| Contract | Counts | Pays |
|---|---|---|
| Weekend evenings (KXPRECIPNIGHTSWEEKENDS) | Fridays, Saturdays and Sundays with more than 0.01 inch between 5 PM and 10 PM | $0 at 7 nights, rising in a straight line to $1 at 16 |
| Weekday business hours (KXPRECIPDAYSWEEKDAYS) | Weekdays with more than 0.01 inch between 9 AM and 5 PM | $0 at 17 days, rising to $1 at 29 |

They settle on The Weather Company's hourly observations, are listed in 33 cities each, and carry
the same $25,000 accountability level. The class permits weekly and monthly terms and linear, power
or exponential payouts, which overlaps the payout shapes the project studied in docs 23-24. A
matching class for counts of hot or cold days was certified on 2026-11-13, and a weather-delay
contract for outdoor events on 2026-07-06; no listed market from either was seen.

**Why they matter.** They are the first Kalshi weather contracts shaped like a business. They fix
the clock problem of section 4 directly. They also change the horizon from one day to six months,
so the buyer is no longer paying tomorrow's forecast. And they pay on a wet season, not a wet night,
which is the risk section 2 says is worth covering: the deviation in the count of wet days, not the
average.

**What is not known.**

- **Whether anyone will quote them.** Two days after listing the weekday book had no bids and one
  contract offered at 0.99, and the weekend-evening book was empty with no volume. The New York
  snow-day count, listed five days earlier, was quoted 0.372 / 0.373 with 1,600 to 2,600 contracts
  a side. That contrast may reflect a liquidity reward; the incentive programme was not checked.
- **Their fair value.** Nobody has computed the historical distribution of these counts. The team's
  hourly Central Park record (2013 on) can do it.
- **Whether a summer version will be listed.** The first period ends on 1 June and misses most of
  April to October, when the rain effect on covers and the hedge fit are strongest.
- **Whether the trigger is the right one.** The window is right, but the amount is still any rain
  above 0.01 inch, and light rain shows no effect on covers (-0.8%, not distinguishable from zero).
- **Whether the count moves with anyone's sales.** For the average reservation restaurant the
  weather-driven month is 0.77% of covers in April to October, a small quantity to insure. In the
  team's monthly model a strip of daily rain contracts, which is a count of rain days, tracks 45.0%
  of that part in April to October and 16.7% over all months. For an outdoor-heavy venue the quantity
  is unmeasured.
- **What a seller would charge to lock cash for six months.** See section 7.

### 7. Locked collateral: negligible for a one-day contract, material for a six-month one

The cost of cash locked at the exchange is analysed in [doc 35](35_cost_of_capital.md) and is not
redone here. Doc 35 finds that the seller's load is close to proportional to the days the cash is
locked: about 0.6% to 0.9% of the fair premium when cover is sold a month at a time, at required
returns of 8% to 10%. A daily rain or temperature contract is locked for about 2 days from listing
to settlement, so by that proportionality its load is about 0.04% of the fair premium, which is
nothing next to the fee and spread (this document's inference; doc 35 does not compute the one-day
case). The season-long count contracts are the opposite case. A seller who trades at listing is
locked 187 days, and doc 35's six-month column at an 8% required return gives a load of 5.1% of the
fair premium for cover with an expected payout of 0.30 per $1 and 19.6% at 0.10 (9.0% and 34.6% if
the seller's account earns no interest). Doc 35 labels that an illustration, because the count
contracts were not run through its model.

### 8. Law: the buyer holds a derivative; the packager risks selling insurance

None of the researchers is a lawyer. This section reports what the statutes, opinions and
commentary say, and marks what is the researchers' reading.

**The business as buyer.**

- **Access.** A business opens an "institutional" entity account with formation and bank documents;
  a member cannot hold a personal and an entity account at once
  ([Kalshi Help](https://help.kalshi.com/en/articles/13823784-signing-up-as-an-entity)). Opening
  an account is not the barrier; the state's pending action below may be.
- **New York availability.** New York's dispute with Kalshi (a cease-and-desist letter in October
  2025, Kalshi's suit on 2025-10-27, and the CFTC and Justice Department's suit against the state
  on 2026-04-24) is about sports contracts, as is the wider appeals-court split: the Third Circuit
  for Kalshi on 2026-04-06, the Ninth, Sixth and Fourth Circuits for the states on 2026-08-28,
  2026-09-25 and 2026-11-17. The Second Circuit, New York's own, has not ruled on the merits; on
  2026-11-03 it refused Kalshi an injunction pending appeal. On 2026-07-31 New York's Attorney
  General sued Kalshi in state court seeking to bar its contracts on "sports, culture, elections
  and other events" in the state; a restraining order was denied on 2026-11-23 and an injunction
  hearing is expected in January 2027. These later events come from search summaries of several
  outlets on 2026-11-29 and were not opened. A Supreme Court petition
  (No. 26-299) was pending with Kalshi's response due 2026-12-07. No source reports a state
  restricting weather contracts, and New York businesses are reported using Kalshi. That New
  Yorkers can trade weather contracts is an inference from the absence of a reported restriction:
  Kalshi's Member Agreement, which lists restricted jurisdictions, could not be opened.
- **It is what Kalshi certifies as a swap, and New York's regulator has said such a contract is
  not insurance.** New York's insurance regulator said in an informal 2000
  opinion that "Weather derivatives do not constitute insurance under New York Insurance Law",
  because "the issuer is obligated to pay the purchaser whether or not that purchaser suffers a
  loss" ([opinion 00-02-05](https://www.dfs.ny.gov/insurance/ogco2000/rg000205.htm)). Applied to
  today's contract, a restaurant buying in its own account needs no insurable interest. In A1's
  words such a contract is unlikely "to carry the protections of state insurance law". The 2000
  opinion is informal and predates exchange-listed event contracts, and the state is separately
  arguing in court that Kalshi's contracts are illegal gambling. No court has ruled on whether a
  weather contract is a swap.
- **Tax is unsettled.** KPMG reports that "the IRS has not yet provided definitive classification
  guidance" on event contracts. The business-hedge rule at 26 CFR 1.1221-2 covers price,
  interest-rate and currency risk. The feasibility researcher's reading, unverified by any source,
  is that a contract hedging sales volume does not obviously fit it, so ordinary-loss treatment is
  uncertain. Daily trading would also create hundreds of small taxable positions a year.
- **Accounting points toward a derivative.** The US accounting exception that keeps weather
  contracts out of derivative accounting applies to contracts "that are not exchange-traded"
  (ASC 815-10-15-59, lead-in text only). The articles researcher's reading, also unverified, is
  that an exchange-traded weather contract gets no exception. Most small restaurants do not prepare
  audited statements, so this matters more to a packager or an insurer.

**Anyone packaging the contracts for a business.**

- **New York's insurance test.** An insurance contract is one where a party must "confer benefit of
  pecuniary value" depending on "a fortuitous event in which the insured ... has ... a material
  interest which will be adversely affected" (Insurance Law 1101(a)(1)). "Doing an insurance
  business" includes collecting consideration for such a contract and doing anything "in substance
  equivalent ... in a manner designed to evade the provisions of this chapter" (1101(b)(1))
  ([statute](https://www.nysenate.gov/legislation/laws/ISC/1101)). The researchers' reading: a
  platform that takes a fee and itself promises "we pay you if it rains on your Saturday" is on the
  insurance side of that line, and describing the service as "cover" or "insurance" is itself a
  risk, because the 2000 opinion turned on the absence of any link to the buyer's loss.
- **The federal line points the same way.** A swap "shall not be considered to be insurance" and "may not be
  regulated as an insurance contract under the law of any State" (7 U.S.C. 16(h)). The 2012
  insurance safe harbor (17 CFR 1.3) requires an insurable interest, a loss that must "occur and be
  proved", a contract "not traded, separately from the insured interest, on an organized market",
  and a provider supervised as an insurer. The articles researcher's reading is that an
  exchange-traded Kalshi contract cannot use that safe harbor whatever its trigger. The safe
  harbor is not exclusive, so whether a product that pays a customer's own lost sales is insurance
  or a swap would then turn on its facts.
- **New York's parametric insurance category.** Since 2025-01-12 New York recognizes "parametric
  insurance" against a "weather-related event ... as measured and reported by a state or federal
  government agency" (1113(a)(34)), with required disclosures (3416). The listed examples are
  mostly catastrophe-type events but include snow, and the list begins "such as", so rain or cold days are not excluded by
  the words; no filing or regulator guidance on everyday rain cover was found. A licensed policy
  could cite the National Weather Service's Central Park record but, on the researcher's reading,
  not The Weather Company's feed that Kalshi now names.
- **Commodity-law registration.** A person who advises others on trading swaps "for compensation or
  profit" is a commodity trading advisor (7 U.S.C. 1a(12)). Exemptions cover a person who neither
  directs client accounts nor gives advice tailored to a client's positions (17 CFR 4.14(a)(9)) and
  a person who has advised no more than 15 persons in 12 months and does not hold itself out to the
  public (4.14(a)(10)). A person who solicits or accepts orders is an introducing broker
  (1a(31)).
- **The lowest-risk design is the one Blanket describes.** Blanket, launched in August 2026,
  suggests Kalshi markets that match a described business risk, with "no money moving through that
  application"; whether it holds any registration is not stated
  ([Fortune](https://fortune.com/2026/08/07/exclusive-kalshi-blanket-small-business-hedge-hypergamblification/)).
  The trade-off is that such a tool cannot fix the customer's basis risk or pool customers. The
  other recognizable structure is the one behind the coaching-bonus hedge: a licensed insurer
  writes an ordinary policy and lays risk off on Kalshi.
- **What Kalshi itself says.** Every public weather certification the feasibility researcher opened
  withholds the hedging analysis as confidential. Kalshi names hedgers in marketing (ice cream
  shops, logistics firms), and a press report carries its claim that "More than 200 businesses used
  Kalshi for hedging last month". No public filing names restaurants or outdoor venues.

### 9. The two articles show a legal line and one bespoke trade, not a weather hedge

Both articles were read in full and checked against primary sources. Neither discusses a New York
restaurant or shop (the Schulman post's one example is a conference at Hudson Yards hedging flight
cancellations at JFK). Neither mentions
restaurants, shops, daily rain or temperature contracts, or Central Park.

**A1: Insurance Business, "Is a Kalshi-style weather contract insurance? Look to insurable
interest" (Kiernan Green, 2026-11-09).** It is a trade-press interview with one source, Daniel
Schwarcz, an insurance-law professor at the University of Minnesota.

- **What it says on law.** A contract that pays on an area-wide event regardless of the buyer's
  loss "sounds like a swap". On the other side of the line: "If it's a specific insured's lost
  sales, then that sounds like insurance", which states can regulate. This is confirmed by the statute and the 2012 rule
  (section 8). A1's summary of the safe harbor is accurate but leaves out three conditions that an
  exchange-traded contract cannot meet: proved loss, no separate trading, and an insurer as
  provider.
- **What it says on economics.** Schwarcz is sceptical. "Small businesses are going to have a much
  harder time using this than large, and even large, I just think the basis risk in most of these
  cases is massive." The article adds that "very few users of these sites use them to mitigate
  risk." A single-site restaurant is the kind of buyer he puts in the worst position.
- **Its limits.** Its weather examples are hypothetical (a snowstorm that "shuts 20% of businesses
  in its area"; a hurricane in Miami). The article states that Schwarcz "has not followed the
  litigation closely or read the opinions". Its court deadline ("Kalshi's response is due November
  9") was out of date when published: the deadline had been moved to 2026-12-07 on 2026-10-30.

**A2: Jay Schulman, "Prediction markets as insurance: the Kalshi hedge" (personal blog, displayed
date 2026-10-19).** It is an opinion post by a blockchain and digital-assets consultant. It quotes
no one by name and links to no sources.

- **Its one example is not a weather contract.** A conference organiser bought 3 million contracts
  at 0.4 cents ($12,000) that would pay $3 million if more than half of JFK's flights were
  cancelled on 2026-10-21. The sub-title calls this "weather risk"; the trigger is flight
  cancellations. The post says nothing on fees, order-book liquidity, collateral or tax.
- **What the primary sources confirm.** The size, price, date and counterparty match the buyer's
  press release and Kalshi's CFTC filing.
- **What they contradict.** "Priced in public at 250-to-1" is misleading. Kalshi listed the contract
  "on a custom basis" at the buyer's request, a market maker agreed in advance to take the other
  side, the trade was a negotiated block done about 2026-07-27, and the market was limited at
  launch to about 1,000 institutional users. The next day the same contract traded publicly at 2.9
  cents, about seven times the block price, with less than $30,000 traded by anyone else
  ([Gaming America](https://gamingamerica.com/news/1091577/flight-cancellation-markets-kalshi-institutional-hedge-publicity-stunt)).
  "At a fraction of traditional insurance costs" is unsupported: no insurer quote for the same risk
  appears anywhere. Search summaries on 2026-11-29 report that the contract resolved No, so the
  buyer's $12,000 bought no payout (not opened).
- **Why it does not carry over.** It is a single purchase of cover against a 0.4% tail event through
  a pre-arranged block. A restaurant would buy many small positions on an event that happens on 35%
  of days, from a public order book.

**What the two articles do support.** Three narrower points. First, the legal line in section 8:
buying a Kalshi contract is not buying insurance. Second, Kalshi will build a made-to-order contract
for an institutional member when a market maker agrees to take the other side. Third, the
insurer-as-intermediary pattern exists in practice: in the story A1 links, an insurer paid $662,050
across five contracts for a $3 million payout, and two earlier hedges of that kind were reported
priced at 6% against 12% to 13% and at 2% against 7% to 8% in the reinsurance market
([Insurance Business](https://www.insurancebusinessmag.com/us/news/breaking-news/prediction-markets-are-becoming-a-cheaper-reinsurance-alternative-for-sports-bonus-risk-588946.aspx)).
None of this is evidence that a small outdoor business can hedge its weather on today's contracts.
The teammate's view that the idea has some viability finds support elsewhere in this report (the
outdoor-only exposure and the new count contracts), not in these two articles.

### 10. Against the farm case: distance is solved, depth is not, and two new problems appear

The farm project failed to replace PRF on three counts. The outdoor-business case is the team's
first look at a market with no subsidized incumbent, so the comparison is drawn on each.

| Problem in the farm case | Farms (docs 07, 09, 12) | New York outdoor business | Better or worse |
|---|---|---|---|
| Subsidized incumbent | PRF's subsidy is 51% to 59% of premium. The rancher pays $0.61 per $1 of expected payout against $1.09 on Kalshi | No subsidy. The incumbent is private event insurance at roughly 2% to 12% of the limit, with one old data point of 3.07 times expected payout. Kalshi's daily rain is priced near its payout frequency ($1.07 to $1.17 per $1 by the team's rough line) | Better on price per dollar of payout. But no incumbent also means no buying habit and no sales channel, which is what sank WeatherBill, and the incumbents' product is the better shape |
| Gauge far from the customer | About 30 to 55 miles; station-to-farm-grid correlation 0.74 to 0.89 | 2.1 to 7.9 miles; rain-day correlation 0.90 at 4.7 miles; highs within 2°F on 84% of days | Solved for distance. Replaced by the clock: 35% of payouts have no rain in lunch-and-dinner hours and 55% none at dinner |
| Thin order books | Dallas's November 2026 book held about $436 of drought payout; the farms can fill 20% of their hedge | 1-cent spreads and thousands of contracts a day, but about $400 to $500 of payout within 5 to 7 cents of the quote; the season-long contracts had empty books | Better, and still binding for a real Saturday |
| New: price holds the forecast | A smaller issue: monthly contracts list around the start of the month, when a forecast for the whole month says little | Daily contracts list the day before; about 42% of rain-day variance and 85% of the temperature anomaly are in the price at listing | Worse |
| New: size of the exposure | Rain is the main driver of forage output (docs 03b and 13) | A rain day moves average covers 4.7%; the weather-driven month is 0.77% to 0.99% of covers | Worse for the average venue; unmeasured for outdoor-heavy ones |

The result echoes the farm project's own conclusion in docs 16 and 17, that the fixable gaps are
contract design and not geography. Removing the subsidy and the distance did not make the listed
contracts work as cover. The constraint moved to the contract's shape and to whether the exposure
is large enough to insure.

### 11. Where it could work, and the evidence that would show it

| Dimension | Where the evidence points | Where it points away | Evidence still needed |
|---|---|---|---|
| Weather variable | Rain amount during service hours: covers -6.6% with rain in 11:00-22:00 against +0.1% outside; -8.7% at 0.5 inch or more | The daily high through the day-ahead ladder (HE -0.015, not distinguishable from zero); rain occurrence at 0.01 inch (light rain -0.8%, not distinguishable from zero) | Venue sales by hour against hourly rain |
| Contract structure | A window with an amount threshold, as insurers sell it; a rain-amount contract tracks 69.4% of the weather-driven part against 23.7%; season-long counts of wet service windows | A calendar-day yes/no; a one-day listing | Quotes, depth and fair value for the count contracts |
| Kind of business | Outdoor or walk-in trade with lunch and dinner hours: patios, beer gardens, rooftop bars (-20.4% on a summer rain day when seating was outdoor only) | Reservation-led indoor restaurants (online covers -1.2%, not different from zero); evening-only venues on the daily contract (about 60% of payouts miss); shops on ordinary rain days | Point-of-sale data flagged by outdoor share and walk-in share |
| Season | April to October: HE 0.097 against 0.063 over the year, and 36.7% of the weather-driven part against 23.7% | The whole year, where the weather-driven month is largely cold days | A count contract listed for April to October |
| Size | A $100 to $500 nightly position | $2,000 to $5,000 for one evening | Order books on contested rain days in season |

Two further possibilities sit just outside the scope the team set (daily high and daily rain).

- **Snow.** It is the weather with the largest measured effects (covers -13.8% on a snow day, New
  York restaurant sales -48.3% in a 2026 storm by vendor data) and the only rain or snow term
  visible in the dollar series, where temperature also shows. The daily rain contract already pays
  on snow days, and the season-long snow-day
  count is the one count contract with a two-sided book. The snow results rest on 11 to 16 days.
- **Counts of cold days.** In the team's monthly model, hypothetical counts of fixed-temperature
  days track 57.4% of the weather-driven month over the whole year, because that month is largely
  cold days. Kalshi certified a class of exactly that shape on 2026-11-13. No market from it was
  seen, and the quantity it would hedge is small for the average restaurant.

### 12. Where the notes disagree, and which figure this report uses

| Topic | What the notes say | Used here, and why |
|---|---|---|
| Share of rain days with dry service hours | Four counts from 25% to 69%, with different seasons, windows, thresholds and trace rules (section 4) | The team script's all-year figures under the listed rule: 35%, 55%, 63%. Longest record, the contract's own rule, committed CSV |
| Rain-day effect on restaurants | Vendor foot traffic; a retail sales study; the team's covers, visits and card dollars (section 2) | The team's OpenTable all-channels figures for restaurants in general; the outdoor-only spells for patio exposure, with caveats; Roth Tran for shops. Not averaged |
| Whether rain shows in dollars | Covers and visits fall 4% to 5%; card spending does not move detectably | Both reported. The card series is closer to dollars but further from the venue (cardholder home, 7-day average, includes delivery and online) |
| Whether lost trade comes back | Published evidence says mostly not; the team's data cannot reject either answer, and the outdoor-only spells show recovery | Treated as open |
| Contract payout frequency | 18%, 35%, 39.8% and 45.1%, by sample and rule | 35% for the contract as listed now |
| Spread and open interest | Iturbide: $0.10 and 2 contracts (2021-2026). Feasibility researcher: 1 cent and several hundred contracts (autumn 2026) | The autumn 2026 figures for today's market; Iturbide's fit results still stand |
| Cost per useful dollar | $2.75 (Iturbide; rain-defined lost evening; observed prices) against $1.66 to $1.81 (team; below-baseline day; estimate) | Both, with their definitions; not comparable |
| Temperature | The feasibility note calls New York highs the best temperature fit and suggests small threshold positions. The data pass finds the ladder hedges none of the restaurant series | Both hold. The station fits; the day-ahead ladder does not hedge |
| Where New York's parametric definition sits | The products note cites section 3416 from snippets. The feasibility note read the statute: definition in 1113(a)(34), disclosures in 3416 | The statute as read |
| The 2000 regulator opinion | Read by the feasibility researcher; the articles researcher could not open the page | Carried as read |
| Pandemic-peak outdoor dining | More than 12,000 participants, or about 6,000 to 8,000 active | Both reported; not needed for the verdict |

## Implications for the project

1. **For the final paper's "markets with no subsidized incumbent" direction, this is a cautionary
   first case.** Taking away the subsidy and the distance did not by itself make exchange contracts
   work as cover. The paper can say that the binding constraints moved from price and geography to
   contract shape (hours, amount, listing horizon) and to the size of the exposure.
2. **Do not cite the two articles as evidence that the idea works.** A1 is useful for the legal
   line and is sceptical on economics. A2 is one bespoke trade. If the team wants a supporting
   citation, Iturbide's study and the team's own outdoor-only result are the honest ones, and both
   are qualified.
3. **The honest claim is narrow.** Rain, not temperature; outdoor or walk-in venues, not
   restaurants in general; April to October; a window-and-amount contract, not the daily yes/no.
   Every part of that claim rests on activity proxies and one pandemic summer.
4. **The contract-design work in docs 23-24 transfers.** Kalshi's new count class permits linear,
   power and exponential payouts, the shapes the project already studied, and the data point to a
   payout that rises with rain amount in service hours.
5. **Do not present anything as "cover" or "insurance" for New York businesses.** On the
   researchers' reading of the statute, a platform that itself promises a weather payout tied to a
   customer's loss risks being treated as selling insurance in New York; no opinion or case was
   found either way. A discovery tool that moves no money is the low-risk design. This needs a
   lawyer before any product framing.
6. **Locked collateral is not a reason against the daily contracts and is a reason for caution on
   the season-long ones** ([doc 35](35_cost_of_capital.md)).
7. **Do not build an app tab for this yet.** The evidence does not support a recommendation to any
   real business.

**Next steps, in order.** Each closes a named gap.

1. **Get venue-level sales.** Ask a point-of-sale or reservation partner for daily (better, hourly)
   sales by venue, flagged for outdoor seats, covered patio and walk-in share: a few dozen venues
   over two outdoor seasons. *Gap closed:* none of the evidence is sales; the patio multiplier, the
   walk-in inference and recovery are all unmeasured.
2. **Track the New York count contracts weekly through spring 2027, and compute their fair value.**
   Record quotes, depth and volume for the two rain-count markets and the snow-day count, and build
   the historical distribution of each count from the hourly Central Park record the script already
   holds. *Gap closed:* whether a business-hours Kalshi hedge exists and what it is worth.
3. **Pull day-ahead prices for the New York rain and temperature markets** (hourly candlesticks
   from the API) and redo the hedge test net of price. *Gap closed:* the hedge test is before
   price, and the 42% forecast figure is arithmetic on another study's numbers.
4. **Take order-book snapshots on contested rain days and in May to September.** *Gap closed:* all
   size evidence is one snapshot on a dry November Saturday.
5. **Run the hedge test on the outdoor-exposed series.** Add the outdoor-only spells to the hedge
   test and build the hour-by-hour evening subway series against hourly rain. *Gap closed:* no hedge
   result exists where the exposure is largest.
6. **Price a window contract and compare it with a live insurer quote.** Price "rain of X inches
   between set hours" from the hourly record, and pull a Vortex quote for a Manhattan address on the
   same dates. *Gap closed:* no current incumbent price; no like-for-like cost comparison.
7. **Check the two legal facts that gate everything.** Read Kalshi's Member Agreement for restricted
   jurisdictions, and ask a lawyer about Insurance Law 1101(b)(1) and the commodity-adviser
   exemptions. *Gap closed:* New York availability is inferred, and the packaging analysis is the
   researchers' reading.
8. **Repeat the data pass for a second city** with a nearby station, such as Boston or Washington.
   *Gap closed:* whether the amount and timing results travel.

## Unverified claims and open questions

- **Parallel work not yet reconciled.** A teammate's draft, doc 25 on the unmerged branch
  `research/expansion-options` (dated 2026-11-20), also measured rain against OpenTable seated
  diners. This report was written without it; only its summary lines were read when this work was
  pushed. It reports -4.4% (95% interval 3.3% to 5.5%) on a day with at least 0.10 inch of airport
  rain and -6.5% for dinner-hour rain, with no rebound later in the week. Those agree with this
  report's -4.7% [-6.1, -3.3] on a rain day and -6.6% for rain between 11:00 and 22:00, which come
  from a separate script. Which cities and years its sample covers was not checked. On recovery it
  is firmer than this report, which treats the question as open. It also names small businesses
  reported to hedge on Kalshi and estimates restaurant demand, neither of which is covered here.
- **Nothing is measured on sales.** Every activity series is a proxy. Whether proxies move with
  revenue is the data pass's first assumption and cannot be tested with public data.
- **The patio result rests on one pandemic summer.** 110 usable days, 36 rain days, covers far
  below normal.
- **The walk-in inference** (reserved covers do not react, so walk-ins must) comes from OpenTable's
  change of method between periods, not a controlled comparison.
- **Recovery.** Whether a lost cover comes back within days is unresolved, and the outdoor-only
  spells suggest it may.
- **Order books.** One daytime snapshot on a dry Saturday, 44 autumn days of history, no rain-day
  or summer book, no test of resting orders or of Kalshi's request-for-quote route.
- **The count contracts.** No trading, no fair value, no summer listing yet. Whether the snow-day
  count's deep book reflects a liquidity reward was not checked.
- **Incumbent pricing.** No current quote with both premium and limit from any seller. The 3.07
  multiple is one demo screenshot from 2009. Percentages for the Eventsured examples assume the
  stated $50,000 is the limit.
- **Snippet-only facts used here.** Vortex's $250 hurricane minimum; the broker's 2% to 10% rule;
  Sensible Weather's one million guarantees and its attach rates; New York's -13% heavy-rain and
  +2% light-rain figures; the 1.1% margin; the Sixth Circuit ruling; the Japanese regional-bank
  precedent. None has been opened.
- **Vendor data.** The Foursquare, Fiserv, National Restaurant Association, TouchBistro, NEXT
  Insurance and pub-tracker figures come from parties with a marketing interest and mostly
  undisclosed methods.
- **New York availability.** Inferred from the absence of a reported restriction. Kalshi's Member
  Agreement returned an error and was not read. Developments after May 2026 in the two New York
  federal cases were not searched.
- **Legal readings.** That a packager would be "doing an insurance business", that a Kalshi
  contract cannot fit the federal safe harbor, that a New York parametric policy could not cite The
  Weather Company's feed, and that weather contracts are an easier case for swap status than sports
  contracts are all researchers' readings. No law-firm note on small-business weather cover was
  found.
- **Tax and accounting.** No authority was found on weather hedges under the tax hedging rule. The
  accounting reading rests on the lead-in text of one paragraph as reproduced in a staff paper.
- **The Weather Company's reporting day.** Its own description of when a value becomes final was
  not read; the standard-time day rests on Kalshi's help article and another contract's rule text.
  The API close time and the stated last trading time for the temperature market do not agree.
- **Sources not read in full.** Iturbide's paper (numbers come from its replication files via doc
  10); the Roth Tran rain-adaptation figure, where two summaries attach an 80% figure to different
  events, so it is not used here; the appeals-court opinions.
- **A1 and A2.** Schwarcz's stated role as a former consumer representative to the NAIC is not on
  the university profile the researcher read. A2's treasurer anecdote cannot be verified, and its
  displayed date is not proof of when it was posted.
- **Doc 37 governs the data-pass numbers.** The figures here were brought in line with doc 37 and
  the regenerated CSVs on 2026-11-28, after a fix to the script's baseline. The data-pass note's
  own figures predate that fix.

## Sources

**Working notes (inputs to this document)**
- [existing_products_and_pricing.md](../../research_notes/Outdoor%20business%20weather%20cover/existing_products_and_pricing.md)
  ("products note")
- [weather_sales_sensitivity.md](../../research_notes/Outdoor%20business%20weather%20cover/weather_sales_sensitivity.md)
  ("sensitivity note")
- [kalshi_hedge_feasibility.md](../../research_notes/Outdoor%20business%20weather%20cover/kalshi_hedge_feasibility.md)
  ("feasibility note")
- [user_supplied_articles.md](../../research_notes/Outdoor%20business%20weather%20cover/user_supplied_articles.md)
  ("articles note")
- [nyc_daily_weather_activity_analysis.md](../../research_notes/Outdoor%20business%20weather%20cover/nyc_daily_weather_activity_analysis.md)
  ("data-pass note"; its appendix is the script's full output before the baseline fix of
  2026-11-28)
- Researchers' computations:
  [`computations/rain_days.json`](../../research_notes/Outdoor%20business%20weather%20cover/computations/rain_days.json),
  [`computations/hourly_rain.json`](../../research_notes/Outdoor%20business%20weather%20cover/computations/hourly_rain.json),
  [`computations/kalshi_fit/iem_windows_out.txt`](../../research_notes/Outdoor%20business%20weather%20cover/computations/kalshi_fit/iem_windows_out.txt),
  [`computations/kalshi_fit/nyc_liq_out.txt`](../../research_notes/Outdoor%20business%20weather%20cover/computations/kalshi_fit/nyc_liq_out.txt)
  and the scripts beside them.

**Project code, data and docs**
- [`scripts/run_nyc_weather_activity.py`](../../scripts/run_nyc_weather_activity.py);
  `data/processed/nyc_effects.csv`, `nyc_hedge_daily.csv`, `nyc_hedge_monthly.csv`,
  `nyc_rain_timing.csv`, `nyc_payout_alignment.csv`, `nyc_kalshi_contracts.csv`
- [doc 37, NYC weather and activity](../analysis/37_nyc_weather_activity.md)
- [doc 35, cost of capital](35_cost_of_capital.md); [doc 10, literature review](10_literature_review.md);
  [doc 05, Kalshi weather markets](05_kalshi_weather_markets.md)
- [doc 07](../analysis/07_geographic_basis_risk.md); [doc 09](../analysis/09_payout_comparison.md);
  [doc 12](../analysis/12_post_rewards_liquidity.md); [doc 21](../analysis/21_prf_companion.md);
  [doc 22](../analysis/22_making_it_better.md); [00_OVERVIEW.md](../00_OVERVIEW.md);
  [AGENTS.md](../../AGENTS.md)

**Indoor-dining dates in New York City (read 2026-11-28; they confirm the outdoor-only spells)**
- NYC Comptroller (2020-08-03), "New York by the Numbers" No. 12: outdoor seating allowed since
  Phase Two began on 22 June 2020.
  https://comptroller.nyc.gov/newsroom/new-york-by-the-numbers-weekly-economic-and-fiscal-outlook-no-12-august-3-2020/
- New York Governor's office (2020-07-06): the city enters Phase Three "without indoor dining".
  https://www.governor.ny.gov/news/video-photos-audio-rush-transcript-governor-cuomo-announces-new-york-city-enters-phase-iii
- New York Governor's office (2020-09-09): indoor dining resumes on 30 September at 25% capacity.
  https://www.governor.ny.gov/news/governor-cuomo-announces-indoor-dining-new-york-city-allowed-resume-beginning-september-30-25
- New York Governor's office (2020-12-11): indoor dining suspended from Monday 14 December.
  https://www.governor.ny.gov/news/governor-cuomo-announces-updated-zone-metrics-hospital-directives-and-business-guidelines
- New York Governor's office (2021-02-08): indoor dining reopens on 12 February at 25% capacity.
  https://www.governor.ny.gov/news/governor-cuomo-announces-new-york-city-indoor-dining-can-reopen-early-february-12

**The two articles**
- Green, K. (2026-11-09). "Is a Kalshi-style weather contract insurance? Look to insurable
  interest." Insurance Business.
  https://www.insurancebusinessmag.com/us/news/catastrophe/is-a-kalshistyle-weather-contract-insurance-look-to-insurable-interest-596536.aspx
- Schulman, J. (displayed date 2026-10-19). "Prediction Markets as Insurance: The Kalshi Hedge."
  https://jayschulman.com/blog/prediction-markets-as-insurance-the-kalshi-hedge
- Primary sources behind them: NEXTPredict press release, 2026-07-28,
  https://nextpredict.io/market-news/industry/nextpredict-executes-first-ever-conference-hedge-through-kalshi/ ;
  Kalshi self-certification, 2026-07-14, https://www.cftc.gov/filings/ptc/ptc0714269602.pdf ;
  Fortune, 2026-07-27,
  https://fortune.com/2026/07/27/kalshi-tiptoes-back-into-canceled-flight-markets-with-jfk-airport-wager/ ;
  Gaming America, 2026-07-29,
  https://gamingamerica.com/news/1091577/flight-cancellation-markets-kalshi-institutional-hedge-publicity-stunt ;
  CryptoBriefing, 2026-10-12,
  https://cryptobriefing.com/nextpredict-hedges-conference-flight-cancellations-kalshi/ ;
  Insurance Business, 2026-09-07,
  https://www.insurancebusinessmag.com/us/news/breaking-news/prediction-markets-are-becoming-a-cheaper-reinsurance-alternative-for-sports-bonus-risk-588946.aspx ;
  Supreme Court docket 26-299,
  https://www.supremecourt.gov/search.aspx?filename=/docket/docketfiles/html/public/26-299.html

**Existing cover and its history**
- Insurance Journal, 2025-08-18 (Vortex RainSure):
  https://www.insurancejournal.com/news/national/2025/08/18/836055.htm
- PR Newswire, 2024-05-22 (Vortex guest checkout):
  https://www.prnewswire.com/news-releases/new-guest-checkout-means-direct-access-to-supplemental-hurricane-and-hourly-rain-insurance-302153096.html
- Reinsurance News, 2020-11-12 (Vortex quote portal):
  https://www.reinsurancene.ws/vortex-develops-online-portal-for-parametric-rain-quotes/ ; Vortex
  hurricane minimum (snippet):
  https://www.reinsurancene.ws/vortex-increases-parametric-hurricane-insurance-limit-to-500000/
- Tokio Marine HCC, Event Weather: https://www.tmhcc.com/en-us/products/event-weather
- Beazley, Weather Guard: https://www.beazley.com/en-US/products/contingency-usa/weather
- Eventsured, rain insurance: https://www.eventsured.com/?p=6039
- WeatherBill white paper, March 2009: https://www.climate.com/assets/WBWhiteLabelWhitePaper.pdf
- TechCrunch, 2007-01-02: https://techcrunch.com/2007/01/02/use-weatherbill-to-bet-on-the-weather/
- Wired, 2008-08-07 (via mirror):
  https://wirednews.pages.dev/2008/08/doing-something-about-the-weather-financially-at-least
- Full Stack Researcher (WeatherBill's pivot, secondary):
  https://fullstackresearcher.substack.com/p/deconstructing-a-successful-startup-pivot
- Risk & Insurance, 2016-09-14: https://riskandinsurance.com/betting-on-the-weather/
- Frommer's, 2026-02-09:
  https://www.frommers.com/tips/money-and-currency/weather-insurance-guarantees-sunny-days-or-your-money-back-but-is-it-worth-the-cost/
- Digital Insurance, 2023-03-31:
  https://www.dig-in.com/articles/rainy-weather-spoil-a-vacation-get-your-money-back
- Business Wire, 2026-05-13 (snippet):
  https://www.businesswire.com/news/home/20260513493495/en/Sensible-Weather-Expands-to-Offer-Weather-Guarantees-Across-Europe-and-the-Caribbean-This-Summer
- PhocusWire (snippet):
  https://www.phocuswire.com/amex-ventures-strategic-investment-travel-risk-platform-sensible-weather
- Broker rule of thumb (snippet): https://productionin.powweb.com/weather.htm
- NEXT Insurance survey, 2025-01-31:
  https://www.nextinsurance.com/blog/survey-weather-related-damage-restaurant-insurance/
- Insurance Journal, 2015-09-02: https://amp.insurancejournal.com/news/national/2015/09/02/380367.htm

**Weather and trade**
- Foursquare and AccuWeather, 2019-06-17: https://foursquare.com/?p=8611
- FastCasual (snippet): https://www.fastcasual.com/blogs/its-raining-catfish-and-hot-dogs/
- Roth Tran, B. (2023). "Sellin' in the Rain." Management Science 69(12); FRBSF working paper
  2022-02: https://www.frbsf.org/wp-content/uploads/wp2022-02.pdf
- Fiserv Small Business Index, Winter Storm Fern, 2026-01-28:
  https://www.fiserv.com/content/dam/fiserv-ent/final-files/marketing-collateral/documents-handouts-flyers/fsbi-special-report-winter-storm-fern-impact-overview-0126.pdf
- Federal Reserve FEDS Notes, 2016-12-02:
  https://www.federalreserve.gov/econresdata/notes/feds-notes/2016/effect-of-hurricane-matthew-on-consumer-spending-20161202.html
- Restaurant Dive, 2019-02:
  https://www.restaurantdive.com/news/fair-weather-diners-how-temperature-influences-consumer-cravings/549897/
- Morning Advertiser, 2025-06-16:
  https://www.morningadvertiser.co.uk/Article/2025/06/16/wet-weather-dampens-sales-at-pubs-and-bars-in-may
- National Restaurant Association: outdoor dining survey, 2021-10-06,
  https://www.restaurant.org/articles/news/customer-demand-for-outdoor-dining-rose ; operations
  data, 2025-08-20,
  https://restaurant.org/research-and-media/media/press-releases/new-resource-from-national-restaurant-association-provides-insights-into-operational-realities/ ;
  margin by size (snippet),
  https://restaurant.org/research-and-media/research/restaurant-economic-insights/analysis-commentary/new-association-report-helps-operators-gauge-their-restaurant-performance/ ;
  cost example, 2026-07-08,
  https://www.restaurant.org/research-and-media/research/restaurant-economic-insights/analysis-commentary/elevated-costs-continue-to-pressure-restaurant-profitability/
- TouchBistro, 2026 Patio Season Guide: https://www.touchbistro.com/?p=40485
- NYC Comptroller, 2026-10-27:
  https://comptroller.nyc.gov/reports/investigation-of-processing-times-in-dots-dining-out-nyc-program/
- 6sqft: https://www.6sqft.com/nyc-outdoor-dining-shrinks-by-80-percent/ ; Streetsblog NYC,
  2026-05-14:
  https://nyc.streetsblog.org/2026/05/14/almost-1000-outdoor-dining-permits-stuck-in-bureaucratic-backlog
- JPMorgan Chase Institute, cash buffer days:
  https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/report-cash-flows-balances-and-buffer-days
- NOAA station data through ACIS: https://data.rcc-acis.org/StnData ; Iowa Environmental Mesonet
  hourly precipitation: https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py?help

**Kalshi and other venues**
- Kalshi public API (pulled 2026-11-28): https://api.elections.kalshi.com/trade-api/v2 ; markets
  KXRAIN-26NOV28-NYC, KXRAIN-26NOV29-NYC, KXHIGHNY-26NOV28-B52.5; series KXHIGHNY, KXRAIN,
  KXPRECIPNIGHTSWEEKENDS, KXPRECIPDAYSWEEKDAYS, KXSNOWDAYS
- Kalshi contract terms: https://assets.kalshi.com/contract_terms/GLOBALTEMPERATURE.pdf ;
  https://assets.kalshi.com/contract_terms/RAINGLOBALPERIOD.pdf
- Kalshi PRECIPDAYSSCALAR certification, 2026-11-12:
  https://assets.kalshi.com/regulatory/product-certifications/PRECIPDAYSSCALAR.pdf ; amendment
  notice, 2026-11-25:
  https://kalshi-public-docs.s3.amazonaws.com/regulatory/notices/PRECIPDAYSSCALAR%20Amendment%20(for%20posting).pdf
- Kalshi filings with the CFTC: temperature day counts, 2026-11-13,
  https://www.cftc.gov/filings/ptc/ptc11132652359.pdf ; weather delay, 2026-07-06,
  https://www.cftc.gov/filings/ptc/ptc0706268901.pdf
- Kalshi Help: weather markets, https://help.kalshi.com/en/articles/13823837-weather-markets ;
  entity accounts, https://help.kalshi.com/en/articles/13823784-signing-up-as-an-entity ; block
  trades, https://help.kalshi.com/en/articles/15165864-block-trades
- Iturbide, P. (2026). "Basis Risk in Prediction Markets: Can a Rain Contract Hedge New York
  Rooftop Bars?" SSRN 7552699; replication files
  https://github.com/pauliturbide21-blip/kalshi-rain-basis-risk
- Polymarket API: https://gamma-api.polymarket.com/events?tag_slug=weather&active=true&closed=false
- KBTX, 2026-10-02: https://www.kbtx.com/2026/10/02/small-businesses-use-kalshi-hedge-financial-risks/
- Fortune, 2026-08-07 (Blanket):
  https://fortune.com/2026/08/07/exclusive-kalshi-blanket-small-business-hedge-hypergamblification/

**Law, tax and accounting**
- New York Insurance Law 1101, 1113, 3416: https://www.nysenate.gov/legislation/laws/ISC/1101 ;
  https://www.nysenate.gov/legislation/laws/ISC/1113 ;
  https://www.nysenate.gov/legislation/laws/ISC/3416
- New York Insurance Department, Office of General Counsel opinion 00-02-05, 2000-02-15:
  https://www.dfs.ny.gov/insurance/ogco2000/rg000205.htm
- Clark Hill, 2025-01-07:
  https://www.clarkhill.com/news-events/news/new-york-enacts-parametric-insurance-law/
- 7 U.S.C. 16: https://www.law.cornell.edu/uscode/text/7/16 ; 7 U.S.C. 1a:
  https://www.law.cornell.edu/uscode/text/7/1a ; 17 CFR 1.3:
  https://www.law.cornell.edu/cfr/text/17/1.3 ; 17 CFR 4.14:
  https://www.law.cornell.edu/cfr/text/17/4.14 ; 26 CFR 1.1221-2:
  https://www.law.cornell.edu/cfr/text/26/1.1221-2
- CFTC fact sheet on the 2012 swap-definition rule:
  https://www.cftc.gov/sites/default/files/idc/groups/public/@newsroom/documents/file/fd_factsheet_final.pdf
- Holland & Knight in Law360, 2026-05-12:
  https://www.hklaw.com/-/media/files/insights/publications/2026/05/law360_wherethepreemptionfightoverpredictionmarketsstands.pdf
- Pillsbury, 2026-09-24:
  https://www.pillsburylaw.com/en/news-and-insights/indian-gaming-prediction-markets-circuit-split.html
- Bloomberg Law, 2025-10-27 (paywalled excerpt):
  https://news.bloomberglaw.com/securities-law/kalshi-sues-new-york-over-sports-event-contract-gaming-crackdown
- KPMG, "The State of Information Reporting for Event-Based Contracts", 2026:
  https://kpmg.com/kpmg-us/content/dam/kpmg/pdf/2026/event-based-contract-reporting.pdf
- IFRS Foundation staff paper, October 2024 (ASC 815-10-15-59 lead-in):
  https://www.ifrs.org/content/dam/ifrs/meetings/2024/october/fasb-iasb/ap36-dsr.pdf
