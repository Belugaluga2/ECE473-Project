"""Part 1b: every 'value [lo, hi]' triple in doc 37 prose (non-table lines) and in doc 36, matched to CSV rows."""
import re, sys
import numpy as np, pandas as pd
REPO = str(__import__("pathlib").Path(__file__).resolve().parents[3]); PR = f"{REPO}/data/processed/"
E = pd.read_csv(PR + "nyc_effects.csv"); H = pd.read_csv(PR + "nyc_hedge_daily.csv")
which = sys.argv[1] if len(sys.argv) > 1 else "37"
DOC = {"37": f"{REPO}/docs/analysis/37_nyc_weather_activity.md", "36": f"{REPO}/docs/research/36_outdoor_business_weather_cover.md"}[which]
lines = open(DOC, encoding="utf-8").read().split("\n")
def r1(x): return float(f"{x:.1f}")
cand = {}
for _, r in E.iterrows():
    cand.setdefault((r1(r.pct), r1(r.pct_lo), r1(r.pct_hi)), []).append(f"E:{r.series}/{r.model}/{r['sample']}/{r.term}/{r.role} n={int(r.n_term_days)} of {int(r.n_obs)}")
for _, r in H.iterrows():
    cand.setdefault((r1(100*r.he_total), r1(100*r.he_total_lo), r1(100*r.he_total_hi)), []).append(f"H.he_total:{r.series}/{r['sample']}/{r.contract} n={r.n_days} {r.folds}")
    cand.setdefault((r1(100*r.he_weather), r1(100*r.he_weather_lo), r1(100*r.he_weather_hi)), []).append(f"H.he_weather:{r.series}/{r['sample']}/{r.contract}")
pat = re.compile(r"([+\-−]?\d+(?:\.\d+)?)%?\s*\[\s*([+\-−]?\d+(?:\.\d+)?)%?\s*,\s*([+\-−]?\d+(?:\.\d+)?)%?\s*\]")
pat2 = re.compile(r"([+\-−]?\d+(?:\.\d+)?)%?\s*\((?:95|90)% interval\s*([+\-−]?\d+(?:\.\d+)?)%?\s*to\s*([+\-−]?\d+(?:\.\d+)?)%?")
n = 0; bad = 0
lo_line = int(sys.argv[2]) if len(sys.argv) > 2 else 1; hi_line = int(sys.argv[3]) if len(sys.argv) > 3 else len(lines)
for i, l in enumerate(lines, 1):
    if i < lo_line or i > hi_line: continue
    if which == "37" and l.startswith("|") and 48 < i < 334: continue      # numbers-table rows are checked cell by cell elsewhere
    for m in list(pat.finditer(l)) + list(pat2.finditer(l)):
        t = tuple(float(x.replace("−", "-")) for x in m.groups())
        n += 1
        c = cand.get(t)
        ctx = l[max(0, m.start() - 110):m.end() + 40].replace("\n", " ")
        if not c:
            bad += 1
            print(f"L{i} NO-CSV-MATCH {m.group(0)} :: ...{ctx}")
        else:
            print(f"L{i} {m.group(0)} -> {c[:3]} :: ...{ctx}")
print(f"triples: {n}, with no CSV row: {bad}")
