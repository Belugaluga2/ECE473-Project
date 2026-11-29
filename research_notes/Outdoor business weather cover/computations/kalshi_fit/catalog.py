"""Summarize the Kalshi Climate and Weather series catalog (read-only analysis of a saved JSON)."""
import json
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="ascii", errors="replace")
path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    data = json.load(f)
series = data.get("series", [])
print("n series:", len(series))
print("keys:", sorted(series[0].keys()))


def fam(s):
    t = s["ticker"]
    title = (s.get("title") or "").lower()
    if re.match(r"^(KX)?RAIN.*M$", t) and "month" in (s.get("frequency") or "") or re.match(r"^(KX)?RAIN[A-Z]+M$", t):
        return "rain_monthly"
    if t.startswith("KXRAIN") or t.startswith("RAIN"):
        return "rain_other"
    if "HIGH" in t:
        return "temp_high"
    if "LOW" in t:
        return "temp_low"
    if "SNOW" in t or "snow" in title:
        return "snow"
    if "HUR" in t or "hurricane" in title or "tropical" in title:
        return "hurricane"
    if "TEMP" in t or "temperature" in title:
        return "temp_other"
    return "other"


by = defaultdict(list)
for s in series:
    by[fam(s)].append(s)
for k, v in sorted(by.items()):
    print("\n=== ", k, len(v))
    for s in sorted(v, key=lambda x: x["ticker"]):
        srcs = "; ".join((x.get("name") or "") for x in (s.get("settlement_sources") or []))
        print(f"{s['ticker']:<24} | {s.get('frequency',''):<10} | {s.get('title','')[:70]:<70} | {srcs[:60]} | fee={s.get('fee_type')}/{s.get('fee_multiplier')}")
print(Counter(s.get("fee_type") for s in series))
print(Counter(s.get("frequency") for s in series))
