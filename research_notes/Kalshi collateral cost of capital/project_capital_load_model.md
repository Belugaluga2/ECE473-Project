# Project-side capital load model: what full collateral costs in Kalshi rain cover

**Written:** 2026-11-28. **Script:** `scripts/run_cost_of_capital.py`. **Data written:** `data/processed/cost_of_capital_grid.csv`, `cost_of_capital_project.csv`, `cost_of_capital_companion_legs.csv`, `cost_of_capital_book_years.csv`. **Status:** arithmetic on the project's own contracts and prices, parametric in the rates. No doc under `docs/` was touched.

**The question.** A Kalshi contract is fully collateralized: the two sides of "rain above X inches" together post $1 until it settles. Whoever sells drought cover there is long YES, has its cash locked, and is credited Kalshi's interest. How much extra premium does that seller need, net of the interest, for the contracts this project actually uses?

**Base case, as settled by the web research** (`kalshi_collateral_interest_rules.md` in this folder, sections 1 and 3):
- Kalshi's rate is 3.50%, variable (3.25% to 4.05% since October 2024). It accrues on cash plus positions marked at the last traded price.
- Institutional and market-maker accounts are not confirmed to receive it, so every result carries a "no interest" figure.
- Every contract is still fully collateralized, with netting only inside one event. The margin framework filed 2026-09-22 is not confirmed approved, so the fractional-capital rows are the "if margin is approved" case.

"Load" below means the extra premium the long-YES side needs to earn its hurdle return on the cash it posts, as a percent of the fair premium (the expected payout). The spread s is the hurdle minus the Kalshi rate. Which hurdle is right is not settled here; the grid covers s = 0.5%, 2%, 4.5%, 6.5% and 11.5%, which at a 3.50% Kalshi rate are hurdles of 4.0% (about the 4.05% T-bill, the frictionless view), 5.5%, 8.0% and 10.0% (about 4 to 6 points over the T-bill, the insurer range) and 15.0% (a trading firm).

## 1. The numbers that matter most

**1. The formula in the starting frame is right.** Per $1 of cover that pays with probability p, held T years:

    load = (1 - p) sT / (1 + sT)                    if interest accrues on the cash posted
    load = (1 - p) sT / (1 + sT + r_K T / 2)        under Kalshi's actual rule (interest on the mark); base case here
    load / p = share of the fair premium

The two lines differ by at most 1.9% of the load anywhere on the grid. A root search on the cash flows reproduces the closed form to 1.6e-15, and a daily simulation of Kalshi's accrual rule returns the hurdle to within 0.001 percentage points (output section A).

**2. For the project's hedges, rolled month by month, the load is small.** The nine PRF Companion hedges together have a limit of $134,251, a fair premium of $51,006 and an underwriter collateral of $83,245 ($1.63 per $1 of premium). Their legs pay often (contract-weighted probability 0.38, range 0.06 to 0.91), so there is little collateral per premium dollar to charge for.

| Companion book, load as % of fair premium | Hurdle 4.0% | 5.5% | 8.0% | 10.0% | 15.0% |
|---|---|---|---|---|---|
| Rolling, 31.6 days: with interest | 0.07% | 0.28% | 0.63% | 0.91% | 1.61% |
| Rolling, 31.6 days: no interest | 0.56% | 0.77% | 1.12% | 1.40% | 2.09% |
| As the November 2026 ladders were listed (37 to 61 days at these stations): with interest | 0.10% | 0.38% | 0.85% | 1.23% | 2.16% |
| Same: no interest | 0.76% | 1.04% | 1.51% | 1.89% | 2.82% |
| Whole year bought at PRF's December 1 sign-up (63 to 397 days): with interest | 0.44% | 1.74% | 3.85% | 5.47% | 9.32% |
| Same: no interest | 3.48% | 4.73% | 6.74% | 8.30% | 12.00% |

Source: output sections E3 and F3; `cost_of_capital_project.csv`, rows `item = companion:book`, `role = kalshi_underwriter`, columns `load_pct_of_fair_premium` and `load_pct_no_interest`. In dollars at an 8% hurdle: $322 a year rolling and $1,962 at sign-up, against $572 and $3,440 with no interest (`load_usd`, `load_usd_no_interest`).

**3. The lock-up, not the collateral rule, is what makes it large.** Buying the whole year at one sign-up date multiplies the capital-time 6.4 times for this book (collateral-weighted lock-up 201 days instead of 31.6). A book spread evenly over the 12 months would be locked 228 days on average, 7.2 times the rolling lock-up, and its December contracts 397 days. Kalshi lists only the current and the next month today (doc 05), so the sign-up case is hypothetical. It is what a PRF-style annual election would need, and what the project's own proposal to list ladders earlier (doc 17; "ladders listed 6-12 months ahead" in MILESTONE_2.md and DEMO.md) would cost the seller.

**4. Next to the costs the project already measured.** On the same companion book the half-spread is 5.9% of fair value, the Kalshi taker fee 3.9%, the buyer's prepayment 0.38% (0.05% net of the Kalshi rate), and the all-in cost 1.10 per $1 of expected payout (doc 09's PRF-replica hedges: 5.6%, 3.3%, 0.37%, 1.09). The underwriter's rolling load at insurer-to-trader hurdles (0.63% to 1.61%; 1.12% to 2.09% with no interest) is below the fee and well below the spread. In cents per contract it is 0.24 to 0.61 cents against the 2.25-cent half-spread the project uses. At annual sign-up it is 3.85% to 9.32% (6.74% to 12.00% with no interest), or 1.46 to 3.54 cents a contract: as large as the fee and spread together at the top end (output section F3).

**5. The diversification credit Kalshi does not give, measured on this book.** Using the 75 years of station payouts (1951 to 2025):

| Capital standard for the whole year | Capital | k = capital / limit | Kalshi collateral is this many times larger |
|---|---|---|---|
| 1-in-20 annual loss, empirical | $25,528 | 0.19 | 3.3 |
| 1-in-20, season-resampled | $30,397 | 0.23 | 2.7 |
| 1-in-200, month-resampled | $43,665 | 0.33 | 1.9 |
| 1-in-200, season-resampled | $48,365 | 0.36 | 1.7 |
| Worst of 75 years (1976) | $61,575 | 0.46 | 1.4 |
| Kalshi, whole year open at once | $83,245 | 0.62 | 1.0 |

Source: output section E2. The last column is $83,245 divided by the capital in that row. The 1-in-200 figure cannot be read off 75 years; see section 7.

**6. That credit is mostly a credit across months, and a monthly roll already captures it.** In capital times time (dollar-years, output section E3):

| When the cover is bought | Kalshi, full collateral | Conventional insurer, 1-in-20 | Conventional insurer, 1-in-200 |
|---|---|---|---|
| Rolling month by month | $7,204 | $5,402 (monthly policies) | $6,866 (monthly policies) |
| Whole year at sign-up, capital released as months settle | $45,896 | $25,550 | $34,145 |

Rolled monthly, full collateral ties up 1.05 to 1.33 times what a conventional insurer writing monthly policies would hold ($7,204 over $6,866 and over $5,402). At annual sign-up it ties up 1.34 to 1.80 times ($45,896 over $34,145 and over $25,550). Within a single month there is little to diversify: the book rests on 5 stations, winter dry spells are regional, and in 6 of the 7 months every contract in the book paid in at least one of the 75 years (output section E1, "Worst year paid" equals "Limit" in every month except February). Peak collateral outstanding is $27,336 (January) when rolling, $44,047 when two consecutive ladders are open at once, and $83,245 if the whole year is bought at sign-up.

**7. The two Dallas November term sheets** (output section D2; load as % of fair premium at hurdles 8% / 15%, with interest; then with none):

| Contract | Limit | Fair premium | Underwriter collateral | One roll, 31.6 days | 61 days (as listed) | 13 months |
|---|---|---|---|---|---|---|
| Doc 23 quadratic, $6,000 nominal | $3,727 | $1,205 | $2,522 | 0.81% / 2.06%; 1.44% / 2.68% | 1.56% / 3.94%; 2.76% / 5.12% | 9.55% / 22.80%; 16.69% / 29.25% |
| Doc 24 digital paying $6,000 at 1 inch or less (p = 0.257) | $6,000 | $1,543 | $4,457 | 1.12% / 2.84%; 1.99% / 3.70% | 2.15% / 5.44%; 3.81% / 7.07% | 13.19% / 31.47%; 23.04% / 40.38% |

In dollars the quadratic's load at an 8% hurdle is $9.77 for one roll and $115.16 at 13 months. Across the 57 farm-months where doc 24's utility optimum is a single-bin digital, the digital pays with a median probability of 0.29 (25th to 75th percentile 0.24 to 0.41), and its median load at an 8% hurdle is 0.93% for one roll and 11.0% at 13 months.

**8. If margin is approved** (hypothetical; rates not public), a margin of 10%, 25% or 50% of limit per contract, with no credit across events, would cut the book's rolling dollar-years from $7,204 to $1,161, $2,873 or $5,557, and its sign-up dollar-years from $45,896 to $7,253, $18,064 or $35,112 (output section E3).

**9. Whether the seller earns the interest matters far more than what it accrues on.** For the book at an 8% hurdle, rolling: 0.63% on the mark, 0.63% on cash posted, 1.12% with no interest. At sign-up: 3.85%, 3.90% and 6.74%. At a 4% hurdle the interest is nearly the whole story: 0.07% with it and 0.56% without when rolling. Kalshi's rate has ranged from 3.25% to 4.05%; with hurdles held fixed, the 8%-hurdle load is 0.67% at 3.25% and 0.56% at 4.05% when rolling, and 4.06% and 3.38% at sign-up (output section F3).

**10. The load is large for cover that rarely pays.** The generic grid at s = 4.5%: a contract with p = 0.05 needs 7.1% of its fair premium for one month (12.6% with no interest) and 86.8% for 13 months (151.5%); with p = 0.30 it needs 0.9% and 10.7%. The project's contracts sit at the frequent-payer end (output section B).

## 2. How to reproduce

```bash
.venv/Scripts/python.exe scripts/run_cost_of_capital.py        # Windows; .venv/bin/python elsewhere
```

About 30 seconds, no network. It prints every table in section 9 below and rewrites the four CSVs. Two runs give identical output (fixed seed 473). The run recorded here used the default flags.

Flags, all optional: `--kalshi-rate` (default `pricing.KALSHI_APY` = 0.035), `--tbill-rate` (`pricing.DEFAULT_TBILL_RATE` = 0.0405), `--spreads` or `--hurdles`, `--months`, `--probs`, `--capital-fractions`, `--lockup-days` (default: the observed median), `--interest-base market|cost|notional|none` (default `market`), `--kalshi-rate-range` (default 0.0325,0.0405), `--n-sim`, `--n-mc`, `--seed`, `--grid-only`, `--out-dir`.

To plug in other research findings: a different Kalshi rate goes in `--kalshi-rate`; a set of hurdle rates goes in `--hurdles`; an account that earns no interest is `--interest-base none` (already shown as the second figure in every Kalshi cell); a margin rate goes in `--capital-fractions`.

Tests: `.venv/Scripts/python.exe -m pytest -q` gives 377 passed and 2 failed. Both failures are in `tests/test_advisor.py` and come from `ModuleNotFoundError: No module named 'anthropic'`: the package is listed in `pyproject.toml` but is not installed in this `.venv`. They do not involve this work, which added one script and four CSVs and changed nothing under `src/`, `tests/` or `docs/`.

## 3. Who bears what: the starting frame, checked

**Role 1, the farmer who buys cover directly (long NO).** The frame is right: `pricing.capital_cost` charges the buyer for prepaying the premium. On the companion book that is 0.38% of fair value at the T-bill rate for 31 days, 0.05% net of the Kalshi rate (output section F3).

**Role 2, an insurer that sells the cover and buys the replicating contracts.** The frame says its locked capital is only (a) an unhedged residual and (b) a timing gap. Both are right, and both are costed in output section F2. Three things need adding.
- The price it pays for the hedge already contains role 3's load. Someone has to be long YES against every NO it buys, so a back-to-back hedge passes the collateral cost through; it does not avoid it.
- Unfilled legs put the insurer in role 3 itself. The saved 2026-11-02 book fills 13% of the Dallas quadratic near fair value (doc 23), so most of a full-size order would stay on its own balance sheet.
- The timing gap is the larger item. With PRF's billing date (2027-09-01, `prf_rules.yaml`), the companion book's premium is advanced for 141 premium-weighted days if bought month by month and 274 days if bought at sign-up. At an 8% hurdle that costs 3.08% and 6.01% of premium, against role 3's 0.63% and 3.85%. A receivable earns nothing, so the full hurdle applies, not the spread.

**Role 3, the underwriter on the other side (long YES).** The frame is right that it posts 1 - q per $1 of cover from trade to settlement and gets no credit across cities or months. The break-even algebra is right (section 4). The corrections are about size and timing, not the formula:
- No credit across months only costs anything when the months are open at the same time. A month-by-month roll reuses the same cash.
- No credit across cities costs little for this book, because the contracts of one month mostly pay together.
- The load is what a professional underwriter would need, not what the market charges today. Doc 09 found NO asks at listing 2.1 cents below climatology at Dallas and Denver, which suggests the people now long YES are not pricing capital.

**The conventional insurer at k x limit.** The frame's k sT / p is right. Full collateral is the k = 1 - q case, about (1 - p) / (1 + sT). The same rows now also stand for Kalshi if the margin filing is approved.

**"Issuer capital" in docs 23 and 24 is a different thing.** There it is `exotic.shortfall_capital`: the 95th percentile of the yearly shortfall (farm-grid payout minus the hedge refitted without that year) of one insured window, per $1 of the window's protection (median 0.30 for the linear shape, `m2_exotic_windows.csv` column `capital95_loyo` at step S4) or per $1 of premium (median 2.14, `m2_design_equal_premium.csv` column `capital95_per_premium_dollar`). It is capital against basis risk that a farm-settled insurer holds itself, measured window by window with no time or rate attached. This note keeps that definition for role 2(a) and uses "underwriter collateral" for role 3: limit minus premium, posted at the exchange by the counterparty. For the linear shape the two happen to be close, 2.14 and 2.37 per $1 of premium. A farm-settled insurer bears both; an exchange-settled product bears only the second.

## 4. Derivation and the independent checks

Per $1 of cover. p = probability the cover pays (the NO wins). q = NO price = premium. The underwriter buys YES at 1 - q, so it posts C = 1 - q. It gets $1 back with probability 1 - p. Kalshi credits r_K; the underwriter wants r_h on C; T is the holding period in years; s = r_h - r_K.

Interest on the cash posted:

    (1 - p) + r_K T C = C (1 + r_h T)
    C = (1 - p) / (1 + sT)
    q = (p + sT) / (1 + sT)
    q - p = (1 - p) sT / (1 + sT)

Interest on the mark, Kalshi's rule. The mark starts at the entry price 1 - q. If the load is earned steadily, its expected value rises to the fair value 1 - p, so the average expected mark is the midpoint:

    (1 - p) + r_K T [(1 - q) + (1 - p)] / 2 = (1 - q)(1 + r_h T)
    q - p = (1 - p) sT / (1 + sT + r_K T / 2)

If the mark instead stays at the entry price in expectation, the first set of lines applies. The truth lies between the two, and they differ by at most 1.9% of the load on the grid. No interest: put r_K = 0, so s = r_h.

A ladder of NO contracts. The load is linear in 1 - p, so for legs with n_j contracts and probabilities p_j the loads add to (limit - fair premium) times the same factor, where limit is the number of contracts. Every project hedge is such a ladder.

The conventional insurer. It holds capital k per $1 of limit, invests capital and premium at r_f, and wants r_h on the capital: (k + premium)(1 + r_f T) - p = k (1 + r_h T), so premium = (p + k (r_h - r_f) T) / (1 + r_f T). Against the discounted fair premium the load is k sT / p with s = r_h - r_f. An insurer whose capital earns the T-bill rate faces a spread 0.55 points lower than a Kalshi seller for the same hurdle (4.05% less 3.50%).

Checks, all in output section A:
1. **Cash flows, no algebra.** For every grid cell and every interest base, `underwriter_return` computes the expected return on posted cash from the cash flows, and a root search finds the price at which it equals the hurdle. Largest difference from the closed form: 1.6e-15 per $1.
2. **Simulation of the accrual rule.** `simulate_marked_underwriter` keeps a daily ledger for 200,000 paths. The YES's fair value follows a martingale that ends at the outcome; the traded mark is that value less the unearned load; interest accrues each day on the mark. At the closed-form price the simulated return, with the payoff frequency fixed at 1 - p, is 8.001% and 8.000% for an 8% hurdle (30 and 395 days), 14.999% and 15.000% for a 15% hurdle, and 10.000% for a 10% hurdle, each within 2 standard errors. The raw returns agree within their much wider sampling error.
3. **The base shrinks when the seller is losing, and it does not matter in expectation.** In the same simulation the average mark is 0.61 to 0.68 on paths where the cover pays and 0.91 to 0.95 where it does not (p of 0.05 and 0.10). The seller earns less interest in exactly the states where it loses, but a seller priced on expected return is indifferent.
4. **Ladder identity and the early-close variant** are asserted in code.

## 5. Where the formula breaks or needs care

- **Multi-strike ladders.** No change: loads add, and a seller of drought cover alone gets no netting, because all its YES legs lose together in a dry month.
- **Netting between YES and NO legs on one ladder.** It helps only a seller of both tails: long YES at low strikes and long NO at high strikes cannot both lose. If collateral return hands back the payoff guaranteed in every outcome, the seller of doc 23's drought-plus-excess-rain shape posts 0.38 to 0.45 of the gross collateral at the five stations where both tails are present (output section F0). The buyer of that shape gets nothing back. A dealer long YES and long NO on the same strike holds $1 for certain.
- **Early resolution.** Dallas, Denver and Chicago ladders carry the old rule that a market closes when its strike is passed; the series created 2026-10-25 do not (doc 05). In the saved market list 54 of 347 YES outcomes settled before month end (33 of 326 leaving out October 2026, which was still running). For the Dallas companion legs bought at the start of the month, early settlement cuts the load to 0.45, 0.49 and 0.52 of the month-end figure at hurdles of 8%, 10% and 15%, and to 0.56 with no interest; at a 4% hurdle the load turns slightly negative (output section F1). The effect disappears for a year-ahead sign-up.
- **Premium received up front.** On Kalshi it always is: the premium is the part of the $1 the seller does not post. The break appears off the exchange, when an insurer is paid later than it trades (role 2(b)).
- **Quoting convention.** The formula reads rates as simple annual rates. Read as effective annual yields, the load is 7.6% lower at 1 month and a 15% hurdle, and 0.7% higher at 13 months.
- **The seller's own fee.** Climate series charge takers only. A seller that takes liquidity would pay 3.9% of fair value in fees on this book, more than its capital load at any rolling lock-up. The numbers here assume it rests orders.
- **What is not in the load.** It prices only the time value of locked cash. It includes no separate charge for bearing drought risk, and no credit for what full collateral buys the farmer: no counterparty credit risk.

## 6. Assumptions

1. Fair value is the 1991-2025 station climatology (`hedge_builder.FAIR_WINDOW`), as in docs 09 and 21. Payout history is 1951-2025. The book's mean payout over 1951-2025 is $53,357 against a fair premium of $51,006.
2. The companion hedges are the recommended packages of doc 21: the months and station saved in `m2_companion_farms.csv`, cover of one sixth of the PRF protection per month, estimated prices (fair value plus 2.25 cents). The legs were not saved, so the script rebuilds them with the same package calls and stops unless each rebuilt cost equals the saved `package_cost_usd`. Denver and Albuquerque have no recommended month and are not in the book.
3. The underwriter trades at listing, holds to settlement, and rests its orders (no fee).
4. Lock-up when rolling is 31.6 days: the median listing-to-settlement time of the 889 finalized single-month markets that ran to month end (25th to 75th percentile 30.0 to 35.0; `kalshi_rain_markets.parquet`, `open_time` to `settlement_ts`). `pricing.DEFAULT_LOCKUP_DAYS` is 31. "As listed" uses each station's November 2026 ladder: 61 days at Dallas and 37 at San Antonio, Oklahoma City, Springfield and Tampa (35 to 61 across all series).
5. Sign-up is 2026-12-01 for crop year 2027 and billing is 2027-09-01 (`prf_rules.yaml`, `dates_2027_crop_year`). Each month settles 0.51 days after its last trading time, the observed median.
6. Interest: the Kalshi rate is constant over the holding period, simple, and accrues on the mark with a steady expected drift to fair value. The $250 minimum balance and the monthly payment lag are ignored.
7. The hurdle is an expected return on posted cash.
8. Conventional capital is a loss quantile minus the mean loss, on calendar-year totals. Resampled years draw whole blocks of months (January to March, July, October to December) from one random year for all stations at once.
9. Margin, if approved, is k times limit per contract, capped at full collateral, with no credit across events. The actual methodology is redacted in the filing.
10. Collateral return (DIRECNET) is read as handing back the payoff guaranteed in every outcome of one event.
11. Early close: the YES settles one day after the station's running total passes the strike (Dallas, October 2026: 1.3 days after listing), valued at zero net present value at the hurdle, with interest on the cash posted.

## 7. What could not be computed, and why

- **A reliable 1-in-200 annual loss.** There are 75 years. The empirical 1-in-20 loss ($78,885) sits between the 4th and 5th largest values, with a 90% resampling interval of $72,673 to $83,628. For 1-in-200 the answer depends on the resampling assumption: $97,079 with months independent, $101,738 with seasons independent, and the worst observed year (1976, $114,931) exceeds both. A year that bad appears in 0.006% of month-resampled years and 0.08% of season-resampled years, which makes seeing one in 75 years a 0.4% and a 5.6% chance. The month-independent tail is therefore too thin, and the season-independent one probably is as well. Use $48,365 to $61,575 of capital (k of 0.36 to 0.46), and treat the lower end as optimistic.
- **Prices the hedges would actually trade at.** Only November 2026 had a book in the saved data and doc 21 priced every month by model. Collateral is therefore at fair value; at the model price it would be $80,225 instead of $83,245 (`cost_of_capital_companion_legs.csv`, column `underwriter_collateral_model_price_usd`).
- **Who ends up paying the load.** The model gives the seller's break-even price. It does not say how much of it a thin market would pass to the farmer.
- **The margin rate.** Not public; k is a placeholder.
- **Whether an institutional seller earns Kalshi's interest.** Not confirmed; both cases are shown.
- **How the mark really drifts on a thin rain market.** Last trades can be stale. The cost and mark formulas bracket it and differ by under 2%.
- **A farmer's own cost of money for role 1.** Only the T-bill rate in `pricing.py` is used.
- **Role 2(a) holding periods.** The cost of basis-risk capital is given per month the position is open, because how long a farm-settled product stays open (interval, index publication, payment) was not modelled.
- **Early close beyond Dallas.** It is the only companion station on an old-rule ladder.

## 8. Where each headline number comes from

| Number | Where |
|---|---|
| Companion limit $134,251, fair premium $51,006, collateral $83,245, probabilities | `cost_of_capital_companion_legs.csv`: sums of `limit_usd`, `fair_premium_usd`, `underwriter_collateral_fair_usd`; `fair_no_prob`. Output D1 |
| Rebuilt hedges equal the saved ones (total $56,233) | `m2_companion_farms.csv`, `package_cost_usd`; asserted in `rebuild_companion` |
| Book loads by lock-up, with and without interest | `cost_of_capital_project.csv`, `item = companion:book`; output E3, F3 |
| Per-farm loads | same file, `item = companion:<farm>`; output D1 |
| Dallas quadratic legs and fair premium | `m2_exotic_execution_legs.csv`, station DFW, shape convex2, `contracts_wanted` x `fair_price`; output D2 |
| Dallas digital | `m2_design_execution.csv`, station DFW, shape optimal, `contracts`, `fair_premium_usd`, `utility_best_max_payout_usd`; output D2 |
| Digital payout probabilities across farm-months | `m2_design_optimal.csv`, risk aversion 2, load 0.2, wealth 2, target linear: `fair_premium_per_dollar` / `max_payout_per_dollar`; output D2 |
| Lock-up days, early settlements | `kalshi_rain_markets.parquet`: `open_time`, `settlement_ts`, `period_end`, `expected_expiration_time`, `result`; output C |
| Annual and monthly book payouts 1951-2025 | `cost_of_capital_book_years.csv`; output E1, E2 |
| Conventional capital, dollar-years, margin rows | output E2, E3; `cost_of_capital_project.csv`, roles `conventional_*` and `kalshi_margin_*` |
| Sign-up and billing dates | `prf_rules.yaml`, `dates_2027_crop_year` |
| Early-close crossing days | `station_daily_precip_study.parquet`; output F1 |
| Netting | `m2_exotic_execution_legs.csv`, shape both_tails; output F0 |
| Issuer capital and hedge contracts per $1 of premium | `m2_design_equal_premium.csv`, medians of `capital95_per_premium_dollar`, `contracts_per_premium_dollar`; output F2 |
| Spread, fee, prepayment, all-in 1.09 (doc 09) | `payout_comparison_summary.csv`: `kalshi_cost_a1_fair_taker_spread4.5c_usd`, `kalshi_fair_value_1991_2025_usd`, `kalshi_fee_central_usd`, `kalshi_capital_central_usd`, `sens_central_with_kalshi_apy_usd`; output F3 |
| Generic grid | `cost_of_capital_grid.csv`; output B |
| Kalshi rate, accrual base, margin status | `kalshi_collateral_interest_rules.md` in this folder (not produced by this script) |

## 9. Script output, verbatim (default flags, 2026-11-28)

Everything below this line is printed by `scripts/run_cost_of_capital.py`. Headings are one level deeper than in the terminal. In cells with two figures separated by a semicolon, the first is with Kalshi's interest and the second with none, unless the table says otherwise.

### Cost of capital of fully collateralized Kalshi rain cover (scripts/run_cost_of_capital.py)

Kalshi rate 3.50%, T-bill 4.05%, interest credited on: cash plus positions marked at last trade (Kalshi's rule; base case). Spreads s (hurdle minus Kalshi rate): 0.5% (hurdle 4.0%), 2.0% (hurdle 5.5%), 4.5% (hurdle 8.0%), 6.5% (hurdle 10.0%), 11.5% (hurdle 15.0%).

#### A. Is the formula right?

1. **Cash flows, no algebra.** For every cell of the grid and each interest base, the NO price at which the expected return on the posted cash equals the hurdle was found by root search on the cash flows (`underwriter_return`). Largest difference from the closed form: 1.6e-15 per $1 of cover.

2. **Simulation of Kalshi's accrual rule.** A daily ledger: the position is marked each day at a simulated traded price, interest accrues on that mark, and $1 comes back unless the cover pays (200,000 paths each; `simulate_marked_underwriter`). Return on the cash posted at the base-case closed-form price. 'Payoff fixed' replaces the simulated payoff frequency by 1 - p, which removes the sampling noise of the outcome and leaves only the interest to be checked:

| p | Days | Hurdle | Closed-form NO price | Simulated return, raw (s.e.) | Simulated return, payoff fixed (s.e.) | Hurdle inside 2 s.e. | Average mark: cover pays / does not |
|---|---|---|---|---|---|---|---|
| 0.10 | 30 | 8.0% | 0.10331 | 9.23% (0.91%) | 8.001% (0.001%) | yes | 0.64 / 0.93 |
| 0.10 | 395 | 8.0% | 0.14105 | 8.00% (0.07%) | 8.000% (0.001%) | yes | 0.61 / 0.91 |
| 0.30 | 30 | 15.0% | 0.30655 | 13.48% (1.80%) | 14.999% (0.002%) | yes | 0.46 / 0.80 |
| 0.30 | 395 | 15.0% | 0.37619 | 14.97% (0.15%) | 15.000% (0.003%) | yes | 0.43 / 0.76 |
| 0.05 | 182 | 10.0% | 0.07957 | 10.01% (0.11%) | 10.000% (0.001%) | yes | 0.68 / 0.95 |

The interest base shrinks when the cover is heading to pay (last column), but the expected return still meets the hurdle: only the expected mark matters to a seller priced on expected return.

3. **Mark or cost.** If the mark stays at the entry price in expectation, interest on the mark is interest on the cash posted, load = (1 - p) sT / (1 + sT). If it drifts up to fair value as the load is earned (the base case), the divisor gains r_K T / 2. The two differ by at most 1.9% of the load anywhere on the grid, so which reading holds does not matter. A stale last trade on a thin rain market can move the base either way.

4. **Compounding.** The closed form reads both rates as simple annual rates. Reading them as effective annual yields, sT becomes (1 + r_h)^T - (1 + r_K)^T and the load changes by -7.6% (holding 1 mo, hurdle 15.0%) to +0.7% (holding 13 mo, hurdle 15.0%) of itself: a quoting convention, not a modelling error, but it matters most at short lock-ups and high hurdles.

**What the interest is paid on.** Load as a share of the fair premium, p = 0.10, hurdle 8.0%:

| Interest credited on | 1 mo | 2 mo | 3 mo | 6 mo | 12 mo | 13 mo |
|---|---|---|---|---|---|---|
| cash plus positions marked at last trade (Kalshi's rule; base case) | 3.36% | 6.68% | 9.97% | 19.64% | 38.12% | 41.09% |
| cash posted at the trade | 3.36% | 6.70% | 10.01% | 19.80% | 38.76% | 41.84% |
| the full $1 behind the contract (upper bound) | 3.06% | 6.09% | 9.07% | 17.79% | 34.26% | 36.89% |
| nothing (account not confirmed to earn it) | 5.96% | 11.84% | 17.65% | 34.62% | 66.67% | 71.78% |

**Ladders.** Leg-by-leg loads sum to (limit - fair premium) x sT / (1 + sT + r_K T / 2): 9.5883 against 9.5883 dollars for a three-strike NO ladder (checked in code).

**Early close.** The early-settlement variant used in F1 (interest on the cash posted) gives the same collateral as the cost formula when nothing settles early (0.747144 against 0.747144 per $1; checked in code).

#### B. Generic grid

Spread s = hurdle minus the rate credited on collateral. With Kalshi's rate at 3.50% the spreads below are hurdles of 4.0%, 5.5%, 8.0%, 10.0%, 15.0% (the 3-month T-bill is 4.05%, a spread of 0.55%). Each cell: load as a percent of the fair premium (cents per $1 of cover) with Kalshi's interest; then the percent if the account earns no interest.

**Role 3, Kalshi underwriter (long YES, full collateral), s = 0.5% (hurdle 4.0%)**

| p | 1 mo | 2 mo | 3 mo | 6 mo | 12 mo | 13 mo |
|---|---|---|---|---|---|---|
| 0.02 | 2.0% (0.04c); 16.3% | 4.1% (0.08c); 32.5% | 6.1% (0.12c); 48.5% | 12.1% (0.24c); 96.1% | 24.0% (0.48c); 188.5% | 25.9% (0.52c); 203.5% |
| 0.05 | 0.8% (0.04c); 6.3% | 1.6% (0.08c); 12.6% | 2.4% (0.12c); 18.8% | 4.7% (0.23c); 37.3% | 9.3% (0.46c); 73.1% | 10.0% (0.50c); 78.9% |
| 0.10 | 0.4% (0.04c); 3.0% | 0.7% (0.07c); 6.0% | 1.1% (0.11c); 8.9% | 2.2% (0.22c); 17.6% | 4.4% (0.44c); 34.6% | 4.8% (0.48c); 37.4% |
| 0.20 | 0.2% (0.03c); 1.3% | 0.3% (0.07c); 2.6% | 0.5% (0.10c); 4.0% | 1.0% (0.20c); 7.8% | 2.0% (0.39c); 15.4% | 2.1% (0.42c); 16.6% |
| 0.30 | 0.1% (0.03c); 0.8% | 0.2% (0.06c); 1.5% | 0.3% (0.09c); 2.3% | 0.6% (0.17c); 4.6% | 1.1% (0.34c); 9.0% | 1.2% (0.37c); 9.7% |
| 0.50 | 0.0% (0.02c); 0.3% | 0.1% (0.04c); 0.7% | 0.1% (0.06c); 1.0% | 0.2% (0.12c); 2.0% | 0.5% (0.24c); 3.8% | 0.5% (0.26c); 4.2% |
| 0.70 | 0.0% (0.01c); 0.1% | 0.0% (0.02c); 0.3% | 0.1% (0.04c); 0.4% | 0.1% (0.07c); 0.8% | 0.2% (0.15c); 1.6% | 0.2% (0.16c); 1.8% |

**Role 3, Kalshi underwriter (long YES, full collateral), s = 2.0% (hurdle 5.5%)**

| p | 1 mo | 2 mo | 3 mo | 6 mo | 12 mo | 13 mo |
|---|---|---|---|---|---|---|
| 0.02 | 8.1% (0.16c); 22.4% | 16.2% (0.32c); 44.5% | 24.3% (0.49c); 66.5% | 48.1% (0.96c); 131.1% | 94.5% (1.89c); 255.5% | 102.0% (2.04c); 275.5% |
| 0.05 | 3.2% (0.16c); 8.7% | 6.3% (0.31c); 17.3% | 9.4% (0.47c); 25.8% | 18.7% (0.93c); 50.9% | 36.6% (1.83c); 99.1% | 39.6% (1.98c); 106.8% |
| 0.10 | 1.5% (0.15c); 4.1% | 3.0% (0.30c); 8.2% | 4.5% (0.45c); 12.2% | 8.8% (0.88c); 24.1% | 17.3% (1.73c); 46.9% | 18.7% (1.87c); 50.6% |
| 0.20 | 0.7% (0.13c); 1.8% | 1.3% (0.27c); 3.6% | 2.0% (0.40c); 5.4% | 3.9% (0.79c); 10.7% | 7.7% (1.54c); 20.9% | 8.3% (1.67c); 22.5% |
| 0.30 | 0.4% (0.12c); 1.1% | 0.8% (0.23c); 2.1% | 1.2% (0.35c); 3.2% | 2.3% (0.69c); 6.2% | 4.5% (1.35c); 12.2% | 4.9% (1.46c); 13.1% |
| 0.50 | 0.2% (0.08c); 0.5% | 0.3% (0.17c); 0.9% | 0.5% (0.25c); 1.4% | 1.0% (0.49c); 2.7% | 1.9% (0.96c); 5.2% | 2.1% (1.04c); 5.6% |
| 0.70 | 0.1% (0.05c); 0.2% | 0.1% (0.10c); 0.4% | 0.2% (0.15c); 0.6% | 0.4% (0.29c); 1.1% | 0.8% (0.58c); 2.2% | 0.9% (0.62c); 2.4% |

**Role 3, Kalshi underwriter (long YES, full collateral), s = 4.5% (hurdle 8.0%)**

| p | 1 mo | 2 mo | 3 mo | 6 mo | 12 mo | 13 mo |
|---|---|---|---|---|---|---|
| 0.02 | 18.3% (0.37c); 32.5% | 36.4% (0.73c); 64.5% | 54.3% (1.09c); 96.1% | 106.9% (2.14c); 188.5% | 207.5% (4.15c); 363.0% | 223.7% (4.47c); 390.8% |
| 0.05 | 7.1% (0.35c); 12.6% | 14.1% (0.71c); 25.0% | 21.0% (1.05c); 37.3% | 41.5% (2.07c); 73.1% | 80.5% (4.02c); 140.7% | 86.8% (4.34c); 151.5% |
| 0.10 | 3.4% (0.34c); 6.0% | 6.7% (0.67c); 11.8% | 10.0% (1.00c); 17.6% | 19.6% (1.96c); 34.6% | 38.1% (3.81c); 66.7% | 41.1% (4.11c); 71.8% |
| 0.20 | 1.5% (0.30c); 2.6% | 3.0% (0.59c); 5.3% | 4.4% (0.89c); 7.8% | 8.7% (1.75c); 15.4% | 16.9% (3.39c); 29.6% | 18.3% (3.65c); 31.9% |
| 0.30 | 0.9% (0.26c); 1.5% | 1.7% (0.52c); 3.1% | 2.6% (0.78c); 4.6% | 5.1% (1.53c); 9.0% | 9.9% (2.96c); 17.3% | 10.7% (3.20c); 18.6% |
| 0.50 | 0.4% (0.19c); 0.7% | 0.7% (0.37c); 1.3% | 1.1% (0.55c); 2.0% | 2.2% (1.09c); 3.8% | 4.2% (2.12c); 7.4% | 4.6% (2.28c); 8.0% |
| 0.70 | 0.2% (0.11c); 0.3% | 0.3% (0.22c); 0.6% | 0.5% (0.33c); 0.8% | 0.9% (0.65c); 1.6% | 1.8% (1.27c); 3.2% | 2.0% (1.37c); 3.4% |

**Role 3, Kalshi underwriter (long YES, full collateral), s = 6.5% (hurdle 10.0%)**

| p | 1 mo | 2 mo | 3 mo | 6 mo | 12 mo | 13 mo |
|---|---|---|---|---|---|---|
| 0.02 | 26.4% (0.53c); 40.5% | 52.4% (1.05c); 80.3% | 78.0% (1.56c); 119.5% | 152.9% (3.06c); 233.3% | 294.2% (5.88c); 445.5% | 316.7% (6.33c); 478.9% |
| 0.05 | 10.2% (0.51c); 15.7% | 20.3% (1.02c); 31.1% | 30.3% (1.51c); 46.3% | 59.3% (2.97c); 90.5% | 114.1% (5.70c); 172.7% | 122.8% (6.14c); 185.7% |
| 0.10 | 4.8% (0.48c); 7.4% | 9.6% (0.96c); 14.8% | 14.3% (1.43c); 22.0% | 28.1% (2.81c); 42.9% | 54.0% (5.40c); 81.8% | 58.2% (5.82c); 88.0% |
| 0.20 | 2.2% (0.43c); 3.3% | 4.3% (0.85c); 6.6% | 6.4% (1.27c); 9.8% | 12.5% (2.50c); 19.0% | 24.0% (4.80c); 36.4% | 25.9% (5.17c); 39.1% |
| 0.30 | 1.3% (0.38c); 1.9% | 2.5% (0.75c); 3.8% | 3.7% (1.11c); 5.7% | 7.3% (2.18c); 11.1% | 14.0% (4.20c); 21.2% | 15.1% (4.52c); 22.8% |
| 0.50 | 0.5% (0.27c); 0.8% | 1.1% (0.53c); 1.6% | 1.6% (0.80c); 2.4% | 3.1% (1.56c); 4.8% | 6.0% (3.00c); 9.1% | 6.5% (3.23c); 9.8% |
| 0.70 | 0.2% (0.16c); 0.4% | 0.5% (0.32c); 0.7% | 0.7% (0.48c); 1.0% | 1.3% (0.94c); 2.0% | 2.6% (1.80c); 3.9% | 2.8% (1.94c); 4.2% |

**Role 3, Kalshi underwriter (long YES, full collateral), s = 11.5% (hurdle 15.0%)**

| p | 1 mo | 2 mo | 3 mo | 6 mo | 12 mo | 13 mo |
|---|---|---|---|---|---|---|
| 0.02 | 46.4% (0.93c); 60.5% | 91.9% (1.84c); 119.5% | 136.4% (2.73c); 177.1% | 264.2% (5.28c); 341.9% | 497.6% (9.95c); 639.1% | 533.8% (10.68c); 684.9% |
| 0.05 | 18.0% (0.90c); 23.5% | 35.6% (1.78c); 46.3% | 52.9% (2.64c); 68.7% | 102.5% (5.12c); 132.6% | 192.9% (9.65c); 247.8% | 207.0% (10.35c); 265.6% |
| 0.10 | 8.5% (0.85c); 11.1% | 16.9% (1.69c); 22.0% | 25.0% (2.50c); 32.5% | 48.5% (4.85c); 62.8% | 91.4% (9.14c); 117.4% | 98.1% (9.81c); 125.8% |
| 0.20 | 3.8% (0.76c); 4.9% | 7.5% (1.50c); 9.8% | 11.1% (2.23c); 14.5% | 21.6% (4.31c); 27.9% | 40.6% (8.12c); 52.2% | 43.6% (8.72c); 55.9% |
| 0.30 | 2.2% (0.66c); 2.9% | 4.4% (1.31c); 5.7% | 6.5% (1.95c); 8.4% | 12.6% (3.77c); 16.3% | 23.7% (7.11c); 30.4% | 25.4% (7.63c); 32.6% |
| 0.50 | 0.9% (0.47c); 1.2% | 1.9% (0.94c); 2.4% | 2.8% (1.39c); 3.6% | 5.4% (2.70c); 7.0% | 10.2% (5.08c); 13.0% | 10.9% (5.45c); 14.0% |
| 0.70 | 0.4% (0.28c); 0.5% | 0.8% (0.56c); 1.0% | 1.2% (0.83c); 1.5% | 2.3% (1.62c); 3.0% | 4.4% (3.05c); 5.6% | 4.7% (3.27c); 6.0% |

**Fractional capital k x limit: cents per $1 of cover (the same at every p).** A conventional insurer, or a Kalshi member if the margin framework filed 2026-09-22 is approved (not confirmed). Each cell: capital that earns the credited rate; capital that earns nothing.

| k | s | 1 mo | 2 mo | 3 mo | 6 mo | 12 mo | 13 mo |
|---|---|---|---|---|---|---|---|
| 0.10 | 0.5% | 0.00c; 0.03c | 0.01c; 0.07c | 0.01c; 0.10c | 0.03c; 0.20c | 0.05c; 0.40c | 0.05c; 0.43c |
| 0.10 | 2.0% | 0.02c; 0.05c | 0.03c; 0.09c | 0.05c; 0.14c | 0.10c; 0.28c | 0.20c; 0.55c | 0.22c; 0.60c |
| 0.10 | 4.5% | 0.04c; 0.07c | 0.07c; 0.13c | 0.11c; 0.20c | 0.22c; 0.40c | 0.45c; 0.80c | 0.49c; 0.87c |
| 0.10 | 6.5% | 0.05c; 0.08c | 0.11c; 0.17c | 0.16c; 0.25c | 0.33c; 0.50c | 0.65c; 1.00c | 0.70c; 1.08c |
| 0.10 | 11.5% | 0.10c; 0.13c | 0.19c; 0.25c | 0.29c; 0.38c | 0.58c; 0.75c | 1.15c; 1.50c | 1.25c; 1.62c |
| 0.25 | 0.5% | 0.01c; 0.08c | 0.02c; 0.17c | 0.03c; 0.25c | 0.06c; 0.50c | 0.12c; 1.00c | 0.14c; 1.08c |
| 0.25 | 2.0% | 0.04c; 0.11c | 0.08c; 0.23c | 0.12c; 0.34c | 0.25c; 0.69c | 0.50c; 1.38c | 0.54c; 1.49c |
| 0.25 | 4.5% | 0.09c; 0.17c | 0.19c; 0.33c | 0.28c; 0.50c | 0.56c; 1.00c | 1.12c; 2.00c | 1.22c; 2.17c |
| 0.25 | 6.5% | 0.14c; 0.21c | 0.27c; 0.42c | 0.41c; 0.62c | 0.81c; 1.25c | 1.62c; 2.50c | 1.76c; 2.71c |
| 0.25 | 11.5% | 0.24c; 0.31c | 0.48c; 0.62c | 0.72c; 0.94c | 1.44c; 1.88c | 2.88c; 3.75c | 3.11c; 4.06c |
| 0.50 | 0.5% | 0.02c; 0.17c | 0.04c; 0.33c | 0.06c; 0.50c | 0.12c; 1.00c | 0.25c; 2.00c | 0.27c; 2.17c |
| 0.50 | 2.0% | 0.08c; 0.23c | 0.17c; 0.46c | 0.25c; 0.69c | 0.50c; 1.38c | 1.00c; 2.75c | 1.08c; 2.98c |
| 0.50 | 4.5% | 0.19c; 0.33c | 0.38c; 0.67c | 0.56c; 1.00c | 1.12c; 2.00c | 2.25c; 4.00c | 2.44c; 4.33c |
| 0.50 | 6.5% | 0.27c; 0.42c | 0.54c; 0.83c | 0.81c; 1.25c | 1.62c; 2.50c | 3.25c; 5.00c | 3.52c; 5.42c |
| 0.50 | 11.5% | 0.48c; 0.62c | 0.96c; 1.25c | 1.44c; 1.88c | 2.88c; 3.75c | 5.75c; 7.50c | 6.23c; 8.12c |

**Fractional capital against full collateral: percent of the fair premium at s = 4.5%, for k = 0.10 / 0.25 / 0.50, then the Kalshi underwriter**

| p | 1 mo: each k; full collateral | 2 mo: each k; full collateral | 3 mo: each k; full collateral | 6 mo: each k; full collateral | 12 mo: each k; full collateral | 13 mo: each k; full collateral |
|---|---|---|---|---|---|---|
| 0.02 | 1.9 / 4.7 / 9.4; 18.3 | 3.8 / 9.4 / 18.8; 36.4 | 5.6 / 14.1 / 28.1; 54.3 | 11.2 / 28.1 / 56.2; 106.9 | 22.5 / 56.2 / 112.5; 207.5 | 24.4 / 60.9 / 121.9; 223.7 |
| 0.05 | 0.7 / 1.9 / 3.8; 7.1 | 1.5 / 3.8 / 7.5; 14.1 | 2.2 / 5.6 / 11.2; 21.0 | 4.5 / 11.2 / 22.5; 41.5 | 9.0 / 22.5 / 45.0; 80.5 | 9.7 / 24.4 / 48.7; 86.8 |
| 0.10 | 0.4 / 0.9 / 1.9; 3.4 | 0.7 / 1.9 / 3.8; 6.7 | 1.1 / 2.8 / 5.6; 10.0 | 2.2 / 5.6 / 11.2; 19.6 | 4.5 / 11.2 / 22.5; 38.1 | 4.9 / 12.2 / 24.4; 41.1 |
| 0.20 | 0.2 / 0.5 / 0.9; 1.5 | 0.4 / 0.9 / 1.9; 3.0 | 0.6 / 1.4 / 2.8; 4.4 | 1.1 / 2.8 / 5.6; 8.7 | 2.2 / 5.6 / 11.2; 16.9 | 2.4 / 6.1 / 12.2; 18.3 |
| 0.30 | 0.1 / 0.3 / 0.6; 0.9 | 0.2 / 0.6 / 1.2; 1.7 | 0.4 / 0.9 / 1.9; 2.6 | 0.8 / 1.9 / 3.8; 5.1 | 1.5 / 3.8 / 7.5; 9.9 | 1.6 / 4.1 / 8.1; 10.7 |
| 0.50 | 0.1 / 0.2 / 0.4; 0.4 | 0.1 / 0.4 / 0.8; 0.7 | 0.2 / 0.6 / 1.1; 1.1 | 0.4 / 1.1 / 2.2; 2.2 | 0.9 / 2.2 / 4.5; 4.2 | 1.0 / 2.4 / 4.9; 4.6 |
| 0.70 | 0.1 / 0.1 / 0.3; 0.2 | 0.1 / 0.3 / 0.5; 0.3 | 0.2 / 0.4 / 0.8; 0.5 | 0.3 / 0.8 / 1.6; 0.9 | 0.6 / 1.6 / 3.2; 1.8 | 0.7 / 1.7 / 3.5; 2.0 |

Full collateral is the k = 1 - q row of the fractional table: about (1 - p) / (1 + sT). Read as margin, k would be capped there, so the k figures above the full-collateral one (p of 0.50 and 0.70) apply to an insurer only. The whole grid, every k at every spread with and without interest, is in `cost_of_capital_grid.csv`.

#### C. How long the money is locked (saved market list, `kalshi_rain_markets.parquet`)

| Quantity | Value |
|---|---|
| Finalized single-month markets | 943 (889 ran to month end, 54 closed early) |
| Listing to settlement, markets that ran to month end: median (25th-75th pct) | 31.6 days (30.0-35.0) |
| Same, all finalized markets | 31.1 days |
| Listing lead before the month starts (median) | 0.0 days |
| Settlement after the last trading time (median) | 0.51 days |
| Listing to settlement by study series: DFW / DEN / ORD (median) | 31.1 / 31.1 / 30.9 days (78 / 77 / 82 markets) |
| YES outcomes settled before month end, after the strike was passed | 54 of 347 (15.6%), median 15.0 days from listing; leaving out 2026-10, still in progress at the pull, 33 of 326 (10.1%) |
| Ladders open in the saved pull (2026-11): listing to expected expiration | 35 to 61 days by series |
| `pricing.DEFAULT_LOCKUP_DAYS` | 31 days |
| Lock-up used below for a contract bought at listing and rolled monthly | 31.6 days |

#### D1. The PRF Companion hedges (doc 21), rebuilt leg by leg

All legs are long NO at estimated prices (fair value from 1991-2025 station climatology plus 2.25 cents, as in doc 21's study, which priced every month by model, not from the saved November book). Limit = contracts = the most the hedge can pay. Payout probability = contract-weighted share of 1991-2025 months in which a leg pays (`fair_no_prob`). Underwriter collateral = limit minus fair premium. Load = extra premium the long-YES side needs at 31.6 days, as a percent of the fair premium: with Kalshi's interest; with none. HE = hedge effectiveness against the farm-grid cover, leave one year out and on the 2001-2025 holdout (doc 21; a rain-index fit, not farm income).

| Farm | Station | Months | Legs | Limit | Fair premium | Payout prob. (range over legs) | Mean price paid | Underwriter collateral | Collateral per $1 premium | HE LOYO / holdout | Load, s = 0.5% | Load, s = 2.0% | Load, s = 4.5% | Load, s = 6.5% | Load, s = 11.5% | Load $, s = 4.5% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DFW_hay | DFW | Jan, Mar, Oct, Nov, Dec | 14 | $19,743 | $5,998 | 0.30 (0.06-0.71) | 0.326 | $13,746 | 2.29 | 0.68 / 0.70 | 0.10%; 0.79% | 0.40%; 1.09% | 0.89%; 1.58% | 1.28%; 1.97% | 2.25%; 2.94% | $53 |
| DFW_graze | DFW | Jan, Nov, Dec | 8 | $8,901 | $2,784 | 0.31 (0.23-0.63) | 0.335 | $6,117 | 2.20 | 0.76 / 0.45 | 0.09%; 0.76% | 0.38%; 1.04% | 0.85%; 1.51% | 1.23%; 1.88% | 2.16%; 2.82% | $24 |
| SAT_graze | SAT | Jan, Feb, Jul, Nov, Dec | 9 | $14,343 | $7,595 | 0.53 (0.37-0.86) | 0.552 | $6,748 | 0.89 | 0.59 / 0.63 | 0.04%; 0.31% | 0.15%; 0.42% | 0.34%; 0.61% | 0.50%; 0.76% | 0.87%; 1.14% | $26 |
| OKC_hay | OKC | Jan, Feb, Mar, Oct, Nov, Dec | 13 | $25,291 | $10,629 | 0.42 (0.14-0.80) | 0.443 | $14,662 | 1.38 | 0.65 / 0.59 | 0.06%; 0.48% | 0.24%; 0.65% | 0.53%; 0.95% | 0.77%; 1.18% | 1.36%; 1.77% | $57 |
| OKC_graze | OKC | Jan, Feb, Nov, Dec | 7 | $13,839 | $6,047 | 0.44 (0.37-0.77) | 0.459 | $7,792 | 1.29 | 0.66 / 0.64 | 0.06%; 0.44% | 0.22%; 0.61% | 0.50%; 0.89% | 0.72%; 1.11% | 1.27%; 1.65% | $30 |
| SGF_hay | SGF | Jan, Feb, Nov, Dec | 10 | $15,436 | $4,495 | 0.29 (0.09-0.74) | 0.314 | $10,941 | 2.43 | 0.79 / 0.74 | 0.11%; 0.84% | 0.42%; 1.15% | 0.94%; 1.67% | 1.36%; 2.09% | 2.39%; 3.12% | $42 |
| SGF_graze | SGF | Jan, Feb, Dec | 6 | $7,840 | $2,256 | 0.29 (0.14-0.54) | 0.310 | $5,584 | 2.48 | 0.75 / 0.80 | 0.11%; 0.85% | 0.43%; 1.17% | 0.96%; 1.70% | 1.38%; 2.12% | 2.44%; 3.17% | $22 |
| DEN_graze | DEN | none recommended | | | | | | | | |  |  |  |  |  | |
| ABQ_graze | ABQ | none recommended | | | | | | | | |  |  |  |  |  | |
| TPA_graze | TPA | Jan, Feb | 7 | $12,178 | $4,727 | 0.39 (0.20-0.91) | 0.411 | $7,451 | 1.58 | 0.44 / 0.41 | 0.07%; 0.54% | 0.27%; 0.75% | 0.61%; 1.08% | 0.88%; 1.35% | 1.55%; 2.02% | $29 |
| TPA_hay | TPA | Jan, Feb | 7 | $16,680 | $6,475 | 0.39 (0.20-0.91) | 0.411 | $10,206 | 1.58 | 0.44 / 0.41 | 0.07%; 0.54% | 0.27%; 0.75% | 0.61%; 1.08% | 0.88%; 1.35% | 1.55%; 2.02% | $40 |
| **All 9 with a hedge** | 5 stations | 34 farm-months | 81 | $134,251 | $51,006 | 0.38 (0.06-0.91) | 0.402 | $83,245 | 1.63 | | 0.07%; 0.56% | 0.28%; 0.77% | 0.63%; 1.12% | 0.91%; 1.40% | 1.61%; 2.09% | $322 |

Across the 81 legs, weighted by contracts: payout probability quartiles 0.26 / 0.37 / 0.46; 12% of contracts pay in fewer than 1 month in 5 and 15% in at least half of months. These are frequent-payer contracts, not catastrophe cover, which is why the load is small next to the p = 0.02-0.10 rows of the grid.

Check: each rebuilt hedge costs what `m2_companion_farms.csv` saved (total $56,233; the script stops if any farm differs by more than 5 cents).

#### D2. Dallas November term sheets (docs 23 and 24)

Days locked: 31.6 (median listing to settlement), 61 (how the DFW 2026-11 ladder was actually listed), and 13 months (sign-up a year ahead). Each load cell: dollars (percent of fair premium) with Kalshi's interest; then the same with no interest.

| Contract | Legs (strike: contracts at p) | Limit | Fair premium | Underwriter collateral | Days | s = 0.5% | s = 2.0% | s = 4.5% | s = 6.5% | s = 11.5% |
|---|---|---|---|---|---|---|---|---|---|---|
| Doc 23 quadratic, $6,000 nominal (pays $3,727 / $862 / $4 by rain bin) | 1 in: 2,865 at 0.257; 2 in: 858 at 0.543; 3 in: 4 at 0.629 | $3,727 | $1,205 | $2,522 | 32 | $1.09 (0.09%); $8.70 (0.72%) | $4.35 (0.36%); $11.95 (0.99%) | $9.77 (0.81%); $17.34 (1.44%) | $14.09 (1.17%); $21.64 (1.80%) | $24.81 (2.06%); $32.32 (2.68%) |
|  |  | $3,727 | $1,205 | $2,522 | 61 | $2.10 (0.17%); $16.76 (1.39%) | $8.38 (0.70%); $22.99 (1.91%) | $18.78 (1.56%); $33.30 (2.76%) | $27.04 (2.24%); $41.49 (3.44%) | $47.46 (3.94%); $61.72 (5.12%) |
|  |  | $3,727 | $1,205 | $2,522 | 395 | $13.34 (1.11%); $104.75 (8.69%) | $52.51 (4.36%); $141.82 (11.77%) | $115.16 (9.55%); $201.15 (16.69%) | $163.03 (13.53%); $246.52 (20.45%) | $274.77 (22.80%); $352.55 (29.25%) |
| Same, largest size the 2026-11-02 book fills ($595 nominal) | 1 in: 284 at 0.257; 2 in: 85 at 0.543; 3 in: 0 at 0.629 | $370 | $120 | $250 | 32 | $0.11 (0.09%); $0.86 (0.72%) | $0.43 (0.36%); $1.18 (0.99%) | $0.97 (0.81%); $1.72 (1.44%) | $1.40 (1.17%); $2.15 (1.80%) | $2.46 (2.06%); $3.20 (2.68%) |
|  |  | $370 | $120 | $250 | 61 | $0.21 (0.17%); $1.66 (1.39%) | $0.83 (0.70%); $2.28 (1.91%) | $1.86 (1.56%); $3.30 (2.76%) | $2.68 (2.24%); $4.11 (3.44%) | $4.71 (3.94%); $6.12 (5.12%) |
|  |  | $370 | $120 | $250 | 395 | $1.32 (1.11%); $10.39 (8.69%) | $5.21 (4.36%); $14.06 (11.77%) | $11.42 (9.55%); $19.94 (16.69%) | $16.16 (13.53%); $24.44 (20.45%) | $27.24 (22.80%); $34.96 (29.25%) |
| Doc 24 utility optimum: digital paying $6,000 at 1 inch or less | 1 in: 6,000 at 0.257 | $6,000 | $1,543 | $4,457 | 32 | $1.92 (0.12%); $15.38 (1.00%) | $7.69 (0.50%); $21.11 (1.37%) | $17.26 (1.12%); $30.64 (1.99%) | $24.89 (1.61%); $38.24 (2.48%) | $43.85 (2.84%); $57.12 (3.70%) |
|  |  | $6,000 | $1,543 | $4,457 | 61 | $3.71 (0.24%); $29.62 (1.92%) | $14.82 (0.96%); $40.63 (2.63%) | $33.20 (2.15%); $58.85 (3.81%) | $47.79 (3.10%); $73.32 (4.75%) | $83.87 (5.44%); $109.08 (7.07%) |
|  |  | $6,000 | $1,543 | $4,457 | 395 | $23.57 (1.53%); $185.12 (12.00%) | $92.80 (6.01%); $250.64 (16.24%) | $203.51 (13.19%); $355.48 (23.04%) | $288.11 (18.67%); $435.66 (28.24%) | $485.58 (31.47%); $623.04 (40.38%) |
| Same digital at its utility-best size ($1,926) | 1 in: 1,926 at 0.257 | $1,926 | $495 | $1,431 | 32 | $0.62 (0.12%); $4.94 (1.00%) | $2.47 (0.50%); $6.78 (1.37%) | $5.54 (1.12%); $9.84 (1.99%) | $7.99 (1.61%); $12.28 (2.48%) | $14.08 (2.84%); $18.33 (3.70%) |
|  |  | $1,926 | $495 | $1,431 | 61 | $1.19 (0.24%); $9.51 (1.92%) | $4.76 (0.96%); $13.04 (2.63%) | $10.66 (2.15%); $18.89 (3.81%) | $15.34 (3.10%); $23.53 (4.75%) | $26.92 (5.44%); $35.01 (7.07%) |
|  |  | $1,926 | $495 | $1,431 | 395 | $7.57 (1.53%); $59.42 (12.00%) | $29.79 (6.01%); $80.45 (16.24%) | $65.33 (13.19%); $114.11 (23.04%) | $92.48 (18.67%); $139.85 (28.24%) | $155.87 (31.47%); $200.00 (40.38%) |

**Doc 24's utility optimum across farm-months** (risk aversion 2, load 20%, wealth 2x; `m2_design_optimal.csv`): 111 of 132 farm-months buy cover, 57 of them a single-bin digital, 9 need a YES leg. Payout probability of the digital (fair premium / maximum payout): median 0.29, 25th-75th percentile 0.24-0.41, range 0.05-0.64. Load as a percent of the fair premium at 31.6 days and at 13 months:

| Set | Farm-months | Premium / contracts (median) | s = 0.5%: 1 roll; 13 mo | s = 2.0%: 1 roll; 13 mo | s = 4.5%: 1 roll; 13 mo | s = 6.5%: 1 roll; 13 mo | s = 11.5%: 1 roll; 13 mo |
|---|---|---|---|---|---|---|---|
| Single-bin digital | 57 | 0.29 | 0.10%; 1.3% | 0.42%; 5.0% | 0.93%; 11.0% | 1.35%; 15.6% | 2.37%; 26.2% |
| Single-bin digital, no interest | 57 | 0.29 | 0.83%; 10.0% | 1.14%; 13.5% | 1.66%; 19.2% | 2.07%; 23.5% | 3.09%; 33.7% |
| All that buy cover | 111 | 0.20 | 0.17%; 2.1% | 0.69%; 8.3% | 1.55%; 18.3% | 2.23%; 25.9% | 3.94%; 43.6% |
| All that buy cover, no interest | 111 | 0.20 | 1.38%; 16.6% | 1.89%; 22.5% | 2.75%; 31.9% | 3.43%; 39.1% | 5.13%; 55.9% |

#### E1. The companion hedges as one book: collateral by calendar month

9 farms have a hedge. Two or more farms share each of DFW, OKC, SGF, TPA, so the book rests on 5 settlement stations. Days locked: rolling = bought at listing (31.6 days); sign-up = bought on 2026-12-01 (PRF's sales closing date) for 2027.

| Month | Farms (stations) | Limit | Fair premium | Underwriter collateral | Mean paid 1951-2025 | Worst year paid | Days locked, rolling | Days locked, sign-up |
|---|---|---|---|---|---|---|---|---|
| Jan | 9 (5) | $45,025 | $17,689 | $27,336 | $20,323 | $45,025 | 31.6 | 63 |
| Feb | 7 (4) | $27,960 | $11,729 | $16,232 | $9,973 | $26,403 | 31.6 | 91 |
| Mar | 2 (2) | $7,079 | $1,887 | $5,192 | $2,133 | $7,079 | 31.6 | 122 |
| Jul | 1 (1) | $1,014 | $668 | $347 | $691 | $1,014 | 31.6 | 244 |
| Oct | 2 (2) | $7,113 | $2,533 | $4,580 | $3,030 | $7,113 | 31.6 | 336 |
| Nov | 6 (4) | $20,104 | $7,256 | $12,848 | $6,757 | $20,104 | 31.6 | 366 |
| Dec | 7 (4) | $25,956 | $9,245 | $16,711 | $10,449 | $25,956 | 31.6 | 397 |
| **Year** | 9 (5) | $134,251 | $51,006 | $83,245 | $53,357 | $114,931 | | |

Total underwriter collateral is $83,245 against a fair premium of $51,006 (1.63 per $1 of premium; 0.62 per $1 of limit). **Peak collateral outstanding:** $27,336 (Jan) if each month is bought as it lists and the previous one has settled; $44,047 (Dec plus Jan) when two consecutive ladders are open at once, as the 2026-11 ladders were; $83,245 if the whole year is bought at sign-up.

#### E2. What a conventional insurer would hold against the same book

Annual aggregate loss = what the book's NO contracts paid in each calendar year, 1951-2025 (75 complete years; station rain, so these are settled-contract payouts, not a fitted hedge statistic). Mean $53,357 (fair premium at 1991-2025 odds: $51,006), standard deviation $17,255, worst year $114,931 (1976). Capital = loss quantile minus the mean loss. Resampled years (200,000 draws) take every station's rain for a block of months from one random year, so dependence between cities is kept: 'season-resampled' draws Jan-Mar, Jul, Oct-Dec as blocks, 'month-resampled' draws every month separately.

| Capital standard | Loss quantile | Capital | k = capital / limit | Share of Kalshi collateral |
|---|---|---|---|---|
| 1-in-20, empirical (75 years) | $78,885 | $25,528 | 0.19 | 31% |
| 1-in-20, season-resampled | $83,771 | $30,397 | 0.23 | 37% |
| 1-in-200, month-resampled | $97,079 | $43,665 | 0.33 | 52% |
| 1-in-200, season-resampled | $101,738 | $48,365 | 0.36 | 58% |
| Worst of 75 years (1976) | $114,931 | $61,575 | 0.46 | 74% |
| Kalshi, whole year open at once | $134,251 (every contract pays) | $83,245 | 0.62 | 100% |

Reliability: the empirical 1-in-20 loss sits between the 4th and 5th largest of 75 values; resampling years puts it between $72,673 and $83,628 (90% interval). A 1-in-200 loss cannot be read off 75 years, so it rests on the resampling assumption. Annual variance is 1.06 times the sum of the monthly variances and the largest correlation between two months' losses is 0.34, so months are close to independent on average. The tail is not: the worst year (1976) exceeds both resampled 1-in-200 losses. A year that bad turns up in 0.006% of month-resampled years and 0.08% of season-resampled years, a 0.4% and 5.6% chance of seeing one in 75 years. Dry spells that last a season are real here, and both figures are probably low. Treat the 1-in-200 capital as $48,365 to $61,575 (k 0.36 to 0.46).

#### E3. Capital times time: who ties up how much, for how long

Dollar-years = capital x years it is tied up; a spread of s costs s x dollar-years. Full-collateral loads use the exact formula leg by leg; margin and insurer loads are s x dollar-years at the same spread (an insurer whose capital earns the T-bill rate faces a spread 0.55% lower for the same hurdle; both are in `cost_of_capital_project.csv`). Kalshi rows show the load with Kalshi's interest; then with none. The margin rows are hypothetical: the framework filed 2026-09-22 is not confirmed approved and its rates are not public, so k is a placeholder, applied per contract (capped at full collateral) with no credit across events. Insurer capital: monthly policies use each month's own 75-year loss record (its 1-in-200 is in practice that month's worst year); annual and sign-up rows use the season-resampled years. Load = percent of the year's fair premium ($51,006).

| When the cover is bought | Who | Peak capital | Dollar-years | Load, s = 0.5% | Load, s = 2.0% | Load, s = 4.5% | Load, s = 6.5% | Load, s = 11.5% |
|---|---|---|---|---|---|---|---|---|
| Rolling month by month | Kalshi underwriter, full collateral | $27,336 | $7,204 | 0.07%; 0.56% | 0.28%; 0.77% | 0.63%; 1.12% | 0.91%; 1.40% | 1.61%; 2.09% |
| Rolling month by month | Kalshi if margin is approved at 10% of limit per contract | $4,503 | $1,161 | 0.01%; 0.09% | 0.05%; 0.13% | 0.10%; 0.18% | 0.15%; 0.23% | 0.26%; 0.34% |
| Rolling month by month | Kalshi if margin is approved at 25% of limit per contract | $10,965 | $2,873 | 0.03%; 0.23% | 0.11%; 0.31% | 0.25%; 0.45% | 0.37%; 0.56% | 0.65%; 0.84% |
| Rolling month by month | Kalshi if margin is approved at 50% of limit per contract | $20,960 | $5,557 | 0.05%; 0.44% | 0.22%; 0.60% | 0.49%; 0.87% | 0.71%; 1.09% | 1.25%; 1.63% |
| Rolling month by month | Insurer, monthly policies, 1-in-20 of each month | $17,197 | $5,402 | 0.05% | 0.21% | 0.48% | 0.69% | 1.22% |
| Rolling month by month | Insurer, monthly policies, 1-in-200 of each month | $24,702 | $6,866 | 0.07% | 0.27% | 0.61% | 0.87% | 1.55% |
| As listed for 2026-11 | Kalshi underwriter, full collateral | $44,047 | $9,755 | 0.10%; 0.76% | 0.38%; 1.04% | 0.85%; 1.51% | 1.23%; 1.89% | 2.16%; 2.82% |
| Annual policy, capital held 12 months | Insurer, 1-in-20 annual | $30,397 | $30,397 | 0.30% | 1.19% | 2.68% | 3.87% | 6.85% |
| Annual policy, capital held 12 months | Insurer, 1-in-200 annual | $48,365 | $48,365 | 0.47% | 1.90% | 4.27% | 6.16% | 10.90% |
| Whole year bought Dec 01 | Kalshi underwriter, full collateral | $83,245 | $45,896 | 0.44%; 3.48% | 1.74%; 4.73% | 3.85%; 6.74% | 5.47%; 8.30% | 9.32%; 12.00% |
| Whole year bought Dec 01 | Kalshi if margin is approved at 10% of limit per contract | $13,419 | $7,253 | 0.07%; 0.57% | 0.28%; 0.78% | 0.64%; 1.14% | 0.92%; 1.42% | 1.64%; 2.13% |
| Whole year bought Dec 01 | Kalshi if margin is approved at 25% of limit per contract | $33,200 | $18,064 | 0.18%; 1.42% | 0.71%; 1.95% | 1.59%; 2.83% | 2.30%; 3.54% | 4.07%; 5.31% |
| Whole year bought Dec 01 | Kalshi if margin is approved at 50% of limit per contract | $64,209 | $35,112 | 0.34%; 2.75% | 1.38%; 3.79% | 3.10%; 5.51% | 4.47%; 6.88% | 7.92%; 10.33% |
| Whole year bought Dec 01 | Insurer, 1-in-20, released as months settle | $30,397 | $25,550 | 0.25% | 1.00% | 2.25% | 3.26% | 5.76% |
| Whole year bought Dec 01 | Insurer, 1-in-200, released as months settle | $48,365 | $34,145 | 0.33% | 1.34% | 3.01% | 4.35% | 7.70% |
| Whole year bought Dec 01 | Insurer, 1-in-200, held to the last settlement | $48,365 | $52,541 | 0.52% | 2.06% | 4.64% | 6.70% | 11.85% |

Sign-up a year ahead multiplies the Kalshi underwriter's dollar-years by 6.4 for this book (collateral-weighted lock-up 201 days instead of 31.6; the book is heavy in January and February, which settle first). A book spread evenly over the 12 months would be locked 228 days on average, 7.2 times the rolling lock-up; its last month, December, 397 days.

#### F0. Netting on one ladder (Kalshi's 'collateral return')

A seller of drought cover only (long YES at every strike) gets no netting: all its legs lose together in a dry month, so it posts contracts minus premium. The seller of a two-tailed cover is long YES at low strikes and long NO at high strikes; both sets cannot lose, so if collateral return hands back the payoff guaranteed in every outcome (our reading of the rule; rain events are flagged DIRECNET, doc 05), it posts only the larger side minus the premium. Doc 23's drought-plus-excess-rain shape, November 2026, $6,000 nominal (`m2_exotic_execution_legs.csv`, contracts_wanted and fair_price by side):

| Station | NO legs (drought) | YES legs (excess rain) | Fair premium | Seller's collateral, no netting | With netting | Ratio |
|---|---|---|---|---|---|---|
| DFW | 4,580 | 5,915 | $3,125 | $7,370 | $2,790 | 0.38 |
| OKC | 3,730 | 5,322 | $2,574 | $6,478 | $2,748 | 0.42 |
| SGF | 5,067 | 5,691 | $2,593 | $8,165 | $3,098 | 0.38 |
| SAT | 4,714 | 5,980 | $3,100 | $7,595 | $2,881 | 0.38 |
| DEN | 0 | 3,842 | $334 | $3,508 | $3,508 | 1.00 |
| ABQ | 0 | 2,707 | $492 | $2,215 | $2,215 | 1.00 |
| TPA | 3,506 | 5,355 | $2,481 | $6,381 | $2,874 | 0.45 |

Where both tails are present, netting cuts the seller's collateral, and so its capital load, to 0.38-0.45 of the gross figure (a station whose shape has no drought leg in this month has nothing to net). The buyer of the same cover gets nothing back: its NO and YES legs both lose in a normal month. A dealer that is long YES and long NO on the same strike holds $1 for certain and no risk.

#### F1. Early close: the underwriter is paid the day the strike is passed (older ladders only)

Dallas, Denver and Chicago ladders carry the old rule 'closes and expires early if the event occurs'; the series created 2026-10-25 (SAT, OKC, SGF, TPA, ABQ) do not (doc 05). For a contract bought at the start of the month, the long-YES side then gets its $1 about 1 day after the daily total passes the strike. Crossing days from the station's daily record, 1951-2025 (`station_daily_precip_study.parquet`).

| Station | Month | Strike (in) | Contracts | P(no crossing) 1951-2025 | Days in month | Mean day crossed | Median |
|---|---|---|---|---|---|---|---|
| DFW | Jan | 1 | 5,879 | 0.29 | 31 | 17.5 | 18 |
| DFW | Jan | 2 | 1,208 | 0.56 | 31 | 21.5 | 22 |
| DFW | Jan | 3 | 454 | 0.73 | 31 | 22.5 | 25 |
| DFW | Mar | 1 | 1,494 | 0.12 | 31 | 15.5 | 14 |
| DFW | Mar | 2 | 1,076 | 0.33 | 31 | 19.9 | 20 |
| DFW | Mar | 4 | 73 | 0.76 | 31 | 21.7 | 21 |
| DFW | Oct | 1 | 449 | 0.15 | 31 | 14.1 | 13 |
| DFW | Oct | 2 | 1,559 | 0.32 | 31 | 16.8 | 15 |
| DFW | Oct | 3 | 1,108 | 0.49 | 31 | 19.9 | 22 |
| DFW | Nov | 1 | 5,667 | 0.25 | 30 | 12.1 | 10 |
| DFW | Nov | 2 | 221 | 0.49 | 30 | 15.8 | 17 |
| DFW | Nov | 3 | 1,209 | 0.68 | 30 | 19.5 | 22 |
| DFW | Dec | 1 | 2,565 | 0.27 | 31 | 15.2 | 13 |
| DFW | Dec | 2 | 4,547 | 0.51 | 31 | 20.2 | 23 |
| DFW | Dec | 3 | 1,134 | 0.77 | 31 | 19.3 | 19 |

| | hurdle 4.0% | hurdle 5.5% | hurdle 8.0% | hurdle 10.0% | hurdle 15.0% |
|---|---|---|---|---|---|
| Load, locked to month end, with Kalshi's interest ($; % of premium) | $8 (0.07%) | $31 (0.29%) | $69 (0.65%) | $99 (0.93%) | $175 (1.64%) |
| Load with early close, with Kalshi's interest ($; % of premium) | $-3 (-0.03%) | $10 (0.09%) | $31 (0.29%) | $48 (0.45%) | $91 (0.85%) |
| Early close / month end, with Kalshi's interest | -0.39 | 0.32 | 0.45 | 0.49 | 0.52 |
| Load, locked to month end, no interest ($; % of premium) | $61 (0.57%) | $84 (0.79%) | $122 (1.15%) | $153 (1.43%) | $228 (2.14%) |
| Load with early close, no interest ($; % of premium) | $34 (0.32%) | $47 (0.44%) | $68 (0.64%) | $85 (0.80%) | $128 (1.20%) |
| Early close / month end, no interest | 0.56 | 0.56 | 0.56 | 0.56 | 0.56 |

A negative load means the long-YES side would accept a price below fair value: it gets $1 back early in most months, and what it holds meanwhile still earns the Kalshi rate. The effect fades as the lock-up before the month grows (it is irrelevant for a year-ahead sign-up). This variant credits interest on the cash posted, which section A shows is the same as the base case to within 2% of the load.

#### F2. Role 2: an insurer that sells the cover and hedges it on Kalshi

**(a) Farm-settled cover: capital against the unhedged residual.** Docs 23-24 call 'issuer capital' the 95th percentile of the yearly shortfall (farm-grid payout minus the hedge refitted without that year) of one insured window, standing alone. It is capital against basis risk, held by the insurer itself, not exchange collateral; the hedge it buys also carries the counterparty's collateral load. Per $1 of fair premium (medians over the 36 insured windows, `m2_design_equal_premium.csv`), cost per month the position is open:

| Shape | Issuer capital per $1 premium (95th pct shortfall) | Hedge contracts per $1 premium | Counterparty collateral per $1 premium | s = 0.5%: issuer; counterparty (% of premium per month) | s = 2.0%: issuer; counterparty (% of premium per month) | s = 4.5%: issuer; counterparty (% of premium per month) | s = 6.5%: issuer; counterparty (% of premium per month) | s = 11.5%: issuer; counterparty (% of premium per month) |
|---|---|---|---|---|---|---|---|---|
| Linear (PRF) | 2.14 | 3.37 | 2.37 | 0.09%; 0.10% | 0.36%; 0.39% | 0.80%; 0.89% | 1.16%; 1.28% | 2.05%; 2.27% |
| Quadratic | 3.35 | 4.03 | 3.03 | 0.14%; 0.13% | 0.56%; 0.50% | 1.25%; 1.14% | 1.81%; 1.64% | 3.21%; 2.90% |
| Exponential | 2.99 | 4.24 | 3.24 | 0.12%; 0.14% | 0.50%; 0.54% | 1.12%; 1.22% | 1.62%; 1.76% | 2.86%; 3.11% |

**(b) Premium billed later.** PRF bills on 2027-09-01 (prf_rules.yaml). An insurer that pays for the hedge when it trades and is paid by the farmer on that date advances the premium at its full hurdle (a receivable earns nothing). Companion book, premium-weighted days advanced: 141 if bought month by month (January to July legs only; 114 net of the October to December premium that arrives before those months trade), 274 if the whole year is bought at sign-up.

| Hurdle | 4.0% | 5.5% | 8.0% | 10.0% | 15.0% |
|---|---|---|---|---|---|
| Month by month, gross (% of premium) | 1.54% | 2.12% | 3.08% | 3.85% | 5.78% |
| Month by month, net (% of premium) | 1.25% | 1.72% | 2.50% | 3.12% | 4.68% |
| Bought at sign-up (% of premium) | 3.00% | 4.13% | 6.01% | 7.51% | 11.26% |

#### F3. Next to the costs the project already measured

| Cost, as a percent of fair value (expected payout) | Doc 09, 11 PRF-replica hedges | Companion book (9 farms) | Source |
|---|---|---|---|
| Half the bid-ask spread, 2.25 cents a contract | 5.6% | 5.9% | payout_comparison_summary.csv (a1 cost - fair - fee - capital); legs x 2.25c |
| Kalshi taker fee | 3.3% | 3.9% | kalshi_fee_central_usd; `pricing.taker_fee` on the legs |
| Buyer's prepayment, T-bill for 31 days (role 1) | 0.37% | 0.38% | kalshi_capital_central_usd; `pricing.capital_cost` |
| Same, net of the Kalshi rate | 0.05% | 0.05% | sens_central_with_kalshi_apy_usd; `capital_cost(credited_rate)` |
| **All-in cost per $1 of expected payout** | **1.09** | **1.10** | doc 09; m2_companion_farms.csv package_cost_usd / fair premium |

The underwriter's capital load on the same companion book, as a percent of fair value, and in cents per contract (the average contract has 1 - p = 0.62) next to the half-spreads the project uses (2.25 and 6.55 cents):

| Lock-up | s = 0.5% | s = 2.0% | s = 4.5% | s = 6.5% | s = 11.5% |
|---|---|---|---|---|---|
| Rolling, 31.6 days | 0.07% (0.03c) | 0.28% (0.11c) | 0.63% (0.24c) | 0.91% (0.35c) | 1.61% (0.61c) |
| As listed for 2026-11 | 0.10% (0.04c) | 0.38% (0.14c) | 0.85% (0.32c) | 1.23% (0.47c) | 2.16% (0.82c) |
| Whole year at sign-up | 0.44% (0.17c) | 1.74% (0.66c) | 3.85% (1.46c) | 5.47% (2.08c) | 9.32% (3.54c) |
| Rolling, 31.6 days, no interest | 0.56% (0.21c) | 0.77% (0.29c) | 1.12% (0.43c) | 1.40% (0.53c) | 2.09% (0.79c) |
| As listed for 2026-11, no interest | 0.76% (0.29c) | 1.04% (0.40c) | 1.51% (0.58c) | 1.89% (0.72c) | 2.82% (1.07c) |
| Whole year at sign-up, no interest | 3.48% (1.32c) | 4.73% (1.80c) | 6.74% (2.56c) | 8.30% (3.15c) | 12.00% (4.56c) |

The same book under each reading of what Kalshi's rate is credited on (percent of fair value: rolling; whole year at sign-up), whatever --interest-base was used above:

| Interest credited on | hurdle 4.0% | hurdle 5.5% | hurdle 8.0% | hurdle 10.0% | hurdle 15.0% |
|---|---|---|---|---|---|
| cash plus positions marked at last trade (Kalshi's rule; base case) | 0.07%; 0.44% | 0.28%; 1.74% | 0.63%; 3.85% | 0.91%; 5.47% | 1.61%; 9.32% |
| cash posted at the trade | 0.07%; 0.45% | 0.28%; 1.77% | 0.63%; 3.90% | 0.91%; 5.55% | 1.61%; 9.44% |
| the full $1 behind the contract (upper bound) | 0.00%; 0.01% | 0.07%; 0.41% | 0.35%; 2.17% | 0.63%; 3.75% | 1.31%; 7.58% |
| nothing (account not confirmed to earn it) | 0.56%; 3.48% | 0.77%; 4.73% | 1.12%; 6.74% | 1.40%; 8.30% | 2.09%; 12.00% |

Kalshi's rate is variable. The same book with the hurdles held fixed and the rate at each end of its range since October 2024 (3.25% to 4.05%; percent of fair value: rolling; whole year at sign-up):

| Kalshi rate | hurdle 4.0% | hurdle 5.5% | hurdle 8.0% | hurdle 10.0% | hurdle 15.0% |
|---|---|---|---|---|---|
| 3.25% | 0.11%; 0.66% | 0.32%; 1.96% | 0.67%; 4.06% | 0.95%; 5.67% | 1.64%; 9.51% |
| 3.50% (today) | 0.07%; 0.44% | 0.28%; 1.74% | 0.63%; 3.85% | 0.91%; 5.47% | 1.61%; 9.32% |
| 4.05% | 0.00%; 0.00% | 0.20%; 1.27% | 0.56%; 3.38% | 0.83%; 5.02% | 1.53%; 8.89% |

The load is not an extra on top of today's quotes: whoever is long YES already sets the NO price, and doc 09 found NO asks at listing 2.1 cents below climatology at Dallas and Denver. It is what a professional underwriter would need to earn inside the spread. An underwriter that takes liquidity instead of resting orders also pays the taker fee on its YES purchases: 3.9% of fair value on this book (`pricing.taker_fee` at 1 - p), more than its capital load at any rolling lock-up above.
