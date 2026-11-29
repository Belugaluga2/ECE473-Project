"""Part 1: compare every table cell in doc 37 blocks A-H with the committed CSVs. Read-only on the repo."""
import re, sys
import numpy as np, pandas as pd
REPO = str(__import__("pathlib").Path(__file__).resolve().parents[3])
DOC = f"{REPO}/docs/analysis/37_nyc_weather_activity.md"
PR = f"{REPO}/data/processed/"
E = pd.read_csv(PR + "nyc_effects.csv"); H = pd.read_csv(PR + "nyc_hedge_daily.csv"); M = pd.read_csv(PR + "nyc_hedge_monthly.csv")
AL = pd.read_csv(PR + "nyc_payout_alignment.csv"); TM = pd.read_csv(PR + "nyc_rain_timing.csv"); KC = pd.read_csv(PR + "nyc_kalshi_contracts.csv")
RB = pd.read_csv(PR + "nyc_robustness.csv"); CK = pd.read_csv(PR + "nyc_checks.csv"); INV = pd.read_csv(PR + "nyc_data_inventory.csv")
lines = open(DOC, encoding="utf-8").read().split("\n")
KEY = {"Card spending, food and accommodation": "card_food", "Card spending, retail excluding grocery": "card_retail",
       "OpenTable, all channels": "ot_diners", "OpenTable covers, all channels": "ot_diners",
       "OpenTable, indoor dining banned": "ot_outdoor_only", "OpenTable covers, indoor dining banned": "ot_outdoor_only",
       "OpenTable, online reservations only": "ot_online_only", "OpenTable covers, online reservations only": "ot_online_only",
       "Google mobility, retail and recreation": "gmob_retail_rec", "Evening subway entries, dining districts": "subway_eve_dining",
       "Brooklyn Bridge pedestrians": "bb_peds", "NYC Ferry boardings": "ferry", "Subway ridership, citywide": "subway",
       "East River bridge bike counts": "bike_bridges"}
n_checked = 0; mism = []
def chk(block, lineno, what, doc, csv, src):
    global n_checked
    n_checked += 1
    if str(doc).strip() != str(csv).strip():
        mism.append((block, lineno, what, doc, csv, src))
def table(start_marker):
    """rows of the first markdown table after the line that starts with start_marker -> list of (lineno, [cells])"""
    i = next(k for k, l in enumerate(lines) if l.startswith(start_marker))
    while not lines[i].startswith("|"): i += 1
    out = []; i += 2
    while i < len(lines) and lines[i].startswith("|"):
        out.append((i + 1, [c.strip() for c in lines[i].strip().strip("|").split("|")])); i += 1
    return out
def eff(series, model, sample, term, role="effect"):
    r = E[(E.series == series) & (E.model == model) & (E["sample"] == sample) & (E.term == term) & (E.role == role)]
    return r.iloc[0] if len(r) == 1 else None
def sgn(v): return f"{v:+.1f}".replace("+-", "-") if not f"{v:+.1f}".startswith("-") else f"{v:.1f}"
def effcell(r, with_n=True, of=False):
    if r is None: return "MISSING ROW"
    s = f"{sgn(r.pct)} [{sgn(r.pct_lo)}, {sgn(r.pct_hi)}]"
    if with_n: s += f" ({int(r.n_term_days):,}" + (f" of {int(r.n_obs):,})" if of else ")")
    return s
def hcell(v, lo=None, hi=None):
    if lo is None: return f"{100*v:.1f}%"
    return f"{100*v:.1f}% [{100*lo:.1f}, {100*hi:.1f}]"
def hed(series, sample, contract):
    r = H[(H.series == series) & (H["sample"] == sample) & (H.contract == contract)]
    return r.iloc[0] if len(r) == 1 else None
def skey(lbl):
    lbl = re.sub(r"\s*\(`.*?`\)", "", lbl).strip()
    return KEY[lbl]

# ---- A
for ln, c in table("**A. Samples.**"):
    k = skey(c[0]); r = eff(k, "occurrence", "all", "rain_day"); s = eff(k, "occurrence", "all", "snow_day")
    chk("A", ln, f"{k} rank", c[1], str(int(r["rank"])), "nyc_effects.csv rank")
    chk("A", ln, f"{k} usable days", c[3], f"{int(r.n_obs):,}", "nyc_effects.csv n_obs")
    chk("A", ln, f"{k} rain days", c[4], f"{int(r.n_term_days):,}", "nyc_effects.csv n_term_days rain_day")
    chk("A", ln, f"{k} snow days", c[5], f"{int(s.n_term_days):,}" if s is not None else "under 5, term not estimated", "nyc_effects.csv n_term_days snow_day")
# ---- B1
for ln, c in table("**B1. Rain day against a dry day.**"):
    k = skey(c[0])
    for j, smp in ((1, "all"), (2, "apr_oct")):
        chk("B1", ln, f"{k} rain_day {smp}", c[j], effcell(eff(k, "occurrence", smp, "rain_day"), of=True), "nyc_effects.csv occurrence")
# ---- B2
for ln, c in table("**B2. Rain amount.**"):
    k = skey(c[0])
    for j, t in ((1, "rain3 0.01 to 0.1 in"), (2, "rain3 0.1 to 0.5 in"), (3, "rain3 0.5+ in")):
        chk("B2", ln, f"{k} {t}", c[j], effcell(eff(k, "amount3", "all", t)), "nyc_effects.csv amount3/all")
# ---- B3
for ln, c in table("**B3. Rain during business hours.**"):
    k = skey(c[0])
    for j, t in ((1, "rain_in_bh"), (2, "rain_only_off_hours")):
        chk("B3", ln, f"{k} {t}", c[j], effcell(eff(k, "timing", "all", t)), "nyc_effects.csv timing/all")
# ---- B4
for ln, c in table("**B4. Temperature.**"):
    m = re.findall(r"`([^`]+)`", c[2]); model, smp, term = m
    lbl = c[0]
    k = ("ot_outdoor_only" if "indoor dining banned" in lbl else "ot_diners" if "OpenTable all channels" in lbl else "card_food" if "Card spending" in lbl else None)
    if k is None: k = prev
    prev = k
    r = eff(k, model, smp, term)
    doc = c[1]
    if "of" in doc: exp = effcell(r, of=True)
    elif "(" in doc: exp = effcell(r)
    else: exp = effcell(r, with_n=False)
    chk("B4", ln, f"{k} {model}/{smp}/{term}", doc, exp, "nyc_effects.csv")
# ---- B5
for ln, c in table("**B5. Snow and cold.**"):
    k = skey(c[0])
    chk("B5", ln, f"{k} snow_day all", c[1], effcell(eff(k, "occurrence", "all", "snow_day")), "nyc_effects.csv occurrence/all/snow_day")
    chk("B5", ln, f"{k} cold nov_mar", c[2], effcell(eff(k, "cold", "nov_mar", "cold_day_le32")), "nyc_effects.csv cold/nov_mar/cold_day_le32")
# ---- B6
for ln, c in table("**B6. Does activity come back?**"):
    m = re.match(r"(.*?)\s*\(([\d,]+)\)$", c[0]); lbl, nd = m.group(1), m.group(2)
    smp = "apr_oct" if "April to October" in lbl else "all"
    k = skey(lbl.replace(", April to October", ""))
    r3 = eff(k, "lags", smp, "rain_day lags 1-3"); r4 = eff(k, "lags", smp, "rain_day net over 4 days")
    chk("B6", ln, f"{k} {smp} rain days (lags 1-3 n_term_days)", nd, f"{int(r3.n_term_days):,}", "nyc_effects.csv lags n_term_days")
    chk("B6", ln, f"{k} {smp} rain days (net n_term_days)", nd, f"{int(r4.n_term_days):,}", "nyc_effects.csv lags n_term_days")
    for j, t in ((1, "rain_day"), (2, "rain_day lags 1-3"), (3, "rain_day net over 4 days"), (4, "rain_day_lead1")):
        chk("B6", ln, f"{k} {smp} {t}", c[j], effcell(eff(k, "lags", smp, t), with_n=False), "nyc_effects.csv lags")
# ---- C
rules = {"Listed now": "listed: pays above 0 in, trace = no rain (since 2026-07-15)", "Listed before 2026-07-15": "listed before 2026-07-15: trace also pays",
         "Not listed: 0.10": "not listed: pays at 0.10 in or more", "Not listed: 0.25": "not listed: pays at 0.25 in or more", "Not listed: 0.50": "not listed: pays at 0.50 in or more"}
for ln, c in table("**C. When the daily rain contract pays"):
    rule = next(v for kk, v in rules.items() if c[0].startswith(kk))
    r = TM[(TM["sample"] == "all year") & (TM.payout_rule == rule)].iloc[0]
    chk("C", ln, f"{rule} payout days", c[1], f"{int(r.payout_days):,} ({r.payout_day_share:.0%})", "nyc_rain_timing.csv payout_days, payout_day_share")
    for j, col in ((2, "no_rain_11_22"), (3, "no_rain_17_22"), (4, "under_1mm_18_01"), (5, "share_of_volume_11_22"), (6, "bh_rain_days_without_payout")):
        chk("C", ln, f"{rule} {col}", c[j], f"{r[col]:.0%}", f"nyc_rain_timing.csv {col}")
# ---- E1
SM = {"all days": "all", "April to October": "apr_oct", "Saturday and Sunday": "weekend"}
for ln, c in table("**E1. Hedge test, daily rain yes/no"):
    k = skey(c[0]); r = hed(k, SM[c[1]], "daily rain yes/no")
    chk("E1", ln, f"{k} {c[1]} days", c[2], f"{int(r.n_days):,}", "nyc_hedge_daily.csv n_days")
    chk("E1", ln, f"{k} {c[1]} folds", c[3], r.folds, "nyc_hedge_daily.csv folds")
    chk("E1", ln, f"{k} {c[1]} full weather model", c[4], hcell(r.weather_share_of_total), "weather_share_of_total")
    chk("E1", ln, f"{k} {c[1]} HE", c[5], hcell(r.he_total, r.he_total_lo, r.he_total_hi), "he_total, _lo, _hi")
    chk("E1", ln, f"{k} {c[1]} share of weather part", c[6], hcell(r.he_weather, r.he_weather_lo, r.he_weather_hi), "he_weather, _lo, _hi")
    chk("E1", ln, f"{k} {c[1]} shortfall cut", c[7], hcell(r.shortfall_cut), "shortfall_cut")
# ---- E2
for ln, c in table("**E2. Hedge test, daily high ladder"):
    smp = "apr_oct" if "April to October" in c[0] else "all"; k = skey(c[0].replace(", April to October", ""))
    rl = hed(k, smp, "daily high-temp ladder (6 markets)"); rr = hed(k, smp, "daily rain yes/no (ladder days)"); rb = hed(k, smp, "rain + high-temp ladder")
    chk("E2", ln, f"{k} {smp} days", c[1], f"{int(rl.n_days):,}", "n_days"); chk("E2", ln, f"{k} {smp} folds", c[2], rl.folds, "folds")
    for j, r, nm in ((3, rl, "ladder"), (4, rr, "rain same days"), (5, rb, "rain+ladder")):
        chk("E2", ln, f"{k} {smp} {nm}", c[j], hcell(r.he_total, r.he_total_lo, r.he_total_hi), "nyc_hedge_daily.csv he_total")
# ---- E3
for ln, c in table("**E3. Hedge test, contracts Kalshi does not list"):
    k = skey(c[0]); smp = SM[c[1]]
    ra = hed(k, smp, "rain amount contract, 5 rain bins + 4 snowfall bins (not listed)"); rt = hed(k, smp, "fixed temperature thresholds (not listed)")
    chk("E3", ln, f"{k} {smp} rain amount HE", c[2], hcell(ra.he_total, ra.he_total_lo, ra.he_total_hi), "he_total")
    chk("E3", ln, f"{k} {smp} rain amount weather share", c[3], hcell(ra.he_weather, ra.he_weather_lo, ra.he_weather_hi), "he_weather")
    chk("E3", ln, f"{k} {smp} fixed temp HE", c[4], hcell(rt.he_total, rt.he_total_lo, rt.he_total_hi), "he_total")
# ---- F1
i = next(k for k, l in enumerate(lines) if l.startswith("F1, daily deviations"))
rows = []; j = i
while not lines[j].startswith("|"): j += 1
j += 2
while lines[j].startswith("|"):
    rows.append((j + 1, [x.strip() for x in lines[j].strip().strip("|").split("|")])); j += 1
M1 = M[M.level == "monthly sums of daily deviations"]
for ln, c in rows:
    k = skey(c[0])
    def m1(contract): return M1[(M1.series == k) & (M1.contract == contract)].iloc[0]
    r = m1("daily rain yes/no")
    chk("F1", ln, f"{k} months", c[1], str(int(r.n_months)), "nyc_hedge_monthly.csv n_months")
    chk("F1", ln, f"{k} sd", c[2], f"{r.sd_month_pct:.2f}%", "sd_month_pct")
    for jj, ct in ((3, "daily rain yes/no"), (4, "rain amount contract, 5 rain bins + 4 snowfall bins (not listed)"), (5, "fixed temperature thresholds (not listed)")):
        chk("F1", ln, f"{k} {ct}", c[jj], hcell(m1(ct).he_total), "he_total")
# ---- F2
i = next(k for k, l in enumerate(lines) if l.startswith("F2, the weather-driven month"))
rows = []; j = i
while not lines[j].startswith("|"): j += 1
j += 2
while lines[j].startswith("|"):
    rows.append((j + 1, [x.strip() for x in lines[j].strip().strip("|").split("|")])); j += 1
M2 = M[M.level == "model-implied weather month, 1991 on"]
for ln, c in rows:
    k = skey(c[0]); smp = "apr_oct" if "April to October" in c[1] else "all months"
    def m2(contract): return M2[(M2.series == k) & (M2.months == smp) & (M2.contract == contract)].iloc[0]
    r = m2("strip of daily rain contracts (rain-day count)")
    chk("F2", ln, f"{k} {smp} months", c[1].split(",")[0], str(int(r.n_months)), "n_months")
    chk("F2", ln, f"{k} {smp} sd", c[2], f"{r.sd_weather_month_pct:.2f}%", "sd_weather_month_pct")
    for jj, ct in ((3, "strip of daily rain contracts (rain-day count)"), (4, "monthly rain ladder, above 1-8 in"), (5, "rain-day count + monthly ladder"), (6, "fixed temperature day counts (not listed)")):
        chk("F2", ln, f"{k} {smp} {ct}", c[jj], hcell(m2(ct).he_weather_implied), "he_weather_implied")

print(f"table cells checked: {n_checked}; mismatches: {len(mism)}")
for m in mism: print("MISMATCH", m)
from collections import Counter
print(Counter(b for b, *_ in mism))
