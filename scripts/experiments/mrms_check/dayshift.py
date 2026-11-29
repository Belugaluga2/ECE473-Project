"""Step 2a: is the one-day shift right? Daily MRMS at the station point against the gauge at several lags.
lag k means: MRMS file dated D is compared with the gauge's calendar day D + k.
The script uses k = -1 (file D = local day D-1)."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import numpy as np, pandas as pd
from common import *
pd.set_option("display.width", 250)
grids, mrms, ncei, stm, std = load_inputs()
std["date"] = pd.to_datetime(std["date"])
rows = []
for site in SITES:
    a = mrms[(mrms.point_id == f"{site}_station") & (mrms.status == "ok")].set_index("date")["mm_point"]
    g = std[std.station_key == site].set_index("date")["precip_in"]
    g = g[(g.index >= "2020-10-01")]
    r = {"site": site, "gauge_flags": std[(std.station_key == site) & (std.date >= "2020-10-14")]["flag"].value_counts().to_dict()}
    for k in (-2, -1, 0, 1):
        x = a.copy(); x.index = x.index + pd.Timedelta(days=k)
        j = pd.concat([x, g], axis=1, join="inner").dropna()
        r[f"pearson_lag{k:+d}"] = round(np.corrcoef(j.iloc[:, 0], j.iloc[:, 1])[0, 1], 3)
        r[f"spearman_lag{k:+d}"] = round(j.iloc[:, 0].rank().corr(j.iloc[:, 1].rank()), 3)
        r[f"n{k:+d}"] = len(j)
    rows.append(r)
o = pd.DataFrame(rows)
print(o[[c for c in o.columns if c.startswith("pearson") or c == "site"]].to_string(index=False))
print(o[[c for c in o.columns if c.startswith("spearman") or c == "site"]].to_string(index=False))
print(o[["site", "n-1", "gauge_flags"]].to_string(index=False))

# what would the headline be at other shifts? (monthly totals are insensitive, but confirm)
for sh in (-2, -1, 0, 1):
    m = build_monthly(shift_days=sh).dropna(subset=["target", "airport", "mrms_farm", "mrms_cell"])
    t = payout(m.target)
    print(f"shift {sh:+d}: n={len(m)}  HE airport {he(t, payout(m.airport)):.4f}  farm {he(t, payout(m.mrms_farm)):.4f}  cell {he(t, payout(m.mrms_cell)):.4f}")

# month-boundary exposure: how much MRMS rain falls on the first/last local day of a month (upper bound on the 1-hour offset effect)
m = build_monthly()
print("gauge months with missing days in the sample:")
print(m[m.airport_missing_days > 0][["site", "year", "month", "airport_in", "airport_missing_days", "mrms_airport_in"]])
