"""Why does a dry-neighbour baseline give a smaller rain effect than the doc's rain-inclusive baseline? Variants on the open series."""
import numpy as np, pandas as pd, runpy, sys, io, contextlib
SP = str(__import__("pathlib").Path(__file__).resolve().parent) + "/"
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(SP + "recompute.py")
P, W, RES, neighbours, hol, pand, SERIES = ns["P"], ns["W"], ns["RES"], ns["neighbours"], ns["hol"], ns["pand"], ns["SERIES"]
def ols(y, X):
    A = np.column_stack([np.ones(len(y)), X]); return np.linalg.lstsq(A, y, rcond=None)[0][1:]
print("series | A doc | A in logs -> exp-1 | A on B's sample | B (dry baseline, diff of means) | B via OLS on rain,snow | B needing only 1 dry neighbour | mean rain share of baseline | A / (B) ratio")
for key in SERIES:
    D = RES[key]["D"]; y = D.y; ok = D.ok
    d = D.dropna(subset=["dev", "rain_day_f", "snow_day_f"])
    a = ols(d.dev.to_numpy(), d[["rain_day_f", "snow_day_f"]].to_numpy())[0] * 100
    ly = np.log(y); s, n, _, _ = neighbours(ly, ok); ldev = (ly - s / n).where(ok & (n >= 4))
    dl = D.assign(ldev=ldev).dropna(subset=["ldev", "rain_day_f", "snow_day_f"])
    al = (np.exp(ols(dl.ldev.to_numpy(), dl[["rain_day_f", "snow_day_f"]].to_numpy())[0]) - 1) * 100
    g = D.dropna(subset=["dev_dry", "dev", "rain_day_f"])
    ab = ols(g.dev.to_numpy(), g[["rain_day_f", "snow_day_f"]].to_numpy())[0] * 100
    dry = (g.rain_day == 0) & (g.snow_day == 0)
    b = (g.dev_dry[g.rain_day == 1].mean() - g.dev_dry[dry].mean()) * 100
    bo = ols(g.dev_dry.to_numpy(), g[["rain_day", "snow_day"]].to_numpy())[0] * 100
    dryall = (W.rain_day == 0) & (W.snow_day == 0)
    sd, nd, _, _ = neighbours(y, ok, dry=dryall); dd = (y / (sd / nd) - 1).where(ok & (nd >= 1))
    g1 = D.assign(dd=dd).dropna(subset=["dd"]); dry1 = (g1.rain_day == 0) & (g1.snow_day == 0)
    b1 = (g1.dd[g1.rain_day == 1].mean() - g1.dd[dry1].mean()) * 100
    rbar = (d.rain_day - d.rain_day_f).mean()
    # median-based: robust to tails
    bm = (g.dev_dry[g.rain_day == 1].median() - g.dev_dry[dry].median()) * 100
    print(f"{key} | {a:.2f} | {al:.2f} | {ab:.2f} | {b:.2f} | {bo:.2f} | {b1:.2f} (n={len(g1)}) | {rbar:.3f} | {a/b:.3f} | median diff {bm:.2f}")
# is rain persistent at weekly lags? autocorrelation of rain_day at lags 1, 7, 14, 21, 28
r = W.rain_day.dropna()
print("rain_day autocorrelation lag 1/2/7/14/21/28:", [round(r.autocorr(k), 3) for k in (1, 2, 7, 14, 21, 28)])
# activity on dry days by number of rainy neighbours in the baseline: does a 'dry' day sit lower when its weeks are wet?
for key in SERIES:
    D = RES[key]["D"]; g = D.dropna(subset=["dev_dry"]); dry = (g.rain_day == 0) & (g.snow_day == 0)
    rb = (g.rain_day - g.rain_day_f)
    q = g[dry].groupby(pd.cut(rb[dry], [-0.01, 0.2, 0.4, 1.0])).dev_dry.agg(["mean", "size"])
    print(key, "dry-day deviation from dry baseline, by share of rainy neighbours:", {str(k): (round(100 * v["mean"], 2), int(v["size"])) for k, v in q.iterrows()})
