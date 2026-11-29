"""Tally active Polymarket weather events from saved gamma API pages."""
import glob
import json
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="ascii", errors="replace")
events = []
for p in sorted(glob.glob(sys.argv[1] + "/p_*.json")):
    try:
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        if isinstance(d, list):
            events.extend(d)
    except Exception as e:  # noqa
        print("skip", p, e)
seen = {}
for e in events:
    seen[e.get("id")] = e
events = list(seen.values())
print("active weather events:", len(events))


def kind(t):
    tl = t.lower()
    if "highest temperature" in tl:
        return "daily highest temperature"
    if "lowest temperature" in tl:
        return "daily lowest temperature"
    if "precipitation" in tl or "rain" in tl:
        return "precipitation/rain"
    if "snow" in tl:
        return "snow"
    if "hurricane" in tl or "storm" in tl or "cyclone" in tl:
        return "hurricane/storm"
    if "temperature" in tl or "hottest" in tl:
        return "temperature other"
    return "other"


c = Counter()
ex = defaultdict(list)
vol = defaultdict(float)
liq = defaultdict(float)
cities = defaultdict(set)
for e in events:
    k = kind(e.get("title", ""))
    c[k] += 1
    vol[k] += float(e.get("volume") or 0)
    liq[k] += float(e.get("liquidity") or 0)
    if len(ex[k]) < 5:
        ex[k].append((e.get("title"), e.get("endDate"), round(float(e.get("volume") or 0)), round(float(e.get("liquidity") or 0)), len(e.get("markets") or [])))
    m = re.search(r" in (.+?) (?:on|in|this|by|before|from)\b", e.get("title", ""))
    if m:
        cities[k].add(m.group(1))
for k, n in c.most_common():
    print(f"\n{k}: {n} events, total volume ${vol[k]:,.0f}, total liquidity ${liq[k]:,.0f}; places ({len(cities[k])}): {sorted(cities[k])[:80]}")
    for x in ex[k]:
        print("   ", x)
shown = 0
for e in events:
    t = e.get("title", "")
    if ("New York" in t or "NYC" in t) and kind(t) in ("daily highest temperature", "precipitation/rain"):
        print("\nNYC EVENT:", t, "| end", e.get("endDate"), "| vol", e.get("volume"), "| liq", e.get("liquidity"))
        ms = e.get("markets") or []
        if ms:
            print("   resolutionSource:", ms[0].get("resolutionSource"), "| feeType:", ms[0].get("feeType"), "| feesEnabled:", ms[0].get("feesEnabled"))
            print("   description:", (ms[0].get("description") or "")[:1100].replace("\n", " "))
            for m in ms[:12]:
                print("     ", str(m.get("groupItemTitle") or m.get("question"))[:40], "| bid", m.get("bestBid"), "ask", m.get("bestAsk"), "spread", m.get("spread"), "vol", m.get("volume"), "liq", m.get("liquidity"))
        shown += 1
        if shown >= 3:
            break
