"""Doc 38: why doc 35 says Kalshi's collateral costs about 1% of premium and doc 26 says about 12%.

Both docs price locked money the same way: money tied up x (required return - interest earned) x
years held. They disagree by a factor of about 20 because four inputs differ, not the formula:

  1. required return   doc 35 reads 8% as central (5.5% to 15% shown); doc 26's maker needs 12%
  2. the book          doc 35's PRF Companion hedges pay about 38% of the time, so the seller posts
                       $1.63 per $1 of premium; doc 26's ranch puts pay nothing above the 30th
                       percentile, so the seller posts about $6.40 per $1 of premium
  3. how long          doc 35 locks each month's collateral until that month settles (31.6 days);
                       doc 26 charges the season's peak requirement for the whole season plus a
                       month (5 months)
  4. what counts       doc 35 counts the cash posted at the exchange and nothing else; doc 26 adds
                       a reserve for the 1-in-200 loss on months already settled, so its maker can
                       keep quoting after a bad start

This script rebuilds both published figures from the committed inputs and walks from one to the
other one input at a time. It also puts each book through the other doc's convention, and prices
doc 26's maker if its requirement were charged month by month (doc 26's own caveat).

Inputs (committed, no network): data/processed/cost_of_capital_companion_legs.csv and
cost_of_capital_book_years.csv (doc 35), cost_of_capital_project.csv and intermediary_economics.csv
(the published figures, used only as checks), and the station rain files doc 26 reads.

Outputs: data/processed/capital_reconciliation_{bridge,grid,profile}.csv and the AUTO block in
docs/analysis/38_capital_cost_reconciliation.md.

Usage: python scripts/run_capital_reconciliation.py     (about 5 s)
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_cost_of_capital as cc  # noqa: E402
import run_intermediary_capital as ic  # noqa: E402

from agri_hedge.config import DOCS, PROCESSED  # noqa: E402
from agri_hedge.docs_util import write_auto_block  # noqa: E402

DOC = DOCS / "analysis" / "38_capital_cost_reconciliation.md"
NAME = "capital reconciliation (scripts/run_capital_reconciliation.py)"

KALSHI_RATE = cc.KALSHI_APY               # 3.50%, the rate both docs use
DOC35_HURDLE = 0.08                       # doc 35's central required return
DOC26_HURDLE = ic.MAKER_COE               # 12%, doc 26's maker
HURDLES = (0.08, 0.105, 0.12, 0.15)       # 10.5% is doc 26's insurer rate
DOC35_DAYS = 31.5862                      # median listing-to-settlement days, doc 35 (cost_of_capital_project.csv)
MAKER = "maker_direcnet"
MONTH_ORDER = ("jan", "feb", "mar", "jul", "oct", "nov", "dec")   # the companion book's months, calendar order


# ---------------------------------------------------------------------------------------------
# The two books
# ---------------------------------------------------------------------------------------------
def companion_book() -> dict:
    """Doc 35's book: the nine recommended PRF Companion hedges, leg by leg."""
    legs = pd.read_csv(PROCESSED / "cost_of_capital_companion_legs.csv")
    years = pd.read_csv(PROCESSED / "cost_of_capital_book_years.csv")
    limit, prem = legs["limit_usd"].sum(), legs["fair_premium_usd"].sum()
    by_month = legs.assign(m=legs["month_name"].str.lower()).groupby("m")[
        ["limit_usd", "fair_premium_usd"]].sum().loc[list(MONTH_ORDER)]
    paid = years[[f"paid_{m}_usd" for m in MONTH_ORDER]].to_numpy(float)
    return {"name": "PRF Companion hedges (doc 35)", "legs": legs, "limit": limit, "premium": prem,
            "month_limit": by_month["limit_usd"].to_numpy() / prem,          # per $1 of yearly premium
            "month_el": by_month["fair_premium_usd"].to_numpy() / prem,
            "monthly": paid / prem, "active_months": len(MONTH_ORDER), "n_years": len(years)}


def ranch_book(rng: np.random.Generator | None = None) -> dict:
    """Doc 26's ranch-puts book, rebuilt with its own functions and seed (reproduces Table A row 1)."""
    rx = ic.rx
    rain = rx.load_monthly_rain()
    yrs = rain.groupby("station_key")["year"].nunique()
    rain = rain[rain["station_key"].isin(yrs[yrs >= ic.MIN_RECORD_YEARS].index)]
    units = ic.unit_table(rain, rx.SAMPLE)
    book = ic.book_specs(units)["ranch_sc"]
    risk = ic.book_risk(units, book, rng or np.random.default_rng(ic.SEED))
    return {"name": "Ranch puts, south-central Nov-Feb (doc 26)", "risk": risk,
            "limit": float(risk["collat_direcnet_max"]), "premium": 1.0,
            "month_limit": np.asarray(risk["_month_direcnet"], float),
            "month_el": np.asarray(risk["_month_el"], float),
            "monthly": np.asarray(risk["_monthly"], float), "active_months": int(risk["active_months"])}


# ---------------------------------------------------------------------------------------------
# The two conventions
# ---------------------------------------------------------------------------------------------
def collateral_time_value(limit: float, premium: float, days: float, hurdle: float,
                          rate: float = KALSHI_RATE, base: str = "market") -> float:
    """Doc 35's convention: the load on cash posted at the exchange until settlement, as a share
    of the fair premium. Linear in the payout probability, so a book is one contract with
    p = premium / limit."""
    return limit * float(cc.kalshi_load(premium / limit, days / 365.0, hurdle, rate, base)) / premium


def legs_time_value(legs: pd.DataFrame, days: float, hurdle: float, rate: float = KALSHI_RATE) -> float:
    """Same, summed leg by leg (how doc 35 computes its published book figure)."""
    load = sum(n * float(cc.kalshi_load(p, days / 365.0, hurdle, rate, "market"))
               for n, p in zip(legs["contracts"], legs["fair_no_prob"]))
    return load / legs["fair_premium_usd"].sum()


def season_requirement(month_limit, month_el, monthly, load: float = 0.0, q: float = ic.SOLVENCY_Q,
                       reserve: bool = True) -> np.ndarray:
    """Doc 26's maker requirement before each month k, per $1 of expected payout: the q-quantile of
    the cumulative loss on months already settled (if `reserve`) plus month k's collateral net of
    the premium received. `ic.season_capital` returns the largest of these."""
    prem = 1.0 + load
    cum = np.zeros(len(monthly))
    need = []
    for k in range(len(month_el)):
        prior = max(0.0, float(np.quantile(cum, q))) if reserve else 0.0
        need.append(prior + max(0.0, month_limit[k] - prem * month_el[k]))
        cum = cum + monthly[:, k] - prem * month_el[k]
    return np.asarray(need)


def season_hold_years(active_months: int) -> float:
    """Doc 26: the season plus about a month to settle."""
    return min(12, active_months + 1) / 12


def peak_season_cost(book: dict, hurdle: float, load: float = 0.0, reserve: bool = True,
                     rate: float = KALSHI_RATE) -> float:
    """Doc 26's convention: the season's peak requirement, charged for the whole season, as a
    share of expected payout."""
    need = season_requirement(book["month_limit"], book["month_el"], book["monthly"], load, reserve=reserve)
    return float(need.max()) * (hurdle - rate) * season_hold_years(book["active_months"])


def break_even(book: dict, hurdle: float, reserve: bool = True, rate: float = KALSHI_RATE) -> float:
    """Load at which doc 26's maker (no expenses) just covers its capital cost: lam = cost(lam)."""
    lam = 0.0
    for _ in range(200):
        new = peak_season_cost(book, hurdle, lam, reserve, rate)
        if abs(new - lam) < 1e-13:
            break
        lam = new
    return lam


def monthly_requirement_cost(book: dict, hurdle: float, days: float = DOC35_DAYS, reserve: bool = True,
                             rate: float = KALSHI_RATE) -> float:
    """Doc 26's requirement charged month by month instead of at its peak for the whole season:
    each month's requirement is held `days`, as a share of expected payout (at fair premium)."""
    need = season_requirement(book["month_limit"], book["month_el"], book["monthly"], 0.0, reserve=reserve)
    return float(need.sum()) * (hurdle - rate) * days / 365.0


# ---------------------------------------------------------------------------------------------
# Tables
# ---------------------------------------------------------------------------------------------
def bridge(comp: dict, ranch: dict) -> pd.DataFrame:
    """From doc 35's published figure to doc 26's, one input at a time."""
    hold = season_hold_years(ranch["active_months"])
    spread = DOC26_HURDLE - KALSHI_RATE
    lam = break_even(ranch, DOC26_HURDLE)
    coll_peak = float(season_requirement(ranch["month_limit"], ranch["month_el"], ranch["monthly"],
                                         reserve=False).max())
    full_peak = float(season_requirement(ranch["month_limit"], ranch["month_el"], ranch["monthly"]).max())
    steps = [
        ("0", "Doc 35 as published: Companion hedges, each month's collateral locked 31.6 days, 8% required return",
         legs_time_value(comp["legs"], DOC35_DAYS, DOC35_HURDLE), "fair premium"),
        ("1", "Required return 8% to 12% (doc 26's maker)",
         legs_time_value(comp["legs"], DOC35_DAYS, DOC26_HURDLE), "fair premium"),
        ("2", "Book: Companion hedges to doc 26's ranch puts (collateral per $1 of premium "
              f"{(comp['limit'] - comp['premium']) / comp['premium']:.2f} to {ranch['limit'] - 1:.2f})",
         collateral_time_value(ranch["limit"], 1.0, DOC35_DAYS, DOC26_HURDLE), "fair premium"),
        ("3", "Hold: each month's collateral for 31.6 days to the peak month's collateral for the whole "
              f"season plus a month ({hold * 12:.0f} months)",
         coll_peak * spread * hold, "fair premium"),
        ("4", "Add doc 26's reserve: the 1-in-200 loss on months already settled "
              f"(requirement {coll_peak:.2f} to {full_peak:.2f} per $1 of expected payout)",
         full_peak * spread * hold, "fair premium"),
        ("5", f"Solve for the break-even price (a {100 * lam:.1f}% load lowers the collateral a little)",
         lam, "fair premium"),
        ("6", "Doc 26 as published: the same cost as a share of the loaded premium",
         lam / (1 + lam), "loaded premium"),
    ]
    df = pd.DataFrame(steps, columns=["step", "change", "capital_cost", "share_of"])
    df["times_previous"] = df["capital_cost"] / df["capital_cost"].shift(1)
    return df


def grid(comp: dict, ranch: dict) -> pd.DataFrame:
    """Each book under each convention, at four required returns."""
    rows = []
    for h in HURDLES:
        for key, b in (("companion", comp), ("ranch_puts", ranch)):
            lam = break_even(b, h)
            rows.append({
                "book": key, "required_return": h,
                "collateral_per_premium": (b["limit"] - b["premium"]) / b["premium"],
                "doc35_monthly_collateral_pct_fair": 100 * (
                    legs_time_value(b["legs"], DOC35_DAYS, h) if "legs" in b
                    else collateral_time_value(b["limit"], b["premium"], DOC35_DAYS, h)),
                "doc26_season_peak_pct_fair": 100 * lam,
                "doc26_season_peak_pct_loaded": 100 * lam / (1 + lam),
                "doc26_collateral_only_pct_fair": 100 * break_even(b, h, reserve=False),
                "hold_years": season_hold_years(b["active_months"]),
            })
    return pd.DataFrame(rows)


def profile(ranch: dict) -> pd.DataFrame:
    """Doc 26's ranch maker month by month: collateral, the reserve for months already settled, and
    three ways to charge for them (12% required return, fair premium)."""
    coll = season_requirement(ranch["month_limit"], ranch["month_el"], ranch["monthly"], reserve=False)
    full = season_requirement(ranch["month_limit"], ranch["month_el"], ranch["monthly"])
    months = ["Nov", "Dec", "Jan", "Feb"][:len(coll)]
    df = pd.DataFrame({"month": months, "collateral_net_of_premium": coll, "reserve_for_settled_months": full - coll,
                       "requirement": full})
    return df


def auto_block(b: pd.DataFrame, g: pd.DataFrame, pr: pd.DataFrame, comp: dict, ranch: dict) -> str:
    L = ["**Table A. From doc 35's figure to doc 26's, one input at a time.** Capital cost as a share of the "
         "premium. Kalshi's 3.50% interest is credited throughout.", "",
         "| Step | What changes | Capital cost | Share of | Times the previous step |", "|---|---|---|---|---|"]
    for r in b.itertuples():
        mult = "" if not np.isfinite(r.times_previous) else f"{r.times_previous:.2f}"
        L.append(f"| {r.step} | {r.change} | {100 * r.capital_cost:.2f}% | {r.share_of} | {mult} |")
    total = b["capital_cost"].iloc[-1] / b["capital_cost"].iloc[0]
    L += ["", f"The published figures differ by a factor of {total:.1f}. Steps 1 to 4 account for it: "
          f"required return {b['times_previous'].iloc[1]:.2f}, book {b['times_previous'].iloc[2]:.2f}, "
          f"hold {b['times_previous'].iloc[3]:.2f}, reserve {b['times_previous'].iloc[4]:.2f}. "
          "Steps 5 and 6 are bookkeeping.", ""]

    L += ["**Table B. Each book under each convention.** Percent of the fair premium (expected payout). "
          "\"Monthly collateral\" is doc 35's convention: only cash posted at the exchange, each month's "
          "locked 31.6 days. \"Season peak\" is doc 26's: the peak of collateral plus a 1-in-200 reserve for "
          "months already settled, charged for the whole season plus a month, at the break-even price. "
          f"For the Companion book the reserve is read off {comp['n_years']} years of history, which cannot "
          "show a 1-in-200 loss, so that cell is a lower bound.", "",
          "| Book | Collateral per $1 of premium | Required return | Monthly collateral (doc 35) | "
          "Season peak, collateral only | Season peak with reserve (doc 26) | Same, % of loaded premium |",
          "|---|---|---|---|---|---|---|"]
    label = {"companion": "PRF Companion hedges", "ranch_puts": "Ranch puts, south-central Nov-Feb"}
    for r in g.itertuples():
        L.append(f"| {label[r.book]} | {r.collateral_per_premium:.2f} | {100 * r.required_return:.1f}% | "
                 f"{r.doc35_monthly_collateral_pct_fair:.2f}% | {r.doc26_collateral_only_pct_fair:.2f}% | "
                 f"{r.doc26_season_peak_pct_fair:.2f}% | {r.doc26_season_peak_pct_loaded:.2f}% |")
    L.append("")

    h = DOC26_HURDLE
    monthly_full = monthly_requirement_cost(ranch, h)
    monthly_coll = monthly_requirement_cost(ranch, h, reserve=False)
    peak = break_even(ranch, h)
    L += ["**Table C. Doc 26's ranch maker month by month.** Per $1 of the season's expected payout, at the "
          "fair premium.", "",
          "| Month | Collateral net of premium | Reserve for months already settled (1-in-200) | Requirement |",
          "|---|---|---|---|"]
    for r in pr.itertuples():
        L.append(f"| {r.month} | {r.collateral_net_of_premium:.2f} | {r.reserve_for_settled_months:.2f} | "
                 f"{r.requirement:.2f} |")
    share = float(pr["reserve_for_settled_months"].iloc[-1] / pr["requirement"].iloc[-1])
    risk = ranch["risk"]
    lam_m, lam_i = ic.solve_break_even(MAKER, risk), ic.solve_break_even("insurer_lean", risk)
    cap_m = ic.capital_terms(MAKER, risk, lam_m)["capital_peak_per_el"] / (1 + lam_m)
    cap_i = ic.capital_terms("insurer_lean", risk, lam_i)["capital_peak_per_el"] / (1 + lam_i)
    L += ["", f"The requirement peaks in the last month, and {100 * share:.0f}% of that peak is the reserve, "
          "not Kalshi collateral. At their break-even prices doc 26's maker holds "
          f"{cap_m:.2f} per $1 of premium and its lean carrier, which holds only a 1-in-200 season reserve, "
          f"{cap_i:.2f}: full collateral adds {100 * (cap_m / cap_i - 1):.0f}% to the capital of a seller that "
          "already reserves for the season.", "",
          "Three ways to charge the maker's requirement at a 12% required return, as a percent of the fair "
          "premium:", "",
          "| How the requirement is charged | Capital cost |", "|---|---|",
          f"| Peak requirement for the whole season plus a month, at the break-even price (doc 26 as published) | {100 * peak:.2f}% |",
          f"| Each month's requirement (collateral plus reserve) for 31.6 days, at the fair premium | {100 * monthly_full:.2f}% |",
          f"| Each month's collateral only for 31.6 days, at the fair premium (doc 35's convention, simple carry) | {100 * monthly_coll:.2f}% |"]
    return "\n".join(L)


def main(argv=None) -> int:
    t0 = time.time()
    comp, ranch = companion_book(), ranch_book()
    b, g, pr = bridge(comp, ranch), grid(comp, ranch), profile(ranch)

    # the two ends must be the published figures
    pub35 = pd.read_csv(PROCESSED / "cost_of_capital_project.csv")
    pub35 = pub35[(pub35["item"] == "companion:book") & (pub35["role"] == "kalshi_underwriter")
                  & (pub35["regime"] == "rolling") & np.isclose(pub35["hurdle"], DOC35_HURDLE)]
    pub26 = pd.read_csv(PROCESSED / "intermediary_economics.csv")
    pub26 = pub26[(pub26["book"] == "ranch_sc") & (pub26["structure"] == MAKER)]
    got35, want35 = 100 * b["capital_cost"].iloc[0], float(pub35["load_pct_of_fair_premium"].iloc[0])
    got26, want26 = b["capital_cost"].iloc[-1], float(pub26["capital_cost_per_prem"].iloc[0])
    print(f"doc 35 published {want35:.4f}% of fair premium, rebuilt {got35:.4f}%")
    print(f"doc 26 published {100 * want26:.4f}% of loaded premium, rebuilt {100 * got26:.4f}%")
    if abs(got35 - want35) > 1e-3 or abs(got26 - want26) > 1e-4:
        raise AssertionError("the bridge does not start or end at the published figures")

    b.to_csv(PROCESSED / "capital_reconciliation_bridge.csv", index=False)
    g.to_csv(PROCESSED / "capital_reconciliation_grid.csv", index=False)
    pr.to_csv(PROCESSED / "capital_reconciliation_profile.csv", index=False)
    block = auto_block(b, g, pr, comp, ranch)
    print(block)
    if DOC.exists():
        write_auto_block(DOC, NAME, block)
        print(f"updated {DOC.name} AUTO block")
    else:
        print(f"{DOC} missing; AUTO block not written")
    print(f"done in {time.time() - t0:.0f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
