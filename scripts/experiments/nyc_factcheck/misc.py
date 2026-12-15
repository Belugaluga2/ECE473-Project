"""Small follow-ups: (1) does holding the hedge fixed narrow the HE interval for a 9-parameter contract on a 3-year sample;
(2) what the 'rain days' count in block B6 is; (3) count of numeric tokens checked in the doc tables."""
import numpy as np, pandas as pd, runpy, io, contextlib, re
SP = str(__import__("pathlib").Path(__file__).resolve().parent) + "/"
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(SP + "weatherpart.py")
g, gw, loyo, he, amount, full, P, E = (ns[k] for k in ("g", "gw", "loyo", "he", "amount", "full", "P", "E"))
rng = np.random.default_rng(11)
def boot(G, cols, refit, n=400):
    d = G.dev.to_numpy(); pred = loyo(d, G[cols].to_numpy(), G.yr.to_numpy()); G = G.assign(pred=pred)
    groups = [x for _, x in G.groupby("ym")]; out = []
    for _ in range(n):
        q = pd.concat([groups[i] for i in rng.integers(0, len(groups), len(groups))])
        if refit: out.append(he(q.dev.to_numpy(), loyo(q.dev.to_numpy(), q[cols].to_numpy(), q.yr.to_numpy())))
        else: out.append(he(q.dev.to_numpy(), q.pred.to_numpy()))
    return he(d, pred), np.percentile(out, [5, 95])
print("evening subway on the OpenTable window (818 days, 3 year folds)")
for nm, cols in (("yes/no (1 parameter)", ["wet"]), ("rain amount (9 parameters)", amount), ("full weather model (16 parameters)", full)):
    p, f = boot(gw, cols, False); _, r = boot(gw, cols, True, 300)
    print(f"  {nm}: HE {p:.3f}; 90% hedge fixed [{f[0]:.3f}, {f[1]:.3f}] width {f[1]-f[0]:.3f}; 90% hedge refit in each resample [{r[0]:.3f}, {r[1]:.3f}] width {r[1]-r[0]:.3f}")

# B6 count: evening subway, lags model
T = ns["T"]; hol = ns["hol"]; pand = ns["pand"]; W = ns["W"]
y = P.subway_eve_dining.where(P.subway_eve_dining > 0)
rd = W.rain_day
anom = P.tmax - P.tmax_norm
X = pd.DataFrame({"r0": rd, "r1": rd.shift(1), "r2": rd.shift(2), "r3": rd.shift(3), "s0": W.snow_day, "s1": W.snow_day.shift(1), "s2": W.snow_day.shift(2), "s3": W.snow_day.shift(3), "lead": rd.shift(-1), "an": anom})
ok = y.notna() & ~pand & ~hol & X.notna().all(axis=1)
s, n, _, _ = ns["neighbours"](y, ok); use = ok & (n >= 4)
cnt = {c: int((X[c][use] > 0).sum()) for c in ("r0", "r1", "r2", "r3")}
in_s = use.astype(int)
all3 = int(((rd == 1) & use & (in_s.shift(-1) == 1) & (in_s.shift(-2) == 1) & (in_s.shift(-3) == 1)).sum())
print(f"B6, evening subway: sample days that are rain days {cnt['r0']}, 1/2/3 days after a rain day {cnt['r1']}/{cnt['r2']}/{cnt['r3']}; min = {min(cnt.values())} (doc and CSV: 577); rain days in sample whose next three days are all in the sample: {all3}")
