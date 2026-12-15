"""Step 2d-2i: give the airport every advantage; pooling; leave-one-out; coverage; bootstrap."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import numpy as np, pandas as pd
from common import *
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 300)

m = build_monthly().dropna(subset=["target", "airport", "mrms_farm", "mrms_cell"]).reset_index(drop=True)
m["airport_prfnorm"] = m.airport_in / m.target_normal_in          # airport inches over the PRF cell's normal
t2 = build_two_month(m)
t2["airport_prfnorm"] = t2.airport_in / t2.target_normal_in
COV = 0.9


def within_he(t, r, site):
    """1 - SS(resid about its site mean) / SS(target about its site mean)."""
    d = pd.DataFrame({"t": t, "r": r, "s": np.asarray(site)})
    num = ((d.r - d.groupby("s").r.transform("mean")) ** 2).sum()
    den = ((d.t - d.groupby("s").t.transform("mean")) ** 2).sum()
    return 1 - num / den


def ratio(t, h):
    v = np.var(h)
    return np.cov(h, t, bias=True)[0, 1] / v if v > 0 else 0.0


def loyo_pooled(d, src, cov=COV):
    t, h, y = payout(d.target, cov), payout(d[src], cov), d.year.to_numpy()
    r = np.empty(len(d))
    for yy in np.unique(y):
        te = y == yy
        r[te] = t[te] - ratio(t[~te], h[~te]) * h[te]
    return 1 - np.var(r) / np.var(t)


def loyo_site(d, src, intercept, cov=COV):
    """Per-site ratio (and intercept) fitted on the other years, applied to the held-out year. Returns residuals."""
    t, h, y, s = payout(d.target, cov), payout(d[src], cov), d.year.to_numpy(), d.site.to_numpy()
    r = np.empty(len(d))
    for ss in np.unique(s):
        for yy in np.unique(y[s == ss]):
            te = (s == ss) & (y == yy); tr = (s == ss) & (y != yy)
            b = ratio(t[tr], h[tr])
            a = (t[tr].mean() - b * h[tr].mean()) if intercept else 0.0
            r[te] = t[te] - a - b * h[te]
    return r


def insample_site(d, src, cov=COV):
    t, h, s = payout(d.target, cov), payout(d[src], cov), d.site.to_numpy()
    r = np.empty(len(d))
    for ss in np.unique(s):
        k = s == ss
        b = ratio(t[k], h[k]); r[k] = t[k] - (t[k].mean() - b * h[k].mean()) - b * h[k]
    return r


def rescaled(d, src, per_site=True):
    """Index multiplied so that its sample mean equals the target index's sample mean."""
    if per_site:
        f = d.groupby("site").target.transform("mean") / d.groupby("site")[src].transform("mean")
    else:
        f = d.target.mean() / d[src].mean()
    return d[src] * f


def best_trigger(d, src, grid=np.arange(0.40, 1.61, 0.01)):
    """Oracle: choose the airport payout's trigger (coverage) and ratio in sample to maximise pooled HE."""
    t = payout(d.target, COV); best = (-9, None, None)
    for c in grid:
        h = payout(d[src], c)
        if np.var(h) == 0: continue
        b = ratio(t, h); v = 1 - np.var(t - b * h) / np.var(t)
        if v > best[0]: best = (v, c, b)
    return best


def table(d, label):
    t = payout(d.target); s = d.site
    out = []
    def add(name, vals):
        out.append({"treatment": name, **{k: round(v, 3) for k, v in vals.items()}})
    srcs = {"airport": "airport", "airport_prfnorm": "airport_prfnorm", "mrms_farm": "mrms_farm", "mrms_cell": "mrms_cell"}
    add("A0 ratio 1, pooled HE (doc)", {k: he(t, payout(d[c])) for k, c in srcs.items()})
    add("A0w ratio 1, within-site HE", {k: within_he(t, t - payout(d[c]), s) for k, c in srcs.items()})
    add("A2 pooled ratio, leave-one-year-out (doc's 2nd col)", {k: loyo_pooled(d, c) for k, c in srcs.items()})
    add("A2b pooled ratio, in sample", {k: 1 - np.var(t - ratio(t, payout(d[c])) * payout(d[c])) / np.var(t) for k, c in srcs.items()})
    add("A3 per-site ratio LOYO, pooled HE", {k: 1 - np.var(loyo_site(d, c, False)) / np.var(t) for k, c in srcs.items()})
    add("A3w per-site ratio LOYO, within-site HE", {k: within_he(t, loyo_site(d, c, False), s) for k, c in srcs.items()})
    add("A4 per-site ratio+intercept LOYO, pooled HE", {k: 1 - np.mean(loyo_site(d, c, True) ** 2) / np.var(t) for k, c in srcs.items()})
    add("A4w per-site ratio+intercept LOYO, within-site (MSE/SSwithin)", {k: 1 - np.sum(loyo_site(d, c, True) ** 2) / np.sum((t - pd.Series(t).groupby(s.to_numpy()).transform("mean")) ** 2) for k, c in srcs.items()})
    add("A5 per-site ratio+intercept IN SAMPLE, pooled HE (ceiling)", {k: 1 - np.var(insample_site(d, c)) / np.var(t) for k, c in srcs.items()})
    add("A5w same, within-site HE (ceiling)", {k: within_he(t, insample_site(d, c), s) for k, c in srcs.items()})
    add("A6 index rescaled per site to target mean, ratio 1, pooled", {k: he(t, payout(rescaled(d, c, True))) for k, c in srcs.items()})
    add("A6w same, within-site", {k: within_he(t, t - payout(rescaled(d, c, True)), s) for k, c in srcs.items()})
    add("A6p index rescaled pooled to target mean, ratio 1, pooled", {k: he(t, payout(rescaled(d, c, False))) for k, c in srcs.items()})
    bt = {k: best_trigger(d, c) for k, c in srcs.items()}
    add("A7 oracle trigger+ratio in sample, pooled", {k: v[0] for k, v in bt.items()})
    o = pd.DataFrame(out)
    o["farm - airport(own)"] = o.mrms_farm - o.airport
    o["farm - best airport"] = o.mrms_farm - o[["airport", "airport_prfnorm"]].max(axis=1)
    o["cell - best airport"] = o.mrms_cell - o[["airport", "airport_prfnorm"]].max(axis=1)
    print(f"\n=== {label} (n={len(d)}) ===")
    print(o.to_string(index=False))
    print("   oracle triggers/ratios:", {k: (round(v[1], 2), round(v[2], 2)) for k, v in bt.items()})
    return o


res = {}
for hz, d in (("one month", m), ("two months", t2)):
    for sn, months in SEASONS.items():
        res[(hz, sn)] = table(d[d.month.isin(months)].reset_index(drop=True), f"{hz}, {sn}")

# airport's single most favourable treatment against MRMS at ratio one with nothing fitted
print("\n=== MRMS farm at RATIO ONE (nothing fitted) minus the airport under its most favourable treatment ===")
for key, o in res.items():
    a = o[["airport", "airport_prfnorm"]].max(axis=1)
    fair = o[~o.treatment.str.contains("ceiling|oracle|IN SAMPLE|in sample|within")]
    af = fair[["airport", "airport_prfnorm"]].max(axis=1)
    f1, c1 = o.mrms_farm.iloc[0], o.mrms_cell.iloc[0]
    print(f"{key}: MRMS farm unit {f1:.3f}, cell unit {c1:.3f} | airport best out-of-sample-or-unfitted {af.max():.3f} ({fair.treatment.iloc[af.values.argmax()]})"
          f" -> gain farm {f1 - af.max():+.3f}, cell {c1 - af.max():+.3f} | airport best incl. in-sample pooled-HE ceilings "
          f"{o[~o.treatment.str.contains('within')][['airport','airport_prfnorm']].max(axis=1).max():.3f}")

# ---- mean payouts and bias
print("\n=== mean payout factor by site (one month) and MSE-based fit 1 - E[(t-h)^2]/Var(t) ===")
rows = []
for site, d in list(m.groupby("site")) + [("ALL", m)]:
    t = payout(d.target)
    rows.append({"site": site, "target": t.mean(), "airport": payout(d.airport).mean(), "airport_prfnorm": payout(d.airport_prfnorm).mean(),
                 "mrms_farm": payout(d.mrms_farm).mean(), "mrms_cell": payout(d.mrms_cell).mean(),
                 "mse_fit_airport": 1 - np.mean((t - payout(d.airport)) ** 2) / np.var(t),
                 "mse_fit_farm": 1 - np.mean((t - payout(d.mrms_farm)) ** 2) / np.var(t),
                 "mse_fit_cell": 1 - np.mean((t - payout(d.mrms_cell)) ** 2) / np.var(t),
                 "mean idx target": d.target.mean(), "mean idx airport": d.airport.mean(), "mean idx farm": d.mrms_farm.mean(), "mean idx cell": d.mrms_cell.mean(),
                 "sd idx target": d.target.std(), "sd idx airport": d.airport.std(), "sd idx farm": d.mrms_farm.std(), "sd idx cell": d.mrms_cell.std()})
print(pd.DataFrame(rows).round(3).to_string(index=False))

# ---- pooling
print("\n=== pooling: per-site HE at ratio one, median and mean; within-site pooled ===")
for hz, d in (("one month", m), ("two months", t2)):
    ps = pd.DataFrame({src: d.groupby("site").apply(lambda g: he(payout(g.target), payout(g[src]))) for src in ["airport", "airport_prfnorm", "mrms_farm", "mrms_cell"]})
    t = payout(d.target)
    print(hz); print(ps.loc[SITES].round(3).to_string())
    print("  median", ps.median().round(3).to_dict(), "\n  mean", ps.mean().round(3).to_dict())
    print("  within-site pooled", {src: round(within_he(t, t - payout(d[src]), d.site), 3) for src in ps.columns})
    print("  sites where MRMS farm beats airport:", int((ps.mrms_farm > ps.airport).sum()), "of 8; beats best-of-two airport:", int((ps.mrms_farm > ps[["airport", "airport_prfnorm"]].max(axis=1)).sum()))

# ---- leave one site out / one year out
print("\n=== leave one site out (one month, ratio one) ===")
for s in SITES:
    d = m[m.site != s]; t = payout(d.target)
    print(f"drop {s}: airport {he(t, payout(d.airport)):.3f} farm {he(t, payout(d.mrms_farm)):.3f} cell {he(t, payout(d.mrms_cell)):.3f}  gain farm {he(t, payout(d.mrms_farm)) - he(t, payout(d.airport)):+.3f}")
print("=== leave one year out (one month, ratio one) ===")
print("site-months per year:", m.groupby("year").size().to_dict())
for y in sorted(m.year.unique()):
    d = m[m.year != y]; t = payout(d.target)
    print(f"drop {y}: airport {he(t, payout(d.airport)):.3f} farm {he(t, payout(d.mrms_farm)):.3f} cell {he(t, payout(d.mrms_cell)):.3f}  gain farm {he(t, payout(d.mrms_farm)) - he(t, payout(d.airport)):+.3f}")
print("=== each year alone ===")
for y in sorted(m.year.unique()):
    d = m[m.year == y]; t = payout(d.target)
    print(f"only {y} (n={len(d)}): airport {he(t, payout(d.airport)):.3f} farm {he(t, payout(d.mrms_farm)):.3f} cell {he(t, payout(d.mrms_cell)):.3f}")
print("=== Jun-Sep: leave one year / one site out ===")
js = m[m.month.isin([6, 7, 8, 9])]
for y in sorted(js.year.unique()):
    d = js[js.year != y]; t = payout(d.target)
    print(f"drop {y}: airport {he(t, payout(d.airport)):.3f} farm {he(t, payout(d.mrms_farm)):.3f} cell {he(t, payout(d.mrms_cell)):.3f}")
for s in SITES:
    d = js[js.site != s]; t = payout(d.target)
    print(f"drop {s}: airport {he(t, payout(d.airport)):.3f} farm {he(t, payout(d.mrms_farm)):.3f} cell {he(t, payout(d.mrms_cell)):.3f}")

# ---- coverage
print("\n=== coverage level ===")
for hz, d in (("one month", m), ("two months", t2)):
    for cov in (0.70, 0.75, 0.80, 0.85, 0.90):
        t = payout(d.target, cov)
        print(f"{hz} cov {cov:.2f}: target pays {np.mean(t > 0):.0%} | ratio one: airport {he(t, payout(d.airport, cov)):.3f} airport/PRFnorm {he(t, payout(d.airport_prfnorm, cov)):.3f} "
              f"farm {he(t, payout(d.mrms_farm, cov)):.3f} cell {he(t, payout(d.mrms_cell, cov)):.3f} | pooled-ratio LOYO: airport {loyo_pooled(d, 'airport', cov):.3f} farm {loyo_pooled(d, 'mrms_farm', cov):.3f} cell {loyo_pooled(d, 'mrms_cell', cov):.3f}")
    for sn in ("Jun-Sep", "Nov-Feb"):
        dd = d[d.month.isin(SEASONS[sn])]
        for cov in (0.70, 0.80, 0.90):
            t = payout(dd.target, cov)
            print(f"   {hz} {sn} cov {cov:.2f}: airport {he(t, payout(dd.airport, cov)):.3f} farm {he(t, payout(dd.mrms_farm, cov)):.3f} cell {he(t, payout(dd.mrms_cell, cov)):.3f}")
