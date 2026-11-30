"""Step 2b/2c: are the farm point, the PRF cell and the MRMS box the right ones?"""
import sys, math
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import numpy as np, pandas as pd, yaml
from common import *
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
grids, mrms, ncei, stm, std = load_inputs()
farms = yaml.safe_load(open(REPO / "data/scenarios/farms.yaml"))["farms"]

def hav(lat1, lon1, lat2, lon2):
    R = 3958.8
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))

print("== 1. study_grids: point inside its cell; grid_id consistent with centre; farms.yaml points equal the farm row")
rows = []
for g in grids.itertuples():
    inside = (abs(g.lat - g.grid_center_lat) <= 0.125) and (abs(g.lon - g.grid_center_lon) <= 0.125)
    exp_lat = math.floor(g.lat / 0.25) * 0.25 + 0.125
    exp_lon = math.floor(g.lon / 0.25) * 0.25 + 0.125
    r = round((g.grid_center_lat - 20.125) / 0.25); c = round((g.grid_center_lon + 130.125) / 0.25)
    rows.append({"site": g.site, "role": g.role, "inside": inside, "centre_ok": (abs(exp_lat - g.grid_center_lat) < 1e-9 and abs(exp_lon - g.grid_center_lon) < 1e-9),
                 "grid_id": g.grid_id, "id_from_centre(300*r+c)": 300 * r + c, "official": g.official_grid_id,
                 "in_ncei": int(g.grid_id) in set(ncei.grid_id.unique()) if g.role == "farm" else None,
                 "edge_margin_deg": round(min(0.125 - abs(g.lat - g.grid_center_lat), 0.125 - abs(g.lon - g.grid_center_lon)), 3)})
print(pd.DataFrame(rows).to_string(index=False))

print("\n== 2. farms.yaml farm points vs study_grids farm row; distance farm point -> station")
sg = {(g.site, g.role): g for g in grids.itertuples()}
seen = {}
for f in farms:
    g = sg[(f["site"], "farm")]
    seen[f["site"]] = (f["lat"], f["lon"])
    print(f'{f["farm_id"]:10s} yaml=({f["lat"]:.6f},{f["lon"]:.6f}) grids=({g.lat:.6f},{g.lon:.6f}) same={abs(f["lat"]-g.lat)<1e-6 and abs(f["lon"]-g.lon)<1e-6}')
print("sites in study_grids without a farm in farms.yaml:", sorted(set(grids.site) - set(seen)))
for s in SITES:
    f, st = sg[(s, "farm")], sg[(s, "station")]
    print(f"{s}: farm point -> station {hav(f.lat, f.lon, st.lat, st.lon):5.1f} mi; farm grid centre -> station {hav(f.grid_center_lat, f.grid_center_lon, st.lat, st.lon):5.1f} mi (csv {f.distance_to_station_mi})")

print("\n== 3. MRMS box arithmetic in pull_mrms_points.sample (MRMS CONUS grid: first point 54.995N, 230.005E, step 0.01)")
def cell_index(lat, lon, lat0, lon0, step):  # same formula, retyped to test the arithmetic
    return int(round((lat0 - lat) / step)), int(round(((lon % 360.0) - lon0) / step))
lat0, lon0, step, H = 54.995, 230.005, 0.01, 0.125
for g in grids[grids.role == "farm"].itertuples():
    j0, i0 = cell_index(g.grid_center_lat + H, g.grid_center_lon - H, lat0, lon0, step)
    j1, i1 = cell_index(g.grid_center_lat - H, g.grid_center_lon + H, lat0, lon0, step)
    # correct rows: centres 54.995-0.01j within (S, N) ; correct cols: centres 230.005+0.01i within (W, E)
    N, S = g.grid_center_lat + H, g.grid_center_lat - H
    W, E = (g.grid_center_lon - H) % 360, (g.grid_center_lon + H) % 360
    jj = [j for j in range(3500) if S < lat0 - step * j < N]; ii = [i for i in range(7000) if W < lon0 + step * i < E]
    jp, ip = cell_index(g.lat, g.lon, lat0, lon0, step)
    print(f"{g.site}: script rows {j0}:{j1} ({j1-j0}) cols {i0}:{i1} ({i1-i0}) = {(j1-j0)*(i1-i0)} cells | exact rows {jj[0]}..{jj[-1]} ({len(jj)}) cols {ii[0]}..{ii[-1]} ({len(ii)}) "
          f"| farm cell (j,i)=({jp},{ip}) inside script box: {j0 <= jp < j1 and i0 <= ip < i1}; cell centre ({lat0-step*jp:.3f},{lon0+step*ip-360:.3f}) vs point ({g.lat:.3f},{g.lon:.3f})")

print("\n== 4. Is the target grid the one the MRMS box sits on? corr of monthly MRMS cell-mean inches with nClimGrid at the assigned grid and its 8 neighbours (2020-11..2026-09)")
m = build_monthly()
ids = set(ncei.grid_id.unique())
for site in SITES:
    gid = int(sg[(site, "farm")].grid_id)
    d = m[m.site == site][["year", "month", "mrms_cell_in", "mrms_farm_in"]]
    res = {}
    for dr in (1, 0, -1):
        for dc in (-1, 0, 1):
            nid = gid + 300 * dr + dc
            if nid not in ids: res[(dr, dc)] = np.nan; continue
            x = ncei[ncei.grid_id == nid][["year", "month", "precip_in"]].astype({"year": int, "month": int, "precip_in": float})
            j = d.merge(x, on=["year", "month"])
            res[(dr, dc)] = np.corrcoef(j.mrms_cell_in, j.precip_in)[0, 1]
    best = max(res, key=lambda k: -1 if np.isnan(res[k]) else res[k])
    print(site, "assigned", round(res[(0, 0)], 3), "best", best, round(res[best], 3), "| N row:", [round(res[(1, c)], 3) for c in (-1, 0, 1)],
          "| mid:", [round(res[(0, c)], 3) for c in (-1, 0, 1)], "| S row:", [round(res[(-1, c)], 3) for c in (-1, 0, 1)])

print("\n== 5. Same test for the station: gauge monthly inches vs nClimGrid at the station's grid and neighbours (where present in the parquet)")
for site in SITES:
    gid = int(sg[(site, "station")].grid_id)
    d = m[m.site == site][["year", "month", "airport_in"]]
    res = {}
    for dr in (1, 0, -1):
        for dc in (-1, 0, 1):
            nid = gid + 300 * dr + dc
            if nid not in ids: res[(dr, dc)] = np.nan; continue
            x = ncei[ncei.grid_id == nid][["year", "month", "precip_in"]].astype({"year": int, "month": int, "precip_in": float})
            j = d.merge(x, on=["year", "month"])
            res[(dr, dc)] = np.corrcoef(j.airport_in, j.precip_in)[0, 1]
    best = max(res, key=lambda k: -1 if np.isnan(res[k]) else res[k])
    print(site, "assigned", None if np.isnan(res[(0,0)]) else round(res[(0, 0)], 3), "best", best, round(res[best], 3))

print("\n== 6. target normals: 30 years each? n_subcells of target grids")
for site in SITES:
    gid = int(sg[(site, "farm")].grid_id)
    x = ncei[ncei.grid_id == gid]
    n = x[(x.year >= 1991) & (x.year <= 2020)].groupby("month").size()
    st = stm[(stm.station_key == site) & (stm.year >= 1991) & (stm.year <= 2020)]
    print(site, gid, "years in normal:", n.min(), n.max(), "| n_subcells:", sorted(x.n_subcells.unique()), "| last month:", int(x.year.max()), int(x[x.year == x.year.max()].month.max()),
          "| station normal months:", st.groupby("month").size().min(), "station months with >2 missing days in normal:", int((st.n_missing > 2).sum()), "sources:", list(st.source.unique()),
          "| annual normal target", round(float(x[(x.year >= 1991) & (x.year <= 2020)].groupby('month').precip_in.mean().sum()), 2), "station", round(float(st.groupby('month').precip_in.mean().sum()), 2))
