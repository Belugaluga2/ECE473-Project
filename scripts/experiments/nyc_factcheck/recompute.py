"""Part 2: independent recomputation from the committed day-level panel (open-licence series only).
Own code: pandas/numpy only. Inference: (i) own Newey-West (Bartlett, 28 lags, calendar time, gaps = 0) and
(ii) a calendar-month block bootstrap that refits everything. Reads the repo, writes nothing to it."""
import sys
import numpy as np, pandas as pd
from datetime import date, timedelta
REPO = str(__import__("pathlib").Path(__file__).resolve().parents[3]); PR = f"{REPO}/data/processed/"
P = pd.read_csv(PR + "nyc_daily_weather_activity_panel.csv", parse_dates=["date"]).set_index("date")
P = P.asfreq("D")
E = pd.read_csv(PR + "nyc_effects.csv"); H = pd.read_csv(PR + "nyc_hedge_daily.csv")
SERIES = ["subway_eve_dining", "bb_peds", "ferry", "subway", "bike_bridges"]
rng = np.random.default_rng(20261129)

# ---------------- independent holiday list (doc 37, Method, "Holidays") to check the committed flag
def nth_wd(y, m, wd, n):
    d = date(y, m, 1); d += timedelta((wd - d.weekday()) % 7); return d + timedelta(7 * (n - 1))
def last_wd(y, m, wd):
    d = date(y + (m == 12), m % 12 + 1, 1) - timedelta(1)
    return d - timedelta((d.weekday() - wd) % 7)
def easter(y):   # anonymous Gregorian algorithm (Meeus/Jones/Butcher)
    a = y % 19; b, c = divmod(y, 100); d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; mo = (h + l - 7 * m + 114) // 31; da = (h + l - 7 * m + 114) % 31 + 1
    return date(y, mo, da)
def my_holidays(y0, y1):
    S = set()
    for y in range(y0, y1 + 1):
        fed = [date(y, 1, 1), date(y, 7, 4), date(y, 11, 11), date(y, 12, 25)] + ([date(y, 6, 19)] if y >= 2021 else [])
        for d in fed:
            S.add(d)
            if d.weekday() == 5: S.add(d - timedelta(1))
            if d.weekday() == 6: S.add(d + timedelta(1))
        S |= {nth_wd(y, 1, 0, 3), nth_wd(y, 2, 0, 3), nth_wd(y, 10, 0, 2)}                       # MLK, Presidents, Columbus
        S |= {date(y, 1, 2), date(y, 2, 14), date(y, 3, 17), date(y, 10, 31), easter(y), easter(y) - timedelta(2)}
        S |= {nth_wd(y, 5, 6, 2), nth_wd(y, 6, 6, 3), nth_wd(y, 11, 6, 1), nth_wd(y, 2, 6, 1 if y <= 2021 else 2)}
        for mon in (last_wd(y, 5, 0), nth_wd(y, 9, 0, 1)): S |= {mon, mon - timedelta(1), mon - timedelta(2)}
        tg = nth_wd(y, 11, 3, 4); S |= {tg + timedelta(k) for k in range(-1, 4)}
        S |= {date(y, 12, k) for k in range(24, 32)}
    return S
hs = my_holidays(2012, 2027)
myhol = pd.Series([d.date() in hs for d in P.index], index=P.index)
print(f"holiday flag: panel {int(P.holiday.sum())} days, my list {int(myhol.sum())}, disagreements {(myhol != P.holiday.astype(bool)).sum()}")
hol = P.holiday.astype(bool)

# ---------------- weather terms
pr = P.prcp; sn = P.snow.fillna(0)
snow_day = ((sn >= 0.1).astype(float)).where(pr.notna())
wet = (pr >= 0.01).astype(float).where(pr.notna())
rain_day = wet * (1 - snow_day)
bins3 = {"r_lt01": (0.01, 0.10), "r_01_05": (0.10, 0.50), "r_05p": (0.50, np.inf)}
W = pd.DataFrame({"rain_day": rain_day, "snow_day": snow_day, "wet": wet})
for k, (lo, hi) in bins3.items(): W[k] = ((pr >= lo) & (pr < hi)).astype(float).where(pr.notna()) * (1 - snow_day)
okh = P.hr_n >= 20
W["rain_bh"] = (rain_day * (P.rain_bh >= 0.01)).where(okh); W["rain_off"] = (rain_day * (P.rain_bh < 0.01)).where(okh)
pand = (P.index >= "2020-03-01") & (P.index <= "2021-06-30")
dow = pd.Series(P.index.day_of_week, index=P.index); ym = pd.Series(P.index.year * 100 + P.index.month, index=P.index); yr = pd.Series(P.index.year, index=P.index)

def neighbours(v, ok, weeks=4, side="both", dry=None):
    """sum and count of v over the same weekday in the `weeks` weeks before/after, usable days only (optionally dry only)."""
    use = ok if dry is None else (ok & dry)
    z = v.where(use, 0.0); c = use.astype(float)
    s = pd.Series(0.0, index=v.index); n = pd.Series(0.0, index=v.index); nb = pd.Series(0.0, index=v.index); na = pd.Series(0.0, index=v.index)
    for j in range(1, weeks + 1):
        if side in ("both", "past"):
            s += z.shift(7 * j).fillna(0); n += c.shift(7 * j).fillna(0); nb += c.shift(7 * j).fillna(0)
        if side in ("both", "future"):
            s += z.shift(-7 * j).fillna(0); n += c.shift(-7 * j).fillna(0); na += c.shift(-7 * j).fillna(0)
    return s, n, nb, na

def nw_ols(y, X, pos, n_cal, lags=28):
    A = np.column_stack([np.ones(len(y)), X]); XtXi = np.linalg.inv(A.T @ A); b = XtXi @ A.T @ y; e = y - A @ b
    S = np.zeros((n_cal, A.shape[1])); S[pos] = A * e[:, None]
    meat = S.T @ S
    for l in range(1, lags + 1):
        G = S[l:].T @ S[:-l]; meat += (1 - l / (lags + 1)) * (G + G.T)
    V = XtXi @ meat @ XtXi * len(y) / (len(y) - A.shape[1])
    return b, np.sqrt(np.diag(V))

def block_boot(df, stat, n_boot=1000):
    """resample whole calendar months with replacement; stat(df) -> array."""
    groups = [g for _, g in df.groupby("ym")]
    out = []
    for _ in range(n_boot):
        idx = rng.integers(0, len(groups), len(groups))
        out.append(stat(pd.concat([groups[i] for i in idx])))
    return np.array(out)

def prep(key, weeks=4, min_nb=4, balanced=False):
    y = P[key].where(P[key] > 0)
    ok = y.notna() & ~pand & ~hol & W[["rain_day", "snow_day"]].notna().all(axis=1)
    s, n, nb, na = neighbours(y, ok, weeks)
    dev = (y / (s / n) - 1).where(ok & (n >= min_nb))
    if balanced: dev = dev.where((nb >= 2) & (na >= 2))
    D = pd.DataFrame({"dev": dev, "ym": ym, "yr": yr, "dow": dow, "y": y})
    for c in W.columns:
        okc = ok & W[c].notna()
        sx, nx, _, _ = neighbours(W[c], ok)      # same neighbours as the outcome
        D[c + "_f"] = W[c] - sx / n
        D[c] = W[c]
    # dry-neighbour baseline (my alternative): baseline from same-weekday days with no rain and no snow
    dry = (W.rain_day == 0) & (W.snow_day == 0)
    sd, nd, _, _ = neighbours(y, ok, weeks, dry=dry)
    D["dev_dry"] = (y / (sd / nd) - 1).where(ok & (nd >= 3))
    D["dev_dry1"] = (y / (sd / nd) - 1).where(ok & (nd >= 1))
    D["ok"] = ok
    return D

def effect_A(D, terms, sub=None):
    d = D.dropna(subset=["dev"] + [t + "_f" for t in terms])
    if sub is not None: d = d[sub.reindex(d.index)]
    pos = P.index.get_indexer(d.index)
    b, se = nw_ols(d.dev.to_numpy(), d[[t + "_f" for t in terms]].to_numpy(), pos, len(P))
    return b[1:] * 100, se[1:] * 100, len(d), [int((d[t] > 0).sum()) for t in terms], d

def he_loyo(d, x, years):
    pred = np.full(len(d), np.nan)
    for yv in np.unique(years):
        te = years == yv
        A = np.column_stack([np.ones((~te).sum()), x[~te]]); b = np.linalg.lstsq(A, d[~te], rcond=None)[0]
        pred[te] = x[te] @ b[1:]
    return 1 - np.var(d - pred) / np.var(d), pred

rows = []
def csv_eff(key, model, smp, term):
    r = E[(E.series == key) & (E.model == model) & (E["sample"] == smp) & (E.term == term) & (E.role == "effect")].iloc[0]
    return r.pct, r.pct_lo, r.pct_hi, int(r.n_obs), int(r.n_term_days)

print("\n=== A. my code, same specification as the doc (local same-weekday baseline, weather filtered the same way); own Newey-West 28 lags")
print("series | stat | doc pct [lo, hi] (n_obs, n_term) | mine pct [lo, hi] (n_obs, n_term) | diff")
RES = {}
for key in SERIES:
    D = prep(key)
    b, se, n, cnt, d = effect_A(D, ["rain_day", "snow_day"])
    c = csv_eff(key, "occurrence", "all", "rain_day")
    print(f"{key} | any rain | {c[0]:.2f} [{c[1]:.2f}, {c[2]:.2f}] ({c[3]}, {c[4]}) | {b[0]:.2f} [{b[0]-1.96*se[0]:.2f}, {b[0]+1.96*se[0]:.2f}] ({n}, {cnt[0]}) | {b[0]-c[0]:+.3f}")
    cs = csv_eff(key, "occurrence", "all", "snow_day")
    print(f"{key} | snow day | {cs[0]:.2f} [{cs[1]:.2f}, {cs[2]:.2f}] ({cs[3]}, {cs[4]}) | {b[1]:.2f} [{b[1]-1.96*se[1]:.2f}, {b[1]+1.96*se[1]:.2f}] ({n}, {cnt[1]}) | {b[1]-cs[0]:+.3f}")
    b3, se3, n3, cnt3, _ = effect_A(D, ["r_lt01", "r_01_05", "r_05p", "snow_day"])
    c3 = csv_eff(key, "amount3", "all", "rain3 0.5+ in")
    print(f"{key} | 0.5 in+  | {c3[0]:.2f} [{c3[1]:.2f}, {c3[2]:.2f}] ({c3[3]}, {c3[4]}) | {b3[2]:.2f} [{b3[2]-1.96*se3[2]:.2f}, {b3[2]+1.96*se3[2]:.2f}] ({n3}, {cnt3[2]}) | {b3[2]-c3[0]:+.3f}")
    c1 = csv_eff(key, "amount3", "all", "rain3 0.01 to 0.1 in")
    print(f"{key} | <0.1 in  | {c1[0]:.2f} [{c1[1]:.2f}, {c1[2]:.2f}] ({c1[3]}, {c1[4]}) | {b3[0]:.2f} [{b3[0]-1.96*se3[0]:.2f}, {b3[0]+1.96*se3[0]:.2f}] ({n3}, {cnt3[0]}) | {b3[0]-c1[0]:+.3f}")
    # block bootstrap interval for the same estimator (refit)
    def st(g):
        A = np.column_stack([np.ones(len(g)), g.rain_day_f, g.snow_day_f]); return np.linalg.lstsq(A, g.dev.to_numpy(), rcond=None)[0][1] * 100
    bb = block_boot(d, st, 500)
    print(f"{key} | any rain, month-block bootstrap 95%: [{np.percentile(bb, 2.5):.2f}, {np.percentile(bb, 97.5):.2f}]")
    RES[key] = dict(D=D, d=d, rain=b[0])

print("\n=== B. my alternative estimator: baseline from DRY same-weekday neighbours only (no rain/snow day in the baseline), difference of means, month-block bootstrap")
for col, lab in (("dev_dry1", "B1: at least 1 dry neighbour (keeps nearly every day)"), ("dev_dry", "B3: at least 3 dry neighbours (drops days in wet spells)")):
    print(lab)
    for key in SERIES:
        D = RES[key]["D"]; g = D.dropna(subset=[col])
        def st(g):
            dry = (g.rain_day == 0) & (g.snow_day == 0)
            m0 = g[col][dry].mean()
            return np.array([g[col][g.rain_day == 1].mean() - m0, g[col][g.r_05p == 1].mean() - m0, g[col][g.r_lt01 == 1].mean() - m0, m0]) * 100
        v = st(g); bb = block_boot(g, st, 500); lo, hi = np.percentile(bb, [2.5, 97.5], axis=0)
        c = csv_eff(key, "occurrence", "all", "rain_day"); c3 = csv_eff(key, "amount3", "all", "rain3 0.5+ in"); c1 = csv_eff(key, "amount3", "all", "rain3 0.01 to 0.1 in")
        inside = lambda x, cc: "inside" if cc[1] <= x <= cc[2] else "OUTSIDE"
        print(f"  {key} | n={len(g)} rain={int((g.rain_day==1).sum())} | any rain {v[0]:.2f} [{lo[0]:.2f}, {hi[0]:.2f}] vs doc {c[0]:.2f} [{c[1]:.2f}, {c[2]:.2f}] {inside(v[0], c)} | 0.5in+ {v[1]:.2f} [{lo[1]:.2f}, {hi[1]:.2f}] vs doc {c3[0]:.2f} [{c3[1]:.2f}, {c3[2]:.2f}] {inside(v[1], c3)} | <0.1in {v[2]:.2f} [{lo[2]:.2f}, {hi[2]:.2f}] vs doc {c1[0]:.2f} | dry-day mean dev {v[3]:.2f}")

print("\n=== C. hedge effectiveness of the yes/no rain-day payout, leave one calendar year out (my code)")
print("series | doc HE [90%] (n, folds) | mine HE (n, folds) | mine 90% fixed-hedge month bootstrap | mine 90% with hedge REFIT inside the bootstrap")
for key in SERIES:
    D = RES[key]["D"]
    g = D.dropna(subset=["dev", "wet_f"]).copy()
    g = g[P.tmax.reindex(g.index).notna()]
    d = g.dev.to_numpy(); x = g[["wet_f"]].to_numpy(); years = g.yr.to_numpy()
    hev, pred = he_loyo(d, x, years)
    g["pred"] = pred
    def st_fixed(q): return 1 - np.var(q.dev - q.pred) / np.var(q.dev)
    def st_refit(q): return he_loyo(q.dev.to_numpy(), q[["wet_f"]].to_numpy(), q.yr.to_numpy())[0]
    b1 = block_boot(g, st_fixed, 1000); b2 = block_boot(g, st_refit, 300)
    r = H[(H.series == key) & (H["sample"] == "all") & (H.contract == "daily rain yes/no")].iloc[0]
    print(f"{key} | {r.he_total:.4f} [{r.he_total_lo:.3f}, {r.he_total_hi:.3f}] ({r.n_days}, {r.folds}) | {hev:.4f} ({len(g)}, {len(np.unique(years))} years) | [{np.percentile(b1,5):.3f}, {np.percentile(b1,95):.3f}] | [{np.percentile(b2,5):.3f}, {np.percentile(b2,95):.3f}] | diff {hev - r.he_total:+.4f}")
    RES[key]["g"] = g

print("\n=== D. extra (a): simpler specification, no local baseline: log(activity) on rain day + snow day + day-of-week FE + month-by-year FE; SE clustered by month")
def fe_reg(g, terms):
    Xw = g[terms].to_numpy(float)
    Dd = pd.get_dummies(g.dow, drop_first=True).to_numpy(float); Dm = pd.get_dummies(g.ym).to_numpy(float)
    A = np.column_stack([Xw, Dd, Dm]); ly = np.log(g.y.to_numpy())
    b, *_ = np.linalg.lstsq(A, ly, rcond=None); e = ly - A @ b
    XtXi = np.linalg.pinv(A.T @ A)
    meat = np.zeros((A.shape[1], A.shape[1]))
    for _, ix in g.reset_index().groupby("ym").indices.items():
        s = A[ix].T @ e[ix]; meat += np.outer(s, s)
    G = g.ym.nunique(); V = XtXi @ meat @ XtXi * G / (G - 1)
    k = len(terms)
    return b[:k], np.sqrt(np.diag(V))[:k]
for key in SERIES:
    D = RES[key]["D"]; g = D[D.ok].dropna(subset=["y", "rain_day", "snow_day"])
    b, se = fe_reg(g, ["rain_day", "snow_day"])
    b3, se3 = fe_reg(g, ["r_lt01", "r_01_05", "r_05p", "snow_day"])
    pc = lambda v: 100 * (np.exp(v) - 1)
    c = csv_eff(key, "occurrence", "all", "rain_day"); c3 = csv_eff(key, "amount3", "all", "rain3 0.5+ in")
    print(f"{key} | n={len(g)} | any rain {pc(b[0]):.2f}% [{pc(b[0]-1.96*se[0]):.2f}, {pc(b[0]+1.96*se[0]):.2f}] vs doc {c[0]:.2f} [{c[1]:.2f}, {c[2]:.2f}] | 0.5in+ {pc(b3[2]):.2f}% [{pc(b3[2]-1.96*se3[2]):.2f}, {pc(b3[2]+1.96*se3[2]):.2f}] vs doc {c3[0]:.2f} | <0.1in {pc(b3[0]):.2f}% [{pc(b3[0]-1.96*se3[0]):.2f}, {pc(b3[0]+1.96*se3[0]):.2f}]")

print("\n=== E. extra (b): weekend against weekday, any-rain effect, my code (spec A), with the CSV rows the doc does not print")
for key in SERIES:
    D = RES[key]["D"]
    out = []
    for nm, sub in (("weekday", dow < 5), ("weekend", dow >= 5)):
        b, se, n, cnt, _ = effect_A(D, ["rain_day", "snow_day"], sub)
        c = csv_eff(key, "occurrence", nm, "rain_day")
        out.append(f"{nm}: mine {b[0]:.2f} [{b[0]-1.96*se[0]:.2f}, {b[0]+1.96*se[0]:.2f}] (n={n}, rain={cnt[0]}); CSV {c[0]:.2f} [{c[1]:.2f}, {c[2]:.2f}]")
    print(key, "|", " | ".join(out))
