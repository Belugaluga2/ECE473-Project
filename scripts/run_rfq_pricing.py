"""What do Kalshi's market makers charge for point rain cover? (follow-up to doc 40)

Kalshi's request-for-quote rain classes (series KXRFQRAIN "Rain total" and KXRFQRAINHOURS "Rain
hours", rulebooks USPRECIPTOTAL2 / USPRECIPHOURS2) settle on NOAA MRMS at any point in the
contiguous United States over a window of whole hours. They have no resting order book: a buyer
asks for a price and a maker answers. Doc 40 could not say what price a maker quotes. Every
settled market's trades are public, so this script measures it after the fact:

  for each SETTLED market with at least one trade, pull every trade (yes price, count, taker side)
  and compare the money each side paid with the money it was paid at settlement.

Loads are premium / payout - 1, where payout is the realised payout of the contracts bought
(the sample estimate of their expected payout). Three sides are scored:
  YES buyers   paid the yes price, received $1 if the market settled yes
  NO buyers    paid 1 - yes price, received $1 if it settled no
  taker        the side the trade API marks as the aggressor (`taker_side`). In an RFQ trade the
               maker is the quote's author; the taker is taken to be the requester (inference: the
               API does not say who asked for the quote).
Before fees the two sides are a zero-sum pair: what YES buyers overpay, NO buyers underpay.

Weightings: contract-weighted (every contract counts) and market-weighted (each market's
volume-weighted yes price counts once). Breakdowns by series, strike class, window length and the
lead time from each trade to the window's start. Calibration: market vwap bucket against the
realised YES rate. Rain is correlated across space and within a day, so markets settling on the
same day are not independent: every interval resamples whole settlement days (cluster bootstrap,
2,000 draws, seed 473, 90% intervals). Wilson intervals that treat markets as independent are
reported beside them only to show how much narrower that wrong assumption makes them.

Sister-class check: 'rain total above 0.00 in' and 'rain hours above 0' at the same point and window settle on the
same MRMS hours, so their yes prices should be close. The script pairs them, counts pairs priced more than 30 cents
apart, and scores buying the cheaper side of each; it also reports how much the largest 1% of markets carry and the
contract-weighted loads without them.

Climatology cross-check: the share of 24-hour days with any rain (MRMS Pass 2 at or above 0.005 in,
which rounds to 0.01 in) in November and December 2020-2025 at the 28 committed study points
(`data/processed/mrms_daily_points.csv`), and the Brier score of a constant climatological price
against the makers' prices on the 24-hour "any rain" markets.

Inputs:  Kalshi public API (no key), cached under data/raw/kalshi_rfq/ (gitignored):
           settled_<series>.json     every settled market with volume > 0 (full API dicts) + counts
           trades/<ticker>.json      every trade of that market (settled: never refetched)
         data/processed/mrms_daily_points.csv
Outputs: data/processed/kalshi_rfq_pricing_markets.csv   one row per settled traded market
         data/processed/kalshi_rfq_pricing_summary.csv   loads, calibration, climatology (long form)
         markdown tables on stdout

Usage:   python scripts/run_rfq_pricing.py [--offline] [--refresh] [--workers 4]
         (online: about 10 to 25 minutes, mostly paging ~300,000 settled markets and ~6,000 trade
         lists; --offline: a few seconds from the cache)
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from agri_hedge import kalshi as K
from agri_hedge.config import PROCESSED, RAW

SERIES = ("KXRFQRAIN", "KXRFQRAINHOURS")
CACHE = RAW / "kalshi_rfq"
SEED, N_BOOT, ALPHA = 473, 2000, 0.10
TICKER = re.compile(r"-(\d{2})(\d{3})N(\d{2,3})(\d{3})W-(\d{2})([A-Z]{3})(\d{2})(\d{2})Z-(\d+)H-")
MONTHS = {m: i for i, m in enumerate(("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP",
                                      "OCT", "NOV", "DEC"), start=1)}
WINDOW_EDGES = (0, 6, 12, 24, 10**6)
WINDOW_LABELS = ("1 to 5 h", "6 to 11 h", "12 to 23 h", "24 h or more")
LEAD_EDGES = (-10**6, 0, 6, 24, 72, 10**6)
LEAD_LABELS = ("after the window opened", "0 to 6 h before", "6 to 24 h before", "1 to 3 days before",
               "over 3 days before")
PRICE_EDGES = tuple(np.round(np.arange(0, 1.01, 0.1), 2))
DAY_SHIFT_H = 6        # settlement day = UTC date of (window midpoint - 6 h), about the US local day
ANY_RAIN_MM = 0.127    # 0.005 in: the smallest total that rounds to 0.01 in


def log(*a):
    print(*a, flush=True)


# --------------------------------------------------------------------------------------------
# Pure functions (tested in tests/test_rfq_pricing.py)
# --------------------------------------------------------------------------------------------
def parse_ticker(ticker: str) -> dict | None:
    """Point, window start (UTC) and window length from an RFQ ticker; None if it is not one."""
    g = TICKER.search(ticker)
    if not g:
        return None
    start = pd.Timestamp(year=2000 + int(g.group(5)), month=MONTHS[g.group(6)], day=int(g.group(7)),
                         hour=int(g.group(8)), tz="UTC")
    return {"lat": int(g.group(1)) + int(g.group(2)) / 1000.0, "lon": -(int(g.group(3)) + int(g.group(4)) / 1000.0),
            "window_start": start, "window_hours": int(g.group(9))}


def settlement_day(window_start: pd.Timestamp, window_hours: float, shift_h: float = DAY_SHIFT_H) -> str:
    """Calendar day a window belongs to: UTC date of its midpoint less `shift_h` hours."""
    return str((window_start + pd.Timedelta(hours=window_hours / 2 - shift_h)).date())


def side_flows(price_yes, count, outcome_yes, side: str):
    """Premium paid and payout received by the buyers of `side` ('yes', 'no' or 'taker').

    For 'taker', `side` per trade must be supplied as the array `taker_yes` via `side_flows_taker`."""
    p, c, y = (np.asarray(v, dtype=float) for v in (price_yes, count, outcome_yes))
    if side == "yes":
        return float((c * p).sum()), float((c * y).sum())
    if side == "no":
        return float((c * (1 - p)).sum()), float((c * (1 - y)).sum())
    raise ValueError(side)


def side_flows_taker(price_yes, count, outcome_yes, taker_yes):
    """Premium and payout of whichever side took each trade (taker_yes = 1 if the taker bought YES)."""
    p, c, y, t = (np.asarray(v, dtype=float) for v in (price_yes, count, outcome_yes, taker_yes))
    paid = np.where(t == 1, p, 1 - p)
    got = np.where(t == 1, y, 1 - y)
    return float((c * paid).sum()), float((c * got).sum())


def load(premium: float, payout: float) -> float:
    """premium / payout - 1 (nan when nothing was paid out)."""
    return premium / payout - 1 if payout > 0 else float("nan")


def wilson(k: float, n: float, alpha: float = ALPHA) -> tuple[float, float]:
    """Wilson score interval for a binomial rate, treating every trial as independent."""
    if n <= 0:
        return float("nan"), float("nan")
    from statistics import NormalDist
    z = NormalDist().inv_cdf(1 - alpha / 2)
    ph = k / n
    den = 1 + z * z / n
    mid = (ph + z * z / (2 * n)) / den
    half = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return mid - half, mid + half


def cluster_bootstrap(df: pd.DataFrame, cluster: str, stat, n_boot: int = N_BOOT, seed: int = SEED,
                      alpha: float = ALPHA) -> tuple[float, float]:
    """Percentile interval of stat(df) resampling whole clusters (e.g. settlement days) with replacement."""
    codes, _ = pd.factorize(df[cluster], sort=True)
    groups = [np.flatnonzero(codes == k) for k in range(codes.max() + 1)] if len(codes) else []
    if len(groups) < 2:
        return float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n_boot):
        pick = rng.integers(0, len(groups), len(groups))
        v = stat(df.iloc[np.concatenate([groups[i] for i in pick])])
        if np.isfinite(v):
            vals.append(v)
    if not vals:
        return float("nan"), float("nan")
    return float(np.quantile(vals, alpha / 2)), float(np.quantile(vals, 1 - alpha / 2))


def brier(p, y) -> float:
    p, y = np.asarray(p, dtype=float), np.asarray(y, dtype=float)
    return float(np.mean((p - y) ** 2))


def any_rain_rate(daily: pd.DataFrame, threshold_mm: float = ANY_RAIN_MM) -> float:
    """Share of rows (point-days) with MRMS at or above `threshold_mm` at the point."""
    return float((daily["mm_point"] >= threshold_mm - 1e-9).mean())


# --------------------------------------------------------------------------------------------
# Pulls (cached)
# --------------------------------------------------------------------------------------------
def pull_settled(client: K.KalshiClient, series: str, refresh: bool) -> dict:
    path = CACHE / f"settled_{series.lower()}.json"

    def fetch():
        traded, n, status, cursor, seen = [], 0, {}, None, set()
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        while True:
            params = {"series_ticker": series, "status": "settled", "limit": 1000}
            if cursor:
                params["cursor"] = cursor
            page = client.get("/markets", params)
            for m in page.get("markets") or []:
                n += 1
                status[m.get("status")] = status.get(m.get("status"), 0) + 1
                if K.to_float(m.get("volume_fp")) > 0:
                    traded.append(m)
            cursor = page.get("cursor")
            if n and n % 50000 < 1000:
                log(f"  {series}: {n:,} settled markets paged, {len(traded):,} traded")
            if not cursor or cursor in seen:
                break
            seen.add(cursor)
        return {"series": series, "pulled_utc": stamp, "finished_utc": datetime.now(timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%SZ"), "n_settled": n, "status_counts": status, "markets": traded}

    return K.load_or_fetch_json(path, fetch, max_age_s=None, refresh=refresh)


_local = threading.local()


def _client() -> K.KalshiClient:
    if not hasattr(_local, "c"):
        _local.c = K.KalshiClient(delay=0.25, max_retries=10)
    return _local.c


def pull_trades(tickers: list[str], workers: int, offline: bool) -> dict[str, list]:
    tdir = CACHE / "trades"
    out, missing = {}, []
    for t in tickers:
        p = tdir / f"{t}.json"
        if p.exists():
            out[t] = json.loads(p.read_text(encoding="utf-8"))
        else:
            missing.append(t)
    if missing and offline:
        log(f"offline: {len(missing)} markets have no cached trades and are left out")
        return out
    if missing:
        log(f"pulling trades for {len(missing):,} markets ({len(out):,} cached)")

        def one(t):
            try:
                return t, K.load_or_fetch_json(tdir / f"{t}.json", lambda: {
                    "pulled_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "trades": _client().list_trades(ticker=t)})
            except K.KalshiAPIError as e:  # rate limit outlasted the retries: skip, rerun to fill
                log(f"  skipped {t}: HTTP {e.status_code}")
                return t, None

        failed = 0
        with ThreadPoolExecutor(max_workers=workers) as ex:
            for i, (t, d) in enumerate(ex.map(one, missing), 1):
                if d is None:
                    failed += 1
                else:
                    out[t] = d
                if i % 500 == 0:
                    log(f"  {i:,} of {len(missing):,}")
        if failed:
            log(f"{failed:,} markets could not be pulled and are left out; rerun to fill them")
    return out


# --------------------------------------------------------------------------------------------
# Tables
# --------------------------------------------------------------------------------------------
def strike_class(series: str, strike_type: str, floor: float) -> str:
    unit = "in" if series == "KXRFQRAIN" else "h"
    if strike_type == "greater":
        return "above 0 (any rain)" if floor == 0 else f"above a positive {unit} strike"
    if strike_type == "less":
        return "below a strike (dry pays)"
    return strike_type or "unknown"


def build(settled: dict[str, dict], trades: dict[str, dict]) -> tuple[pd.DataFrame, pd.DataFrame]:
    mrows, trows = [], []
    for series, blob in settled.items():
        for m in blob["markets"]:
            res = m.get("result")
            tk = parse_ticker(m["ticker"])
            if res not in ("yes", "no") or tk is None or m["ticker"] not in trades:
                continue
            tl = trades[m["ticker"]]["trades"]
            if not tl:
                continue
            y = 1.0 if res == "yes" else 0.0
            day = settlement_day(tk["window_start"], tk["window_hours"])
            floor = K.to_float(m.get("floor_strike"))
            cls = strike_class(series, m.get("strike_type"), floor)
            for t in tl:
                ts = pd.Timestamp(t["created_time"])
                trows.append({"ticker": m["ticker"], "series": series, "day": day, "strike_class": cls,
                              "window_hours": tk["window_hours"], "price_yes": K.to_float(t.get("yes_price_dollars")),
                              "count": K.to_float(t.get("count_fp")), "outcome_yes": y,
                              "taker_yes": 1.0 if t.get("taker_side") == "yes" else 0.0,
                              "taker_side": t.get("taker_side"), "is_block": bool(t.get("is_block_trade")),
                              "lead_h": (tk["window_start"] - ts).total_seconds() / 3600.0, "time": ts})
            tt = pd.DataFrame(trows[-len(tl):])
            c = tt["count"].sum()
            mrows.append({"ticker": m["ticker"], "series": series, "lat": tk["lat"], "lon": tk["lon"],
                          "window_start_utc": tk["window_start"].strftime("%Y-%m-%dT%H:%MZ"),
                          "window_hours": tk["window_hours"], "settlement_day": day,
                          "strike": floor, "cap_strike": K.to_float(m.get("cap_strike")),
                          "strike_type": m.get("strike_type"), "strike_class": cls,
                          "open_time": m.get("open_time"), "close_time": m.get("close_time"),
                          "n_trades": len(tt), "contracts": c, "volume_api": K.to_float(m.get("volume_fp")),
                          "vwap_yes": float((tt["price_yes"] * tt["count"]).sum() / c) if c > 0 else np.nan,
                          "vwap_yes_pre_window": float((tt.loc[tt.lead_h >= 0, "price_yes"] * tt.loc[tt.lead_h >= 0, "count"]).sum()
                                                       / tt.loc[tt.lead_h >= 0, "count"].sum()) if (tt.lead_h >= 0).any() else np.nan,
                          "share_contracts_taker_yes": float((tt["count"] * tt["taker_yes"]).sum() / c) if c > 0 else np.nan,
                          "result": res, "outcome_yes": y,
                          "first_trade_utc": tt["time"].min().strftime("%Y-%m-%dT%H:%M:%SZ"),
                          "hours_first_trade_to_window_start": round(float(tt["lead_h"].max()), 2),
                          "hours_last_trade_to_window_start": round(float(tt["lead_h"].min()), 2)})
    return pd.DataFrame(mrows), pd.DataFrame(trows)


def load_rows(tr: pd.DataFrame, mk: pd.DataFrame, section: str, group: str) -> list[dict]:
    """Contract- and market-weighted loads for YES, NO and taker sides, with day-cluster intervals."""
    out = []
    days = tr["day"].nunique()
    for side in ("yes", "no", "taker"):
        if side == "taker":
            f = lambda d: side_flows_taker(d.price_yes, d["count"], d.outcome_yes, d.taker_yes)
        else:
            f = lambda d, s=side: side_flows(d.price_yes, d["count"], d.outcome_yes, s)
        prem, pay = f(tr)
        lo, hi = cluster_bootstrap(tr, "day", lambda d: load(*f(d)))
        if side == "taker":
            share = float((tr["count"] * tr["taker_yes"]).sum() / tr["count"].sum())
        else:
            share = np.nan
        out.append({"section": section, "group": group, "side": side, "weighting": "contract",
                    "markets": tr["ticker"].nunique(), "days": days, "contracts": float(tr["count"].sum()),
                    "premium": prem, "payout": pay, "load": load(prem, pay), "lo90": lo, "hi90": hi,
                    "mean_price_yes": float((tr.price_yes * tr["count"]).sum() / tr["count"].sum()),
                    "yes_rate": float((tr.outcome_yes * tr["count"]).sum() / tr["count"].sum()),
                    "share_taker_yes": share})
    if mk is not None and len(mk):
        for side in ("yes", "no"):
            def g(d, s=side):
                p, y = d["vwap_yes"].to_numpy(), d["outcome_yes"].to_numpy()
                return (p.sum(), y.sum()) if s == "yes" else ((1 - p).sum(), (1 - y).sum())
            prem, pay = g(mk)
            lo, hi = cluster_bootstrap(mk.rename(columns={"settlement_day": "day"}), "day", lambda d: load(*g(d)))
            out.append({"section": section, "group": group, "side": side, "weighting": "market",
                        "markets": len(mk), "days": mk["settlement_day"].nunique(), "contracts": float(mk["contracts"].sum()),
                        "premium": prem, "payout": pay, "load": load(prem, pay), "lo90": lo, "hi90": hi,
                        "mean_price_yes": float(mk["vwap_yes"].mean()), "yes_rate": float(mk["outcome_yes"].mean()),
                        "share_taker_yes": np.nan})
    return out


def calibration_rows(mk: pd.DataFrame, group: str) -> list[dict]:
    out = []
    b = pd.cut(mk["vwap_yes"], list(PRICE_EDGES), include_lowest=True, right=False)
    mk = mk.assign(bucket=b.astype(str).where(mk["vwap_yes"] < 1, "[0.9, 1.0)"))
    for bk, d in mk.groupby("bucket", sort=True):
        k, n = d["outcome_yes"].sum(), len(d)
        wl, wh = wilson(k, n)
        lo, hi = cluster_bootstrap(d.rename(columns={"settlement_day": "day"}), "day", lambda x: x["outcome_yes"].mean())
        out.append({"section": "calibration", "group": group, "side": "yes", "weighting": "market",
                    "bucket": bk, "markets": n, "days": d["settlement_day"].nunique(), "contracts": float(d["contracts"].sum()),
                    "mean_price_yes": float(d["vwap_yes"].mean()), "yes_rate": float(k / n),
                    "lo90": lo, "hi90": hi, "wilson_lo90": wl, "wilson_hi90": wh,
                    "contract_weighted_yes_rate": float((d.outcome_yes * d.contracts).sum() / d.contracts.sum()),
                    "contract_weighted_price": float((d.vwap_yes * d.contracts).sum() / d.contracts.sum())})
    return out


def climatology_rows(daily: pd.DataFrame) -> list[dict]:
    d = daily[daily["status"] == "ok"].copy()
    d["date"] = pd.to_datetime(d["date"])
    d = d[d["date"].dt.month.isin([11, 12]) & (d["date"].dt.year <= 2025)]
    d["kind"] = d["point_id"].str.split("_", n=1).str[1].replace({"central_park": "nyc"})
    out = []
    for month, mname in ((11, "Nov"), (12, "Dec")):
        dm = d[d["date"].dt.month == month]
        for grp, sub in [("all 28 points", dm)] + [(f"site {s}", g) for s, g in dm.groupby(dm.point_id.str.split("_").str[0])]:
            for thr, lab in ((ANY_RAIN_MM, "any rain (>= 0.005 in)"), (0.254, ">= 0.01 in"), (2.54, ">= 0.10 in")):
                r = any_rain_rate(sub, thr)
                # interval: resample whole dates (all points on a date move together)
                lo, hi = cluster_bootstrap(sub.assign(day=sub["date"].dt.date), "day",
                                           lambda x, t=thr: any_rain_rate(x, t), n_boot=500)
                out.append({"section": "climatology", "group": grp, "side": lab, "weighting": "point-day",
                            "bucket": mname, "markets": len(sub), "days": sub["date"].nunique(),
                            "yes_rate": r, "lo90": lo, "hi90": hi})
    return out


def brier_rows(mk: pd.DataFrame, clim: float, group: str) -> list[dict]:
    b_m = brier(mk.vwap_yes, mk.outcome_yes)
    b_c = brier(np.full(len(mk), clim), mk.outcome_yes)
    b_s = brier(np.full(len(mk), mk.outcome_yes.mean()), mk.outcome_yes)
    m2 = mk.rename(columns={"settlement_day": "day"})
    lo, hi = cluster_bootstrap(m2, "day", lambda d: 1 - brier(d.vwap_yes, d.outcome_yes) / brier(np.full(len(d), clim), d.outcome_yes))
    lo_s, hi_s = cluster_bootstrap(m2, "day", lambda d: 1 - brier(d.vwap_yes, d.outcome_yes)
                                   / brier(np.full(len(d), d.outcome_yes.mean()), d.outcome_yes))
    return [{"section": "brier", "group": group, "side": "yes", "weighting": "market", "markets": len(mk),
             "days": mk.settlement_day.nunique(), "brier_makers": b_m, "brier_climatology": b_c,
             "brier_sample_base_rate": b_s, "climatology_price": clim, "skill_vs_climatology": 1 - b_m / b_c,
             "skill_vs_sample_base_rate": 1 - b_m / b_s, "skill_vs_sample_base_rate_lo90": lo_s,
             "skill_vs_sample_base_rate_hi90": hi_s,
             "lo90": lo, "hi90": hi, "mean_price_yes": float(mk.vwap_yes.mean()), "yes_rate": float(mk.outcome_yes.mean()),
             "share_priced_below_0.10_or_above_0.90": float(((mk.vwap_yes < 0.1) | (mk.vwap_yes > 0.9)).mean()),
             "price_sd": float(mk.vwap_yes.std())}]


def contract_load(d: pd.DataFrame) -> tuple[float, float]:
    """Contract-weighted YES and NO loads of a set of markets (premium / realised payout - 1)."""
    w = d["contracts"]
    yes = load(float((d.vwap_yes * w).sum()), float((d.outcome_yes * w).sum()))
    no = load(float(((1 - d.vwap_yes) * w).sum()), float(((1 - d.outcome_yes) * w).sum()))
    return yes, no


def pair_key(ticker: str) -> str:
    """Point-and-window part of a KXRFQRAIN / KXRFQRAINHOURS ticker, the same for both series."""
    return re.sub(r"^KXRFQRAIN(HOURS)?-", "", ticker)


def paired_rows(mk: pd.DataFrame, gap_cut: float = 0.30) -> list[dict]:
    """Sister-class check: 'rain total above 0.00 in' against 'rain hours above 0' at the same point and window.

    The two settle on the same MRMS hours and almost always agree, so their yes prices should be close. For pairs
    priced more than gap_cut apart, score buying the cheaper side of each (NO on the dearer yes, YES on the cheaper),
    sized at the smaller leg. Also: how much the largest 1% of markets carry, and the contract-weighted loads without
    them and without the wide-gap pairs."""
    z = mk[mk.strike_class.str.startswith("above 0")].copy()
    z["key"] = z.ticker.map(pair_key)
    t = z[z.series == "KXRFQRAIN"].set_index("key")
    h = z[z.series == "KXRFQRAINHOURS"].set_index("key")
    j = t.join(h, how="inner", lsuffix="_t", rsuffix="_h")
    j["gap"] = j.vwap_yes_t - j.vwap_yes_h
    wide = j[j.gap.abs() > gap_cut]
    wide_keys = set(wide.index)
    size = np.minimum(wide.contracts_t, wide.contracts_h)
    dear_t = wide.gap > 0
    cost = np.where(dear_t, (1 - wide.vwap_yes_t) + wide.vwap_yes_h, wide.vwap_yes_t + (1 - wide.vwap_yes_h)) * size
    pay = np.where(dear_t, (1 - wide.outcome_yes_t) + wide.outcome_yes_h, wide.outcome_yes_t + (1 - wide.outcome_yes_h)) * size
    total = float(mk.contracts.sum())
    big = mk.sort_values("contracts", ascending=False)
    k = max(1, int(len(mk) * 0.01))
    rest = big.iloc[k:]
    no_wide = mk[~mk.ticker.map(pair_key).isin(wide_keys)]
    yes_all, no_all = contract_load(mk)
    yes_rest, no_rest = contract_load(rest)
    yes_nw, no_nw = contract_load(no_wide)
    base = {"section": "sister-class pairs and concentration", "group": "both series"}
    return [
        {**base, "side": "pairs: total above 0 vs hours above 0", "markets": len(j),
         "outcome_agreement": float((j.outcome_yes_t == j.outcome_yes_h).mean()),
         "median_gap": float(j.gap.median()), "mean_abs_gap": float(j.gap.abs().mean())},
        {**base, "side": f"pairs priced more than {gap_cut:.2f} apart", "markets": len(wide),
         "contracts": float((wide.contracts_t + wide.contracts_h).sum()),
         "share_of_all_contracts": float((wide.contracts_t + wide.contracts_h).sum() / total),
         "share_equal_size_legs": float((wide.contracts_t == wide.contracts_h).mean()),
         "cheap_side_cost": float(cost.sum()), "cheap_side_payout": float(pay.sum()),
         "cheap_side_return": float(pay.sum() / cost.sum() - 1)},
        {**base, "side": "largest 1% of markets", "markets": k,
         "share_of_all_contracts": float(big.contracts.iloc[:k].sum() / total)},
        {**base, "side": "contract-weighted load, all markets", "markets": len(mk), "load_yes": yes_all, "load_no": no_all},
        {**base, "side": "contract-weighted load, without the largest 1%", "markets": len(rest),
         "load_yes": yes_rest, "load_no": no_rest},
        {**base, "side": f"contract-weighted load, without pairs priced more than {gap_cut:.2f} apart",
         "markets": len(no_wide), "load_yes": yes_nw, "load_no": no_nw},
    ]


def wide_pair_keys(mk: pd.DataFrame, gap_cut: float = 0.30) -> set[str]:
    """Point-and-window keys of 'total above 0' / 'hours above 0' pairs priced more than gap_cut apart."""
    z = mk[mk.strike_class.str.startswith("above 0")].copy()
    z["key"] = z.ticker.map(pair_key)
    t = z[z.series == "KXRFQRAIN"].set_index("key")["vwap_yes"]
    h = z[z.series == "KXRFQRAINHOURS"].set_index("key")["vwap_yes"]
    j = pd.concat([t.rename("t"), h.rename("h")], axis=1, join="inner")
    return set(j.index[(j.t - j.h).abs() > gap_cut])


def kish_clusters(weights: pd.Series) -> float:
    """Effective number of clusters, 1 / sum(w^2) with w the clusters' shares of the total weight."""
    w = weights / weights.sum()
    return float(1 / (w ** 2).sum())


def requester_rows(tr: pd.DataFrame, mk: pd.DataFrame, page_date: str = "2026-11-30") -> list[dict]:
    """The taker side split by what it bought, without the wide sister pairs, and how much of the sample predates
    the consumer page (first reported 2026-11-30). Taker = the trade API's taker_side, taken to be the requester.
    'Rain-cover requesters' are takers who bought YES on a market where YES pays on rain (not 'below a strike')."""
    f = lambda d: side_flows_taker(d.price_yes, d["count"], d.outcome_yes, d.taker_yes)
    wide = wide_pair_keys(mk)
    tr = tr.assign(key=tr.ticker.map(pair_key))
    rain_yes = ~tr.strike_class.str.startswith("below")
    sets = [
        ("requesters who bought rain cover (YES on a rain-pays market)", tr[(tr.taker_yes == 1) & rain_yes]),
        ("requesters who bought NO", tr[tr.taker_yes == 0]),
        ("all requesters, without wide sister pairs", tr[~tr.key.isin(wide)]),
        ("all requesters, wide sister pairs only", tr[tr.key.isin(wide)]),
    ]
    out = []
    for name, d in sets:
        prem, pay = f(d)
        lo, hi = cluster_bootstrap(d, "day", lambda x: load(*f(x)))
        out.append({"section": "requesters", "group": "both series", "side": name, "weighting": "contract",
                    "markets": d.ticker.nunique(), "days": d.day.nunique(), "contracts": float(d["count"].sum()),
                    "premium": prem, "payout": pay, "gain": pay - prem, "load": load(prem, pay), "lo90": lo, "hi90": hi})
    first = pd.to_datetime(mk.first_trade_utc)
    cutoff = pd.Timestamp(page_date, tz="UTC")
    out.append({"section": "requesters", "group": "both series", "side": f"share of contracts first traded before {page_date}",
                "markets": len(mk), "share": float(mk.contracts[first < cutoff].sum() / mk.contracts.sum())})
    out.append({"section": "requesters", "group": "both series",
                "side": f"share of contracts settled before {page_date}", "markets": len(mk),
                "share": float(mk.contracts[mk.settlement_day < page_date].sum() / mk.contracts.sum())})
    by_day = mk.groupby("settlement_day")
    out.append({"section": "requesters", "group": "both series", "side": "effective settlement days (Kish)",
                "markets": len(mk), "days": mk.settlement_day.nunique(),
                "effective_days_contract_weighted": kish_clusters(by_day.contracts.sum()),
                "effective_days_market_weighted": kish_clusters(by_day.size().astype(float))})
    return out


def md(df: pd.DataFrame, cols: list[str]) -> str:
    cols = [c for c in cols if c in df.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in df[cols].itertuples(index=False):
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else
                                       (f"{v:,.3f}" if isinstance(v, float) else str(v)) for v in r) + " |")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--offline", action="store_true", help="use only the cache under data/raw/kalshi_rfq/")
    ap.add_argument("--refresh", action="store_true", help="re-page the settled-market lists (trades stay cached)")
    ap.add_argument("--workers", type=int, default=4, help="parallel trade pulls (default 4)")
    a = ap.parse_args(argv)
    CACHE.mkdir(parents=True, exist_ok=True)

    settled = {}
    for s in SERIES:
        p = CACHE / f"settled_{s.lower()}.json"
        if a.offline:
            if not p.exists():
                log(f"offline and no cache at {p}")
                return 1
            settled[s] = json.loads(p.read_text(encoding="utf-8"))
        else:
            settled[s] = pull_settled(K.KalshiClient(), s, a.refresh)
        b = settled[s]
        log(f"{s}: {b['n_settled']:,} settled markets ({b['status_counts']}), {len(b['markets']):,} traded; "
            f"listed {b['pulled_utc']} to {b.get('finished_utc', '?')}")
    tickers = [m["ticker"] for b in settled.values() for m in b["markets"] if m.get("result") in ("yes", "no")]
    trades = pull_trades(tickers, a.workers, a.offline)
    mk, tr = build(settled, trades)
    tstamps = sorted(d.get("pulled_utc", "") for d in trades.values())
    log(f"trades pulled {tstamps[0]} to {tstamps[-1]}; {len(mk):,} markets, {len(tr):,} trades")
    mismatch = (mk["contracts"] - mk["volume_api"]).abs() > 0.01
    log(f"markets whose summed trade counts differ from the API's volume: {int(mismatch.sum())}")

    rows = []
    both_tr, both_mk = tr, mk
    for grp, t, m in [("both series", both_tr, both_mk)] + [(s, tr[tr.series == s], mk[mk.series == s]) for s in SERIES]:
        rows += load_rows(t, m, "overall", grp)
        pre = t[t.lead_h >= 0]
        rows += load_rows(pre, None, "overall, trades before the window opened", grp)
    for s in SERIES:
        ts, ms = tr[tr.series == s], mk[mk.series == s]
        for cls, t in ts.groupby("strike_class"):
            rows += load_rows(t, ms[ms.strike_class == cls], "by strike class", f"{s}: {cls}")
        wl = pd.cut(ts.window_hours, list(WINDOW_EDGES), right=False, labels=WINDOW_LABELS)
        wm = pd.cut(ms.window_hours, list(WINDOW_EDGES), right=False, labels=WINDOW_LABELS)
        for lab in WINDOW_LABELS:
            if (wl == lab).any():
                rows += load_rows(ts[wl == lab], ms[wm == lab], "by window length", f"{s}: {lab}")
    ll = pd.cut(tr.lead_h, list(LEAD_EDGES), right=False, labels=LEAD_LABELS)
    for lab in LEAD_LABELS:
        if (ll == lab).any():
            rows += load_rows(tr[ll == lab], None, "by lead time (trade to window start)", f"both series: {lab}")
    for grp, m in [("both series", mk)] + [(s, mk[mk.series == s]) for s in SERIES]:
        rows += calibration_rows(m, grp)
    daily = pd.read_csv(PROCESSED / "mrms_daily_points.csv")
    clim = climatology_rows(daily)
    rows += clim
    nov = next(r["yes_rate"] for r in clim if r["group"] == "all 28 points" and r["bucket"] == "Nov"
               and r["side"].startswith("any rain"))
    any24 = mk[(mk.series == "KXRFQRAIN") & (mk.strike_class == "above 0 (any rain)") & (mk.window_hours >= 24)]
    if len(any24):
        rows += brier_rows(any24, nov, "KXRFQRAIN: above 0, 24 h or more")
    anyall = mk[(mk.series == "KXRFQRAIN") & (mk.strike_class == "above 0 (any rain)")]
    rows += brier_rows(anyall, nov, "KXRFQRAIN: above 0, all windows (constant = 24 h Nov rate)")
    rows += paired_rows(mk)
    rows += requester_rows(tr, mk)

    summ = pd.DataFrame(rows)
    summ.insert(0, "settled_list_pulled_utc", "; ".join(f"{s} {settled[s]['pulled_utc']}" for s in SERIES))
    summ.insert(1, "trades_pulled_utc", f"{tstamps[0]} to {tstamps[-1]}")
    mk.sort_values(["series", "window_start_utc", "ticker"]).to_csv(PROCESSED / "kalshi_rfq_pricing_markets.csv", index=False)
    summ.to_csv(PROCESSED / "kalshi_rfq_pricing_summary.csv", index=False, float_format="%.6g")

    show = ["section", "group", "side", "weighting", "markets", "days", "contracts", "mean_price_yes", "yes_rate",
            "load", "lo90", "hi90", "share_taker_yes"]
    for sec in summ.section.unique():
        d = summ[summ.section == sec]
        log(f"\n**{sec}**\n")
        if sec == "calibration":
            log(md(d, ["group", "bucket", "markets", "days", "contracts", "mean_price_yes", "yes_rate", "lo90", "hi90",
                       "wilson_lo90", "wilson_hi90", "contract_weighted_price", "contract_weighted_yes_rate"]))
        elif sec == "climatology":
            log(md(d, ["group", "bucket", "side", "markets", "days", "yes_rate", "lo90", "hi90"]))
        elif sec == "requesters":
            log(md(d, ["side", "markets", "days", "contracts", "premium", "payout", "gain", "load", "lo90", "hi90",
                       "share", "effective_days_contract_weighted", "effective_days_market_weighted"]))
        elif sec.startswith("sister-class"):
            log(md(d, ["side", "markets", "outcome_agreement", "median_gap", "mean_abs_gap", "contracts",
                       "share_of_all_contracts", "share_equal_size_legs", "cheap_side_cost", "cheap_side_payout",
                       "cheap_side_return", "load_yes", "load_no"]))
        elif sec == "brier":
            log(md(d, ["group", "markets", "days", "mean_price_yes", "yes_rate", "brier_makers", "brier_climatology",
                       "brier_sample_base_rate", "climatology_price", "skill_vs_climatology", "lo90", "hi90",
                       "skill_vs_sample_base_rate", "skill_vs_sample_base_rate_lo90", "skill_vs_sample_base_rate_hi90",
                       "share_priced_below_0.10_or_above_0.90", "price_sd"]))
        else:
            log(md(d, show))
    lead = mk["hours_first_trade_to_window_start"]
    log(f"\nmarkets: {len(mk):,}; settlement days: {mk.settlement_day.nunique()} "
        f"({mk.settlement_day.min()} to {mk.settlement_day.max()}); points: {mk[['lat', 'lon']].drop_duplicates().shape[0]:,}")
    log(f"first trade to window start, hours: median {lead.median():.1f}, 10th pct {lead.quantile(.1):.1f}, "
        f"90th pct {lead.quantile(.9):.1f}; markets first traded after the window opened: {int((lead < 0).sum())}")
    log(f"taker side by contracts: {tr.groupby('taker_side')['count'].sum().to_dict()}; block trades: {int(tr.is_block.sum())}")
    log(f"window hours of traded settled markets: max {mk.window_hours.max()}, over 25 h: {int((mk.window_hours > 25).sum())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
