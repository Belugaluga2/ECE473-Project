"""scripts/track_kalshi_weather.py (docs 36 and 40: dated snapshots of Kalshi's weather contracts)."""
import importlib.util
import sys
from pathlib import Path

import pandas as pd

_scripts = Path(__file__).resolve().parents[1] / "scripts"
_spec = importlib.util.spec_from_file_location("track_kalshi_weather", _scripts / "track_kalshi_weather.py")
tk = importlib.util.module_from_spec(_spec)
sys.modules["track_kalshi_weather"] = tk
_spec.loader.exec_module(tk)


def _m(ticker, volume, strike=0, status="finalized"):
    return {"ticker": ticker, "status": status, "floor_strike": strike, "strike_type": "greater",
            "open_time": "2026-11-22T22:01:02Z", "close_time": "2026-11-24T06:00:00Z", "last_price_dollars": "0.6800",
            "volume_fp": f"{volume:.2f}", "open_interest_fp": f"{volume:.2f}", "result": "no", "title": "t"}


def test_rfq_ticker_gives_point_and_window():
    df = tk.parse_rfq([_m("KXRFQRAIN-48811N114189W-26NOV2306Z-24H-G0", 3911),
                       _m("KXRFQRAINHOURS-42322N83487W-26NOV2216Z-8H-G6", 5020, strike=6),
                       _m("KXRAINNYCM-26DEC-4", 1)])                     # not a request-for-quote ticker: skipped
    assert len(df) == 2
    assert abs(df.loc[0, "lat"] - 48.811) < 1e-9 and abs(df.loc[0, "lon"] + 114.189) < 1e-9
    assert list(df["window_hours"]) == [24, 8] and list(df["strike"]) == [0.0, 6.0]


def test_buyable_counts_only_offers_within_five_cents_of_the_best():
    # resting YES bids at 0.60, 0.57 and 0.40 are NO offers at 0.40, 0.43 and 0.60
    q, cost = tk.buyable([(0.60, 100.0), (0.57, 50.0), (0.40, 1000.0)])
    assert q == 150.0 and abs(cost - (100 * 0.40 + 50 * 0.43)) < 1e-9
    assert tk.buyable([]) == (0.0, 0.0)


def test_distance_and_near():
    assert abs(tk.miles(40.779, -73.969, 40.758, -73.9855) - 1.7) < 0.2          # Central Park to Times Square
    df = pd.DataFrame({"lat": [40.75, 34.05], "lon": [-73.99, -118.24]})
    assert list(tk.near(df, *tk.CENTRAL_PARK)) == [True, False]


def test_rfq_summary_counts_traded_markets_and_window_bins():
    df = tk.parse_rfq([_m("KXRFQRAIN-40779N73969W-26NOV2813Z-12H-G0", 100),
                       _m("KXRFQRAIN-40779N73969W-26NOV2813Z-24H-G50", 0, strike=0.5),
                       _m("KXRFQRAIN-34055N117749W-26NOV2302Z-4H-G0", 300, status="active")])
    summary, win = tk.rfq_tables(df, "KXRFQRAIN", "20261129T000000Z")
    assert summary["markets"] == 3 and summary["markets_traded"] == 2 and summary["contracts_traded"] == 400.0
    assert summary["points"] == 2 and summary["window_hours_max"] == 24
    assert abs(summary["share_contracts_strike_zero"] - 1.0) < 1e-12
    assert summary["markets_within_25mi_central_park"] == 2
    w = win.set_index("window")["markets"]
    assert w["under 6 h"] == 1 and w["12 to 23 h"] == 1 and w["24 to 47 h"] == 1 and w["a month or more"] == 0


def test_committed_snapshot_matches_doc_40():
    s = pd.read_csv(tk.PROCESSED / "kalshi_rfq_rain_summary.csv").set_index("series_ticker")
    r = s.loc["KXRFQRAIN"] if s.index.is_unique else s.loc["KXRFQRAIN"].iloc[0]
    assert int(r["markets"]) == 148746 and int(r["markets_traded"]) == 2755 and int(r["window_hours_max"]) == 25


def test_availability_row_records_window_cap_and_domains():
    av = {"enabled": True, "max_window_hours": 24, "max_window_days": 2,
          "domains": [{"name": "conus"}, {"name": "carib"}],
          "variables": [{"variable": "precip_total", "domains": ["conus"]},
                        {"variable": "precip_hours", "domains": ["conus"]}]}
    r = tk.availability_row(av, "20261202T000000Z")
    assert r["max_window_hours"] == 24 and r["max_window_days"] == 2
    assert r["domains_with_variables"] == "conus:precip_hours+precip_total"
    assert r["domains_without_variables"] == "carib"
    assert r["variables"] == "precip_hours;precip_total"
