"""scripts/run_capital_reconciliation.py (doc 38): doc 35's and doc 26's capital-cost figures, one formula."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

_scripts = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(_scripts))
_spec = importlib.util.spec_from_file_location("run_capital_reconciliation", _scripts / "run_capital_reconciliation.py")
cr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cr)

PROCESSED = cr.PROCESSED


@pytest.fixture(scope="module")
def books():
    return cr.companion_book(), cr.ranch_book()


def test_bridge_starts_at_doc35_and_ends_at_doc26(books):
    comp, ranch = books
    b = cr.bridge(comp, ranch)
    p35 = pd.read_csv(PROCESSED / "cost_of_capital_project.csv")
    p35 = p35[(p35["item"] == "companion:book") & (p35["role"] == "kalshi_underwriter")
              & (p35["regime"] == "rolling") & np.isclose(p35["hurdle"], 0.08)]
    p26 = pd.read_csv(PROCESSED / "intermediary_economics.csv")
    p26 = p26[(p26["book"] == "ranch_sc") & (p26["structure"] == "maker_direcnet")]
    assert abs(100 * b["capital_cost"].iloc[0] - p35["load_pct_of_fair_premium"].iloc[0]) < 1e-3
    assert abs(b["capital_cost"].iloc[-1] - p26["capital_cost_per_prem"].iloc[0]) < 1e-4
    assert abs(b["capital_cost"].iloc[-2] - p26["break_even_load"].iloc[0]) < 1e-4


def test_bridge_steps_multiply_to_the_gap(books):
    b = cr.bridge(*books)
    assert abs(b["times_previous"].iloc[1:].prod() - b["capital_cost"].iloc[-1] / b["capital_cost"].iloc[0]) < 1e-9
    # every step named in the doc raises the cost; only the two bookkeeping steps lower it
    assert (b["times_previous"].iloc[1:5] > 1).all() and (b["times_previous"].iloc[5:] < 1).all()


def test_book_as_one_contract_equals_leg_by_leg():
    # the load is linear in the payout probability, so totals give the leg sum
    legs = pd.DataFrame({"contracts": [100.0, 40.0, 10.0], "fair_no_prob": [0.5, 0.25, 0.05]})
    legs["fair_premium_usd"] = legs["contracts"] * legs["fair_no_prob"]
    by_leg = cr.legs_time_value(legs, 31.6, 0.10)
    as_one = cr.collateral_time_value(legs["contracts"].sum(), legs["fair_premium_usd"].sum(), 31.6, 0.10)
    assert abs(by_leg - as_one) < 1e-12


def test_collateral_load_scales_with_collateral_per_premium():
    # same lock-up and return: cover that pays 1 month in 10 costs (0.9/0.1)/(0.6/0.4) = 6 times cover paying 4 in 10
    rare = cr.collateral_time_value(1.0, 0.10, 31.6, 0.08)
    often = cr.collateral_time_value(1.0, 0.40, 31.6, 0.08)
    assert abs(rare / often - 6.0) < 1e-9


def test_season_requirement_matches_doc26_and_splits_into_collateral_and_reserve(books):
    _, ranch = books
    risk = ranch["risk"]
    for load in (0.0, 0.2):
        full = cr.season_requirement(ranch["month_limit"], ranch["month_el"], ranch["monthly"], load)
        assert abs(full.max() - cr.ic.season_capital(risk, "maker_direcnet", load)) < 1e-12
    coll = cr.season_requirement(ranch["month_limit"], ranch["month_el"], ranch["monthly"], reserve=False)
    full = cr.season_requirement(ranch["month_limit"], ranch["month_el"], ranch["monthly"])
    assert np.allclose(coll, ranch["month_limit"] - ranch["month_el"])
    assert full[0] == coll[0] and (full[1:] > coll[1:]).all()       # no reserve before the first month
    assert 0.5 < (full[-1] - coll[-1]) / full[-1] < 0.7              # the reserve is most of the peak (doc 38: 60%)


def test_break_even_is_a_fixed_point(books):
    _, ranch = books
    lam = cr.break_even(ranch, 0.12)
    assert abs(lam - cr.peak_season_cost(ranch, 0.12, lam)) < 1e-10
    assert abs(lam - cr.ic.solve_break_even("maker_direcnet", ranch["risk"])) < 1e-8


def test_conventions_are_nested_for_both_books(books):
    g = cr.grid(*books)
    # the lock-up alone is always the smallest figure and the reserve always adds to it
    assert (g["doc35_monthly_collateral_pct_fair"] < g["doc26_collateral_only_pct_fair"]).all()
    assert (g["doc26_collateral_only_pct_fair"] < g["doc26_season_peak_pct_fair"]).all()
    comp, ranch = g[g["book"] == "companion"], g[g["book"] == "ranch_puts"]
    assert (comp["doc35_monthly_collateral_pct_fair"].to_numpy() < ranch["doc35_monthly_collateral_pct_fair"].to_numpy()).all()
