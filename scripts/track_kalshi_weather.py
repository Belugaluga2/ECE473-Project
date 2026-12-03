"""Dated snapshot of the Kalshi weather contracts the follow-up research watches (docs 36, 40).

Run from the repo root (needs internet; no API key):

    python scripts/track_kalshi_weather.py [--skip-rfq] [--no-books]

Three things are recorded each time it runs, so the team can rerun it weekly through spring 2027:

  1. New York's weather contracts: the daily rain and daily high-temperature markets, the weekend
     and monthly rain markets, and the season-long counts of days with rain in business hours
     (KXPRECIPDAYSWEEKDAYS, KXPRECIPNIGHTSWEEKENDS) and of snow days. For every open market: quote,
     sizes, volume, open interest, and the payout that could be bought within 5 cents of the best
     offer on each side.
  2. The season-long count classes in every city: how many markets have a bid, an offer or a trade.
  3. The request-for-quote rain classes listed on 2026-11-20 (KXRFQRAIN "Rain total",
     KXRFQRAINHOURS "Rain hours"). These settle on NOAA MRMS at any point in the contiguous United
     States over a window of whole hours chosen by the requester (rulebooks USPRECIPTOTAL2 and
     USPRECIPHOURS2). Recorded: markets created, markets traded, contracts traded, window lengths,
     strikes, and how many points lie near Central Park and near the project's farms.

Outputs (data/processed; rows are appended, one snapshot per run, nothing is overwritten):
    kalshi_weather_tracker.csv           one row per New York or count-class market per snapshot
    kalshi_rfq_rain_summary.csv          one row per request-for-quote series per snapshot
    kalshi_rfq_rain_windows.csv          markets and contracts by window length, per snapshot
    kalshi_rfq_rain_traded_<date>.csv    every request-for-quote market with a trade (latest pull)
    kalshi_cover_availability.csv        what Kalshi's Cover API accepts: longest window, variables by domain
                                         (doc 41; a longer window is the condition for drought cover)
Raw JSON goes to data/raw/kalshi/tracker_<UTC>.json (gitignored). Prints markdown tables.
The request-for-quote lists are large (about 250,000 markets on 2026-11-29); that part takes a few
minutes. Use --skip-rfq for a quick New York-only snapshot.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd
import yaml

from agri_hedge import kalshi as K
from agri_hedge.config import PROCESSED, RAW, ROOT

RAW_K = RAW / "kalshi"
NYC_SERIES = ("KXRAINNYC", "KXHIGHNY", "KXRAINDNYC", "KXRAINNYCM")      # every open market is New York
CITY_SERIES = ("KXRAINWKND", "KXPRECIPDAYSWEEKDAYS", "KXPRECIPNIGHTSWEEKENDS", "KXSNOWDAYS")  # one market per city
RFQ_SERIES = ("KXRFQRAIN", "KXRFQRAINHOURS")
OPEN = ("active", "open")
CENTRAL_PARK = (40.779, -73.969)
NEAR_MILES = 25.0
WITHIN = 0.05                                 # dollars from the best offer
WINDOW_BINS = ((0, 6), (6, 12), (12, 24), (24, 48), (48, 168), (168, 744), (744, 10**6))
WINDOW_LABELS = ("under 6 h", "6 to 11 h", "12 to 23 h", "24 to 47 h", "2 to 6 days", "1 to 4 weeks", "a month or more")
RFQ_TICKER = re.compile(r"-(\d{2})(\d{3})N(\d{2,3})(\d{3})W-(\d{2})([A-Z]{3})(\d{2})(\d{2})Z-(\d+)H-")


def log(*a):
    print(*a, flush=True)


def num(x) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def miles(lat1, lon1, lat2, lon2) -> float:
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 3958.8 * 2 * math.asin(math.sqrt(a))


def buyable(levels, within: float = WITHIN) -> tuple[float, float]:
    """Contracts (= dollars of payout) offered within `within` of the best offer, and their cost.

    `levels` are the resting bids on the opposite side as (price, size); buying means paying 1 - price."""
    asks = sorted((round(1 - p, 4), q) for p, q in levels)
    if not asks:
        return 0.0, 0.0
    take = [(p, q) for p, q in asks if p <= asks[0][0] + within + 1e-9]
    return sum(q for _, q in take), sum(p * q for p, q in take)


def market_row(m: dict, stamp: str, group: str, book: dict | None) -> dict:
    r = {"snapshot_utc": stamp, "group": group, "series_ticker": m.get("series_ticker") or m["ticker"].split("-")[0],
         "ticker": m["ticker"], "label": m.get("yes_sub_title") or m.get("title"), "status": m.get("status"),
         "open_time": m.get("open_time"), "close_time": m.get("close_time"),
         "yes_bid": num(m.get("yes_bid_dollars")), "yes_ask": num(m.get("yes_ask_dollars")),
         "last_price": num(m.get("last_price_dollars")), "volume": num(m.get("volume_fp")),
         "open_interest": num(m.get("open_interest_fp"))}
    if book is not None:
        b = K.parse_orderbook(book)
        yq, yc = buyable(b["no_bids"])          # buy YES against resting NO bids
        nq, nc = buyable(b["yes_bids"])         # buy NO against resting YES bids
        r.update({"yes_bid_size": b["yes_bids"][0][1] if b["yes_bids"] else 0.0,
                  "no_bid_size": b["no_bids"][0][1] if b["no_bids"] else 0.0,
                  "yes_payout_within_5c": yq, "yes_cost_within_5c": yc,
                  "no_payout_within_5c": nq, "no_cost_within_5c": nc,
                  "n_yes_bid_levels": len(b["yes_bids"]), "n_no_bid_levels": len(b["no_bids"])})
    return r


def is_new_york(m: dict) -> bool:
    text = " ".join(str(m.get(k, "")) for k in ("ticker", "title", "yes_sub_title", "no_sub_title")).upper()
    return "-NYC" in text or "NEW YORK" in text or "NYC" in text.split()


def pull_listed(client, stamp: str, books: bool) -> tuple[pd.DataFrame, dict]:
    rows, raw = [], {}
    for s in NYC_SERIES + CITY_SERIES:
        try:
            ms = [m for m in client.list_markets(series_ticker=s) if m.get("status") in OPEN]
        except K.KalshiAPIError as e:
            log(f"{s}: {e}")
            continue
        raw[s] = ms
        for m in ms:
            ny = s in NYC_SERIES or is_new_york(m)
            book = client.get_orderbook(m["ticker"]) if books and ny else None
            rows.append(market_row(m, stamp, "new_york" if ny else "other_city", book))
        log(f"{s}: {len(ms)} open markets")
    return pd.DataFrame(rows), raw


def parse_rfq(ms: list[dict]) -> pd.DataFrame:
    recs = []
    for m in ms:
        g = RFQ_TICKER.search(m["ticker"])
        if not g:
            continue
        recs.append({"ticker": m["ticker"], "status": m.get("status"),
                     "lat": int(g.group(1)) + int(g.group(2)) / 1000.0,
                     "lon": -(int(g.group(3)) + int(g.group(4)) / 1000.0),
                     "window_hours": int(g.group(9)), "strike": num(m.get("floor_strike")),
                     "strike_type": m.get("strike_type"), "open_time": m.get("open_time"),
                     "close_time": m.get("close_time"), "last_price": num(m.get("last_price_dollars")),
                     "volume": num(m.get("volume_fp")), "open_interest": num(m.get("open_interest_fp")),
                     "result": m.get("result"), "title": m.get("title")})
    return pd.DataFrame(recs)


def farm_points() -> list[tuple[str, float, float]]:
    farms = yaml.safe_load((ROOT / "data" / "scenarios" / "farms.yaml").read_text(encoding="utf-8"))
    farms = farms["farms"] if isinstance(farms, dict) else farms
    return [(f["farm_id"], float(f["lat"]), float(f["lon"])) for f in farms]


def near(df: pd.DataFrame, lat: float, lon: float, radius: float = NEAR_MILES) -> pd.Series:
    box = ((df["lat"].sub(lat).abs() < 1.0) & (df["lon"].sub(lon).abs() < 1.0)).to_numpy()
    out = np.zeros(len(df), dtype=bool)
    if box.any():
        out[box] = [miles(lat, lon, a, b) <= radius for a, b in zip(df["lat"].to_numpy()[box], df["lon"].to_numpy()[box])]
    return pd.Series(out, index=df.index)


def rfq_tables(df: pd.DataFrame, series: str, stamp: str) -> tuple[dict, pd.DataFrame]:
    traded = df[df["volume"] > 0]
    pts = df.drop_duplicates(["lat", "lon"])
    ny = near(df, *CENTRAL_PARK)
    farm = pd.Series(False, index=df.index)
    for _, la, lo in farm_points():
        farm |= near(df, la, lo)
    opened = pd.to_datetime(df["open_time"], errors="coerce", utc=True)
    summary = {
        "snapshot_utc": stamp, "series_ticker": series, "markets": len(df), "markets_open": int(df["status"].isin(OPEN).sum()),
        "markets_traded": len(traded), "contracts_traded": traded["volume"].sum(), "open_interest": df["open_interest"].sum(),
        "points": len(pts), "first_open_utc": str(opened.min())[:19], "last_open_utc": str(opened.max())[:19],
        "window_hours_median": float(df["window_hours"].median()), "window_hours_max": int(df["window_hours"].max()),
        "window_hours_median_traded": float(traded["window_hours"].median()) if len(traded) else np.nan,
        "window_hours_max_traded": int(traded["window_hours"].max()) if len(traded) else 0,
        "share_markets_24h_or_less": float((df["window_hours"] <= 24).mean()),
        "share_contracts_24h_or_less": float(traded.loc[traded["window_hours"] <= 24, "volume"].sum() / traded["volume"].sum())
        if len(traded) else np.nan,
        "share_markets_strike_zero": float((df["strike"] == 0).mean()),
        "share_contracts_strike_zero": float(traded.loc[traded["strike"] == 0, "volume"].sum() / traded["volume"].sum())
        if len(traded) else np.nan,
        "largest_market_contracts": float(traded["volume"].max()) if len(traded) else 0.0,
        "median_traded_market_contracts": float(traded["volume"].median()) if len(traded) else np.nan,
        f"markets_within_{NEAR_MILES:.0f}mi_central_park": int(ny.sum()),
        f"contracts_within_{NEAR_MILES:.0f}mi_central_park": float(df.loc[ny, "volume"].sum()),
        f"markets_within_{NEAR_MILES:.0f}mi_project_farm": int(farm.sum()),
        f"contracts_within_{NEAR_MILES:.0f}mi_project_farm": float(df.loc[farm, "volume"].sum()),
    }
    w = pd.cut(df["window_hours"], [b[0] for b in WINDOW_BINS] + [WINDOW_BINS[-1][1]], right=False, labels=WINDOW_LABELS)
    win = df.assign(window=w).groupby("window", observed=False).agg(
        markets=("ticker", "size"), markets_traded=("volume", lambda v: int((v > 0).sum())), contracts=("volume", "sum")).reset_index()
    win.insert(0, "series_ticker", series)
    win.insert(0, "snapshot_utc", stamp)
    return summary, win


def append(path, df: pd.DataFrame) -> None:
    old = pd.read_csv(path) if path.exists() else pd.DataFrame()
    pd.concat([old, df], ignore_index=True).to_csv(path, index=False)


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in df.itertuples(index=False):
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else
                                       (f"{v:,.2f}" if isinstance(v, float) else str(v)) for v in r) + " |")
    return "\n".join(lines)


def availability_row(av: dict, stamp: str) -> dict:
    """One row from GET /weather_point_markets/availability: the window limits and which variables each
    domain offers. A max_window_hours above 24 would make month-long drought cover requestable (doc 41)."""
    by_domain = {}
    for v in av.get("variables", []):
        for d in v.get("domains", []):
            by_domain.setdefault(d, []).append(v.get("variable"))
    domains = [d.get("name") for d in av.get("domains", [])]
    return {"snapshot_utc": stamp, "enabled": av.get("enabled"),
            "max_window_hours": av.get("max_window_hours"), "max_window_days": av.get("max_window_days"),
            "variables": ";".join(sorted({v.get("variable") for v in av.get("variables", [])})),
            "domains_with_variables": ";".join(f"{d}:{'+'.join(sorted(by_domain[d]))}" for d in domains if d in by_domain),
            "domains_without_variables": ";".join(d for d in domains if d not in by_domain)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--skip-rfq", action="store_true", help="skip the request-for-quote series (large)")
    ap.add_argument("--no-books", action="store_true", help="skip order books (quotes only)")
    a = ap.parse_args(argv)

    client = K.KalshiClient()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    RAW_K.mkdir(parents=True, exist_ok=True)

    listed, raw = pull_listed(client, stamp, not a.no_books)
    append(PROCESSED / "kalshi_weather_tracker.csv", listed)
    ny = listed[listed["group"] == "new_york"]
    show = ["series_ticker", "ticker", "label", "yes_bid", "yes_ask", "volume", "open_interest",
            "yes_payout_within_5c", "no_payout_within_5c"]
    log(f"\n**New York markets open at {stamp}**\n")
    log(md(ny[[c for c in show if c in ny.columns]]))
    counts = listed[listed["series_ticker"].isin(CITY_SERIES[1:])]
    if len(counts):
        g = counts.groupby("series_ticker").agg(
            markets=("ticker", "size"), with_a_bid=("yes_bid", lambda v: int((v > 0).sum())),
            with_an_offer_below_99c=("yes_ask", lambda v: int((v < 0.99).sum())),
            with_a_trade=("volume", lambda v: int((v > 0).sum())), contracts_traded=("volume", "sum"),
            open_interest=("open_interest", "sum")).reset_index()
        log("\n**Season-long count classes, all cities**\n")
        log(md(g))

    try:
        av = availability_row(client.get("/weather_point_markets/availability"), stamp)
        append(PROCESSED / "kalshi_cover_availability.csv", pd.DataFrame([av]))
        log(f"\n**Cover availability at {stamp}**: longest window {av['max_window_hours']} h "
            f"(max_window_days {av['max_window_days']}); {av['domains_with_variables']}")
    except K.KalshiAPIError as e:
        log(f"Cover availability not read: {e}")

    if not a.skip_rfq:
        for s in RFQ_SERIES:
            ms = client.list_markets(series_ticker=s)
            df = parse_rfq(ms)
            log(f"{s}: {len(ms)} markets listed, {len(df)} parsed")
            summary, win = rfq_tables(df, s, stamp)
            append(PROCESSED / "kalshi_rfq_rain_summary.csv", pd.DataFrame([summary]))
            append(PROCESSED / "kalshi_rfq_rain_windows.csv", win)
            df[df["volume"] > 0].sort_values("volume", ascending=False).to_csv(
                PROCESSED / f"kalshi_rfq_rain_traded_{s.lower()}_{stamp[:8]}.csv", index=False)
            df.to_parquet(RAW_K / f"rfq_{s.lower()}_{stamp}.parquet", index=False)
            log(f"\n**{s} at {stamp}**\n")
            log(md(pd.DataFrame([{"item": k, "value": v} for k, v in summary.items()])))
            log("")
            log(md(win.drop(columns=["snapshot_utc", "series_ticker"])))

    with open(RAW_K / f"tracker_{stamp}.json", "w", encoding="utf-8") as f:
        json.dump({"snapshot_utc": stamp, "listed": raw}, f)
    log(f"\ndone; {client.n_requests} HTTP requests")
    return 0


if __name__ == "__main__":
    sys.exit(main())
