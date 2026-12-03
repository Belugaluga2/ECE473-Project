# Claim ledger: what the project concluded against weather contracts on Kalshi, and what the 2026-11-20 point-settled launch changed

All paths are relative to `/Users/jackhasker04/Code/ECE473-Project/`. Line numbers come from the files on branch `research/kalshi-cover` as of 2026-12-02. Numbers are quoted as the docs write them. I did not edit or commit anything.

Short codes used in "Rested on":
- **Mkt**: the market studied (farmers/PRF, venues, and so on)
- **Hz**: horizon (month, two-month, season, day)
- **Stl**: settlement source (airport gauge or grid)
- **Liq**: liquidity (resting order book)
- **Cap**: full collateral held over the lock-up
- **Px**: pricing (1951-1995 or 1991-2025 climatology)
- **Dem**: demand model (loss-based, CRRA/CARA, cash frame)

## A. Claim ledger

| # | Claim (one sentence) | Headline number(s) | doc:line | Rested on | Population | Revisited after the 2026-11-20 launch? |
|---|---|---|---|---|---|---|
| 1 | A Kalshi copy of PRF costs a farmer far more than subsidized PRF, and the whole gap is the federal subsidy. | "$0.61 per $1 of expected PRF payout, but about $1.09 per $1 of expected Kalshi payout"; "1.9 times what they pay for PRF"; pre-subsidy PRF "$1.28"; subsidy needed "$44,600 per year … 41%"; range "$0.89-$1.31" | docs/analysis/09_payout_comparison.md:16, :17, :18; final_paper.tex:47, :116 | Mkt = PRF ranchers with a 51-59% subsidy; Px = 1991-2025 climatology plus a 4.5c half-spread, taker fee and 31-day capital; Stl = airport; Hz = month | 11 representative PRF farms, 7 sites | **Only indirectly.** Doc 40 does no pricing: "says nothing about price, depth or whether anyone would quote a month-long window" (40:22-23, 276-277). Doc 36 §10 says that with no subsidy (NYC) Kalshi is "Better on price per dollar of payout" (36:950). The farm-cost claim stands. Note that AGENTS.md and doc 25:105 say "about 1.8 times", while doc 09:16 says 1.9. |
| 2 | Today's ladder replicates PRF poorly. | Ladder HE "0.43" (08:12); waterfall "falls from 1.00 to 0.17 in six steps" (16:12); paper: "reproduces about a third" (final_paper.tex:48-49) | 08:12; 16:12; 17:30 (today 0.34 LOYO) | Stl = airport gauge; Hz = monthly against two-month intervals; whole-inch strikes | 11 farms, 1951-2025, out of sample | **Yes, for the settlement part only** (see 3). |
| 3 | Distance plus gauge settlement is the largest loss, and "no strike set or optimizer can fix that". | Geography "-0.35", settlement "-0.13", "Two thirds of today's loss (… 0.48 of the 0.83)" | 16:12-14, 16:18 | Stl = airport gauge 26-55 mi from the farm | 11 farms | **Yes, doc 40.** Airport 0.47 [0.38, 0.57] → MRMS at the farm 0.71 [0.65, 0.76], cell mean 0.75. With a fitted ratio per site: 0.58 → 0.73. Gain "+0.15 to +0.23" (40:15-19, 56-65). Row "Distance from the airport…" in 40:255. Paper §7 (final_paper.tex:216-247). The caveat is that this compares settlement sources on rainfall only, not a traded contract (40:276-277). |
| 4 | Kalshi stations cover very little PRF or crop land. | "1,009 (7.4%) within 50 mi"; median grid "171 mi"; app HE "0.15 at 100-150 miles"; corn/soy "7.1% within 50 miles" | 07:28; 19:19; 14:24 | Stl = 37 airport stations | US PRF grids; corn/soy acres | **Implicitly.** The new class settles "anywhere in the MRMS contiguous-US domain" (40:318), with "44,196 points" in ten days (40:10-11). No doc reran coverage or the distance-decay result on MRMS. |
| 5 | Summer convective and monsoon windows cannot be replicated. | "Only 3 of 36 insured windows are replicable today"; ABQ windows "0.03-0.10" | 17:12-13 | Stl = airport; Hz = month | 36 insured windows | **Yes, with a nuance.** June to September is 0.21 → 0.58 with nothing fitted, "but only 0.56 to 0.60 with fitted ratios". "A single one-kilometre cell is a noisy stand-in for a 17-mile grid cell" (40:20-22, 66-70). The cell mean reaches 0.70. |
| 6 | Monthly contracts cannot copy PRF's two-month intervals. | Monthly split "costs 0.19" (16:15); two-month contracts "raise pooled HE from 0.34 to 0.48" (17:15) | 16:15; 17:15; 08:15 | Hz = month only | 11 farms | **Partly.** The terms allow any window "no shorter than one hour" with no maximum, but "every one has a window of 25 hours or less" (40:43-45, 256). On MRMS, two-month HE is 0.48 → 0.68 unfitted (40:76-79). The Nov-Feb two-month gain is "not distinguishable from zero (+0.09 [-0.03, +0.22])" (40:78-79). |
| 7 | Whole-inch strikes with nothing below 1 inch break arid sites. | ABQ 1-inch NO pays in >50% of months "in 10 of 12"; station-grid HE "0.19 at ABQ"; binning loss "0.11" | 08:16, 08:18; out of sample about 0 (16:15) | Kalshi's listed strike menu | 7 PRF sites | **Yes.** "The strike is any value in hundredths of an inch", yet "86% of traded contracts are on 'any rain'" (40:257, 46-49). New constraint: MRMS reads "35% to 37% wetter" at Denver, and has "only six years of history" to set normals (40:80-83). |
| 8 | A grid-index contract would fix fit, but it "is PRF without the subsidy" and would need ~36,000 series. | P4 HE "0.98"; "about $1.20 per $1 … against $0.61"; "1 contract series per grid (about 36,000 grids…)" | 17:16-17; 17:34 | Mkt = PRF ranchers; Stl = nClimGrid 0.25° | 11 farms | **Yes on the series-count objection, no on cost.** "The point-settled class is close to that last proposal with a different data source" (40:262-265). RFQ removes the series-count objection: 148,746 markets listed on demand (40:10-11). The subsidy and cost objection is not revisited. |
| 9 | Resting depth is far too thin, and it vanishes when rewards end. | Dallas Nov book "$436" (09:21; overview:127); new-site depth "$89,391 to $5,776 (-94%)" (12:22-23); "$400 to $3,000 … per city per month … cannot be bought today … unless someone pays for liquidity" (12:39-45); third snapshot median "$3,746" (12:190, 195) | 12:20-45, 168-195; 09:21 | Liq = resting CLOB on monthly ladders; snapshots 2026-10-29, 11-02, 11-29 | 36 monthly-rain series; 11 farms | **Reframed, not measured.** Doc 40:258: "Quotes on request from a market maker, with a position accountability level of $25,000 per strike per member". Also "No public depth to measure; the price a maker would quote for a month of drought cover is unknown". Doc 40:28-29: "There is no resting order book to read." |
| 10 | The Companion cannot be filled at saved depth; it needs 5-10x (busiest leg 5-28x). | "median HE 0.67 to 0.18"; "About 5 to 10 times today's depth is enough" (22:10, 22:13); "5 to 28 times" (17:18; 16:16); add-ons need ~1.2-1.3x but SAT has zero-offer legs, and there is "no single credible '5x fixes everything' number" (33:40-44) | 22:9-16; 17:18; 33:40-44 | Liq = 2026-11-02 resting book; Hz = month | 9 Companion farms | **Only indirectly.** Doc 40 reports RFQ volume: "median traded market is 50 contracts ($50 of payout) and the largest is 3,911" (40:46-49). Near the farms: "263 markets … (96 contracts traded)" (40:50-52). No one has requested a month-sized quote (40:299-302). |
| 11 | Kalshi lists one month at a time, so winter or a season cannot be locked in and ENSO cannot be hedged. | "Kalshi lists each monthly ladder about 30 days before it closes … Seasonal hedging needs ladders listed 6-12 months ahead" (17:20); "A winter cannot be locked in, and ENSO risk is unhedgeable on Kalshi" (25:97; also 25:60) | 17:20; 25:60, 25:97 | Hz = month; listing practice of monthly ladders | Ranchers buying Nov-Feb | **Partly.** "Kalshi's listing horizon is a choice by contract … this class is listed six months ahead" (35:731-733, count contracts). RFQ traded markets "opened a median 22 hours before their window" (36:41-42). Whether RFQ accepts a window months ahead is untested. |
| 12 | Full collateral is cheap for monthly cover but expensive for long lock-ups and rare payouts. | Monthly "0.6% to 0.9%" at 8-10% ("1.1% to 1.4%" without interest); a year ahead "3.9% to 5.5%" (35:7-15). The paper quotes 3.9-9.3% at 8-15% (final_paper.tex:197-198). 1-in-20 cover "86.8% for 13 months" (35:15-16). Maker season capital "12.4%" (38:19-21; 26:11) | 35:5-23; 38:16-21; 26:11 | Cap = full collateral; Kalshi 3.50%; 8-15% required return | Companion hedges; doc 26 ranch puts | **Yes.** "At that lock-up the load in this document is negligible. A month-long or season-long window would bring it back" (35:44-47). Also 40:260. |
| 13 | Any risk-holding intermediary loses on the ranch book, and a fronted insurer is the costliest middle. | "adds about 33% of premium … $1.49-1.59 per $1"; lean carrier and maker break even "near a 14% load"; balanced flow cuts capital "about 60%", but at "1 wet dollar per 80 dry, the saving is nil" | 26:7-13 | Mkt = rancher puts plus venue calls; Cap = 1-in-200 copula on 1951-2025; Hz = Nov-Feb season | $10M/yr south-central book | **No.** Doc 26 was updated 2026-11-29 for wording only ("no number changed", 26:5). The RFQ maker is the "Our on-exchange maker" seat in 26:58-59, at day horizon. |
| 14 | History-priced books lose to climate drift and ENSO. | Priced 1951-1995, paid "1.18-1.22 per $1" in 1996-2025, worst season "about $23-27M" (26:12). Wet calls loss ratio "1.20" (25:158). After El Niño "1.35" south-central (25:176). ONI "+2.46" (25:181) | 26:12; 25:156-181 | Px = climatology; Hz = month or season | South-central winter books | **No.** Day-ahead RFQ prices off the forecast, so drift matters less and forecast skill matters more. That is my inference, not in any doc. The related doc 36:953 says "about 42% of rain-day variance … in the price at listing". |
| 15 | Rational firms will pay almost nothing for rain cover at Kalshi's price; restaurants are near zero. | "A rational firm … pays almost nothing for rain protection at Kalshi's 1.2x price" (25:215). Restaurants "about $0.35M" (25:217). Single restaurants "essentially zero" (25:361). Wet:dry "about 1:80" (25:219). Restaurant POS ranked #13 and dropped (25:490, 25:623) | 25:211-233, 361, 623 | Dem = CARA/CRRA cash frame, 1.2x price; Mkt = wet-side firms | US segments, Kalshi metros | **No explicit reconciliation.** Doc 40 records real volume: 385,496 rain-total plus 344,645 rain-hours contracts, "86% … on 'above 0.00 inches'", and "84% … opened on 21 to 23 November" (40:46-49). Doc 40 also says "Volume may come from a launch incentive; none was checked" (40:292-293). Doc 25's own narrow-frame case was "about $134M" (25:223). Nobody has tested which frame the observed $50 tickets fit. |
| 16 | Daily contracts are forecast-priced and hedge surprises, not a bad season; no monthly ladder synthesizes a venue payout. | "a venue buying them pays a forecast-informed price and hedges forecast surprises" (25:183); venue "R² 0.27" (25:79, 25:588) | 25:79, 183 | Hz = day; Stl = airport daily | Venues | **Yes.** The new class makes "time of day and place … choosable; the small exposure, the forecast already in the price and the size available are unchanged" (36:42-44). |
| 17 | NYC restaurant and shop weather cover is not viable today. | Rain day "-4.7% [-6.1, -3.3]"; daily rain HE "0.063", temperature "-0.015"; "35%" of payouts with no rain 11:00-22:00; "$400 to $500" resting near quote | 36:5-16, 104-108, 127-139; 37:46 | Stl = Central Park calendar-day yes/no; Liq = CLOB; Dem = proxies (OpenTable) | NYC restaurants and shops | **Yes, partly answered.** "A new contract class answers the 'wrong shape' finding for a single day" (36:35-44, 153-156). Only "720 contracts" had traded within 25 mi of Central Park (40:52). Verdict unchanged. |
| 18 | Doc 36 §10: removing the subsidy and the distance did not make listed contracts work; the constraint moved to shape and exposure size. | Comparison table 36:948-954; "The constraint moved to the contract's shape and to whether the exposure is large enough to insure" (36:957-959) | 36:943-959 | Same as 17 | Farm vs NYC | **Written before the launch and not updated.** Row "Gauge far from the customer" is "Solved for distance. Replaced by the clock" (36:951). Point-settled RFQ now also solves the clock (window choice), leaving exposure size and depth. Note that §11 line 966 still quotes the withdrawn "69.4% against 23.7%" comparison, withdrawn per 36:47-52 and doc 39. |
| 19 | Packaging or reselling Kalshi contracts as "cover" or "insurance" risks insurance-law treatment, and the advisor and pooling raise CTA/IB/CPO questions. | "Do not present anything as 'cover' or 'insurance' for New York businesses" (36:1015-1019); CTA/IB/CPO (25:197-201); ECP thresholds (25:197) | 36:157-164, 1015-1019; 25:107, 197-203 | Team as packager, not the exchange | NY businesses; small buyers | **No.** Kalshi itself now brands the product "Weather cover" / "COVER". That comes from the user's photo; it is not in any doc. |
| 20 | Settlement-source risks: Weather Company sourcing, missing data counted as 0, sensor tampering. | "254 of the 536 series"; "missing daily precipitation values are counted as 0 inches"; CDG tampering | 25:193-195 | Stl = single station feed | Any two-sided book | **Partly.** Doc 40:320: "the exchange receives MRMS through Sensible Weather; NCEP's published file governs". The missing-data rule for MRMS is not documented in the repo. |
| 21 | New Kalshi listings often do not trade (Saskatchewan; count contracts). | Saskatchewan "zero volume" (25:113); "The risk is that new listings do not trade" (25:590); NYC count contract "no bid, one contract offered at $0.99 and no trades" (40:84-86) | 25:113, 589-590; 36:147-152; 40:84-86 | Liq = CLOB | New series | **Yes, mixed.** RFQ traded 2,755 of 148,746 markets, about 1.9% (my arithmetic, 40:10-11). Count contracts are still empty (40:84-86). |
| 22 | Pairing opposite hedgers mostly buys diversification; its worst-year benefit exists only on an insurer's book, because Kalshi fully collateralizes. | Pair "1.74-1.76" vs two far-apart puts "1.96" capital95/premium; worst year "2.16" vs "3.50"; own-book pairings rank "#10 or lower" | 25:121-135; 25:14 | Cap = full collateral; Hz = month | Station-month books | **No.** |
| 23 | Row-crop rain hedges remove no variance against actual yields. | Out of sample "-0.06 and -0.05" | 14:15 | Stl = O'Hare; Hz = month | Kane Co. IL corn/soy | **No.** Doc 40's ORD site uses the PRF index as target, not yields (40:157). |
| 24 | Bridge insurance abroad fails. | "$1,000 international wire minimum" vs "$16" premium; restricted countries | 25:65, 109-113 | Kalshi jurisdiction rules | Smallholders abroad | Not revisited. Still consistent, since the new class is CONUS-only (40:318). |
| 25 | Lenders are distributors, not buyers of the hedge. | Charge-offs "0.24% in 2011 and 0.25% in 2012" | 25:46-48 | Lender P&L | US ag lenders | Not revisited; not affected by the launch. |

### Where the post-launch revisions are written

- **docs/analysis/40_point_settled_rain_contracts.md**
  - Short answer: lines 5-23.
  - The "What the new contracts change, and what they do not" table: lines 251-260. It revisits claims 3, 6, 7, 9, 12, 17 and 8.
- **docs/research/36_outdoor_business_weather_cover.md**
  - Update: lines 35-46.
  - Key findings: lines 153-156.
  - §10 (lines 943-959) and §11 (lines 961-981) were not rewritten for the launch.
- **docs/research/35_cost_of_capital.md**: update at lines 44-47.
- **docs/final/final_paper.tex**: §7 at lines 216-247, §8 at lines 251-267, conclusion at lines 291-296.
- **Not revisited since the launch**: docs 08, 09, 12 (only the CLOB snapshot was added), 16, 17, 22, 25 and 26.

### Context on "cancellations"

The photo shows rain cover, not cancellations. The project's only cancellation material is the JFK flight-cancellation contract:
- $12,000 for $3M, listed "on a custom basis" with "a market maker agreed in advance to take the other side". It reportedly resolved No.
- Sources: doc 36:909-930 and doc 35:699-713.
- Doc 36:933-934 drew the lesson: "Kalshi will build a made-to-order contract for an institutional member when a market maker agrees to take the other side". The RFQ class is the retail, any-point version of that.

### An uncommitted 2026-12-02 snapshot is in the working tree

`git status` shows modified `data/processed/kalshi_rfq_rain_summary.csv`, `kalshi_rfq_rain_windows.csv` and `kalshi_weather_tracker.csv`, plus a new `kalshi_rfq_rain_traded_kxrfqrain_20261202.csv`. I did not create these; another run of the tracker did.

The KXRFQRAIN row for 20261202T192231Z shows:
- 234,464 markets at 72,286 points
- 4,849 traded, 442,874 contracts
- longest window 25 h (24 h median)
- median traded market 30 contracts
- 84% of contracts on strike zero
- near the farms: 433 markets, 96 contracts (unchanged)
- near Central Park: 1,396 markets, about 737 contracts

There is no KXRFQRAINHOURS row for 12-02.

## B. Earlier project proposals that Kalshi effectively built

1. **Grid-index binaries settled at the farm.** Proposed in doc 17 (P4/P5) and doc 17:16-17. It needed "a settlement source Kalshi does not use today, NOAA's gridded data … 1 contract series per grid".
   - **Built** as USPRECIPTOTAL2: MRMS Pass 2 at a 0.01° cell containing any lat/lon, with one market created per request instead of 36,000 pre-listed series (40:37-42, 316-318).
   - Doc 40:262-265 says so directly.
2. **Finer strikes.** Proposed in doc 17 (P1) at 17:14 and doc 08:18.
   - **Built**: strikes in hundredths of an inch (40:257). The UI default is "Light rain · over 0.10 in".
3. **Two-month or seasonal windows.** Proposed in doc 17 (P2/P3) at 17:15, and as DEMO roadmap item 2 (DEMO.md:54).
   - **Allowed but not built.** Any whole-hour window, "no maximum stated" (40:319). None is longer than 25 h (40:44-45). The UI's "Into next day" toggle fits that cap.
4. **Earlier listing.** Proposed in doc 17:20.
   - **Partly built.** Season-long count contracts are listed six months ahead (35:729-733).
   - RFQ makes listing on demand, but the UI offers near-term day chips only.
5. **A designated drought-side market maker.** Proposed in doc 17:21 and doc 22:16; DEMO roadmap item 7 at DEMO.md:59.
   - **Built in RFQ form.** "a market maker answers with a price" (40:28-29), with a $25,000 accountability level (40:321).
   - It is not drought-specific, and the maker is not public (40:294-295).
6. **Pooled orders** (17:22) and **a subsidy** (17:23): **not built**.
7. **Doc 25's "fix the menu, sell the engine, seed the book"** (25:34-40, 575-628):
   - Fix the menu, "a PRF-grid-settled index that removes station basis" (25:37, 587): **built** via MRMS points.
   - Fix the menu, "A wet-day count" (25:588): **built** as USPRECIPHOURS2 rain-hours (40:40-41, 323) and as the season-long business-hours counts (36:147-152).
   - Fix the menu, "Nov-Feb strip listed before PRF's December 1 close" (25:37, 586): **not built**.
   - 25:185 proposed "an OTC day-count contract priced on nClimGrid-Daily or MRMS history. The settlement version should be frozen, for example MRMS Pass 2". Kalshi built it on-exchange, settled on exactly MRMS Pass 2 (40:26-27).
   - 25:185's single-probability-vector quoting (LMSR) idea is what an RFQ maker's map-wide quote surface amounts to. That is my inference.
   - Seed the book, "an on-exchange two-sided quoter" (25:609; head-to-head #6 at 25:483, #2 data-neutral at 25:544): **effectively built** by the RFQ maker, at a day horizon, not drought-side.
   - Sell the engine: not built by Kalshi. But Kalshi receives MRMS "through Sensible Weather" (40:320), the firm doc 25 cited for embedded guarantees, ranked #4 at 25:481 and named in 25:101, 594 and 612.
8. **Doc 36 §11, "Where it could work"** (36:961-969):
   - "A window with an amount threshold, as insurers sell it" and "Rain amount during service hours" (36:965-966): **built**. The UI offers Morning / Afternoon / Evening / Custom windows plus a rain threshold, at any address.
   - "Size: A $100 to $500 nightly position" (36:969): the UI default is a $20 maximum payout, smaller than proposed.
   - "Season: April to October" (36:968): not targeted.
   - Next step 6, "Price a window contract 'rain of X inches between set hours'" (36:1043-1045): Kalshi now returns that price per address.
9. **The app concept itself.** Doc 18:16: "Click the map or type a latitude and longitude … The settlement station is picked automatically". The overview summarizes it: "A farmer clicks a location and picks any months" (00_OVERVIEW.md:196).
   - Kalshi's Cover page is the same pattern: address, time, threshold, price, on a probability map. It is a single day, not months.
   - Doc 25:209 had already flagged Blanket, a tool that maps a small business's risks to Kalshi contracts, as a competitor to the advisor.
10. **Point settlement as the roadmap next step.** DEMO.md:61, roadmap item 10, and doc 40:299-302 "Ask for a month". The request path now exists in the UI. Whether it accepts a 720-hour window is the open test.