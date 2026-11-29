"""NYC daily weather and business activity: effect sizes and a Kalshi hedge test (docs/analysis/37_nyc_weather_activity.md).

Run from the repo root (the -I flag keeps downloaded files from being importable):

    python -I scripts/run_nyc_weather_activity.py
        [--end 2026-10-31] [--refresh] [--offline] [--only effects,hedge,timing,kalshi,figures,robust]
        [--baseline-weeks 4] [--hac-lags 28] [--n-boot 2000] [--seed 473] [--no-figures] [--out-dir data/processed]

Question. Could Kalshi's New York daily weather contracts offset bad-weather days for restaurants with outdoor
seating and street-level shops? Daily restaurant and shop sales are not public, so every activity series here is
a PROXY and is ranked by how close it is to revenue (1 = closest). Nothing below is a sales result.

  rank 1  card_food, card_retail   Opportunity Insights / Affinity card spending by NYC cardholders (dollars, but
                                   published as a 7-day average; only week-over-week same-weekday changes can be
                                   recovered; by cardholder home, not merchant; 2020-01 to 2022-06)
  rank 2  ot_diners                OpenTable seated diners, New York (covers at reservation restaurants; a ratio to
                                   the same weekday of a base year). ot_diners = all channels, 2021-07 to 2023;
                                   ot_online_only = online reservations only, 2024 on (OpenTable's June 2024 method);
                                   ot_outdoor_only = the two 2020-21 spells when indoor dining was banned in the city
  rank 3  gmob_retail_rec          Google mobility, retail and recreation visits, mean of the five boroughs
  rank 4  subway_eve_dining        subway entries from 18:00 at 13 station complexes in restaurant districts
  rank 5  bb_peds, ferry, subway, bike_bridges   people out and about (Brooklyn Bridge walkers, NYC Ferry
                                   boardings, citywide subway, East River bridge bike counters)

Weather is Central Park (ACIS station 94728, the CLINYC site Kalshi's NYC contracts name): daily maximum
temperature, precipitation (trace = 0) and snowfall; hourly precipitation from the Iowa Environmental Mesonet.

Method (details and every assumption are in the notes file):
  * activity is measured as a deviation from a same-weekday local baseline: the mean of the same weekday in the
    --baseline-weeks weeks before and after, holidays excluded. The same filter is applied to the weather terms,
    so effects come from day-to-day weather differences inside a nine-week window. This removes weekday, season
    and trend. March 2020 to June 2021 is dropped for series that have other years; series that exist only in the
    pandemic (card spending, Google mobility, the OpenTable outdoor-only spells) are kept and rely on the filter.
  * OpenTable's ratio changes its base year on 1 January (2019 for dates to 2022, the year before from 2023), which
    shifts its level. The baseline must never mix two base years, so OpenTable days whose baseline window reaches a
    day of the same series on the other side of such a change are dropped, as observations and as baseline days
    (with the default four weeks: 4 December to 28 January around 1 January 2023 and 1 January 2025). Dropping was
    chosen over a one-sided baseline because early 2023 is measured against the Omicron-depressed start of 2022 and
    its ratio falls too fast for a one-sided mean. No other series has a break of this kind.
  * the outcome is activity divided by that baseline, minus one, so effects are in percent of a normal day and a
    lost day cannot count for more than -100%. OLS with Newey-West (Bartlett) standard errors, --hac-lags days.
  * hedge test: payouts shaped like Kalshi's NYC listings (daily rain yes/no; the six-market daily high-temperature
    ladder, using the real historical ladders; the monthly rain "above X inches" ladder). Hedge ratios are fitted
    leave-one-year-out (leave-one-quarter-out when a series has under three years). HE = 1 - Var(target - hedge) /
    Var(target), the project's definition. Payouts are taken net
    of a locally fair premium with no loading: PRICE, FEES AND LIQUIDITY ARE IGNORED except in the cost block.

Outputs (data/processed, prefix nyc_): data_inventory, daily_weather_activity_panel (open-licence series only),
effects, hedge_daily, hedge_monthly, payout_alignment, rain_timing, kalshi_contracts, robustness, checks. Figures:
docs/figures/nyc_*.png.
Downloads go to data/raw/nyc/<source>/ (gitignored) and are reused unless --refresh. Prints markdown tables.
First run about 6 minutes (downloads, about 60 MB kept); reruns from the saved files take about 15 seconds. Touches no doc.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import time
import zipfile
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
import requests

from agri_hedge.config import FIGURES, KALSHI_BASE_URL, PROCESSED, RAW

RAW_NYC = RAW / "nyc"
UA = {"User-Agent": "weather-activity-research/1.0"}
START = "2013-01-01"
CLIM = ("1991-01-01", "2020-12-31")              # normals period
PANDEMIC = ("2020-03-01", "2021-06-30")          # dropped for series that have other years
# New York City indoor-dining bans (state orders; dates from memory, see notes "assumptions")
OUTDOOR_ONLY = (("2020-06-22", "2020-09-29"), ("2020-12-14", "2021-02-11"))
OUTDOOR_MONTHS = (4, 5, 6, 7, 8, 9, 10)
TRACE_RULE_CHANGE = "2026-07-15"                 # from this date Kalshi's NYC rain market counts trace as 0
MIN_TERM_DAYS = 5                                # a weather term needs this many days in a sample to be estimated
BH = (11, 22)                                    # business hours, local clock
EVENING = (18, 25)                               # 18:00-01:00, Iturbide's window

RAIN_BINS = [(0.01, 0.10), (0.10, 0.25), (0.25, 0.50), (0.50, 1.00), (1.00, np.inf)]
RAIN3_BINS = [(0.01, 0.10), (0.10, 0.50), (0.50, np.inf)]
SNOW_BINS = [(0.1, 1.0), (1.0, 3.0), (3.0, 6.0), (6.0, np.inf)]
TMAX_BINS = [(-np.inf, 32), (32, 40), (40, 50), (50, 60), (60, 70), (80, 90), (90, np.inf)]   # reference 70-79
ANOM_BINS = [(-np.inf, -15), (-15, -10), (-10, -5), (5, 10), (10, 15), (15, np.inf)]          # reference -5..+5
IDEAL_TEMP = [("tmax<=32", -np.inf, 32.5), ("tmax<=40", -np.inf, 40.5), ("tmax<=50", -np.inf, 50.5),
              ("tmax>=85", 84.5, np.inf), ("tmax>=90", 89.5, np.inf)]
MONTH_STRIKES = (1, 2, 3, 4, 5, 6, 7, 8)        # KXRAINNYCM lists "above X inches" in 1-inch steps

DINING_COMPLEXES = {  # MTA station complexes in restaurant and nightlife districts (not commuter hubs)
    "167": "W 4 St-Wash Sq", "323": "Christopher St-Sheridan Sq", "120": "Bedford Av", "629": "Lorimer St/Metropolitan Av",
    "119": "1 Av", "407": "Astor Pl", "232": "2 Av", "16": "8 St-NYU", "625": "Delancey St/Essex St", "409": "Spring St (6)",
    "17": "Prince St", "619": "Broadway-Lafayette St/Bleecker St", "618": "14 St (A,C,E)/8 Av (L)"}
BIKE_SENSORS = {"100009427": "Williamsburg Bridge Bike Path", "100009428": "Ed Koch Queensboro Bridge Shared Path"}
BOROUGH_COUNTIES = ("New York County", "Kings County", "Queens County", "Bronx County", "Richmond County")
OPENTABLE_SNAPSHOTS = ("20230305084450", "20230901212423", "20231003082059", "20240106135026", "20241201132100",
                       "20250109093632", "20250526003249")

CHECKS: dict[str, tuple] = {}                    # facts about the downloads recorded while loading (printed in section 7)

SERIES_META = {  # key: (rank, label, what it measures)
    "card_food": (1, "Card spending, accommodation and food services", "dollars spent by NYC cardholders; 7-day average un-smoothed to week-over-week changes"),
    "card_retail": (1, "Card spending, retail excl. grocery", "dollars spent by NYC cardholders, includes online; same un-smoothing"),
    "ot_diners": (2, "OpenTable seated diners, all channels (2021-07 to 2023)", "covers from online, phone and walk-in at reservation restaurants, ratio to the same weekday 52 weeks (or 104, 156) earlier"),
    "ot_outdoor_only": (2, "OpenTable seated diners, indoor dining banned", "covers when only outdoor seating was legal (2020-06-22 to 09-29, 2020-12-14 to 2021-02-11)"),
    "ot_online_only": (2, "OpenTable seated diners, online reservations only (2024 on)", "covers from online reservations only (OpenTable's June 2024 method), ratio to the same weekday 52 weeks earlier"),
    "gmob_retail_rec": (3, "Google mobility, retail and recreation", "visits to restaurants, shops, museums and similar; five-borough mean"),
    "subway_eve_dining": (4, "Evening subway entries, dining districts", "entries from 18:00 at 13 station complexes"),
    "bb_peds": (5, "Brooklyn Bridge pedestrians", "walkers, tourist heavy, 2017-10 to 2019-12"),
    "ferry": (5, "NYC Ferry boardings", "leisure-heavy waterfront transit"),
    "subway": (5, "Subway ridership, citywide", "all trips, commuter heavy"),
    "bike_bridges": (5, "East River bridge bike counts", "Williamsburg plus Queensboro counters"),
}
HEDGE_SERIES = ("ot_diners", "ot_online_only", "gmob_retail_rec", "subway_eve_dining", "bb_peds", "ferry", "subway", "bike_bridges")


# ----------------------------------------------------------------------------------------------- downloads
class Fetcher:
    """Download once into data/raw/nyc/<source>/ and reuse. Failures are recorded, never fatal."""

    def __init__(self, refresh=False, offline=False):
        self.refresh, self.offline, self.failed, self.session = refresh, offline, [], requests.Session()
        self.session.headers.update(UA)

    def get(self, path: Path, url: str, params=None, json_body=None, timeout=180, tries=3):
        if path.exists() and path.stat().st_size > 0 and not self.refresh:
            return path
        if self.offline:
            return path if path.exists() else None
        path.parent.mkdir(parents=True, exist_ok=True)
        err = ""
        for k in range(tries):
            try:
                r = (self.session.post(url, json=json_body, timeout=timeout) if json_body is not None
                     else self.session.get(url, params=params, timeout=timeout))
                if r.status_code == 200 and r.content:
                    tmp = path.with_suffix(path.suffix + ".part")
                    tmp.write_bytes(r.content)
                    tmp.replace(path)
                    return path
                err = f"HTTP {r.status_code}"
            except requests.RequestException as e:
                err = type(e).__name__
            time.sleep(2 + 3 * k)
        self.failed.append((str(path.relative_to(RAW_NYC)), url, err))
        return path if path.exists() else None

    def soda(self, path: Path, domain: str, dataset: str, **q):
        return self.get(path, f"https://{domain}/resource/{dataset}.csv", params={f"${k}": v for k, v in q.items()})

    def kalshi_pages(self, stem: str, endpoint: str, params: dict, key="markets", max_pages=60) -> list[dict]:
        out, cursor = [], None
        for i in range(max_pages):
            q = dict(params, limit=1000)
            if cursor:
                q["cursor"] = cursor
            p = self.get(RAW_NYC / "kalshi" / f"{stem}_p{i:02d}.json", KALSHI_BASE_URL + endpoint, params=q, timeout=60)
            if p is None:
                break
            j = json.loads(p.read_text(encoding="utf-8"))
            out += j.get(key, [])
            cursor = j.get("cursor")
            if not cursor or not j.get(key):
                break
            if not p.exists():
                time.sleep(0.2)
        return out


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


def load_weather(F: Fetcher, end: str) -> tuple[pd.DataFrame, dict]:
    """Central Park daily maxt, mint, pcpn, snow, snwd from ACIS (1991 on). Trace = 0 with a flag; M = missing."""
    p = F.get(RAW_NYC / "acis" / "central_park_daily.json", "https://data.rcc-acis.org/StnData",
              json_body={"sid": "94728", "sdate": CLIM[0], "edate": end, "elems": "maxt,mint,pcpn,snow,snwd", "meta": "name,sids,ll"})
    if p is None:
        raise SystemExit("Central Park weather could not be downloaded and no cached copy exists.")
    j = json.loads(p.read_text(encoding="utf-8"))
    rows = []
    for d, tx, tn, pr, sn, sd in j["data"]:
        def val(v):
            v = str(v).strip()
            if v == "T":
                return 0.0
            return _num(re.sub(r"[A-Za-z]+$", "", v)) if v not in ("M", "S", "") else np.nan
        rows.append((d, val(tx), val(tn), val(pr), val(sn), val(sd), str(pr).strip() == "T"))
    w = pd.DataFrame(rows, columns=["date", "tmax", "tmin", "prcp", "snow", "snwd", "prcp_trace"])
    w["date"] = pd.to_datetime(w["date"])
    w = w.set_index("date")
    w = w[w.index <= pd.Timestamp(end)]
    doy = w.index.day_of_year.to_numpy()
    H = np.column_stack([np.ones(len(w))] + [f(2 * np.pi * k * doy / 365.25) for k in (1, 2, 3) for f in (np.cos, np.sin)])
    m = ((w.index >= CLIM[0]) & (w.index <= CLIM[1]) & w["tmax"].notna()).to_numpy()
    coef = np.linalg.lstsq(H[m], w["tmax"].to_numpy()[m], rcond=None)[0]
    w["tmax_norm"] = H @ coef
    w["tmax_anom"] = w["tmax"] - w["tmax_norm"]
    return w, j.get("meta", {})


def load_hourly(F: Fetcher, y0: int, y1: int) -> pd.DataFrame:
    """Hourly precipitation (inches) at Central Park from IEM; timestamps in UTC, the hour starting at `valid`."""
    parts = []
    for y in range(y0, y1 + 1):
        p = F.get(RAW_NYC / "iem_hourly" / f"NYC_hourly_precip_{y}.csv", "https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py",
                  params={"network": "NY_ASOS", "station": "NYC", "tz": "UTC", "year1": y, "month1": 1, "day1": 1,
                          "year2": y + 1, "month2": 1, "day2": 1})
        if p is None:
            continue
        try:
            d = pd.read_csv(p, usecols=["valid", "precip_in"])
        except (ValueError, pd.errors.ParserError, pd.errors.EmptyDataError):
            continue
        parts.append(d)
    if not parts:
        return pd.DataFrame(columns=["utc", "precip"])
    h = pd.concat(parts, ignore_index=True)
    h["utc"] = pd.to_datetime(h["valid"], errors="coerce")
    h["precip"] = pd.to_numeric(h["precip_in"], errors="coerce")
    return h.dropna(subset=["utc", "precip"]).drop_duplicates("utc").sort_values("utc")[["utc", "precip"]]


def hourly_daily(h: pd.DataFrame) -> pd.DataFrame:
    """Per calendar day: hourly total on the climate day (midnight-midnight standard time) and local-clock windows."""
    if h.empty:
        return pd.DataFrame()
    utc = h["utc"].dt.tz_localize("UTC")
    loc = utc.dt.tz_convert("America/New_York")
    lst = utc - pd.Timedelta(hours=5)
    lday = pd.to_datetime(loc.dt.strftime("%Y-%m-%d"))
    hr = loc.dt.hour.to_numpy()
    pr = h["precip"].to_numpy()
    out = pd.DataFrame({"hr_total_lst": pd.Series(pr).groupby(pd.to_datetime(lst.dt.strftime("%Y-%m-%d")).to_numpy()).sum(),
                        "hr_n": pd.Series(pr).groupby(pd.to_datetime(lst.dt.strftime("%Y-%m-%d")).to_numpy()).size()})
    def win(mask, shift_back=None):
        day = lday.to_numpy().copy()
        if shift_back is not None:
            day = np.where(shift_back, day - np.timedelta64(1, "D"), day)
        return pd.Series(np.where(mask, pr, 0.0)).groupby(day).sum()
    out["rain_bh"] = win((hr >= BH[0]) & (hr < BH[1]))
    out["rain_dinner"] = win((hr >= 17) & (hr < 22))
    out["rain_lunch"] = win((hr >= 11) & (hr < 15))
    out["rain_eve"] = win((hr >= 18) | (hr < 1), shift_back=(hr < 1))          # 18:00 to 01:00 next day
    out["bh_wet_hours"] = pd.Series(((hr >= BH[0]) & (hr < BH[1]) & (pr >= 0.01)).astype(float)).groupby(lday.to_numpy()).sum()
    return out


def kalshi_date(event_ticker: str):
    m = re.search(r"-(\d{2})([A-Z]{3})(\d{2})(?:-|$)", event_ticker or "")
    if not m:
        return pd.NaT
    try:
        return pd.Timestamp(year=2000 + int(m.group(1)), month="JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split().index(m.group(2)) + 1, day=int(m.group(3)))
    except ValueError:
        return pd.NaT


def load_kalshi(F: Fetcher) -> dict:
    """Series terms, the historical NYC high-temperature ladders and rain markets, and today's open quotes."""
    K = {"series": {}, "ladders": pd.DataFrame(), "rain": pd.DataFrame(), "open": pd.DataFrame()}
    for s in ("KXHIGHNY", "KXRAIN", "KXRAINNYC", "KXRAINNYCM"):
        p = F.get(RAW_NYC / "kalshi" / f"series_{s}.json", f"{KALSHI_BASE_URL}/series/{s}", timeout=60)
        if p is not None:
            K["series"][s] = json.loads(p.read_text(encoding="utf-8")).get("series", {})
    hi = F.kalshi_pages("hist_KXHIGHNY", "/historical/markets", {"series_ticker": "KXHIGHNY"}) + \
        F.kalshi_pages("live_KXHIGHNY", "/markets", {"series_ticker": "KXHIGHNY", "status": "settled"})
    ev = {}
    for m in hi:
        ev.setdefault(m.get("event_ticker"), {})[m.get("ticker")] = m
    rows = []
    for et, ms in ev.items():
        ms = list(ms.values())
        lo = [m for m in ms if m.get("strike_type") == "less"]
        up = [m for m in ms if m.get("strike_type") == "greater"]
        mid = sorted([m for m in ms if m.get("strike_type") == "between"], key=lambda m: _num(m.get("floor_strike")))
        r = {"date": kalshi_date(et), "event": et, "n_markets": len(ms), "standard": len(lo) == 1 and len(up) == 1 and len(mid) == 4}
        if r["standard"]:
            order = lo + mid + up
            res = [m.get("result") for m in order]
            r.update(low_cap=_num(lo[0].get("cap_strike")), high_floor=_num(up[0].get("floor_strike")),
                     b1_floor=_num(mid[0].get("floor_strike")), b4_cap=_num(mid[3].get("cap_strike")),
                     win_pos=res.index("yes") if res.count("yes") == 1 else np.nan,
                     settle=np.nanmax([_num(m.get("expiration_value")) for m in order] + [np.nan]) if any(m.get("expiration_value") for m in order) else np.nan,
                     volume=sum(_num(m.get("volume_fp")) for m in order),
                     source=(order[0].get("rules_primary") or "")[-90:])
        rows.append(r)
    if rows:
        K["ladders"] = pd.DataFrame(rows).dropna(subset=["date"]).sort_values("date").drop_duplicates("date").set_index("date")
    rn = F.kalshi_pages("hist_KXRAINNYC", "/historical/markets", {"series_ticker": "KXRAINNYC"}) + \
        [m for m in F.kalshi_pages("hist_KXRAIN", "/historical/markets", {"series_ticker": "KXRAIN"}) if str(m.get("ticker", "")).endswith("-NYC")] + \
        [m for m in F.kalshi_pages("live_KXRAIN", "/markets", {"series_ticker": "KXRAIN", "status": "settled"}) if str(m.get("ticker", "")).endswith("-NYC")]
    rows = [{"date": kalshi_date(m.get("event_ticker")), "ticker": m.get("ticker"), "result": m.get("result"),
             "floor_strike": _num(m.get("floor_strike")), "settle": _num(m.get("expiration_value")), "volume": _num(m.get("volume_fp")),
             "last_price": _num(m.get("last_price_dollars")), "rules": m.get("rules_primary") or ""} for m in rn]
    if rows:
        r = pd.DataFrame(rows).dropna(subset=["date"])
        r = r[(r["floor_strike"].fillna(0) == 0) & r["result"].isin(["yes", "no"])]      # drop the 2022 "more than X inch" variants
        K["rain"] = r.sort_values("date").drop_duplicates("date").set_index("date")
    rows = []
    for s in ("KXHIGHNY", "KXRAIN"):
        p = F.get(RAW_NYC / "kalshi" / f"open_events_{s}.json", f"{KALSHI_BASE_URL}/events", params={"series_ticker": s, "status": "open", "with_nested_markets": "true", "limit": 20}, timeout=60)
        if p is None:
            continue
        for e in json.loads(p.read_text(encoding="utf-8")).get("events", []):
            for m in e.get("markets", []):
                if s == "KXRAIN" and not str(m.get("ticker", "")).endswith("-NYC"):
                    continue
                rows.append({"series": s, "ticker": m.get("ticker"), "sub_title": m.get("yes_sub_title"), "strike_type": m.get("strike_type"),
                             "floor": _num(m.get("floor_strike")), "cap": _num(m.get("cap_strike")), "yes_bid": _num(m.get("yes_bid_dollars")),
                             "yes_ask": _num(m.get("yes_ask_dollars")), "volume": _num(m.get("volume_fp")), "open_time": m.get("open_time"),
                             "close_time": m.get("close_time"), "rules": m.get("rules_primary"), "early_close": m.get("early_close_condition")})
    K["open"] = pd.DataFrame(rows)
    return K


def load_opentable(F: Fetcher) -> pd.DataFrame:
    """Daily seated-diner change for the city of New York from archived copies of opentable.com/state-of-industry."""
    parts = []
    for ts in OPENTABLE_SNAPSHOTS:
        p = F.get(RAW_NYC / "opentable" / f"state_of_industry_{ts}.html", f"https://web.archive.org/web/{ts}id_/https://www.opentable.com/state-of-industry", timeout=240)
        if p is None:
            continue
        t = p.read_text(encoding="utf-8", errors="replace")
        i = t.find("__INITIAL_STATE__")
        if i < 0:
            continue
        try:
            obj, _ = json.JSONDecoder().raw_decode(t[t.find("{", i):])
        except ValueError:
            CHECKS[f"OpenTable capture {ts} could not be parsed (truncated page)"] = (1.0, "skipped")
            continue
        if "covidDataCenter" in obj:                      # 2020-02-18 on, every year compared with 2019
            fb = obj["covidDataCenter"]["fullbook"]
            city = next((c for c in fb["cities"] if c.get("name") == "New York"), None)
            if city:
                d = pd.DataFrame({"date": pd.to_datetime(fb["headers"], format="%Y/%m/%d"), "yoy": pd.to_numeric(pd.Series(city["yoy"]), errors="coerce")})
                d = d[d["date"] < "2023-01-01"].assign(base_year=2019, vintage=ts)
                parts.append(d)
        elif "stateOfTheIndustry" in obj:                 # one calendar year compared with the year before
            sd = obj["stateOfTheIndustry"].get("seatedDiners", {})
            city = next((c for c in sd.get("cities", []) if c.get("name") == "New York"), None)
            if city and sd.get("dailyHeaders"):
                d = pd.DataFrame({"date": pd.to_datetime(sd["dailyHeaders"]), "yoy": pd.to_numeric(pd.Series(city["dailyYoY"]), errors="coerce")})
                d = d.assign(base_year=d["date"].dt.year - 1, vintage=ts)
                parts.append(d)
    if not parts:
        return pd.DataFrame(columns=["yoy", "base_year", "vintage", "base_date"])
    allv = pd.concat(parts, ignore_index=True).dropna(subset=["yoy"])
    g = allv.groupby(["date", "base_year"])["yoy"]
    multi = g.size() > 1
    CHECKS["OpenTable: dates present in more than one capture"] = (float(multi.sum()), "later captures win")
    spread = (g.max() - g.min())[multi]
    for y in sorted(set(spread.index.get_level_values("date").year)):
        sy = spread[spread.index.get_level_values("date").year == y]
        CHECKS[f"OpenTable {y}: largest and median difference between captures on the same date (percentage points)"] = (
            float(sy.max()), f"median {sy.median():.2f} over {len(sy)} dates; 0 = captures agree exactly")
    ot = allv.sort_values(["date", "vintage"]).drop_duplicates("date", keep="last")
    # "the same day of the same week" of the base year: 52 weeks back per year. Checked on the data: Valentine's Day
    # and Thanksgiving spikes sit 364 days apart, and base-day rain enters with the opposite sign only at this offset.
    ot["base_date"] = ot["date"] - pd.to_timedelta(364 * (ot["date"].dt.year - ot["base_year"]), unit="D")
    return ot.set_index("date")


def load_card(F: Fetcher) -> pd.DataFrame:
    p = F.get(RAW_NYC / "opportunity_insights" / "Affinity - City - Daily.csv",
              "https://raw.githubusercontent.com/OpportunityInsights/EconomicTracker/main/data/Affinity%20-%20City%20-%20Daily.csv")
    if p is None:
        return pd.DataFrame()
    d = pd.read_csv(p, na_values=".", low_memory=False)
    d = d[(d["cityid"] == 2) & (d["freq"] == "d")]
    d = d.assign(date=pd.to_datetime(d[["year", "month", "day"]])).set_index("date").sort_index()
    return d[["spend_acf", "spend_retail_no_grocery", "spend_all"]].apply(pd.to_numeric, errors="coerce").dropna(how="all")


def load_google(F: Fetcher) -> pd.DataFrame:
    out = RAW_NYC / "google_mobility" / "nyc_counties_mobility.csv"
    if not (out.exists() and not F.refresh):
        z = F.get(RAW_NYC / "google_mobility" / "Region_Mobility_Report_CSVs.zip", "https://www.gstatic.com/covid19/mobility/Region_Mobility_Report_CSVs.zip", timeout=600)
        if z is None:
            return pd.DataFrame()
        keep = []
        with zipfile.ZipFile(z) as zf:                    # read members in place; nothing is extracted to disk
            for name in zf.namelist():
                if re.fullmatch(r"202[0-2]_US_Region_Mobility_Report\.csv", name):
                    with zf.open(name) as fh:
                        for ch in pd.read_csv(fh, chunksize=200_000, dtype=str):
                            keep.append(ch[(ch["sub_region_1"] == "New York") & ch["sub_region_2"].isin(BOROUGH_COUNTIES)])
        pd.concat(keep, ignore_index=True).to_csv(out, index=False)
        z.unlink()                                        # 98 MB; the filtered rows are what the analysis reads
    g = pd.read_csv(out, dtype=str)
    g["date"] = pd.to_datetime(g["date"])
    cols = [c for c in g.columns if c.endswith("_percent_change_from_baseline")]
    g[cols] = g[cols].apply(pd.to_numeric, errors="coerce")
    full = g.groupby("date")["retail_and_recreation_percent_change_from_baseline"].count() == len(BOROUGH_COUNTIES)
    m = g.groupby("date")[cols].mean()
    return m[full.reindex(m.index).fillna(False)].rename(columns=lambda c: c.replace("_percent_change_from_baseline", ""))


def load_open_data(F: Fetcher, end: str) -> dict[str, pd.Series]:
    """Daily aggregates computed server side on the NYC and New York State open-data portals."""
    S = {}
    def read(p, datecol):
        d = pd.read_csv(p)
        d[datecol] = pd.to_datetime(d[datecol], errors="coerce")
        return d.dropna(subset=[datecol])
    p = F.soda(RAW_NYC / "mta_daily" / "mta_daily_ridership_sayj-mze2.csv", "data.ny.gov", "sayj-mze2", limit=100000, order="date,mode")
    if p is not None:
        d = read(p, "date")
        d["count"] = pd.to_numeric(d["count"], errors="coerce")
        pv = d.pivot_table(index="date", columns="mode", values="count", aggfunc="sum")
        for col, key in (("Subway", "subway"), ("Bus", "bus")):
            if col in pv:
                S[key] = pv[col].where(pv[col] > 0)
    parts = []
    for y in range(2020, pd.Timestamp(end).year + 1):
        ds = "wujg-7c2s" if y <= 2024 else "5wq4-mkjj"
        ids = ",".join(f"'{k}'" for k in DINING_COMPLEXES)
        p = F.soda(RAW_NYC / "mta_hourly" / f"evening_dining_complexes_{y}.csv", "data.ny.gov", ds,
                   select="date_trunc_ymd(transit_timestamp) as day,sum(ridership) as n,count(distinct station_complex_id) as k",
                   where=f"station_complex_id in ({ids}) and transit_timestamp >= '{y}-01-01T00:00:00' and transit_timestamp < '{y + 1}-01-01T00:00:00' and date_extract_hh(transit_timestamp) >= 18",
                   group="day", order="day", limit=5000)
        if p is not None:
            parts.append(read(p, "day"))
    if parts:
        d = pd.concat(parts).set_index("day").sort_index()
        S["subway_eve_dining"] = d["n"].where(d["k"] == len(DINING_COMPLEXES))
    p = F.soda(RAW_NYC / "nyc_ferry" / "ferry_daily_boardings_t5n6-gx8c.csv", "data.cityofnewyork.us", "t5n6-gx8c",
               select="date,sum(boardings) as boardings", group="date", order="date", limit=50000)
    if p is not None:
        d = read(p, "date").set_index("date")
        S["ferry"] = d["boardings"].where(d["boardings"] > 0)
    cols = []
    for sid in BIKE_SENSORS:
        p = F.soda(RAW_NYC / "dot_bike" / f"bike_daily_sensor_{sid}_ct66-47at.csv", "data.cityofnewyork.us", "ct66-47at",
                   select="date_trunc_ymd(timestamp) as day,sum(counts) as n,count(*) as recs", where=f"sensor_id='{sid}' and travelmode='bike'",
                   group="day", order="day", limit=50000)
        if p is not None:
            d = read(p, "day").set_index("day")
            full = d["recs"] >= 0.98 * d["recs"].mode().iloc[0]            # a complete day of 15-minute records
            cols.append(d["n"].where(full & (d["n"] > 0)).rename(sid))
    if len(cols) == len(BIKE_SENSORS):
        S["bike_bridges"] = pd.concat(cols, axis=1, sort=True).sum(axis=1, min_count=len(cols))
    p = F.soda(RAW_NYC / "brooklyn_bridge_peds" / "bb_peds_daily_6fi9-q3ta.csv", "data.cityofnewyork.us", "6fi9-q3ta",
               select="date_trunc_ymd(hour_beginning) as day,sum(pedestrians) as peds,count(*) as hrs", group="day", order="day", limit=5000)
    if p is not None:
        d = read(p, "day").set_index("day")
        S["bb_peds"] = d["peds"].where((d["hrs"] == 24) & (d["peds"] > 0))
    p = F.soda(RAW_NYC / "outdoor_dining_permits" / "open_restaurants_counts_pitm-atqc.csv", "data.cityofnewyork.us", "pitm-atqc",
               select="seating_interest_sidewalk,count(*) as n", group="seating_interest_sidewalk")
    if p is not None:
        S["_open_restaurants"] = pd.read_csv(p)
    return S


# ----------------------------------------------------------------------------------------------- calendar
def _nth(y, m, wd, n):
    if n > 0:
        d = date(y, m, 1)
        d += timedelta(days=(wd - d.weekday()) % 7 + 7 * (n - 1))
    else:
        d = date(y, m + 1, 1) - timedelta(days=1) if m < 12 else date(y, 12, 31)
        d -= timedelta(days=(d.weekday() - wd) % 7)
    return d


def _easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = divmod(b, 4)
    g = (b - (b + 8) // 25 + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    return date(y, (h + l - 7 * m + 114) // 31, (h + l - 7 * m + 114) % 31 + 1)


def holiday_set(y0: int, y1: int) -> set:
    """Federal holidays (and observed days), restaurant and retail special days, and the Dec 24 - Jan 2 block."""
    H = set()
    for y in range(y0, y1 + 1):
        fixed = [date(y, 1, 1), date(y, 7, 4), date(y, 11, 11), date(y, 12, 25)] + ([date(y, 6, 19)] if y >= 2021 else [])
        for d in fixed:
            H.add(d)
            if d.weekday() == 5:
                H.add(d - timedelta(days=1))
            if d.weekday() == 6:
                H.add(d + timedelta(days=1))
        H |= {date(y, 1, 2), date(y, 2, 14), date(y, 3, 17), date(y, 10, 31), _nth(y, 1, 0, 3), _nth(y, 2, 0, 3), _nth(y, 10, 0, 2),
              _nth(y, 5, 6, 2), _nth(y, 6, 6, 3), _nth(y, 11, 6, 1), _nth(y, 2, 6, 1 if y <= 2021 else 2), _easter(y), _easter(y) - timedelta(days=2)}
        for mon in (_nth(y, 5, 0, -1), _nth(y, 9, 0, 1)):                     # Memorial Day and Labor Day weekends
            H |= {mon - timedelta(days=k) for k in range(3)}
        tg = _nth(y, 11, 3, 4)
        H |= {tg + timedelta(days=k) for k in range(-1, 4)}
        H |= {date(y, 12, k) for k in range(24, 32)}
    return H


# ----------------------------------------------------------------------------------------------- panel
def build_panel(W, HD, OT, CARD, GM, OD, K, end) -> pd.DataFrame:
    cal = pd.date_range(START, end, freq="D")
    P = W.reindex(cal).copy()
    P.index.name = "date"
    for c in ("hr_total_lst", "hr_n", "rain_bh", "rain_dinner", "rain_lunch", "rain_eve", "bh_wet_hours"):
        P[c] = HD[c].reindex(cal) if len(HD) and c in HD else np.nan
    hol = holiday_set(cal[0].year - 1, cal[-1].year + 1)
    P["holiday"] = [d.date() in hol for d in cal]
    P["dow"] = cal.day_of_week
    P["month"] = cal.month
    P["year"] = cal.year
    for k in ("subway", "bus", "subway_eve_dining", "ferry", "bike_bridges", "bb_peds"):
        P[k] = OD[k].reindex(cal) if k in OD else np.nan
    P["gmob_retail_rec"] = GM["retail_and_recreation"].reindex(cal) if len(GM) else np.nan
    P["gmob_parks"] = GM["parks"].reindex(cal) if len(GM) else np.nan
    for c, k in (("spend_acf", "card_food_ma7"), ("spend_retail_no_grocery", "card_retail_ma7")):
        P[k] = CARD[c].reindex(cal) if len(CARD) else np.nan
    P["ot_yoy"] = OT["yoy"].reindex(cal) if len(OT) else np.nan
    P["ot_base_date"] = OT["base_date"].reindex(cal) if len(OT) else pd.NaT
    P["ot_base_year"] = OT["base_year"].reindex(cal) if len(OT) else np.nan
    L = K["ladders"]
    if len(L):
        L = L[L["standard"] & L["win_pos"].notna()]
        for c in ("win_pos", "low_cap", "high_floor", "settle"):
            P["kx_" + c] = L[c].reindex(cal)
    else:
        P["kx_win_pos"] = np.nan
    R = K["rain"]
    P["kx_rain_yes"] = (R["result"] == "yes").astype(float).reindex(cal) if len(R) else np.nan
    return P


def weather_terms(P: pd.DataFrame) -> dict[str, np.ndarray]:
    """Every weather regressor and payout as an array on the calendar (NaN where the weather is missing)."""
    pr, sn, tx, an = (P[c].to_numpy(float) for c in ("prcp", "snow", "tmax", "tmax_anom"))
    sn0 = np.where(np.isnan(sn), 0.0, sn)
    nanp = np.where(np.isnan(pr), np.nan, 1.0)
    T = {}
    snowd = (sn0 >= 0.1).astype(float) * nanp
    T["wet"] = (pr >= 0.01).astype(float) * nanp                       # Kalshi daily rain payout, current rule
    T["wet_trace"] = ((pr >= 0.01) | P["prcp_trace"].fillna(False).to_numpy(bool)).astype(float) * nanp   # rule before 2026-07-15
    T["rain_day"] = T["wet"] * (1 - snowd)
    T["snow_day"] = snowd
    def lab(lo, hi, unit=""):
        return f"{lo:g}+{unit}" if not np.isfinite(hi) else (f"<{hi:g}{unit}" if not np.isfinite(lo) else f"{lo:g} to {hi:g}{unit}")
    for name, bins in (("rain", RAIN_BINS), ("rain3", RAIN3_BINS)):
        for lo, hi in bins:
            T[f"{name} {lab(lo, hi, ' in')}"] = ((pr >= lo) & (pr < hi)).astype(float) * (1 - snowd) * nanp
    for lo, hi in SNOW_BINS:
        T[f"snow {lab(lo, hi, ' in')}"] = ((sn0 >= lo) & (sn0 < hi)).astype(float) * nanp
    nant = np.where(np.isnan(tx), np.nan, 1.0)
    for lo, hi in TMAX_BINS:
        T[f"tmax {lab(lo, hi, 'F')}"] = ((tx >= lo) & (tx < hi)).astype(float) * nant
    for lo, hi in ANOM_BINS:
        T[f"anom {lab(lo, hi, 'F')}"] = ((an >= lo) & (an < hi)).astype(float) * nant
    T["tmaxref 70 to 80F"] = ((tx >= 70) & (tx < 80)).astype(float) * nant      # only used when 40-49F is the reference
    T["anom_per10F"] = an / 10.0
    T["cold_day_le32"] = (tx < 32.5).astype(float) * nant
    for name, lo, hi in IDEAL_TEMP:
        T[name] = ((tx > lo) & (tx < hi)).astype(float) * nant
    for k in (1, 2, 3):
        for base in ("rain_day", "snow_day"):
            T[f"{base}_lag{k}"] = np.concatenate([np.full(k, np.nan), T[base][:-k]])
    T["rain_day_lead1"] = np.concatenate([T["rain_day"][1:], [np.nan]])
    bh = P["rain_bh"].to_numpy(float)
    okh = (P["hr_n"].to_numpy(float) >= 20)
    T["rain_in_bh"] = np.where(okh, T["rain_day"] * (bh >= 0.01), np.nan)
    T["rain_only_off_hours"] = np.where(okh, T["rain_day"] * (bh < 0.01), np.nan)
    wp = P["kx_win_pos"].to_numpy(float)
    for j, nm in enumerate(("low_tail", "bracket1", "bracket2", "bracket3", "bracket4", "high_tail")):
        T["kx_" + nm] = np.where(np.isnan(wp), np.nan, (wp == j).astype(float))
    return T


def build_series(P: pd.DataFrame) -> dict[str, dict]:
    cal = P.index
    n = len(cal)
    pand = np.asarray((cal >= PANDEMIC[0]) & (cal <= PANDEMIC[1]))
    S = {}
    def add(key, kind, y, mask, base_idx=None, regime=None):
        mask = mask & np.isfinite(y)
        if mask.sum() >= 80:
            rank, label, what = SERIES_META[key]
            S[key] = dict(key=key, kind=kind, y=y, mask=mask, base_idx=base_idx, regime=regime, rank=rank, label=label, what=what)
    with np.errstate(divide="ignore", invalid="ignore"):
        for key in ("subway_eve_dining", "bb_peds", "ferry", "subway", "bike_bridges"):
            v = P[key].to_numpy(float)
            add(key, "level", np.where(v > 0, v, np.nan), ~pand)
        g = P["gmob_retail_rec"].to_numpy(float)
        add("gmob_retail_rec", "level", 1.0 + g / 100.0, np.asarray(cal >= "2020-06-22"))        # after the spring 2020 lockdown
        for key, col in (("card_food", "card_food_ma7"), ("card_retail", "card_retail_ma7")):
            m = P[col].to_numpy(float)
            z = np.full(n, np.nan)
            z[1:] = 7.0 * (m[1:] - m[:-1]) / (1.0 + m[:-1])           # (s_t - s_{t-7}) / average daily spending
            add(key, "diff7", z, np.asarray(cal >= "2020-06-22"))
        yoy = P["ot_yoy"].to_numpy(float)
        y = np.where(yoy > -97.0, 1.0 + yoy / 100.0, np.nan)             # today's covers over the base day's; closures dropped
        bd = pd.to_datetime(P["ot_base_date"])
        bidx = np.where(bd.notna(), (bd - cal[0]).dt.days.to_numpy(), -1).astype(float)
        bidx = np.where((bidx >= 0) & (bidx < n), bidx, -1).astype(int)
        by = P["ot_base_year"].fillna(-1).to_numpy().astype(int)          # the ratio's base year: its level shifts when this changes
        add("ot_diners", "ratio", y, np.asarray((cal > PANDEMIC[1]) & (cal <= "2023-12-31")) & (bidx >= 0), bidx, by)
        add("ot_online_only", "ratio", y, np.asarray(cal >= "2024-01-01") & (bidx >= 0), bidx, by)
        oo = np.zeros(n, bool)
        for a, b in OUTDOOR_ONLY:
            oo |= np.asarray((cal >= a) & (cal <= b))
        add("ot_outdoor_only", "ratio", y, oo & (bidx >= 0), bidx, by)
    return S


# ----------------------------------------------------------------------------------------------- estimation
def local_dev(V: np.ndarray, ok: np.ndarray, weeks: int, min_nb: int = 4, relative: bool = False) -> np.ndarray:
    """V minus (or, if relative, V over, minus one) the mean of V on the same weekday in the `weeks` weeks either side."""
    V = V.reshape(len(V), -1)
    Z = np.where(ok[:, None], V, 0.0)
    s, c = np.zeros_like(Z), np.zeros(len(V))
    for j in range(1, weeks + 1):
        k = 7 * j
        s[k:] += Z[:-k]
        c[k:] += ok[:-k]
        s[:-k] += Z[k:]
        c[:-k] += ok[k:]
    with np.errstate(invalid="ignore", divide="ignore"):
        base = s / c[:, None]
        out = V / base - 1.0 if relative else V - base
    out[~ok | (c < min_nb)] = np.nan
    return out


def regime_edge(regime: np.ndarray, member: np.ndarray, weeks: int) -> np.ndarray:
    """Days of a series whose baseline window (same weekday, `weeks` either side) holds a series day from another regime."""
    edge = np.zeros(len(regime), bool)
    for j in range(1, weeks + 1):
        k = 7 * j
        cross = member[k:] & member[:-k] & (regime[k:] != regime[:-k])
        edge[k:] |= cross
        edge[:-k] |= cross
    return edge


def design(s: dict, X: np.ndarray, hol: np.ndarray, weeks: int, extra: np.ndarray | None = None, base_fill: np.ndarray | None = None):
    """Return (y_dev, X_main, X_base, usable).

    level: y_dev = activity / local baseline - 1; X_main = the weather terms with the same local mean removed.
    ratio (OpenTable): the outcome is today's covers over a base-year day, so the base day's weather is added as its own
    block X_base (it should enter with the opposite sign); effects are read from X_main only. Columns flagged in
    base_fill may be unknown on the base day (Kalshi ladders start in December 2022) and are then set to zero there.
    Days whose baseline window crosses a change of base year are dropped, so no baseline mixes two base years.
    diff7 (card spending): y is the week-over-week change, X_main = X_t - X_{t-7}; no filter is needed.
    """
    y, kind = s["y"], s["kind"]
    ok = s["mask"] & np.isfinite(y) & ~hol & np.isfinite(X).all(axis=1)
    if extra is not None:
        ok &= extra
    if kind == "diff7":
        Xd = np.full_like(X, np.nan)
        Xd[7:] = X[7:] - X[:-7]
        hol7 = np.concatenate([np.ones(7, bool), hol[:-7]])
        ok &= ~hol7 & np.isfinite(Xd).all(axis=1)
        return np.where(ok, y, np.nan), np.where(ok[:, None], Xd, np.nan), None, ok
    Xb = None
    if kind == "ratio":
        b = s["base_idx"]
        Xb = np.where((b >= 0)[:, None], X[np.clip(b, 0, None)], np.nan)
        if base_fill is not None:
            Xb[:, base_fill] = np.nan_to_num(Xb[:, base_fill])
        ok &= (b >= 0) & ~hol[np.clip(b, 0, None)] & np.isfinite(Xb).all(axis=1)
        if s.get("regime") is not None:
            ok &= ~regime_edge(s["regime"], s["mask"], weeks)
    yd = local_dev(np.where(ok, y, 1.0), ok, weeks, relative=True)[:, 0]
    Xm = local_dev(np.where(ok[:, None], X, 0.0), ok, weeks)
    if Xb is not None:
        Xb = local_dev(np.where(ok[:, None], Xb, 0.0), ok, weeks)
    return yd, Xm, Xb, ok & np.isfinite(yd)


def ols_hac(y: np.ndarray, X: np.ndarray, tidx: np.ndarray, n_cal: int, lags: int):
    """OLS with Newey-West (Bartlett) covariance; gaps in the calendar are kept as gaps."""
    A = np.column_stack([np.ones(len(y)), X])
    XtXi = np.linalg.pinv(A.T @ A)
    b = XtXi @ A.T @ y
    e = y - A @ b
    Sc = np.zeros((n_cal, A.shape[1]))
    Sc[tidx] = A * e[:, None]
    meat = Sc.T @ Sc
    for l in range(1, lags + 1):
        G = Sc[l:].T @ Sc[:-l]
        meat += (1 - l / (lags + 1)) * (G + G.T)
    V = XtXi @ meat @ XtXi * len(y) / max(len(y) - A.shape[1], 1)
    r2 = 1 - e.var() / y.var() if y.var() > 0 else np.nan
    return b, V, r2


def fit_effects(s, T, terms, sub, hol, args, model, sample, combos=None) -> list[dict]:
    X = np.column_stack([T[t] for t in terms])
    yd, Xm, Xb, use = design(s, X, hol, args.baseline_weeks)
    rows = use & sub
    cnt = np.array([(np.nan_to_num(X[rows, j]) > 0).sum() for j in range(len(terms))])
    keep = [j for j, t in enumerate(terms) if cnt[j] >= MIN_TERM_DAYS or t == "anom_per10F"]
    out = []
    if rows.sum() < 60 or not keep:
        return out
    A, keepb = Xm[rows][:, keep], []
    if Xb is not None:                                    # base-year day block (OpenTable)
        cb = np.array([(np.abs(Xb[rows, j]) > 1e-12).sum() for j in range(len(terms))])
        keepb = [j for j in keep if cb[j] >= MIN_TERM_DAYS]
        A = np.column_stack([A, Xb[rows][:, keepb]])
    b, V, r2 = ols_hac(yd[rows], A, np.flatnonzero(rows), len(yd), args.hac_lags)
    def row(term, est, se, nd, role="effect"):
        return dict(series=s["key"], rank=s["rank"], model=model, sample=sample, term=term, role=role, beta=est, se=se,
                    pct=100 * est, pct_lo=100 * (est - 1.96 * se), pct_hi=100 * (est + 1.96 * se),
                    t=est / se if se > 0 else np.nan, n_obs=int(rows.sum()), n_term_days=int(nd), r2=r2)
    for i, j in enumerate(keep):
        out.append(row(terms[j], b[i + 1], math.sqrt(max(V[i + 1, i + 1], 0)), cnt[j]))
    for i, j in enumerate(keepb):
        q = len(keep) + i + 1
        out.append(row(terms[j], b[q], math.sqrt(max(V[q, q], 0)), cnt[j], role="base_day_check"))
    for name, members in (combos or {}).items():
        idx = [keep.index(terms.index(m)) + 1 for m in members if m in terms and terms.index(m) in keep]
        if len(idx) == len(members):
            w = np.zeros(len(b))
            w[idx] = 1
            out.append(row(name, float(w @ b), math.sqrt(max(float(w @ V @ w), 0)), min(cnt[terms.index(m)] for m in members)))
    return out


def run_effects(S, T, P, args) -> pd.DataFrame:
    hol = P["holiday"].to_numpy(bool)
    mon, dow = P["month"].to_numpy(), P["dow"].to_numpy()
    outdoor = np.isin(mon, OUTDOOR_MONTHS)
    subs = {"all": np.ones(len(P), bool), "apr_oct": outdoor, "nov_mar": ~outdoor, "weekday": dow < 5, "weekend": dow >= 5,
            "apr_oct_weekend": outdoor & (dow >= 5)}
    names = lambda pre: [t for t in T if t.startswith(pre + " ")]
    M = {
        "occurrence": (["rain_day", "snow_day"], list(subs), None),
        "amount3": (names("rain3") + ["snow_day"], list(subs), None),
        "amount": (names("rain") + names("snow"), ["all", "apr_oct"], None),
        "full_abs": (names("rain") + names("snow") + names("tmax"), ["all", "apr_oct", "nov_mar"], None),
        "full_abs_winter": (names("rain") + names("snow") + [t for t in names("tmax") if t != "tmax 40 to 50F"] + ["tmaxref 70 to 80F"], ["nov_mar"], None),
        "full_anom": (names("rain") + names("snow") + names("anom"), ["all", "apr_oct", "nov_mar"], None),
        "cold": (["rain_day", "snow_day", "cold_day_le32"], ["all", "nov_mar"], None),
        "lags": (["rain_day", "rain_day_lag1", "rain_day_lag2", "rain_day_lag3", "snow_day", "snow_day_lag1", "snow_day_lag2", "snow_day_lag3",
                  "rain_day_lead1", "anom_per10F"], ["all", "apr_oct"],
                 {"rain_day net over 4 days": ["rain_day", "rain_day_lag1", "rain_day_lag2", "rain_day_lag3"],
                  "rain_day lags 1-3": ["rain_day_lag1", "rain_day_lag2", "rain_day_lag3"],
                  "snow_day net over 4 days": ["snow_day", "snow_day_lag1", "snow_day_lag2", "snow_day_lag3"]}),
        "timing": (["rain_in_bh", "rain_only_off_hours", "snow_day"], ["all", "apr_oct"], None),
    }
    rows = []
    for s in S.values():
        for model, (terms, samples, combos) in M.items():
            for smp in samples:
                rows += fit_effects(s, T, terms, subs[smp], hol, args, model, smp, combos)
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------------------------- hedge test
def loyo(y, Xmain, Xbase, years):
    """Leave-one-year-out OLS of y on [1, Xmain, Xbase]; the prediction for year i uses the Xmain coefficients only."""
    pred = np.full(len(y), np.nan)
    k = Xmain.shape[1]
    Z = Xmain if Xbase is None else np.column_stack([Xmain, Xbase])
    for yr in np.unique(years):
        te = years == yr
        if te.all():
            return pred
        b = np.linalg.lstsq(np.column_stack([np.ones((~te).sum()), Z[~te]]), y[~te], rcond=None)[0]
        pred[te] = Xmain[te] @ b[1:1 + k]
    return pred


def he(target, hedge):
    v = np.var(target)
    return float(1 - np.var(target - hedge) / v) if v > 0 else np.nan


def shortfall_cut(d, h):
    base = np.clip(-d, 0, None).mean()
    return float(1 - np.clip(-(d - (h - h.mean())), 0, None).mean() / base) if base > 0 else np.nan


def boot_he(target, hedge, blocks, n_boot, rng):
    """Percentile interval for HE from resampling calendar-month blocks."""
    u = target - hedge
    ids, inv = np.unique(blocks, return_inverse=True)
    st = np.zeros((len(ids), 5))
    for j, v in enumerate((np.ones_like(u), u, u * u, target, target * target)):
        st[:, j] = np.bincount(inv, weights=v, minlength=len(ids))
    cnt = rng.multinomial(len(ids), np.full(len(ids), 1 / len(ids)), size=n_boot)
    t = cnt @ st
    vu = t[:, 2] / t[:, 0] - (t[:, 1] / t[:, 0]) ** 2
    vd = t[:, 4] / t[:, 0] - (t[:, 3] / t[:, 0]) ** 2
    q = np.nanpercentile(1 - vu / vd, [5, 95])
    return float(q[0]), float(q[1])


def run_hedge(S, T, P, args):
    """Daily and monthly-sum hedge effectiveness, leave-one-year-out (or one quarter, see `folds`), plus payout/shortfall alignment."""
    rng = np.random.default_rng(args.seed)
    hol = P["holiday"].to_numpy(bool)
    mon, dow, yr = P["month"].to_numpy(), P["dow"].to_numpy(), P["year"].to_numpy()
    ym = yr * 100 + mon
    outdoor = np.isin(mon, OUTDOOR_MONTHS)
    names = lambda pre: [t for t in T if t.startswith(pre + " ")]
    wterms = names("rain") + names("snow") + names("tmax")
    ladder = ["kx_low_tail", "kx_bracket1", "kx_bracket3", "kx_bracket4", "kx_high_tail"]       # bracket2 is the base
    has_ladder = np.isfinite(T["kx_low_tail"])
    SETS = [("daily rain yes/no", ["wet"], None, "listed"),
            ("daily rain yes/no (ladder days)", ["wet"], has_ladder, "listed"),
            ("daily high-temp ladder (6 markets)", ladder, has_ladder, "listed"),
            ("rain + high-temp ladder", ["wet"] + ladder, has_ladder, "listed"),
            ("fixed temperature thresholds (not listed)", [n for n, _, _ in IDEAL_TEMP], None, "hypothetical"),
            ("rain + fixed thresholds (not listed)", ["wet"] + [n for n, _, _ in IDEAL_TEMP], None, "hypothetical"),
            ("rain amount contract, 5 rain bins + 4 snowfall bins (not listed)", names("rain") + names("snow"), None, "hypothetical")]
    daily, monthly, align = [], [], []
    for key in HEDGE_SERIES:
        if key not in S:
            continue
        s = S[key]
        for smp, sub in (("all", np.ones(len(P), bool)), ("apr_oct", outdoor), ("weekend", dow >= 5)):
            for label, cols, avail, status in SETS:
                X = np.column_stack([T[c] for c in wterms + cols])
                fill = np.array([c.startswith("kx_") for c in wterms + cols])
                yd, Xm, Xb, use = design(s, X, hol, args.baseline_weeks, extra=avail, base_fill=fill)
                rows = use & sub
                if rows.sum() < 150:
                    continue
                d, years, kw, fold_kind = yd[rows], yr[rows], len(wterms), "year"
                if len(np.unique(years)) < 3:             # too few years to leave one out: leave one quarter out instead
                    years, fold_kind = yr[rows] * 10 + (mon[rows] - 1) // 3, "quarter"
                if len(np.unique(years)) < 3:
                    continue
                w = loyo(d, Xm[rows][:, :kw], None if Xb is None else Xb[rows][:, :kw], years)
                h = loyo(d, Xm[rows][:, kw:], None if Xb is None else Xb[rows][:, kw:], years)
                if not (np.isfinite(w).all() and np.isfinite(h).all()):
                    continue
                lo, hi = boot_he(d, h, ym[rows], args.n_boot, rng)
                wl, wh = boot_he(w, h, ym[rows], args.n_boot, rng)
                Zc = Xm[rows][:, kw:] if Xb is None else np.column_stack([Xm[rows][:, kw:], Xb[rows][:, kw:]])
                b_full = np.linalg.lstsq(np.column_stack([np.ones(rows.sum()), Zc]), d, rcond=None)[0][1:]
                daily.append(dict(series=key, rank=s["rank"], sample=smp, contract=label, status=status, n_days=int(rows.sum()), folds=f"{len(np.unique(years))} {fold_kind}s",
                                  sd_dev_pct=100 * d.std(), weather_share_of_total=he(d, w), he_total=he(d, h), he_total_lo=lo, he_total_hi=hi,
                                  he_weather=he(w, h), he_weather_lo=wl, he_weather_hi=wh, shortfall_cut=shortfall_cut(d, h),
                                  corr=float(np.corrcoef(d, h)[0, 1]) if h.std() > 0 else np.nan,
                                  rain_coef_pct=100 * b_full[0] if cols[0] == "wet" else np.nan, payout_day_share=float(np.nan_to_num(X[rows, kw]).mean())))
                if smp == "all":
                    g = pd.DataFrame({"ym": ym[rows], "d": d, "h": h, "w": w}).groupby("ym").agg(d=("d", "sum"), h=("h", "sum"), w=("w", "sum"), n=("d", "size"))
                    g = g[g["n"] >= 18]
                    if len(g) >= 12:
                        monthly.append(dict(series=key, rank=s["rank"], target="sum of daily deviations", contract=label, status=status, n_months=len(g),
                                            sd_month_pct=100 * (g["d"] / g["n"]).std(), he_total=he(g["d"].to_numpy(), g["h"].to_numpy()),
                                            he_weather=he(g["w"].to_numpy(), g["h"].to_numpy()), weather_share_of_total=he(g["d"].to_numpy(), g["w"].to_numpy())))
                if label == "daily rain yes/no":
                    pay = np.nan_to_num(X[rows, kw]) > 0
                    eve = P["rain_eve"].to_numpy(float)[rows]
                    for thr in (0.0, -0.02, -0.05):
                        short = d < thr
                        align.append(dict(series=key, rank=s["rank"], sample=smp, shortfall_definition=f"activity below baseline by more than {abs(thr) * 100:g}%",
                                          n_days=int(rows.sum()), payout_days=int(pay.sum()), share_days_with_shortfall=float(short.mean()),
                                          payout_days_without_shortfall=float((~short[pay]).mean()) if pay.any() else np.nan,
                                          shortfall_days_without_payout=float((~pay[short]).mean()) if short.any() else np.nan,
                                          mean_dev_payout_days_pct=100 * float(d[pay].mean()) if pay.any() else np.nan,
                                          mean_dev_other_days_pct=100 * float(d[~pay].mean()) if (~pay).any() else np.nan,
                                          payout_days_dry_evening=float((eve[pay & np.isfinite(eve)] < 0.04).mean()) if (pay & np.isfinite(eve)).any() else np.nan))
    # model-implied monthly weather effect against climatology, over every month of weather since 1991
    return pd.DataFrame(daily), pd.DataFrame(monthly), pd.DataFrame(align)


def run_monthly_implied(S, T, P, W, E, args) -> pd.DataFrame:
    """Weather-driven monthly deviation implied by the daily model, 1991 on, and how much of it each contract tracks.

    W_m = sum over days of (weather term - its 1991-2020 calendar-month mean) x daily effect. Contracts: the number
    of rain days (a strip of daily rain contracts), the monthly "above X inches" ladder, and counts of days past
    fixed temperature thresholds (not listed). All net of 1991-2020 calendar-month means; weights fitted LOYO.
    """
    Wf = W.copy()
    Wf["prcp_trace"] = Wf["prcp_trace"].astype(bool)
    for c in ("rain_bh", "hr_n", "kx_win_pos"):
        Wf[c] = np.nan
    TW = weather_terms(Wf)
    names = lambda pre: [t for t in TW if t.startswith(pre + " ")]
    wterms = names("rain") + names("snow") + names("tmax")
    mon, yr = Wf.index.month.to_numpy(), Wf.index.year.to_numpy()
    clim = np.asarray((Wf.index >= CLIM[0]) & (Wf.index <= CLIM[1]))
    def anomaly(v):
        out = np.full(len(v), np.nan)
        for m in range(1, 13):
            out[mon == m] = v[mon == m] - np.nanmean(v[(mon == m) & clim])
        return out
    A = {t: anomaly(TW[t]) for t in wterms + ["wet"] + [n for n, _, _ in IDEAL_TEMP]}
    ok = np.isfinite(np.column_stack(list(A.values()))).all(axis=1)
    g = pd.DataFrame({k: np.where(ok, v, 0.0) for k, v in A.items()}).assign(ym=yr * 100 + mon, n=ok.astype(int), prcp=np.where(ok, Wf["prcp"].to_numpy(), np.nan)).groupby("ym").sum(min_count=1)
    days = pd.Series(1, index=yr * 100 + mon).groupby(level=0).sum()
    g = g[(g["n"] == days.reindex(g.index)) & (g.index // 100 <= Wf.index[-1].year)]
    gy, gm = (g.index // 100).to_numpy(), (g.index % 100).to_numpy()
    base = np.asarray((gy >= 1991) & (gy <= 2020))
    lad = np.column_stack([(g["prcp"].to_numpy() > k).astype(float) for k in MONTH_STRIKES])
    for m in range(1, 13):
        lad[gm == m] -= lad[(gm == m) & base].mean(axis=0)
    sets = {"strip of daily rain contracts (rain-day count)": g[["wet"]].to_numpy(),
            "monthly rain ladder, above 1-8 in": lad,
            "rain-day count + monthly ladder": np.column_stack([g[["wet"]].to_numpy(), lad]),
            "fixed temperature day counts (not listed)": g[[n for n, _, _ in IDEAL_TEMP]].to_numpy(),
            "rain-day count + fixed temperature counts (not listed)": g[["wet"] + [n for n, _, _ in IDEAL_TEMP]].to_numpy()}
    rows = []
    for key in HEDGE_SERIES:
        e = E[(E["series"] == key) & (E["model"] == "full_abs") & (E["sample"] == "all") & (E["role"] == "effect")].set_index("term")["beta"] if len(E) else pd.Series(dtype=float)
        if e.empty:
            continue
        beta = np.array([e.get(t, 0.0) for t in wterms])
        Wm = g[wterms].to_numpy() @ beta
        for smp, sub in (("all months", np.ones(len(g), bool)), ("apr_oct", np.isin(gm, OUTDOOR_MONTHS))):
            for label, X in sets.items():
                h = loyo(Wm[sub], X[sub], None, gy[sub])
                rows.append(dict(series=key, rank=S[key]["rank"] if key in S else np.nan, months=smp, contract=label,
                                 status="hypothetical" if "not listed" in label else "listed", n_months=int(sub.sum()),
                                 sd_weather_month_pct=100 * float(np.std(Wm[sub] / days.reindex(g.index).to_numpy()[sub])),
                                 he_weather_implied=he(Wm[sub], h)))
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------------------------- timing and Kalshi
def run_timing(P: pd.DataFrame) -> pd.DataFrame:
    """Calendar-day rain payouts against rain in business hours, from hourly data (days with at least 20 hourly records)."""
    d = P[(P["hr_n"] >= 20) & P["prcp"].notna()]
    samples = {"all year": d["month"] > 0, "Apr-Oct": d["month"].isin(OUTDOOR_MONTHS), "May-Sep": d["month"].isin((5, 6, 7, 8, 9)),
               "Apr-Oct, Fri-Sun": d["month"].isin(OUTDOOR_MONTHS) & d["dow"].isin((4, 5, 6))}
    rows = []
    for smp, sm in samples.items():
        sub = d[sm]
        trace = sub["prcp_trace"].fillna(False).astype(bool)
        cases = [("listed: pays above 0 in, trace = no rain (since 2026-07-15)", sub["prcp"] >= 0.01),
                 ("listed before 2026-07-15: trace also pays", (sub["prcp"] >= 0.01) | trace)]
        cases += [(f"not listed: pays at {thr:.2f} in or more", sub["prcp"] >= thr) for thr in (0.10, 0.25, 0.50)]
        bh = sub["rain_bh"] >= 0.01
        for rule, pay in cases:
            w = sub[pay]
            rows.append(dict(sample=smp, payout_rule=rule, n_days=len(sub), payout_days=len(w), payout_day_share=len(w) / len(sub) if len(sub) else np.nan,
                             no_rain_11_22=float((w["rain_bh"] < 0.01).mean()) if len(w) else np.nan,
                             no_rain_17_22=float((w["rain_dinner"] < 0.01).mean()) if len(w) else np.nan,
                             under_1mm_18_01=float((w["rain_eve"] < 0.04).mean()) if len(w) else np.nan,
                             share_of_volume_11_22=float(w["rain_bh"].sum() / w["hr_total_lst"].sum()) if len(w) and w["hr_total_lst"].sum() > 0 else np.nan,
                             mean_wet_hours_of_11=float(w["bh_wet_hours"].mean()) if len(w) else np.nan,
                             bh_rain_days=int(bh.sum()), bh_rain_days_without_payout=float((~pay[bh]).mean()) if bh.any() else np.nan,
                             hourly_vs_daily_wet_agree=float(((sub["hr_total_lst"] >= 0.01) == (sub["prcp"] >= 0.01)).mean()) if len(sub) else np.nan))
    return pd.DataFrame(rows)


def run_kalshi(K: dict, P: pd.DataFrame, W: pd.DataFrame) -> pd.DataFrame:
    """Contract facts from the API: ladder shape, settlement against the station record, and a rough cost line."""
    rows = []
    def add(item, value, note=""):
        rows.append(dict(item=item, value=value, note=note))
    L = K["ladders"]
    if len(L):
        add("KXHIGHNY events pulled", len(L), f"{L.index.min().date()} to {L.index.max().date()}")
        St = L[L["standard"] & L["win_pos"].notna()].copy()
        add("KXHIGHNY events with the standard ladder (2 tails + 4 two-degree brackets) and one winner", len(St), "used in the hedge test")
        add("ladder width, low-tail cap to high-tail floor (F), median", float((St["high_floor"] - St["low_cap"] + 1).median()), "the four brackets span 8F")
        for j, nm in enumerate(("low tail", "bracket 1", "bracket 2", "bracket 3", "bracket 4", "high tail")):
            add(f"share of days settling in {nm}", float((St["win_pos"] == j).mean()), "")
        j = St.join(W[["tmax", "tmax_norm"]], how="left")
        ok = j["settle"].notna() & j["tmax"].notna()
        if ok.any():
            add("KXHIGHNY settlement value equals ACIS Central Park tmax, share of days", float((j.loc[ok, "settle"] == j.loc[ok, "tmax"]).mean()), f"n={int(ok.sum())}")
            add("KXHIGHNY settlement minus ACIS tmax, mean absolute (F)", float((j.loc[ok, "settle"] - j.loc[ok, "tmax"]).abs().mean()), "")
        mid = (j["low_cap"] + j["high_floor"]) / 2.0
        add("corr(ladder centre, same-day ACIS tmax)", float(np.corrcoef(mid[j["tmax"].notna()], j["tmax"].dropna())[0, 1]), "the ladder is re-centred on the forecast every day")
        add("sd of ACIS tmax minus ladder centre (F)", float((j["tmax"] - mid).std()), "what the ladder can pay on")
        add("sd of ACIS tmax anomaly from normal on the same days (F)", float((j["tmax"] - j["tmax_norm"]).std()), "what a business is exposed to")
        add("share of the anomaly variance already in the ladder centre when the market opens", float(1 - (j["tmax"] - mid).var() / (j["tmax"] - j["tmax_norm"]).var()),
            "1 - Var(tmax - centre) / Var(anomaly): the part no day-ahead contract can pay on at a fair price")
        add("share of days the high lands outside the four brackets (a tail pays)", float(St["win_pos"].isin([0, 5]).mean()), "")
    R = K["rain"]
    if len(R):
        j = R.join(W[["prcp", "prcp_trace"]], how="left").dropna(subset=["prcp"])
        old = j.index < pd.Timestamp(TRACE_RULE_CHANGE)
        rule = np.where(old, (j["prcp"] >= 0.01) | j["prcp_trace"].astype(bool), j["prcp"] >= 0.01)
        add("NYC daily rain markets pulled (KXRAINNYC, legacy RAINNYC, KXRAIN-NYC)", len(R), f"{R.index.min().date()} to {R.index.max().date()}")
        add("share settled Yes", float((R["result"] == "yes").mean()), "payout frequency = fair premium per $1 before any loading")
        add("rain market result matches the ACIS record under the rule in force, share", float(((j["result"] == "yes") == rule).mean()), f"trace counted as rain before {TRACE_RULE_CHANGE}; n={len(j)}")
        add("days where the result was Yes on a trace-only day", int(((j["result"] == "yes") & j["prcp_trace"].astype(bool) & (j["prcp"] < 0.01)).sum()), "old rule")
    O = K["open"]
    if len(O):
        two = O[(O["yes_bid"] > 0) & (O["yes_ask"] < 1) & (O["yes_ask"] > O["yes_bid"])]
        for s in ("KXHIGHNY", "KXRAIN"):
            t = two[two["series"] == s]
            add(f"{s} NYC open markets with a two-sided quote at pull time", len(t), "snapshot, not a history")
            if len(t):
                add(f"{s} NYC median quoted spread ($ per $1 contract)", float((t["yes_ask"] - t["yes_bid"]).median()), "snapshot")
    return pd.DataFrame(rows)


def run_robustness(S, T, P, args) -> pd.DataFrame:
    """Key estimates under other baseline widths and Newey-West lag lengths (same data, same code path)."""
    rows = []
    for name, kw in (("default", {}), ("baseline 3 weeks each side", {"baseline_weeks": 3}), ("baseline 6 weeks each side", {"baseline_weeks": 6}),
                     ("Newey-West 14 lags", {"hac_lags": 14}), ("Newey-West 56 lags", {"hac_lags": 56})):
        a = argparse.Namespace(**{**vars(args), **kw, "n_boot": 200})
        E = run_effects(S, T, P, a)
        E = E[E["role"] == "effect"]
        H = run_hedge(S, T, P, a)[0]
        for key in S:
            def pick(model, term):
                r = E[(E["series"] == key) & (E["model"] == model) & (E["sample"] == "all") & (E["term"] == term)]
                return (float(r["pct"].iloc[0]), 100 * float(r["se"].iloc[0])) if len(r) else (np.nan, np.nan)
            h = H[(H["series"] == key) & (H["sample"] == "all") & (H["contract"] == "daily rain yes/no")] if len(H) else pd.DataFrame()
            (rd, rs), (hv, hs) = pick("occurrence", "rain_day"), pick("amount3", "rain3 0.5+ in")
            rows.append(dict(variant=name, series=key, rain_day_pct=rd, rain_day_se=rs, heavy_rain_pct=hv, heavy_rain_se=hs,
                             he_total_rain_contract=float(h["he_total"].iloc[0]) if len(h) else np.nan,
                             weather_share_of_total=float(h["weather_share_of_total"].iloc[0]) if len(h) else np.nan))
    return pd.DataFrame(rows)


def run_checks(P: pd.DataFrame, S: dict) -> pd.DataFrame:
    """Evidence for two data assumptions: the card series is a trailing 7-day average; OpenTable's base day is 364 days back."""
    rows = [dict(check=k, value=v, note=n) for k, (v, n) in CHECKS.items()]
    for key in ("card_food", "card_retail"):
        if key in S:
            z = pd.Series(np.where(S[key]["mask"], S[key]["y"], np.nan))
            for lag in (1, 7, 14):
                rows.append(dict(check=f"{key}: autocorrelation of the recovered week-over-week change at lag {lag} days", value=float(z.autocorr(lag)),
                                 note="a trailing 7-day average of independent days gives 0 at lags 1 and 14 and -0.5 at lag 7"))
    yoy, bd = P["ot_yoy"], pd.to_datetime(P["ot_base_date"])
    for d in P.index[(P.index.month == 2) & (P.index.day == 14) & (P.index.year >= 2022) & yoy.notna().to_numpy()]:
        rows.append(dict(check=f"OpenTable change on {d.date()} (Valentine's Day), percent", value=float(yoy[d]), note="numerator is Valentine's Day"))
    for d in P.index[((bd.dt.month == 2) & (bd.dt.day == 14) & (P.index.year >= 2022) & yoy.notna()).to_numpy()]:
        rows.append(dict(check=f"OpenTable change on {d.date()}, whose base day under the 364-day rule is {bd[d].date()}, percent", value=float(yoy[d]),
                         note="strongly negative if the rule is right: the denominator is a Valentine's Day"))
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------------------------- output helpers
def md(df: pd.DataFrame, fmt: dict | None = None, default="{:.3g}") -> str:
    fmt = fmt or {}
    def cell(c, v):
        if isinstance(v, str):
            return v
        if v is None or (isinstance(v, float) and not np.isfinite(v)):
            return "n/a"
        if isinstance(v, (bool, np.bool_)):
            return "yes" if v else "no"
        if isinstance(v, (int, np.integer)):
            return f"{v:,}"
        if c not in fmt and float(v).is_integer() and abs(v) >= 2:
            return f"{int(v):,}"
        return fmt.get(c, default).format(v)
    head = "| " + " | ".join(map(str, df.columns)) + " |\n|" + "---|" * len(df.columns)
    return head + "\n" + "\n".join("| " + " | ".join(cell(c, v) for c, v in zip(df.columns, r)) + " |" for r in df.itertuples(index=False, name=None))


def eff_cell(r) -> str:
    star = "*" if abs(r["t"]) >= 1.96 else ""
    return f"{r['pct']:+.1f}{star} [{r['pct_lo']:+.1f}, {r['pct_hi']:+.1f}] (n={int(r['n_term_days'])})"


def effects_table(E, model, sample, terms=None, by_series_rows=True) -> pd.DataFrame:
    e = E[(E["model"] == model) & (E["sample"] == sample) & (E["role"] == "effect")]
    if e.empty:
        return pd.DataFrame()
    e = e.assign(cell=[eff_cell(r) for _, r in e.iterrows()])
    order = [k for k in SERIES_META if k in set(e["series"])]
    tlist = terms or list(dict.fromkeys(e["term"]))
    pv = e.pivot(index="series", columns="term", values="cell").reindex(index=order, columns=[t for t in tlist if t in set(e["term"])]).fillna("n/a")
    if by_series_rows:
        pv.insert(0, "days", e.groupby("series")["n_obs"].first().reindex(order).astype(int))
        pv.insert(0, "rank", [SERIES_META[k][0] for k in order])
        return pv.reset_index()
    return pv.T.reset_index().rename(columns={"term": "weather term"})


def inventory(F, P, S, OT, CARD, GM, K, hourly) -> pd.DataFrame:
    def span(col):
        v = P[col].dropna() if col in P else pd.Series(dtype=float)
        return (f"{v.index.min().date()} to {v.index.max().date()}", len(v)) if len(v) else ("not obtained", 0)
    def size(sub):
        d = RAW_NYC / sub
        return sum(f.stat().st_size for f in d.glob("*") if f.is_file()) if d.exists() else 0
    rows = []
    def add(rank, name, url, col, freq, smoothing, lic, sub, used, note):
        sp, n = span(col) if col else ("", 0)
        rows.append(dict(rank=rank, series=name, url=url, dates_obtained=sp, days=n, frequency=freq, smoothing=smoothing, licence=lic,
                         raw_folder=f"data/raw/nyc/{sub}" if sub else "", raw_bytes=size(sub) if sub else 0, used=used, note=note))
    add(1, "Opportunity Insights Economic Tracker, Affinity card spending, NYC (accommodation and food; retail excl. grocery)",
        "https://github.com/OpportunityInsights/EconomicTracker (data/Affinity - City - Daily.csv)", "card_food_ma7", "daily to 2022-06-05, weekly after",
        "7-day moving average, seasonally adjusted, indexed to January 2020", "free use with attribution to Opportunity Insights and Affinity Solutions; no formal licence file",
        "opportunity_insights", "yes, as week-over-week changes", "by cardholder home ZIP, so it includes spending outside the city and online")
    add(2, "OpenTable State of the Industry, seated diners, New York (city)", "https://www.opentable.com/state-of-industry via web.archive.org captures " + ", ".join(sorted(set(OT["vintage"])) if len(OT) else []),
        "ot_yoy", "daily", "none (daily value); percent change from the same weekday of a base year; whole percents after 2021-04", "proprietary; OpenTable asks for citation and a link back; not redistributed here",
        "opentable", "yes", "walk-ins and phone included until the June 2024 change to online reservations only")
    add(3, "Google COVID-19 Community Mobility Reports, retail and recreation, five NYC counties", "https://www.gstatic.com/covid19/mobility/Region_Mobility_Report_CSVs.zip",
        "gmob_retail_rec", "daily", "none; percent change from the median of the same weekday in 2020-01-03 to 02-06", "Google terms: free use with attribution; not redistributed here",
        "google_mobility", "yes", "ended 2022-10-15; pandemic period only")
    add(4, "MTA Subway Hourly Ridership, evening entries at 13 dining-district station complexes", "https://data.ny.gov/d/wujg-7c2s and https://data.ny.gov/d/5wq4-mkjj",
        "subway_eve_dining", "hourly, aggregated server side to days", "none", "New York State open data terms of use (public data, no restriction stated)", "mta_hourly", "yes", "entries only; people leaving these districts or residents going out")
    add(5, "Brooklyn Bridge Automated Pedestrian Counts", "https://data.cityofnewyork.us/d/6fi9-q3ta", "bb_peds", "hourly, aggregated to days", "none", "NYC Open Data terms of use (public data)",
        "brooklyn_bridge_peds", "yes", "demonstration project, 2017-10 to 2019-12")
    add(5, "NYC Ferry ridership", "https://data.cityofnewyork.us/d/t5n6-gx8c", "ferry", "hourly by stop, aggregated to days", "none", "NYC Open Data terms of use (public data)", "nyc_ferry", "yes", "system grew over time; the local baseline absorbs it")
    add(5, "MTA Daily Ridership and Traffic, subway", "https://data.ny.gov/d/sayj-mze2", "subway", "daily", "none", "New York State open data terms of use (public data)", "mta_daily", "yes", "starts 2020-03-01")
    add(5, "NYC DOT Bicycle and Pedestrian Counts, Williamsburg and Queensboro bridge bike counters", "https://data.cityofnewyork.us/d/ct66-47at", "bike_bridges", "15-minute, aggregated to days", "none",
        "NYC Open Data terms of use (public data)", "dot_bike", "yes", "DOT's pedestrian counters are four outer-borough paths from 2022; not used")
    add(0, "Weather: Central Park daily (ACIS, station 94728)", "https://data.rcc-acis.org/StnData", "tmax", "daily", "none", "NOAA, public domain", "acis", "yes", "same site as Kalshi's CLINYC")
    add(0, "Weather: Central Park hourly precipitation (Iowa Environmental Mesonet)", "https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py", "hr_total_lst", "hourly", "none", "IEM / NOAA, public", "iem_hourly", "yes", f"{len(hourly):,} hourly rows")
    add(0, "Kalshi public API: NYC high-temperature ladders, rain markets, open quotes", KALSHI_BASE_URL, "kx_win_pos", "daily markets", "n/a", "Kalshi API terms", "kalshi", "yes", "no key needed")
    return pd.DataFrame(rows)


NOT_USED = [
    ("Times Square Alliance pedestrian counts", "https://www.timessquarenyc.org/do-business/market-research-data", "monthly dashboards (PDF) are public; the daily file is on request only"),
    ("Citi Bike trips", "https://citibikenyc.com/system-data", "trip files only, several GB; no small daily aggregate on the open-data portal"),
    ("NYC taxi and for-hire trips", "https://data.cityofnewyork.us/d/v6kb-cqej", "public aggregates are monthly; daily counts need the multi-GB trip files"),
    ("NYC Parks swimming beach attendance", "https://data.cityofnewyork.us/d/fxgv-ba35", "daily lifeguard estimates in summer only; far from restaurants or shops, not used"),
    ("Staten Island Ferry daily counts", "https://data.cityofnewyork.us/d/6eng-46dm", "commuter ferry; NYC Ferry used instead"),
    ("NYC DOT pedestrian counters", "https://data.cityofnewyork.us/d/ct66-47at", "four outer-borough park paths from 2022-09; no commercial street"),
    ("Outdoor dining permits (Open Restaurants applications, Dining Out NYC)", "https://data.cityofnewyork.us/d/pitm-atqc", "exposure counts, not daily activity; counted in the run log only"),
    ("OpenTable live page", "https://www.opentable.com/state-of-industry", "refused the scripted request; archived copies used, the last one dated 2025-05-26"),
]


def make_figures(E, HDY, TM):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    # reference palette of the dataviz skill (slots 1 and 2 pass its validator on a white surface); text stays in ink
    ink, muted, grid, base, c1, c2 = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#257de0", "#f47230"
    plt.rcParams.update({"font.size": 9, "axes.edgecolor": base, "axes.labelcolor": muted, "xtick.color": muted, "ytick.color": ink,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "figure.facecolor": "white", "axes.facecolor": "white"})
    E = E[E["role"] == "effect"]
    order = [k for k in SERIES_META if k in set(E["series"])]
    labels = [f"{SERIES_META[k][1]}  [rank {SERIES_META[k][0]}]" for k in order]
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.4), sharey=True)
    for ax, (model, term, title) in zip(axes, (("occurrence", "rain_day", "Any rain day (0.01 inch or more)"), ("amount3", "rain3 0.5+ in", "Heavy rain day (0.5 inch or more)"))):
        for off, smp, col, mk, lab in ((-0.17, "all", c1, "o", "all days"), (0.17, "apr_oct_weekend", c2, "D", "April to October weekends")):
            e = E[(E["model"] == model) & (E["sample"] == smp) & (E["term"] == term)].set_index("series").reindex(order)
            ypos = np.arange(len(order)) + off
            ok = e["pct"].notna().to_numpy()
            ax.errorbar(e["pct"][ok], ypos[ok], xerr=[(e["pct"] - e["pct_lo"])[ok], (e["pct_hi"] - e["pct"])[ok]], fmt=mk, ms=6.5, color=col, ecolor=col,
                        elinewidth=2, capsize=0, markeredgecolor="white", markeredgewidth=1, label=lab)
        ax.axvline(0, color=base, lw=1)
        ax.set_title(title, loc="left", color=ink, fontsize=10)
        ax.set_xlabel("change versus a dry day, % of a normal day")
        ax.grid(axis="x", color=grid, lw=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(np.arange(len(order)))
    axes[0].set_yticklabels(labels)
    axes[0].invert_yaxis()
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, loc="upper right", bbox_to_anchor=(0.99, 0.965), ncol=2, fontsize=9)
    fig.suptitle("New York activity proxies on rain days, with 95% intervals (none is sales; rank 1 = closest to revenue)", x=0.01, ha="left", color=ink, fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(FIGURES / "nyc_rain_effect_by_series.png", dpi=150)
    plt.close(fig)
    if len(HDY):
        hd = HDY[(HDY["sample"] == "all")]
        order = [k for k in SERIES_META if k in set(hd["series"])]
        a = hd[hd["contract"] == "daily rain yes/no"].set_index("series").reindex(order)
        fig, ax = plt.subplots(figsize=(11, 5.2))
        ypos = np.arange(len(order))
        ax.barh(ypos - 0.19, 100 * a["weather_share_of_total"], height=0.32, color=base, label="every weather term together (rain and snow amount, temperature): a reference level, not a strict ceiling")
        ax.barh(ypos + 0.19, 100 * a["he_total"], height=0.32, color=c1, label="daily rain yes/no contract, as Kalshi lists it (line: 90% interval)")
        ax.errorbar(100 * a["he_total"], ypos + 0.19, xerr=[100 * (a["he_total"] - a["he_total_lo"]), 100 * (a["he_total_hi"] - a["he_total"])], fmt="none", ecolor=ink, elinewidth=1.2)
        for y, v, hi, w in zip(ypos, a["he_total"], a["he_total_hi"], a["weather_share_of_total"]):
            ax.text(max(100 * w, 0) + 0.8, y - 0.19, f"{100 * w:.0f}%", va="center", color=muted, fontsize=8.5)
            ax.text(max(100 * hi, 100 * v, 0) + 0.8, y + 0.19, f"{100 * v + 0.0:.0f}%".replace("-0%", "0%"), va="center", color=ink, fontsize=8.5)
        ax.set_yticks(ypos)
        ax.set_yticklabels([f"{SERIES_META[k][1]}  [rank {SERIES_META[k][0]}]" for k in order])
        ax.invert_yaxis()
        ax.tick_params(axis="y", length=0)
        ax.axvline(0, color=base, lw=1)
        ax.set_xlabel("share of day-to-day variance removed, out of sample, %")
        ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.36, -0.13), ncol=1, fontsize=8.5)
        ax.grid(axis="x", color=grid, lw=0.6)
        ax.set_axisbelow(True)
        fig.suptitle("Share of each proxy's daily swings a rain contract could offset, before price, fees and liquidity", x=0.01, ha="left", color=ink, fontsize=11)
        fig.tight_layout(rect=(0, 0, 1, 0.95))
        fig.savefig(FIGURES / "nyc_hedge_effectiveness.png", dpi=150)
        plt.close(fig)


# ----------------------------------------------------------------------------------------------- main
def parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--end", default="2026-10-31", help="last day of the panel (default: last complete month for every live series)")
    ap.add_argument("--refresh", action="store_true", help="download everything again")
    ap.add_argument("--offline", action="store_true", help="use only files already under data/raw/nyc")
    ap.add_argument("--only", default="effects,hedge,timing,kalshi,figures,robust", help="comma-separated parts to run")
    ap.add_argument("--baseline-weeks", type=int, default=4, help="weeks on each side in the same-weekday baseline")
    ap.add_argument("--hac-lags", type=int, default=28, help="Newey-West lag length in days")
    ap.add_argument("--n-boot", type=int, default=2000, help="month-block bootstrap draws for the HE intervals")
    ap.add_argument("--seed", type=int, default=473)
    ap.add_argument("--no-figures", action="store_true")
    ap.add_argument("--out-dir", default=str(PROCESSED))
    return ap.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    only = set(args.only.split(","))
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    F = Fetcher(args.refresh, args.offline)
    W, meta = load_weather(F, args.end)
    hourly = load_hourly(F, pd.Timestamp(START).year, pd.Timestamp(args.end).year)
    HD = hourly_daily(hourly)
    K = load_kalshi(F)
    OT, CARD, GM, OD = load_opentable(F), load_card(F), load_google(F), load_open_data(F, args.end)
    P = build_panel(W, HD, OT, CARD, GM, OD, K, args.end)
    T = weather_terms(P)
    S = build_series(P)

    print(f"# NYC daily weather and activity (panel {START} to {args.end}; station {meta.get('name')}, ids {meta.get('sids')})\n")
    if F.failed:
        print("Downloads that failed (the run continued without them):\n")
        print(md(pd.DataFrame(F.failed, columns=["file", "url", "error"])) + "\n")
    inv = inventory(F, P, S, OT, CARD, GM, K, hourly)
    inv.to_csv(out / "nyc_data_inventory.csv", index=False)
    print("## 1. Data inventory (rank 1 = closest to revenue; 0 = weather and contracts)\n")
    print(md(inv[["rank", "series", "dates_obtained", "days", "frequency", "smoothing", "licence", "raw_bytes", "used", "note"]]) + "\n")
    print("Checked and not used:\n\n" + md(pd.DataFrame(NOT_USED, columns=["source", "url", "why not"])) + "\n")
    if "_open_restaurants" in OD:
        print(f"Open Restaurants applications on the portal (exposure, not activity): {int(OD['_open_restaurants']['n'].sum()):,} rows (pitm-atqc).\n")
    samp = pd.DataFrame([dict(series=k, rank=s["rank"], kind=s["kind"], days_in_sample=int(s["mask"].sum()), first=str(P.index[s["mask"]][0].date()),
                              last=str(P.index[s["mask"]][-1].date()), label=s["label"], measures=s["what"]) for k, s in S.items()])
    print("Series as analysed (before holidays and baseline availability are applied):\n\n" + md(samp) + "\n")
    open_cols = ["tmax", "tmin", "prcp", "prcp_trace", "snow", "snwd", "tmax_norm", "rain_bh", "rain_eve", "hr_n", "holiday",
                 "subway", "subway_eve_dining", "ferry", "bike_bridges", "bb_peds"]
    P[open_cols].round(3).to_csv(out / "nyc_daily_weather_activity_panel.csv")
    wx = P[P["prcp"].notna()]
    print(f"Weather days in the panel: {len(wx):,}; rain days (0.01 in or more, no snow) {int(np.nansum(T['rain_day'])):,}; "
          f"snow days (0.1 in or more) {int(np.nansum(T['snow_day'])):,}; days with tmax 90F or more {int((wx['tmax'] >= 90).sum()):,}; "
          f"32F or less {int((wx['tmax'] <= 32).sum()):,}; trace-only days {int(wx['prcp_trace'].sum()):,}.\n")

    E = pd.DataFrame()
    if only & {"effects", "hedge", "figures"}:
        E = run_effects(S, T, P, args)
        E.to_csv(out / "nyc_effects.csv", index=False)
    if "effects" in only and len(E):
        print("## 2. Effect sizes: percent change in the proxy, [95% interval], n = days with that weather in the sample; * = |t| at least 1.96\n")
        print("Not sales. Rank 1-2 are the closest to restaurant or shop revenue; rank 5 is people out and about.\n")
        for smp, title in (("all", "all days"), ("apr_oct", "April to October"), ("nov_mar", "November to March"), ("weekday", "Monday to Friday"),
                           ("weekend", "Saturday and Sunday"), ("apr_oct_weekend", "April to October, Saturday and Sunday")):
            print(f"### 2a. Rain day and snow day versus a dry day, {title}\n\n" + md(effects_table(E, "occurrence", smp)) + "\n")
        chk = E[(E["role"] == "base_day_check") & (E["model"] == "occurrence") & (E["sample"] == "all")]
        if len(chk):
            chk = chk.assign(effect_pct=[eff_cell(r) for _, r in chk.iterrows()])[["series", "term", "effect_pct"]]
            print("Check on the OpenTable ratio: the same weather on the base-year day (the denominator) should enter with the opposite sign.\n\n" + md(chk) + "\n")
        for smp, title in (("all", "all days"), ("apr_oct", "April to October"), ("weekend", "Saturday and Sunday"), ("apr_oct_weekend", "April to October weekends")):
            print(f"### 2b. Rain amount in three bins, {title}\n\n" + md(effects_table(E, "amount3", smp)) + "\n")
        print("### 2c. Rain and snow amount bins, all days\n\n" + md(effects_table(E, "amount", "all", by_series_rows=False)) + "\n")
        tt = [t for t in T if t.startswith("tmax")]
        print("### 2d. Daily high temperature bins, April to October (reference 70-79F), rain and snow bins held fixed\n\n" + md(effects_table(E, "full_abs", "apr_oct", tt, by_series_rows=False)) + "\n")
        print("### 2d. Daily high temperature bins, November to March (reference 40-49F), rain and snow bins held fixed\n\n" + md(effects_table(E, "full_abs_winter", "nov_mar", tt, by_series_rows=False)) + "\n")
        print("Bins are compared inside a nine-week window, so each table is read against a reference that occurs in that season. The all-year fit "
              "(model full_abs, sample all, in nyc_effects.csv) chains bins across seasons and its far-apart bins should not be read as one percentage.\n")
        for smp in ("all", "apr_oct", "nov_mar"):
            tt = [t for t in T if t.startswith("anom ")]
            print(f"### 2e. Daily high relative to the 1991-2020 normal (reference within 5F), rain and snow bins held fixed, {smp}\n\n" + md(effects_table(E, "full_anom", smp, tt, by_series_rows=False)) + "\n")
        print("### 2f. Freezing days (high 32F or below), with rain-day and snow-day terms, November to March\n\n" + md(effects_table(E, "cold", "nov_mar")) + "\n")
        lt = ["rain_day", "rain_day_lag1", "rain_day_lag2", "rain_day_lag3", "rain_day lags 1-3", "rain_day net over 4 days", "rain_day_lead1", "snow_day", "snow_day net over 4 days"]
        for smp in ("all", "apr_oct"):
            print(f"### 2g. Does activity come back? Same-day effect, the next three days, and the day before (placebo), {smp}\n\n" + md(effects_table(E, "lags", smp, lt, by_series_rows=False)) + "\n")
        for smp in ("all", "apr_oct"):
            print(f"### 2h. Rain days split by whether any rain fell 11:00-22:00 local, {smp}\n\n" + md(effects_table(E, "timing", smp)) + "\n")

    TM = pd.DataFrame()
    if "timing" in only:
        TM = run_timing(P)
        TM.to_csv(out / "nyc_rain_timing.csv", index=False)
        print("## 3. Timing mismatch: calendar-day rain versus rain in business hours (hourly data)\n")
        pc = {c: "{:.0%}" for c in ("payout_day_share", "no_rain_11_22", "no_rain_17_22", "under_1mm_18_01", "share_of_volume_11_22", "bh_rain_days_without_payout", "hourly_vs_daily_wet_agree")}
        print("Of the days on which the contract pays: share with no measurable rain 11:00-22:00 local, none 17:00-22:00, and under 1 mm 18:00-01:00 (Iturbide's loss window). "
              "The reverse, bh_rain_days_without_payout, is the share of days with rain 11:00-22:00 on which the contract does not pay.\n")
        print(md(TM, dict(pc, mean_wet_hours_of_11="{:.1f}")) + "\n")

    KC = pd.DataFrame()
    if "kalshi" in only:
        KC = run_kalshi(K, P, W)
        KC.to_csv(out / "nyc_kalshi_contracts.csv", index=False)
        print("## 4. Kalshi NYC contracts as listed (public API)\n")
        for s, v in K["series"].items():
            print(f"- {s}: \"{v.get('title')}\", {v.get('frequency')}, settlement source {[x.get('name') for x in v.get('settlement_sources', [])]}, fee {v.get('fee_type')} x{v.get('fee_multiplier')}, terms {v.get('contract_terms_url')}")
        if len(K["open"]):
            print("\nOpen NYC markets at pull time:\n\n" + md(K["open"][["series", "ticker", "sub_title", "strike_type", "floor", "cap", "yes_bid", "yes_ask", "volume", "open_time", "close_time"]], default="{:.2f}"))
            for s in ("KXHIGHNY", "KXRAIN"):
                o = K["open"][K["open"]["series"] == s]
                if len(o):
                    print(f"\n{s} rule text: {o.iloc[0]['rules']} Early close: {o.iloc[0]['early_close']}")
        print("\n" + md(KC, default="{:.3f}") + "\n")

    if "hedge" in only:
        HDY, HMO, AL = run_hedge(S, T, P, args)
        HIM = run_monthly_implied(S, T, P, W, E, args)
        HDY.to_csv(out / "nyc_hedge_daily.csv", index=False)
        pd.concat([HMO.assign(level="monthly sums of daily deviations"), HIM.assign(level="model-implied weather month, 1991 on")], ignore_index=True).to_csv(out / "nyc_hedge_monthly.csv", index=False)
        AL.to_csv(out / "nyc_payout_alignment.csv", index=False)
        print("## 5. Hedge test, leave-one-year-out (leave-one-quarter-out where `folds` says quarters). PRICE, FEES AND LIQUIDITY ARE IGNORED: "
              "payouts are net of a locally fair premium with no loading.\n")
        print("weather_share_of_total = variance share that all weather terms together predict out of sample (a reference level, not a bound: "
              "a simpler contract can score above it). "
              "he_total = share of total day-to-day variance the contract removes; he_weather = share of the weather-driven part. 90% intervals from month blocks.\n")
        def iv(df, a):
            return [f"{100 * v:.1f}% [{100 * lo:.1f}, {100 * hi:.1f}]" for v, lo, hi in zip(df[a], df[a + "_lo"], df[a + "_hi"])]
        show = HDY.assign(he_total_90=iv(HDY, "he_total"), he_weather_90=iv(HDY, "he_weather"))
        cols = ["series", "rank", "contract", "status", "n_days", "folds", "sd_dev_pct", "weather_share_of_total", "he_total_90", "he_weather_90", "shortfall_cut", "rain_coef_pct"]
        pc = {"weather_share_of_total": "{:.1%}", "shortfall_cut": "{:.1%}", "sd_dev_pct": "{:.1f}", "rain_coef_pct": "{:+.1f}"}
        listed = show["status"] == "listed"
        print("### 5a. Daily level, all days, every contract\n\n" + md(show[show["sample"] == "all"][cols], pc) + "\n")
        for smp in ("apr_oct", "weekend"):
            print(f"### 5a. Daily level, {smp}, listed contracts (the rest are in nyc_hedge_daily.csv)\n\n" + md(show[(show["sample"] == smp) & listed][cols], pc) + "\n")
        print("### 5b. Summed to calendar months (months with at least 18 usable days; a local baseline absorbs part of a persistently wet month)\n\n"
              + md(HMO, {c: "{:.1%}" for c in ("he_total", "he_weather", "weather_share_of_total")} | {"sd_month_pct": "{:.2f}"}) + "\n")
        if len(HIM):
            pv = HIM.pivot(index=["series", "months", "n_months", "sd_weather_month_pct"], columns="contract", values="he_weather_implied").reset_index()
            order = {k: i for i, k in enumerate(SERIES_META)}
            pv = pv.sort_values(["series", "months"], key=lambda c: c.map(order) if c.name == "series" else c)
            first = ["strip of daily rain contracts (rain-day count)", "monthly rain ladder, above 1-8 in", "rain-day count + monthly ladder"]
            pv = pv[list(pv.columns[:4]) + first + [c for c in pv.columns[4:] if c not in first]]
            print("### 5c. Model-implied weather-driven month against 1991-2020 normals, every month since 1991 (weather only; uses the all-year fit of the rain, snow and "
                  "temperature-bin model, `full_abs` on all days, not the seasonal tables of section 2d; terms with too few days to estimate enter as zero)\n\n"
                  "sd_weather_month_pct = one standard deviation of the weather-driven change in a month's activity, in percent of the month. Cells = share of that "
                  "variance each contract tracks, leave-one-year-out.\n\n" + md(pv, {c: "{:.1%}" for c in pv.columns[4:]} | {"sd_weather_month_pct": "{:.2f}"}) + "\n")
        a0 = AL[AL["shortfall_definition"].str.contains("more than 0%")].drop(columns=["shortfall_definition"])
        print("### 5d. Do rain-contract payout days line up with below-baseline days? Shortfall = activity below its baseline at all "
              "(2% and 5% cut-offs are in nyc_payout_alignment.csv). Iturbide: 69% of payouts on evenings with no rain-defined loss.\n\n"
              + md(a0, {c: "{:.0%}" for c in ("share_days_with_shortfall", "payout_days_without_shortfall", "shortfall_days_without_payout", "payout_days_dry_evening")}
                   | {"mean_dev_payout_days_pct": "{:+.1f}", "mean_dev_other_days_pct": "{:+.1f}"}) + "\n")
        # rough cost line and the single dollar illustration
        R = K["rain"]
        if len(R) and len(AL):
            p = float((R["result"] == "yes").mean())
            O = K["open"]
            two = O[(O["series"] == "KXRAIN") & (O["yes_bid"] > 0) & (O["yes_ask"] < 1)] if len(O) else pd.DataFrame()
            half = float((two["yes_ask"] - two["yes_bid"]).median() / 2) if len(two) else 0.05
            fee = 0.07 * p * (1 - p)
            a = AL[(AL["series"] == "ot_diners") & (AL["sample"] == "all") & AL["shortfall_definition"].str.contains("more than 0%")]
            fp = float(a["payout_days_without_shortfall"].iloc[0]) if len(a) else np.nan
            print("### 5e. ROUGH COST LINE (labelled estimate, not part of the hedge test)\n")
            cost = pd.DataFrame([dict(spread_assumption=lab, payout_frequency=p, taker_fee=fee, half_spread=hs, cost_per_contract=p + fee + hs,
                                      cost_per_dollar_of_payout=(p + fee + hs) / p, cost_per_dollar_landing_on_a_below_baseline_day=(p + fee + hs) / (p * (1 - fp)))
                                 for lab, hs in ((f"quoted spread of the {len(two)} open NYC rain markets at pull time" if len(two) else "no open quote", half),
                                                 ("Iturbide's median spread at noon the day before, $0.10 (doc 10)", 0.05))])
            print(md(cost, default="{:.3f}") + "\n")
            print(f"Payout frequency = share of {len(R):,} settled NYC daily rain markets that paid. Fee = 0.07 p (1 - p) per contract (doc 05). The last column divides by the "
                  f"{1 - fp:.0%} of payout days on which OpenTable diners (all channels) were below baseline. The market opens the day before, so its price already contains the "
                  "forecast: a buyer pays close to $1 for a day that is forecast wet and can only be compensated for the day-ahead surprise.\n")
        e = E[(E["series"] == "ot_diners") & (E["sample"] == "all") & (E["role"] == "effect")].set_index(["model", "term"]) if len(E) else pd.DataFrame()
        if len(e) and ("occurrence", "rain_day") in e.index and ("amount3", "rain3 0.5+ in") in e.index:
            r, hv = e.loc[("occurrence", "rain_day")], e.loc[("amount3", "rain3 0.5+ in")]
            print("### 5f. ONE DOLLAR ILLUSTRATION (assumptions, not data)\n")
            print(f"Assume a restaurant with $4,100 of sales on an average day ($1.5 million a year, the example in weather_sales_sensitivity.md) whose sales move one-for-one with "
                  f"OpenTable seated diners (all channels, 2021-07 to 2023). A rain day at {r['pct']:+.1f}% would be about {4100 * r['pct'] / 100:+,.0f} dollars of sales; a day with 0.5 inch or "
                  f"more at {hv['pct']:+.1f}% about {4100 * hv['pct'] / 100:+,.0f} dollars. Covers are not sales, the city-wide average is mostly indoor seats, and a patio-heavy venue would differ.\n")
        if "figures" in only and not args.no_figures and len(E):
            make_figures(E, HDY, TM)
            print(f"Figures: {FIGURES / 'nyc_rain_effect_by_series.png'}, {FIGURES / 'nyc_hedge_effectiveness.png'}\n")
    if "robust" in only:
        RB = run_robustness(S, T, P, args)
        RB.to_csv(out / "nyc_robustness.csv", index=False)
        order = {k: i for i, k in enumerate(SERIES_META)}
        RB = RB.sort_values("series", key=lambda c: c.map(order), kind="stable")
        print("## 6. Robustness: rain-day and heavy-rain effects (percent, standard error) and the rain contract's daily HE under other settings\n")
        print(md(RB, {"rain_day_pct": "{:+.1f}", "rain_day_se": "{:.1f}", "heavy_rain_pct": "{:+.1f}", "heavy_rain_se": "{:.1f}",
                      "he_total_rain_contract": "{:.1%}", "weather_share_of_total": "{:.1%}"}) + "\n")
    CK = run_checks(P, S)
    CK.to_csv(out / "nyc_checks.csv", index=False)
    print("## 7. Checks behind two data assumptions (card series un-smoothing; OpenTable base day)\n")
    print(md(CK, default="{:.2f}") + "\n")
    print("Outputs: " + ", ".join(sorted(p.name for p in out.glob("nyc_*.csv"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
