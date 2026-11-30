"""Part 2/3 extras from the committed panel and CSVs: timing block, look-ahead variants of the hedge test,
short-window fragility, timing-vs-amount confound, the 'weather-driven part' metric, weather-only checks on the OpenTable samples."""
import numpy as np, pandas as pd, runpy, io, contextlib
SP = str(__import__("pathlib").Path(__file__).resolve().parent) + "/"
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(SP + "recompute.py")
P, W, RES, neighbours, hol, pand, SERIES, E, H = (ns[k] for k in ("P", "W", "RES", "neighbours", "hol", "pand", "SERIES", "E", "H"))
effect_A, he_loyo, block_boot, nw_ols, prep = (ns[k] for k in ("effect_A", "he_loyo", "block_boot", "nw_ols", "prep"))
dow, ym, yr = ns["dow"], ns["ym"], ns["yr"]
TM = pd.read_csv(str(__import__("pathlib").Path(__file__).resolve().parents[3]) + "/data/processed/nyc_rain_timing.csv")

print("=== 1. Block C from the panel (rain_dinner, hourly total and wet-hour count are not in the committed panel)")
d = P[(P.hr_n >= 20) & P.prcp.notna()]
pay = d.prcp >= 0.01; payt = pay | d.prcp_trace.astype(bool)
bh = d.rain_bh >= 0.01
print(f"days {len(d)} (doc 4,981); payout days {pay.sum()} = {pay.mean():.3f} (doc 1,749, 35%); no rain 11-22 on payout days {(d.rain_bh[pay] < 0.01).mean():.4f} (doc 35%, CSV 0.3545); "
      f"under 1 mm 18-01 {(d.rain_eve[pay] < 0.04).mean():.4f} (doc 63%); days with rain 11-22: {bh.sum()} (doc 1,130); of those not paid: {(~pay[bh]).sum()} day(s)")
print(f"old rule: payout days {payt.sum()} (doc 2,194); no rain 11-22 {(d.rain_bh[payt] < 0.01).mean():.3f} (doc 48%); under 1mm 18-01 {(d.rain_eve[payt] < 0.04).mean():.3f} (doc 70%)")
for thr in (0.10, 0.25, 0.50):
    p = d.prcp >= thr; print(f"  {thr:.2f} in: payout days {p.sum()}, no rain 11-22 {(d.rain_bh[p] < 0.01).mean():.3f}, bh days missed {(~p[bh]).mean():.3f}")
ms = d.index.month.isin([5, 6, 7, 8, 9]); print(f"May-Sep listed rule: no rain 11-22 {(d.rain_bh[pay & ms] < 0.01).mean():.3f} (doc36 34%), under 1mm 18-01 {(d.rain_eve[pay & ms] < 0.04).mean():.3f} (doc36 60%); old rule 18-01 {(d.rain_eve[payt & ms] < 0.04).mean():.3f} (doc 68%)")
# sensitivity of "no rain 11-22" to the 0.01 threshold and to the rounding of the panel
print(f"  share of payout days by daily amount: <0.1in {((d.prcp[pay] < 0.1)).mean():.3f}; mean daily rain on payout days with rain 11-22: {d.prcp[pay & bh].mean():.3f} in, with none 11-22: {d.prcp[pay & ~bh].mean():.3f} in; medians {d.prcp[pay & bh].median():.2f} / {d.prcp[pay & ~bh].median():.2f}")

print("\n=== 2. Fold sizes (block I): Brooklyn Bridge usable days per year")
g = RES["bb_peds"]["g"]; print(g.groupby("yr").size().to_dict(), "(doc: 72 in 2017, 196 in 2018, 321 in 2019)")

print("\n=== 3. Look-ahead in the hedge test. HE of the yes/no rain payout, leave one year out, three definitions")
print("V0 = doc: target = deviation from two-sided baseline; payout net of its own two-sided local mean")
print("V1 = same target; payout net of a premium known in advance (wet frequency of that calendar month in the OTHER years)")
print("V2 = ex-ante target too: deviation from the same weekday in the previous 4 weeks only (>=3 usable); premium as V1")
def he_variant(key, variant):
    D = RES[key]["D"]; y = D.y; ok = D.ok
    if variant == "V2":
        s, n, _, _ = neighbours(y, ok, side="past"); dev = (y / (s / n) - 1).where(ok & (n >= 3))
    else:
        dev = D.dev
    g = pd.DataFrame({"dev": dev, "wet": W.wet, "wet_f": D.wet_f, "yr": yr, "mo": P.index.month, "ym": ym}).dropna()
    d = g.dev.to_numpy(); years = g.yr.to_numpy(); pred = np.full(len(g), np.nan)
    for yv in np.unique(years):
        te = years == yv; tr = g[~te]
        if variant == "V0":
            xtr, xte = tr.wet_f.to_numpy(), g.wet_f.to_numpy()[te]
        else:
            prem = tr.groupby("mo").wet.mean().reindex(range(1, 13)).fillna(tr.wet.mean())
            xtr = (tr.wet - tr.mo.map(prem)).to_numpy(); xte = (g.wet[te] - g.mo[te].map(prem)).to_numpy()
        A = np.column_stack([np.ones(len(xtr)), xtr]); b = np.linalg.lstsq(A, tr.dev.to_numpy(), rcond=None)[0]
        pred[te] = b[1] * xte
    return 1 - np.var(d - pred) / np.var(d), len(g), 100 * np.std(d)
for key in SERIES:
    out = [he_variant(key, v) for v in ("V0", "V1", "V2")]
    print(f"{key}: V0 HE {out[0][0]:.4f} (sd of target {out[0][2]:.1f}%) | V1 HE {out[1][0]:.4f} | V2 HE {out[2][0]:.4f} (n={out[2][1]}, sd of target {out[2][2]:.1f}%)")

print("\n=== 4. What a three-year, ~700-day sample does (the OpenTable situation), using evening subway entries on the OpenTable window 2021-07-01 to 2023-12-31")
D = RES["subway_eve_dining"]["D"]
win = (D.index >= "2021-07-01") & (D.index <= "2023-12-31")
b, se, n, cnt, dd = effect_A(D[win], ["rain_day", "snow_day"])
print(f"evening subway, OT window: any rain {b[0]:.2f} [{b[0]-1.96*se[0]:.2f}, {b[0]+1.96*se[0]:.2f}] n={n} rain days={cnt[0]}; snow day {b[1]:.2f} [{b[1]-1.96*se[1]:.2f}, {b[1]+1.96*se[1]:.2f}] ({cnt[1]} days)")
g = D[win].dropna(subset=["dev", "wet_f"]).copy()
hev, pred = he_loyo(g.dev.to_numpy(), g[["wet_f"]].to_numpy(), g.yr.to_numpy()); g["pred"] = pred
b1 = block_boot(g, lambda q: 1 - np.var(q.dev - q.pred) / np.var(q.dev), 1000)
b2 = block_boot(g, lambda q: he_loyo(q.dev.to_numpy(), q[["wet_f"]].to_numpy(), q.yr.to_numpy())[0], 500)
print(f"  HE yes/no, 3 folds: {hev:.4f}; 90% fixed hedge [{np.percentile(b1,5):.3f}, {np.percentile(b1,95):.3f}]; 90% hedge refit [{np.percentile(b2,5):.3f}, {np.percentile(b2,95):.3f}]")
print("  by calendar year, any-rain effect (spec A) and HE fitted on the other years:")
for key in SERIES:
    D = RES[key]["D"]; out = []
    g = RES[key]["g"]
    for yv in sorted(g.yr.unique()):
        sub = D[D.index.year == yv]
        try:
            b, se, n, cnt, _ = effect_A(sub, ["rain_day", "snow_day"]) if (sub.snow_day > 0).sum() >= 1 else effect_A(sub, ["rain_day"])
        except Exception: continue
        q = g[g.yr == yv]; hy = 1 - np.var(q.dev - q.pred) / np.var(q.dev)
        out.append(f"{yv}: {b[0]:.1f} (n={n}), HE {hy:.3f}")
    print("  ", key, "; ".join(out))

print("\n=== 5. Timing against amount. Rain days with rain 11:00-22:00 are also much wetter days")
r = W.rain_day == 1
okh = P.hr_n >= 20
inb = r & okh & (P.rain_bh >= 0.01); off = r & okh & (P.rain_bh < 0.01)
print(f"all rain days 2013-2026: with rain 11-22: n={inb.sum()}, mean daily total {P.prcp[inb].mean():.2f} in, median {P.prcp[inb].median():.2f}, share >=0.5in {(P.prcp[inb] >= 0.5).mean():.2f}, share <0.1in {(P.prcp[inb] < 0.1).mean():.2f}")
print(f"                           rain only outside:  n={off.sum()}, mean daily total {P.prcp[off].mean():.2f} in, median {P.prcp[off].median():.2f}, share >=0.5in {(P.prcp[off] >= 0.5).mean():.2f}, share <0.1in {(P.prcp[off] < 0.1).mean():.2f}")
ow = (P.index >= "2021-07-01") & (P.index <= "2023-12-31")
print(f"OpenTable window only:     with rain 11-22: n={(inb & ow).sum()}, mean {P.prcp[inb & ow].mean():.2f}, median {P.prcp[inb & ow].median():.2f}; outside only: n={(off & ow).sum()}, mean {P.prcp[off & ow].mean():.2f}, median {P.prcp[off & ow].median():.2f}")
print("timing split within amount bins (spec A, own NW): terms = amount bin x timing")
for key in SERIES:
    D = RES[key]["D"].copy(); y = D.y; ok = D.ok & okh
    terms = []
    for bn in ("r_lt01", "r_01_05", "r_05p"):
        for tn, m in (("in", P.rain_bh >= 0.01), ("off", P.rain_bh < 0.01)):
            c = f"{bn}_{tn}"; v = (W[bn] * m).where(okh); D[c] = v
            s, n, _, _ = neighbours(v, D.ok & okh); D[c + "_f"] = v - s / n
            terms.append(c)
    Dk = D.copy(); Dk["dev"] = Dk.dev.where(okh)
    # filter with the timing-usable neighbour set, as the team does (ok includes finite X)
    s, n, _, _ = neighbours(y, ok); Dk["dev"] = (y / (s / n) - 1).where(ok & (n >= 4))
    v = W.snow_day.where(okh); s2, n2, _, _ = neighbours(v, ok); Dk["snow_day_f"] = v - s2 / n2
    for c in terms:
        s3, n3, _, _ = neighbours(Dk[c], ok); Dk[c + "_f"] = Dk[c] - s3 / n3
    b, se, nn, cnt, _ = effect_A(Dk, terms + ["snow_day"])
    print("  ", key, " | ".join(f"{t}: {b[i]:.1f}±{1.96*se[i]:.1f} (n={cnt[i]})" for i, t in enumerate(terms)))

print("\n=== 6. 'Share of the weather-driven part' against what the contract removes from the real series (from nyc_hedge_daily.csv)")
print("series/sample | full model score W | yes-no HE | yes-no HE / W | doc 'share of weather part' yes-no | amount HE | amount HE / W | doc share, amount")
for (s, smp) in (("ot_diners", "all"), ("ot_diners", "apr_oct"), ("ot_diners", "weekend"), ("ot_online_only", "all"), ("gmob_retail_rec", "all"), ("subway_eve_dining", "all"), ("bb_peds", "all"), ("ferry", "all"), ("subway", "all"), ("bike_bridges", "all")):
    a = H[(H.series == s) & (H["sample"] == smp) & (H.contract == "daily rain yes/no")].iloc[0]
    m = H[(H.series == s) & (H["sample"] == smp) & (H.contract.str.startswith("rain amount"))].iloc[0]
    print(f"{s}/{smp} | {a.weather_share_of_total:.3f} | {a.he_total:.3f} | {a.he_total/a.weather_share_of_total:.2f} | {a.he_weather:.3f} | {m.he_total:.3f} [{m.he_total_lo:.3f}, {m.he_total_hi:.3f}] | {m.he_total/a.weather_share_of_total:.2f} | {m.he_weather:.3f}")

print("\n=== 7. Weather-only checks on the OpenTable samples (OpenTable itself is not in the panel)")
nh = ~hol; r = (W.rain_day == 1); sdy = (W.snow_day == 1)
w1 = (P.index >= "2021-07-01") & (P.index <= "2023-12-31"); drop = (P.index >= "2022-12-04") & (P.index <= "2023-01-28")
print(f"OT all channels window: calendar days {w1.sum()}, non-holiday {(w1 & nh).sum()}, minus 4 Dec-28 Jan: {(w1 & nh & ~drop).sum()} (doc usable 722); rain days among those {(w1 & nh & ~drop & r).sum()} (doc 239); snow days {(w1 & nh & ~drop & sdy).sum()} (doc 11)")
sd_dates = P.index[w1 & nh & ~drop & sdy]; print("  snow days in window (non-holiday, not dropped):", [str(x.date()) + f" {P.snow[x]:.1f}in" for x in sd_dates])
fz = w1 & nh & ~drop & (P.tmax < 32.5); print("  freezing days (tmax<=32):", [str(x.date()) for x in P.index[fz]])
s1 = (P.index >= "2020-06-22") & (P.index <= "2020-09-29"); s2 = (P.index >= "2020-12-14") & (P.index <= "2021-02-11")
print(f"outdoor-only summer spell: calendar days {s1.sum()}, non-holiday {(s1 & nh).sum()} (doc usable 80), rain days non-holiday {(s1 & nh & r).sum()} (doc 29), with >=0.5in {(s1 & nh & r & (P.prcp >= 0.5)).sum()} (doc 10); winter spell non-holiday {(s2 & nh).sum()} (doc 30), rain {(s2 & nh & r).sum()} (doc 7), snow {(s2 & nh & sdy).sum()} (doc: 2 in sample)")
x = P[s1 & r][["prcp", "tmax", "rain_bh", "holiday"]].copy(); x["dow"] = x.index.day_name().str[:3]; x["week_of_spell"] = ((x.index - pd.Timestamp("2020-06-22")).days // 7) + 1
print(x.to_string())
print("  rain days by week of the 15-week summer spell:", x[~x.holiday.astype(bool)].groupby("week_of_spell").size().to_dict())
print(f"  share of rain days in first 4 weeks (one-sided future-only baseline): {(x.week_of_spell <= 4).mean():.2f}; last 4 weeks (past-only): {(x.week_of_spell >= 12).mean():.2f}")

print("\n=== 8. Multiple comparisons in nyc_effects.csv")
e = E[E.role == "effect"]
sig = (e.pct_lo > 0) | (e.pct_hi < 0)
print(f"effect rows {len(e)}; nominally significant at 5% {sig.sum()} ({sig.mean():.0%}); |t|<3 among significant {((e.t.abs() < 3) & sig).sum()}")
for s in ("ot_diners", "ot_outdoor_only", "ot_online_only", "card_food", "card_retail"):
    q = e[e.series == s]; sg = (q.pct_lo > 0) | (q.pct_hi < 0)
    bonf = 1.96 if len(q) == 0 else None
    from math import erf, sqrt
    # Bonferroni critical |t| for len(q) tests at 5%
    import statistics
    z = statistics.NormalDist().inv_cdf(1 - 0.025 / len(q))
    print(f"  {s}: {len(q)} estimated terms, {sg.sum()} significant at 5%, {(q.t.abs() > z).sum()} survive Bonferroni within the series (|t|>{z:.2f})")
key = [("ot_diners", "occurrence", "all", "rain_day"), ("ot_diners", "amount3", "all", "rain3 0.5+ in"), ("ot_diners", "amount", "all", "rain 1+ in"), ("ot_diners", "timing", "all", "rain_in_bh"),
       ("ot_diners", "occurrence", "all", "snow_day"), ("ot_diners", "cold", "nov_mar", "cold_day_le32"), ("ot_outdoor_only", "occurrence", "apr_oct", "rain_day"), ("ot_outdoor_only", "occurrence", "all", "rain_day"),
       ("ot_outdoor_only", "amount3", "apr_oct", "rain3 0.5+ in"), ("ot_outdoor_only", "full_abs", "apr_oct", "tmax 90+F"), ("ot_outdoor_only", "lags", "all", "rain_day lags 1-3"),
       ("card_food", "occurrence", "all", "snow_day"), ("card_food", "amount3", "weekend", "rain3 0.5+ in"), ("ot_diners", "full_abs", "apr_oct", "tmax 80 to 90F"), ("ot_online_only", "occurrence", "all", "snow_day")]
print("  t-statistics of quoted results (and the n_obs the 28-lag Newey-West rests on; b = lags/n; fixed-b 5% critical value from Kiefer-Vogelsang 2005, Bartlett: 1.96 + 2.9694b + 0.4160b^2 - 0.5324b^3)")
for s, m, smp, t in key:
    r_ = e[(e.series == s) & (e.model == m) & (e["sample"] == smp) & (e.term == t)].iloc[0]
    b_ = 28 / r_.n_obs; cv = 1.96 + 2.9694 * b_ + 0.4160 * b_**2 - 0.5324 * b_**3
    print(f"   {s}/{m}/{smp}/{t}: {r_.pct:.1f} [{r_.pct_lo:.1f}, {r_.pct_hi:.1f}] t={r_.t:.2f}, n_obs={int(r_.n_obs)}, treated days={int(r_.n_term_days)}, fixed-b cv={cv:.2f} -> interval [{r_.pct - cv*100*r_.se:.1f}, {r_.pct + cv*100*r_.se:.1f}]")

print("\n=== 9. Baseline edges: effect when the baseline must have at least 2 days on each side (drops days next to gaps and sample ends)")
for key_ in SERIES:
    Db = prep(key_, balanced=True); b, se, n, cnt, _ = effect_A(Db, ["rain_day", "snow_day"])
    print(f"  {key_}: any rain {b[0]:.2f} [{b[0]-1.96*se[0]:.2f}, {b[0]+1.96*se[0]:.2f}] n={n} (doc {RES[key_]['rain']:.2f}, n={len(RES[key_]['d'])})")
