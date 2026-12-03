"""scripts/run_short_window_cover.py: short-window rain base rates at the farms (doc 41 input)."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

_scripts = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(_scripts))
_spec = importlib.util.spec_from_file_location("run_short_window_cover", _scripts / "run_short_window_cover.py")
sw = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sw)


def _series(values):
    return pd.Series(values, index=pd.date_range("2021-06-01", periods=len(values), freq="D"), dtype=float)


def test_window_events_any_day_versus_total_and_missing_days():
    # 0.10 in = 2.54 mm. Two days of 1.5 mm: no single day qualifies, the 3-day total does.
    mm = _series([1.5, 1.5, 0.0, 2.54, np.nan, 0.0, 0.0])
    ev = sw.window_events(mm, 0.10, 3)
    assert ev["any_day"].iloc[0] == 0.0 and ev["window_total"].iloc[0] == 1.0
    assert ev["any_day"].iloc[1] == 1.0            # day 4 holds exactly 2.54 mm: "at least" counts it
    assert np.isnan(ev["any_day"].iloc[2])          # window touches the missing day
    assert np.isnan(ev["window_total"].iloc[-1])    # window runs past the end
    one = sw.window_events(mm, 0.10, 1)
    assert one["any_day"].tolist()[:4] == [0.0, 0.0, 0.0, 1.0]


def test_load_daily_shifts_file_date_to_previous_rain_day(tmp_path):
    csv = tmp_path / "m.csv"
    pd.DataFrame({"date": ["2020-11-02", "2020-11-03"], "point_id": ["DFW_farm", "DFW_farm"],
                  "mm_point": [5.0, 0.0], "mm_prf_cell": [5.0, 0.0], "status": ["ok", "ok"]}).to_csv(csv, index=False)
    d = sw.load_daily(csv)
    assert d.loc["2020-11-01", "DFW"] == 5.0
    assert d.loc["2020-11-02", "DFW"] == 0.0
    assert np.isnan(d.loc["2020-11-03", "DFW"])


def test_forecast_conditioning_is_consistent():
    p = 0.4
    share, p_cut = sw.forecast_conditioned(p, 0.42, 0.20)
    assert 0 < share < 1 and 0 < p_cut < 0.20
    # law of total probability: windows above the cut carry the rest of the rain
    from scipy.stats import beta as b
    k = 1 / 0.42 - 1
    a, c = p * k, (1 - p) * k
    above = p * b.sf(0.20, a + 1, c)
    assert abs(share * p_cut + above - p) < 1e-9
    # more skill: fewer cuttable windows are needed to get a drier cut window
    assert sw.forecast_conditioned(p, 0.6, 0.2)[1] < sw.forecast_conditioned(p, 0.25, 0.2)[1]


@pytest.fixture(scope="module")
def table():
    daily = sw.load_daily()
    return sw.rates(daily, sw.farm_ids_by_site())


def test_rates_on_committed_data_are_ordered(table):
    t = table.set_index(["site", "month", "threshold_in", "window_days", "rule"])["prob"]
    for site in table["site"].unique():
        for m in range(0, 13):
            for L in (3, 5):
                # a window total is never below its wettest day
                assert t[(site, m, 0.25, L, "window_total")] >= t[(site, m, 0.25, L, "any_day")] - 1e-12
            # a lower threshold is hit at least as often
            assert t[(site, m, 0.10, 3, "window_total")] >= t[(site, m, 0.25, 3, "window_total")]
        # all-month rates rise with the window length
        assert t[(site, 0, 0.10, 1, "day")] < t[(site, 0, 0.10, 3, "any_day")] < t[(site, 0, 0.10, 5, "any_day")]
    assert set(table["site"]) == {"ABQ", "DEN", "DFW", "OKC", "ORD", "SAT", "SGF", "TPA"}
    assert (table["fair_price_per_100"] - 100 * table["prob"]).abs().max() < 0.01


def test_committed_output_matches_a_fresh_run(table):
    saved = pd.read_csv(sw.OUT_RATES)
    pd.testing.assert_frame_equal(saved.reset_index(drop=True), table.reset_index(drop=True),
                                  check_dtype=False, atol=1e-4)
