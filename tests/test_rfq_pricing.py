"""scripts/run_rfq_pricing.py (follow-up to doc 40: what Kalshi's makers charge for point rain cover)."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

_scripts = Path(__file__).resolve().parents[1] / "scripts"
_spec = importlib.util.spec_from_file_location("run_rfq_pricing", _scripts / "run_rfq_pricing.py")
rp = importlib.util.module_from_spec(_spec)
sys.modules["run_rfq_pricing"] = rp
_spec.loader.exec_module(rp)


def test_ticker_gives_point_window_start_and_length():
    t = rp.parse_ticker("KXRFQRAIN-32234N110985W-26DEC0214Z-1H-B1_5")
    assert abs(t["lat"] - 32.234) < 1e-9 and abs(t["lon"] + 110.985) < 1e-9
    assert t["window_start"] == pd.Timestamp("2026-12-02T14:00Z") and t["window_hours"] == 1
    assert rp.parse_ticker("KXRAINNYCM-26DEC-4") is None


def test_settlement_day_is_the_shifted_window_midpoint():
    # 06Z-06Z window (midnight to midnight Central) belongs to the Central day it covers
    assert rp.settlement_day(pd.Timestamp("2026-11-23T06:00Z"), 24) == "2026-11-23"
    # a one-hour window at 03Z (evening of the previous US day)
    assert rp.settlement_day(pd.Timestamp("2026-11-23T03:00Z"), 1) == "2026-11-22"


def test_fair_prices_give_zero_load_on_both_sides():
    # 10 contracts at 0.30 on a market that pays, 10 at 0.30 on three that do not: 40 contracts,
    # YES paid 12, received 10; NO paid 28, received 30
    p = [0.3, 0.3, 0.3, 0.3]
    c = [10, 10, 10, 10]
    y = [1, 0, 0, 0]
    yes = rp.side_flows(p, c, y, "yes")
    no = rp.side_flows(p, c, y, "no")
    assert yes == pytest.approx((12.0, 10.0)) and no == pytest.approx((28.0, 30.0))
    assert rp.load(*yes) == pytest.approx(0.2)
    assert rp.load(*no) == pytest.approx(28 / 30 - 1)
    # zero-sum before fees: YES's excess equals NO's shortfall
    assert (yes[0] - yes[1]) == pytest.approx(-(no[0] - no[1]))
    assert np.isnan(rp.load(5.0, 0.0))


def test_taker_flows_pick_each_trades_side():
    prem, pay = rp.side_flows_taker([0.7, 0.2], [100, 50], [0, 0], [0, 1])
    # trade 1: taker bought NO at 0.30 and was paid 1; trade 2: taker bought YES at 0.20, paid 0
    assert prem == pytest.approx(100 * 0.3 + 50 * 0.2)
    assert pay == pytest.approx(100.0)


def test_wilson_interval_brackets_the_rate_and_shrinks_with_n():
    lo, hi = rp.wilson(30, 100)
    assert lo < 0.3 < hi
    lo2, hi2 = rp.wilson(300, 1000)
    assert hi2 - lo2 < hi - lo
    assert all(np.isnan(rp.wilson(0, 0)))


def test_cluster_bootstrap_resamples_whole_days():
    # every market on a day has the same outcome: the day-level interval must be wide, while
    # treating 200 markets as independent would make it narrow
    df = pd.DataFrame({"day": np.repeat(np.arange(4), 50), "y": np.repeat([1, 0, 1, 0], 50)})
    lo, hi = rp.cluster_bootstrap(df, "day", lambda d: d["y"].mean(), n_boot=500)
    assert lo <= 0.25 and hi >= 0.75
    wl, wh = rp.wilson(100, 200)
    assert (hi - lo) > 2 * (wh - wl)
    # deterministic with the fixed seed
    assert rp.cluster_bootstrap(df, "day", lambda d: d["y"].mean(), n_boot=500) == (lo, hi)


def test_brier_and_any_rain_rate():
    assert rp.brier([0.0, 1.0], [0, 1]) == 0.0
    assert rp.brier([0.5, 0.5], [0, 1]) == pytest.approx(0.25)
    d = pd.DataFrame({"mm_point": [0.0, 0.10, 0.127, 3.0]})
    assert rp.any_rain_rate(d) == pytest.approx(0.5)
    assert rp.any_rain_rate(d, 2.54) == pytest.approx(0.25)


def test_strike_class_labels():
    assert rp.strike_class("KXRFQRAIN", "greater", 0.0) == "above 0 (any rain)"
    assert rp.strike_class("KXRFQRAIN", "greater", 0.5).startswith("above a positive in")
    assert rp.strike_class("KXRFQRAINHOURS", "less", 3).startswith("below")
    assert rp.strike_class("KXRFQRAIN", "between", 0.01) == "between"


def _mk(ticker, series, price, outcome, contracts):
    return {"ticker": ticker, "series": series, "strike_class": "above 0 (any rain)", "vwap_yes": price,
            "outcome_yes": outcome, "contracts": contracts}


def test_contract_load_signs():
    d = pd.DataFrame([_mk("a", "KXRFQRAIN", 0.6, 1, 10), _mk("b", "KXRFQRAIN", 0.6, 0, 10)])
    yes, no = rp.contract_load(d)
    assert yes == pytest.approx(12 / 10 - 1)   # paid 0.6 x 20, received 10
    assert no == pytest.approx(8 / 10 - 1)     # paid 0.4 x 20, received 10


def test_pair_key_matches_sister_series():
    assert rp.pair_key("KXRFQRAIN-48811N114189W-26NOV2306Z-24H-G0") == \
        rp.pair_key("KXRFQRAINHOURS-48811N114189W-26NOV2306Z-24H-G0")


def test_paired_rows_scores_cheap_side_of_a_wide_pair():
    mk = pd.DataFrame([
        _mk("KXRFQRAIN-1N1W-26NOV2306Z-24H-G0", "KXRFQRAIN", 0.80, 0, 100),        # dear yes: buy NO at 0.20
        _mk("KXRFQRAINHOURS-1N1W-26NOV2306Z-24H-G0", "KXRFQRAINHOURS", 0.20, 0, 100),  # cheap yes: buy YES at 0.20
        _mk("KXRFQRAIN-2N2W-26NOV2306Z-24H-G0", "KXRFQRAIN", 0.50, 1, 10),
        _mk("KXRFQRAINHOURS-2N2W-26NOV2306Z-24H-G0", "KXRFQRAINHOURS", 0.45, 1, 10),
    ])
    rows = {r["side"]: r for r in rp.paired_rows(mk)}
    assert rows["pairs: total above 0 vs hours above 0"]["markets"] == 2
    assert rows["pairs: total above 0 vs hours above 0"]["outcome_agreement"] == 1.0
    wide = rows["pairs priced more than 0.30 apart"]
    assert wide["markets"] == 1
    assert wide["cheap_side_cost"] == pytest.approx(40.0)    # (0.20 + 0.20) x 100
    assert wide["cheap_side_payout"] == pytest.approx(100.0)  # the NO leg pays
    assert wide["cheap_side_return"] == pytest.approx(1.5)


def test_kish_clusters_counts_equal_days_and_shrinks_with_concentration():
    assert rp.kish_clusters(pd.Series([1.0, 1.0, 1.0, 1.0])) == pytest.approx(4.0)
    assert rp.kish_clusters(pd.Series([97.0, 1.0, 1.0, 1.0])) < 1.1


def test_wide_pair_keys_flags_only_pairs_far_apart():
    mk = pd.DataFrame([
        _mk("KXRFQRAIN-1N1W-26NOV2306Z-24H-G0", "KXRFQRAIN", 0.80, 0, 100),
        _mk("KXRFQRAINHOURS-1N1W-26NOV2306Z-24H-G0", "KXRFQRAINHOURS", 0.20, 0, 100),
        _mk("KXRFQRAIN-2N2W-26NOV2306Z-24H-G0", "KXRFQRAIN", 0.50, 1, 10),
        _mk("KXRFQRAINHOURS-2N2W-26NOV2306Z-24H-G0", "KXRFQRAINHOURS", 0.45, 1, 10),
    ])
    assert rp.wide_pair_keys(mk) == {"1N1W-26NOV2306Z-24H-G0"}
