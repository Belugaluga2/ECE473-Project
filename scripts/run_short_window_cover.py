"""Short-window rain cover at the study farms: base rates and fair prices from MRMS (doc 41 input).

Why. Kalshi's point-settled rain class (doc 40; rulebook USPRECIPTOTAL2) and its "Cover" page
sell rain over a window of hours to days at one MRMS grid cell. The project only modelled months
of drought. A day-to-week window matches a different farm risk: rain on cut hay while it cures,
rain inside a herbicide's rain-free period, a lost harvest, shipping or market day. This script
measures how often such a window gets rain at each study farm, which is the climatological fair
price of a contract that pays when it does.

Data. data/processed/mrms_daily_points.csv (committed by scripts/pull_mrms_points.py): NOAA MRMS
Multi-Sensor QPE Pass 2, 24-hour totals ending 06:00 UTC, at each farm point. A file ending 06:00
UTC on date D holds rain on local day D-1 (midnight to midnight Central Standard Time, an hour off
in the Mountain and Eastern zones); doc 40's independent check confirmed the previous-day
alignment. Rain days 2020-11-01 to 2026-10-31 (the last file is 2026-10-31, so 2026-10-31 itself
is missing); three files are missing (2020-10-26, 2021-07-19, 2021-09-29). Six years: every rate
here is a short-record estimate and the per-year range is reported beside it.

Each farm site has one MRMS point: the farm points of farms.yaml (DFW_hay and DFW_graze, for
example) share a county point, and the values are identical, so rows are per site. ORD has a farm
point but no farm in farms.yaml.

For each site, start month, threshold (0.10, 0.25 and 0.50 inch, "at least") and window length
(1, 3 and 5 consecutive days) it computes, over every window starting in that month with no
missing day:
  rule "day"          (1-day windows) the day's rain >= threshold
  rule "any_day"      at least one day in the window has rain >= threshold
  rule "window_total" the window's total rain >= threshold; what a Kalshi contract on a 72- or
                      120-hour window would settle on (a window total is never below its largest
                      day, so this is at least the any_day rate)
prob is the share of windows that qualify; fair_price_per_100 = 100 x prob is the climatological
price of a $100 payout with no load, fee or forecast. prob_year_min/max is the range of the same
rate computed within each calendar year. Windows are assigned to the month they start in.

Second output: a rough value of cover for the four hay farms, as an illustration. Inputs are the
constants under "Hay value example" with their sources; the loss shares are rough and UNVERIFIED.
It also shows what forecast conditioning does: if the grower cuts only when a calibrated forecast
of the curing window is at most 20%, the rain rate in the windows actually cut (and so the price a
maker seeing the same forecast would charge) is far below climatology. That part is a model with
an assumed forecast skill (FORECAST_BSS), not a measurement.

Outputs:
  data/processed/short_window_cover_rates.csv      base rates (long format)
  data/processed/short_window_cover_hay_value.csv  hay illustration

Usage: python scripts/run_short_window_cover.py   (about 2 s; committed data only)
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
MRMS_CSV = PROCESSED / "mrms_daily_points.csv"
FARMS_YAML = ROOT / "data" / "scenarios" / "farms.yaml"
OUT_RATES = PROCESSED / "short_window_cover_rates.csv"
OUT_HAY = PROCESSED / "short_window_cover_hay_value.csv"

FIRST_DAY = "2020-11-01"
LAST_DAY = "2026-10-31"
THRESHOLDS_IN = (0.10, 0.25, 0.50)
WINDOWS_DAYS = (1, 3, 5)
MM_PER_IN = 25.4
EPS_MM = 1e-6   # MRMS values are stored to 0.01 mm; 0.10 in = 2.54 mm exactly

MONTH_NAMES = {0: "all", 1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun", 7: "Jul", 8: "Aug",
               9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"}

# ---------------------------------------------------------------- Hay value example (rough)
# Cuttings: bermudagrass hay is cut every 30-35 days (Texas A&M AgriLife, "Hay Production in Texas",
# https://overton.tamu.edu/files/2012/08/viewpdf_2853_94340.pdf); a May-September season gives about
# four. CUTTINGS_PER_YEAR is our assumption from that interval, not a published count.
CUTTINGS_PER_YEAR = 4
# Curing window: 3 to 5 days to cut, dry and bale (University of Georgia Forages, Harvest
# Management, https://georgiaforages.caes.uga.edu/management/harvest-management.html). The example
# uses 3 days for warm-season grass hay.
CURING_DAYS = 3
EVENT_THRESHOLD_IN = 0.25
# Share of a cutting's value lost when at least 0.25 inch falls in the curing window. ROUGH,
# UNVERIFIED, bracketed by:
#   - Purdue (via Texas A&M Forage Fax, Corriher-Olson 2023, https://foragefax.tamu.edu/rained-on-hay):
#     3.5% dry-matter loss per inch on undried windrowed hay and 5 points of TDN per inch;
#     0.25 inch is about 1% DM plus about 1.25 TDN points (about 2-3% of a 50%-TDN hay's energy).
#   - Collins (via Rankin and Undersander, UW Focus on Forage 2:4, 2000,
#     https://fyi.extension.wisc.edu/forage/files/2014/01/Raindam.pdf): 22% DM loss for 1 inch on
#     alfalfa after one day of curing against 6.3% with no rain; 4-13% for 0.7 inch (Rotz, Michigan).
#   - A one-grade drop in Texas bermudagrass large rounds (fair to utility) is roughly 15-25% of
#     price in 2025 USDA AMS Texas Direct Hay reports (search snippet, UNVERIFIED).
LOSS_SHARE = {"low": 0.03, "central": 0.08, "high": 0.20}
HAY_MONTHS = (5, 6, 7, 8, 9)
# Forecast conditioning (an illustration, not a forecast archive). A calibrated probability forecast
# f with Brier skill score BSS against climatology p has mean p and variance BSS x p(1-p) (the
# resolution term of the Brier decomposition). f is modelled as Beta with that mean and variance.
# The grower cuts only when f <= CUT_IF_FORECAST_AT_MOST; the rain rate in those windows is
# E[f | f <= cut], which is what a maker who sees the same forecast would price.
# BSS 0.42: share of New York rain-day variance in the day-ahead Kalshi price (doc 37, numbers table,
# 1 - 0.143 / (0.451 x 0.549)). 0.25 is our assumption for a 3-day window, whose days 2-3 are less
# skilful. Neither was measured at the farms.
FORECAST_BSS = {"bss42": 0.42, "bss25": 0.25}
CUT_IF_FORECAST_AT_MOST = 0.20


def load_daily(path: Path = MRMS_CSV) -> pd.DataFrame:
    """Daily MRMS at each site's farm point, one column per site, indexed by local rain day (NaN if missing)."""
    d = pd.read_csv(path)
    d = d[d["point_id"].str.endswith("_farm")].copy()
    d.loc[d["status"] != "ok", "mm_point"] = np.nan
    d["rain_day"] = pd.to_datetime(d["date"]) - pd.Timedelta(days=1)
    wide = d.pivot(index="rain_day", columns="point_id", values="mm_point")
    wide.columns = [c.removesuffix("_farm") for c in wide.columns]
    days = pd.date_range(FIRST_DAY, LAST_DAY, freq="D")
    return wide.reindex(days).sort_index(axis=1)


def farm_ids_by_site(path: Path = FARMS_YAML) -> dict[str, str]:
    farms = yaml.safe_load(path.read_text(encoding="utf-8"))
    farms = farms["farms"] if isinstance(farms, dict) else farms
    out: dict[str, list[str]] = {}
    for f in farms:
        out.setdefault(f["site"], []).append(f["farm_id"])
    return {k: ";".join(v) for k, v in out.items()}


def window_events(mm: pd.Series, threshold_in: float, days: int) -> pd.DataFrame:
    """For each start day: any_day and window_total events over `days` days, NaN if any day is missing.

    mm is daily rain in mm on a complete daily index. Windows that run past the end of the series
    are NaN.
    """
    thr = threshold_in * MM_PER_IN - EPS_MM
    v = mm.to_numpy(dtype=float)
    n = len(v)
    any_day = np.full(n, np.nan)
    total = np.full(n, np.nan)
    for s in range(n - days + 1):
        w = v[s:s + days]
        if np.isnan(w).any():
            continue
        any_day[s] = float(w.max() >= thr)
        total[s] = float(w.sum() >= thr)
    return pd.DataFrame({"any_day": any_day, "window_total": total}, index=mm.index)


def rates(daily: pd.DataFrame, farm_ids: dict[str, str] | None = None) -> pd.DataFrame:
    farm_ids = farm_ids or {}
    rows = []
    for site in daily.columns:
        mm = daily[site]
        for thr in THRESHOLDS_IN:
            for L in WINDOWS_DAYS:
                ev = window_events(mm, thr, L)
                rules = ["any_day"] if L == 1 else ["any_day", "window_total"]
                for rule in rules:
                    s = ev[rule].dropna()
                    frame = pd.DataFrame({"y": s.to_numpy(), "month": s.index.month, "year": s.index.year})
                    for month in [0] + list(range(1, 13)):
                        f = frame if month == 0 else frame[frame["month"] == month]
                        if f.empty:
                            continue
                        by_year = f.groupby("year")["y"].mean()
                        p = float(f["y"].mean())
                        rows.append({
                            "site": site, "point_id": f"{site}_farm", "farm_ids": farm_ids.get(site, "none"),
                            "month": month, "month_name": MONTH_NAMES[month], "threshold_in": thr,
                            "window_days": L, "rule": "day" if L == 1 else rule,
                            "n_windows": int(len(f)), "n_years": int(f["year"].nunique()),
                            "prob": round(p, 4), "fair_price_per_100": round(100 * p, 2),
                            "prob_year_min": round(float(by_year.min()), 4),
                            "prob_year_max": round(float(by_year.max()), 4),
                        })
    return pd.DataFrame(rows)


def forecast_conditioned(p: float, bss: float, cut: float) -> tuple[float, float]:
    """Share of windows with forecast f <= cut, and the event rate among them, for a calibrated Beta forecast.

    f ~ Beta(a, b) with mean p and variance bss x p(1-p), so a + b = 1/bss - 1. Calibration means
    P(event | f) = f, hence P(event | f <= cut) = E[f | f <= cut] = p x I_cut(a+1, b) / I_cut(a, b).
    """
    if not 0 < p < 1:
        return (1.0 if p == 0 else 0.0), p
    from scipy.stats import beta as beta_dist

    k = 1.0 / bss - 1.0
    a, b = p * k, (1 - p) * k
    share = float(beta_dist.cdf(cut, a, b))
    if share <= 0:
        return 0.0, float("nan")
    return share, float(p * beta_dist.cdf(cut, a + 1, b) / share)


def hay_value(rates_df: pd.DataFrame, farms_path: Path = FARMS_YAML) -> pd.DataFrame:
    """Rough value of 3-day, 0.25-inch cover on one cutting at each hay farm, May to September."""
    farms = yaml.safe_load(farms_path.read_text(encoding="utf-8"))
    farms = farms["farms"] if isinstance(farms, dict) else farms
    rows = []
    for f in farms:
        if f.get("intended_use") != "haying":
            continue
        tons_per_acre_year = float(f["expected_production"]["value"])
        usd_per_ton = float(f["expected_value_usd_per_acre"]) / tons_per_acre_year
        cutting_value = f["insured_acres"] * tons_per_acre_year / CUTTINGS_PER_YEAR * usd_per_ton
        for m in HAY_MONTHS:
            r = rates_df[(rates_df["site"] == f["site"]) & (rates_df["month"] == m)
                         & (rates_df["threshold_in"] == EVENT_THRESHOLD_IN)
                         & (rates_df["window_days"] == CURING_DAYS) & (rates_df["rule"] == "window_total")]
            p = float(r["prob"].iloc[0])
            row = {"farm_id": f["farm_id"], "site": f["site"], "month": m, "month_name": MONTH_NAMES[m],
                   "acres": f["insured_acres"], "tons_per_cutting": round(f["insured_acres"] * tons_per_acre_year
                                                                         / CUTTINGS_PER_YEAR, 1),
                   "usd_per_ton": round(usd_per_ton, 2), "cutting_value_usd": round(cutting_value, 0),
                   "p_event_climatology": p}
            for k, share in LOSS_SHARE.items():
                limit = share * cutting_value
                row[f"loss_if_event_{k}_usd"] = round(limit, 0)
                row[f"expected_loss_{k}_usd"] = round(p * limit, 0)
            row["fair_rate_on_line"] = p
            for k, bss in FORECAST_BSS.items():
                share, p_cut = forecast_conditioned(p, bss, CUT_IF_FORECAST_AT_MOST)
                row[f"share_windows_cuttable_{k}"] = round(share, 3)
                row[f"p_event_if_cut_{k}"] = round(p_cut, 3)
                row[f"expected_loss_central_if_cut_{k}_usd"] = round(p_cut * row["loss_if_event_central_usd"], 0)
            rows.append(row)
    return pd.DataFrame(rows)


def main() -> int:
    daily = load_daily()
    r = rates(daily, farm_ids_by_site())
    r.to_csv(OUT_RATES, index=False)
    h = hay_value(r)
    h.to_csv(OUT_HAY, index=False)
    n_days = int(daily.notna().all(axis=1).sum())
    print(f"wrote {OUT_RATES.relative_to(ROOT)} ({len(r)} rows) and {OUT_HAY.relative_to(ROOT)} ({len(h)} rows); "
          f"{len(daily)} rain days {FIRST_DAY} to {LAST_DAY}, {n_days} complete at all sites")
    view = r[(r["month"] == 0)].pivot_table(index="site", columns=["threshold_in", "window_days", "rule"],
                                            values="prob")
    with pd.option_context("display.width", 200, "display.max_columns", 30):
        print(view.round(3))
    return 0


if __name__ == "__main__":
    sys.exit(main())
