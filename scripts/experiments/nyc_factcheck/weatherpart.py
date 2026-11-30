"""Part 3 tests of two hedge-test constructions, on the committed panel:
 (1) the 'share of the weather-driven part' metric (he_weather): reproduce it for evening subway, then a placebo where the
     TRUE effect is a pure yes/no rain effect, to see whether the nested rain-amount contract still scores far higher;
 (2) the premium: doc definition (two-sided local mean) against a premium known in advance, with a clean dry-day baseline."""
import numpy as np, pandas as pd, runpy, io, contextlib
SP = str(__import__("pathlib").Path(__file__).resolve().parent) + "/"
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(SP + "recompute.py")
P, W, RES, neighbours, hol, pand, SERIES, E, H = (ns[k] for k in ("P", "W", "RES", "neighbours", "hol", "pand", "SERIES", "E", "H"))
yr, ym = ns["yr"], ns["ym"]
rng = np.random.default_rng(7)
pr = P.prcp; sn = P.snow.fillna(0); tx = P.tmax
snowd = (sn >= 0.1).astype(float)
T = {}
for lo, hi in [(0.01, 0.10), (0.10, 0.25), (0.25, 0.50), (0.50, 1.00), (1.00, np.inf)]: T[f"rain {lo}"] = ((pr >= lo) & (pr < hi)).astype(float) * (1 - snowd)
for lo, hi in [(0.1, 1.0), (1.0, 3.0), (3.0, 6.0), (6.0, np.inf)]: T[f"snow {lo}"] = ((sn >= lo) & (sn < hi)).astype(float)
for lo, hi in [(-np.inf, 32), (32, 40), (40, 50), (50, 60), (60, 70), (80, 90), (90, np.inf)]: T[f"tmax {lo}"] = ((tx >= lo) & (tx < hi)).astype(float)
T["wet"] = (pr >= 0.01).astype(float)
T = pd.DataFrame(T).where(pr.notna() & tx.notna())
amount = [c for c in T if c.startswith("rain") or c.startswith("snow")]; full = amount + [c for c in T if c.startswith("tmax")]

def loyo(d, X, folds):
    pred = np.full(len(d), np.nan)
    for f in np.unique(folds):
        te = folds == f
        b = np.linalg.lstsq(np.column_stack([np.ones((~te).sum()), X[~te]]), d[~te], rcond=None)[0]
        pred[te] = X[te] @ b[1:]
    return pred
he = lambda t, h: 1 - np.var(t - h) / np.var(t)

def design(y, ok):
    ok = ok & T.notna().all(axis=1)
    s, n, _, _ = neighbours(y, ok); dev = (y / (s / n) - 1).where(ok & (n >= 4))
    F = pd.DataFrame(index=P.index)
    for c in T:
        sx, _, _, _ = neighbours(T[c], ok); F[c] = T[c] - sx / n
    g = F.assign(dev=dev, yr=yr, ym=ym).dropna()
    return g
def scores(g, dev=None):
    d = g.dev.to_numpy() if dev is None else dev
    w = loyo(d, g[full].to_numpy(), g.yr.to_numpy()); ha = loyo(d, g[amount].to_numpy(), g.yr.to_numpy()); hy = loyo(d, g[["wet"]].to_numpy(), g.yr.to_numpy())
    return dict(W=he(d, w), he_yes=he(d, hy), he_amt=he(d, ha), share_yes=he(w, hy), share_amt=he(w, ha), var_w_over_var_d=np.var(w) / np.var(d))

print("=== 1a. reproduce the metric, evening subway, all days (CSV: W 0.157, yes/no HE 0.051, amount HE 0.128, share yes/no 0.270, share amount 0.809)")
y = P.subway_eve_dining.where(P.subway_eve_dining > 0); ok = y.notna() & ~pand & ~hol
g = design(y, ok); print({k: round(v, 3) for k, v in scores(g).items()}, "n =", len(g))
print("=== 1b. same series on the OpenTable window (2021-07 to 2023, three folds)")
gw = g[(g.index >= "2021-07-01") & (g.index <= "2023-12-31")]; print({k: round(v, 3) for k, v in scores(gw).items()}, "n =", len(gw))
r = H[(H.series == "ot_diners") & (H["sample"] == "all")]
print("    OpenTable all channels, from the CSV: W 0.107, yes/no HE 0.063, amount HE 0.071, share yes/no 0.237, share amount 0.694")

print("=== 1c. placebo on the OpenTable-window weather design (days of the evening-subway sample in that window, three year folds):")
print("    outcome = TRUE yes/no effect of -4.7% on any wet day + white noise with sd 10.8% (so a rain-amount contract has NO true advantage)")
X = gw; n = len(X); wetf = X.wet.to_numpy()
res = []
for _ in range(400):
    d = -0.047 * wetf + rng.normal(0, 0.108, n)
    res.append(scores(X, d))
R = pd.DataFrame(res)
print("    mean over 400 draws:", {k: round(v, 3) for k, v in R.mean().items()})
print("    5th-95th pct: share_yes", np.round(np.percentile(R.share_yes, [5, 50, 95]), 3), " share_amt", np.round(np.percentile(R.share_amt, [5, 50, 95]), 3))
print(f"    share of draws where the amount contract 'tracks more of the weather-driven part' than the true yes/no payout: {(R.share_amt > R.share_yes).mean():.2f}; "
      f"share where its HE on the real series is higher: {(R.he_amt > R.he_yes).mean():.2f}")
print("    outcome = pure noise (no weather effect at all)")
res = [scores(X, rng.normal(0, 0.108, n)) for _ in range(400)]; R0 = pd.DataFrame(res)
print("    mean over 400 draws:", {k: round(v, 3) for k, v in R0.mean().items()})

print("\n=== 2. Premium and baseline look-ahead, yes/no payout, leave one year out")
print("V0 doc definition | V1 doc target, premium = other-years wet frequency of the calendar month | V3 target = deviation from DRY same-weekday neighbours (two-sided), premium as V1 | V2 target = deviation from previous 4 weeks only, premium as V1")
def he_var(key, variant):
    D = RES[key]["D"]; y = D.y; ok = D.ok
    if variant == "V2":
        s, n, _, _ = neighbours(y, ok, side="past"); dev = (y / (s / n) - 1).where(ok & (n >= 3))
    elif variant == "V3":
        dry = (W.rain_day == 0) & (W.snow_day == 0); s, n, _, _ = neighbours(y, ok, dry=dry); dev = (y / (s / n) - 1).where(ok & (n >= 1))
    else: dev = D.dev
    g = pd.DataFrame({"dev": dev, "wet": W.wet, "wet_f": D.wet_f, "yr": yr, "mo": P.index.month}).dropna()
    d = g.dev.to_numpy(); years = g.yr.to_numpy(); pred = np.full(len(g), np.nan)
    for yv in np.unique(years):
        te = years == yv; tr = g[~te]
        if variant == "V0": xtr, xte = tr.wet_f.to_numpy(), g.wet_f.to_numpy()[te]
        else:
            prem = tr.groupby("mo").wet.mean().reindex(range(1, 13)).fillna(tr.wet.mean())
            xtr = (tr.wet - tr.mo.map(prem)).to_numpy(); xte = (g.wet[te] - g.mo[te].map(prem)).to_numpy()
        b = np.linalg.lstsq(np.column_stack([np.ones(len(xtr)), xtr]), tr.dev.to_numpy(), rcond=None)[0]; pred[te] = b[1] * xte
    return he(d, pred), len(g)
for key in SERIES:
    print(key, " | ".join(f"{v} {he_var(key, v)[0]:.4f} (n={he_var(key, v)[1]})" for v in ("V0", "V1", "V3", "V2")))
