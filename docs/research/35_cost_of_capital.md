# R35: Kalshi's locked collateral adds about 1% to monthly rain cover

**Proposal cell:** none (follow-up research for the final paper, team)  |  **Status:** DRAFT, checked 2026-11-29 ([doc 39](../analysis/39_fact_check_docs_35_37.md)): the model's numbers reproduce from the committed inputs; Kalshi's own filings and market data were read; most other outside facts were re-checked against search summaries only, because the source pages could not be opened  |  **Last updated:** 2026-11-29

**Short answer.** A seller of rain cover on Kalshi has to leave cash at the exchange until the
contract settles. For the contracts this project uses, the extra premium that justifies is small.
On the nine PRF Companion hedges of [doc 21](../analysis/21_prf_companion.md), sold one month at a
time (cash locked about 32 days), a seller that needs 8% to 10% a year on its money would add
**0.6% to 0.9% of the fair premium** if Kalshi's 3.50% interest reaches its account, and **1.1% to
1.4%** if it does not. At a 15% required return the figures are 1.6% and 2.1%. At 8% that is $322 a
year on $51,006 of fair premium ($572 with no interest), about a quarter of a cent per contract,
next to the 2.25-cent half-spread and the 3.9% taker fee the project already counts. The load grows
in proportion to the lock-up: selling the same year of cover in one go at PRF's 1 December sign-up
locks the cash for 63 to 397 days and raises the load to **3.9% to 5.5%** (6.7% to 8.3% with no
interest). It also grows as the payout gets rarer: cover that pays 1 month in 20 needs 7.1% for one
month and 86.8% for 13 months at the 8% return. Kalshi pays one flat, variable rate on all cash and
open positions and nothing extra on long-dated markets; its answer to long lock-ups is a margin
proposal filed on 2026-09-22 and not approved as of 2026-11-29 (a 90-day review is reported). "Traditional insurers do not
tie up capital" is half right: they do not post each policy's full limit, but US property and
casualty insurers hold about $1.29 of capital per $1 of annual premium and must earn a return on
it. Every figure above prices only the time value of locked cash. Pay for bearing the drought risk
itself is a separate item: modest for a diversified investor, judging by catastrophe bonds, and
many times the lock-up load for a seller writing the cover on its own.

**Update and check, 2026-11-29.** An independent pass re-checked sections A, C, D and E of the
numbers table ([doc 39](../analysis/39_fact_check_docs_35_37.md)), and the model was re-run.

- **The model reproduces.** `scripts/run_cost_of_capital.py` regenerates all four CSVs to within
  1e-9, and every figure in section B was re-read against them.
- **The 12% in doc 26 is reconciled.** [Doc 38](../analysis/38_capital_cost_reconciliation.md)
  walks from this document's 0.63% to doc 26's 12.4%. The two are different quantities.
- **Margin.** A newsletter reports that the CFTC moved the filing to a 90-day review on
  2026-11-04, which would put a decision near 2026-12-21 (one source, search summary only).
  Klear's rulebook v1.6, posted 2026-11-04, does not contain the margin amendments.
- **The full-collateral rule was read in the current rulebook.** Rule 6.1(b) of rulebook v1.32,
  posted 2026-11-20, reads "All Trader positions in Fully Collateralized Contracts are fully cash
  collateralized".
- **Two facts this document missed.** Klear adopted a framework for posting US Treasury
  securities as collateral, effective 2026-11-04, but only against initial margin, so it does not
  reach fully collateralized rain contracts today. A filing of 2026-11-10 makes every monthly rain
  market on an "above" or "at least" strike expire early once the month-to-date total passes the
  strike. The model's early-close row covers the Dallas legs only, so the headline loads here take
  no credit for that and are on the high side for strikes passed in mid-month.
- **A day-long contract class now exists.** Kalshi's point-settled rain contracts, listed from
  2026-11-20, have windows of 25 hours or less (the creation API caps a window at one local day; doc 41)
  ([doc 40](../analysis/40_point_settled_rain_contracts.md)). At that lock-up the load in this
  document is negligible. A month-long or season-long window would bring it back.
- **Small corrections applied below:** the chief executive's quotation; the JFK trade executed on
  27 July 2026 (86 days, not 85); the Lane Financial figures are from a note of 28 September
  2026; Polymarket's 3.25% is the rate in a worked example; the rate rule holds with a lag.
- **What was not confirmed.** 21 of 70 rows were confirmed on a primary source or by arithmetic,
  23 agreed with a search summary, and 22 could not be checked. The interest-rate history, which
  rests on archived captures, is among those not re-checked.

**What this document is.** It synthesizes four working notes in
`research_notes/Kalshi collateral cost of capital/` (linked under Sources): Kalshi's rules today,
how insurers hold and price capital, how other fully collateralized markets price it, and a model
run on this project's own contracts
([`scripts/run_cost_of_capital.py`](../../scripts/run_cost_of_capital.py)). The model's numbers are
the project-specific answer. The other notes supply the rates and the outside evidence. Each number carries the researcher's own tag (read, snippet only, or calculation); the
2026-11-29 check is summarized above.

**Terms used throughout.**
- **Cover, buyer, seller.** Kalshi's monthly rain contracts ask "more than X inches?". Drought
  cover is the NO side: it pays $1 if the month ends at or below X. The seller of that cover holds
  the YES side.
- **Fully collateralized.** The buyer pays the premium, the seller posts the rest of the $1, and
  the $1 stays at Kalshi's clearinghouse until the contract settles. The seller's part is its
  **collateral**.
- **Lock-up.** The time from the trade to settlement.
- **Fair premium.** The expected payout: $1 times the probability p that the cover pays.
- **Required return** (also called the hurdle). The yearly return the seller needs on money it
  commits. The **spread** is the required return minus what the locked money earns meanwhile.
- **Load.** Extra premium on top of the fair premium, quoted here as a percent of the fair premium.
- **Limit.** The most a hedge can pay, which is its number of $1 contracts.

## Key findings

- **Rolled monthly, the load on the project's hedges is about 1% of the fair premium.**
  - The nine PRF Companion hedges have a limit of $134,251, a fair premium of $51,006 and seller
    collateral of $83,245 ($1.63 per $1 of premium). Their contracts pay 38% of the time on average
    (range 0.06 to 0.91), so there is little collateral per premium dollar to charge for.
  - With cash locked 31.6 days, the load is 0.63% / 0.91% / 1.61% of the fair premium at required
    returns of 8% / 10% / 15% with Kalshi's interest, and 1.12% / 1.40% / 2.09% without it.
  - That is 0.24 to 0.61 cents per contract. It is below the 3.9% taker fee and the 5.9% half-spread
    on the same book (model output; `cost_of_capital_project.csv`).
- **Lock-up length is the largest lever.** The load is close to proportional to the days the cash
  is locked.
  - As the November 2026 ladders were actually listed (37 to 61 days): 0.85% to 1.23% at required
    returns of 8% to 10% (1.51% to 1.89% with no interest).
  - A whole year sold at PRF's 1 December sign-up (63 to 397 days; 201 days weighted by collateral,
    6.4 times the capital-time of a monthly roll): 3.85% to 5.47% at 8% to 10% and 9.32% at 15%
    (6.74% to 8.30%, and 12.00%, with no interest).
- **Rare payouts multiply the load.** As a share of the premium it scales with (1 - p) / p. At an
  8% required return, cover that pays 3 months in 10 needs 0.9% for one month and 10.7% for 13
  months. Cover that pays 1 month in 20 needs 7.1% and 86.8% (12.6% and 151.5% with no interest).
- **Kalshi's interest is worth about half a point of premium a month, if the seller's account
  receives it.** Kalshi pays a variable 3.50% on cash plus positions marked at the last traded
  price, accrued daily and paid monthly. It takes about 0.5 percentage points off the monthly-roll
  load and about 3 points off the year-ahead load at every required return. No public document
  shows whether institutional or market-maker accounts receive it, so every result is shown both
  ways.
- **Kalshi pays nothing extra on long-dated markets.** There is one rate and no maturity tiers.
  The only enhanced rate is 7% on perpetual futures, in a capped programme. Polymarket is the venue
  that pays specifically on long-dated markets. Kalshi's own response to long lock-ups is margin:
  its chief executive said that fully collateralizing long-dated contracts "ties up substantial
  capital for months or years".
- **Margin is filed, not confirmed, and may not reach rain contracts.** Kalshi Klear asked the CFTC
  on 2026-09-22 to margin selected event contracts for institutions. No approval was found by
  2026-11-29 (a 90-day review from 2026-11-04 is reported), the margin rates are redacted, and new products default to full collateral. If rain
  contracts were margined at a placeholder 10% of limit, the book's monthly-roll load at an 8%
  required return would fall from 0.63% to 0.10%, and the year-ahead load from 3.85% to 0.64%.
- **"Traditional insurers do not tie up capital" is half right.** True: no insurer posts the full
  limit of each policy, and its capital stays invested. False: insurers hold capital (about $1.29
  per $1 of annual premium for US property and casualty insurers in 2025), that capital must earn
  6.1% to 10.5% a year, and a one-month rain contract or a PRF-style policy billed on 1 September
  gives the insurer almost no premium float.
- **On this book, the insurer's advantage is mostly a credit across months, and a monthly roll
  already captures it.** Against the whole year, a conventional insurer would hold 0.19 to 0.46 of
  the limit where Kalshi holds 0.62. Counted as capital times time, a monthly roll on Kalshi ties
  up only 1.05 to 1.33 times what an insurer writing monthly policies would hold. A year-ahead sale
  ties up 1.34 to 1.80 times. At an 8% required return and the same spread, the insurer's own
  capital charge on this book would be 0.48% to 0.61% of fair premium against Kalshi's 0.63% on a
  monthly roll, and 2.25% to 3.01% against 3.85% for a year sold at sign-up.
- **The lock-up load is not the risk premium, and the size of the risk premium depends on who
  sells.** The load prices only the time value of locked cash.
  - In 2026 fully collateralized catastrophe-bond investors required 1.8% to 3.3% a year above
    expected loss, on top of the money-market yield on their collateral, for capital and risk
    together. Read as a spread, that is close to the model's 5.5% column, where the companion
    book's monthly load is 0.28%.
  - A seller writing the cover on its own would add a weather-derivative loading of 20% to 25% of
    the payout's standard deviation, which one paper describes as the practitioner convention. That is 60% to 75% of the expected payout for
    cover that pays 1 month in 10, where the lock-up load on the same one-month cover is 3.4%.
- **Today's Kalshi prices do not contain the load.** [Doc 09](../analysis/09_payout_comparison.md)
  found NO asks at listing 2.1 cents below climatology at Dallas and Denver. The load is what a
  professional seller would need, not a markup observed in the market now.

## Numbers table

Every number used in this document appears here with its source. Verification labels:

- **READ:** the researcher opened the page or PDF and read the text. This includes archived
  (Wayback) captures and quotes pulled from live pages by an automated page reader, which can
  differ in small details from the page.
- **READ (secondary):** read, but in trade press, a secondary write-up or a party's own
  disclosure, not the primary document.
- **UNVERIFIED (snippet):** taken from a search-result summary; the page was not opened.
- **COMPUTED (model):** printed by `scripts/run_cost_of_capital.py` and recorded in the model
  note. Where a CSV and column are named, the value was re-read in that file for this document.
- **INFERENCE (calc):** arithmetic or a reading by a researcher, or by this document, on sourced
  inputs.
- **ASSUMPTION:** a parameter that was chosen, not sourced.
- **REPO DOC:** taken from an existing project doc, with that doc's own verification.

Model CSVs are in `data/processed/`. "Model note" is
[project_capital_load_model.md](../../research_notes/Kalshi%20collateral%20cost%20of%20capital/project_capital_load_model.md);
"output A-F" are the sections of the script's printed output, reproduced in that note.

**A. Kalshi's rules: collateral, interest, margin**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| Interest on cash and open positions | 3.50, variable | % APY | Kalshi prediction markets, live page 2026-11-28 | [Kalshi Help, APY on Kalshi](https://help.kalshi.com/navigating-the-exchange/your-portfolio/apy-on-kalshi) | READ |
| What the interest accrues on | available funds plus positions at last traded prices, snapshot at 12am ET | | same | same page | READ |
| How it is paid | accrues daily, paid monthly; normally in the first week of the next month, up to 10 business days | | 2026-10-18 capture | [Wayback capture 2026-10-18](https://web.archive.org/web/20261018230450/https://help.kalshi.com/en/articles/13823847-apy-on-kalshi) | READ |
| Eligibility | average monthly balance of at least $250; United States and territories; SSN for interest above $10 a year | | live page 2026-11-28 | Kalshi Help, APY on Kalshi | READ |
| Interest launch date and first rate | 2024-10-10; 4.05 | date; % | Kalshi | [Kalshi News](https://news.kalshi.com/p/interest-cash-open-positions); [Wayback capture 2024-10-29](https://web.archive.org/web/20241029151734/https://help.kalshi.com/faq/interest-apy-on-kalshi) | READ |
| Rate range and number of changes | 3.25 to 4.05; at least seven changes | % | October 2024 to November 2026 | Wayback captures of the help page listed in the rules note, section 1 | READ (change dates are bracketed by captures, not announced) |
| Period at 3.25% | captures from 2025-12-19 through 2026-09-18 (December 2025 to September 2026) | | | [Wayback 2025-12-19](https://web.archive.org/web/20251219054405/https://help.kalshi.com/navigating-the-exchange/your-portfolio/apy-on-kalshi); [Wayback 2026-09-18](https://web.archive.org/web/20260918141126/https://help.kalshi.com/en/articles/13823847-apy-on-kalshi) | READ |
| First capture showing the current 3.50% | 2026-10-18 (October 2026) | date | | Wayback capture 2026-10-18 | READ |
| Rate rule since August 2025 | upper bound of the Fed funds target range minus 50 | bp | August 2025 to November 2026 | captures against [Federal Reserve, Open Market Operations](https://www.federalreserve.gov/monetarypolicy/openmarket.htm) | INFERENCE (calc) |
| Fed funds target range | 3.75 to 4.00, since 2026-09-17 | % | United States | Federal Reserve, Open Market Operations | READ |
| Maturity tiers in Kalshi's prediction-market interest | none (one rate) | | live page 2026-11-28 | Kalshi Help, APY on Kalshi | READ |
| Enhanced rate on Kalshi | 7 on funds backing qualifying perpetual-futures positions; total payments capped at $7 million; ends by 2027-08-28 | % APY | perpetual futures only | [Kalshi Klear, Perpetual Interest Program, 2026-08-14](https://www.cftc.gov/filings/orgrules/rules08142616955.pdf) | READ |
| Polymarket Holding Rewards rate | 3.25 on the help page (last modified 2026-06-01); 4.00 on the docs page; 4 at launch (reported 2025-09-25); 18 eligible long-dated events | % annualized | Polymarket | [help page](https://help.polymarket.com/en/articles/13364459-holding-rewards); [docs page](https://docs.polymarket.com/polymarket-learn/trading/holding-rewards); [blocmates](https://www.blocmates.com/news-posts/polymarket-introduces-4-annualized-yield-for-long-term-market-positions) | READ (two Polymarket pages disagree; see Detail 7) |
| ForecastEx incentive coupon | benchmark minus 50 bp; 3.38 displayed | % APY | Interactive Brokers, read 2026-11-28 | [IBKR FAQ](https://www.interactivebrokers.com/support/faq/content/forecastex-forecast-contracts-offer-incentive-663032988); [IBKR product page](https://www.interactivebrokers.com/en/trading/products-event-contracts.php) | READ |
| Full-collateral rule | "All Trader positions in Fully Collateralized Contracts are fully cash collateralized, and no Member can take positions in Fully Collateralized Contracts that would lead to an exposure that exceeds the funds deposited in the relevant Member Account." | | Rule 6.1(b), rulebook v1.32, posted 2026-11-20 | [KalshiEX Rulebook v1.32](https://kalshi-public-docs.s3.amazonaws.com/regulatory/rulebook/Kalshi%20DCM%20Rulebook%20v.1.32.docx.pdf); the v1.18 text of July 2025 read "All Trader positions are fully cash collateralized" | READ (current rulebook, opened in the 2026-11-29 check) |
| Margin filing date | 2026-09-22 | date | Kalshi Klear, CFTC Regulation 40.5(a) | [Kalshi Klear filing, public version](https://kalshi-public-docs.s3.amazonaws.com/regulatory/notices/Klear%2040.5%28a%29%20Event%20Contract%20Margin%20-%20PUBLIC.pdf) | READ |
| Earliest effective date of the margin rules | first business day after the 45th calendar day: 2026-11-09 | date | | filing text; date by calendar arithmetic | READ (45 days); INFERENCE (calc) for the date |
| Margin method in the filing | one-day margin period of risk; target above the 99% confidence level; actual rates redacted | | | Kalshi Klear filing | READ |
| Cboe objection | letter dated 2026-11-04; one day is one-fifth of the five-day standard for swaps | | | [Cboe comment letter](https://cdn.cboe.com/resources/government_relations/Cboe-Response-to-Kalshi-Klear-Event-Contract-Margin-Framework-Proposal.pdf) | READ |
| CFTC action on the filing as of 2026-11-29 | no approval reported; status reported changed to "Approval Pending (90)" on 2026-11-04, a 90-day review ending about 2026-12-21; Klear's posted rulebook v1.6 does not contain the margin amendments | | | PredictionMarketPulse newsletter of 2026-11-09 (search summary); [Klear rulebook v1.6](https://kalshi-public-docs.s3.amazonaws.com/regulatory/rulebook/DCO%20Rulebook%201.6.docx.pdf) | UNVERIFIED (snippet, one source) for the review; READ for the rulebook |
| "Fully collateralizing long-dated contracts ties up substantial capital for months or years" | statement of 2026-09-22, reported 2026-09-23 | | Kalshi chief executive | [Deadspin](https://deadspin.com/prediction-markets/legal-news/kalshi-wants-to-give-institutional-traders-margin-options-for-long-dated-contracts/) | READ (secondary) |
| Collateral Return announcement | page metadata datePublished 2022-12-01, dateModified 2025-08-19; help article archived 2024-09-10 | dates | Kalshi | [Kalshi News, Collateral return](https://news.kalshi.com/p/collateral-return); [Wayback 2024-09-10](https://web.archive.org/web/20240910013404/https://help.kalshi.com/getting-started/collateral-return) | READ |
| Date doc 05 attaches to Collateral Return | 2026-05-17 | date | | [05_kalshi_weather_markets.md](05_kalshi_weather_markets.md), section 2 | REPO DOC; conflicts with the row above (open question) |
| Paid liquidity providers in the "Daily Rain" series | 1 | provider | Kalshi help page, 2026-11-28 | [Kalshi Help, Liquidity Provider Program](https://help.kalshi.com/en/articles/15410219-liquidity-provider-program.md) | READ |
| Time from market close to determination | one hour to more than twelve hours | | Kalshi | [Kalshi Help, Market Outcomes](https://help.kalshi.com/en/articles/13823826-market-outcomes.md) | READ |
| Settlement after the last trading time, monthly rain | 0.51 (median) | days | saved market list | model output C; `kalshi_rain_markets.parquet`, `settlement_ts` | COMPUTED (model) |

**B. The model on this project's contracts**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| Rates the model uses | Kalshi 3.50; 3-month T-bill 4.05 | % | `pricing.KALSHI_APY`, `pricing.DEFAULT_TBILL_RATE` | `src/agri_hedge/pricing.py`; model note | REPO DOC (constants) |
| Required returns on the grid, and their spreads over 3.50% | 4.0 / 5.5 / 8.0 / 10.0 / 15.0; spreads 0.5 / 2.0 / 4.5 / 6.5 / 11.5 | % a year; points | parameters | script defaults; `cost_of_capital_grid.csv`, `hurdle`, `spread` | ASSUMPTION (which rate a real seller uses is not settled) |
| Worked example inputs | p = 0.10; fair premium 10 cents; seller posts about 90 cents; one month = 1/12 year; required return 8%; credited 3.50%; spread 4.5 points; 4.5% / 12 = 0.375% | | one contract | this document | INFERENCE (calc) |
| Worked example results, one month | divisor 1.005; load 0.34 cents = 3.4% of the fair premium; break-even price 10.34 cents; seller posts 89.66 cents; with no interest 0.60 cents = 6.0% | | | this document; equals `cost_of_capital_grid.csv` row p = 0.10, months = 1, spread = 0.045 (`load_cents_per_dollar_cover`, `load_pct_of_fair_premium`, `breakeven_no_price`, `capital_per_dollar_cover`, `load_cents_no_interest`, `load_pct_no_interest`) | COMPUTED (model); re-derived by hand |
| Worked example results, 13 months | 4.11 cents = 41.1%; with no interest 7.18 cents = 71.8% | | | same file, months = 13 | COMPUTED (model) |
| Formula checks | root search on the cash flows agrees to 1.6e-15 per $1; a daily simulation of 200,000 paths returns the required return within 0.001 percentage points; interest on the mark and interest on cash posted differ by at most 1.9% of the load (under 2%) | | whole grid | model output A | COMPUTED (model) |
| Linear shortcut against the closed form at one month | at most 1.1% of the load apart, for required returns up to 15% | | | this document, from the formula | INFERENCE (calc) |
| Average mark of the seller's position in the simulation | 0.61 to 0.68 where the cover pays; 0.91 to 0.95 where it does not | $ per $1 | p of 0.05 and 0.10 | model output A | COMPUTED (model) |
| Lock-up when rolled monthly | 31.6 (median; 25th-75th percentile 30.0-35.0), "about 32" | days | 889 finalized single-month rain markets | model output C; `kalshi_rain_markets.parquet`, `open_time` to `settlement_ts` | COMPUTED (model) |
| Lock-up as the November 2026 ladders were listed | 37 to 61 | days | the five companion stations | model output C and E3 | COMPUTED (model) |
| Lock-up if the whole year is sold at sign-up | 63 to 397; 201 weighted by collateral; 6.4 times the capital-time of a monthly roll | days | sign-up 2026-12-01 for 2027 | model output E1 and E3; `cost_of_capital_project.csv`, `mean_days_locked`, `capital_dollar_years` | COMPUTED (model) |
| PRF sign-up and billing dates used | 1 December (2026-12-01); 1 September (2027-09-01) | dates | crop year 2027 | `data/processed/prf_rules.yaml`, `dates_2027_crop_year` | REPO DOC |
| Companion book: size | nine hedges; 5 settlement stations; 34 farm-months; 81 legs | | recommended packages of doc 21 | model output D1; `cost_of_capital_companion_legs.csv` | COMPUTED (model) |
| Companion book: limit / fair premium / seller collateral | 134,251 / 51,006 / 83,245 | $ | same | `cost_of_capital_companion_legs.csv`, sums of `limit_usd`, `fair_premium_usd`, `underwriter_collateral_fair_usd` | COMPUTED (model) |
| Seller collateral per $1 of premium / per $1 of limit | 1.63 / 0.62 | $ | same | model output E1 | COMPUTED (model) |
| Seller collateral at the model price instead of fair value | 80,225 | $ | same | same file, `underwriter_collateral_model_price_usd` | COMPUTED (model) |
| Payout probability of the companion contracts | 0.38 (38%), contract-weighted; range 0.06 to 0.91 | share of months | 1991-2025 station climatology | same file, `fair_no_prob` weighted by `contracts` | COMPUTED (model) |
| Book load, monthly roll, with Kalshi's interest | 0.07 / 0.28 / 0.63 / 0.91 / 1.61 | % of fair premium at 4.0 / 5.5 / 8.0 / 10.0 / 15.0 | companion book | `cost_of_capital_project.csv`, `item = companion:book`, `role = kalshi_underwriter`, `regime = rolling`, `load_pct_of_fair_premium` | COMPUTED (model) |
| Same, no interest | 0.56 / 0.77 / 1.12 / 1.40 / 2.09 | % | same | same rows, `load_pct_no_interest` | COMPUTED (model) |
| Book load, as listed for November 2026, with interest | 0.10 / 0.38 / 0.85 / 1.23 / 2.16 | % | same | same file, `regime = listed` | COMPUTED (model) |
| Same, no interest | 0.76 / 1.04 / 1.51 / 1.89 / 2.82 | % | same | same rows | COMPUTED (model) |
| Book load, whole year at sign-up, with interest | 0.44 / 1.74 / 3.85 / 5.47 / 9.32 | % | same | same file, `regime = signup_dec1` | COMPUTED (model) |
| Same, no interest | 3.48 / 4.73 / 6.74 / 8.30 / 12.00 | % | same | same rows | COMPUTED (model) |
| Rounded headline ranges | 0.6 to 0.9 and 1.1 to 1.4 (monthly, 8% to 10%); 1.6 and 2.1 (monthly, 15%); 3.9 to 5.5 and 6.7 to 8.3 (sign-up, 8% to 10%); across 8% to 15%, with or without interest: 0.6 to 2.1 monthly ("about 1") and 3.9 to 12.0 at sign-up ("4 to 12") | % | same | rounding of the six rows above | COMPUTED (model) |
| Book load in dollars at an 8% required return | 322 a year rolling; 1,962 at sign-up; 572 and 3,440 with no interest | $ a year | same | same file, `load_usd`, `load_usd_no_interest` | COMPUTED (model) |
| Book load in cents per contract | 0.24 / 0.35 / 0.61 rolling at 8 / 10 / 15%; 1.46 to 3.54 at sign-up at 8% to 15% | cents | same | model output F3 | COMPUTED (model) |
| What Kalshi's interest is worth on the book | about 0.5 points on a monthly roll (0.48 to 0.49); about 3 points at sign-up (2.7 to 3.0) | % of fair premium | same | differences of the rows above | INFERENCE (calc) |
| Costs already measured on the same book | half-spread 2.25 cents a contract = 5.9% of fair value; taker fee 3.9%; buyer's prepayment 0.38% for 31 days (0.05% net of Kalshi's rate); all-in 1.10 per $1 of expected payout | | companion book | model output F3; [doc 21](../analysis/21_prf_companion.md) | COMPUTED (model) |
| Book load under each reading of the interest base, 8% | 0.63 on the mark; 0.63 on cash posted; 1.12 with none | % | monthly roll | model output F3 | COMPUTED (model) |
| Book load if Kalshi's rate were at either end of its range, 8% | 0.67 at 3.25%; 0.56 at 4.05% (rolling); 4.06 and 3.38 (sign-up) | % | | model output F3 | COMPUTED (model) |
| Generic grid at an 8% required return, p = 0.05 | 7.1 / 21.0 / 41.5 / 86.8 at 1 / 3 / 6 / 13 months; no interest 12.6 / 37.3 / 73.1 / 151.5 | % of fair premium | one contract | `cost_of_capital_grid.csv`, `spread = 0.045` | COMPUTED (model) |
| Same, p = 0.10 | 3.4 / 10.0 / 19.6 / 41.1; no interest 6.0 / 17.6 / 34.6 / 71.8 | % | | same | COMPUTED (model) |
| Same, p = 0.30 | 0.9 / 2.6 / 5.1 / 10.7; no interest 1.5 / 4.6 / 9.0 / 18.6 | % | | same | COMPUTED (model) |
| Grid cents per $1 of one-month cover at p = 0.10 | 0.15 at a 2.0-point spread; 0.48 at a 6.5-point spread | cents | | same file, `load_cents_per_dollar_cover` | COMPUTED (model) |
| Hypothetical margin at 10 / 25 / 50% of limit: capital-time | monthly roll 7,204 falls to 1,161 / 2,873 / 5,557; sign-up 45,896 falls to 7,253 / 18,064 / 35,112 | dollar-years | companion book | model output E3; `cost_of_capital_project.csv`, roles `kalshi_margin_*` | COMPUTED (model); the margin rate is an ASSUMPTION |
| Hypothetical margin at 10% of limit: load at 8% | 0.10 rolling (from 0.63); 0.64 at sign-up (from 3.85) | % | same | same rows, `load_pct_of_fair_premium` | COMPUTED (model); ASSUMPTION |
| Netting for a two-tailed seller | posts 0.38 to 0.45 of the gross collateral | ratio | doc 23's drought-plus-excess-rain shape, five stations with both tails | model output F0 | COMPUTED (model); rests on the model's reading of the netting rule |
| Early close on older ladders | load is 0.45 / 0.49 / 0.52 of the month-end figure at 8 / 10 / 15%; 0.56 with no interest | ratio | Dallas companion legs | model output F1 | COMPUTED (model) |
| Dallas quadratic term sheet (doc 23), $6,000 nominal | limit 3,727; fair premium 1,205; seller collateral 2,522 | $ | Dallas, November | model output D2; `cost_of_capital_project.csv`, `item` starting `dallas_nov:Doc 23` | COMPUTED (model) |
| Its load at 8% | 0.81% ($9.77) one roll; 1.56% at 61 days; 9.55% ($115.16) at 13 months | | same | same rows | COMPUTED (model) |
| Dallas digital (doc 24), pays $6,000 at 1 inch or less | p = 0.257; fair premium 1,543; seller collateral 4,457 | $ | Dallas, November | same file, `item` starting `dallas_nov:Doc 24` | COMPUTED (model) |
| Its load at 8% | 1.12% one roll; 2.15% at 61 days; 13.19% at 13 months | | same | same rows | COMPUTED (model) |
| Utility-optimal digital across farm-months | 57 farm-months; median p 0.29; median load at 8%: 0.93% one roll, 11.0% at 13 months | | doc 24 base case | model output D2 | COMPUTED (model) |
| Payout history used for insurer capital | 75 years, 1951-2025; worst year 1976 | | companion book | `cost_of_capital_book_years.csv`, `paid_year_usd` | COMPUTED (model) |
| Insurer capital for the whole year: 1-in-20, empirical | 25,528; 0.19 of limit; Kalshi collateral is 3.3 times larger | $ | same | model output E2 | COMPUTED (model) |
| Same: 1-in-200, season-resampled | 48,365; 0.36 of limit; 1.7 times | $ | same | model output E2 | COMPUTED (model); a 1-in-200 loss cannot be read off 75 years |
| Same: worst of 75 years | 61,575; 0.46 of limit; 1.4 times | $ | same | model output E2 | COMPUTED (model) |
| Kalshi, whole year open at once | 83,245; 0.62 of limit | $ | same | model output E2 | COMPUTED (model) |
| Capital times time, monthly roll | Kalshi 7,204; insurer with monthly policies 5,402 (1-in-20) and 6,866 (1-in-200); ratios 1.33 and 1.05 | dollar-years | same | model output E3 | COMPUTED (model) |
| Capital times time, whole year at sign-up | Kalshi 45,896; insurer 25,550 and 34,145; ratios 1.80 and 1.34 | dollar-years | same | model output E3 | COMPUTED (model) |
| Insurer's capital charge on the same book at an 8% required return and the same spread | monthly policies 0.48 (1-in-20) to 0.61 (1-in-200), against Kalshi's 0.63; year at sign-up 2.25 to 3.01, against 3.85 | % of fair premium | same | `cost_of_capital_project.csv`, roles `conventional_1in20_monthly`, `conventional_1in200_monthly`, `conventional_1in20_runoff`, `conventional_1in200_runoff`, `load_pct_of_fair_premium` | COMPUTED (model) |
| Peak collateral outstanding | 27,336 (January) rolling; 44,047 with two ladders open; 83,245 at sign-up | $ | same | model output E1; `cost_of_capital_project.csv`, `capital_at_inception_usd` | COMPUTED (model) |
| Months in which every contract in the book paid in at least one year | 6 of 7 | months | 1951-2025 | model output E1 | COMPUTED (model) |
| Gap between an insurer's T-bill yield and Kalshi's rate | 0.55 | points | 4.05% less 3.50% | model note section 4 | INFERENCE (calc) |
| Premium advanced by an insurer that bills on 1 September | 141 days if bought month by month, 274 at sign-up; costs 3.08% and 6.01% of premium at 8% | | companion book | model output F2 | COMPUTED (model) |
| Share of doc 23's Dallas quadratic the saved book fills | 13 | % | 2026-11-02 book | [doc 23](../analysis/23_exotic_payouts.md) | REPO DOC |
| "Issuer capital" (docs 23-24, the 95th percentile of the yearly shortfall) against seller collateral, linear shape | 2.14 against 2.37 per $1 of premium; issuer capital is 0.30 per $1 of protection | $ (medians) | 36 insured windows | model output F2; `m2_design_equal_premium.csv`, `capital95_per_premium_dollar`; `m2_exotic_windows.csv`, `capital95_loyo` | COMPUTED (model) |
| NO asks at listing against climatology | 2.1 cents below | cents | Dallas and Denver, November 2025 to October 2026 | [doc 09](../analysis/09_payout_comparison.md), key findings | REPO DOC |
| Farmer's cost per $1 of expected payout | 1.09 Kalshi against 0.61 PRF | $ | 11 farms | doc 09 | REPO DOC |
| Listing horizon proposed by the project | 6-12 months ahead | months | | [doc 17](../analysis/17_contract_gaps_and_proposals.md); MILESTONE_2.md; DEMO.md | REPO DOC |
| Price load in doc 24's base case | 20 | % | | [doc 24](../analysis/24_contract_design.md) | REPO DOC |
| Model run time and seed | about 30 seconds; seed 473; four CSVs | | | model note section 2 | COMPUTED (model) |

**C. How insurers hold and price capital**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| US property and casualty surplus / net premiums written | 1,266 / 976.8; net writings leverage 77.3% | $ billion | United States, 2025 | [NAIC, 2025 Full Year Results](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf), pp. 1, 4, 9 | READ |
| Surplus per $1 of annual net premium | 1.29 | $ | same | 1 / 0.773; dividing the two dollar figures gives 1.30 | INFERENCE (calc) |
| Investment yield | 3.56 | % | United States, 2025 | NAIC, summary table p. 1 (the report's text says 3.7; the table is used) | READ |
| Average underwriting margin / investment income as a share of earned premium | 1.3 (2021-2025 average) / 9.3 (2025) | % of premium | United States | arithmetic on NAIC combined ratios and investment income | INFERENCE (calc) |
| Cost of equity, US property and casualty insurers | 6.11 (rounded 6.1) | % | January 2026, CAPM | [Damodaran, Cost of Equity and Capital](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/wacc.html) | READ |
| Cost of equity, reinsurers | 10.5 | % | 2026 | [Reinsurance News on Guy Carpenter, 30 June 2026](https://www.reinsurancene.ws/guy-carpenter-expects-reinsurance-industry-to-generate-roe-of-16-6-in-2026/) | READ (secondary) |
| Achieved reinsurer return on equity | 16.4 to 21.9 | % | 2023-2025 | same | READ (secondary) |
| Required return on insurer equity over risk-free | about 2 to 6 | points | 2024-2026 | insurer note, section 2 inferences | INFERENCE (calc) |
| Regulatory cost-of-capital rate over risk-free: European Union | 6, cut to 4.75 from 30 January 2027 | % | Solvency II | [William Fry](https://www.williamfry.com/knowledge/solvency-ii-reform-key-changes/) | READ (secondary) |
| Same: United Kingdom | 4 | % | Solvency UK | [Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/knowledge/publications/8dc84382/ten-things-you-need-to-know-about-solvency-uk) | UNVERIFIED (snippet) |
| Solvency II capital standard | 99.5 confidence over one year (a 1-in-200 loss) | % | European Union | [Skadden, Guide to Solvency II, ch. 8](https://skadden.com/insights/publications/2024/06/the-standard-formula-a-guide-to-solvency-ii-chapter-8) | UNVERIFIED (snippet) |
| Crop insurers: target / actual return on retained premium; market-based benchmark | 14.5 / 16.8 (2011-2022); 10.2 | % | US federal crop insurance | [GAO-24-106086](https://www.gao.gov/assets/d24106086.pdf) | READ |
| Fully collateralized ("alternative") share of global reinsurer capital | 136 of 785; 17% | $ billion | end of 2025 | [Reinsurance News on Aon, 1 April 2026](https://www.reinsurancene.ws/new-highs-for-traditional-alternative-takes-global-reinsurer-capital-to-record-785bn-aon/) | READ (secondary); share is INFERENCE (calc) |
| Illustrative insurer capital for a large diversified book | 1 to 15 | % of limit | | insurer note, section 7 inferences | INFERENCE (calc); the note says it is not a published figure |
| 3-month Treasury yield | 4.35 on 2026-11-27; 3.87 average for 2026 to that date | % | United States | [US Treasury daily par yield curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv) | READ; average is INFERENCE (calc) |
| Index-insurance payout ratios and implied premium multiples | 30 to 65 of premium; 3.3 to 1.5 times expected payout | %; multiple | Indian rainfall and weather index insurance, 2003-2010 | [Giné, Menand, Townsend and Vickery](https://economics.mit.edu/sites/default/files/2022-09/Microinsurance%20%20-%20A%20Case%20Study%20of%20the%20Indian%20Rainfall%20Index%20Insurance%20Market%20-%20WP_0.pdf); [World Bank WPS 5985](https://documents1.worldbank.org/curated/en/693741468269445619/pdf/WPS5985.pdf) | READ; multiples are INFERENCE (calc) |
| Weather-derivative risk loading | 20 to 25 of the payoff's standard deviation | % | practitioner convention | [arXiv 2411.12013](https://arxiv.org/html/2411.12013v1), section 5 | READ by one researcher, snippet for the other; the paper gives no citation for the convention |
| That loading on cover paying 1 month in 10 | standard deviation 0.30; 6 to 7.5 cents on a 10-cent expected payout; 60 to 75% | | one binary contract | analog note, section 5 inferences | INFERENCE (calc) |

**D. Other fully collateralized or margined markets**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| Catastrophe bonds, 30 October 2026 | risk spread 4.33; expected loss 2.55; collateral yield about 4.08; spread above expected loss 1.78 (rounded 1.8) | % a year | outstanding market | [Artemis on Plenum, 5 November 2026](https://www.artemis.bm/news/cat-bond-risk-spreads-fall-to-lowest-level-since-2017-as-tightening-continued-in-october-plenum/) | READ (secondary); last two values are INFERENCE (calc) |
| Catastrophe bonds, Lane Financial note of 28 September 2026 | yield over collateral 4.89; expected loss 2.61; difference 2.3 | % a year | outstanding market | [Lane Financial, 28 September 2026](https://www.artemis.bm/wp-content/uploads/2026/09/How-Soft-is-the-Soft-Market-9_28_2026.pdf), pp. 2-3 | READ; difference is INFERENCE (calc) |
| Catastrophe bonds, late May 2026 | spread 5.72; expected loss 2.39; difference 3.33 (rounded 3.3) | % a year | outstanding market | [actuary.info, citing Plenum](https://actuary.info/insights/cat-bond-spread-compression-retro-pricing) | READ (secondary); the 2026-11-29 check found the 5.72 spread but not the 2.39 expected loss (Plenum's 1 May reading was 2.38) |
| Spread above expected loss at issue in the hard market | 7.16 (Q3 2023); 7.63 (Q3 2024); "7.2 to 7.6" | % a year | new issues | [Artemis Q3 2025 report](https://www.artemis.bm/wp-content/uploads/2025/09/catastrophe-bond-ils-market-report-q3-2025.pdf), pp. 14, 22 | READ |
| Issuance multiple (spread / expected loss) | 3.71 (2024); 3.0 (2025); 2.4 (2026 to date) | multiple | property catastrophe bonds | [Artemis on AM Best, 25 September 2026](https://www.artemis.bm/news/as-cat-bond-loss-multiples-tighten-am-best-urges-investors-towards-greater-selectivity/) | READ (secondary) by one researcher, snippet for the other; values agree |
| Fixed annual charge on limit, independent of expected loss | 1.26 (diversifying perils, pooled) to 3.78 (California earthquake); "about 1.3 to 3.8" | % of limit a year | issuance 1998-2008 | [Bodoff and Gan, Variance 6(2)](https://variancejournal.org/article/120790-an-analysis-of-the-market-price-of-cat-bonds) | READ; 1.26 is INFERENCE (calc) |
| Remote-layer deal | spread 1.95 on expected loss 0.19; about 10 times | % a year; multiple | Yardstick Re 2026-1, June 2026 | [Artemis, 24 June 2026](https://www.artemis.bm/news/gothaer-secures-e100m-yardstick-re-flood-catastrophe-bond-at-lower-pricing/) | READ (secondary); multiple is INFERENCE (calc) |
| Trapped collateral | about 15, or 16% of alternative capital | $ billion | end of Q1 2019 | [Artemis on Aon, 11 July 2019](https://www.artemis.bm/news/ils-collateral-still-trapped-by-loss-activity-amounts-to-roughly-15bn-aon/) | READ (secondary) |
| Extension spread paid on trapped collateral before 2022 | about 0.5 | % a year | catastrophe bonds | [Insurance Insider ILS](https://www.insuranceinsiderils.com/article/2ayjbyckiws8f3vdbxszk/industry-wide-section/cat-bond-investors-push-back-on-terms-as-hard-market-bites) | UNVERIFIED (snippet) |
| Bank capital hurdle in derivative pricing | 10 | % a year | "a typical group ROE target" | [Green, Kenyon and Dennis, Risk, December 2014](https://discovery.ucl.ac.uk/10140255/1/2014-12%20RISK%20kva.pdf) | READ |
| Bank funding spread in derivative pricing | 50 | bp | JPMorgan, Q4 2013 | [Risk.net](https://www.risk.net/derivatives/2322843/jp-morgan-takes-15-billion-fva-loss) | READ (secondary) |
| CME temperature futures maintenance margin | 5.38 (about 5.4) of notional, mean | % | 2008-2011 | [Weagley, 2015 draft](https://ou.edu/content/dam/price/Finance/energyfinanceconference/Financial%20Sector%20Stress%20and%20Asset%20Prices.pdf), p. 13 | READ |
| Weather risk premium when dealer capital was scarce | 26 annualized; about zero in normal times | % | 2008-2009 against other years | Weagley, abstract | READ |
| Discount rates at which lock-up without interest stopped being worth it | 15 to 25 | % a year | Intrade | [Page and Clemen, Economic Journal 2013](https://people.duke.edu/~clemen/bio/Published%20Papers/45.PredictionMarkets-Page&Clemen-EJ-2013.pdf), pp. 510-511 | READ |
| Kalshi returns by price | contracts at 10 cents or less lose over 60; makers buying at 50 cents or more earn 2.6 | % | 2021 to April 2025, prices within 10 days of close | [Bürgi, Deng and Whelan](https://www.karlwhelan.com/Papers/Kalshi.pdf) | READ |
| Cross-check loads from the analog note | 0.10 / 0.19 / 0.49 cents at required extra returns of 1.3 / 2.5 / 6.5% a year | cents per $1 of one-month cover, p = 10% | | analog note, section 7 table | INFERENCE (calc) |

**E. Trades and listings where the lock-up is long**

| Quantity | Value | Units | Region / period | Source (URL + page/table) | Verification |
|---|---|---|---|---|---|
| JFK flight-cancellation block trade | buyer paid 12,000 for 3 million of cover: 3 million contracts at $0.004 (0.4 cents); executed 27 July 2026 (Kalshi's block-trade record), announced 28 July, for 21 October 2026 | $ | Kalshi, 2026 | [NEXTPredict press release](https://nextpredict.io/market-news/industry/nextpredict-executes-first-ever-conference-hedge-through-kalshi/); [CryptoBriefing](https://cryptobriefing.com/nextpredict-hedges-conference-flight-cancellations-kalshi/) | READ (party's own disclosure and press) |
| Seller's cash in that trade | 2,988,000 if fully cash-funded | $ | 86 days from execution | 3,000,000 x $0.996; press says the seller "put up" $3 million ([Gaming America](https://gamingamerica.com/news/1091577/flight-cancellation-markets-kalshi-institutional-hedge-publicity-stunt)) | INFERENCE (calc); full cash collateral is not confirmed |
| Seller's return from the premium alone | 0.40 for the period; about 1.7 a year | % | 86 days | sibling note, Key Question 5 | INFERENCE (calc) |
| Lock-up load the formula gives for that trade at an 8% required return | about 1.0 cent per $1 of cover; 1.8 cents with no interest | cents | p near zero, 85 to 86 days | this document | INFERENCE (calc) |
| Coaching-bonus hedge | buyer paid 662,050 across five contracts for a payout of up to 3 million across five nested milestones (five block trades on 2026-08-13 in Kalshi's block-trade record); counterparties posted 2,337,950; premium 22.1% of the limit | $ | Kalshi, August 2026, one college football season | [Insurance Business, 7 September 2026](https://www.insurancebusinessmag.com/us/news/breaking-news/prediction-markets-are-becoming-a-cheaper-reinsurance-alternative-for-sports-bonus-risk-588946.aspx) | READ (secondary); 22.1% is INFERENCE (calc) |
| Seller collateral per $1 of premium | 249 (JFK trade); 3.53 (coaching-bonus hedge); 1.63 (companion book) | $ | | 2,988,000 / 12,000; 2,337,950 / 662,050; model output E1 | INFERENCE (calc); the JFK figure assumes full cash collateral |
| Season-long rain-day count contracts | period 1 December 2026 to 1 June 2027; opened 2026-11-26; class certified 2026-11-12; 33 cities each | | Kalshi, New York and other cities | [Kalshi PRECIPDAYSSCALAR certification](https://assets.kalshi.com/regulatory/product-certifications/PRECIPDAYSSCALAR.pdf); [Kalshi API](https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXPRECIPDAYSWEEKDAYS), pulled 2026-11-28 | READ |
| New York weekday contract payout | $0 at 17 days rising to $1 at 29 days | | New York | Kalshi API, same pull | READ |
| Books on the New York rain-day contracts | no bids; 1 contract offered at 0.99; no volume | | 2026-11-28, and unchanged when re-pulled at 15:00 UTC on 2026-11-29 | Kalshi API; `data/processed/kalshi_weather_tracker.csv` | READ |
| Lock-up for a seller who trades at listing | 187, about six months | days | 2026-11-26 to 2027-06-01 | this document, date count | INFERENCE (calc) |

## Detail

### 1. The formula, once, with one worked example

**Who has money locked.** Three parties could be called "the seller". The model costs each of
them (roles 1 to 3 in the model note).

- **The farmer who buys cover directly** prepays only the premium. On the companion book that
  prepayment costs 0.38% of fair value at the T-bill rate for 31 days, or 0.05% net of Kalshi's
  rate. This is the capital cost already inside docs 09 and 21.
- **The counterparty who holds YES against the farmer's NO** is the true seller of the cover. It
  posts the limit minus the premium and waits. The formula below is for this party. The model note
  calls it the underwriter.
- **An insurer that sells the farmer a policy and buys NO contracts to hedge it** does not post
  that collateral itself, but it does not escape it. Someone holds YES against every NO it buys, so
  the price it pays carries that party's load. Any leg it cannot fill leaves the risk on its own
  books, and the saved 2026-11-02 book fills only 13% of doc 23's Dallas quadratic near fair value.

**The formula in words.** Per $1 of cover:

- p is the probability the cover pays, so the fair premium is p.
- T is the lock-up in years.
- The required return is what the seller needs each year on cash it commits.
- The credited rate is what Kalshi pays on that cash meanwhile: 3.50% today, or zero if the account
  does not receive it.
- The spread s is the required return minus the credited rate.

```
load per $1 of cover        = (1 - p) x s x T / (1 + s x T + credited rate x T / 2)
load as a share of premium  = load / p
```

The seller locks about (1 - p) dollars for T years and is short s on each dollar each year. The
divisor is a small correction. The premium the seller receives reduces what it has to post, and
Kalshi's interest accrues on the position's market value, which starts at the price paid and drifts
toward fair value. With no interest, the credited rate is zero and the spread is the whole required
return. For a hedge made of many contracts the loads add up to (limit minus fair premium) times
the same factor, and every project hedge is such a ladder.

**Worked example.** Take cover that pays $1 with probability p = 0.10, so the fair premium is 10
cents and the seller posts about 90 cents. The cash is locked one month, 1/12 of a year. The seller
needs 8% a year and Kalshi credits 3.50%, so the spread is 4.5 points. Over the month the seller is
short 4.5% / 12 = 0.375% on each locked dollar, and 0.375% of 90 cents is 0.34 cents. The divisor
is 1.005 and does not change that. The seller therefore wants 10.34 cents where the fair premium is
10 cents (it posts 89.66 cents): a load of 0.34 cents per $1 of cover, or 3.4% of the fair
premium. If its account earns no interest, the shortfall is the full 8% and the load is 0.60 cents,
or 6.0%. Lock the same contract for 13 months and the load is 4.11 cents (41.1%), or 7.18 cents
(71.8%) with no interest.

**Why the formula can be trusted.** The model note checks it three ways. A root search on the raw
cash flows reproduces the closed form to 1.6e-15 per $1. A daily simulation of Kalshi's accrual
rule over 200,000 paths returns the required return to within 0.001 percentage points. And the two
readings of what interest accrues on (the mark, or the cash posted) differ by at most 1.9% of the
load anywhere on the grid.

**Reproduce.**

```bash
.venv/Scripts/python.exe scripts/run_cost_of_capital.py     # Windows; .venv/bin/python elsewhere
```

The run takes about 30 seconds, needs no network, uses seed 473, and rewrites the four CSVs
`data/processed/cost_of_capital_{grid,project,companion_legs,book_years}.csv`. Other findings plug
in through flags: `--kalshi-rate`, `--hurdles` (required returns), `--interest-base none` (an
account that earns nothing), `--capital-fractions` (a margin rate), `--lockup-days`.

### 2. Kalshi pays 3.50% on locked money and nothing extra for long-dated markets

**The rate and what it accrues on.** Kalshi's help page shows "Rate: 3.50% APY. This rate is
variable and can change at any time", earned "on your cash and open positions, including the
collateral behind your positions"
([Kalshi Help](https://help.kalshi.com/navigating-the-exchange/your-portfolio/apy-on-kalshi)). The
base is available funds plus positions valued at last traded prices, read at 12am ET each day.
Interest accrues daily and is paid monthly, normally in the first week of the next month and within
10 business days. An account needs an average monthly balance of at least $250, a US address, and
an SSN on file for interest above $10 a year.

**It is interest on the mark, not on the cash posted.** A seller's YES position bought at 90 cents
is carried at about 90 cents, so at first it earns 3.50% on what it posted. If the month turns dry
the YES price falls, and the interest base shrinks although the cash is still locked. In the
model's simulation the seller's position is marked at 0.61 to 0.68 on average in paths where the
cover ends up paying and 0.91 to 0.95 where it does not. This does not change the expected return,
so a seller pricing on expected return is indifferent, and the choice of base moves the load by
under 2%. On a thin rain market the last trade can also be stale in either direction.

**The rate is a business decision that has tracked the Fed.** It launched on 2024-10-10 at 4.05%,
has changed at least seven times, and has ranged from 3.25% to 4.05%. It stood at 3.25% from
December 2025 to September 2026 and has shown 3.50% since October 2026. Since August 2025 it has
tracked 50 bp below the upper bound of the Fed funds target range, with a lag of days to weeks
after a Fed move, which has been 3.75% to 4.00% since
2026-09-17; that rule is the researcher's inference from archive captures, not a published policy.
The rulebook says only that the clearinghouse "may pay interest" at a floating rate it determines.
On the companion book, moving Kalshi's rate to either end of its range changes the 8% monthly load
from 0.63% to 0.67% (at 3.25%) or 0.56% (at 4.05%), and the sign-up load from 3.85% to 4.06% or
3.38%.

**Who receives it is the open point.** The help page is written for individuals. The rulebook
speaks of members' accounts, and members can be entities, but no public document shows that an
institutional account or a designated market maker receives the same 3.50% on prediction-market
balances. Customers who reach Kalshi through a broker are not promised it: the rulebook leaves any
interest on their funds to the broker's own agreements. That is why every model result carries a
"no interest" figure. On the companion book the interest is worth about 0.5 points of fair premium
on a monthly roll and about 3 points on a year-ahead sale, at every required return. Whether the
seller receives interest matters far more than its fine print: at 8% the monthly load is 0.63% with
interest on the mark, 0.63% with interest on cash posted, and 1.12% with none.

**Nothing special for long-dated markets.** The help page lists one prediction-market rate with no
maturity tiers. The only enhanced rate is 7% on funds backing qualifying perpetual-futures
positions, a programme capped at $7 million of total payments that ends by 2027-08-28
([Kalshi Klear filing](https://www.cftc.gov/filings/orgrules/rules08142616955.pdf)). The venue
that pays specifically on long-dated markets is Polymarket, whose Holding Rewards cover 18
hand-picked long-dated events; its docs page states 4.00% and the worked example on its help page
uses 3.25% (4% at launch in September 2025)
([Polymarket Help](https://help.polymarket.com/en/articles/13364459-holding-rewards)). Interactive
Brokers' ForecastEx pays a coupon on closing position value at its benchmark minus 50 bp, 3.38% as
displayed. A one-month rain contract gains nothing from any long-dated programme: on Kalshi it
earns the general rate, and on Polymarket it would not be an eligible market.

**Kalshi's answer to long lock-ups is margin, and it is still pending.** On 2026-09-22 Kalshi's
chief executive said that fully collateralizing long-dated contracts "ties up substantial capital
for months or years" and that margin was the feature institutions asked for most
([Deadspin](https://deadspin.com/prediction-markets/legal-news/kalshi-wants-to-give-institutional-traders-margin-options-for-long-dated-contracts/)).
The same day Kalshi Klear asked the CFTC to approve risk-based margin on selected event contracts
([filing](https://kalshi-public-docs.s3.amazonaws.com/regulatory/notices/Klear%2040.5%28a%29%20Event%20Contract%20Margin%20-%20PUBLIC.pdf)).
The filing describes a one-day margin period of risk and a target above the 99% confidence level,
available only through a futures broker or to an approved institutional self-clearing member. The
actual margin rates are redacted. New products default to full collateral, and margin ramps back
to full collateral as a contract nears resolution. The researcher's inference is that a one-month
rain contract is a poor candidate, because that ramp covers a large part of its life. Cboe
objected on 2026-11-04 that one day is one-fifth of the five-day standard for swaps. By calendar
arithmetic the rules could not take effect before 2026-11-09. A newsletter reports that the
filing's status changed to "Approval Pending (90)" on 2026-11-04, a 90-day review that would end
about 2026-12-21 (one source, search summary only). Klear's rulebook v1.6, posted 2026-11-04, does
not contain the margin amendments, and Rule 6.1(b) of the exchange's rulebook v1.32, posted
2026-11-20, still requires full cash collateral. Klear did adopt a framework for posting US
Treasury securities as collateral, effective 2026-11-04, with a 0.5% haircut on bills and coupons
credited to the member; it applies only against initial margin, so it does not reach fully
collateralized contracts.

**No credit across cities or months, and none from market-maker status.** Kalshi's Collateral
Return hands back cash only inside one event, when positions on the same ladder cannot both lose. A
seller of drought cover alone gets nothing from it, because all its legs lose together in a dry
month. A seller of doc 23's two-tailed shape (drought plus excess rain) would post 0.38 to 0.45 of
the gross collateral. The public market-maker and liquidity-provider terms offer lower fees, higher
position limits and cash rewards, but no capital relief. Kalshi does pay for liquidity in weather:
its help page shows 1 paid provider in a "Daily Rain" series, with the reward set by auction at the
provider's own estimate of its cost.

**The wait after the month ends is short.** Kalshi says determination takes from one hour to more
than twelve hours after a market closes, and the saved monthly rain markets settled a median 0.51
days after the last trading time. The "limbo" is the contract's life, not a settlement queue.

### 3. On the project's contracts the load is 0.6% to 2.1% a month and 3.9% to 12.0% a year ahead

**The companion book.** The model rebuilds the nine recommended PRF Companion hedges of doc 21 leg
by leg: 81 legs on 5 settlement stations covering 34 farm-months, with a limit of $134,251, a fair
premium of $51,006 and seller collateral of $83,245. The ranges in the heading are for required
returns of 8% to 15%, with and without Kalshi's interest. Load as a percent of the fair premium:

| How the cover is sold | Required return 4.0% | 5.5% | 8.0% | 10.0% | 15.0% |
|---|---|---|---|---|---|
| One month at a time (31.6 days): with Kalshi's interest | 0.07% | 0.28% | 0.63% | 0.91% | 1.61% |
| Same, no interest | 0.56% | 0.77% | 1.12% | 1.40% | 2.09% |
| As the November 2026 ladders were listed (37 to 61 days): with interest | 0.10% | 0.38% | 0.85% | 1.23% | 2.16% |
| Same, no interest | 0.76% | 1.04% | 1.51% | 1.89% | 2.82% |
| Whole year at PRF's 1 December sign-up (63 to 397 days): with interest | 0.44% | 1.74% | 3.85% | 5.47% | 9.32% |
| Same, no interest | 3.48% | 4.73% | 6.74% | 8.30% | 12.00% |

Source: `cost_of_capital_project.csv`, rows `item = companion:book`, `role = kalshi_underwriter`.
In dollars at an 8% required return the load is $322 a year rolling and $1,962 at sign-up, against
$572 and $3,440 with no interest.

**Which column to read.** The insurer evidence in section 4 puts the required return on insurer
equity between 6.1% and 10.5%, so this document reads 8% as the central case and 5.5% to 10% as the
insurer range. The 15% column stands for a trading firm and is an assumption: the analog note could
document only a 10% bank hurdle. The 4.0% column is a seller whose only cost is the gap between
Kalshi's rate and a Treasury bill.

**Next to the costs the project already measured.** On the same book the half-spread (2.25 cents a
contract) is 5.9% of fair value, the taker fee is 3.9%, and the all-in cost is 1.10 per $1 of
expected payout. The seller's monthly-roll load is 0.24 to 0.61 cents a contract at required
returns of 8% to 15%, below the fee and well below the spread. At sign-up it is 1.46 to 3.54 cents
a contract, as large as the fee and spread together at the top end. A seller that takes liquidity
instead of resting orders would also pay the 3.9% taker fee, more than its capital load at any
monthly lock-up.

**What changes the answer.**

| Condition | Effect on the load |
|---|---|
| How long the money is locked | Close to proportional. Selling the year at sign-up multiplies the book's capital-time by 6.4 (201 days against 31.6). |
| How rarely the cover pays | Scales with (1 - p) / p. See the grid below. |
| The seller's required return | Linear in the spread. At 8% the spread over Kalshi's rate is 4.5 points; at 15% it is 11.5 points. |
| Whether the account earns Kalshi's interest | About 0.5 points of premium on a monthly roll and about 3 points at sign-up. |
| Whether margin is approved for rain contracts | Hypothetical. At 10 / 25 / 50% of limit the book's monthly capital-time falls from 7,204 dollar-years to 1,161 / 2,873 / 5,557, and the sign-up figure from 45,896 to 7,253 / 18,064 / 35,112. At 10% the 8% load falls from 0.63% to 0.10% rolling and from 3.85% to 0.64% at sign-up. |
| Netting on one ladder | Helps only a seller of both tails, who posts 0.38 to 0.45 of the gross collateral. |
| Early close | A market closes once its strike is passed, which cuts the Dallas legs' load to 0.45 / 0.49 / 0.52 of the month-end figure at 8 / 10 / 15% (0.56 with no interest). The model applies this to the older ladders only (Dallas, Denver, Chicago); a filing of 2026-11-10 extends early expiry to every monthly rain market, so the other stations' legs would be cut too. It does nothing for a year-ahead sale. |

**The generic grid, at an 8% required return.** Load as a percent of the fair premium with Kalshi's
interest, then with none in brackets:

| Cover pays | 1 month | 3 months | 6 months | 13 months |
|---|---|---|---|---|
| 1 month in 20 (p = 0.05) | 7.1% (12.6%) | 21.0% (37.3%) | 41.5% (73.1%) | 86.8% (151.5%) |
| 1 month in 10 (p = 0.10) | 3.4% (6.0%) | 10.0% (17.6%) | 19.6% (34.6%) | 41.1% (71.8%) |
| 3 months in 10 (p = 0.30) | 0.9% (1.5%) | 2.6% (4.6%) | 5.1% (9.0%) | 10.7% (18.6%) |

Source: `cost_of_capital_grid.csv`. The project's companion contracts sit at the frequent-payer end
(38% on average), which is why their load is small. In the top-right cell the lock-up load with no
interest is larger than the fair premium itself.

**The docs 23-24 term sheets.** Doc 23's Dallas November quadratic ($6,000 nominal: limit $3,727,
fair premium $1,205, seller collateral $2,522) carries a load at 8% of 0.81% for one roll ($9.77),
1.56% at the 61 days the Dallas ladder was actually listed, and 9.55% at 13 months ($115.16).
Doc 24's deep-drought digital, paying $6,000 at 1 inch or less (p = 0.257, fair premium $1,543,
seller collateral $4,457), carries 1.12%, 2.15% and 13.19%. Across the 57 farm-months where doc
24's utility optimum is a single-bin digital, the digital pays with a median probability of 0.29
and its median load at 8% is 0.93% for one roll and 11.0% at 13 months.

### 4. "Traditional insurers do not tie up capital" is half right

**What is true.**

- **No insurer posts the full limit of each policy.** Capital is sized to a tail loss of the whole
  portfolio, such as the 99.5% one-year level (a 1-in-200 loss) under Solvency II, not to the sum
  of policy limits. That standard is from a search summary and is unverified here; the point that
  the US risk-based capital formula allows for diversification was read on
  [NAIC's page](https://content.naic.org/insurance-topics/risk-based-capital).
- **The capital stays invested.** US property and casualty insurers earned a 3.56% investment yield
  in 2025, mostly on bonds, on money that is theirs to place. Kalshi collateral sits at one
  clearinghouse at a rate Kalshi sets.
- **In most lines premium arrives before claims.** Over 2021-2025 US property and casualty
  insurers' average underwriting margin was only 1.3% of premium, while investment income was 9.3%
  of earned premium in 2025. They have paid for their capital largely out of investment income on
  policyholder money and surplus (researcher's arithmetic on
  [NAIC's 2025 results](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf)).

**What is false or incomplete.**

- **Insurers do hold capital, and a lot of it.** US property and casualty surplus was $1,266
  billion against $976.8 billion of net premiums written in 2025, about $1.29 of capital per $1 of
  annual premium.
- **That capital is not free.** Estimates of the return insurer equity must earn run from 6.1% for
  US property and casualty insurers
  ([Damodaran](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/wacc.html), a CAPM
  figure) to 10.5% for reinsurers in 2026 (Guy Carpenter, via
  [Reinsurance News](https://www.reinsurancene.ws/guy-carpenter-expects-reinsurance-industry-to-generate-roe-of-16-6-in-2026/)),
  about 2 to 6 points over risk-free. Regulators use 4% (United Kingdom, snippet only) to 6%
  (European Union, cut to 4.75% from 30 January 2027) over risk-free. Achieved returns were higher:
  reinsurers earned 16.4% to 21.9% on equity in 2023-2025, and US crop insurers earned 16.8% on
  retained premium in 2011-2022 against a 14.5% target and a 10.2% market-based benchmark
  ([GAO](https://www.gao.gov/assets/d24106086.pdf)). The cost of that capital is in the premium.
- **The float is missing for this kind of business.** A one-month rain contract generates almost
  none. Federal crop insurers get little either:
  [AM Best](https://web.ambest.com/docs/default-source/events/market-segment-report---us-crop-insurance-writers-benefit-as-weather-impacts-ease.pdf?sfvrsn=d22a909_1)
  notes that premiums "are not due until the end of the insurance period". PRF signs up on
  1 December and bills on 1 September, with premium
  netted against any indemnity already owed. The model costs that timing gap for an insurer that
  hedges on Kalshi and bills like PRF: 3.08% of premium at an 8% required return if it buys month
  by month (141 days advanced) and 6.01% if it buys at sign-up (274 days). That is more than the
  collateral load itself, and it applies the full required return, because a receivable earns
  nothing.
- **Crop insurers' low capital is the government's doing.** GAO attributes it to "the reinsurance
  arrangement with the federal government". It is evidence about the federal backstop, not about
  insurers in general.
- **Full collateral is already normal for weather-like risk.** Fully collateralized "alternative"
  capital was $136 billion of $785 billion of global reinsurer capital at the end of 2025, about
  17%. Its investors accept the lock-up because the collateral earns a money-market yield (about
  4.08% in October 2026) and the spread pays for the risk.

**What the difference is worth on this book.** The model compares Kalshi's collateral with what a
conventional insurer would hold against the same nine hedges, using 75 years of station payouts
(1951-2025):

| Capital standard for the whole year | Capital | Share of limit | Kalshi collateral is this many times larger |
|---|---|---|---|
| 1-in-20 annual loss, empirical | $25,528 | 0.19 | 3.3 |
| 1-in-200, season-resampled | $48,365 | 0.36 | 1.7 |
| Worst of 75 years (1976) | $61,575 | 0.46 | 1.4 |
| Kalshi, whole year open at once | $83,245 | 0.62 | 1.0 |

That credit is mostly a credit across months, and a monthly roll already captures it because the
same cash is reused. Counted as capital times time, a monthly roll on Kalshi ties up 7,204
dollar-years against 5,402 to 6,866 for an insurer writing monthly policies, a ratio of 1.05 to
1.33. A year-ahead sale ties up 45,896 against 25,550 to 34,145, a ratio of 1.34 to 1.80. Priced at
an 8% required return and the same spread, the insurer's capital charge would be 0.48% to 0.61% of
fair premium with monthly policies against Kalshi's 0.63%, and 2.25% to 3.01% against 3.85% for a
year sold at sign-up.

Within a single month there is little to diversify: the book rests on 5 stations, winter dry
spells are regional, and in 6 of 7 months every contract in the book paid in at least one of the
75 years. Peak collateral outstanding is $27,336 (January) when rolling, $44,047 when two ladders
are open at once, and $83,245 at sign-up. The insurer has one further edge that the comparison
above leaves out: its capital earns the T-bill rate, 0.55 points more than Kalshi's.

These figures treat the book as standing alone. An insurer adding it to a large unrelated portfolio
would need less extra capital than 0.19 to 0.46 of limit; the insurer note's illustrative range
for a large diversified book is 1% to 15% of limit, which it flags as its own arithmetic and not a
published figure. So the fair statement is this: a traditional insurer ties up less capital per
dollar of limit and keeps it invested, but it still has to hold that capital and pay for it, and
for a monthly contract the saving is a fraction of a percent of premium.

### 5. The lock-up load is not the risk premium

**Two different charges.** The load in this document is the cost of locked capital: the seller's
general required return, less interest earned, times the cash posted, times the time. It depends
only on how much cash and for how long. A risk premium is extra pay for the contract's own risk:
the swing in payouts, their correlation with the seller's other business, and doubt about the true
probability. It would exist even if no cash were locked. The model prices only the first. It also
gives no credit for what full collateral buys the farmer, which is freedom from counterparty
default.

**What fully collateralized investors earn above expected loss.** Catastrophe bonds are the
closest analog: investors post the full limit, the collateral earns a money-market yield, and a
separate spread pays for expected loss, capital and risk. That spread exceeded expected loss by
1.78% a year on 30 October 2026, 2.3% in a Lane Financial note of 28 September 2026 and 3.33% in late
May 2026, so 1.8% to 3.3% across readings from May to October 2026, and by 7.2% to 7.6% at issue in
the hard market of 2023-2024
([Artemis on Plenum](https://www.artemis.bm/news/cat-bond-risk-spreads-fall-to-lowest-level-since-2017-as-tightening-continued-in-october-plenum/);
[Lane Financial](https://www.artemis.bm/wp-content/uploads/2026/09/How-Soft-is-the-Soft-Market-9_28_2026.pdf);
[Artemis Q3 2025 report](https://www.artemis.bm/wp-content/uploads/2025/09/catastrophe-bond-ils-market-report-q3-2025.pdf)).
New issues paid 3.71 times expected loss in 2024, 3.0 times in 2025 and 2.4 times in 2026 to date.

**For a diversified investor, capital and risk together are still small on one-month cover.** The
margin above expected loss is those investors' pay for both. Read as a spread over what the
collateral earns, 1.8 to 3.3 points is close to the model's 5.5% column (a 2.0-point spread),
where the companion book's monthly load is 0.28%. This is this document's reading; the analog note
classes farm rainfall as a diversifying risk for such a portfolio.

**A fixed yearly charge on the limit shows up there too.** Regressions on 1998-2008 issuance find a
constant of about 1.3% to 3.8% of limit a year that does not shrink with expected loss
([Bodoff and Gan](https://variancejournal.org/article/120790-an-analysis-of-the-market-price-of-cat-bonds)),
and Moody's describes "a minimum absolute risk margin on any deal, largely independent of EL"
that covers investors' "cost of capital, minimum return hurdle, transaction/monitoring costs and an
illiquidity premium"
([Artemis on Moody's](https://www.artemis.bm/news/economics-of-ils-and-appetites-of-investors-change-with-the-reinsurance-cycle-moodys/)).
A June 2026 deal with an expected loss of 0.19% still paid a 1.95% spread, about 10 times its
expected loss. This is the same shape as the model's result: a charge on the
limit matters most when the payout is rare. The sources do not separate capital cost from risk
premium cleanly. The researcher reads the constant as capital cost plus frictions and the slope
above 1 as the risk premium, and that reading is an inference.

**The outside numbers land where the model does.** The analog note applies required extra returns
of 1.3% to 2.5% a year (the catastrophe-bond range) to one-month cover that pays 1 month in 10 and
gets 0.10 to 0.19 cents per $1 of cover; at 6.5% a year (a 10% bank hurdle less Kalshi's rate) it
gets 0.49 cents. The model's grid gives 0.15 cents at a 2.0-point spread and 0.48 cents at 6.5
points. Bank derivative desks use the same recipe: a capital charge at a hurdle such as 10% and a
funding charge at a spread such as 50 bp, each times the amount tied up and the time
([Green, Kenyon and Dennis](https://discovery.ucl.ac.uk/10140255/1/2014-12%20RISK%20kva.pdf)).

**Stand-alone risk loadings are an order of magnitude larger.** Weather-derivative texts add 20%
to 25% of the payoff's standard deviation. For cover that pays 1 month in 10 the standard deviation
is 0.30, so the loading is 6 to 7.5 cents on a 10-cent expected payout, or 60% to 75% (researcher's
arithmetic). Documented index-insurance programmes paid out 30% to 65% of premium, which is a
premium of 3.3 to 1.5 times expected payout. Against those, the worked example's 0.34 cents is
small. Collateral is not the reason weather cover sells at multiples of expected loss.

**When capital is scarce the two blur.** CME temperature futures needed margin of only about 5.4%
of notional in 2008-2011 and were priced near fair value in normal times, but a 26% annualized
premium appeared in 2008-2009 when dealer capital was scarce, largest for contracts with the
highest margin
([Weagley](https://ou.edu/content/dam/price/Finance/energyfinanceconference/Financial%20Sector%20Stress%20and%20Asset%20Prices.pdf)).
On an early prediction market that paid no interest, the bias from lock-up was arbitraged away only
by traders with discount rates below 15% to 25%
([Page and Clemen](https://people.duke.edu/~clemen/bio/Published%20Papers/45.PredictionMarkets-Page&Clemen-EJ-2013.pdf)).
In reinsurance, collateral trapped after loss events reached about $15 billion in early 2019, 16%
of alternative capital. Sponsors had paid a token extension spread of about 0.5% a year for holding
it, and investors pushed back on that after Hurricane Ian; both of those points come from a search
summary and are unverified.

**What Kalshi's own prices show.** On Kalshi, contracts priced at 10 cents or less lost over 60% of
their stake, and makers who bought contracts at 50 cents or more earned 2.6%, in a sample of prices
within 10 days of close ([Bürgi, Deng and Whelan](https://www.karlwhelan.com/Papers/Kalshi.pdf)).
That is a premium paid by buyers of cheap contracts, not time value. On the drought side the
project found the opposite of a markup: NO asks at listing were 2.1 cents below climatology at
Dallas and Denver (doc 09). Today's YES holders are not pricing their capital. The load in this
document is what a professional seller would need inside the spread, not an extra on today's
quotes.

### 6. Where lock-up length bites: two block trades and the season-long contracts

A separate report covers outdoor-business weather cover in full. Three of its examples show the
mechanism.

**The JFK flight-cancellation trade.** A conference organiser paid $12,000 for $3 million of cover
(3 million contracts at 0.4 cents), executed on 27 July 2026 and announced the next day for 21
October 2026, with a market maker on the other side
([NEXTPredict press release](https://nextpredict.io/market-news/industry/nextpredict-executes-first-ever-conference-hedge-through-kalshi/)).
If the seller's side was fully cash-funded it locked $2,988,000 for 86 days. The premium alone is a
0.40% return for the period, about 1.7% a year, before any expected loss. Run through this
document's formula with a probability near zero, an 8% required return and Kalshi's interest, the
lock-up load alone is about 1.0 cent per $1 of cover (1.8 cents with no interest), against the 0.4
cents the seller was paid. So at that price the seller was accepting much less than 8% on locked
cash, was not posting full cash, or valued something else in a publicised first trade. All of this
is inference: press reports say the seller "put up" about $3 million, and its actual collateral
terms were not checked.

**The coaching-bonus hedge.** In August 2026 an insurer bought a $3 million payout for $662,050
across five contracts, with counterparties posting $2,337,950 for a college football season
([Insurance Business](https://www.insurancebusinessmag.com/us/news/breaking-news/prediction-markets-are-becoming-a-cheaper-reinsurance-alternative-for-sports-bonus-risk-588946.aspx)).
The premium was 22.1% of the limit, so the sellers posted $3.53 per $1 of premium, against $249
per $1 in the JFK trade and $1.63 on the project's companion book. That ratio is the (1 - p) / p
term of the formula, and it is why a few months of lock-up weigh so differently on the two trades.
For a payout about as likely as the coaching bonus, the grid's 6-month column brackets the load at
an 8% required return: 5.1% of the fair premium at p = 0.30 and 19.6% at p = 0.10.

**Kalshi's season-long rain-day contracts.** A contract class certified on 2026-11-12, and amended on 2026-11-25, counts days
with rain in set hours over a whole season. The New York weekday contract, opened 2026-11-26, runs
from 1 December 2026 to 1 June 2027 and pays from $0 at 17 days to $1 at 29 days; the class is
listed in 33 cities. Its book was empty when sampled on 2026-11-28 and again on 2026-11-29 (no bids, 1 contract offered at 0.99, no trades). A
seller who trades at listing is locked 187 days, about six months. The formula needs only the
expected payout per $1 of limit, so it applies to a sloped payout as well (this document's
inference; the model did not run these contracts). On the grid's 6-month column at an 8% required
return, the load is 5.1% of the fair premium for cover with an expected payout of 0.30 per $1 and
19.6% at 0.10 (9.0% and 34.6% with no interest). These contracts also show that Kalshi's listing
horizon is a choice by contract: monthly rain ladders are listed only for the current and next
month (doc 05), while this class is listed six months ahead.

### 7. Where the notes disagree, and which figure this document uses

| Topic | What the notes say | Used here, and why |
|---|---|---|
| The formula's small print | The analog and insurer notes use a shortcut, load = spread x amount locked x time, with no divisor. The insurer note applies it to the full $1 of limit. The model note uses the closed form in section 1, charged on what the seller actually posts. | The model's closed form. It is checked against the cash flows. The shortcut is within 1.1% of it at one month but drifts at long lock-ups, and charging the full $1 overstates the load most for cover that pays often. |
| What interest accrues on | The rules note stresses that interest is on the mark, so the base shrinks when the market moves against the seller. The model shows the mark and cash-posted readings differ by at most 1.9% of the load. | Interest on the mark (the model's base case). |
| An insurer's required return | The insurer note's evidence runs from 6.1% to 10.5%, about 2 to 6 points over risk-free. The model note labels only 8% and 10% as the insurer range. | 8% central, 5.5% to 10% as the range. The grid has no 6% column; 5.5% is the nearest. |
| The 15% required return | The model note calls it a trading firm. The analog note could not confirm a 15% bank hurdle, and its 15% to 25% figure is for retail-style traders on a market with no interest. | Shown as an assumption. |
| The risk-free rate | The model uses 4.05% (the project's constant for the 3-month T-bill). The insurer note reads the 3-month Treasury at 4.35% on 2026-11-27 and 3.87% on average in 2026. | 4.05%. It enters only the insurer comparison and the buyer's prepayment. The seller's load depends on the required return minus Kalshi's rate. |
| Catastrophe-bond pay above expected loss | The analog note's 2025-2026 range is 2.3% to 3.3% a year. The insurer note has a later reading of 1.78% (30 October 2026). | 1.8% to 3.3%, covering both. They are different dates and index providers. |
| Polymarket's rate | The rules note read 3.25% on the help page (modified 2026-06-01). The analog note quotes 4.00% from the docs page. | Both are reported. The docs page states 4.00%; the help page's 3.25% is the rate in a worked example. |
| Verification of shared sources | AM Best's multiples are a snippet in the insurer note and read in the analog note. The 20% to 25% loading paper is read in the insurer note and a snippet in the analog note. | Carried as read by one researcher; the values agree. |
| How far ahead Kalshi lists | The model note and doc 05 say only the current and next month are listed. The sibling note found contracts opened 2026-11-26 that run to 1 June 2027. | Both hold. The first is about monthly rain ladders; the second is a new contract class. |
| When Collateral Return began | Doc 05 dates it 2026-05-17. The rules note finds Kalshi's announcement dated 2022-12-01. | Not resolved; see open questions. |

## Implications for the project

1. **Full collateral is not why Kalshi cover costs more than PRF.** On a monthly roll the seller's
   load (0.63% to 1.61% of fair premium) is below the taker fee (3.9%) and the half-spread (5.9%)
   on the same book. Doc 09's gap of 1.09 against 0.61 per $1 of expected payout comes from the
   subsidy and the spread. The cost stack in docs 09 and 21 stands, and the seller's load should
   not be added on top of today's quotes, since NO asks were 2.1 cents below climatology.
2. **The proposal to list ladders 6-12 months ahead has a seller-side price.** Doc 17,
   MILESTONE_2.md and DEMO.md ask for earlier listing. A sale at PRF's sign-up costs the seller
   3.85% to 9.32% of fair premium (6.74% to 12.00% with no interest), 6.4 times the capital-time of
   a monthly roll. The final paper should state that cost next to the proposal. One way round it
   (this document's suggestion, not tested): the farmer commits at sign-up but the contracts are
   bought month by month, for example through the pooled orders already on the roadmap.
3. **Rare-payout and convex shapes carry more collateral per premium dollar.** Doc 24's
   deep-drought digital costs the seller 1.12% for one roll but 13.19% at 13 months, and the
   p = 0.05 row of the grid reaches 86.8%. The designs of docs 23-24 hold for monthly contracts. A
   season-long or year-ahead version needs this load added to doc 24's 20% price load.
4. **The liquidity plan should charge for collateral.** A market maker's resting quotes also
   reserve funds, Kalshi's programmes pay rewards but give no capital relief, and its "Daily Rain"
   series has 1 paid provider. A simulated market maker or pooled-order scheme can price its
   capital with the formula in Detail 1, using the script's flags. A maker that also holds a
   loss reserve for the season needs several times more: doc 26 puts its ranch-put maker at 12%
   of premium, and doc 38 shows which part of that is collateral. If margin reached rain
   contracts at 10% of limit, the monthly load would fall from 0.63% to 0.10%.
5. **An insurer wrapper should collect premium up front.** Billing like PRF on 1 September costs
   the insurer 3.08% to 6.01% of premium at an 8% required return, more than the collateral.
6. **Season-long contracts are where this matters.** For the outdoor-business work and for any
   two-month or seasonal rain contract, read the 3-month and 6-month columns of the grid, not the
   monthly figure.
7. **How to say it in the paper.** "Full collateral costs a professional seller about 1% of
   premium on a monthly rain contract, and 4% to 12% if the cover is sold a year ahead; it is a
   small part of the gap to PRF, and it is separate from the risk premium." The figures are
   break-even prices from a model at required returns of 8% to 15%, not observed markups.

## Unverified claims and open questions

- **Reconciled with doc 26 (2026-11-29).** [Doc 26](../analysis/26_intermediary_capital.md), on
  what an insurer or market maker in the middle of a two-way rain market would cost, reports that
  its maker's capital costs about 12% of premium, against about 0.6% here for a monthly roll.
  [Doc 38](../analysis/38_capital_cost_reconciliation.md) rebuilds both figures from the formula
  in Detail 1 and walks from one to the other. Four inputs differ: doc 26's required return is 12%
  against 8% here (1.88 times); its puts pay less often than the companion hedges, so the seller
  posts $6.40 per $1 of premium against $1.63 (3.92 times); it charges the season's peak
  requirement for five months where this document locks each month's cash for 31.6 days (1.26
  times); and it adds a reserve for a 1-in-200 loss on months already settled (2.50 times). That
  reserve is 60% of doc 26's requirement. It is risk capital, the item section 5 here keeps
  separate, and not a cost of the collateral rule. Run through this document's convention, doc
  26's book costs 2.48% of the fair premium at an 8% required return and 4.67% at 12%. Run through
  doc 26's convention, the companion book costs at least 3.47% and 6.38%. Quote the two figures as
  different quantities: the lock-up alone (this document) and a stand-alone maker's season capital
  (doc 26).
- **Doc 05's date for Collateral Return.** [Doc 05](05_kalshi_weather_markets.md) (section 2)
  cites the "Collateral Return" help article with the date 2026-05-17, and the project has read
  that as the feature's launch. Kalshi's own announcement page carries datePublished 2022-12-01
  (modified 2025-08-19), and a help article was archived on 2024-09-10. What looks newer is the
  opt-in toggle, the directional (strike-ladder) groups and per-subaccount netting, none of which
  could be dated. Doc 05 was not edited.
- **"Underwriter collateral" here is not the "issuer capital" of docs 23-24.** Issuer capital
  there is the 95th percentile of the yearly shortfall of a farm-settled product against its hedge:
  capital against basis risk, held by the insurer itself, with no time or rate attached (median
  0.30 per $1 of protection, 2.14 per $1 of premium for the linear shape). Underwriter collateral
  here is limit minus premium, posted at the exchange by the counterparty (2.37 per $1 of premium
  for the same shape). The two happen to be close. A farm-settled insurer bears both; an
  exchange-settled product bears only the second. Docs 23-24 were not edited.
- **Does an institutional seller earn Kalshi's interest?** No public document says. Market-maker
  agreements are confidential. Both cases are shown throughout.
- **Margin.** CFTC action on the 2026-09-22 filing could not be confirmed from the CFTC's own
  record; the reported 90-day review rests on one newsletter seen as a search summary. The margin rates and eligibility criteria are
  redacted, so whether a monthly rain contract would qualify, and at what rate, is unknown. The
  10 / 25 / 50% rows are placeholders.
- **The required return itself.** Which rate a real seller of rain cover applies is not settled.
  The 15% trading-firm figure is an assumption. No source gives a Kalshi market maker's return on
  capital.
- **Who ends up paying the load.** The model gives the seller's break-even price. It does not say
  how much a thin market would pass to the farmer, and current drought-side prices show none of it.
- **The 1-in-200 insurer capital.** It cannot be read off 75 years. The worst observed year (1976)
  exceeds both resampled 1-in-200 losses, so the 0.36 share is optimistic and 0.46 is the safer end.
- **Fair value, not traded prices.** Only November 2026 had a saved book, so collateral is valued
  at fair value. At the model price it would be $80,225 instead of $83,245.
- **Snippet-only facts.** The UK 4% cost-of-capital rate, the Solvency II 99.5% standard and the
  0.5% extension spread come from search summaries and were not opened. The Solvency II risk-margin
  formula in the insurer note is from the researcher's memory and is not used here.
- **Does a clearing member earn interest?** The perpetual-futures filing says its 7% is paid "in
  lieu of any lesser interest payment that would otherwise be made by the Clearing House" to
  clearing members. That is mild public evidence that non-retail members receive a base rate. It
  does not settle market-maker accounts.
- **The JFK trade.** Whether the seller posted full cash for the life of the trade was not found.
  Search summaries on 2026-11-29 report that the contract resolved No.
- **The season-long contracts.** They were not run through the model; the 6-month grid column is an
  illustration.
- **Quoting convention.** The formula reads rates as simple annual rates. The model note reports
  that reading them as effective annual yields changes the load by a few percent of itself at short
  lock-ups and high required returns.
- **A rain-specific risk premium.** No dealer-quoted loading for rainfall cover was found. The
  comparison in section 5 uses catastrophe bonds, temperature futures and index insurance.
- **The Polymarket rate.** Two Polymarket pages show 3.25% and 4.00%; the date of the change was
  not found.

## Sources

**Working notes this document synthesizes** (in `research_notes/`, untracked at the time of
writing)
- [kalshi_collateral_interest_rules.md](../../research_notes/Kalshi%20collateral%20cost%20of%20capital/kalshi_collateral_interest_rules.md):
  Kalshi's collateral, interest and margin rules as of November 2026 ("rules note").
- [insurer_cost_of_capital_pricing.md](../../research_notes/Kalshi%20collateral%20cost%20of%20capital/insurer_cost_of_capital_pricing.md):
  how insurers, reinsurers and US crop insurers hold and charge for capital ("insurer note").
- [collateralized_risk_transfer_analogs.md](../../research_notes/Kalshi%20collateral%20cost%20of%20capital/collateralized_risk_transfer_analogs.md):
  catastrophe bonds, derivative funding charges, prediction-market lock-up ("analog note").
- [project_capital_load_model.md](../../research_notes/Kalshi%20collateral%20cost%20of%20capital/project_capital_load_model.md):
  the load on this project's contracts ("model note"), with the script's full output.
- [user_supplied_articles.md](../../research_notes/Outdoor%20business%20weather%20cover/user_supplied_articles.md)
  (Key Question 5) and
  [kalshi_hedge_feasibility.md](../../research_notes/Outdoor%20business%20weather%20cover/kalshi_hedge_feasibility.md)
  (sections 1 and 5): the two block trades and the season-long contracts ("sibling notes").

**Project code, data and docs**
- [`scripts/run_cost_of_capital.py`](../../scripts/run_cost_of_capital.py); outputs
  [`cost_of_capital_grid.csv`](../../data/processed/cost_of_capital_grid.csv),
  [`cost_of_capital_project.csv`](../../data/processed/cost_of_capital_project.csv),
  [`cost_of_capital_companion_legs.csv`](../../data/processed/cost_of_capital_companion_legs.csv),
  [`cost_of_capital_book_years.csv`](../../data/processed/cost_of_capital_book_years.csv).
- `src/agri_hedge/pricing.py` (`KALSHI_APY`, `DEFAULT_TBILL_RATE`, `capital_cost`);
  `data/processed/prf_rules.yaml` (sign-up and billing dates).
- [Doc 05](05_kalshi_weather_markets.md) (Kalshi contract mechanics),
  [doc 09](../analysis/09_payout_comparison.md) (cost comparison, NO asks),
  [doc 17](../analysis/17_contract_gaps_and_proposals.md) (earlier listing),
  [doc 21](../analysis/21_prf_companion.md) (PRF Companion),
  [doc 23](../analysis/23_exotic_payouts.md) and [doc 24](../analysis/24_contract_design.md)
  (payout shapes, issuer capital), [MILESTONE_2.md](../MILESTONE_2.md), [DEMO.md](../DEMO.md).

**Kalshi and its regulators** (live pages retrieved 2026-11-28)
- Kalshi Help, "APY on Kalshi":
  https://help.kalshi.com/navigating-the-exchange/your-portfolio/apy-on-kalshi (canonical
  https://help.kalshi.com/en/articles/13823847-apy-on-kalshi). Archived captures:
  https://web.archive.org/web/20241029151734/https://help.kalshi.com/faq/interest-apy-on-kalshi ,
  https://web.archive.org/web/20251219054405/https://help.kalshi.com/navigating-the-exchange/your-portfolio/apy-on-kalshi ,
  https://web.archive.org/web/20260918141126/https://help.kalshi.com/en/articles/13823847-apy-on-kalshi ,
  https://web.archive.org/web/20261018230450/https://help.kalshi.com/en/articles/13823847-apy-on-kalshi
- Kalshi News, "Interest on cash and open positions", 2024-10-10:
  https://news.kalshi.com/p/interest-cash-open-positions
- KalshiEX LLC, Rulebook v1.18, filed with the CFTC July 2025:
  https://www.cftc.gov/sites/default/files/filings/orgrules/25/07/rules07012525155.pdf
- Kalshi Klear LLC, Perpetual Interest Program, Regulation 40.6(a) filing, 2026-08-14:
  https://www.cftc.gov/filings/orgrules/rules08142616955.pdf
- Kalshi Klear LLC, Event Contract Margin Framework, Regulation 40.5(a) filing (public version),
  2026-09-22:
  https://kalshi-public-docs.s3.amazonaws.com/regulatory/notices/Klear%2040.5%28a%29%20Event%20Contract%20Margin%20-%20PUBLIC.pdf
- Cboe Global Markets, comment letter on the Kalshi Klear margin proposal, 2026-11-04:
  https://cdn.cboe.com/resources/government_relations/Cboe-Response-to-Kalshi-Klear-Event-Contract-Margin-Framework-Proposal.pdf
- Deadspin, "Kalshi wants to give institutional traders margin options for long-dated contracts",
  2026-09-23:
  https://deadspin.com/prediction-markets/legal-news/kalshi-wants-to-give-institutional-traders-margin-options-for-long-dated-contracts/
- Kalshi News, "Collateral return": https://news.kalshi.com/p/collateral-return ; Kalshi Help,
  "Collateral Return": https://help.kalshi.com/trading/advanced-options/collateral-return ;
  archived help article, 2024-09-10:
  https://web.archive.org/web/20240910013404/https://help.kalshi.com/getting-started/collateral-return
- Kalshi Help, "Market Maker Program": https://help.kalshi.com/markets/market-maker-program ;
  "Liquidity Provider Program":
  https://help.kalshi.com/en/articles/15410219-liquidity-provider-program.md ; KalshiEX LLC,
  Designated Liquidity Provider programme filing, 2026-10-14:
  https://www.cftc.gov/filings/orgrules/rules10142633803.pdf
- Kalshi Help, "Market Outcomes": https://help.kalshi.com/en/articles/13823826-market-outcomes.md
- KalshiEX LLC, PRECIPDAYSSCALAR product certification, 2026-11-12:
  https://assets.kalshi.com/regulatory/product-certifications/PRECIPDAYSSCALAR.pdf ; Kalshi Trade
  API, markets for series KXPRECIPDAYSWEEKDAYS, pulled 2026-11-28:
  https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXPRECIPDAYSWEEKDAYS
- Board of Governors of the Federal Reserve System, "Open Market Operations":
  https://www.federalreserve.gov/monetarypolicy/openmarket.htm

**Other venues**
- Polymarket Help, "Holding Rewards":
  https://help.polymarket.com/en/articles/13364459-holding-rewards ; Polymarket docs, "Holding
  rewards": https://docs.polymarket.com/polymarket-learn/trading/holding-rewards ; blocmates,
  2025-09-25:
  https://www.blocmates.com/news-posts/polymarket-introduces-4-annualized-yield-for-long-term-market-positions
- Interactive Brokers, ForecastEx incentive coupon FAQ:
  https://www.interactivebrokers.com/support/faq/content/forecastex-forecast-contracts-offer-incentive-663032988 ;
  "Trade Event Contracts": https://www.interactivebrokers.com/en/trading/products-event-contracts.php

**Insurer capital and pricing**
- NAIC, "U.S. Property & Casualty and Title Insurance Industries, 2025 Full Year Results":
  https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf ;
  NAIC, "Risk-Based Capital": https://content.naic.org/insurance-topics/risk-based-capital
- Damodaran, A., "Cost of Equity and Capital (US)", data of January 2026:
  https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/wacc.html
- Reinsurance News, "Guy Carpenter expects reinsurance industry to generate ROE of 16.6% in 2026",
  2026-06-30:
  https://www.reinsurancene.ws/guy-carpenter-expects-reinsurance-industry-to-generate-roe-of-16-6-in-2026/
- Reinsurance News, on Aon's Reinsurance Market Dynamics, 2026-04-01:
  https://www.reinsurancene.ws/new-highs-for-traditional-alternative-takes-global-reinsurer-capital-to-record-785bn-aon/
- US Government Accountability Office, GAO-24-106086, crop insurance company returns:
  https://www.gao.gov/assets/d24106086.pdf
- AM Best, "US Crop Insurance Writers Benefit as Weather Impacts Ease", July 2025:
  https://web.ambest.com/docs/default-source/events/market-segment-report---us-crop-insurance-writers-benefit-as-weather-impacts-ease.pdf?sfvrsn=d22a909_1
- USDA Risk Management Agency, Rainfall Index Plan Common Policy 25.1-RI:
  https://www.rma.usda.gov/sites/default/files/2025-02/Rainfall%20Index%20Plan%20Common%20Policy%2025.1-RI.pdf ;
  Farmers Mutual Hail, PRF dates:
  https://fmh.com/insurance/mpci-products/pasture-protection/pasture-rangeland-forage
- William Fry, "Solvency II reform: key changes", 2026-10-07:
  https://www.williamfry.com/knowledge/solvency-ii-reform-key-changes/
- Norton Rose Fulbright, "Ten things you need to know about Solvency UK" (snippet only):
  https://www.nortonrosefulbright.com/en/knowledge/publications/8dc84382/ten-things-you-need-to-know-about-solvency-uk
- Skadden, "The Standard Formula: A Guide to Solvency II, Chapter 8", June 2024 (snippet only):
  https://skadden.com/insights/publications/2024/06/the-standard-formula-a-guide-to-solvency-ii-chapter-8
- US Department of the Treasury, daily par yield curve rates, 2026:
  https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv
- Giné, X., Menand, L., Townsend, R. and Vickery, J., "Microinsurance: A Case Study of the Indian
  Rainfall Index Insurance Market":
  https://economics.mit.edu/sites/default/files/2022-09/Microinsurance%20%20-%20A%20Case%20Study%20of%20the%20Indian%20Rainfall%20Index%20Insurance%20Market%20-%20WP_0.pdf
- World Bank Policy Research Working Paper 5985 (2012), on India's weather-based crop insurance:
  https://documents1.worldbank.org/curated/en/693741468269445619/pdf/WPS5985.pdf
- arXiv 2411.12013 (2024), weather-derivative pricing, section 5:
  https://arxiv.org/html/2411.12013v1

**Catastrophe bonds, derivatives and prediction-market studies**
- Artemis, on Plenum's cat bond market yield at 30 October 2026, 2026-11-05:
  https://www.artemis.bm/news/cat-bond-risk-spreads-fall-to-lowest-level-since-2017-as-tightening-continued-in-october-plenum/
- Lane Financial, "Soft Markets" trade note, 2026-09-28:
  https://www.artemis.bm/wp-content/uploads/2026/09/How-Soft-is-the-Soft-Market-9_28_2026.pdf
- actuary.info, summary citing Artemis and Plenum, May 2026:
  https://actuary.info/insights/cat-bond-spread-compression-retro-pricing
- Artemis, Q3 2025 Catastrophe Bond and ILS Market Report:
  https://www.artemis.bm/wp-content/uploads/2025/09/catastrophe-bond-ils-market-report-q3-2025.pdf
- Artemis, on AM Best's loss multiples, 2026-09-25:
  https://www.artemis.bm/news/as-cat-bond-loss-multiples-tighten-am-best-urges-investors-towards-greater-selectivity/
- Bodoff, N. and Gan, Y., "An Analysis of the Market Price of Cat Bonds", Variance 6(2):
  https://variancejournal.org/article/120790-an-analysis-of-the-market-price-of-cat-bonds
- Artemis, on Moody's view of ILS economics, 2026-10-06:
  https://www.artemis.bm/news/economics-of-ils-and-appetites-of-investors-change-with-the-reinsurance-cycle-moodys/
- Artemis, on Gothaer's Yardstick Re 2026-1, 2026-06-24:
  https://www.artemis.bm/news/gothaer-secures-e100m-yardstick-re-flood-catastrophe-bond-at-lower-pricing/
- Artemis, on Aon's trapped-collateral estimate, 2019-07-11:
  https://www.artemis.bm/news/ils-collateral-still-trapped-by-loss-activity-amounts-to-roughly-15bn-aon/
- Insurance Insider ILS, on extension spreads (snippet only):
  https://www.insuranceinsiderils.com/article/2ayjbyckiws8f3vdbxszk/industry-wide-section/cat-bond-investors-push-back-on-terms-as-hard-market-bites
- Green, A., Kenyon, C. and Dennis, C., "KVA: Capital Valuation Adjustment", Risk, December 2014:
  https://discovery.ucl.ac.uk/10140255/1/2014-12%20RISK%20kva.pdf
- Risk.net, "JP Morgan takes $1.5 billion FVA loss", 2014:
  https://www.risk.net/derivatives/2322843/jp-morgan-takes-15-billion-fva-loss
- Weagley, D., "Financial Sector Stress and Asset Prices", 2015 draft:
  https://ou.edu/content/dam/price/Finance/energyfinanceconference/Financial%20Sector%20Stress%20and%20Asset%20Prices.pdf
- Page, L. and Clemen, R., "Do Prediction Markets Produce Well-Calibrated Probability Forecasts?",
  Economic Journal, 2013:
  https://people.duke.edu/~clemen/bio/Published%20Papers/45.PredictionMarkets-Page&Clemen-EJ-2013.pdf
- Bürgi, C., Deng, W. and Whelan, K., study of Kalshi contract prices, January 2026 version:
  https://www.karlwhelan.com/Papers/Kalshi.pdf

**Trades cited as examples**
- NEXTPredict press release, 2026-07-28:
  https://nextpredict.io/market-news/industry/nextpredict-executes-first-ever-conference-hedge-through-kalshi/
- CryptoBriefing, 2026-10-12:
  https://cryptobriefing.com/nextpredict-hedges-conference-flight-cancellations-kalshi/
- Gaming America, 2026-07-29:
  https://gamingamerica.com/news/1091577/flight-cancellation-markets-kalshi-institutional-hedge-publicity-stunt
- Insurance Business, "Prediction markets are becoming a cheaper reinsurance alternative for sports
  bonus risk", 2026-09-07:
  https://www.insurancebusinessmag.com/us/news/breaking-news/prediction-markets-are-becoming-a-cheaper-reinsurance-alternative-for-sports-bonus-risk-588946.aspx
