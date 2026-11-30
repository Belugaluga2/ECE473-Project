"""How many OpenTable days the calendar rules alone would keep (holiday today, holiday on the base day 364 days x years back,
>=4 same-weekday baseline days inside the series window, base-year change window). The gap to the doc's usable-day
counts is what the script's `yoy > -97` rule ("closures dropped") or missing source days must explain. Weather-only; OpenTable is not committed."""
import numpy as np, pandas as pd, runpy, io, contextlib
SP = str(__import__("pathlib").Path(__file__).resolve().parent) + "/"
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(SP + "recompute.py")
P, W, hol, neighbours = ns["P"], ns["W"], ns["hol"], ns["neighbours"]
hs = ns["my_holidays"](2012, 2027)
idx = P.index
def usable(mask, base_years, drop=None):
    base = pd.Series([ (d - pd.Timedelta(days=364 * by)) for d, by in zip(idx, base_years)], index=idx)
    bh = pd.Series([b.date() in hs for b in base], index=idx)
    ok = pd.Series(mask, index=idx) & ~hol & ~bh & W.rain_day.notna()
    if drop is not None: ok &= ~pd.Series(drop, index=idx)
    one = pd.Series(1.0, index=idx)
    s, n, _, _ = neighbours(one, ok)
    return ok & (n >= 4)
yrs = idx.year
by_all = np.where(yrs <= 2022, yrs - 2019, 1)
for nm, a, b in (("summer 2020 outdoor-only spell", "2020-06-22", "2020-09-29"), ("winter 2020-21 outdoor-only spell", "2020-12-14", "2021-02-11")):
    m = (idx >= a) & (idx <= b); u = usable(m, by_all)
    print(f"{nm}: calendar rules keep {u.sum()} days; rain days {int(W.rain_day[u].sum())}; snow days {int(W.snow_day[u].sum())}; >=0.5in rain days {int(((P.prcp >= 0.5) & (W.rain_day == 1))[u].sum())}")
    if "winter" in nm:
        sd = idx[m & (W.snow_day == 1)]; print("   snow days in the spell:", [(str(d.date()), float(P.snow[d]), "kept by calendar rules" if u[d] else "dropped by calendar rules") for d in sd])
m = (idx >= "2021-07-01") & (idx <= "2023-12-31"); drop = (idx >= "2022-12-04") & (idx <= "2023-01-28")
u = usable(m, by_all, drop)
print(f"all channels 2021-07 to 2023: calendar rules keep {u.sum()} days (doc 722); rain days {int(W.rain_day[u].sum())} (doc 239); snow days {int(W.snow_day[u].sum())} (doc 11); >=0.5in {int(((P.prcp >= 0.5) & (W.rain_day == 1))[u].sum())} (doc 70); >=1in {int(((P.prcp >= 1.0) & (W.rain_day == 1))[u].sum())} (doc 27); <0.1in {int(((P.prcp < 0.1) & (W.rain_day == 1))[u].sum())} (doc 74)")
print("   per year:", u.groupby(idx.year).sum()[lambda s: s > 0].to_dict(), "(doc block I: 153 / 285 / 284)")
m = (idx >= "2024-01-01") & (idx <= "2025-05-24"); drop = (idx >= "2024-12-04") & (idx <= "2025-01-28")
u = usable(m, np.ones(len(idx), int), drop)
print(f"online-only 2024-01 to 2025-05-24: calendar rules keep {u.sum()} days (doc 388); rain days {int(W.rain_day[u].sum())} (doc 123); snow days {int(W.snow_day[u].sum())} (doc 9)")

# ---- more OpenTable all-channels counts from calendar rules + weather, and the amount x timing cross-tab in that exact sample
m = (idx >= "2021-07-01") & (idx <= "2023-12-31"); drop = (idx >= "2022-12-04") & (idx <= "2023-01-28")
u = usable(m, by_all, drop)
mon = pd.Series(idx.month, index=idx); dw = pd.Series(idx.dayofweek, index=idx); r = W.rain_day == 1
ao = mon.between(4, 10)
print("\nOpenTable all channels, counts from calendar rules (doc value in brackets):")
print(f"  Apr-Oct days {int((u & ao).sum())} [493], rain {int((u & ao & r).sum())} [177]; Nov-Mar {int((u & ~ao).sum())} [229], rain {int((u & ~ao & r).sum())} [62]; weekday {int((u & (dw < 5)).sum())} [536], rain {int((u & (dw < 5) & r).sum())} [168]; "
      f"weekend {int((u & (dw >= 5)).sum())} [186], rain {int((u & (dw >= 5) & r).sum())} [71]; Apr-Oct weekend {int((u & ao & (dw >= 5)).sum())} [129], rain {int((u & ao & (dw >= 5) & r).sum())} [54]")
print(f"  0.1-0.5in {int((u & r & (P.prcp >= 0.1) & (P.prcp < 0.5)).sum())} [95]; Apr-Oct 0.5in+ {int((u & ao & r & (P.prcp >= 0.5)).sum())} [59]; freezing days Nov-Mar (tmax<=32) {int((u & ~ao & (P.tmax < 32.5)).sum())} [14]; tmax<32 {int((u & ~ao & (P.tmax < 32)).sum())} [12]; "
      f"Apr-Oct tmax>=90 {int((u & ao & (P.tmax >= 90)).sum())} [42]; 80-89 {int((u & ao & (P.tmax >= 80) & (P.tmax < 90)).sum())} [162]; payout (wet) days {int((u & (W.wet == 1)).sum())} [250]")
# timing sample: needs >=20 hourly records today and on the base day; baseline recomputed on that sample
okh = P.hr_n >= 20
base = pd.Series([(d - pd.Timedelta(days=364 * by)) for d, by in zip(idx, by_all)], index=idx)
okh_base = pd.Series(okh.reindex(base.values).fillna(False).to_numpy(), index=idx)
bhd = pd.Series([b.date() in hs for b in base], index=idx)
ok = pd.Series(m, index=idx) & ~hol & ~bhd & W.rain_day.notna() & ~pd.Series(drop, index=idx) & okh & okh_base
s, n, _, _ = neighbours(pd.Series(1.0, index=idx), ok); ut = ok & (n >= 4)
inb = r & (P.rain_bh >= 0.01); off = r & (P.rain_bh < 0.01)
print(f"  timing sample {int(ut.sum())} [704]; rain 11-22 {int((ut & inb).sum())} [159]; rain only outside {int((ut & off).sum())} [73]")
t = pd.DataFrame({"bin": pd.cut(P.prcp, [0.009, 0.0999, 0.4999, 100], labels=["0.01-0.09", "0.10-0.49", "0.50+"]), "timing": np.where(inb, "rain 11-22", "outside only")})[ut & r]
print(pd.crosstab(t.bin, t.timing, margins=True).to_string())
print(f"  mean daily total: rain 11-22 {P.prcp[ut & inb].mean():.2f} in (median {P.prcp[ut & inb].median():.2f}); outside only {P.prcp[ut & off].mean():.2f} in (median {P.prcp[ut & off].median():.2f})")
# the snow days: sizes
print("  snow days in the sample and their snowfall:", [(str(d.date()), float(P.snow[d])) for d in idx[u & (W.snow_day == 1)]])

# ---- summer 2020 spell: which rain days the calendar rules keep, by week of the spell (weeks 1-4 and 12-15 have one-sided baselines)
m = (idx >= "2020-06-22") & (idx <= "2020-09-29"); u = usable(m, by_all)
x = P[u & (W.rain_day == 1)][["prcp"]].copy(); x["week"] = ((x.index - pd.Timestamp("2020-06-22")).days // 7) + 1
print(f"\nsummer 2020 spell, rain days kept by calendar rules: {len(x)}; in weeks 1-4: {int((x.week <= 4).sum())}; in weeks 12-15: {int((x.week >= 12).sum())}; "
      f">=0.5in: {int((x.prcp >= 0.5).sum())}, of which weeks 1-4: {int(((x.prcp >= 0.5) & (x.week <= 4)).sum())}")
print("  >=0.5in days:", [(str(d.date()), float(v)) for d, v in x.prcp[x.prcp >= 0.5].items()])
print("  usable days by calendar rules on 2020-06-22:", bool(u[pd.Timestamp('2020-06-22')]), "| rain days dropped by calendar rules:", [str(d.date()) for d in idx[m & (W.rain_day == 1) & ~u]])
