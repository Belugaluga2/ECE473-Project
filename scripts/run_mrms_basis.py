"""Doc 40: does settling at the farm (NOAA MRMS) track the farm's PRF rain better than the airport gauge?

Kalshi's monthly rain ladders settle on an airport gauge 26 to 55 miles from the project's farms.
Docs 07 and 16 found that this distance is the largest single loss of hedge fit. On 2026-11-19
Kalshi certified custom rain contracts that settle on NOAA's MRMS radar-and-gauge rainfall for the
0.01-degree cell containing any point in the contiguous United States (rulebook USPRECIPTOTAL2).
This script asks what that settlement source would have been worth, using MRMS history at each
farm (`scripts/pull_mrms_points.py`).

For each of the eight study sites and every month from November 2020 to September 2026:

  target        rain on the farm's 0.25-degree PRF grid cell (NCEI nClimGrid, the index PRF pays on
                from crop year 2027), as a share of that cell's normal for the calendar month
  airport       the Kalshi settlement station's gauge, as a share of the station's own normal
  MRMS at farm  MRMS in the cell containing the farm point, as a share of the PRF cell's normal
  MRMS cell     the mean of MRMS over the farm's whole PRF cell (625 MRMS cells), same normal
  MRMS at airport   MRMS in the cell containing the gauge, against the gauge itself (a check on MRMS)

Scores, monthly and for PRF's two-month intervals:
  correlation with the target, and the root-mean-square gap in index points;
  hedge effectiveness (HE = 1 - Var(target payout - hedge payout) / Var(target payout)) of a
  PRF-style payout at 90% coverage, max(0, (0.9 - index) / 0.9), paid on each source, with the
  hedge ratio fixed at one (nothing is fitted) and with one ratio fitted on the other years
  (leave one year out). Intervals come from resampling whole years.

Six years of MRMS is a short record: these are first-look numbers, not the 1951-2025 holdout the
project's other HE figures use, and the two cannot be compared level for level. The comparison
that holds is airport against MRMS on the same months.

Inputs (committed): data/processed/mrms_daily_points.csv, ncei_monthly_precip_grids.parquet,
station_monthly_precip.csv, station_daily_precip_study.parquet, study_grids.csv.
Outputs: data/processed/mrms_basis_{monthly,scores,check}.csv, docs/figures/mrms_basis.png and the
AUTO block of docs/analysis/40_point_settled_rain_contracts.md.

Usage: python scripts/run_mrms_basis.py [--no-figure]      (about 10 s, no network)
"""
from __future__ import annotations

import argparse
import sys
import time

import numpy as np
import pandas as pd

from agri_hedge.config import DOCS, FIGURES, PROCESSED
from agri_hedge.docs_util import write_auto_block

DOC = DOCS / "analysis" / "40_point_settled_rain_contracts.md"
TAG = "mrms basis (scripts/run_mrms_basis.py)"
NORMAL_YEARS = (1991, 2020)
COVERAGE = 0.90
START, END = "2020-11", "2026-09"            # first full month of MRMS Pass 2; last month of committed station data
MAX_MISSING_DAYS = 2
MM_PER_INCH = 25.4
SEED, N_BOOT = 473, 2000
INTERVALS = [(m, m % 12 + 1) for m in range(1, 12)]                 # PRF's eleven two-month intervals (Jan-Feb ... Nov-Dec)
SEASONS = {"all months": range(1, 13), "Nov-Feb": (11, 12, 1, 2), "Mar-May": (3, 4, 5), "Jun-Sep": (6, 7, 8, 9)}
SOURCES = {"airport": "Airport gauge (today's contract)", "mrms_farm": "MRMS at the farm point",
           "mrms_cell": "MRMS averaged over the farm's PRF cell"}
SITE_ORDER = ["DFW", "SAT", "OKC", "SGF", "DEN", "ABQ", "TPA", "ORD"]


# ---------------------------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------------------------
def mrms_monthly() -> pd.DataFrame:
    """Monthly MRMS inches per point. A file's 24 hours end at 06:00 UTC, so it is the local day before."""
    d = pd.read_csv(PROCESSED / "mrms_daily_points.csv", parse_dates=["date"])
    d["local"] = d["date"] - pd.Timedelta(days=1)
    d["ym"] = d["local"].dt.to_period("M")
    d["ok"] = (d["status"] == "ok") & d["mm_point"].notna()
    g = d.groupby(["point_id", "ym"]).agg(
        mrms_point_in=("mm_point", lambda v: v.sum(min_count=1) / MM_PER_INCH),
        mrms_cell_in=("mm_prf_cell", lambda v: v.sum(min_count=1) / MM_PER_INCH),
        days_ok=("ok", "sum"), days=("ok", "size")).reset_index()
    g["days_in_month"] = g["ym"].dt.days_in_month
    g["missing"] = g["days_in_month"] - g["days_ok"]
    # scale a month with one or two missing days up to the full month; drop months with more
    scale = g["days_in_month"] / g["days_ok"].clip(lower=1)
    g.loc[g["missing"] > 0, ["mrms_point_in", "mrms_cell_in"]] = g.loc[
        g["missing"] > 0, ["mrms_point_in", "mrms_cell_in"]].mul(scale[g["missing"] > 0], axis=0)
    return g[g["missing"] <= MAX_MISSING_DAYS]


def normals(df: pd.DataFrame, key: str) -> pd.DataFrame:
    """1991-2020 mean inches by calendar month."""
    x = df[df["year"].between(*NORMAL_YEARS)]
    return x.groupby([key, "month"])["precip_in"].mean().rename("normal_in").reset_index()


def site_panel() -> pd.DataFrame:
    """One row per site and month: target, airport, MRMS (inches and index)."""
    grids = pd.read_csv(PROCESSED / "study_grids.csv")
    farm_grid = grids[grids["role"] == "farm"].set_index("site")["grid_id"].astype(int)
    ncei = pd.read_parquet(PROCESSED / "ncei_monthly_precip_grids.parquet", columns=["grid_id", "year", "month", "precip_in"])
    ncei = ncei[ncei["grid_id"].isin(farm_grid.to_numpy())]
    stn = pd.read_csv(PROCESSED / "station_monthly_precip.csv", usecols=["station_key", "year", "month", "precip_in", "n_missing"])
    stn = stn[stn["station_key"].isin(farm_grid.index)]
    n_grid, n_stn = normals(ncei, "grid_id"), normals(stn, "station_key")
    m = mrms_monthly()
    rows = []
    for site, gid in farm_grid.items():
        t = ncei[ncei["grid_id"] == gid].merge(n_grid[n_grid["grid_id"] == gid], on=["grid_id", "month"])
        t = t.rename(columns={"precip_in": "target_in", "normal_in": "target_normal_in"})[
            ["year", "month", "target_in", "target_normal_in"]]
        a = stn[(stn["station_key"] == site) & (stn["n_missing"] <= MAX_MISSING_DAYS)].merge(
            n_stn[n_stn["station_key"] == site], on=["station_key", "month"])
        a = a.rename(columns={"precip_in": "airport_in", "normal_in": "airport_normal_in"})[
            ["year", "month", "airport_in", "airport_normal_in"]]
        f = m[m["point_id"] == f"{site}_farm"].assign(year=lambda x: x["ym"].dt.year, month=lambda x: x["ym"].dt.month)
        f = f.rename(columns={"mrms_point_in": "mrms_farm_in", "mrms_cell_in": "mrms_cell_in"})[
            ["year", "month", "mrms_farm_in", "mrms_cell_in"]]
        s = m[m["point_id"] == f"{site}_station"].assign(year=lambda x: x["ym"].dt.year, month=lambda x: x["ym"].dt.month)
        s = s.rename(columns={"mrms_point_in": "mrms_airport_in"})[["year", "month", "mrms_airport_in"]]
        p = t.merge(a, on=["year", "month"]).merge(f, on=["year", "month"]).merge(s, on=["year", "month"])
        p.insert(0, "site", site)
        rows.append(p)
    p = pd.concat(rows, ignore_index=True)
    ym = p["year"].astype(str) + "-" + p["month"].astype(str).str.zfill(2)
    p = p[(ym >= START) & (ym <= END)].reset_index(drop=True)
    return add_indexes(p)


def add_indexes(p: pd.DataFrame) -> pd.DataFrame:
    p = p.copy()
    p["target"] = p["target_in"] / p["target_normal_in"]
    p["airport"] = p["airport_in"] / p["airport_normal_in"]
    p["mrms_farm"] = p["mrms_farm_in"] / p["target_normal_in"]
    p["mrms_cell"] = p["mrms_cell_in"] / p["target_normal_in"]
    return p


def two_month(p: pd.DataFrame) -> pd.DataFrame:
    """PRF's eleven two-month intervals: sums of inches over sums of normals, labelled by the first month."""
    q = p.copy()
    q["t"] = q["year"] * 12 + q["month"] - 1
    nxt = q.assign(t=q["t"] - 1)
    cols = ["target_in", "target_normal_in", "airport_in", "airport_normal_in", "mrms_farm_in", "mrms_cell_in",
            "mrms_airport_in"]
    j = q.merge(nxt[["site", "t"] + cols], on=["site", "t"], suffixes=("", "_next"))
    j = j[j["month"] <= 11].copy()                                  # Dec-Jan is not a PRF interval
    for c in cols:
        j[c] = j[c] + j[c + "_next"]
    return add_indexes(j[["site", "year", "month"] + cols])


# ---------------------------------------------------------------------------------------------
# Scores
# ---------------------------------------------------------------------------------------------
def payout(index: pd.Series | np.ndarray) -> np.ndarray:
    """PRF's payout factor at 90% coverage: the shortfall below 90% of normal, as a share of 90%."""
    return np.clip((COVERAGE - np.asarray(index, float)) / COVERAGE, 0.0, None)


def he(target: np.ndarray, hedge: np.ndarray, ratio: float = 1.0) -> float:
    v = np.var(target)
    return float(1.0 - np.var(target - ratio * hedge) / v) if v > 0 else float("nan")


def fit_ratio(target: np.ndarray, hedge: np.ndarray) -> float:
    c = np.cov(hedge, target)
    return float(c[0, 1] / c[0, 0]) if c[0, 0] > 0 else 0.0


def he_loyo(df: pd.DataFrame, source: str) -> float:
    """HE with one hedge ratio fitted on every other year (all sites pooled), applied to the held-out year."""
    t, h = payout(df["target"]), payout(df[source])
    years = df["year"].to_numpy()
    resid = np.empty(len(df))
    for y in np.unique(years):
        test = years == y
        resid[test] = t[test] - fit_ratio(t[~test], h[~test]) * h[test]
    return float(1.0 - np.var(resid) / np.var(t)) if np.var(t) > 0 else float("nan")


def he_site_loyo(df: pd.DataFrame, source: str) -> float:
    """HE with a hedge ratio fitted for each site on that site's other years, applied to the held-out year.

    This is the most favourable out-of-sample treatment of a source whose payout is mis-scaled at
    some sites: each site gets its own ratio, and no ratio sees the year it is scored on."""
    t, h = payout(df["target"]), payout(df[source])
    years, sites = df["year"].to_numpy(), df["site"].to_numpy()
    resid = np.empty(len(df))
    for s in np.unique(sites):
        at = sites == s
        for y in np.unique(years[at]):
            test, train = at & (years == y), at & (years != y)
            resid[test] = t[test] - fit_ratio(t[train], h[train]) * h[test]
    return float(1.0 - np.var(resid) / np.var(t)) if np.var(t) > 0 else float("nan")


def score(df: pd.DataFrame, source: str) -> dict:
    t, h = payout(df["target"]), payout(df[source])
    pays = t > 0
    return {"n": len(df), "target_pay_share": float(pays.mean()),
            "corr_index": float(np.corrcoef(df["target"], df[source])[0, 1]),
            "rmse_index_points": float(100 * np.sqrt(np.mean((df["target"] - df[source]) ** 2))),
            "he_unit": he(t, h), "he_loyo": he_loyo(df, source),
            "he_site_loyo": he_site_loyo(df, source) if df["site"].nunique() > 1 else float("nan"),
            "miss_share": float((pays & (h == 0)).sum() / max(pays.sum(), 1)),          # target pays, hedge pays nothing
            "false_share": float(((~pays) & (h > 0)).sum() / max((h > 0).sum(), 1))}    # hedge pays, target does not


def _year_arrays(df: pd.DataFrame, cols: list[str]) -> list[np.ndarray]:
    return [g[cols].to_numpy(float) for _, g in df.groupby("year")]


def boot(df: pd.DataFrame, source: str, key: str, rng: np.random.Generator, n: int = N_BOOT) -> tuple[float, float]:
    """90% interval for one score, resampling whole years with replacement."""
    blocks = _year_arrays(df, ["target", source])
    vals = []
    for _ in range(n):
        s = np.vstack([blocks[k] for k in rng.integers(0, len(blocks), len(blocks))])
        vals.append(he(payout(s[:, 0]), payout(s[:, 1])) if key == "he_unit"
                    else float(np.corrcoef(s[:, 0], s[:, 1])[0, 1]))
    lo, hi = np.nanquantile(vals, [0.05, 0.95])
    return float(lo), float(hi)


def diff_boot(df: pd.DataFrame, a: str, b: str, rng: np.random.Generator, n: int = N_BOOT) -> tuple[float, float, float]:
    """Unit-ratio HE of source a minus source b: point estimate and 90% interval over resampled years."""
    blocks = _year_arrays(df, ["target", a, b])
    vals = []
    for _ in range(n):
        s = np.vstack([blocks[k] for k in rng.integers(0, len(blocks), len(blocks))])
        t = payout(s[:, 0])
        vals.append(he(t, payout(s[:, 1])) - he(t, payout(s[:, 2])))
    t = payout(df["target"])
    lo, hi = np.nanquantile(vals, [0.05, 0.95])
    return he(t, payout(df[a])) - he(t, payout(df[b])), float(lo), float(hi)


def all_scores(monthly: pd.DataFrame, bimonthly: pd.DataFrame, rng) -> pd.DataFrame:
    rows = []
    for horizon, df in (("one month", monthly), ("two months", bimonthly)):
        for season, months in SEASONS.items():
            d = df[df["month"].isin(list(months))]
            for site in ["all sites"] + SITE_ORDER:
                x = d if site == "all sites" else d[d["site"] == site]
                if len(x) < 12:
                    continue
                for src in SOURCES:
                    r = {"horizon": horizon, "season": season, "site": site, "source": src, **score(x, src)}
                    if site == "all sites":
                        r["he_unit_lo"], r["he_unit_hi"] = boot(x, src, "he_unit", rng)
                        r["corr_lo"], r["corr_hi"] = boot(x, src, "corr", rng)
                    rows.append(r)
    return pd.DataFrame(rows)


def leave_out(p: pd.DataFrame) -> pd.DataFrame:
    """One-month HE at a ratio of one with each site, and then each calendar year, left out."""
    rows = []
    for kind, col in (("site", "site"), ("year", "year")):
        for v in sorted(p[col].unique()):
            d = p[p[col] != v]
            t = payout(d["target"])
            r = {"left_out": kind, "value": str(v), "n": len(d)}
            r.update({src: he(t, payout(d[src])) for src in SOURCES})
            rows.append(r)
    return pd.DataFrame(rows)


def mrms_check(p: pd.DataFrame) -> pd.DataFrame:
    """MRMS in the gauge's own cell against the gauge: monthly correlation and bias, and daily correlation."""
    daily_m = pd.read_csv(PROCESSED / "mrms_daily_points.csv", parse_dates=["date"])
    daily_m = daily_m[daily_m["point_id"].str.endswith("_station") & (daily_m["status"] == "ok")].copy()
    daily_m["site"] = daily_m["point_id"].str.split("_").str[0]
    daily_m["local"] = daily_m["date"] - pd.Timedelta(days=1)
    g = pd.read_parquet(PROCESSED / "station_daily_precip_study.parquet", columns=["station_key", "date", "precip_in"])
    g["date"] = pd.to_datetime(g["date"])
    j = daily_m.merge(g, left_on=["site", "local"], right_on=["station_key", "date"], suffixes=("", "_g")).dropna(
        subset=["mm_point", "precip_in"])
    rows = []
    for site in SITE_ORDER:
        x, d = p[p["site"] == site], j[j["site"] == site]
        if x.empty:
            continue
        wet = (d["precip_in"] >= 0.01)
        rows.append({"site": site, "months": len(x),
                     "monthly_corr": float(np.corrcoef(x["airport_in"], x["mrms_airport_in"])[0, 1]),
                     "mrms_over_gauge": float(x["mrms_airport_in"].sum() / x["airport_in"].sum()),
                     "days": len(d), "daily_corr": float(np.corrcoef(d["precip_in"], d["mm_point"])[0, 1]) if len(d) else np.nan,
                     "wet_days_gauge": int(wet.sum()),
                     "wet_days_mrms_dry": float((wet & (d["mm_point"] < 0.254)).sum() / max(wet.sum(), 1)),
                     "farm_cell_over_prf_grid": float(x["mrms_cell_in"].sum() / x["target_in"].sum()),
                     "farm_point_over_prf_grid": float(x["mrms_farm_in"].sum() / x["target_in"].sum())})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------------------------
def figure(sc: pd.DataFrame) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, grid = "#1b1f24", "#d9dee3"
    colors = {"airport": "#9aa3ad", "mrms_farm": "#3b82c4", "mrms_cell": "#0d3b66"}
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.9), sharey=True)
    seasons = list(SEASONS)
    w = 0.26
    for ax, horizon in zip(axes, ("one month", "two months")):
        d = sc[(sc["horizon"] == horizon) & (sc["site"] == "all sites")]
        for k, src in enumerate(SOURCES):
            x = d[d["source"] == src].set_index("season").loc[seasons]
            pos = np.arange(len(seasons)) + (k - 1) * w
            ax.bar(pos, x["he_unit"], width=w, color=colors[src], label=SOURCES[src], zorder=3)
            ax.errorbar(pos, x["he_unit"], yerr=[x["he_unit"] - x["he_unit_lo"], x["he_unit_hi"] - x["he_unit"]],
                        fmt="none", ecolor=ink, elinewidth=0.8, capsize=2, zorder=4)
        ax.set_xticks(np.arange(len(seasons)), seasons)
        ax.set_title(f"Payout window: {horizon}", fontsize=10, color=ink, loc="left")
        ax.axhline(0, color=ink, lw=0.8)
        ax.set_ylim(-0.15, 1.0)
        ax.grid(axis="y", color=grid, lw=0.6, zorder=0)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(colors=ink, labelsize=9)
    axes[0].set_ylabel("Hedge effectiveness (HE)", fontsize=9.5, color=ink)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, fontsize=9, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 0.0))
    fig.suptitle("PRF-style payout settled at the farm on MRMS, against the airport gauge: eight sites, "
                 f"{START} to {END}", fontsize=10.5, color=ink, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.07, 1, 0.94))
    fig.savefig(FIGURES / "mrms_basis.png", dpi=180)
    plt.close(fig)


def pct(x: float, nd: int = 0) -> str:
    return "n/a" if not np.isfinite(x) else f"{100 * x:.{nd}f}%"


def auto_block(p: pd.DataFrame, sc: pd.DataFrame, chk: pd.DataFrame, diffs: list[dict], lo: pd.DataFrame) -> str:
    L = [f"**Table A. MRMS against the gauge in the gauge's own cell.** {START} to {END}. A check that MRMS "
         "measures rain where a gauge can confirm it. \"Wet gauge days MRMS calls dry\" counts days with at least "
         "0.01 inch at the gauge and under 0.01 inch in MRMS. The last two columns are at the farm: total MRMS "
         "rain over total PRF-grid rain, which shows how far strikes set from the PRF grid's normals would be off.", "",
         "| Site | Months | Monthly correlation | MRMS total / gauge total | Days | Daily correlation | "
         "Wet gauge days MRMS calls dry | At the farm: MRMS cell mean / PRF grid | At the farm: MRMS point / PRF grid |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in chk.itertuples():
        L.append(f"| {r.site} | {r.months} | {r.monthly_corr:.2f} | {r.mrms_over_gauge:.2f} | {r.days:,} | "
                 f"{r.daily_corr:.2f} | {pct(r.wet_days_mrms_dry)} | {r.farm_cell_over_prf_grid:.2f} | "
                 f"{r.farm_point_over_prf_grid:.2f} |")
    L += ["", f"**Table B. Tracking the farm's PRF-grid rain, all eight sites pooled.** Index = rain as a share of "
          f"normal. Payout = PRF's factor at {COVERAGE:.0%} coverage. HE at a hedge ratio of one fits nothing; the "
          "next column fits one ratio for all sites on the other years; the one after fits a ratio for each "
          "site on that site's other years. Brackets are 90% intervals from resampling whole years.", "",
          "| Window | Season | Source | n | Correlation of the index | Gap (index points, RMS) | HE, ratio of one | "
          "HE, one fitted ratio, leave one year out | HE, a fitted ratio per site, leave one year out | "
          "Target pays, hedge pays nothing | Hedge pays, target does not |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    pooled = sc[sc["site"] == "all sites"]
    for r in pooled.itertuples():
        L.append(f"| {r.horizon} | {r.season} | {SOURCES[r.source]} | {r.n} | {r.corr_index:.2f} [{r.corr_lo:.2f}, {r.corr_hi:.2f}] | "
                 f"{r.rmse_index_points:.0f} | {r.he_unit:.2f} [{r.he_unit_lo:.2f}, {r.he_unit_hi:.2f}] | {r.he_loyo:.2f} | "
                 f"{r.he_site_loyo:.2f} | {pct(r.miss_share)} | {pct(r.false_share)} |")
    L += ["", "**Table C. Gain from settling at the farm, under three treatments of the hedge ratio.** MRMS minus "
          "the airport gauge. At a ratio of one, with a 90% interval from resampling whole years; then with one "
          "fitted ratio, and with a fitted ratio per site, both leave one year out and applied to both sources. "
          "The airport's payout is mis-scaled at several sites, so fitting helps it more than it helps MRMS.", "",
          "| Window | Season | Farm point, ratio of one | PRF cell, ratio of one | Farm point, one fitted ratio | "
          "PRF cell, one fitted ratio | Farm point, ratio per site | PRF cell, ratio per site |",
          "|---|---|---|---|---|---|---|---|"]
    for d in diffs:
        x = pooled[(pooled["horizon"] == d["horizon"]) & (pooled["season"] == d["season"])].set_index("source")
        g = lambda col, src: x.loc[src, col] - x.loc["airport", col]                       # noqa: E731
        L.append(f"| {d['horizon']} | {d['season']} | {d['farm'][0]:+.2f} [{d['farm'][1]:+.2f}, {d['farm'][2]:+.2f}] | "
                 f"{d['cell'][0]:+.2f} [{d['cell'][1]:+.2f}, {d['cell'][2]:+.2f}] | "
                 f"{g('he_loyo', 'mrms_farm'):+.2f} | {g('he_loyo', 'mrms_cell'):+.2f} | "
                 f"{g('he_site_loyo', 'mrms_farm'):+.2f} | {g('he_site_loyo', 'mrms_cell'):+.2f} |")
    L += ["", "**Table D. By site, all months.** HE at a ratio of one.", "",
          "| Site | Window | n | Airport gauge | MRMS at the farm point | MRMS over the PRF cell | Correlation: airport | "
          "Correlation: MRMS at farm | Correlation: MRMS cell |", "|---|---|---|---|---|---|---|---|---|"]
    bysite = sc[(sc["site"] != "all sites") & (sc["season"] == "all months")]
    for (site, horizon), g in bysite.groupby(["site", "horizon"], sort=False):
        x = g.set_index("source")
        L.append(f"| {site} | {horizon} | {int(x.loc['airport', 'n'])} | {x.loc['airport', 'he_unit']:.2f} | "
                 f"{x.loc['mrms_farm', 'he_unit']:.2f} | {x.loc['mrms_cell', 'he_unit']:.2f} | "
                 f"{x.loc['airport', 'corr_index']:.2f} | {x.loc['mrms_farm', 'corr_index']:.2f} | "
                 f"{x.loc['mrms_cell', 'corr_index']:.2f} |")
    L += ["", "**Table E. Does one site or one year carry it?** One-month HE at a ratio of one with each site, and "
          "then each calendar year, left out.", "",
          "| Left out | n | Airport gauge | MRMS at the farm point | MRMS over the PRF cell | Gain, farm point |",
          "|---|---|---|---|---|---|"]
    for r in lo.itertuples():
        L.append(f"| {r.left_out} {r.value} | {r.n} | {r.airport:.2f} | {r.mrms_farm:.2f} | {r.mrms_cell:.2f} | "
                 f"{r.mrms_farm - r.airport:+.2f} |")
    return "\n".join(L)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--no-figure", action="store_true")
    a = ap.parse_args(argv)
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    p = site_panel()
    b = two_month(p)
    sc = all_scores(p, b, rng)
    chk = mrms_check(p)
    lo = leave_out(p)
    diffs = []
    for horizon, df in (("one month", p), ("two months", b)):
        for season, months in SEASONS.items():
            d = df[df["month"].isin(list(months))]
            diffs.append({"horizon": horizon, "season": season, "farm": diff_boot(d, "mrms_farm", "airport", rng),
                          "cell": diff_boot(d, "mrms_cell", "airport", rng)})
    p.to_csv(PROCESSED / "mrms_basis_monthly.csv", index=False, float_format="%.4f")
    sc.to_csv(PROCESSED / "mrms_basis_scores.csv", index=False, float_format="%.4f")
    chk.to_csv(PROCESSED / "mrms_basis_check.csv", index=False, float_format="%.4f")
    pd.DataFrame([{"horizon": d["horizon"], "season": d["season"], "farm_minus_airport": d["farm"][0],
                   "farm_lo": d["farm"][1], "farm_hi": d["farm"][2], "cell_minus_airport": d["cell"][0],
                   "cell_lo": d["cell"][1], "cell_hi": d["cell"][2]} for d in diffs]).to_csv(
        PROCESSED / "mrms_basis_gain.csv", index=False, float_format="%.4f")
    lo.to_csv(PROCESSED / "mrms_basis_leave_out.csv", index=False, float_format="%.4f")
    block = auto_block(p, sc, chk, diffs, lo)
    print(f"{len(p)} site-months, {p['site'].nunique()} sites, {p['year'].min()}-{p['year'].max()}; "
          f"{len(b)} two-month intervals")
    print(block)
    if not a.no_figure:
        figure(sc)
    if DOC.exists():
        write_auto_block(DOC, TAG, block)
        print(f"updated {DOC.name}")
    print(f"done in {time.time() - t0:.0f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
