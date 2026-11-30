"""scripts/run_mrms_basis.py and scripts/pull_mrms_points.py (doc 40: settling at the farm on NOAA MRMS)."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

_scripts = Path(__file__).resolve().parents[1] / "scripts"


def _load(name):
    spec = importlib.util.spec_from_file_location(name, _scripts / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


mb = _load("run_mrms_basis")
pm = _load("pull_mrms_points")


def test_payout_is_prf_factor_at_90_percent_coverage():
    # index 0.45 of normal: (0.9 - 0.45) / 0.9 = 0.5; at or above 0.9 nothing is paid
    assert np.allclose(mb.payout([0.45, 0.9, 1.4, 0.0]), [0.5, 0.0, 0.0, 1.0])


def test_he_is_one_for_a_perfect_hedge_and_zero_for_none():
    t = np.array([0.0, 0.2, 0.5, 0.0, 0.1])
    assert abs(mb.he(t, t) - 1.0) < 1e-12
    assert abs(mb.he(t, np.zeros_like(t))) < 1e-12
    # a constant offset leaves HE unchanged; a wrong scale lowers it
    assert abs(mb.he(t, t + 0.3) - 1.0) < 1e-12
    assert mb.he(t, 2 * t) < 1.0


def test_fit_ratio_recovers_the_scale():
    h = np.array([0.0, 0.1, 0.4, 0.0, 0.2])
    assert abs(mb.fit_ratio(0.5 * h, h) - 0.5) < 1e-12


def test_leave_one_year_out_never_uses_the_test_year():
    # year 3's hedge is pure noise; a ratio fitted on years 1-2 (hedge = target) is 1, so year 3 is hedged badly
    df = pd.DataFrame({"year": [1, 1, 2, 2, 3, 3], "target": [0.5, 0.9, 0.3, 1.2, 0.4, 1.1],
                       "src": [0.5, 0.9, 0.3, 1.2, 1.1, 0.4]})
    assert mb.he_loyo(df, "src") < mb.he(mb.payout(df["target"]), mb.payout(df["target"]))


def test_two_month_sums_inches_and_normals_and_skips_dec_jan():
    rows = []
    for y in (2021, 2022):
        for m in range(1, 13):
            rows.append({"site": "X", "year": y, "month": m, "target_in": 1.0, "target_normal_in": 2.0,
                         "airport_in": 3.0, "airport_normal_in": 3.0, "mrms_farm_in": 1.0, "mrms_cell_in": 4.0,
                         "mrms_airport_in": 3.0})
    b = mb.two_month(pd.DataFrame(rows))
    assert len(b) == 22 and set(b["month"]) == set(range(1, 12))          # eleven intervals a year
    assert np.allclose(b["target"], 0.5) and np.allclose(b["airport"], 1.0) and np.allclose(b["mrms_cell"], 2.0)


def test_committed_scores_show_the_documented_ordering():
    s = pd.read_csv(mb.PROCESSED / "mrms_basis_scores.csv")
    x = s[(s["site"] == "all sites") & (s["horizon"] == "one month") & (s["season"] == "all months")].set_index("source")
    assert x.loc["airport", "he_unit"] < x.loc["mrms_farm", "he_unit"] < x.loc["mrms_cell", "he_unit"]
    assert abs(x.loc["airport", "he_unit"] - 0.47) < 0.01 and abs(x.loc["mrms_farm", "he_unit"] - 0.71) < 0.01
    assert int(x.loc["airport", "n"]) == 568


def test_mrms_cell_index_picks_the_cell_containing_the_point():
    # the grid's first cell centre is 54.995N, 230.005E (= 129.995W) and cells are 0.01 degree
    assert pm.cell_index(54.995, -129.995, 54.995, 230.005, 0.01) == (0, 0)
    assert pm.cell_index(40.779, -73.969, 54.995, 230.005, 0.01) == (1422, 5603)       # Central Park


def test_mrms_url_and_points():
    from datetime import date
    assert pm.url_for(date(2021, 11, 15), 6).endswith(
        "MultiSensor_QPE_24H_Pass2_00.00/20211115/MRMS_MultiSensor_QPE_24H_Pass2_00.00_20211115-060000.grib2.gz")
    pts = pm.points()
    assert pts["point_id"].is_unique and "NYC_central_park" in set(pts["point_id"])
    assert {"DFW_farm", "DFW_station", "DFW_hay"} <= set(pts["point_id"])


def test_per_site_ratio_is_fitted_within_each_site_and_never_on_the_test_year():
    # site A's hedge is twice the target's payout, site B's is exact: a per-site ratio fixes A, one pooled ratio cannot
    rng = np.random.default_rng(0)
    rows = []
    for site, scale in (("A", 2.0), ("B", 1.0)):
        for year in range(2019, 2025):
            for idx in rng.uniform(0.2, 1.2, 12):
                shortfall = max(0.9 - idx, 0.0) * scale
                rows.append({"site": site, "year": year, "target": idx, "src": 0.9 - shortfall})
    df = pd.DataFrame(rows)
    assert mb.he_site_loyo(df, "src") > 0.99
    assert mb.he_site_loyo(df, "src") > mb.he_loyo(df, "src") > mb.he(mb.payout(df["target"]), mb.payout(df["src"]))


def test_committed_scores_carry_the_fitted_ratio_treatment_and_leave_out_table():
    s = pd.read_csv(mb.PROCESSED / "mrms_basis_scores.csv")
    x = s[(s["site"] == "all sites") & (s["horizon"] == "one month")].set_index(["season", "source"])
    assert abs(x.loc[("all months", "airport"), "he_site_loyo"] - 0.58) < 0.01
    assert abs(x.loc[("all months", "mrms_farm"), "he_site_loyo"] - 0.73) < 0.01
    # the summer gain for a single farm point nearly vanishes once ratios are fitted (doc 40)
    assert x.loc[("Jun-Sep", "mrms_farm"), "he_site_loyo"] - x.loc[("Jun-Sep", "airport"), "he_site_loyo"] < 0.10
    lo = pd.read_csv(mb.PROCESSED / "mrms_basis_leave_out.csv")
    assert ((lo["mrms_farm"] - lo["airport"]) > 0.15).all() and len(lo) == 15
