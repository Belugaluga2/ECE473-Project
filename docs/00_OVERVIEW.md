# Project Overview: Milestone 1 (Research Foundation), Milestone 2 (Contract Design & Platform), and the PRF Companion

**Kalshi Cover (2026-12-02, [doc 41](analysis/41_kalshi_cover.md)).**
- **The release.** Kalshi sells the point-settled rain contracts of doc 40 to the public as "Cover" (kalshi.com/weather, first reported 2026-11-30): an address, a day or part of one, and a rain threshold, priced by a market maker on request. A sister page covers concert cancellations. There is no product for cancelled markets or businesses.
- **The catch for farms.** Kalshi's market-creation API accepts windows of at most one local day, so the month-long contract doc 40 tests cannot be requested. Drought cover through Kalshi is still not possible.
- **How Kalshi got around our findings.** It changed the settlement, the horizon and the market structure at once, and aimed at a different buyer: settle at the buyer's cell, create markets on request, price a day off the forecast, target people with no subsidized alternative. Our farm conclusions hold. Our modelling never covered forecast-priced day cover for consumers.
- **First prices** (5,068 settled markets, 14 days, about 5 effective, nearly all before the consumer page): the side that took quotes (taken to be the requesters) came out ahead overall; those who bought rain cover got back $1.13 per dollar paid. Too thin to measure a load; doc 9's $1.09 for monthly contracts stays.
- **Paper.** Sections 1, 2, 7 and 8, the conclusion and the Figure 2 caption were edited for the window cap and the first prices; [final/README.md](final/README.md) has the sources.

**Completion pass (2026-11-29).** Read this first if you are picking the project up now.
- **Final report draft:** [final/final_paper.pdf](final/final_paper.pdf) ([TeX](final/final_paper.tex)), with a source for every number in [final/README.md](final/README.md). Due 2026-12-15.
- **One tree.** This branch merges the expansion and intermediary research (docs 25-26), the paper-evidence studies (docs 30-34) and the follow-up research (docs 35-37), which had been on three separate branches.
- **New results:** the two capital-cost figures are reconciled ([doc 38](analysis/38_capital_cost_reconciliation.md)); docs 35-37 were independently checked ([doc 39](analysis/39_fact_check_docs_35_37.md)); Kalshi's new point-settled rain contracts are documented and tested against the farm's PRF grid ([doc 40](analysis/40_point_settled_rain_contracts.md)); a third order-book snapshot was added to [doc 12](analysis/12_post_rewards_liquidity.md).
- **Direction:** farming stays the core. New York restaurants and shops are a short contrast case in the paper, not a second product.
- See [Completion pass](#completion-pass-2026-11-29) for the numbers.

**Paper evidence branch (2026-11-22):** [entry guide](PAPER_EVIDENCE_GUIDE.md),
[doc 30: actual PRF curves and matched-budget diagnostics](analysis/30_matched_premium_drought.md),
[doc 31: Chipata public-data feasibility](analysis/31_chipata_index_feasibility.md),
[doc 32: PRF-kept add-ons and loss audit](analysis/32_prf_addons_and_loss_audit.md),
[doc 33: capacity requirements](analysis/33_liquidity_requirements.md),
[doc 34: direct risk optimization](analysis/34_direct_tail_optimization.md), and
[outreach drafts and calculation sources](OUTREACH_AND_HANDOFF.md).
These are exploratory, preserve the companion, and do not demonstrate a general
advantage over PRF or observed farm-income protection. Doc 26's direct buyer cost is
corrected to the existing **1.09 all-in modeled reference**, charging taker fees once.
Keeping PRF and spending extra gives modest, valuation-dependent Albuquerque improvements;
Dallas worsens residual variation and San Antonio is mixed. These are proxy sensitivities,
not validation against farm income. Small add-on depth requirements differ from those
of the earlier full-size portfolios; missing useful offers are recorded separately.
Doc 32 also audits individual matched-budget wins against all six loss definitions:
some years improve, including an existing-strike Albuquerque example, while worst-five
loss-year protection remains worse for those frozen replacements under feed valuation.
Doc 34 optimizes quantities directly against bad-year net outlays and selects methods
using earlier validation years. It improves the unlimited-depth Albuquerque add-on
relative to target fitting, but the benefit is modest; saved depth and price/loss
sensitivities weaken it. No primary selected result has a strictly positive lower
CVaR-improvement bound.

**Project:** Agricultural Risk Management & Weather Derivative Replicating Platform (ECE473, Maya / Evan / Jack)
> **Current direction (2026-11-13): the PRF Companion and drought-weighted contract design.** Milestone I ruled out replacing subsidized PRF with Kalshi's current rain contracts. Milestone II tested using Kalshi in months the sample farmers did not select under PRF: the companion's holdout rain-payout HE is 0.61 (doc 21), while saved order-book depth limits usable size (doc 22). The next study designed other payout shapes (doc 23), then corrected its apparent convex liquidity advantage with an equal-premium comparison and a modeled farmer-utility test (doc 24). This is a sequence of tests, not evidence yet that farm income improves. Read the [November 12 update](milestone2/milestone2_update.pdf), [demo guide](DEMO.md), and [agent handoff](../AGENTS.md) for the current presentation path.

**Timeline:**
- 2026-10-29: Milestone 1 done (all 9 proposal cells plus two extra research questions, docs 01-10).
- 2026-11-02: Milestone 2 prep (docs 11-14: fact-check, post-rewards liquidity, rain-to-loss model, row crops). The team agreed to stop trying to *replace* PRF with Kalshi; docs 01-14 are background for that decision.
- 2026-11-05: Milestone 2 built as planned in the submitted Milestone I (docs 15-20) plus the PRF Companion showcase (docs 21-22). Summary and write-up: [MILESTONE_2.md](MILESTONE_2.md); see [Milestone 2 results](#milestone-2-results-2026-11-05).
- 2026-11-08: Exotic payoffs (doc 23): nine payoff shapes replicated from the ladder, their error waterfall, executable prices on the 2026-11-02 book, and a product designer (`platform.exotic_quote`, `POST /api/exotic`). See [Exotic payoffs](#exotic-payoffs-2026-11-08).
- 2026-11-09: Contract design (doc 24): the shapes re-compared at equal premium (the convex depth advantage disappears), a holdout term sheet, the expected-utility-optimal payout on the ladder (a deep-drought digital at Kalshi's load; the exponential and quadratic shapes capture 90%+ of its value, linear two thirds), the designer and a shape comparison in the app, and an advisor that designs a contract from a sentence (`advisor.py`, Claude with the project's tools when a key is set). See [Contract design](#contract-design-and-the-advisor-2026-11-09).
- 2026-11-20: Intermediary economics (doc 26): what the middle seat of the two-way market costs, earns and loses for a Kalshi maker, a lean carrier and a fronted insurer/MGA. See [Intermediaries](#intermediaries-and-capital-2026-11-20).
- 2026-11-20: Doc 25 second pass: lenders are distributors, not hedgers; Kalshi nets same-event collateral; head-to-head of 17 strategies finds a loose pack led by 508(h), structuring software and a snow Companion, with own-book pairings at #10 or lower. Three independent logic reviews: sound with fixes, applied.
- 2026-11-19: Expansion research (doc 25): bridge insurance for uninsured farmers fails abroad and needs a wholesale buyer at home; pairing opposite weather hedgers mostly buys ordinary diversification, with its real value in the worst year and only on an insurer's own book (Kalshi fully collateralizes). Ranked: wholesale Companion to lenders/co-ops, a city snow book, then a south-central winter rain pairing. See [Expansion research](#expansion-research-2026-11-19-second-pass-2026-11-20).
- 2026-11-12: Milestone II update ([TeX](milestone2/milestone2_update.tex), [PDF](milestone2/milestone2_update.pdf)) connects the original benchmark, companion and drought-weighted design for the course submission.
- 2026-12-02: Kalshi Cover (doc 41): the consumer page on the point-settled contracts; the creation API caps windows at one day; first 14 days of prices; farm short-window base rates; doc 40 and the final paper corrected.
- 2026-11-29: Completion pass: branches merged into one tree; capital-cost figures reconciled (doc 38); docs 35-37 checked (doc 39); Kalshi's point-settled rain contracts and a farm-settlement test on NOAA MRMS (doc 40); third order-book snapshot (doc 12); final report drafted (`docs/final/`). See [Completion pass](#completion-pass-2026-11-29).
- 2026-11-28: Two follow-up questions for the final paper. Doc 35 asks what a seller of rain cover would charge for the cash locked in Kalshi's fully collateralized contracts. Docs 36-37 ask whether New York City restaurants and shops could use Kalshi's daily rain and daily high-temperature contracts as weather cover. See [Follow-up research](#follow-up-research-2026-11-28). Doc numbers 25-34 are used by parallel work on other branches, so these start at 35.

Every research document has a numbers table that gives a source for each number. Documents marked **VERIFIED** were re-checked line by line by an independent fact-checking pass. The others were not fact-checked because the run was trimmed to save usage, so check their key numbers before presenting.

## Where everything lives

| Proposal cell | Owner | Document | Status |
|---|---|---|---|
| W1 Farm exposures | Jack | [research/04_representative_farms.md](research/04_representative_farms.md), [farms.yaml](../data/scenarios/farms.yaml) | done, fact-checked 2026-11-01 (doc 11) |
| W1 PRF rules and payout math | Maya | [research/01_usda_prf_mechanics.md](research/01_usda_prf_mechanics.md), [prf_rules.yaml](../data/processed/prf_rules.yaml) | done, fact-checked 2026-11-01 (doc 11) (74 worked values match the calculator) |
| W1 Farmer scenarios: premiums, payouts, uncovered loss | Evan | [analysis/04b_farm_scenario_results.md](analysis/04b_farm_scenario_results.md) | done (uses per-farm forage elasticities from doc 03b) |
| W2 Weather data and the CPC-to-NCEI change | Jack | [analysis/06b_index_validation.md](analysis/06b_index_validation.md) | done |
| W2 Kalshi weather markets: cost and trading | Maya | [research/05_kalshi_weather_markets.md](research/05_kalshi_weather_markets.md), [analysis/05b_kalshi_liquidity_stats.md](analysis/05b_kalshi_liquidity_stats.md) | done, fact-checked 2026-11-01 (doc 11) |
| W2 Settlement: what proof each side uses | Evan | [research/06_settlement_and_data_sources.md](research/06_settlement_and_data_sources.md), [analysis/06c_station_vs_kalshi_settlement_check.md](analysis/06c_station_vs_kalshi_settlement_check.md) | done, fact-checked 2026-11-01 (doc 11) |
| W3 Geographic basis risk | Jack | [analysis/07_geographic_basis_risk.md](analysis/07_geographic_basis_risk.md) | done |
| W3 Replication quality across locations | Maya | [analysis/08_replication_quality.md](analysis/08_replication_quality.md) | done |
| W3 PRF payouts vs Kalshi payouts | Evan | [analysis/09_payout_comparison.md](analysis/09_payout_comparison.md) | done |
| Extra: how rainfall moves crop yields ($ per inch) | team | [research/03a_rain_yield_corn_soybean.md](research/03a_rain_yield_corn_soybean.md), [research/03b_rain_yield_forage_and_other_crops.md](research/03b_rain_yield_forage_and_other_crops.md) | corn/soy VERIFIED; forage and other crops done, fact-checked 2026-11-01 (doc 11) |
| Extra: how farmers buy weather insurance today | team | [research/02_how_farmers_buy_weather_insurance.md](research/02_how_farmers_buy_weather_insurance.md) | done, fact-checked 2026-11-01 (doc 11) |
| Literature review and prior art | team | [research/10_literature_review.md](research/10_literature_review.md), [references.bib](research/references.bib) | VERIFIED |
| M2 W4 Optimizer: lowest-error / lowest-cost portfolio | Jack | [analysis/15_hedge_optimizer.md](analysis/15_hedge_optimizer.md) | done 2026-11-05 |
| M2 W4 Decompose the hedge error | Maya | [analysis/16_error_budget.md](analysis/16_error_budget.md) | done 2026-11-05 |
| M2 W4 Exposures that fail; proposed contracts and mechanisms | Evan | [analysis/17_contract_gaps_and_proposals.md](analysis/17_contract_gaps_and_proposals.md) | done 2026-11-05 |
| M2 W5 Live-price backend and farmer screen | Jack, Maya | [analysis/18_platform.md](analysis/18_platform.md) | working prototype (`python scripts/run_app.py`) |
| M2 W5 Test the app against the USDA benchmark | Evan | [analysis/19_app_test.md](analysis/19_app_test.md) | done 2026-11-05 |
| M2 refinements from the submitted M1 update: complement PRF, CPC as-paid backtest | team | [analysis/20_complementing_prf.md](analysis/20_complementing_prf.md) | done 2026-11-05 |
| M2 showcase: PRF Companion (app tab) | team | [analysis/21_prf_companion.md](analysis/21_prf_companion.md), [DEMO.md](DEMO.md) | working prototype |
| M2 showcase follow-up: liquidity, cover design, excess rain, two-month what-if | team | [analysis/22_making_it_better.md](analysis/22_making_it_better.md) | done 2026-11-05 |
| M3 direction: exotic payoffs (insurance derivative layer on binary contracts) | team | [analysis/23_exotic_payouts.md](analysis/23_exotic_payouts.md) | done 2026-11-08 |
| M3: contract design (equal premium, holdout term sheet, utility-optimal payout), the designer tab and the advisor | team | [analysis/24_contract_design.md](analysis/24_contract_design.md) | done 2026-11-09 |
| Expansion research: uninsured farmers, multi-sector weather market maker, counterparty netting backtest | team | [analysis/25_weather_hedging_expansion.md](analysis/25_weather_hedging_expansion.md), notes in [research/expansion_notes/](research/expansion_notes/) | draft, second pass and logic reviews 2026-11-20 |
| Expansion follow-up: the two-way market structure, and the capital, costs, gains and losses of an insurer or other intermediary | team | [analysis/26_intermediary_capital.md](analysis/26_intermediary_capital.md) | draft 2026-11-20 |
| Paper evidence: matched-premium diagnostics, PRF-kept add-ons and loss audit, capacity requirements, direct tail optimization; Chipata index pilot | Maya | [analysis/30](analysis/30_matched_premium_drought.md), [32](analysis/32_prf_addons_and_loss_audit.md), [33](analysis/33_liquidity_requirements.md), [34](analysis/34_direct_tail_optimization.md), [31](analysis/31_chipata_index_feasibility.md); [PAPER_EVIDENCE_GUIDE.md](PAPER_EVIDENCE_GUIDE.md) | exploratory, 2026-11-22; evaluation years already inspected |
| Follow-up: cost of capital locked in Kalshi collateral | team | [research/35_cost_of_capital.md](research/35_cost_of_capital.md), `scripts/run_cost_of_capital.py` | DRAFT; model re-run and Kalshi's filings read 2026-11-29; other outside facts checked against search summaries only (doc 39) |
| Follow-up: weather cover for outdoor restaurants and shops, New York City first | team | [research/36_outdoor_business_weather_cover.md](research/36_outdoor_business_weather_cover.md), [analysis/37_nyc_weather_activity.md](analysis/37_nyc_weather_activity.md), `scripts/run_nyc_weather_activity.py` | DRAFT; every computed number matches the committed outputs and one comparison was withdrawn (doc 39); outside facts checked against search summaries only; activity data are proxies, not sales |
| Reconciliation of the two capital-cost figures (docs 26 and 35) | team | [analysis/38_capital_cost_reconciliation.md](analysis/38_capital_cost_reconciliation.md), `scripts/run_capital_reconciliation.py` | done 2026-11-29; both published figures reproduced |
| Independent check of docs 35-37 | team | [analysis/39_fact_check_docs_35_37.md](analysis/39_fact_check_docs_35_37.md), reports in [research/factcheck_notes/](research/factcheck_notes/), code in `scripts/experiments/nyc_factcheck/` | done 2026-11-29, with stated limits |
| Kalshi's point-settled rain contracts; settling at the farm on NOAA MRMS | team | [analysis/40_point_settled_rain_contracts.md](analysis/40_point_settled_rain_contracts.md), `scripts/run_mrms_basis.py`, `scripts/track_kalshi_weather.py`, `scripts/pull_mrms_points.py` | first look 2026-11-29; six years, eight sites; independently recomputed 2026-11-29 |
| Kalshi Cover: what it sells, how it got around our findings, first prices, farm short windows | team | [analysis/41_kalshi_cover.md](analysis/41_kalshi_cover.md), notes in [research/cover_notes/](research/cover_notes/), `scripts/run_rfq_pricing.py`, `scripts/run_short_window_cover.py` | first look 2026-12-02; prices are 14 days, mostly before the consumer page |
| Final report | team | [final/final_paper.pdf](final/final_paper.pdf), [final/README.md](final/README.md) | complete draft 2026-11-29; due 2026-12-15 |

## Study sites

Seven PRF sites pair a Kalshi monthly-rain settlement station with a PRF-heavy county. Chicago is a row-crop contrast. Coordinates and IDs are in `src/agri_hedge/locations.py`; grid IDs are in `data/processed/study_grids.csv`.

| Site | Kalshi series | Station | Farm county | Land use | Station-to-farm | Kalshi history |
|---|---|---|---|---|---|---|
| DFW | KXRAINDALM | DFW airport | Parker Co., TX | hay + grazing | 46 mi | since Nov 2025 |
| SAT | KXRAINSATXM | San Antonio Intl | Atascosa Co., TX | rangeland | 45 mi | first month Nov 2026 |
| OKC | KXRAINOKCM | Will Rogers | Grady Co., OK | pasture + hay | 30 mi | first month Nov 2026 |
| SGF | KXRAINSGFM | Springfield MO | Dade Co., MO | fescue hay + pasture | 29 mi | first month Nov 2026 |
| DEN | KXRAINDENM | Denver Intl | Elbert Co., CO | shortgrass rangeland | 47 mi | since Nov 2025 |
| ABQ | KXRAINABQM | Albuquerque Intl | Torrance Co., NM | arid rangeland | 53 mi | first month Nov 2026 |
| TPA | KXRAINTPAM | Tampa Intl | Hardee Co., FL | bahiagrass pasture | 55 mi | first month Nov 2026 |
| ORD (contrast) | KXRAINCHIM | O'Hare (Midway before Sep 2026) | Kane Co., IL | corn/soy | 26 mi | since Jun 2025 |

## Headline findings

### 1. How farmers buy weather insurance today (doc 02)
- Farmers buy federal crop insurance from 12 private insurance companies through licensed agents. USDA's Risk Management Agency (RMA) writes and prices the policies, and taxpayers paid 62.9% of 2025 crop insurance premiums.
- Pasture, Rangeland, Forage (PRF) is the largest product under USDA's Rainfall Index plan (Annual Forage and Apiculture also use it, $1.7B of 2025 liability between them). It insures grazing and hay land, not row crops, so it is our benchmark. In 2025 it covered 298 million acres and $6.55 billion of liability.
- PRF is a very good deal for ranchers. Over 2015-2025 they got back $2.11 in payouts for every $1 they paid, because the subsidy is 51-59% of premium. Payouts beat premiums in 43 of 44 states.
- A free USDA drought program, the Livestock Forage Disaster Program, pays on the US Drought Monitor and stacks with PRF. It paid $1.78 billion in FY2023 (inflation-adjusted, base year not stated by CRS).
- Row-crop farmers mostly buy yield or revenue policies that pay on actual losses, not on rainfall.

### 2. How PRF pays (docs 01, 04b)
- Payout for each chosen two-month interval = max(0, (trigger − index) / trigger) × policy protection. The trigger is the coverage level times 100, and the index is the grid's rainfall as a percent of normal.
- Policy protection = acres × county base value × coverage level × productivity factor × percent of value allocated to the interval. Payouts do not depend on the rancher's actual loss.
- Ranchers must pick at least two non-overlapping intervals, at least 10% each, with a cap of 50-70% per interval by state. Jan-Feb is capped at 25% from 2027.
- Our calculator reproduces the USDA handbook example and every published payment factor checked. All 11 representative farms come out ahead long-run, at loss ratios of 0.70-0.86 on the full premium.

### 3. Weather data (docs 06, 06b)
- PRF paid on NOAA's Climate Prediction Center (CPC) gridded rainfall through crop year 2026. From crop year 2027 it pays on NOAA NCEI's nClimGrid data averaged into the same 0.25-degree grids.
- USDA's online PRF tool now shows a recomputed NCEI history. It is not what ranchers were actually paid. It differs from the paid indexes by 12.6 index points on average for 2021-2026.
- Our CPC rebuild reproduces the paid final indexes almost exactly (mean error 0.002 points over 854 values). The team has both regimes for backtests.

### 4. Kalshi weather markets (docs 05, 05b, 06c)
- Kalshi is a CFTC-regulated exchange. It lists monthly rainfall ladders for about 35 cities, as "more than X inches" binary contracts at whole inches, usually 1 to 7. Each settles on one NWS airport station's daily climate report.
- The fee is round-up(0.07 × contracts × price × (1 − price)), charged to takers only. For example, 100 contracts at 20 cents cost $20 plus a $1.12 fee.
- Station data reproduce all 922 settled monthly-rain outcomes checked, so backtests with station data are reliable.
- Five of our seven PRF sites only got markets on 2026-10-25. Only Dallas and Denver have about a year of trading history.
- Depth is tiny. Dallas's November 2026 book held about $436 of drought payout across all strikes. Larger books at the new cities sit on liquidity rewards that ended 2026-11-01.
- Cheap longshots are overpriced. Contracts under 20 cents averaged 4.7 cents but paid out only 1.6% of the time.
- There is no strike below 1 inch. At Denver and Albuquerque the 1-inch contract is already below the median month for most of the year, so dry-month triggers are missing.

### 5. The gaps (docs 07, 08)
- **Geography:** an airport gauge tracks its own PRF grid closely (correlation 0.92-0.97). It tracks the farm grid 24-58 miles away less well (0.74-0.89), with a 17% chance PRF pays when the station signal does not. Correlation decays with an e-folding distance of about 256 miles.
- **Coverage:** only 7.4% of US PRF grids lie within 50 miles of a Kalshi rain station. The median grid is 171 miles away.
- **Replication:** the best mix of today's Kalshi contracts captures about 43% of the variance of PRF payouts (hedge effectiveness 0.43). An ideal contract on the station's own two-month index would reach 0.73.
- **Error breakdown:** effectiveness falls from 1.0 to 0.73 from geography and gauge-versus-grid, then to 0.54 because Kalshi contracts are monthly while PRF intervals are two months, then to 0.43 from whole-inch strikes. Arid sites lose most to strike binning.
- **Tails:** the Kalshi ladder rarely misses a PRF payout (1%). But it often pays in years PRF does not, and it pays only 62% of PRF's payout in deep droughts.
### 6. What farmers get paid and what it costs: PRF vs Kalshi (doc 09)
- **Payouts, 2015-2025:** across the 11 farms, PRF as actually paid totaled $1.10 million and the matching Kalshi hedges would have paid $1.20 million. Only 70% of PRF's dollars were matched in the same year.
- **Timing:** the median correlation between the two yearly payout streams is 0.40 per farm. In 39 farm-years Kalshi paid without PRF, and in 13 PRF paid without Kalshi. The largest single miss was the Hardee hay farm in 2021, $37,300 short.
- **Cost per $1 of expected payout:** PRF costs the rancher about $0.61 after subsidy, while the Kalshi hedge costs about $1.09 (range $0.89 to $1.31 across pricing assumptions). For all 11 farms together, the hedges cost $107,500 a year against $56,000 of PRF premiums, or 1.9 times more.
- **Subsidy:** before subsidy PRF costs $1.28 per $1 of expected payout, which is more than Kalshi. Matching PRF's net benefit would take a Kalshi subsidy of about $44,600 a year, 41% of the hedge cost.
- **Pricing:** drought (NO) contracts traded slightly below fair value, not above it. The longshot overpricing applies to the YES side. The bid-ask spread is the largest trading cost, and fees add only 1.6 to 4.2% of the premium.
- **Depth:** Dallas farms could fill only 10 to 17% of their hedge from today's order book, and Denver 46%. The new cities looked deeper only because of liquidity rewards; after they ended on 2026-11-01, drought depth at the five new cities fell 94% and all 11 farms together can fill 20% of their hedge at a sensible price, down from 56% (doc 12).

### 7. How rain moves crop yields (doc 03a VERIFIED, doc 03b)
- **Hay and pasture:** one extra inch of spring rain (April to June) adds about 2 to 4% to hay yield in Texas, Oklahoma, and Missouri, or about $5 to $10 per acre. Florida hay barely responds (+0.5%).
- **Dry rangeland:** dry places respond more in percentage terms. Elbert County, Colorado gains about 6 to 8% per inch of April-July rain, and Torrance County, New Mexico about 7 to 10%.
- **Timing:** spring rain drives forage almost everywhere. Late-summer intervals matter in New Mexico, and fall rain barely helps.
- **PRF vs actual loss:** valued at grazing cash rent, PRF pays 2 to 43 times the forage loss per index point. Valued at the cost of replacement hay, it roughly matches the loss on Plains and Southwest grazing farms.
- **Other crops:** about 0.7 of an extra inch of in-season rain is used by the crop. That makes an inch worth about 3.2 bushels of Kansas wheat (about $20 per acre) and 6.6 bushels of sorghum (about $30). Rice is fully irrigated and does not respond.
- **Corn:** one extra inch of July rain near normal adds about 3 to 7 bushels per acre, or 2 to 3.5% of yield. That is about $24 to $33 per acre at $4.70 corn.
- **Asymmetry:** dry hurts more than wet helps. In Illinois, 2 inches below normal in July costs about 17.5 to 22.6 bushels per acre depending on the model, while 2 inches above gains about 6.
- **Soybeans:** August rain matters most, at about 1 to 2 bushels per acre per inch, or roughly $13 to $23 per acre at $12 soybeans.
- **Excess rain:** too much rain also hurts. May rain lowers corn yields, and extreme wet seasons cut maize yields about as much as extreme droughts.
- **Irrigation:** irrigated acres barely respond to rain. That covers 13.6% of US corn but 52.7% of Nebraska corn.

### 8. Prior art (doc 10, VERIFIED)
- Luo studies Kalshi temperature contracts and finds basis risk rises with distance. Iturbide studies New York City daily rain and finds the contract is well calibrated, but 69% of payouts land on days with no loss.
- Neither study covers monthly rain ladders, agriculture, or a PRF benchmark. That is our gap.

## What this means for Milestone 2
- **Market gaps:** the biggest fixable gaps are contract design, not geography. Two-month or seasonal contracts would recover about 0.19 of effectiveness. Strikes below 1 inch, or 0.25-inch steps, would recover about 0.11 and matter most at arid sites.
- **Subsidy:** Kalshi cannot beat subsidized PRF on cost for the same risk. Realistic niches are coverage above what PRF allows, periods or perils PRF leaves open, row-crop rain risk (especially excess rain), and producers who cannot buy PRF.
- **Liquidity:** today's books cannot fill even one small ranch's hedge. The platform needs a liquidity plan, such as market-maker partners or pooled orders.

## Milestone 2 prep (2026-11-02)
Each item below was done by two independent agent runs and then checked by a separate reviewer, who reran the code, spot-checked the numbers, and picked the better run.

- **Fact-check (doc 11):** about 75 claims checked across docs 01-06. Corrections: doc 02's 2023 crop-book row (now $181.6B liability, 62.6% subsidy share), "only rainfall-index policy" (fixed above), the LFP units, the Kalshi designation date, and the 1-contract fee example. Doc 04 county loss ratios and the doc 05 longshot result got clarifications. Every PRF headline number reproduced (`scripts/factcheck_sob.py`). Still unverified: Luo's SSRN numbers and the California Jan-Feb exception.
- **Hay prices:** farms.yaml was already right. 130/88/113 are NASS's final 2025 prices; the 136/90/114 in Crop Values were preliminary. Doc 03b and its CSV were moved to the final prices (hay $/inch falls 1-4%). Doc 04b is unchanged.
- **Post-rewards liquidity (doc 12):** drought payout buyable at $0.95 or less at the five new cities fell from $89,391 to $5,776 (-94%). All 20 rewarded series lost depth, and 13 of 16 unrewarded series gained. Unsubsidized depth is about $400-3,000 of drought cover per city per month. This is one snapshot, 22 hours after the rewards ended.
- **Rain-to-loss model (doc 13, `loss_model.py`):** turns a farm and its rainfall into dollars of loss, with timing weights, dry/wet asymmetry, a wet plateau, an irrigated share, and corn/soy support. It also gives marginal $ per index point, which the optimizer will need. Over 2015-2025, PRF and the Kalshi hedges each pay about 7x modeled loss at rent value, but cover only about 58% of in-year loss at replacement-hay value. Median correlation with modeled loss: PRF 0.78, Kalshi 0.52; Kalshi is close to useless in Florida. In the check against NASS state hay yields (correlation 0.34-0.57) the model overstates the size of swings.
- **Row crops (doc 14):** against actual Kane County yields, Chicago July/August rain hedges remove no variance (leave-one-year-out effectiveness about -0.06). In 2012, O'Hare got near-normal July rain while Kane corn fell 37.5 bu/ac. The excess-rain side does not help either. Only 7.1% of corn and soy acres lie within 50 miles of a Kalshi rain station, and none of Iowa, Nebraska or the Dakotas within 100. Verdict: not a main Milestone 2 direction with today's contracts; defensible only as a contract-design study (area index, heat or multi-month windows, Corn Belt stations).

## Milestone 2 results (2026-11-05)
All numbers: 11 farms, NCEI PRF index, 1951-2025, hedge effectiveness (HE) out of sample (leave one year out).

- **Optimizer (doc 15):**
  - The efficient frontier includes prices, fees, capital and order-book depth.
  - The lowest-error hedges cost $104,970 a year (doc 09 priced the same hedges at $107,500).
  - The cheapest hedge with 90% of the best fit costs $81,516 with the same out-of-sample HE (0.36 vs 0.37).
  - In-sample HE overstates real HE by about 40%.
- **Error breakdown (doc 16):** HE falls from 1.00 to 0.17:
  - geography -0.35, settlement source -0.13 (together two thirds of the total loss);
  - monthly instead of two-month contracts -0.19;
  - whole-inch strikes about 0 out of sample;
  - order-book depth -0.16;
  - a budget equal to the PRF producer premium -0.01.
- **Gaps and proposals (doc 17):**
  - 3 of 36 insured windows replicate well today. Summer convective and monsoon rain fails.
  - Two-month contracts raise pooled HE from 0.34 to 0.48. Half-inch strikes do not help.
  - Binaries on the farm grid's PRF index reach 0.98, but that is PRF without the subsidy.
  - The busiest leg needs 5-28x today's sensible depth.
  - Mechanisms: earlier listing, a drought-side market maker, pooled orders.
- **Platform (doc 18):**
  - A farmer clicks a location and picks any months.
  - The app prices from live Kalshi books where listed and estimates elsewhere (flagged).
  - It returns a verdict, frontier, backtest, order ticket and PRF comparison.
- **App test (doc 19):**
  - Recommended hedges cost 1.71x PRF producer premiums (median) and copy a bit over a third of PRF's swings (median HE 0.38).
  - Median HE is 0.47 within 25 miles of a station and 0.15 beyond 100 miles.
  - On 2026-11-05 no month after the current one was listed, so no real season could be priced live.
- **Complementing PRF (doc 20):**
  - Months PRF leaves uncovered (mostly Nov-Feb) hedge best: median HE 0.52, December 0.68.
  - A top-up above PRF's 90% cap copies poorly (0.14).
  - Excess-rain cover needs two-month contracts (0.22 to 0.40).
  - Backtests on the CPC index PRF actually paid give the same picture, slightly lower.
- **Showcase, PRF Companion (doc 21):**
  - Keeps PRF and covers the months it leaves open.
  - Recommended for 9 of 11 farms.
  - Median HE 0.66 on unseen years (0.61 on the 2001-2025 holdout), against 0.38 / 0.23 for hedging PRF's own intervals.
- **Making it better (doc 22):**
  - Liquidity is now the binding limit: capped at today's near-fair depth, companion HE falls from 0.67 to 0.18; 5-10x today's depth restores it.
  - Today a rancher keeps 90% of the fit on about a fifth of the requested cover; the app shows the depth check and suggested size.
  - Payout design matters little (keep PRF-style linear at 90%). Excess-rain cover is offered where its HE is at least 0.5.

## Exotic payoffs (2026-11-08)
Doc 23. Nine payoff shapes (linear, layered escalator, quadratic, exponential, step-up tiers, capped, drought plus excess rain, the farm's doc-13 loss curve, a persistent-drought bonus), same farms and years, HE out of sample.

- **Single-month station-settled shapes can be spanned by long NO and YES contracts** on the listed strike bins, sometimes with a cash leg. A fully filled portfolio matches the binned station payout; the farmer still bears station-to-farm basis risk, and the saved books often cannot fill the full order.
- **Binning is the only replication error for such products and it hits convex shapes hardest:** whole-inch strikes span 89% of the linear shape's variance, 80% of the quadratic, 63% of the exponential; half-inch strikes give 97 / 94 / 86%.
- **The data-optimal station payout is convex even for a linear farm payoff** (first drop 2.3x the next ones; 52 of 62 months), because a very dry airport month almost surely means a dry farm while a 2-3 inch month says little.
- **Farm-settled, convex shapes lose more to geography and the monthly split** (pooled HE at Kalshi strikes 0.36 linear, 0.26 quadratic, 0.19 exponential). At the same maximum payout, they require fewer contracts and can look better at the saved book's depth (0.22 layered vs 0.19 linear; layered wins 31 of 36 windows). Doc 24's equal-premium test reverses that impression: convex shapes beat linear in 0 of 36 windows and have less pooled HE per premium dollar. Do not present the same-payout comparison as a liquidity advantage.
- **Small executable size:** a modeled $6,000 quadratic November contract at Dallas pays $3,727 at 1 inch or less and $862 at 1-2 inches. The 2026-11-02 saved book fills only 13% near fair value; the largest fully fillable size is $595. The full $6,000 term sheet is not an executable quote.
- `platform.exotic_quote` / `POST /api/exotic` writes the term sheet, the replicating ticket from live or saved books, and the farmer's basis risk.

## Contract design and the advisor (2026-11-09)
Doc 24. Same farms and years; CRRA farmer with risk aversion 2, a 20% price load (Kalshi's all-in cost) and wealth of twice the month's insured value as the base case.

- **At equal premium the convex shapes' depth advantage disappears.** Scaled to the linear shape's premium they beat it at today's depth in 0 of 36 windows (31 / 25 / 22 at the same maximum payout) and need more contracts and more issuer capital per premium dollar. Doc 23's result was about limit per contract, not fit per dollar.
- **The term sheet is stable out of sample** (bin payouts move 0.02 per $1, premiums 1%); the farmer's basis risk is worse on 2001-2025 (linear 0.52 to 0.41, quadratic 0.43 to 0.25; Nov-Jan 0.65 to 0.56 and 0.56 to 0.48), the same whether the bins are fitted on the training years or on all years.
- **The utility-optimal payout is doc 23's convex ladder at a fair price and a deep-drought digital at Kalshi's load:** 5 bins paying for 28% of the month's value with no load, 1 bin for 7% at a 20% load (CE gain 1.0% of value; 21 of 132 farm-months buy nothing). The exponential shape captures 93% of the optimum's value, the quadratic 90%, PRF's linear shape 67%; the raw optimum overfits (the exponential beats it out of sample in 42 of 132 farm-months), so the product is a smooth convex shape sized at about a quarter of the month's value for a 7-8% premium.
- **In the app:** a "Design a contract" tab (nine shapes, term sheet, ticket, fill, basis risk, and equal-payout/equal-premium comparison) and an "Ask the advisor" tab. `?demo=exotic` runs the designer. `?demo=advisor` runs the rule-based path. The Claude tool-use path has scripted-client tests but was not tested against the live API; crop value defaults are rough and unverified (doc 24).

## Expansion research (2026-11-19, second pass 2026-11-20)
Doc 25. Six web research tracks (uninsured farmers, venues, ski/snow, market-maker model, other sectors) plus a netting backtest on 1951-2025 station data (`scripts/run_expansion_netting.py`), then four independent gap reviews (products and business models, segments and geographies, data and contract design, risks and fact-check).

- **Bridge insurance abroad is a no.** Kalshi restricts the best-studied index-insurance countries, its one non-US farm-region contract (Saskatchewan) has never traded, and smallholder premiums (about $16) are about 60x below Kalshi's $1,000 wire minimum. At home it needs a wholesale buyer: deferring premium to harvest raised take-up from 5% to 72% in Kenya (Casaburi & Willis 2018).
- **Pairing opposite hedgers mostly buys diversification.** A same-station farmer put plus venue call needs 1.74 capital95 per premium against 3.57 for one put, but two farmer puts 1,000+ mi apart already need 1.96. The opposite-side benefit is in the worst year (2.16 vs 3.50) and exists only on an insurer/MGA book, since Kalshi fully collateralizes.
- **Climate drift and ENSO are common factors that pooling cannot remove.** Recent-window or trend pricing brings pair loss ratios to 1.01-1.05. With ONI at +2.46 (Aug-Oct 2026), history-priced Texas/Southeast winter wet calls are 35-48% underpriced.
- **Ranking:** (1) wholesale Companion to ag lenders, co-ops and hay buyers plus structuring software; (2) Northeast/Midwest city snow book on an insurance balance sheet; (3) south-central winter rain pairing with feedlots, construction and wet-book insurers as the wet side. Pilot: zero-basis weather promotions at a Kalshi station. Drop: international retail, ski resorts, single restaurants, temperature books on Kalshi.
- **Fact-check corrections:** individual farmers need over $5M invested (hedging) to be eligible contract participants for OTC swaps; Kalshi lists 536 climate series, including 36-city daily rain and resort-reported snow (some settled on Vail's own reports); daily rain rules count missing data as 0 in, which pays the dry side.
- **Demand, from measured losses (2026-11-19).** OpenTable 2025-26 daily data: a day with at least 0.10 in of airport rain cuts seated diners 4.4% (3.3-5.5%), dinner-hour rain 6.5%, with no rebound; about $219 of sales per rainy day for a $1.8M restaurant. MLB open-air parks lose 2.4-3.7% of attendance on rainy played games plus rainouts, about $97k per rainy home date. Loss-based demand model (`scripts/run_weather_demand.py`): rational cash-frame demand is near zero for every wet segment (WTP about 1.00-1.04x expected payout against Kalshi's 1.2x), ranchers about $12M a year (WTP 1.42x). Best guess for restaurants with a POS-embedded dinner-rain cover: 2% take-up, $5.8M a year in the Kalshi metros ($14.5M nationally), about 17x the resting YES depth, but only about 1:15 against rancher premium at the ranchers' own stations and months.
- **Second pass and logic reviews (2026-11-20).** Three new-lens tracks and three independent Fable reviews changed the conclusions.
  - **Lenders are not the buyer of the hedge.** They showed no drought charge-off spike in 2011-12 or 2022-23 (bank ag charge-offs 0.24-0.25%), and their regulator treats risk-increasing derivatives as unsafe. Their role is to distribute and finance the premium.
  - **Pooling has a ceiling.** Lender-book HE for 40 farms around one station is 0.65-0.77 against 0.53-0.62 for the median farm, and the gain stops at about 10 farms.
  - **Kalshi already nets same-event pairs.** Monthly rain events carry the `DIRECNET` collateral tag (opt-in directional collateral return), and Kalshi pays 3.5% APY.
  - **Texas already insures Nov-Feb under PRF.** Those intervals hold 27% of liability, so rancher demand is biased high.
  - **Winter cannot be locked in.** Monthly markets list at the start of each month.
  - **Solar is the best wet-side partner but the wrong index.** Listed rain removes 9% of a plant's variance.
  - **The ENSO pricing test has almost no power** in November.
- **Head-to-head (17 strategies, `scripts/run_expansion_compare.py`).** No clear winner. A loose pack leads, within 0.2 on the weak-link score: 508(h), structuring software for MGAs and carriers, a snow Companion for plow contractors, consumer-embedded guarantees, and contract designs sold to Kalshi. Without the Dec 15 deadline criterion, 508(h) leads (first in 63% of draws). Own-book pairings rank #10 or lower, and lenders holding their own book rank #12. The recommended combination is "fix the menu (contract designs to Kalshi, 508(h) to RMA), sell the engine, seed the book (single-side Companions plus an on-exchange maker; paper-trade this winter, sell in the next La Niña)".
- **Bias check (is the report leaning on PRF because PRF has the data?).** Partly, yes.
  - Ranchers were scored in a narrow wealth frame and the other segments in a strict cash frame. Frame-matched, wet-side demand is about $134M a year against ranchers' $14M.
  - Measured weather losses are far larger outside farming: restaurants about $3.2B a year of profit, against $0.2B for ranchers near Kalshi stations.
  - In the data-neutral ranking the on-exchange market maker (the original idea) rises from #6 to #2, and the rancher Companion falls to #10.
  - Restaurants, ski resorts and international stay low for measured reasons: no matching listed contract, carrier or ECP rules, Kalshi country restrictions.
- **Not measured:** real purchase behavior in any non-farm segment; snow-contractor HE; whether Kalshi prices El Niño (the December books are the test).

## Intermediaries and capital (2026-11-20)
Doc 26 (`scripts/run_intermediary_capital.py`). It prices the middle seat between dry-side ranchers (puts) and wet-side venues (calls) on doc 25's contracts, for five books and three risk-holding intermediaries. Capital is set at 1-in-200, from a copula fitted to 1951-2025 station rain.

- **Balanced hypothetical flow cuts modeled capital about 60%.** On a $10M-a-year south-central Nov-Feb book, balanced wet premium cuts our Kalshi maker's capital from $39.6M to $15.2M and a lean carrier's from $28.1M to $9.6M. Break-even seller loads fall from 14% to 6% and 9%. The low-wet-demand 1:80 scenario saves little; it is not observed purchase flow and is sensitive to the wealth framing.
- **A fronted insurer/MGA is the costliest middle in this model.** About 33% of premium goes to fronting, commission, tax and admin, giving 1.49-1.59 per $1 expected payout. Doc 09's direct-Kalshi modeled reference is **1.09 all-in**, with taker fees included once; sampled subsidized PRF costs 0.61. Capital costs the insurer only 0-7% of premium in these scenarios.
- **Kalshi's netting helps a maker, diversification helps a carrier.** Maker break-even: 14% ranch-only, 11% national puts, 5% national balanced. Lean carrier: 14%, 11%, 9%.
- **Drift is the biggest loss.** Priced on 1951-1995, the south-central books paid 1.18-1.22 per $1 of expected payout in 1996-2025. Every intermediary loses money there at 9% and 20% loads, about $23M in the 2008 season alone on the ranch book. Only the national balanced book is profitable out of sample.
- **Verdict.** Intermediaries pay for themselves when they bring buyers (brokers, premium financiers: about 4% of premium for pay-at-harvest), bring the other side, or bring a subsidy (508(h), not modeled). A risk-holding insurer for ranchers alone does not.

## Follow-up research (2026-11-28)
Three DRAFT docs written from sourced working notes in `research_notes/`. They were checked on 2026-11-29 (doc 39): the team-computed numbers hold, one comparison was withdrawn, and most outside facts could only be compared with search summaries. The bullets below are as corrected.

Docs 25 and 26 overlap with these and are now in the same tree. The restaurant rain effect in doc 25 agrees with doc 37. The capital-cost figure in doc 26 differs from doc 35's because the books and conventions differ; doc 38 reconciles them.

**Cost of capital (doc 35).** What a seller of rain cover would add to the premium because its cash is locked at Kalshi until settlement. These are break-even prices from a model (`scripts/run_cost_of_capital.py`), not markups observed in the market, and they exclude any pay for bearing the drought risk itself.

- **Rules today:** every Kalshi contract is fully collateralized, with netting only inside one event and no credit for diversifying across cities or months. Kalshi pays one variable rate (3.50% in November 2026) on cash and open positions, and nothing extra on long-dated markets. Whether institutional accounts receive it is not public. A filing of 2026-09-22 to let institutions post less than full collateral is not approved; a 90-day review from 2026-11-04 is reported.
- **Monthly contracts:** on the nine PRF Companion hedges ($134,251 limit, $51,006 fair premium, $83,245 seller collateral), rolled month by month, the load is 0.6% to 1.6% of fair premium at required returns of 8% to 15% (1.1% to 2.1% if the account earns no interest). That is below the 3.9% taker fee and the 5.9% half-spread on the same hedges.
- **Lock-up length is the main lever:** selling the whole year at PRF's 1 December sign-up raises the load to 3.9% to 9.3% (6.7% to 12.0% with no interest).
- **Rare payouts multiply it:** cover that pays 1 month in 20 needs 7.1% for one month and 86.8% for 13 months at an 8% required return.
- **Insurers:** "traditional insurers do not tie up capital" is half right. They hold capital against the whole portfolio (about $1.29 per $1 of annual premium for US property and casualty insurers in 2025), not each policy's full payout. On this book a conventional insurer would hold 0.19 to 0.46 of the limit where Kalshi holds 0.62.

**Outdoor restaurants and shops, New York City first (docs 36-37).** Whether Kalshi's New York daily rain and daily high-temperature contracts could serve as weather cover for a business. Doc 36 is the research (existing products, published studies, the contracts and their order books, law, and a check of two articles the team had read). Doc 37 is the team's own data pass (`scripts/run_nyc_weather_activity.py`). Every activity series in it is a proxy, mainly OpenTable seated diners; none is sales.

- **Verdict:** not viable today for the typical New York restaurant or shop. One narrow version stays open: rain cover for venues whose trade is outdoor or walk-in, in April to October, on a contract that pays on rain during service hours.
- **Exposure is small on an ordinary rain day:** seated diners -4.7% [-6.1, -3.3] (95% interval; 239 rain days, 2021-07 to 2023). Card spending on food and accommodation -1.0% [-3.1, +1.0], not distinguishable from zero.
- **Amount, timing and outdoor seating make it larger:** -8.7% at 0.5 inch or more; -6.6% when rain fell between 11:00 and 22:00 against +0.1% when it all fell outside those hours; -20.4% [-28.2, -12.7] on summer 2020 rain days when only outdoor seating was legal (29 days, pandemic; quote the sign and rough size only, doc 39). A snow day is -13.8% (11 days).
- **Hedge test, before price, fees and liquidity:** the daily rain contract has HE 0.063 [0.039, 0.094] over the year and 0.097 in April to October (90% intervals, leave one year out of three). The daily high-temperature contract has HE -0.015 [-0.036, 0.006], not distinguishable from zero, because Kalshi re-centres its brackets on the forecast each day. A hypothetical contract paying by rain amount scores 0.071 [0.034, 0.121], not detectably better; an earlier claim that it tracks 69% of the weather-driven part against 24% was withdrawn (doc 39).
- **Contract fit:** both contracts settle on Central Park, 2 to 8 miles from the dining districts, and are listed only the day before. On 35% of the days the rain contract would pay, no rain fell between 11:00 and 22:00. On 2026-11-28 about $400 to $500 of payout rested within 5 to 7 cents of the quote.
- **Market:** no subsidized incumbent. Event-style hourly rain insurance sells at roughly 2% to 12% of the limit; nothing was found built for a patio or a shop.
- **New contracts:** on 2026-11-26 Kalshi listed season-long counts of days with rain in business hours for New York (1 December to 1 June). Their books were empty on 2026-11-28 and again on 2026-11-29. From 2026-11-20 it also lists custom contracts on rain at any point over any window of hours (doc 40); 720 contracts had traded within 25 miles of Central Park by 2026-11-29.
- **Law (not legal advice):** a business buying the contract holds what Kalshi certifies as a swap. A platform that promises a payment tied to a customer's rainy day risks, on the researchers' reading of the statute, being treated as selling insurance in New York; no opinion or case was found. New York's Attorney General is suing to bar Kalshi's event contracts in the state (search summaries, not opened).
- **Against the farm case:** the subsidy and the distance are gone, thin books remain, and three problems are new: time of day, a price that already holds the forecast, and a small exposure.

## Completion pass (2026-11-29)

**Capital cost reconciled (doc 38).** Doc 35's 0.63% and doc 26's 12.4% use the same formula. `scripts/run_capital_reconciliation.py` rebuilds both and walks from one to the other.
- **Four inputs differ:** required return 12% against 8% (1.88 times); doc 26's puts carry $6.40 of collateral per $1 of premium against $1.63 for the Companion hedges (3.92 times); the peak requirement is charged for the whole season (1.26 times); and doc 26 adds a 1-in-200 reserve for months already settled (2.50 times).
- **60% of doc 26's requirement is loss reserve, not Kalshi collateral.** Full collateral adds about 40% to the capital of a seller that already reserves for the season.
- **How to quote them:** the lock-up alone costs 0.6% to 1.6% of premium on the Companion hedges and 2.5% to 6.3% on rarer-paying puts, month by month; a stand-alone maker's season capital costs 12.4% of premium.

**Check of docs 35-37 (doc 39).**
- **Computed numbers hold.** Doc 35's model re-runs to within 1e-9; about 2,000 numbers in docs 36-37 match the committed CSVs; the open activity series were reproduced with independent code.
- **One comparison withdrawn:** "a rain-amount contract tracks 69% of the weather-driven part against 24%". The score returned 0.71 on pure noise.
- **Three results carry caveats:** outdoor-only -20.4% (29 pandemic days); rain in service hours -6.6% against +0.1% (partly an amount effect); the daily rain contract's HE of 0.063 (idealised baseline; 0.045 to 0.069 across baseline windows).
- **Outside facts are only partly checked.** The session's network blocked the source sites. Kalshi's own filings and data were read; the rest was compared with search summaries. The three docs stay DRAFT.

**Point-settled rain contracts and the farm-settlement test (doc 40).**
- **The contract.** Certified 2026-11-19 and listed from 2026-11-19 (rain total; 18 untraded rain-hours test markets from 2026-11-10, doc 41): total rain, or hours with rain, at any latitude and longitude in the contiguous US over any window of whole hours, settled on NOAA MRMS (about 1 km). 148,746 rain-total markets at 44,196 points in ten days; 2,755 traded 385,496 contracts. Every window is 25 hours or shorter and 86% of contracts are on "any rain". The terms state no maximum window, but the market-creation API accepts at most one local day (read 2026-12-02, doc 41).
- **The test.** A PRF-style payout at 90% coverage, hedge ratio fixed at one, eight sites, 568 site-months, 2020-11 to 2026-09. HE against the farm's PRF-grid payout: airport gauge 0.47 [0.38, 0.57]; MRMS at the farm point 0.71 [0.65, 0.76]; MRMS over the farm's PRF cell 0.75 [0.71, 0.80].
- **The gain is +0.15 to +0.23, depending on the hedge ratio.** With a ratio fitted for each site on its other years the scores are 0.58 and 0.73. The gain appears at all eight sites and survives leaving out any one site or year.
- **By season:** November to February 0.59 to 0.74. June to September 0.21 to 0.58 with nothing fitted, but only 0.56 to 0.60 with fitted ratios; a single 1 km cell is a noisy stand-in for the PRF cell in storm season, and the cell mean does better (0.70). Two-month windows: 0.48 to 0.68.
- **Independently recomputed** on 2026-11-29 with separate code (`scripts/experiments/mrms_check/`): same numbers to three decimals; day alignment and grid geometry confirmed; the result holds against USDA's official two-month index (0.43 and 0.68) and the CPC index (0.39 and 0.65).
- **Limits:** six years; a rainfall comparison, not a traded contract; MRMS reads 35% wetter than the PRF grid at Denver and up to 36% at Albuquerque, so strikes need calibrating by site.

**Kalshi Cover (doc 41, 2026-12-02).**
- **What it is.** A consumer page (kalshi.com/weather) on the KXRFQRAIN and KXRFQRAINHOURS contracts, plus concert cancellation cover (249 markets, 3 traded). Settled on MRMS, with NOAA's HRRR model filling hours MRMS never publishes; Sensible Weather is the listed settlement source.
- **Window cap.** At most one local day (`max_window_hours` 24; 25 hours on the night clocks fall back). Lead time 6 hours to 365 days. Contiguous US only; the map's Caribbean layer is radar only.
- **Growth.** 2026-11-29 to 12-02: rain-total markets 148,746 to 234,464, points 44,196 to 72,286, contracts traded 385,496 to 442,874; median traded market 50 to 30 contracts; about 2% of requested markets trade.
- **Prices, first 14 days** (5,068 settled traded markets, 739,285 contracts). Requesters (the taker side, an inference) received $1.45 per dollar paid; those who bought rain cover $1.13. Sister contracts on the same rain ("total above 0" and "hours above 0") agreed on 99.6% of pairs but 251 pairs were quoted more than 30 cents apart, about 28% of the requesters' gain. Makers beat November climatology (Brier skill 0.38) but not the sample's own rain rate (0.04 [-0.04, 0.10]). About 5 effective settlement days; 98.5% of contracts first traded before 30 November.
- **Farm fit.** One-day windows suit harvest weather, not drought. 0.25 inch in a 3-day hay-curing window in May has a 0.36 to 0.54 chance at the four hay farms (six years of MRMS), close to self-insurance at that price; cutting only on forecast-dry days lowers it to about 0.07 to 0.09 under an assumed forecast skill.
- **Claim by claim.** Settlement distance, whole-inch strikes and pre-listing are fixed for day windows; thin books are sidestepped for small tickets but untested at farm size, and most requests get no fill; window length, the subsidy gap and drought-side size still hold for farms. The ledger of 25 findings is in [research/cover_notes/claim_ledger.md](research/cover_notes/claim_ledger.md).

**Third order-book snapshot (doc 12).** Ten hours after a two-day reward programme on the December ladders ended, the median city's whole drought ladder offered $3,746 at $0.95 or less ($1,418 on the November ladder on 2026-11-02), the five new cities $10,816 ($5,776), and all 36 series $156,571 ($87,363). The saved 2026-11-02 book that docs 22-24 use was not replaced.

**Final report (`docs/final/`).** A complete draft: about 3.4 pages of text, references and three figures. `final/README.md` maps each number to its source and lists four decisions for the team.

**Not done.**
- **Pushing this branch.** GitHub refused the push (the Claude GitHub App has no write access to the repository), so the work was handed over as a git bundle.
- **Opening the source pages behind docs 35-36.** Needs a machine with ordinary web access (doc 39 lists the hosts).
- **A live-API test of the advisor.** Needs an Anthropic API key.
- **A fourth order-book snapshot** a day or more after 2026-11-29 05:00 UTC, to compare like with like.

## Next steps
The full roadmap (wet-side cover, two-month mock market, national coverage, loss-based target, temperature, demo-exchange orders, liquidity plan) is in [DEMO.md](DEMO.md#roadmap-expanding-on-the-showcase-milestone-iii-and-beyond). Near-term:

1. **Milestone II submission (due 2026-11-12):** the original write-up is [TeX](milestone2/milestone2.tex) / [PDF](milestone2/milestone2.pdf); the newer course update is [TeX](milestone2/milestone2_update.tex) / [PDF](milestone2/milestone2_update.pdf). PR 3 was merged into `main`.
2. **Slides (due 2026-11-16 at 11:59pm):** the 10-minute deck and demo path are linked from [DEMO.md](DEMO.md). Presentations begin 2026-11-17. Rehearse the live demo; keep `docs/figures/m2_companion_full.png` as an offline fallback.
3. **Fourth order-book snapshot.** A third was taken on 2026-11-29, ten hours after the December ladders' rewards ended (doc 12). Take another a day or more after 2026-11-29 05:00 UTC so it is comparable with the 2026-11-02 one, then decide whether to recompute doc 22's depth numbers on a newer book (`scripts/pull_kalshi.py --orderbooks-only`; see the note in AGENTS.md about the shared latest file).
4. **Final report (due 2026-12-15):** a complete draft is in [final/](final/README.md). Before submitting: settle the four decisions listed there, have a teammate review Section 7 (the newest and least reviewed result), and add surnames if required. Still open for the paper's claims: farm-level income data and measured risk preferences.
5. **Contract design (docs 23-24):** the designer and the advisor are on the app screen. Next: run the advisor against the live API with a key and tune its prompt on real farmer phrasings, ask farmers about risk preference (the one input the utility model guesses), and pitch half-inch strikes plus a market maker for the 1-inch strike that every convex product loads.
6. **Ask for longer windows.** Kalshi's API refuses windows over one day (doc 41), so a month-long quote cannot be requested. Ask Kalshi whether longer windows are planned (the user's step; we place no orders). Run `scripts/track_kalshi_weather.py` weekly (it now records the window limit) and `scripts/run_rfq_pricing.py` with it, then rerun the Companion on MRMS.
7. **Follow-up research (docs 35-37):** checked on 2026-11-29 with limits (doc 39). Open the source pages from a machine with web access before quoting any outside fact from them. For the outdoor-business question, the two steps that would change the answer are venue-level sales from a point-of-sale or reservation partner, and tracking Kalshi's New York business-hours count contracts through spring 2027. For cost of capital, state the seller-side price of listing contracts 6-12 months ahead wherever the paper proposes earlier listing.

Open loose ends from Milestone 1 (low priority):
- **Luo SSRN numbers** (doc 10) are still unverified; download the PDF in a browser.
- **Doc 04b** uses the NCEI index from the USDA tool, not what RMA actually paid. Doc 09 has the as-paid CPC payouts in the `prf_cpc_as_paid_usd` column.

## Repository map
- `docs/research/` sourced research documents, one topic each
- `docs/analysis/` results from our own code
- `docs/figures/` generated figures
- `src/agri_hedge/` Python package:
  - `prf.py`: PRF calculator
  - `prf_grid.py`, `cpc.py`: grids and indexes
  - `kalshi.py`: market data client and fee function
  - `stations.py`: station rain
  - `basis.py`: basis-risk metrics
  - `replicate.py`: hedge fitting
  - `pricing.py`: hedge pricing and order-book fills
  - `locations.py`: study sites
  - `optimizer.py`, `hedge_builder.py`, `error_budget.py`: Milestone 2 optimizer and error breakdown
  - `platform.py`, `webapp/`: Milestone 2 live-price backend and farmer screen
  - `loss_model.py`: rain-to-dollar-loss model for each farm (doc 13)
  - `exotic.py`: exotic payoff shapes, closed-form spanning by NO/YES ladders, order-book execution (doc 23)
  - `design.py`: equal-premium scaling, holdout split, the utility-optimal step payout and certainty-equivalent comparison (doc 24)
  - `advisor.py`: the prompt-driven contract designer (Claude tool loop with a rule-based fallback) and its crop table (doc 24)
  - `rowcrop.py`: corn/soy farm exposure and hedge backtest (doc 14)
- `scripts/` runnable entry points that pull data and regenerate every result
- `data/processed/` small derived datasets (committed); `data/raw/` downloads (gitignored, recreated by scripts)
- `archive/` alternate-topic research and links to parallel work still under review
- `research_notes/` working notes behind docs 35-37: sources, per-claim verification tags, and the small scripts behind the researchers' own calculations
- `docs/final/` the final report draft and its source table
- `tests/` pytest checks (442 passing)

## How to reproduce

```bash
.venv/bin/python -m pip install -e .
.venv/bin/python -m pytest                        # 442 tests, ~30 s
# Milestone 1
.venv/bin/python scripts/run_basis_risk.py        # doc 07
.venv/bin/python scripts/run_replication.py       # doc 08
.venv/bin/python scripts/run_scenarios.py         # doc 04b
.venv/bin/python scripts/run_payout_comparison.py # doc 09
# Follow-up research (2026-11-28)
.venv/bin/python scripts/run_cost_of_capital.py           # doc 35, ~30 s, no network
.venv/bin/python -I scripts/run_nyc_weather_activity.py   # doc 37; first run downloads ~60 MB (~6 min), reruns ~15 s
# Completion pass (2026-11-29)
.venv/bin/python scripts/run_capital_reconciliation.py    # doc 38, ~5 s, no network
.venv/bin/python scripts/run_mrms_basis.py                # doc 40, ~6 s, no network
.venv/bin/python scripts/track_kalshi_weather.py          # appends a dated Kalshi snapshot and the Cover window limit; needs internet
# Kalshi Cover (2026-12-02)
.venv/bin/python scripts/run_rfq_pricing.py --offline     # doc 41, seconds from the gitignored cache; online pull about an hour
.venv/bin/python scripts/run_short_window_cover.py        # doc 41, ~1 s, no network
```
Milestone 2 and companion scripts (docs 15-22) and their run times are listed in [MILESTONE_2.md](MILESTONE_2.md#reproduce).
