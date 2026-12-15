# Final-report source guide

**Updated December 14, 2026.** This is the reading path for the ECE473 RainCheck
final report. It distinguishes its findings from earlier milestones and drafts.

## Manuscript and research versions

The submission manuscript is being finalized in Overleaf. The repository's
[older paper source and PDF](https://github.com/Belugaluga2/ECE473-Project/tree/efe6652f6527006a77030754f40067ee3b73fddd/docs/final)
are a December 2 team working draft, with a different structure and figures.
They should not be treated as the final submitted report.

Most final-report evidence is in research snapshot
[`efe6652`](https://github.com/Belugaluga2/ECE473-Project/tree/efe6652f6527006a77030754f40067ee3b73fddd), the head of `research/kalshi-cover`
when this guide was checked. It builds on [PR 13](https://github.com/Belugaluga2/ECE473-Project/pull/13);
its Cover follow-up is [PR 14](https://github.com/Belugaluga2/ECE473-Project/pull/14). These research changes are not
yet merged into `main`. The finer-strike comparison uses the separate
[`4f786c0` snapshot](https://github.com/Belugaluga2/ECE473-Project/tree/4f786c0ba5d2066e436a7bd86addbb6bebd0c490).

In the paper's bibliography, **study** or **doc** followed by a number means the
numbered Markdown analysis or research note, not the bibliography reference number.
Each linked note explains its assumptions and points to its calculations.

## Main findings and their evidence

All script and data links below point to the research version that contains them.
Numbers are rounded as in the report. Separate rows can use different samples
and evaluation methods; their HE values are not one continuous experiment.

| Report finding | Analysis and method | Script and saved results |
|---|---|---|
| Example farms: 11 constructed hay/grazing profiles, not surveyed farmers | [Study 04](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/research/04_representative_farms.md) | [Profile definitions](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/scenarios/farms.yaml) |
| H1 cost: $109 per $100 expected payout for the modeled Kalshi portfolio; $61 producer-paid PRF premium after subsidy, $128 before subsidy | [Study 09](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/09_payout_comparison.md) | [Script](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/scripts/run_payout_comparison.py); [Farm summaries](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/payout_comparison_summary.csv) |
| H1 fit: median HE 0.37 across 11 profiles, leaving each evaluated year out of fitting | [Study 15](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/15_hedge_optimizer.md) | [Script](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/scripts/run_optimizer.py); [Optimizer summary](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/m2_optimizer_summary.csv) |
| Finer thresholds: interval-level HE improves from 0.36 to 0.45 with hypothetical third-inch thresholds and sufficient volume | [Study 28, Table A-farm](https://github.com/Belugaluga2/ECE473-Project/blob/4f786c0ba5d2066e436a7bd86addbb6bebd0c490/docs/analysis/28_exotic_payouts_viability.md) | [Script at the same snapshot](https://github.com/Belugaluga2/ECE473-Project/blob/4f786c0ba5d2066e436a7bd86addbb6bebd0c490/scripts/run_exotic_payouts.py) |
| Companion holdout: median HE 0.61 versus 0.23 over 2001–2025, among ten profiles with qualifying open months | [Study 21](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/21_prf_companion.md) | [Holdout script](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/scripts/run_companion_holdout.py); [Holdout results](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/m2_companion_holdout.csv) |
| Companion capacity: median HE 0.67 to 0.18 in a separate test of nine recommended portfolios using saved November 2 books | [Study 22](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/22_making_it_better.md) | [Script](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/scripts/run_companion_improve.py); [Liquidity results](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/m2_improve_liquidity.csv) |
| H2 severe drought: proposed farm-grid digital exceeds PRF in nine of 12 severe farm-years, within 2% in a tenth; listed airport replication exceeds PRF in none | [Study 30](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/30_matched_premium_drought.md) | [Script](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/scripts/run_matched_premium.py); [Yearly outputs](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/maya_matched_premium_years.csv); [Run specification](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/maya_matched_premium_method.json) |
| Local measurement: common monthly sample HE 0.47 airport / 0.71 near-farm MRMS; separately fitted site scales give 0.58 / 0.73 | [Study 40](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/40_point_settled_rain_contracts.md) | [Script](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/scripts/run_mrms_basis.py); [568 site-months](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/mrms_basis_monthly.csv); [Scores](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/mrms_basis_scores.csv) |
| App: compares payout designs, estimated costs, and proposed replication orders | [Study 24](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/24_contract_design.md) | [Designer](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/src/agri_hedge/design.py); [Advisor](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/src/agri_hedge/advisor.py) |
| Capital: 0.6–1.6% of expected payout for monthly Companion funding versus 3.9–9.3% at PRF sign-up, at assumed 8–15% required returns and 3.5% interest credit | [Study 35](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/research/35_cost_of_capital.md); [Study 38 reconciliation](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/38_capital_cost_reconciliation.md) | [Capital script](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/scripts/run_cost_of_capital.py); [Saved scenarios](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/cost_of_capital_project.csv) |
| Urban contrast: New York rain-day diner effect −4.7%; idealized retrospective daily rain hedge HE 0.063 | [Study 37](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/37_nyc_weather_activity.md); [Study 39 verification and qualifications](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/39_fact_check_docs_35_37.md) | [Script](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/scripts/run_nyc_weather_activity.py); [Effects](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/nyc_effects.csv); [Hedge results](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/nyc_hedge_daily.csv) |
| Zambia pilot: linear/exponential targets pay in the selected 2024 index, deeper triggers do not; results vary by rainfall dataset | [Study 31](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/31_chipata_index_feasibility.md) | [Script](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/scripts/run_chipata_pilot.py); [Payout replay](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/data/processed/maya_chipata_payout_replay.csv) |

### Finding the 12 severe cases in the yearly output

In `maya_matched_premium_years.csv`, filter to `evaluation=test`,
`price_scenario=central`, `depth=unlimited`, `severe=True`, and
`policy=tail_digital30_proposed_sum_third`. Compare `desired_target` with
`prf_reference` for the proposed farm-grid design; `payout` is the simulated
airport-contract replication and answers a different question.

These are 12 **farm-years**, spanning eight calendar years, not 12 independent
regional droughts. The digital family was an exploratory addition after earlier
design work. Its severe-case gains come with forgone payments in other conditions.

### Reading HE and the local-settlement result

HE is `1 - Var(target payment - hedge payment) / Var(target payment)`.
Higher HE means less variation in the remaining payment mismatch; it does not
measure profit, income losses reimbursed, or a constant payment shortfall.

The local-settlement experiment keeps a monthly linear PRF-style rule fixed and
changes the rainfall source. It uses eight sites over November 2020–September
2026, not the H2 digital comparison's historical sample. It tests a possible
monthly product, not completed Cover purchases. See
[study 41](https://github.com/Belugaluga2/ECE473-Project/blob/efe6652f6527006a77030754f40067ee3b73fddd/docs/analysis/41_kalshi_cover.md),
[Kalshi's weather RFQ documentation](https://docs.kalshi.com/getting_started/weather_rfqs),
and [live window availability](https://api.elections.kalshi.com/trade-api/v2/weather_point_markets/availability).
The 24-hour window limit was checked December 14, 2026; a full local fall-back
day can be longer.

## External facts used by the final report

- **2025 PRF acreage:** 313,885,495 acres, rounded to 314 million, in the
  [USDA RMA July 20, 2026 report, page 111](https://public-rma.fpac.usda.gov/ReportShare/Extranet/SOB/WeeklyReports/20260720/cropst2025.pdf#page=111).
  This is a dated published total. Earlier repository drafts use a different
  Summary of Business extract; do not silently replace their saved data.
- **Existing programs in Zambia:** the
  [WFP evaluation of the Rural Resilience Initiative, 2014–2025](https://www.wfp.org/publications/zambia-evaluation-wfps-rural-risk-resilience-initiative-2014-2025)
  provides context. The pilot does not assume Zambia lacks crop insurance.
- **Informal farmer feedback:** reported conversations through personal contacts,
  not a representative survey or quantified willingness-to-pay estimate.

## Reproduction and preservation

Use the project setup in the [README](../README.md) in a separate checkout of the
linked research commit. Use the script from the same commit as its saved data;
the finer-strike snapshot has a different `run_exotic_payouts.py` from `main`.
Most studies can inspect saved outputs offline. Full urban reproduction also
requires downloading activity data that are not redistributed in the repository.

Scripts can overwrite generated CSVs, figures, and AUTO tables. Run them in
a separate checkout if only reviewing the submission. Analysis notes and
saved inputs remain the research record; this guide does not change their
methods, numbers, authorship, or historical attribution.
