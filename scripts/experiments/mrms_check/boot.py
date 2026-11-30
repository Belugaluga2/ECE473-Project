"""Step 2i: how wide should the intervals be with 6-7 calendar years? Year blocks (as in the doc), site-year blocks, site blocks, jackknife."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import numpy as np, pandas as pd
from scipy import stats
from common import *
from robust_fns import loyo_site_resid
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)

m = build_monthly().dropna(subset=["target", "airport", "mrms_farm", "mrms_cell"]).reset_index(drop=True)
t2 = build_two_month(m)
NB = 4000
rng = np.random.default_rng(20261129)


def stat_unit(d):
    t = payout(d["target"])
    a, f, c = he(t, payout(d["airport"])), he(t, payout(d["mrms_farm"])), he(t, payout(d["mrms_cell"]))
    return np.array([a, f, c, f - a, c - a])


def blocks_of(d, keys):
    return [g for _, g in d.groupby(keys)]


def boot(d, keys, stat=stat_unit, nb=NB):
    bl = blocks_of(d, keys); n = len(bl); out = []
    for _ in range(nb):
        s = pd.concat([bl[k] for k in rng.integers(0, n, n)], ignore_index=True)
        out.append(stat(s))
    out = np.array(out)
    return np.nanquantile(out, [0.05, 0.95], axis=0), n, np.mean(out[:, 3] <= 0), np.mean(out[:, 4] <= 0)


def jack(d, keys, stat=stat_unit):
    bl = blocks_of(d, keys); n = len(bl)
    th = np.array([stat(pd.concat([b for j, b in enumerate(bl) if j != i], ignore_index=True)) for i in range(n)])
    full = stat(d)
    se = np.sqrt((n - 1) / n * ((th - th.mean(0)) ** 2).sum(0))
    q = stats.t.ppf(0.95, n - 1)
    return full, se, full - q * se, full + q * se, n


names = ["airport", "farm", "cell", "farm-airport", "cell-airport"]
ref = pd.read_csv(P / "mrms_basis_gain.csv")
for hz, dd in (("one month", m), ("two months", t2)):
    for sn in ("all months", "Nov-Feb", "Mar-May", "Jun-Sep"):
        d = dd[dd.month.isin(SEASONS[sn])]
        full = stat_unit(d)
        print(f"\n### {hz}, {sn}: n={len(d)}; distinct calendar years={d.year.nunique()} {d.groupby('year').size().to_dict()}; site-years={d.groupby(['site','year']).ngroups}")
        print("   point      ", dict(zip(names, full.round(3))))
        for label, keys in (("year blocks (doc's method)", ["year"]), ("site-year blocks", ["site", "year"]), ("site blocks", ["site"])):
            (lo, hi), n, p3, p4 = boot(d, keys)
            print(f"   {label:28s} k={n:2d}: " + "  ".join(f"{nm} [{l:+.2f},{h:+.2f}]" for nm, l, h in zip(names, lo, hi)) + f"   share of draws with gain<=0: farm {p3:.3f} cell {p4:.3f}")
        full, se, lo, hi, n = jack(d, ["year"])
        print(f"   {'jackknife years, t('+str(n-1)+')':28s} k={n:2d}: " + "  ".join(f"{nm} [{l:+.2f},{h:+.2f}]" for nm, l, h in zip(names, lo, hi)))
        r = ref[(ref.horizon == hz) & (ref.season == sn)].iloc[0]
        print(f"   doc: farm-airport {r.farm_minus_airport:+.2f} [{r.farm_lo:+.2f},{r.farm_hi:+.2f}]  cell-airport {r.cell_minus_airport:+.2f} [{r.cell_lo:+.2f},{r.cell_hi:+.2f}]")

# gain when both sources get a per-site ratio fitted on the other years (residuals held fixed, year blocks resampled)
print("\n### gain under a per-site hedge ratio fitted leave-one-year-out (both sources), year-block bootstrap and jackknife of the fixed residuals")
for hz, dd in (("one month", m), ("two months", t2)):
    for sn in ("all months", "Nov-Feb", "Mar-May", "Jun-Sep"):
        d = dd[dd.month.isin(SEASONS[sn])].reset_index(drop=True)
        t = payout(d.target)
        R = pd.DataFrame({"year": d.year, "site": d.site, "t": t, "ra": loyo_site_resid(d, "airport"), "rf": loyo_site_resid(d, "mrms_farm"),
                          "rc": loyo_site_resid(d, "mrms_cell"), "uf": t - payout(d.mrms_farm), "uc": t - payout(d.mrms_cell)})
        def st(x):
            v = np.var(x.t)
            a, f, c = 1 - np.var(x.ra) / v, 1 - np.var(x.rf) / v, 1 - np.var(x.rc) / v
            fu, cu = 1 - np.var(x.uf) / v, 1 - np.var(x.uc) / v
            return np.array([a, f, c, f - a, c - a, fu - a, cu - a])
        full = st(R)
        bl = [g for _, g in R.groupby("year")]; n = len(bl)
        bs = np.array([st(pd.concat([bl[k] for k in rng.integers(0, n, n)])) for _ in range(NB)])
        lo, hi = np.nanquantile(bs, [0.05, 0.95], axis=0)
        th = np.array([st(pd.concat([b for j, b in enumerate(bl) if j != i])) for i in range(n)])
        se = np.sqrt((n - 1) / n * ((th - th.mean(0)) ** 2).sum(0)); q = stats.t.ppf(0.95, n - 1)
        nm = ["airport(fit)", "farm(fit)", "cell(fit)", "farm(fit)-airport(fit)", "cell(fit)-airport(fit)", "farm(unit)-airport(fit)", "cell(unit)-airport(fit)"]
        print(f"{hz}, {sn}: " + "; ".join(f"{a} {v:+.3f} boot[{l:+.2f},{h:+.2f}] jk[{v - q * s:+.2f},{v + q * s:+.2f}]" for a, v, l, h, s in zip(nm, full, lo, hi, se)))
