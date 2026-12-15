"""Step 1: independent recomputation of pooled, seasonal, two-month and per-site HE; compare with the committed CSVs."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import numpy as np, pandas as pd
from common import *

pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
m = build_monthly()
print("site-months:", len(m), m.groupby("site").size().to_dict())
print("NaN counts:\n", m[["target_in", "airport_in", "mrms_farm_in", "mrms_cell_in", "mrms_airport_in"]].isna().sum())
print("months with missing MRMS days:\n", m[(m.miss_f > 0)][["site", "year", "month", "miss_f", "miss_c", "miss_s"]].drop_duplicates(["year","month"]))
print("airport months with missing gauge days:", int((m.airport_missing_days > 0).sum()))
m = m.dropna(subset=["target", "airport", "mrms_farm", "mrms_cell"])
t2 = build_two_month(m)
print("two-month rows:", len(t2))

ref = pd.read_csv(P / "mrms_basis_scores.csv")
out = []
for hz, d in [("one month", m), ("two months", t2)]:
    for sn, months in SEASONS.items():
        s = d[d.month.isin(months)]
        for src in SRC:
            mine = he(payout(s.target), payout(s[src]))
            r = ref[(ref.horizon == hz) & (ref.season == sn) & (ref.site == "all sites") & (ref.source == src)]
            out.append({"horizon": hz, "season": sn, "source": src, "n_mine": len(s), "n_doc": int(r.n.iloc[0]),
                        "he_mine": round(mine, 4), "he_doc": r.he_unit.iloc[0], "diff": round(mine - r.he_unit.iloc[0], 4),
                        "corr_mine": round(np.corrcoef(s.target, s[src])[0, 1], 4), "corr_doc": r.corr_index.iloc[0]})
o = pd.DataFrame(out); print(o.to_string(index=False))
print("max |HE diff| pooled:", o["diff"].abs().max())

out = []
for hz, d in [("one month", m), ("two months", t2)]:
    for site in SITES:
        s = d[d.site == site]
        row = {"horizon": hz, "site": site, "n": len(s)}
        for src in SRC:
            mine = he(payout(s.target), payout(s[src]))
            r = ref[(ref.horizon == hz) & (ref.season == "all months") & (ref.site == site) & (ref.source == src)]
            row[src] = round(mine, 4); row[src + "_doc"] = r.he_unit.iloc[0] if len(r) else np.nan
        out.append(row)
o2 = pd.DataFrame(out); print(o2.to_string(index=False))
print("max |HE diff| per site:", max((o2[s] - o2[s + "_doc"]).abs().max() for s in SRC))

# compare my monthly table with the committed one
cm = pd.read_csv(P / "mrms_basis_monthly.csv")
j = m.merge(cm, on=["site", "year", "month"], suffixes=("", "_doc"))
print("rows matched", len(j), "of", len(cm))
for c in ["target_in", "target_normal_in", "airport_in", "airport_normal_in", "mrms_farm_in", "mrms_cell_in", "mrms_airport_in",
          "target", "airport", "mrms_farm", "mrms_cell"]:
    print(f"{c:20s} max abs diff {np.nanmax(np.abs(j[c] - j[c + '_doc'])):.5f}")
pass  # the recomputed panel is printed, not saved
