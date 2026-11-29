"""Is the result sensitive to what is used as 'the PRF payout'?
 T0 doc: nClimGrid 36-cell mean over its 1991-2020 normal
 T1 official RMA DST index for the farm grid (two-month intervals, base 1951-2025)
 T2 nClimGrid over a 1951-2025 normal
 T3 CPC gauge analysis (what PRF actually settled on through mid-2026) over its 1991-2020 normal
Also: airport window shifted by a day (time-of-observation check)."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import numpy as np, pandas as pd
from common import *
from robust_fns import loyo_site_resid
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)

grids, mrms, ncei, stm, std = load_inputs()
m = build_monthly().dropna(subset=["target", "airport", "mrms_farm", "mrms_cell"]).reset_index(drop=True)
fg = grids[grids.role == "farm"].set_index("site").grid_id.astype(int)

def line(lbl, d, tcol="target", fn="mrms_farm", cn="mrms_cell", an="airport"):
    t = payout(d[tcol])
    dd = d.rename(columns={tcol: "target"}) if tcol != "target" else d
    dd = dd.loc[:, ~dd.columns.duplicated()]
    ra = loyo_site_resid(dd.assign(target=d[tcol].values), an); rf = loyo_site_resid(dd.assign(target=d[tcol].values), fn)
    print(f"{lbl:62s} n={len(d):4d} | ratio 1: airport {he(t, payout(d[an])):.3f} farm {he(t, payout(d[fn])):.3f} cell {he(t, payout(d[cn])):.3f}"
          f" | per-site ratio LOYO: airport {1 - np.var(ra) / np.var(t):.3f} farm {1 - np.var(rf) / np.var(t):.3f} | corr idx: {np.corrcoef(d[tcol], d[an])[0,1]:.2f} {np.corrcoef(d[tcol], d[fn])[0,1]:.2f} {np.corrcoef(d[tcol], d[cn])[0,1]:.2f}")

print("== one month")
line("T0 doc target (nClimGrid / 1991-2020 normal)", m)
# T2: nClimGrid over 1951-2025 normal (MRMS divided by the same normal)
rows = []
for s in SITES:
    x = ncei[ncei.grid_id == fg[s]].astype({"year": int, "month": int, "precip_in": float})
    n = x[(x.year >= 1951) & (x.year <= 2025)].groupby("month").precip_in.mean()
    d = m[m.site == s].copy(); d["n5125"] = d.month.map(n); rows.append(d)
a = pd.concat(rows)
a["target_b"] = a.target_in / a.n5125; a["farm_b"] = a.mrms_farm_in / a.n5125; a["cell_b"] = a.mrms_cell_in / a.n5125
line("T2 nClimGrid / 1951-2025 normal (MRMS over same)", a, "target_b", "farm_b", "cell_b")
# T3: CPC
cpc = pd.read_parquet(P / "cpc_monthly_precip_grids.parquet").astype({"year": int, "month": int, "precip_in": float})
rows = []
for s in SITES:
    x = cpc[cpc.grid_id == fg[s]]
    x = x.groupby(["year", "month"], as_index=False).precip_in.mean() if x.duplicated(["year", "month"]).any() else x
    n = x[(x.year >= 1991) & (x.year <= 2020)].groupby("month").precip_in.mean()
    d = m[m.site == s].merge(x[["year", "month", "precip_in"]].rename(columns={"precip_in": "cpc_in"}), on=["year", "month"], how="left")
    d["cpc_n"] = d.month.map(n); rows.append(d)
c = pd.concat(rows); print("   CPC months missing:", int(c.cpc_in.isna().sum()), "| duplicates per grid-month in CPC file:", int(cpc[cpc.grid_id.isin(fg.values)].duplicated(["grid_id", "year", "month"]).sum()))
c = c.dropna(subset=["cpc_in"])
c["target_c"] = c.cpc_in / c.cpc_n; c["farm_c"] = c.mrms_farm_in / c.cpc_n; c["cell_c"] = c.mrms_cell_in / c.cpc_n
line("T3 CPC target / CPC 1991-2020 normal (MRMS over CPC normal)", c, "target_c", "farm_c", "cell_c")
line("T3b CPC target; MRMS over nClimGrid normal as in doc", c, "target_c")
print("   corr(CPC index, nClimGrid index) =", round(np.corrcoef(c.target_c, c.target)[0, 1], 3), "| HE of nClimGrid payout as hedge of CPC payout:", round(he(payout(c.target_c), payout(c.target)), 3))
for sn in ("Jun-Sep", "Nov-Feb"):
    line(f"   T3 CPC target, {sn}", c[c.month.isin(SEASONS[sn])].reset_index(drop=True), "target_c", "farm_c", "cell_c")

print("\n== two months")
t2 = build_two_month(m)
line("T0 doc target (nClimGrid sums / 1991-2020 normals)", t2)
off = pd.read_csv(P / "prf_official_index.csv")
mon = {n: i + 1 for i, n in enumerate(["Jan-Feb", "Feb-Mar", "Mar-Apr", "Apr-May", "May-Jun", "Jun-Jul", "Jul-Aug", "Aug-Sep", "Sep-Oct", "Oct-Nov", "Nov-Dec"])}
off["month"] = off.interval_name.map(mon)
rows = []
for s in SITES:
    o = off[off.grid_id == fg[s]][["year", "month", "index_value", "interval_precip_mm", "expected_precip_mm", "base_period"]]
    rows.append(t2[t2.site == s].merge(o, on=["year", "month"], how="left"))
o2 = pd.concat(rows); print("   official index missing for", int(o2.index_value.isna().sum()), "of", len(o2), "intervals:", o2[o2.index_value.isna()].groupby(["year", "month"]).size().to_dict())
o2 = o2.dropna(subset=["index_value"]).reset_index(drop=True)
o2["target_o"] = o2.index_value / 100.0
o2["farm_o"] = o2.mrms_farm_in * 25.4 / o2.expected_precip_mm; o2["cell_o"] = o2.mrms_cell_in * 25.4 / o2.expected_precip_mm
print("   doc two-month target vs official DST index: corr", round(np.corrcoef(o2.target, o2.target_o)[0, 1], 4), "mean abs diff (index points)", round(100 * np.mean(np.abs(o2.target - o2.target_o)), 2),
      "| doc inches vs DST mm/25.4: max abs diff", round(np.max(np.abs(o2.target_in - o2.interval_precip_mm / 25.4)), 3), "in; mean abs", round(np.mean(np.abs(o2.target_in - o2.interval_precip_mm / 25.4)), 4))
line("T1 official DST index target; MRMS / DST expected precip", o2, "target_o", "farm_o", "cell_o")
line("T1b official DST index target; MRMS / 1991-2020 normal as doc", o2, "target_o")
line("   same rows, doc target", o2)
for sn in ("Jun-Sep", "Nov-Feb"):
    line(f"   T1 official target, {sn}", o2[o2.month.isin(SEASONS[sn])].reset_index(drop=True), "target_o", "farm_o", "cell_o")

print("\n== time-of-observation: build the airport month from daily gauge data with the month window moved k days (k=-1: one day earlier)")
std["date"] = pd.to_datetime(std["date"])
for k in (0, -1, 1):
    rows = []
    for s in SITES:
        g = std[std.station_key == s].set_index("date").precip_in
        g = g[g.index >= "2020-09-01"]
        lab = g.index - pd.Timedelta(days=k)          # day d is counted in the month of d-k
        mo = g.groupby([lab.year, lab.month]).sum(min_count=1); mo.index.names = ["year", "month"]
        d = m[m.site == s].merge(mo.rename("gin").reset_index(), on=["year", "month"], how="left"); rows.append(d)
    d = pd.concat(rows); d["air_k"] = d.gin / d.airport_normal_in
    t = payout(d.target)
    print(f"k={k:+d}: airport HE ratio 1 {he(t, payout(d.air_k)):.4f} (monthly-file airport {he(t, payout(d.airport)):.4f}); max |daily-sum - monthly file| {np.nanmax(np.abs(d.gin - d.airport_in)) if k == 0 else float('nan'):.3f} in")
for sh in (-1, 0):
    mm = build_monthly(shift_days=sh); t = payout(mm.target)
    print(f"MRMS with file date shifted {sh:+d} (doc uses -1): farm {he(t, payout(mm.mrms_farm)):.4f} cell {he(t, payout(mm.mrms_cell)):.4f}")
