# 38: Docs 26 and 35 agree on the cost of Kalshi's collateral once four inputs are lined up

**Proposal cell:** none (reconciles two follow-up docs for the final paper, team)  |  **Status:** done 2026-11-29; both published figures reproduced by `scripts/run_capital_reconciliation.py`  |  **Last updated:** 2026-11-29

**Short answer.** [Doc 35](../research/35_cost_of_capital.md) says Kalshi's full collateral costs a
seller of rain cover about 0.6% of the premium. [Doc 26](26_intermediary_capital.md) says it costs
a market maker about 12%. Both figures are right for the question each doc asked, and they use the
same formula: money tied up, times the gap between the required return and the interest earned,
times the years it is held. They differ by a factor of 19.7 because four inputs differ. Doc 26's
maker needs a higher return (12% against 8%), sells cover that pays less often and so posts more
collateral per premium dollar ($6.40 against $1.63), is charged its peak requirement for the whole
five-month season, and holds a reserve for a 1-in-200 loss on top of the collateral. That reserve
is 60% of its requirement, and it is risk capital that any seller would hold. It is not a cost of
Kalshi's collateral rule. The final paper should quote the two figures as two different things:

- **What the full-collateral rule costs on its own:** 0.6% to 1.6% of the fair premium on the PRF
  Companion hedges, and 2.5% to 6.3% on rarer-paying drought puts, for cover sold one month at a
  time at required returns of 8% to 15%.
- **What a stand-alone market maker must commit for a season:** 12.4% of the premium on doc 26's
  ranch puts at a 12% required return, and at least 3.3% to 7.8% on the Companion hedges at 8% to
  15%.

Neither is a markup seen in the market. Both are break-even prices from a model.

## Key findings

- **The two figures are one formula with four different inputs.** Table A walks from doc 35's
  0.63% to doc 26's 12.45%. The steps multiply the cost by 1.88 (required return), 3.92 (the book),
  1.26 (how long the money is held) and 2.50 (the reserve).
- **The book is the largest difference.** The Companion hedges pay about 38% of the time, so the
  seller posts $1.63 per $1 of premium. Doc 26's puts pay nothing above the 30th percentile of
  monthly rain, so the seller posts $6.40. Under doc 35's own convention and an 8% required return,
  doc 26's book costs 2.48% of the fair premium against 0.63% for the Companion hedges.
- **Doc 26's 12% is mostly not Kalshi collateral.** Its maker's requirement peaks before February
  at 4.16 per $1 of expected payout: 1.66 of collateral and 2.50 of reserve for losses on November
  to January. The sentence "Kalshi's full collateral costs the maker about 12% of premium" should
  read "the maker's season capital costs about 12% of premium". Doc 26 has been edited to say so.
- **Full collateral adds about 40% to the capital of a seller that already reserves for the
  season.** At their break-even prices doc 26's maker holds 3.52 per $1 of premium and its lean
  carrier, which holds only the 1-in-200 season reserve, holds 2.50.
- **Charging the maker month by month cuts its cost by a third.** Doc 26 charges the peak
  requirement for five months. Charging each month's requirement for the month it is needed gives
  8.91% of the fair premium against 14.22%. Doc 26 lists this as a caveat.
- **The Companion hedges stay cheap under either convention.** Run through doc 26's convention they
  cost at least 3.47% of the fair premium at 8% and 6.38% at 12%. The reserve in that cell is read
  off 75 years of history, which cannot show a 1-in-200 loss, so it is a lower bound.
- **Doc 35's conclusion stands.** Full collateral is not why Kalshi cover costs more than PRF. On
  the hedges the project recommends it is smaller than the 3.9% taker fee and the 5.9% half-spread.
  Doc 26's conclusion also stands: a stand-alone maker of ranch puts breaks even near a 14% load.

## Results

<!-- BEGIN AUTO: capital reconciliation (scripts/run_capital_reconciliation.py) -->
**Table A. From doc 35's figure to doc 26's, one input at a time.** Capital cost as a share of the premium. Kalshi's 3.50% interest is credited throughout.

| Step | What changes | Capital cost | Share of | Times the previous step |
|---|---|---|---|---|
| 0 | Doc 35 as published: Companion hedges, each month's collateral locked 31.6 days, 8% required return | 0.63% | fair premium |  |
| 1 | Required return 8% to 12% (doc 26's maker) | 1.19% | fair premium | 1.88 |
| 2 | Book: Companion hedges to doc 26's ranch puts (collateral per $1 of premium 1.63 to 6.40) | 4.67% | fair premium | 3.92 |
| 3 | Hold: each month's collateral for 31.6 days to the peak month's collateral for the whole season plus a month (5 months) | 5.88% | fair premium | 1.26 |
| 4 | Add doc 26's reserve: the 1-in-200 loss on months already settled (requirement 1.66 to 4.16 per $1 of expected payout) | 14.72% | fair premium | 2.50 |
| 5 | Solve for the break-even price (a 14.2% load lowers the collateral a little) | 14.22% | fair premium | 0.97 |
| 6 | Doc 26 as published: the same cost as a share of the loaded premium | 12.45% | loaded premium | 0.88 |

The published figures differ by a factor of 19.7. Steps 1 to 4 account for it: required return 1.88, book 3.92, hold 1.26, reserve 2.50. Steps 5 and 6 are bookkeeping.

**Table B. Each book under each convention.** Percent of the fair premium (expected payout). "Monthly collateral" is doc 35's convention: only cash posted at the exchange, each month's locked 31.6 days. "Season peak" is doc 26's: the peak of collateral plus a 1-in-200 reserve for months already settled, charged for the whole season plus a month, at the break-even price. For the Companion book the reserve is read off 75 years of history, which cannot show a 1-in-200 loss, so that cell is a lower bound.

| Book | Collateral per $1 of premium | Required return | Monthly collateral (doc 35) | Season peak, collateral only | Season peak with reserve (doc 26) | Same, % of loaded premium |
|---|---|---|---|---|---|---|
| PRF Companion hedges | 1.63 | 8.0% | 0.63% | 1.59% | 3.47% | 3.35% |
| Ranch puts, south-central Nov-Feb | 6.40 | 8.0% | 2.48% | 3.10% | 7.65% | 7.11% |
| PRF Companion hedges | 1.63 | 10.5% | 0.98% | 2.46% | 5.31% | 5.04% |
| Ranch puts, south-central Nov-Feb | 6.40 | 10.5% | 3.85% | 4.81% | 11.78% | 10.54% |
| PRF Companion hedges | 1.63 | 12.0% | 1.19% | 2.98% | 6.38% | 6.00% |
| Ranch puts, south-central Nov-Feb | 6.40 | 12.0% | 4.67% | 5.83% | 14.22% | 12.45% |
| PRF Companion hedges | 1.63 | 15.0% | 1.61% | 4.00% | 8.48% | 7.81% |
| Ranch puts, south-central Nov-Feb | 6.40 | 15.0% | 6.30% | 7.86% | 19.01% | 15.97% |

**Table C. Doc 26's ranch maker month by month.** Per $1 of the season's expected payout, at the fair premium.

| Month | Collateral net of premium | Reserve for months already settled (1-in-200) | Requirement |
|---|---|---|---|
| Nov | 1.54 | 0.00 | 1.54 |
| Dec | 1.65 | 1.26 | 2.91 |
| Jan | 1.56 | 1.94 | 3.50 |
| Feb | 1.66 | 2.50 | 4.16 |

The requirement peaks in the last month, and 60% of that peak is the reserve, not Kalshi collateral. At their break-even prices doc 26's maker holds 3.52 per $1 of premium and its lean carrier, which holds only a 1-in-200 season reserve, 2.50: full collateral adds 40% to the capital of a seller that already reserves for the season.

Three ways to charge the maker's requirement at a 12% required return, as a percent of the fair premium:

| How the requirement is charged | Capital cost |
|---|---|
| Peak requirement for the whole season plus a month, at the break-even price (doc 26 as published) | 14.22% |
| Each month's requirement (collateral plus reserve) for 31.6 days, at the fair premium | 8.91% |
| Each month's collateral only for 31.6 days, at the fair premium (doc 35's convention, simple carry) | 4.71% |
<!-- END AUTO: capital reconciliation (scripts/run_capital_reconciliation.py) -->

## How to read the two conventions

**Doc 35 prices the exchange's rule.** The seller of drought cover holds YES against the farmer's
NO. It posts the limit less the premium when it trades, and gets the cash back when the month
settles. Kalshi lists monthly rain ladders one or two months ahead, so each month's cash is locked
about 32 days and is then free for the next month. Doc 35 charges exactly that cash for exactly
that time. It leaves out pay for bearing the drought risk and says so (its section 5).

**Doc 26 prices a firm.** Its maker wants to keep quoting through February even if November to
January go badly. Before each month it must be able to post that month's collateral after absorbing
a 1-in-200 loss on the months already settled. Doc 26 takes the largest such requirement and
charges it for the season plus a month to settle. Part of this is the lock-up doc 35 prices. The
rest is a loss reserve, which is the risk capital doc 35 sets aside as a separate item.

**So the two are nested.** Doc 26's capital cost is doc 35's lock-up cost, on a different book
and at a higher required return, plus a charge for risk capital, held for longer. Table C splits the
requirement month by month.

## Which figure to use where

| Statement | Figure | Source |
|---|---|---|
| What full collateral costs a seller of the cover the project recommends, sold month by month | 0.6% to 1.6% of the fair premium (8% to 15% required return) | doc 35; Table B, column "Monthly collateral" |
| The same if the year is sold at PRF's 1 December sign-up | 3.9% to 9.3% | doc 35 |
| What full collateral costs on rarer-paying puts, sold month by month | 2.5% to 6.3% | Table B |
| What a stand-alone maker of ranch puts must charge to cover its season capital | a 14.2% load, which is 12.4% of its premium (12% required return) | doc 26; Table A, steps 5 and 6 |
| How much of that maker's requirement is a loss reserve | 60% | Table C |
| How much more capital the maker holds than a carrier with only a season reserve | 40% | Table C; `intermediary_economics.csv` |

Do not write "Kalshi's collateral costs 12% of premium". Do not write "capital costs about 1%"
without saying that this is the lock-up alone, on cover that pays about 38% of the time, sold a
month at a time.

## Numbers table

| Quantity | Value | Source | Status |
|---|---|---|---|
| Doc 35's published load: Companion book, monthly roll, 8% required return, with Kalshi's interest | 0.6321% of fair premium | `cost_of_capital_project.csv`, `item = companion:book`, `role = kalshi_underwriter`, `regime = rolling`, `hurdle = 0.08`, `load_pct_of_fair_premium`; rebuilt by the script to 4 decimals | computed, reproduced |
| Doc 26's published capital cost: ranch puts, our maker with collateral return | 12.449% of the loaded premium; break-even load 14.22% | `intermediary_economics.csv`, `book = ranch_sc`, `structure = maker_direcnet`, `capital_cost_per_prem`, `break_even_load`; rebuilt by the script to 4 decimals | computed, reproduced |
| Ratio of the two published figures | 19.7 | 12.449 / 0.6321 | computed |
| Step multipliers: required return / book / hold / reserve / break-even price / loaded premium | 1.88 / 3.92 / 1.26 / 2.50 / 0.97 / 0.88 | `capital_reconciliation_bridge.csv`, `times_previous` | computed |
| Required returns | 8% (doc 35, central); 12% (doc 26's maker, an assumption there); 10.5% (doc 26's insurer); 15% (doc 35's trading firm, an assumption there) | docs 35 and 26 | assumptions carried from those docs |
| Kalshi interest credited | 3.50% | docs 35 and 26 use the same rate | sourced in doc 35 |
| Lock-up on a monthly roll | 31.6 days | doc 35, median listing-to-settlement of 889 finalized monthly rain markets | computed in doc 35 |
| Doc 26's hold | 5 months (the four-month season plus one to settle) | `run_intermediary_capital.capital_terms`, `hold` | method of doc 26 |
| Collateral per $1 of fair premium: Companion hedges / ranch puts | 1.63 / 6.40 | `capital_reconciliation_grid.csv`, `collateral_per_premium`; (134,251 - 51,006) / 51,006 and 7.40 - 1 | computed |
| Ranch puts under doc 35's convention at 8% / 10.5% / 12% / 15% | 2.48% / 3.85% / 4.67% / 6.30% of fair premium | `capital_reconciliation_grid.csv`, `doc35_monthly_collateral_pct_fair` | computed |
| Companion hedges under doc 35's convention at 8% / 10.5% / 12% / 15% | 0.63% / 0.98% / 1.19% / 1.61% | same column; doc 35 publishes 0.63 and 1.61 | computed |
| Companion hedges under doc 26's convention at 8% / 10.5% / 12% / 15% | at least 3.47% / 5.31% / 6.38% / 8.48% of fair premium (3.35% / 5.04% / 6.00% / 7.81% of loaded premium) | same file, `doc26_season_peak_pct_fair`, `doc26_season_peak_pct_loaded` | computed; the reserve is the 99.5th percentile of 75 years, a lower bound |
| Ranch maker's requirement by month, per $1 of expected payout | collateral 1.54 / 1.65 / 1.56 / 1.66; reserve 0 / 1.26 / 1.94 / 2.50; total 1.54 / 2.91 / 3.50 / 4.16 | `capital_reconciliation_profile.csv` | computed |
| Reserve as a share of the peak requirement | 60% | 2.50 / 4.16 | computed |
| Capital per $1 of premium at break-even: maker / lean carrier | 3.52 / 2.50; the maker holds 40% more | `intermediary_economics.csv`, `capital_per_prem` | computed in doc 26, recomputed here |
| Ranch maker charged month by month, 12% | 8.91% with the reserve; 4.71% collateral only | script output, Table C | computed |
| Taker fee and half-spread on the Companion hedges | 3.9% and 5.9% of fair value | doc 35, numbers table B | computed in doc 35 |

## Limits

- **This reconciles the arithmetic. It does not validate either model.** The required returns are
  assumptions in both docs. No source gives a Kalshi market maker's return on capital.
- **The 1-in-200 reserve rests on a simulation for the ranch puts and on 75 years for the Companion
  hedges.** Doc 26 notes that its simulated 1-in-20 loss sits below the observed one, so the ranch
  reserve may be understated. The Companion cell is a lower bound for the reason given above.
- **Table A's steps do not commute exactly.** Changing the inputs in another order gives slightly
  different multipliers for each step. Their product is fixed.
- **Step 3 uses a simple carry.** Doc 26 charges capital times rate times time. Doc 35's closed
  form divides by a small correction. At 31.6 days the two differ by under 1% of the load (4.71%
  against 4.67% on the ranch puts).
- **Doc 26's wet-side books were not walked.** The bridge covers the ranch-puts book, which is the
  one behind the "12%" in its headline.

## Reproduce

```bash
.venv/bin/python scripts/run_capital_reconciliation.py     # about 5 s, committed data only
.venv/bin/python -m pytest tests/test_capital_reconciliation.py
```

The script stops with an error if its first row is not doc 35's published figure or its last row
is not doc 26's. It writes `data/processed/capital_reconciliation_{bridge,grid,profile}.csv` and
the AUTO block above.
