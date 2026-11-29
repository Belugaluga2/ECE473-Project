"""What full collateral costs: the capital load in Kalshi rain cover (research note, no doc yet).

Run from the repo root:   python scripts/run_cost_of_capital.py
    [--kalshi-rate 0.035] [--tbill-rate 0.0405]
    [--spreads 0.005,0.02,0.045,0.065,0.115 | --hurdles 0.04,0.055,0.08,0.10,0.15]
    [--months 1,2,3,6,12,13] [--probs ...] [--capital-fractions 0.1,0.25,0.5]
    [--lockup-days 31] [--interest-base market|cost|notional|none] [--kalshi-rate-range 0.0325,0.0405]
    [--grid-only]

Question. Every Kalshi contract is fully collateralized: the two sides of "rain above X inches"
together post $1 until it settles. Whoever sells drought cover there (long YES: it keeps its money
unless the month is dry) has its cash locked, earns Kalshi's interest on it, and wants its own hurdle
return. How much extra premium does that take, net of the interest? The script keeps the rates as
flags so outside findings (Kalshi's current rate, insurers' hurdle rates) can be plugged in.

Who is costed (see the notes file for the reasoning and the checks):

  role 1  a farmer who buys cover directly (long NO) prepays the price: `pricing.capital_cost`, shown
          for comparison only.
  role 2  an insurer that sells cover and buys the replicating contracts. If the farmer pays up front
          the premium funds the hedge, so its own locked money is (a) capital against an unhedged
          residual (docs 23-24 "issuer capital": the 95th percentile shortfall of a farm-settled
          product) and (b) the premium it advances if the farmer is billed later (PRF bills Sep 1).
          The price it pays for the hedge already contains role 3's load.
  role 3  the underwriter on the other side (long YES). Per $1 of cover that pays with probability p
          it posts C = 1 - q (q = the NO price = the premium), gets $1 back with probability 1 - p,
          earns the Kalshi rate r_K and wants a hurdle r_h on C for T years. If the interest accrued
          on the cash posted:

              (1 - p) + r_K T C = C (1 + r_h T)   =>   q = (p + sT) / (1 + sT),   s = r_h - r_K
              load = q - p = (1 - p) sT / (1 + sT)            (dollars per $1 of cover)
              load / p     = ((1 - p) / p) sT / (1 + sT)      (share of the fair premium)

          Kalshi accrues it on cash plus positions marked at the last traded price. A mark that
          drifts in expectation from the entry price 1 - q to the fair value 1 - p gives the base
          case used here, load = (1 - p) sT / (1 + sT + r_K T / 2), at most 2% below the line above.
          An account that earns no interest (institutional and market-maker accounts are not
          confirmed to) has s = r_h; every table carries that case too. For a ladder of NO contracts
          (every project hedge) the loads add up: (limit - fair premium) x the same factor.
  fractional capital  a conventional insurer that holds capital k x limit and wants r_h on it, or a
          Kalshi member if the margin framework filed 2026-09-22 is approved (not confirmed): load
          = k sT per $1 of limit, k sT / p of the fair premium. Full collateral is the k = 1 - q
          case, with no credit for spreading risk over cities or months.

Parts: A formula checks (algebra-free cash flows, a simulation, compounding, the interest base);
B the generic grid; C lock-up days observed in the saved market list; D the PRF Companion hedges of
the 11 farms (rebuilt with the package; they reproduce m2_companion_farms.csv), the Dallas November
term sheets of docs 23-24; E the nine companions as one book: collateral by month, the 1951-2025
aggregate loss, what a conventional insurer would hold, sign-up on PRF's sales closing date versus
rolling month by month; F netting on one ladder, early close, role 2, and the costs docs 09 and 21
already measured.

Outputs (data/processed): cost_of_capital_grid.csv, cost_of_capital_project.csv,
cost_of_capital_companion_legs.csv, cost_of_capital_book_years.csv. Prints markdown tables. Touches
no doc. No network. Runs in under a minute.
"""
from __future__ import annotations

import argparse
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from scipy.optimize import brentq
from scipy.stats import norm

from agri_hedge import design as dg
from agri_hedge import hedge_builder as hb
from agri_hedge import optimizer as op
from agri_hedge import platform as pf
from agri_hedge.config import PROCESSED
from agri_hedge.pricing import (DEFAULT_LOCKUP_DAYS, DEFAULT_TBILL_RATE, KALSHI_APY, SPREAD_HIGH, SPREAD_LOW,
                                capital_cost, taker_fee)

SPREADS = (0.005, 0.02, 0.045, 0.065, 0.115)      # hurdle minus the Kalshi rate
MONTHS = (1, 2, 3, 6, 12, 13)
PROBS = (0.02, 0.05, 0.10, 0.20, 0.30, 0.50, 0.70)
CAPITAL_FRACTIONS = (0.10, 0.25, 0.50)
INTEREST_BASES = ("market", "cost", "notional", "none")
BASE_LABEL = {"market": "cash plus positions marked at last trade (Kalshi's rule; base case)",
              "cost": "cash posted at the trade",
              "notional": "the full $1 behind the contract (upper bound)",
              "none": "nothing (account not confirmed to earn it)"}
KALSHI_RATE_RANGE = (0.0325, 0.0405)               # lowest and highest rate Kalshi has paid since October 2024
ALPHAS = (0.95, 0.995)                             # 1-in-20 and 1-in-200 annual aggregate loss
EARLY_CLOSE_STATIONS = ("DFW", "DEN", "ORD")       # older cohort: "closes early if the event occurs" (doc 05)
EARLY_CLOSE_LAG_DAYS = 1.0                         # DFW Oct 2026 strikes 1-3 settled 1.3 days after listing
MONTH_ABBR = hb.MONTH_ABBR


# ---------------------------------------------------------------------------------------------
# The formulas
# ---------------------------------------------------------------------------------------------

def breakeven_no_price(p, t_years: float, hurdle: float, kalshi_rate: float = KALSHI_APY, base: str = "market",
                       floor: bool = True):
    """NO price q (premium per $1 of cover) at which the long-YES side earns `hurdle` on its collateral.

    p: probability the cover pays (the NO wins). The underwriter posts 1 - q for `t_years`, gets $1
    back with probability 1 - p, and is credited Kalshi's rate on `base`:
      market    cash plus the position marked at the last traded price, which is Kalshi's rule (base
                case); the mark is taken to drift in expectation from the entry price 1 - q to the
                fair value 1 - p. If it stayed at the entry price in expectation this would be `cost`
      cost      the cash it posted, 1 - q
      notional  the whole $1 behind the contract (an upper bound on how generous the rule could be)
      none      nothing (institutional and market-maker accounts are not confirmed to earn it)
    Simple interest. With `floor` a hurdle below the credited rate gives no negative load: the price is
    floored at p, as `pricing.capital_cost` floors the buyer's cost at zero.
    """
    p = np.asarray(p, dtype=float)
    h = hurdle * t_years
    a = 0.0 if base == "none" else kalshi_rate * t_years
    if base in ("cost", "none"):
        s = h - a
        q = (p + s) / (1.0 + s)
    elif base == "market":
        q = (p * (1.0 + a / 2.0) + h - a) / (1.0 + h - a / 2.0)
    elif base == "notional":
        q = (p + h - a) / (1.0 + h)
    else:
        raise ValueError(f"interest base must be one of {INTEREST_BASES}")
    return np.maximum(q, p) if floor else q


def kalshi_load(p, t_years: float, hurdle: float, kalshi_rate: float = KALSHI_APY, base: str = "market"):
    """Extra premium per $1 of cover the underwriter needs: break-even NO price minus p."""
    return breakeven_no_price(p, t_years, hurdle, kalshi_rate, base) - np.asarray(p, dtype=float)


def insurer_load(k, t_years: float, spread: float):
    """Capital k per $1 of limit (an insurer, or margin if approved): load per $1 of limit, end-of-period dollars."""
    return np.asarray(k, dtype=float) * max(spread, 0.0) * t_years


def underwriter_return(q: float, p: float, t_years: float, kalshi_rate: float, base: str = "cost") -> float:
    """Expected simple annual return on the cash a long-YES holder posts, from the cash flows alone.

    Used only to check `breakeven_no_price`: no algebra is shared with it.
    """
    cash = 1.0 - q                                             # posted at the trade per $1 of cover
    on = {"cost": cash, "market": 0.5 * ((1.0 - q) + (1.0 - p)), "notional": 1.0, "none": 0.0}[base]
    expected_end = (1.0 - p) * 1.0 + kalshi_rate * t_years * on    # $1 back unless the drought cover pays
    return (expected_end / cash - 1.0) / t_years


def simulate_marked_underwriter(q: float, p: float, days: int, kalshi_rate: float, n: int, rng) -> dict:
    """Daily ledger of a long-YES position whose interest accrues on its mark, as Kalshi's rule says.

    The fair value of the YES follows a martingale: a random walk Z decides the month (YES wins if Z
    ends above a threshold set so that this has probability 1 - p) and each day's fair value is the
    chance of that given Z so far. The traded mark is the fair value scaled down by the share of the
    load not yet earned, so it starts at the entry price 1 - q and ends at the outcome. Interest is
    credited every day on the mark, so the base shrinks on the paths where the cover is heading to pay.

    Returns the mean simple annual return on the cash posted (raw, and with the payoff frequency fixed
    at its expectation 1 - p to remove sampling noise), their standard errors, and the average mark on
    the paths where the cover pays and where it does not.
    """
    cash, t_years = 1.0 - q, days / 365.0
    held_back = (q - p) / (1.0 - p)                # share of the fair value that is load at entry
    c = np.sqrt(days) * norm.ppf(p)
    z, interest, mark_sum = np.zeros(n), np.zeros(n), np.zeros(n)
    for d in range(days):
        fair = norm.cdf((z - c) / np.sqrt(days - d))
        mark = fair * (1.0 - held_back * (1.0 - d / days))
        interest += kalshi_rate / 365.0 * mark
        mark_sum += mark
        z += rng.standard_normal(n)
    back = z > c                                    # the YES wins: the cover does not pay
    raw = ((back + interest) / cash - 1.0) / t_years
    fixed = (((1.0 - p) + interest) / cash - 1.0) / t_years
    return {"raw": float(raw.mean()), "raw_se": float(raw.std(ddof=1) / np.sqrt(n)),
            "fixed": float(fixed.mean()), "fixed_se": float(fixed.std(ddof=1) / np.sqrt(n)),
            "mark_pays": float(mark_sum[~back].mean() / days), "mark_not": float(mark_sum[back].mean() / days)}


def early_close_collateral(p: float, t_full: float, tau_win, hurdle: float, kalshi_rate: float) -> float:
    """Break-even collateral 1 - q when a YES settles early, the day the threshold is crossed.

    The long-YES holder gets its $1 at time tau (years) in the years the month crosses the strike and
    waits until t_full otherwise. Zero net present value at the hurdle rate (simple discounting):
        -C + (1 - p) E[(1 + r_K tau C) / (1 + r_h tau)] + p r_K t C / (1 + r_h t) = 0.
    With tau = t_full in every year this is `breakeven_no_price` (interest on cost).
    """
    tau = np.asarray(tau_win, dtype=float)
    if len(tau) == 0:
        return 0.0
    num = (1.0 - p) * float(np.mean(1.0 / (1.0 + hurdle * tau)))
    den = (1.0 - (1.0 - p) * kalshi_rate * float(np.mean(tau / (1.0 + hurdle * tau)))
           - p * kalshi_rate * t_full / (1.0 + hurdle * t_full))
    return num / den


# ---------------------------------------------------------------------------------------------
# A. Checks
# ---------------------------------------------------------------------------------------------

def check_formula(a, rng) -> list[str]:
    out = ["### A. Is the formula right?", ""]
    worst = 0.0
    for base in INTEREST_BASES:
        for p in a.probs:
            for m in a.months:
                for hurdle in a.hurdles:
                    t = m / 12.0
                    q_num = brentq(lambda q: underwriter_return(q, p, t, a.kalshi_rate, base) - hurdle, 0.0, 1.0 - 1e-12,
                                   xtol=1e-15, rtol=1e-14)
                    q_cf = float(breakeven_no_price(p, t, hurdle, a.kalshi_rate, base, floor=False))
                    worst = max(worst, abs(q_num - q_cf))
    if worst > 1e-9:
        raise AssertionError(f"closed form and cash-flow root search disagree by {worst}")
    out += [f"1. **Cash flows, no algebra.** For every cell of the grid and each interest base, the NO price at which the "
            f"expected return on the posted cash equals the hurdle was found by root search on the cash flows "
            f"(`underwriter_return`). Largest difference from the closed form: {worst:.1e} per $1 of cover.", "",
            "2. **Simulation of Kalshi's accrual rule.** A daily ledger: the position is marked each day at a simulated "
            "traded price, interest accrues on that mark, and $1 comes back unless the cover pays "
            f"({a.n_mc:,} paths each; `simulate_marked_underwriter`). Return on the cash posted at the base-case "
            "closed-form price. 'Payoff fixed' replaces the simulated payoff frequency by 1 - p, which removes the "
            "sampling noise of the outcome and leaves only the interest to be checked:", "",
            "| p | Days | Hurdle | Closed-form NO price | Simulated return, raw (s.e.) | Simulated return, payoff fixed (s.e.) "
            "| Hurdle inside 2 s.e. | Average mark: cover pays / does not |", "|---|---|---|---|---|---|---|---|"]
    for p, m, hurdle in ((0.10, 1, a.hurdles[2]), (0.10, 13, a.hurdles[2]), (0.30, 1, a.hurdles[-1]),
                         (0.30, 13, a.hurdles[-1]), (0.05, 6, a.hurdles[3])):
        days = int(round(365.0 * m / 12.0))
        q = float(breakeven_no_price(p, days / 365.0, hurdle, a.kalshi_rate, "market"))
        r = simulate_marked_underwriter(q, p, days, a.kalshi_rate, a.n_mc, rng)
        out.append(f"| {p:.2f} | {days} | {_pct(hurdle)} | {q:.5f} | {_pct(r['raw'], 2)} ({_pct(r['raw_se'], 2)}) "
                   f"| {_pct(r['fixed'], 3)} ({_pct(r['fixed_se'], 3)}) "
                   f"| {'yes' if abs(r['fixed'] - hurdle) <= 2.0 * r['fixed_se'] else 'NO'} "
                   f"| {r['mark_pays']:.2f} / {r['mark_not']:.2f} |")
    gaps, marks = [], []
    for m in a.months:
        for hurdle in a.hurdles:
            t = m / 12.0
            simple = float(kalshi_load(0.1, t, hurdle, a.kalshi_rate, "cost"))
            if simple > 0:
                g = (1.0 + hurdle) ** t - (1.0 + a.kalshi_rate) ** t      # both rates as effective annual yields
                gaps.append((0.9 * g / (1.0 + g) / simple - 1.0, m, hurdle))    # the ratio does not depend on p
                marks.append(float(kalshi_load(0.1, t, hurdle, a.kalshi_rate, "market")) / simple - 1.0)
    lo, hi = min(gaps), max(gaps)
    out += ["", "The interest base shrinks when the cover is heading to pay (last column), but the expected return still "
            "meets the hurdle: only the expected mark matters to a seller priced on expected return.", "",
            "3. **Mark or cost.** If the mark stays at the entry price in expectation, interest on the mark is interest "
            "on the cash posted, load = (1 - p) sT / (1 + sT). If it drifts up to fair value as the load is earned (the "
            f"base case), the divisor gains r_K T / 2. The two differ by at most {_pct(max(abs(x) for x in marks))} of the "
            "load anywhere on the grid, so which reading holds does not matter. A stale last trade on a thin rain market "
            "can move the base either way.", "",
            "4. **Compounding.** The closed form reads both rates as simple annual rates. Reading them as effective "
            f"annual yields, sT becomes (1 + r_h)^T - (1 + r_K)^T and the load changes by {_pct(lo[0])} "
            f"(holding {lo[1]:g} mo, hurdle {_pct(lo[2])}) to {hi[0]:+.1%} (holding {hi[1]:g} mo, hurdle {_pct(hi[2])}) of itself: "
            "a quoting convention, not a modelling error, but it matters most at short lock-ups and high hurdles.", ""]
    h, p = a.hurdles[2], 0.10
    out += [f"**What the interest is paid on.** Load as a share of the fair premium, p = {p:.2f}, hurdle {_pct(h)}:", "",
            "| Interest credited on | " + " | ".join(f"{m:g} mo" for m in a.months) + " |",
            "|---|" + "---|" * len(a.months)]
    for base in INTEREST_BASES:
        out.append(f"| {BASE_LABEL[base]} | " + " | ".join(
            _pct(float(kalshi_load(p, m / 12.0, h, a.kalshi_rate, base)) / p, 2) for m in a.months) + " |")
    k = np.array([2865.0, 858.0, 4.0])
    pk = np.array([0.2571, 0.5429, 0.6286])
    t, sp = 31.0 / 365.0, a.spreads[2]
    lhs = float((k * kalshi_load(pk, t, a.kalshi_rate + sp, a.kalshi_rate, "market")).sum())
    rhs = float((k.sum() - (k * pk).sum()) * sp * t / (1.0 + sp * t + a.kalshi_rate * t / 2.0))
    if abs(lhs - rhs) > 1e-9:
        raise AssertionError("ladder identity failed")
    out += ["", "**Ladders.** Leg-by-leg loads sum to (limit - fair premium) x sT / (1 + sT + r_K T / 2): "
            f"{lhs:.4f} against {rhs:.4f} dollars for a three-strike NO ladder (checked in code).", ""]
    c_early = early_close_collateral(0.25, t, [t], a.hurdles[2], a.kalshi_rate)
    c_main = 1.0 - float(breakeven_no_price(0.25, t, a.hurdles[2], a.kalshi_rate, "cost"))
    if abs(c_early - c_main) > 1e-12:
        raise AssertionError("early-close formula does not reduce to the main one")
    out += ["**Early close.** The early-settlement variant used in F1 (interest on the cash posted) gives the same "
            f"collateral as the cost formula when nothing settles early ({c_early:.6f} against {c_main:.6f} per $1; "
            "checked in code).", ""]
    return out


# ---------------------------------------------------------------------------------------------
# B. The generic grid
# ---------------------------------------------------------------------------------------------

def generic_grid(a) -> pd.DataFrame:
    rows = []
    full = "full collateral (the rule today)"
    frac = "insurer, or Kalshi margin if the 2026-09-22 filing is approved"
    for s, hurdle in zip(a.spreads, a.hurdles):
        for m in a.months:
            t = m / 12.0
            for p in a.probs:
                q = float(breakeven_no_price(p, t, hurdle, a.kalshi_rate, a.interest_base))
                q0 = float(breakeven_no_price(p, t, hurdle, a.kalshi_rate, "none"))
                rows.append({"role": "kalshi_underwriter", "reading": full, "capital_fraction_k": np.nan,
                             "payout_prob_p": p, "months": m, "t_years": t, "spread": s, "hurdle": hurdle,
                             "hurdle_if_capital_earns_tbill": np.nan, "interest_base": a.interest_base,
                             "capital_per_dollar_cover": 1.0 - q, "breakeven_no_price": q,
                             "load_cents_per_dollar_cover": 100.0 * (q - p), "load_pct_of_fair_premium": 100.0 * (q - p) / p,
                             "load_cents_no_interest": 100.0 * (q0 - p), "load_pct_no_interest": 100.0 * (q0 - p) / p})
                for k in a.capital_fractions:
                    ld, ld0 = float(insurer_load(k, t, s)), float(insurer_load(k, t, hurdle))
                    rows.append({"role": "fractional_capital", "reading": frac, "capital_fraction_k": k,
                                 "payout_prob_p": p, "months": m, "t_years": t, "spread": s, "hurdle": hurdle,
                                 "hurdle_if_capital_earns_tbill": a.tbill_rate + s, "interest_base": "n/a",
                                 "capital_per_dollar_cover": k, "breakeven_no_price": np.nan,
                                 "load_cents_per_dollar_cover": 100.0 * ld, "load_pct_of_fair_premium": 100.0 * ld / p,
                                 "load_cents_no_interest": 100.0 * ld0, "load_pct_no_interest": 100.0 * ld0 / p})
    return pd.DataFrame(rows)


def grid_tables(g: pd.DataFrame, a) -> list[str]:
    out = ["### B. Generic grid", "",
           f"Spread s = hurdle minus the rate credited on collateral. With Kalshi's rate at {_pct(a.kalshi_rate, 2)} the "
           "spreads below are hurdles of " + ", ".join(_pct(h) for h in a.hurdles)
           + f" (the 3-month T-bill is {_pct(a.tbill_rate, 2)}, a spread of {_pct(a.tbill_rate - a.kalshi_rate, 2)}). "
           "Each cell: load as a percent of the fair premium (cents per $1 of cover) with Kalshi's interest; then the "
           "percent if the account earns no interest.", ""]
    ku = g[g["role"] == "kalshi_underwriter"]
    for s, hurdle in zip(a.spreads, a.hurdles):
        d = ku[np.isclose(ku["spread"], s)]
        out += [f"**Role 3, Kalshi underwriter (long YES, full collateral), s = {_pct(s)} (hurdle {_pct(hurdle)})**", "",
                "| p | " + " | ".join(f"{m:g} mo" for m in a.months) + " |", "|---|" + "---|" * len(a.months)]
        for p in a.probs:
            r = d[np.isclose(d["payout_prob_p"], p)].set_index("months")
            out.append(f"| {p:.2f} | " + " | ".join(
                f"{r.loc[m, 'load_pct_of_fair_premium']:.1f}% ({r.loc[m, 'load_cents_per_dollar_cover']:.2f}c); "
                f"{r.loc[m, 'load_pct_no_interest']:.1f}%" for m in a.months) + " |")
        out.append("")
    fr = g[g["role"] == "fractional_capital"]
    out += ["**Fractional capital k x limit: cents per $1 of cover (the same at every p).** A conventional insurer, or a "
            "Kalshi member if the margin framework filed 2026-09-22 is approved (not confirmed). Each cell: capital that "
            "earns the credited rate; capital that earns nothing.", "",
            "| k | s | " + " | ".join(f"{m:g} mo" for m in a.months) + " |", "|---|---|" + "---|" * len(a.months)]
    for k in a.capital_fractions:
        for s in a.spreads:
            d = fr[np.isclose(fr["capital_fraction_k"], k) & np.isclose(fr["spread"], s)
                   & np.isclose(fr["payout_prob_p"], a.probs[0])].set_index("months")
            out.append(f"| {k:.2f} | {_pct(s)} | " + " | ".join(
                f"{d.loc[m, 'load_cents_per_dollar_cover']:.2f}c; {d.loc[m, 'load_cents_no_interest']:.2f}c"
                for m in a.months) + " |")
    s = a.spreads[2]
    ks = " / ".join(f"{k:.2f}" for k in a.capital_fractions)
    out += ["", f"**Fractional capital against full collateral: percent of the fair premium at s = {_pct(s)}, for k = {ks}, "
            "then the Kalshi underwriter**", "",
            "| p | " + " | ".join(f"{m:g} mo: each k; full collateral" for m in a.months) + " |",
            "|---|" + "---|" * len(a.months)]
    for p in a.probs:
        cells = []
        for m in a.months:
            d = fr[np.isclose(fr["spread"], s) & np.isclose(fr["payout_prob_p"], p) & (fr["months"] == m)]
            kk = ku[np.isclose(ku["spread"], s) & np.isclose(ku["payout_prob_p"], p) & (ku["months"] == m)]
            cells.append(" / ".join(f"{v:.1f}" for v in d.sort_values("capital_fraction_k")["load_pct_of_fair_premium"])
                         + f"; {kk['load_pct_of_fair_premium'].iloc[0]:.1f}")
        out.append(f"| {p:.2f} | " + " | ".join(cells) + " |")
    out += ["", "Full collateral is the k = 1 - q row of the fractional table: about (1 - p) / (1 + sT). Read as margin, k "
            "would be capped there, so the k figures above the full-collateral one (p of 0.50 and 0.70) apply to an "
            "insurer only. The whole grid, every k at every spread with and without interest, is in "
            "`cost_of_capital_grid.csv`.", ""]
    return out


# ---------------------------------------------------------------------------------------------
# C. Lock-up days observed
# ---------------------------------------------------------------------------------------------

def observed_lockup() -> dict:
    """Listing-to-settlement days of finalized single-month rain markets (kalshi_rain_markets.parquet)."""
    m = pd.read_parquet(PROCESSED / "kalshi_rain_markets.parquet")
    m = m[m["is_single_month"]].copy()
    for c in ("open_time", "close_time", "settlement_ts", "expected_expiration_time"):
        m[c] = pd.to_datetime(m[c], utc=True, errors="coerce")
    # last trading time is 11:59 PM ET on the last day of the month: about 05:00 UTC the next day
    m["month_end"] = pd.to_datetime(m["period_end"]).dt.tz_localize("UTC") + pd.Timedelta(days=1, hours=5)
    m["month_start"] = pd.to_datetime(m["period_start"]).dt.tz_localize("UTC") + pd.Timedelta(hours=5)
    fin = m[(m["status"] == "finalized") & m["settlement_ts"].notna()].copy()
    fin["days"] = (fin["settlement_ts"] - fin["open_time"]).dt.total_seconds() / 86400.0
    fin["lag"] = (fin["settlement_ts"] - fin["month_end"]).dt.total_seconds() / 86400.0
    fin["lead"] = (fin["month_start"] - fin["open_time"]).dt.total_seconds() / 86400.0
    fin["early"] = fin["settlement_ts"] < fin["month_end"] - pd.Timedelta(days=1)
    full = fin[~fin["early"]]
    act = m[(m["status"] == "active") & m["expected_expiration_time"].notna()].copy()
    act["days"] = (act["expected_expiration_time"] - act["open_time"]).dt.total_seconds() / 86400.0
    by_series = (act[act["contract_month"] == act["contract_month"].mode().iloc[0]]
                 .groupby("series_ticker")["days"].median())
    study = {}
    for site, series in (("DFW", "KXRAINDALM"), ("DEN", "KXRAINDENM"), ("ORD", "KXRAINCHIM")):
        d = full[full["series_ticker"] == series]["days"]
        study[site] = {"n": int(len(d)), "median": float(d.median())}
    yes = fin[fin["result"] == "yes"]
    last = fin["contract_month"].max()          # the month in progress at the pull: finalized only if closed early
    return {"n_finalized": int(len(fin)), "n_full": int(len(full)), "n_early": int(fin["early"].sum()),
            "last_month": str(last), "n_early_last_month": int((fin["early"] & (fin["contract_month"] == last)).sum()),
            "n_yes_before_last": int((yes["contract_month"] != last).sum()),
            "early_share_of_yes": float(yes["early"].mean()), "n_yes": int(len(yes)),
            "median_days": float(full["days"].median()), "p25": float(full["days"].quantile(0.25)),
            "p75": float(full["days"].quantile(0.75)), "median_days_all": float(fin["days"].median()),
            "median_early_days": float(fin[fin["early"]]["days"].median()) if fin["early"].any() else np.nan,
            "settle_lag": float(full["lag"].median()), "lead": float(full["lead"].median()),
            "study": study, "listed_month": str(act["contract_month"].mode().iloc[0]),
            "listed_days_by_series": by_series.to_dict(),
            "listed_days_min": float(by_series.min()), "listed_days_max": float(by_series.max())}


def lockup_table(L: dict, a) -> list[str]:
    out = ["### C. How long the money is locked (saved market list, `kalshi_rain_markets.parquet`)", "",
           "| Quantity | Value |", "|---|---|",
           f"| Finalized single-month markets | {L['n_finalized']} ({L['n_full']} ran to month end, {L['n_early']} closed early) |",
           f"| Listing to settlement, markets that ran to month end: median (25th-75th pct) | {L['median_days']:.1f} days "
           f"({L['p25']:.1f}-{L['p75']:.1f}) |",
           f"| Same, all finalized markets | {L['median_days_all']:.1f} days |",
           f"| Listing lead before the month starts (median) | {L['lead']:.1f} days |",
           f"| Settlement after the last trading time (median) | {L['settle_lag']:.2f} days |",
           "| Listing to settlement by study series: " + " / ".join(L["study"]) + " (median) | "
           + " / ".join(f"{v['median']:.1f}" for v in L["study"].values()) + " days ("
           + " / ".join(str(v["n"]) for v in L["study"].values()) + " markets) |",
           f"| YES outcomes settled before month end, after the strike was passed | {L['n_early']} of {L['n_yes']} "
           f"({_pct(L['early_share_of_yes'])}), median {L['median_early_days']:.1f} days from listing; leaving out {L['last_month']}, "
           f"still in progress at the pull, {L['n_early'] - L['n_early_last_month']} of {L['n_yes_before_last']} "
           f"({_pct((L['n_early'] - L['n_early_last_month']) / L['n_yes_before_last'])}) |",
           f"| Ladders open in the saved pull ({L['listed_month']}): listing to expected expiration | "
           f"{L['listed_days_min']:.0f} to {L['listed_days_max']:.0f} days by series |",
           f"| `pricing.DEFAULT_LOCKUP_DAYS` | {DEFAULT_LOCKUP_DAYS} days |",
           f"| Lock-up used below for a contract bought at listing and rolled monthly | {a.lockup_days:.1f} days |", ""]
    return out


# ---------------------------------------------------------------------------------------------
# D. The project's contracts
# ---------------------------------------------------------------------------------------------

def rebuild_companion() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """The recommended PRF Companion hedge of each farm, leg by leg (doc 21).

    The legs are not saved anywhere, so they are rebuilt with the same calls `platform.companion` makes
    for its package (model prices: fair value + 2.25 cents; the cheapest hedge with 95% of the best
    fit), using the station and recommended months saved in m2_companion_farms.csv. The rebuilt cost
    must equal the saved `package_cost_usd`.

    Returns (legs, farms, payoffs): one row per leg; one row per farm; years x legs dollars paid.
    """
    saved = pd.read_csv(PROCESSED / "m2_companion_farms.csv")
    hold = pd.read_csv(PROCESSED / "m2_companion_holdout.csv").set_index("farm_id")
    reqs = {F["farm_id"]: F for F in hb.load_farm_requests()}
    series_of = hb.station_table().set_index("station_key")["series_ticker"]
    legs, farms, pay = [], [], {}
    for _, r in saved.iterrows():
        rec = [m.strip() for m in str(r["recommended"]).split(",")] if isinstance(r["recommended"], str) else []
        rec = [m for m in rec if m]
        row = {"farm_id": r["farm_id"], "station": r["station"], "months": ", ".join(rec),
               "he_loyo": r["package_he_oos"], "he_holdout_2001_2025": hold["companion_he_2001_2025"].get(r["farm_id"]),
               "package_cost_usd": r["package_cost_usd"]}
        if not rec:
            farms.append(row)
            continue
        F = reqs[r["farm_id"]]
        f = F["farm"]
        gap = F["protection"] / 6.0                              # platform.companion's default cover per month
        req = hb.CoverageRequest(float(f["lat"]), float(f["lon"]),
                                 [hb.window_from_label(m, 1.0 / len(rec)) for m in rec],
                                 float(f["coverage_level"]), gap * len(rec), station_key=r["station"])
        p = hb.build_problem(req)
        tr = op.model_tranches(p.q, pf.HALF_SPREAD)
        ok = p.ok
        X, y = p.X[ok], p.target[ok]
        fr = op.efficient_frontier(X, y, tr, n_points=13, scale=req.protection, q=p.q)
        sol = op.solve_budget(X, y, tr, op.knee_budget(fr, pf.KNEE_SHARE), req.protection)
        if abs(sol.cost - float(r["package_cost_usd"])) > 0.05:
            raise AssertionError(f"{r['farm_id']}: rebuilt cost {sol.cost:.2f} != saved {r['package_cost_usd']:.2f}")
        row.update({"gap_cover_per_month_usd": gap, "years": int(ok.sum())})
        for j, (m, k) in enumerate(p.legs):
            n = float(sol.leg_contracts[j])
            if n <= 1e-6:
                continue
            q = float(p.q[j])
            price = float(np.clip(q + pf.HALF_SPREAD, 0.01, 0.99))
            key = f"{r['farm_id']}|{m}|{k:g}"
            pay[key] = pd.Series(n * p.X[:, j], index=p.years)
            legs.append({"leg": key, "farm_id": r["farm_id"], "station": r["station"],
                         "series": series_of[r["station"]], "month": int(m), "month_name": MONTH_ABBR[m - 1],
                         "strike_in": float(k), "contracts": n, "fair_no_prob": q, "model_price": price,
                         "limit_usd": n, "fair_premium_usd": n * q, "model_premium_usd": n * price,
                         "underwriter_collateral_fair_usd": n * (1.0 - q),
                         "underwriter_collateral_model_price_usd": n * (1.0 - price),
                         "years_paid_1951_2025": int(np.nansum(p.X[:, j])), "years_complete": int((~np.isnan(p.X[:, j])).sum())})
        farms.append(row)
    return pd.DataFrame(legs), pd.DataFrame(farms), pd.DataFrame(pay)


def signup_dates() -> dict:
    """PRF sales closing and premium billing dates for the crop year on sale (prf_rules.yaml)."""
    rules = yaml.safe_load((PROCESSED / "prf_rules.yaml").read_text(encoding="utf-8"))["dates_2027_crop_year"]
    return {"signup": date.fromisoformat(rules["sales_closing"]), "billing": date.fromisoformat(rules["premium_billing"]),
            "year": int(rules["insurance_period"][0][:4])}


def lock_days(month: int, regime: str, a, L: dict, D: dict, station: str | None = None) -> float:
    """Days from the trade to settlement for a contract on calendar `month`, by regime.

    rolling  bought when the ladder lists, at the median listing-to-settlement days observed
    listed   as the ladders open in the saved pull were listed (listing to expected expiration of
             the station's own series; longer at the older series, which list a month ahead)
    signup   bought on PRF's sales closing date for the whole following year
    """
    if regime == "rolling":
        return a.lockup_days
    if regime == "listed":
        series = hb.station_table().set_index("station_key")["series_ticker"].get(station)
        return float(L["listed_days_by_series"].get(series, L["listed_days_max"]))
    y = D["year"] + (1 if month == 12 else 0)
    settle = date(y, month % 12 + 1, 1)
    return (settle - D["signup"]).days + L["settle_lag"]


def legs_load(legs: pd.DataFrame, days, a, hurdle: float, base: str | None = None, kalshi_rate: float | None = None) -> float:
    """Dollar load of a set of NO legs: sum of contracts x (break-even price - p), `days` per leg."""
    d = np.broadcast_to(np.asarray(days, dtype=float), (len(legs),))
    rate = a.kalshi_rate if kalshi_rate is None else kalshi_rate
    tot = 0.0
    for n, p, dd in zip(legs["contracts"], legs["fair_no_prob"], d):
        tot += n * float(kalshi_load(p, dd / 365.0, hurdle, rate, base or a.interest_base))
    return tot


def ladder_load(limit: float, premium: float, days: float, a, hurdle: float, base: str | None = None) -> float:
    """Same from totals: the load is linear in p, so a ladder is one contract with p = premium / limit."""
    return limit * float(kalshi_load(premium / limit, days / 365.0, hurdle, a.kalshi_rate, base or a.interest_base))


def project_rows(item, role, regime, limit, premium, collateral, dollar_years, days, loads, a, source,
                 loads_none=None) -> list[dict]:
    """Rows of cost_of_capital_project.csv: one per spread, with the no-interest load next to the base case."""
    none = loads_none if loads_none is not None else [np.nan] * len(loads)
    return [{"item": item, "role": role, "regime": regime, "limit_usd": limit, "fair_premium_usd": premium,
             "payout_prob_or_rate_on_line": premium / limit if limit else np.nan,
             "capital_at_inception_usd": collateral, "capital_dollar_years": dollar_years, "mean_days_locked": days,
             "spread": s, "hurdle": h, "load_usd": ld, "load_pct_of_fair_premium": 100.0 * ld / premium if premium else np.nan,
             "load_usd_no_interest": l0, "load_pct_no_interest": 100.0 * l0 / premium if premium else np.nan,
             "interest_base": a.interest_base if role.startswith("kalshi") else "n/a", "source": source}
            for s, h, ld, l0 in zip(a.spreads, a.hurdles, loads, none)]


def companion_tables(legs, farms, a, L, D) -> tuple[list[str], list[dict]]:
    out = ["### D1. The PRF Companion hedges (doc 21), rebuilt leg by leg", "",
           "All legs are long NO at estimated prices (fair value from 1991-2025 station climatology plus 2.25 cents, as "
           "in doc 21's study, which priced every month by model, not from the saved November book). Limit = contracts = "
           "the most the hedge can pay. "
           "Payout probability = contract-weighted share of 1991-2025 months in which a leg pays (`fair_no_prob`). "
           f"Underwriter collateral = limit minus fair premium. Load = extra premium the long-YES side needs at "
           f"{a.lockup_days:.1f} days, as a percent of the fair premium: with Kalshi's interest; with none. HE = hedge "
           "effectiveness against the farm-grid cover, leave one year out and on the 2001-2025 holdout (doc 21; a "
           "rain-index fit, not farm income).", "",
           "| Farm | Station | Months | Legs | Limit | Fair premium | Payout prob. (range over legs) | Mean price paid | "
           "Underwriter collateral | Collateral per $1 premium | HE LOYO / holdout | "
           + " | ".join(f"Load, s = {_pct(s)}" for s in a.spreads) + f" | Load $, s = {_pct(a.spreads[2])} |",
           "|---|---|---|---|---|---|---|---|---|---|---|" + "---|" * (len(a.spreads) + 1)]
    rows = []
    src = "rebuilt legs (cost_of_capital_companion_legs.csv); months and station from m2_companion_farms.csv"
    for _, f in farms.iterrows():
        d = legs[legs["farm_id"] == f["farm_id"]] if len(legs) else legs
        if d.empty:
            out.append(f"| {f['farm_id']} | {f['station']} | none recommended | | | | | | | | | "
                       + " | ".join("" for _ in a.spreads) + " | |")
            continue
        lim, prem = d["limit_usd"].sum(), d["fair_premium_usd"].sum()
        loads = [legs_load(d, a.lockup_days, a, h) for h in a.hurdles]
        loads0 = [legs_load(d, a.lockup_days, a, h, "none") for h in a.hurdles]
        he2 = f["he_holdout_2001_2025"]
        out.append(f"| {f['farm_id']} | {f['station']} | {f['months']} | {len(d)} | ${lim:,.0f} | ${prem:,.0f} "
                   f"| {prem / lim:.2f} ({d['fair_no_prob'].min():.2f}-{d['fair_no_prob'].max():.2f}) "
                   f"| {d['model_premium_usd'].sum() / lim:.3f} | ${lim - prem:,.0f} | {(lim - prem) / prem:.2f} "
                   f"| {f['he_loyo']:.2f} / {'' if pd.isna(he2) else f'{he2:.2f}'} | "
                   + " | ".join(_pair(x, y, prem) for x, y in zip(loads, loads0)) + f" | ${loads[2]:,.0f} |")
        rows += project_rows(f"companion:{f['farm_id']}", "kalshi_underwriter", "rolling", lim, prem, lim - prem,
                             (lim - prem) * a.lockup_days / 365.0, a.lockup_days, loads, a, src, loads0)
        dd = [lock_days(m, "signup", a, L, D) for m in d["month"]]
        cap_days = float((d["underwriter_collateral_fair_usd"] * np.array(dd)).sum())
        rows += project_rows(f"companion:{f['farm_id']}", "kalshi_underwriter", "signup_dec1", lim, prem, lim - prem,
                             cap_days / 365.0, cap_days / (lim - prem), [legs_load(d, dd, a, h) for h in a.hurdles], a, src,
                             [legs_load(d, dd, a, h, "none") for h in a.hurdles])
    lim, prem = legs["limit_usd"].sum(), legs["fair_premium_usd"].sum()
    loads = [legs_load(legs, a.lockup_days, a, h) for h in a.hurdles]
    loads0 = [legs_load(legs, a.lockup_days, a, h, "none") for h in a.hurdles]
    out.append(f"| **All {legs['farm_id'].nunique()} with a hedge** | {legs['station'].nunique()} stations "
               f"| {farms['months'].str.count(',').add(1).where(farms['months'] != '', 0).sum():.0f} "
               f"farm-months | {len(legs)} | ${lim:,.0f} | ${prem:,.0f} | {prem / lim:.2f} ({legs['fair_no_prob'].min():.2f}-"
               f"{legs['fair_no_prob'].max():.2f}) | {legs['model_premium_usd'].sum() / lim:.3f} | ${lim - prem:,.0f} "
               f"| {(lim - prem) / prem:.2f} | | " + " | ".join(_pair(x, y, prem) for x, y in zip(loads, loads0))
               + f" | ${loads[2]:,.0f} |")
    order = np.argsort(legs["fair_no_prob"].to_numpy())
    cum = np.cumsum(legs["contracts"].to_numpy()[order]) / lim
    quart = [float(legs["fair_no_prob"].to_numpy()[order][np.searchsorted(cum, x)]) for x in (0.25, 0.5, 0.75)]
    low = float(legs.loc[legs["fair_no_prob"] < 0.2, "contracts"].sum() / lim)
    high = float(legs.loc[legs["fair_no_prob"] >= 0.5, "contracts"].sum() / lim)
    out += ["", f"Across the {len(legs)} legs, weighted by contracts: payout probability quartiles {quart[0]:.2f} / {quart[1]:.2f} / "
            f"{quart[2]:.2f}; {_pct(low, 0)} of contracts pay in fewer than 1 month in 5 and {_pct(high, 0)} in at least half "
            "of months. These are frequent-payer contracts, not catastrophe cover, which is why the load is small next to "
            "the p = 0.02-0.10 rows of the grid.", "",
            f"Check: each rebuilt hedge costs what `m2_companion_farms.csv` saved (total ${farms['package_cost_usd'].sum():,.0f}; "
            "the script stops if any farm differs by more than 5 cents).", ""]
    return out, rows


def term_sheet_tables(a, L) -> tuple[list[str], list[dict]]:
    """Dallas November: doc 23's $6,000 quadratic and doc 24's single-bin digital, plus the doc-24 optimum panel."""
    xl = pd.read_csv(PROCESSED / "m2_exotic_execution_legs.csv")
    ex_ = pd.read_csv(PROCESSED / "m2_exotic_execution.csv")
    de = pd.read_csv(PROCESSED / "m2_design_execution.csv")
    q6 = xl[(xl["station"] == "DFW") & (xl["shape"] == "convex2")]
    quad = pd.DataFrame({"contracts": q6["contracts_wanted"].to_numpy(float), "fair_no_prob": q6["fair_price"].to_numpy(float)})
    fill = float(ex_[(ex_["station"] == "DFW") & (ex_["shape"] == "convex2")]["max_fully_fillable_usd"].iloc[0])
    dg_row = de[(de["station"] == "DFW") & (de["shape"] == "optimal")].iloc[0]
    p_dig = float(dg_row["fair_premium_usd"] / dg_row["contracts"])
    items = [("Doc 23 quadratic, $6,000 nominal (pays $3,727 / $862 / $4 by rain bin)", quad,
              "m2_exotic_execution_legs.csv: station DFW, shape convex2, contracts_wanted x fair_price"),
             (f"Same, largest size the 2026-11-02 book fills (${fill:,.0f} nominal)",
              quad.assign(contracts=quad["contracts"] * fill / 6000.0),
              "same legs x m2_exotic_execution.csv max_fully_fillable_usd / 6000"),
             ("Doc 24 utility optimum: digital paying $6,000 at 1 inch or less",
              pd.DataFrame({"contracts": [float(dg_row["contracts"])], "fair_no_prob": [p_dig]}),
              "m2_design_execution.csv: station DFW, shape optimal, contracts and fair_premium_usd"),
             (f"Same digital at its utility-best size (${dg_row['utility_best_max_payout_usd']:,.0f})",
              pd.DataFrame({"contracts": [float(dg_row["utility_best_max_payout_usd"])], "fair_no_prob": [p_dig]}),
              "same row, utility_best_max_payout_usd")]
    dfw_listed = float(L["listed_days_by_series"].get("KXRAINDALM", L["listed_days_max"]))
    regimes = (("rolling", a.lockup_days), (f"listed_{L['listed_month']}", dfw_listed), ("13_months", 365.0 * 13 / 12))
    out = ["### D2. Dallas November term sheets (docs 23 and 24)", "",
           f"Days locked: {a.lockup_days:.1f} (median listing to settlement), {dfw_listed:.0f} (how the DFW "
           f"{L['listed_month']} ladder was actually listed), and 13 months (sign-up a year ahead). Each load cell: "
           "dollars (percent of fair premium) with Kalshi's interest; then the same with no interest.", "",
           "| Contract | Legs (strike: contracts at p) | Limit | Fair premium | Underwriter collateral | Days | "
           + " | ".join(f"s = {_pct(s)}" for s in a.spreads) + " |", "|---|---|---|---|---|---|" + "---|" * len(a.spreads)]
    rows = []
    for name, d, src in items:
        lim, prem = d["contracts"].sum(), (d["contracts"] * d["fair_no_prob"]).sum()
        desc = "; ".join(f"{k:g} in: {n:,.0f} at {p:.3f}" for k, n, p in zip(q6["strike_in"] if len(d) == 3 else [1.0],
                                                                           d["contracts"], d["fair_no_prob"]))
        shown = (name, desc)
        for reg, days in regimes:
            loads = [legs_load(d, days, a, h) for h in a.hurdles]
            loads0 = [legs_load(d, days, a, h, "none") for h in a.hurdles]
            out.append(f"| {shown[0]} | {shown[1]} | ${lim:,.0f} | ${prem:,.0f} | ${lim - prem:,.0f} | {days:.0f} | "
                       + " | ".join(f"${x:,.2f} ({_pct(x / prem, 2)}); ${y:,.2f} ({_pct(y / prem, 2)})"
                                    for x, y in zip(loads, loads0)) + " |")
            rows += project_rows(f"dallas_nov:{name}", "kalshi_underwriter", reg, lim, prem, lim - prem,
                                 (lim - prem) * days / 365.0, days, loads, a, src, loads0)
            shown = ("", "")
    # the doc-24 optimum across farm-months (base case): rate on line of what a CRRA farmer buys
    O = pd.read_csv(PROCESSED / "m2_design_optimal.csv")
    b = O[np.isclose(O["gamma"], dg.DEFAULT_GAMMA) & np.isclose(O["load"], dg.DEFAULT_LOAD)
          & np.isclose(O["wealth"], dg.DEFAULT_WEALTH) & (O["target"] == "linear") & (O["max_payout_per_dollar"] > 1e-9)].copy()
    steps = [np.array([float(x) for x in s.split(",")]) for s in b["step_values"]]
    b["contracts"] = [float(np.abs(np.diff(v)).sum()) for v in steps]            # NO where it drops, YES where it rises
    b["monotone"] = [bool(np.all(np.diff(v) <= 1e-9)) for v in steps]
    b["rol"] = b["fair_premium_per_dollar"] / b["contracts"]
    b["prob"] = b["fair_premium_per_dollar"] / b["max_payout_per_dollar"]
    one = b[b["bins_paying"] == 1]
    out += ["", f"**Doc 24's utility optimum across farm-months** (risk aversion {dg.DEFAULT_GAMMA:g}, load "
            f"{dg.DEFAULT_LOAD:.0%}, wealth {dg.DEFAULT_WEALTH:g}x; `m2_design_optimal.csv`): {len(b)} of 132 farm-months buy "
            f"cover, {len(one)} of them a single-bin digital, {int((~b['monotone']).sum())} need a YES leg. Payout "
            "probability of the digital (fair premium / maximum payout): median "
            f"{one['prob'].median():.2f}, 25th-75th percentile {one['prob'].quantile(0.25):.2f}-{one['prob'].quantile(0.75):.2f}, "
            f"range {one['prob'].min():.2f}-{one['prob'].max():.2f}. Load as a percent of the fair premium at "
            f"{a.lockup_days:.1f} days and at 13 months:", "",
            "| Set | Farm-months | Premium / contracts (median) | " + " | ".join(f"s = {_pct(s)}: 1 roll; 13 mo" for s in a.spreads) + " |",
            "|---|---|---|" + "---|" * len(a.spreads)]
    for label, d, base in (("Single-bin digital", one, None), ("Single-bin digital, no interest", one, "none"),
                           ("All that buy cover", b, None), ("All that buy cover, no interest", b, "none")):
        cells = []
        for h in a.hurdles:
            x1 = [ladder_load(c, f, a.lockup_days, a, h, base) / f for c, f in zip(d["contracts"], d["fair_premium_per_dollar"])]
            x13 = [ladder_load(c, f, 365.0 * 13 / 12, a, h, base) / f
                   for c, f in zip(d["contracts"], d["fair_premium_per_dollar"])]
            cells.append(f"{_pct(float(np.median(x1)), 2)}; {_pct(float(np.median(x13)))}")
        out.append(f"| {label} | {len(d)} | {d['rol'].median():.2f} | " + " | ".join(cells) + " |")
    out.append("")
    return out, rows


# ---------------------------------------------------------------------------------------------
# E. The companions as one book
# ---------------------------------------------------------------------------------------------

def book_by_month(legs: pd.DataFrame, pay: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Totals by calendar month, and the years x months matrix of what the book paid (complete years only)."""
    bm = (legs.groupby("month").agg(limit=("limit_usd", "sum"), premium=("fair_premium_usd", "sum"),
                                    collateral=("underwriter_collateral_fair_usd", "sum"),
                                    farms=("farm_id", "nunique"), stations=("station", "nunique")))
    month_of = legs.set_index("leg")["month"]
    LM = pay.T.groupby(month_of).sum(min_count=1).T
    LM = LM.where(~pay.T.isna().groupby(month_of).any().T)        # a month with any missing leg is unknown
    return bm, LM.dropna()


def month_runs(months) -> list[list[int]]:
    """Consecutive calendar months grouped into seasons, e.g. [1, 2, 3, 7, 10, 11, 12] -> [[1, 2, 3], [7], [10, 11, 12]]."""
    runs: list[list[int]] = []
    for m in sorted(months):
        if runs and m == runs[-1][-1] + 1:
            runs[-1].append(m)
        else:
            runs.append([m])
    return runs


def resample_years(LM: pd.DataFrame, blocks, n: int, rng) -> np.ndarray:
    """n synthetic years x months: each block of months is drawn together from one random year."""
    arr, cols = LM.to_numpy(float), list(LM.columns)
    out = np.empty((n, len(cols)))
    for b in blocks:
        j = [cols.index(m) for m in b]
        out[:, j] = arr[rng.integers(0, len(arr), n)][:, j]
    return out


def var_capital(x, alpha: float) -> tuple[float, float]:
    x = np.asarray(x, dtype=float)
    v = float(np.quantile(x, alpha))
    return v, v - float(x.mean())


def book_tables(legs, pay, a, L, D, rng) -> tuple[list[str], list[dict], pd.DataFrame, dict]:
    bm, LM = book_by_month(legs, pay)
    months = list(bm.index)
    lim, prem, coll = bm["limit"].sum(), bm["premium"].sum(), bm["collateral"].sum()
    A = LM.sum(axis=1)
    n_years = len(A)
    seasons = month_runs(months)
    sim_m = resample_years(LM, [[m] for m in months], a.n_sim, rng)      # months independent
    sim = resample_years(LM, seasons, a.n_sim, rng)                       # seasons independent (used below)
    days_signup = {m: lock_days(m, "signup", a, L, D) for m in months}
    listed = {m: float(np.average([lock_days(m, "listed", a, L, D, st) for st in legs[legs["month"] == m]["station"]],
                                  weights=legs[legs["month"] == m]["underwriter_collateral_fair_usd"])) for m in months}

    n_farms, n_st = legs["farm_id"].nunique(), legs["station"].nunique()
    per_st = legs.groupby("station")["farm_id"].nunique()
    shared = ", ".join(per_st[per_st > 1].index)
    out = ["### E1. The companion hedges as one book: collateral by calendar month", "",
           f"{n_farms} farms have a hedge. Two or more farms share each of {shared}, so the book rests on {n_st} "
           f"settlement stations. Days locked: "
           f"rolling = bought at listing ({a.lockup_days:.1f} days); sign-up = bought on {D['signup']:%Y-%m-%d} "
           f"(PRF's sales closing date) for {D['year']}.", "",
           "| Month | Farms (stations) | Limit | Fair premium | Underwriter collateral | Mean paid 1951-2025 | Worst year paid | "
           "Days locked, rolling | Days locked, sign-up |", "|---|---|---|---|---|---|---|---|---|"]
    for m in months:
        r = bm.loc[m]
        out.append(f"| {MONTH_ABBR[m - 1]} | {r['farms']:.0f} ({r['stations']:.0f}) | ${r['limit']:,.0f} | ${r['premium']:,.0f} "
                   f"| ${r['collateral']:,.0f} | ${LM[m].mean():,.0f} | ${LM[m].max():,.0f} | {a.lockup_days:.1f} "
                   f"| {days_signup[m]:.0f} |")
    out.append(f"| **Year** | {n_farms} ({n_st}) | ${lim:,.0f} | ${prem:,.0f} | ${coll:,.0f} | ${A.mean():,.0f} "
               f"| ${A.max():,.0f} | | |")
    c = bm["collateral"]
    pair = max(((c[m] + c[m % 12 + 1], m) for m in months if m % 12 + 1 in c.index), default=(c.max(), None))
    out += ["", f"Total underwriter collateral is ${coll:,.0f} against a fair premium of ${prem:,.0f} "
            f"({coll / prem:.2f} per $1 of premium; {coll / lim:.2f} per $1 of limit). **Peak collateral outstanding:** "
            f"${c.max():,.0f} ({MONTH_ABBR[c.idxmax() - 1]}) if each month is bought as it lists and the previous one has "
            f"settled; ${pair[0]:,.0f} ({MONTH_ABBR[pair[1] - 1]} plus {MONTH_ABBR[pair[1] % 12]}) when two consecutive "
            f"ladders are open at once, as the {L['listed_month']} ladders were; ${coll:,.0f} if the whole year is bought "
            "at sign-up.", ""]

    # annual aggregate loss and conventional capital
    emp95, k95 = var_capital(A, 0.95)
    b95, kb95 = var_capital(sim.sum(axis=1), 0.95)
    b995, kb995 = var_capital(sim.sum(axis=1), 0.995)
    m995, km995 = var_capital(sim_m.sum(axis=1), 0.995)
    kmax = float(A.max() - A.mean())
    boot = np.array([np.quantile(A.to_numpy()[rng.integers(0, n_years, n_years)], 0.95) for _ in range(5000)])
    vr = float(A.var(ddof=1) / LM.var(ddof=1).sum())
    p_exceed = float((sim.sum(axis=1) >= A.max()).mean())
    p_exceed_m = float((sim_m.sum(axis=1) >= A.max()).mean())
    season_txt = ", ".join("-".join(MONTH_ABBR[m - 1] for m in (b if len(b) == 1 else (b[0], b[-1]))) for b in seasons)
    out += ["### E2. What a conventional insurer would hold against the same book", "",
            f"Annual aggregate loss = what the book's NO contracts paid in each calendar year, {int(A.index.min())}-"
            f"{int(A.index.max())} ({n_years} complete years; station rain, so these are settled-contract payouts, not a "
            f"fitted hedge statistic). Mean ${A.mean():,.0f} (fair premium at 1991-2025 odds: ${prem:,.0f}), standard "
            f"deviation ${A.std(ddof=1):,.0f}, worst year ${A.max():,.0f} ({int(A.idxmax())}). Capital = loss quantile minus "
            f"the mean loss. Resampled years ({a.n_sim:,} draws) take every station's rain for a block of months from one "
            f"random year, so dependence between cities is kept: 'season-resampled' draws {season_txt} as blocks, "
            "'month-resampled' draws every month separately.", "",
            "| Capital standard | Loss quantile | Capital | k = capital / limit | Share of Kalshi collateral |", "|---|---|---|---|---|",
            f"| 1-in-20, empirical ({n_years} years) | ${emp95:,.0f} | ${k95:,.0f} | {k95 / lim:.2f} | {_pct(k95 / coll, 0)} |",
            f"| 1-in-20, season-resampled | ${b95:,.0f} | ${kb95:,.0f} | {kb95 / lim:.2f} | {_pct(kb95 / coll, 0)} |",
            f"| 1-in-200, month-resampled | ${m995:,.0f} | ${km995:,.0f} | {km995 / lim:.2f} | {_pct(km995 / coll, 0)} |",
            f"| 1-in-200, season-resampled | ${b995:,.0f} | ${kb995:,.0f} | {kb995 / lim:.2f} | {_pct(kb995 / coll, 0)} |",
            f"| Worst of {n_years} years ({int(A.idxmax())}) | ${A.max():,.0f} | ${kmax:,.0f} | {kmax / lim:.2f} | {_pct(kmax / coll, 0)} |",
            f"| Kalshi, whole year open at once | ${lim:,.0f} (every contract pays) | ${coll:,.0f} | {coll / lim:.2f} | 100% |",
            "", f"Reliability: the empirical 1-in-20 loss sits between the 4th and 5th largest of {n_years} values; "
            f"resampling years puts it between ${np.quantile(boot, 0.05):,.0f} and ${np.quantile(boot, 0.95):,.0f} (90% "
            f"interval). A 1-in-200 loss cannot be read off {n_years} years, so it rests on the resampling assumption. "
            f"Annual variance is {vr:.2f} times the sum of the monthly variances and the largest correlation between two "
            f"months' losses is {_max_offdiag(LM):.2f}, so months are close to independent on average. The tail is not: "
            f"the worst year ({int(A.idxmax())}) exceeds both resampled 1-in-200 losses. A year that bad turns up in "
            f"{_pct(p_exceed_m, 3)} of month-resampled years and {_pct(p_exceed, 2)} of season-resampled years, a "
            f"{_pct(1 - (1 - p_exceed_m) ** n_years)} and {_pct(1 - (1 - p_exceed) ** n_years)} chance of seeing one in {n_years} "
            f"years. Dry spells that last a season are real here, and both figures are probably low. Treat the 1-in-200 "
            f"capital as ${kb995:,.0f} to ${kmax:,.0f} (k {kb995 / lim:.2f} to {kmax / lim:.2f}).", ""]

    # capital x time under each regime
    T = a.lockup_days / 365.0
    k_month = {al: {m: var_capital(LM[m], al)[1] for m in months} for al in ALPHAS}
    order = sorted(months, key=lambda m: days_signup[m])
    runoff = {}
    for al, name in ((0.95, "1-in-20"), (0.995, "1-in-200")):
        dy, t_prev, k0 = 0.0, 0.0, None
        for i, m in enumerate(order):
            rem = sim[:, [months.index(x) for x in order[i:]]].sum(axis=1)
            k = var_capital(rem, al)[1]
            k0 = k if k0 is None else k0
            dy += k * (days_signup[m] - t_prev) / 365.0
            t_prev = days_signup[m]
        runoff[name] = (k0, dy)
    last = max(days_signup.values())
    when_signup = f"Whole year bought {D['signup']:%b %d}"
    margin_roll, margin_sign = [], []
    for k in a.capital_fractions:                 # margin per contract, capped at full collateral, no credit across events
        cap = (legs["contracts"] * np.minimum(k, 1.0 - legs["fair_no_prob"])).groupby(legs["month"]).sum()
        who = f"Kalshi if margin is approved at {k:.0%} of limit per contract"
        margin_roll.append(("Rolling month by month", who, f"kalshi_margin_k{k:g}", "rolling", cap.max(), cap.sum() * T))
        margin_sign.append((when_signup, who, f"kalshi_margin_k{k:g}", "signup_dec1", cap.sum(),
                            sum(cap[m] * days_signup[m] for m in months) / 365.0))
    schemes = [
        ("Rolling month by month", "Kalshi underwriter, full collateral", "kalshi_underwriter", "rolling", c.max(), coll * T),
        *margin_roll,
        ("Rolling month by month", "Insurer, monthly policies, 1-in-20 of each month", "conventional_1in20_monthly",
         "rolling", max(k_month[0.95].values()), sum(k_month[0.95].values()) * T),
        ("Rolling month by month", "Insurer, monthly policies, 1-in-200 of each month", "conventional_1in200_monthly",
         "rolling", max(k_month[0.995].values()), sum(k_month[0.995].values()) * T),
        (f"As listed for {L['listed_month']}", "Kalshi underwriter, full collateral", "kalshi_underwriter", "listed", pair[0],
         sum(c[m] * listed[m] for m in months) / 365.0),
        ("Annual policy, capital held 12 months", "Insurer, 1-in-20 annual", "conventional_1in20_annual", "annual_flat",
         kb95, kb95 * 1.0),
        ("Annual policy, capital held 12 months", "Insurer, 1-in-200 annual", "conventional_1in200_annual", "annual_flat",
         kb995, kb995 * 1.0),
        (when_signup, "Kalshi underwriter, full collateral", "kalshi_underwriter", "signup_dec1", coll,
         sum(c[m] * days_signup[m] for m in months) / 365.0),
        *margin_sign,
        (when_signup, "Insurer, 1-in-20, released as months settle",
         "conventional_1in20_runoff", "signup_dec1", runoff["1-in-20"][0], runoff["1-in-20"][1]),
        (when_signup, "Insurer, 1-in-200, released as months settle",
         "conventional_1in200_runoff", "signup_dec1", runoff["1-in-200"][0], runoff["1-in-200"][1]),
        (when_signup, "Insurer, 1-in-200, held to the last settlement",
         "conventional_1in200_flat", "signup_dec1", kb995, kb995 * last / 365.0),
    ]
    days_listed = [lock_days(m, "listed", a, L, D, st) for m, st in zip(legs["month"], legs["station"])]

    def kalshi_loads(base):
        return {"rolling": [legs_load(legs, a.lockup_days, a, h, base) for h in a.hurdles],
                "listed": [legs_load(legs, days_listed, a, h, base) for h in a.hurdles],
                "signup_dec1": [legs_load(legs, [days_signup[m] for m in legs["month"]], a, h, base) for h in a.hurdles]}

    kal, kal0 = kalshi_loads(None), kalshi_loads("none")
    out += ["### E3. Capital times time: who ties up how much, for how long", "",
            "Dollar-years = capital x years it is tied up; a spread of s costs s x dollar-years. Full-collateral loads "
            "use the exact formula leg by leg; margin and insurer loads are s x dollar-years at the same spread (an "
            f"insurer whose capital earns the T-bill rate faces a spread {_pct(a.tbill_rate - a.kalshi_rate, 2)} lower for "
            "the same hurdle; both are in `cost_of_capital_project.csv`). Kalshi rows show the load with Kalshi's "
            "interest; then with none. The margin rows are hypothetical: the framework filed 2026-09-22 is not confirmed "
            "approved and its rates are not public, so k is a placeholder, applied per contract (capped at full "
            "collateral) with no credit across events. Insurer capital: monthly policies use each month's own 75-year "
            "loss record (its 1-in-200 is in practice that month's worst year); annual and sign-up rows use the "
            f"season-resampled years. Load = percent of the year's fair premium (${prem:,.0f}).", "",
            "| When the cover is bought | Who | Peak capital | Dollar-years | "
            + " | ".join(f"Load, s = {_pct(s)}" for s in a.spreads) + " |", "|---|---|---|---|" + "---|" * len(a.spreads)]
    rows = []
    for when, who, role, regime, peak, dy in schemes:
        if role == "kalshi_underwriter":
            loads, alt, none = kal[regime], kal[regime], kal0[regime]
        else:
            loads = [max(s, 0.0) * dy for s in a.spreads]
            alt = [max(h - a.tbill_rate, 0.0) * dy for h in a.hurdles]
            none = [h * dy for h in a.hurdles] if role.startswith("kalshi") else None
        cells = [_pair(x, y, prem) for x, y in zip(loads, none)] if none else [_pct(x / prem, 2) for x in loads]
        out.append(f"| {when} | {who} | ${peak:,.0f} | ${dy:,.0f} | " + " | ".join(cells) + " |")
        total = dy / T if regime == "rolling" else coll if regime == "listed" else peak    # capital summed over months
        rr = project_rows("companion:book", role, regime, lim, prem, peak, dy, 365.0 * dy / total if total else np.nan,
                          loads, a, "cost_of_capital_companion_legs.csv, cost_of_capital_book_years.csv", none)
        for r, x in zip(rr, alt):
            r["load_usd_capital_earns_tbill"] = x
        rows += rr
    r_roll = coll * T
    r_sign = sum(c[m] * days_signup[m] for m in months) / 365.0
    uniform = float(np.mean([lock_days(m, "signup", a, L, D) for m in range(1, 13)]))
    out += ["", f"Sign-up a year ahead multiplies the Kalshi underwriter's dollar-years by {r_sign / r_roll:.1f} for this "
            f"book (collateral-weighted lock-up {365.0 * r_sign / coll:.0f} days instead of {a.lockup_days:.1f}; the book is "
            f"heavy in January and February, which settle first). A book spread evenly over the 12 months would be locked "
            f"{uniform:.0f} days on average, {uniform / a.lockup_days:.1f} times the rolling lock-up; its last month, "
            f"December, {lock_days(12, 'signup', a, L, D):.0f} days.", ""]
    years = LM.copy()
    years.columns = [f"paid_{MONTH_ABBR[m - 1].lower()}_usd" for m in LM.columns]
    years["paid_year_usd"] = A
    years.index.name = "year"
    summary = {"limit": lim, "premium": prem, "collateral": coll, "mean_one_minus_p": coll / lim, "kalshi": kal,
               "kalshi_none": kal0, "bm": bm, "days_signup": days_signup}
    return out, rows, years.reset_index(), summary


def _max_offdiag(LM: pd.DataFrame) -> float:
    c = LM.loc[:, LM.std() > 0].corr().to_numpy()
    return float(np.abs(c[~np.eye(len(c), dtype=bool)]).max())


# ---------------------------------------------------------------------------------------------
# F. Early close, role 2, and the costs already measured
# ---------------------------------------------------------------------------------------------

@lru_cache(maxsize=1)
def _daily() -> pd.DataFrame:
    return pd.read_parquet(PROCESSED / "station_daily_precip_study.parquet")


def crossing_days(station: str, month: int, strike: float) -> tuple[np.ndarray, int, int]:
    """Day of the month on which cumulative rain first passes `strike`, per complete year 1951-2025.

    Returns (days for the years that crossed, number of complete years, days in the month).
    """
    d = _daily()
    d = d[(d["station_key"] == station) & (d["date"].dt.month == month)
          & (d["date"].dt.year >= hb.YEARS[0]) & (d["date"].dt.year <= hb.YEARS[1])].sort_values("date")
    days, n, length = [], 0, 30
    for _, g in d.groupby(d["date"].dt.year):
        if (g["flag"] == "M").any() or g["precip_in"].isna().any():
            continue
        n += 1
        length = len(g)
        hit = np.flatnonzero(g["precip_in"].cumsum().to_numpy() > strike + 1e-9)
        if len(hit):
            days.append(int(g["date"].dt.day.to_numpy()[hit[0]]))
    return np.asarray(days, dtype=float), n, length


def netting_table(a) -> list[str]:
    """Collateral return on one ladder: what the seller of a two-tailed cover posts with and without netting."""
    xl = pd.read_csv(PROCESSED / "m2_exotic_execution_legs.csv")
    d = xl[xl["shape"] == "both_tails"]
    out = ["### F0. Netting on one ladder (Kalshi's 'collateral return')", "",
           "A seller of drought cover only (long YES at every strike) gets no netting: all its legs lose together in a dry "
           "month, so it posts contracts minus premium. The seller of a two-tailed cover is long YES at low strikes and "
           "long NO at high strikes; both sets cannot lose, so if collateral return hands back the payoff guaranteed in "
           "every outcome (our reading of the rule; rain events are flagged DIRECNET, doc 05), it posts only the larger "
           "side minus the premium. Doc 23's drought-plus-excess-rain shape, November 2026, $6,000 nominal "
           "(`m2_exotic_execution_legs.csv`, contracts_wanted and fair_price by side):", "",
           "| Station | NO legs (drought) | YES legs (excess rain) | Fair premium | Seller's collateral, no netting | With netting | Ratio |",
           "|---|---|---|---|---|---|---|"]
    ratios = []
    for st, g in d.groupby("station", sort=False):
        v = float(g.loc[g["side"] == "NO", "contracts_wanted"].sum())
        w = float(g.loc[g["side"] == "YES", "contracts_wanted"].sum())
        prem = float((g["contracts_wanted"] * g["fair_price"]).sum())
        gross, net = v + w - prem, max(v, w) - prem
        if min(v, w) > 0:
            ratios.append(net / gross)
        out.append(f"| {st} | {v:,.0f} | {w:,.0f} | ${prem:,.0f} | ${gross:,.0f} | ${net:,.0f} | {net / gross:.2f} |")
    out += ["", f"Where both tails are present, netting cuts the seller's collateral, and so its capital load, to "
            f"{min(ratios):.2f}-{max(ratios):.2f} of the gross figure (a station whose shape has no drought leg in this month "
            "has nothing to net). The buyer of the same cover gets nothing back: its NO and YES legs both lose in a normal "
            "month. A dealer that is long YES and long NO on the same strike holds $1 for certain and no risk.", ""]
    return out


def early_close_table(legs: pd.DataFrame, a, L) -> list[str]:
    d = legs[legs["station"].isin(EARLY_CLOSE_STATIONS)]
    out = ["### F1. Early close: the underwriter is paid the day the strike is passed (older ladders only)", "",
           "Dallas, Denver and Chicago ladders carry the old rule 'closes and expires early if the event occurs'; the "
           "series created 2026-10-25 (SAT, OKC, SGF, TPA, ABQ) do not (doc 05). For a contract bought at the start of "
           f"the month, the long-YES side then gets its $1 about {EARLY_CLOSE_LAG_DAYS:.0f} day after the daily total passes "
           "the strike. Crossing days from the station's daily record, 1951-2025 (`station_daily_precip_study.parquet`).", ""]
    if d.empty:
        return out + ["No companion leg settles on an early-close ladder.", ""]
    std = {(h, r): 0.0 for h in a.hurdles for r in (a.kalshi_rate, 0.0)}
    early = dict(std)
    lines, prem = [], 0.0
    for (st, m, k), g in d.groupby(["station", "month", "strike_in"]):
        days, n, length = crossing_days(st, int(m), float(k))
        p = 1.0 - len(days) / n
        t_full = (length + L["settle_lag"]) / 365.0
        tau = np.minimum(days + EARLY_CLOSE_LAG_DAYS, length + L["settle_lag"]) / 365.0
        contracts = g["contracts"].sum()
        prem += contracts * p
        for h, r in std:
            std[h, r] += contracts * float(kalshi_load(p, t_full, h, r, "cost"))
            early[h, r] += contracts * (1.0 - p - early_close_collateral(p, t_full, tau, h, r))
        lines.append(f"| {st} | {MONTH_ABBR[int(m) - 1]} | {k:g} | {contracts:,.0f} | {p:.2f} | {length} | "
                     f"{np.mean(days):.1f} | {np.median(days):.0f} |")
    out += ["| Station | Month | Strike (in) | Contracts | P(no crossing) 1951-2025 | Days in month | Mean day crossed | Median |",
            "|---|---|---|---|---|---|---|---|"] + lines
    out += ["", "| | " + " | ".join(f"hurdle {_pct(h)}" for h in a.hurdles) + " |", "|---|" + "---|" * len(a.hurdles)]
    for r, label in ((a.kalshi_rate, "with Kalshi's interest"), (0.0, "no interest")):
        out += [f"| Load, locked to month end, {label} ($; % of premium) | "
                + " | ".join(f"${std[h, r]:,.0f} ({_pct(std[h, r] / prem, 2)})" for h in a.hurdles) + " |",
                f"| Load with early close, {label} ($; % of premium) | "
                + " | ".join(f"${early[h, r]:,.0f} ({_pct(early[h, r] / prem, 2)})" for h in a.hurdles) + " |",
                f"| Early close / month end, {label} | "
                + " | ".join(f"{early[h, r] / std[h, r]:.2f}" if std[h, r] > 0 else "" for h in a.hurdles) + " |"]
    out += ["", "A negative load means the long-YES side would accept a price below fair value: it gets $1 back early in "
            "most months, and what it holds meanwhile still earns the Kalshi rate. The effect fades as the lock-up "
            "before the month grows (it is irrelevant for a year-ahead sign-up). This variant credits interest on the "
            "cash posted, which section A shows is the same as the base case to within 2% of the load.", ""]
    return out


def role2_tables(legs, book, a, L, D) -> list[str]:
    ep = pd.read_csv(PROCESSED / "m2_design_equal_premium.csv")
    med = ep.groupby("shape")[["contracts_per_premium_dollar", "capital95_per_premium_dollar",
                               "capital95_share_of_max_payout"]].median()
    out = ["### F2. Role 2: an insurer that sells the cover and hedges it on Kalshi", "",
           "**(a) Farm-settled cover: capital against the unhedged residual.** Docs 23-24 call 'issuer capital' the 95th "
           "percentile of the yearly shortfall (farm-grid payout minus the hedge refitted without that year) of one "
           "insured window, standing alone. It is capital against basis risk, held by the insurer itself, not exchange "
           "collateral; the hedge it buys also carries the counterparty's collateral load. Per $1 of fair premium "
           "(medians over the 36 insured windows, `m2_design_equal_premium.csv`), cost per month the position is open:", "",
           "| Shape | Issuer capital per $1 premium (95th pct shortfall) | Hedge contracts per $1 premium | "
           "Counterparty collateral per $1 premium | "
           + " | ".join(f"s = {_pct(s)}: issuer; counterparty (% of premium per month)" for s in a.spreads) + " |",
           "|---|---|---|---|" + "---|" * len(a.spreads)]
    for shape, label in (("linear", "Linear (PRF)"), ("convex2", "Quadratic"), ("exponential", "Exponential")):
        r = med.loc[shape]
        cells = [f"{_pct(r['capital95_per_premium_dollar'] * s / 12.0, 2)}; "
                 f"{_pct((r['contracts_per_premium_dollar'] - 1.0) * s / 12.0, 2)}" for s in a.spreads]
        out.append(f"| {label} | {r['capital95_per_premium_dollar']:.2f} | {r['contracts_per_premium_dollar']:.2f} "
                   f"| {r['contracts_per_premium_dollar'] - 1.0:.2f} | " + " | ".join(cells) + " |")
    bm = book["bm"]
    prem = book["premium"]
    gap_roll = {m: (D["billing"] - date(D["year"], m, 1)).days for m in bm.index}
    gap_sign = (D["billing"] - D["signup"]).days
    gross = sum(bm.loc[m, "premium"] * max(g, 0) for m, g in gap_roll.items()) / prem
    net = sum(bm.loc[m, "premium"] * g for m, g in gap_roll.items()) / prem
    out += ["", f"**(b) Premium billed later.** PRF bills on {D['billing']:%Y-%m-%d} (prf_rules.yaml). An insurer that pays "
            "for the hedge when it trades and is paid by the farmer on that date advances the premium at its full hurdle "
            "(a receivable earns nothing). Companion book, premium-weighted days advanced: "
            f"{gross:.0f} if bought month by month (January to July legs only; {net:.0f} net of the October to December "
            f"premium that arrives before those months trade), {gap_sign} if the whole year is bought at sign-up.", "",
            "| Hurdle | " + " | ".join(_pct(h) for h in a.hurdles) + " |", "|---|" + "---|" * len(a.hurdles),
            "| Month by month, gross (% of premium) | " + " | ".join(_pct(h * gross / 365.0, 2) for h in a.hurdles) + " |",
            "| Month by month, net (% of premium) | " + " | ".join(_pct(h * net / 365.0, 2) for h in a.hurdles) + " |",
            "| Bought at sign-up (% of premium) | " + " | ".join(_pct(h * gap_sign / 365.0, 2) for h in a.hurdles) + " |", ""]
    return out


def cost_comparison(legs, book, a, L) -> list[str]:
    s9 = pd.read_csv(PROCESSED / "payout_comparison_summary.csv")
    fair9 = s9["kalshi_fair_value_1991_2025_usd"].sum()
    cost9 = s9["kalshi_cost_a1_fair_taker_spread4.5c_usd"].sum()
    fee9, cap9 = s9["kalshi_fee_central_usd"].sum(), s9["kalshi_capital_central_usd"].sum()
    apy9 = s9["sens_central_with_kalshi_apy_usd"].sum()
    prem, lim = book["premium"], book["limit"]
    fee = float(taker_fee(legs["contracts"].to_numpy(), legs["model_price"].to_numpy()).sum())
    spread = float((legs["model_premium_usd"] - legs["fair_premium_usd"]).sum())
    buyer = float(capital_cost(legs["model_premium_usd"].sum() + fee, a.tbill_rate, DEFAULT_LOCKUP_DAYS))
    buyer_net = float(capital_cost(legs["model_premium_usd"].sum() + fee, a.tbill_rate, DEFAULT_LOCKUP_DAYS, a.kalshi_rate))
    saved = float(pd.read_csv(PROCESSED / "m2_companion_farms.csv")["package_cost_usd"].sum())
    yes_fee = float(taker_fee(legs["contracts"].to_numpy(), 1.0 - legs["fair_no_prob"].to_numpy()).sum())
    out = ["### F3. Next to the costs the project already measured", "",
           f"| Cost, as a percent of fair value (expected payout) | Doc 09, {len(s9)} PRF-replica hedges "
           f"| Companion book ({legs['farm_id'].nunique()} farms) | Source |",
           "|---|---|---|---|",
           f"| Half the bid-ask spread, 2.25 cents a contract | {_pct((cost9 - fair9 - fee9 - cap9) / fair9)} "
           f"| {_pct(spread / prem)} | payout_comparison_summary.csv (a1 cost - fair - fee - capital); legs x 2.25c |",
           f"| Kalshi taker fee | {_pct(fee9 / fair9)} | {_pct(fee / prem)} | kalshi_fee_central_usd; `pricing.taker_fee` on the legs |",
           f"| Buyer's prepayment, T-bill for {DEFAULT_LOCKUP_DAYS} days (role 1) | {_pct(cap9 / fair9, 2)} | {_pct(buyer / prem, 2)} "
           f"| kalshi_capital_central_usd; `pricing.capital_cost` |",
           f"| Same, net of the Kalshi rate | {_pct((cap9 - (cost9 - apy9)) / fair9, 2)} | {_pct(buyer_net / prem, 2)} "
           f"| sens_central_with_kalshi_apy_usd; `capital_cost(credited_rate)` |",
           f"| **All-in cost per $1 of expected payout** | **{cost9 / fair9:.2f}** | **{saved / prem:.2f}** "
           f"| doc 09; m2_companion_farms.csv package_cost_usd / fair premium |", "",
           "The underwriter's capital load on the same companion book, as a percent of fair value, and in cents per "
           f"contract (the average contract has 1 - p = {book['mean_one_minus_p']:.2f}) next to the half-spreads the "
           f"project uses ({100 * SPREAD_LOW / 2:.2f} and {100 * SPREAD_HIGH / 2:.2f} cents):", "",
           "| Lock-up | " + " | ".join(f"s = {_pct(s)}" for s in a.spreads) + " |", "|---|" + "---|" * len(a.spreads)]
    names = {"rolling": f"Rolling, {a.lockup_days:.1f} days", "listed": f"As listed for {L['listed_month']}",
             "signup_dec1": "Whole year at sign-up"}
    for reg, loads in book["kalshi"].items():
        out.append(f"| {names[reg]} | " + " | ".join(f"{_pct(x / prem, 2)} ({100 * x / lim:.2f}c)" for x in loads) + " |")
    for reg, loads in book["kalshi_none"].items():
        out.append(f"| {names[reg]}, no interest | "
                   + " | ".join(f"{_pct(x / prem, 2)} ({100 * x / lim:.2f}c)" for x in loads) + " |")
    days_signup = [book["days_signup"][m] for m in legs["month"]]
    out += ["", "The same book under each reading of what Kalshi's rate is credited on (percent of fair value: rolling; "
            "whole year at sign-up), whatever --interest-base was used above:", "",
            "| Interest credited on | " + " | ".join(f"hurdle {_pct(h)}" for h in a.hurdles) + " |",
            "|---|" + "---|" * len(a.hurdles)]
    for b in INTEREST_BASES:
        out.append(f"| {BASE_LABEL[b]} | " + " | ".join(
            f"{_pct(legs_load(legs, a.lockup_days, a, h, b) / prem, 2)}; {_pct(legs_load(legs, days_signup, a, h, b) / prem, 2)}"
            for h in a.hurdles) + " |")
    rates = sorted({a.kalshi_rate, *a.kalshi_rate_range})
    out += ["", "Kalshi's rate is variable. The same book with the hurdles held fixed and the rate at each end of its range "
            f"since October 2024 ({_pct(min(a.kalshi_rate_range), 2)} to {_pct(max(a.kalshi_rate_range), 2)}; percent of fair "
            "value: rolling; whole year at sign-up):", "",
            "| Kalshi rate | " + " | ".join(f"hurdle {_pct(h)}" for h in a.hurdles) + " |", "|---|" + "---|" * len(a.hurdles)]
    for r in rates:
        out.append(f"| {_pct(r, 2)}{' (today)' if abs(r - a.kalshi_rate) < 1e-12 else ''} | " + " | ".join(
            f"{_pct(legs_load(legs, a.lockup_days, a, h, None, r) / prem, 2)}; "
            f"{_pct(legs_load(legs, days_signup, a, h, None, r) / prem, 2)}" for h in a.hurdles) + " |")
    out += ["", "The load is not an extra on top of today's quotes: whoever is long YES already sets the NO price, and "
            "doc 09 found NO asks at listing 2.1 cents below climatology at Dallas and Denver. It is what a "
            "professional underwriter would need to earn inside the spread. An underwriter that takes liquidity instead "
            f"of resting orders also pays the taker fee on its YES purchases: {_pct(yes_fee / prem)} of fair value on this "
            "book (`pricing.taker_fee` at 1 - p), more than its capital load at any rolling lock-up above.", ""]
    return out


# ---------------------------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------------------------

def _pct(v, nd: int = 1) -> str:
    return "" if v is None or (isinstance(v, float) and np.isnan(v)) else f"{100.0 * v:.{nd}f}%"


def _pair(x: float, y: float, base: float, nd: int = 2) -> str:
    """Two loads as shares of `base`: with Kalshi's interest; with none."""
    return f"{_pct(x / base, nd)}; {_pct(y / base, nd)}"


def _floats(text: str) -> list[float]:
    return [float(x) for x in str(text).split(",") if x.strip()]


def parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--kalshi-rate", type=float, default=KALSHI_APY, help="annual rate Kalshi credits on collateral")
    ap.add_argument("--tbill-rate", type=float, default=DEFAULT_TBILL_RATE, help="annual T-bill rate (the buyer's cost)")
    ap.add_argument("--spreads", type=_floats, default=list(SPREADS), help="hurdle minus the Kalshi rate, comma separated")
    ap.add_argument("--hurdles", type=_floats, default=None, help="annual hurdle rates (overrides --spreads)")
    ap.add_argument("--months", type=_floats, default=list(MONTHS), help="holding periods in months for the grid")
    ap.add_argument("--probs", type=_floats, default=list(PROBS), help="payout probabilities for the grid")
    ap.add_argument("--capital-fractions", type=_floats, default=list(CAPITAL_FRACTIONS),
                    help="capital / limit of a conventional insurer, or the margin rate if Kalshi's margin filing is approved")
    ap.add_argument("--lockup-days", type=float, default=None,
                    help="days from trade to settlement when rolling monthly (default: observed median)")
    ap.add_argument("--interest-base", choices=INTEREST_BASES, default="market",
                    help="what Kalshi's rate is credited on (market = cash plus positions at last traded price, its rule)")
    ap.add_argument("--kalshi-rate-range", type=_floats, default=list(KALSHI_RATE_RANGE),
                    help="low and high Kalshi rate for the sensitivity table")
    ap.add_argument("--n-sim", type=int, default=200_000, help="resampled years for the aggregate loss")
    ap.add_argument("--n-mc", type=int, default=200_000, help="simulated paths per case in the formula check")
    ap.add_argument("--seed", type=int, default=473)
    ap.add_argument("--grid-only", action="store_true", help="parts A-B only (no project data)")
    ap.add_argument("--out-dir", default=str(PROCESSED))
    a = ap.parse_args(argv)
    if a.hurdles:
        a.spreads = [h - a.kalshi_rate for h in a.hurdles]
    else:
        a.hurdles = [a.kalshi_rate + s for s in a.spreads]
    if len(a.spreads) < 4:
        ap.error("give at least four spreads or hurdles (the tables quote the third and fourth)")
    return a


def main(argv=None) -> int:
    a = parse_args(argv)
    rng_check = np.random.default_rng(a.seed)            # formula check
    rng = np.random.default_rng(a.seed + 1)              # resampled years: unaffected by --n-mc
    out_dir = Path(a.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out = ["## Cost of capital of fully collateralized Kalshi rain cover (scripts/run_cost_of_capital.py)", "",
           f"Kalshi rate {_pct(a.kalshi_rate, 2)}, T-bill {_pct(a.tbill_rate, 2)}, interest credited on: "
           f"{BASE_LABEL[a.interest_base]}. "
           "Spreads s (hurdle minus Kalshi rate): " + ", ".join(f"{_pct(s)} (hurdle {_pct(h)})"
                                                               for s, h in zip(a.spreads, a.hurdles)) + ".", ""]
    out += check_formula(a, rng_check)
    grid = generic_grid(a)
    grid.to_csv(out_dir / "cost_of_capital_grid.csv", index=False)
    out += grid_tables(grid, a)
    if not a.grid_only:
        L = observed_lockup()
        if a.lockup_days is None:
            a.lockup_days = L["median_days"]
        D = signup_dates()
        out += lockup_table(L, a)
        legs, farms, pay = rebuild_companion()
        t, rows = companion_tables(legs, farms, a, L, D)
        out += t
        t, r = term_sheet_tables(a, L)
        out += t
        rows += r
        t, r, years, book = book_tables(legs, pay, a, L, D, rng)
        out += t
        rows += r
        out += netting_table(a)
        out += early_close_table(legs, a, L)
        out += role2_tables(legs, book, a, L, D)
        out += cost_comparison(legs, book, a, L)
        legs.drop(columns=["leg"]).to_csv(out_dir / "cost_of_capital_companion_legs.csv", index=False)
        years.to_csv(out_dir / "cost_of_capital_book_years.csv", index=False)
        pd.DataFrame(rows).to_csv(out_dir / "cost_of_capital_project.csv", index=False)
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
