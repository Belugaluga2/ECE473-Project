"""Independent rebuild of the doc-40 monthly table. Written from the doc's description only.
Does not import scripts/run_mrms_basis.py."""
from pathlib import Path
import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[3]
P = REPO / "data" / "processed"
SITES = ["DFW", "SAT", "OKC", "SGF", "DEN", "ABQ", "TPA", "ORD"]
MM_PER_IN = 25.4
FIRST, LAST = (2020, 11), (2026, 9)


def load_inputs():
    grids = pd.read_csv(P / "study_grids.csv")
    mrms = pd.read_csv(P / "mrms_daily_points.csv", parse_dates=["date"])
    ncei = pd.read_parquet(P / "ncei_monthly_precip_grids.parquet")
    stm = pd.read_csv(P / "station_monthly_precip.csv")
    std = pd.read_parquet(P / "station_daily_precip_study.parquet")
    return grids, mrms, ncei, stm, std


def mrms_monthly(mrms, point_id, col, shift_days=-1, max_missing=2):
    """Monthly inches for one point. File dated D = 24 h ending 06:00 UTC on D = local (CST) day D-1."""
    d = mrms[mrms.point_id == point_id][["date", col]].copy()
    d["day"] = d["date"] + pd.Timedelta(days=shift_days)
    d = d.set_index("day")[col]
    full = pd.date_range(d.index.min(), d.index.max(), freq="D")
    d = d.reindex(full)
    g = d.groupby([d.index.year, d.index.month])
    out = pd.DataFrame({"sum_mm": g.sum(min_count=1), "n_ok": g.count(), "n_days": g.size()})
    out.index.names = ["year", "month"]
    out = out.reset_index()
    out["dim"] = [pd.Period(f"{y}-{m:02d}").days_in_month for y, m in zip(out.year, out.month)]
    out["missing"] = out["dim"] - out["n_ok"]
    out["inches"] = np.where(out["missing"] <= max_missing,
                             out["sum_mm"] / MM_PER_IN * out["dim"] / out["n_ok"].where(out["n_ok"] > 0), np.nan)
    return out[["year", "month", "inches", "missing"]]


def normals(df, value="precip_in", lo=1991, hi=2020):
    s = df[(df.year >= lo) & (df.year <= hi)]
    return s.groupby("month")[value].mean()


def build_monthly(shift_days=-1):
    grids, mrms, ncei, stm, std = load_inputs()
    rows = []
    for site in SITES:
        gf = grids[(grids.site == site) & (grids.role == "farm")].iloc[0]
        gs = grids[(grids.site == site) & (grids.role == "station")].iloc[0]
        tgt = ncei[ncei.grid_id == int(gf.grid_id)][["year", "month", "precip_in"]].astype(
            {"year": int, "month": int, "precip_in": float})
        tnorm = normals(tgt)
        sgrid = ncei[ncei.grid_id == int(gs.grid_id)][["year", "month", "precip_in"]].astype(
            {"year": int, "month": int, "precip_in": float})
        sgnorm = normals(sgrid)
        st = stm[stm.station_key == site][["year", "month", "precip_in", "n_missing"]]
        anorm = normals(st)
        mf = mrms_monthly(mrms, f"{site}_farm", "mm_point", shift_days).rename(columns={"inches": "mrms_farm_in", "missing": "miss_f"})
        mc = mrms_monthly(mrms, f"{site}_farm", "mm_prf_cell", shift_days).rename(columns={"inches": "mrms_cell_in", "missing": "miss_c"})
        ms = mrms_monthly(mrms, f"{site}_station", "mm_point", shift_days).rename(columns={"inches": "mrms_airport_in", "missing": "miss_s"})
        df = tgt.rename(columns={"precip_in": "target_in"}).merge(
            st.rename(columns={"precip_in": "airport_in", "n_missing": "airport_missing_days"}), on=["year", "month"], how="inner")
        df = df.merge(mf, on=["year", "month"]).merge(mc, on=["year", "month"]).merge(ms, on=["year", "month"])
        df = df.merge(sgrid.rename(columns={"precip_in": "stn_grid_in"}), on=["year", "month"], how="left")
        df["site"] = site
        df["target_normal_in"] = df.month.map(tnorm)
        df["airport_normal_in"] = df.month.map(anorm)
        df["stn_grid_normal_in"] = df.month.map(sgnorm)
        ym = df.year * 100 + df.month
        df = df[(ym >= FIRST[0] * 100 + FIRST[1]) & (ym <= LAST[0] * 100 + LAST[1])]
        rows.append(df)
    m = pd.concat(rows, ignore_index=True)
    m["target"] = m.target_in / m.target_normal_in
    m["airport"] = m.airport_in / m.airport_normal_in
    m["mrms_farm"] = m.mrms_farm_in / m.target_normal_in
    m["mrms_cell"] = m.mrms_cell_in / m.target_normal_in
    return m


def payout(index, cov=0.9):
    return np.maximum(0.0, (cov - np.asarray(index, float)) / cov)


def he(t, h):
    t, h = np.asarray(t, float), np.asarray(h, float)
    return 1.0 - np.var(t - h) / np.var(t)


INTERVALS = [(m, m + 1) for m in range(1, 12)]  # PRF's eleven two-month intervals


def build_two_month(m):
    rows = []
    for site, d in m.groupby("site"):
        d = d.set_index(["year", "month"])
        for y in sorted(d.index.get_level_values(0).unique()):
            for a, b in INTERVALS:
                if (y, a) in d.index and (y, b) in d.index:
                    x, z = d.loc[(y, a)], d.loc[(y, b)]
                    vals = [x.target_in, z.target_in, x.airport_in, z.airport_in, x.mrms_farm_in, z.mrms_farm_in,
                            x.mrms_cell_in, z.mrms_cell_in]
                    if np.any(pd.isna(vals)):
                        continue
                    rows.append({"site": site, "year": y, "month": a,
                                 "target_in": x.target_in + z.target_in,
                                 "target_normal_in": x.target_normal_in + z.target_normal_in,
                                 "airport_in": x.airport_in + z.airport_in,
                                 "airport_normal_in": x.airport_normal_in + z.airport_normal_in,
                                 "mrms_farm_in": x.mrms_farm_in + z.mrms_farm_in,
                                 "mrms_cell_in": x.mrms_cell_in + z.mrms_cell_in})
    t = pd.DataFrame(rows)
    t["target"] = t.target_in / t.target_normal_in
    t["airport"] = t.airport_in / t.airport_normal_in
    t["mrms_farm"] = t.mrms_farm_in / t.target_normal_in
    t["mrms_cell"] = t.mrms_cell_in / t.target_normal_in
    return t


SEASONS = {"all months": list(range(1, 13)), "Nov-Feb": [11, 12, 1, 2], "Mar-May": [3, 4, 5], "Jun-Sep": [6, 7, 8, 9]}
SRC = ["airport", "mrms_farm", "mrms_cell"]
