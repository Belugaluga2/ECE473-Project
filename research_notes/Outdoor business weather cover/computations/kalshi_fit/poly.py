"""Tally active Polymarket weather events from the public gamma API."""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
out_path = sys.argv[1]
BASE = "https://gamma-api.polymarket.com/events"
events, offset = [], 0
while True:
    q = urllib.parse.urlencode({"tag_slug": "weather", "active": "true", "closed": "false", "limit": 100, "offset": offset})
    req = urllib.request.Request(BASE + "?" + q, headers={"User-Agent": "research-client/1.0", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            page = json.loads(r.read().decode("utf-8"))
    except Exception as e:  # noqa
        print("error", e)
        break
    if not page:
        break
    events.extend(page)
    offset += 100
    if len(page) < 100 or offset > 3000:
        break
    time.sleep(0.3)
print("pulled", datetime.now(timezone.utc).isoformat(), "active weather events:", len(events))
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(events, f)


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
    if len(ex[k]) < 6:
        ex[k].append((e.get("title"), e.get("endDate"), round(float(e.get("volume") or 0)), round(float(e.get("liquidity") or 0)), len(e.get("markets") or [])))
    m = re.search(r" in (.+?) (?:on|in|this|by|before|from)\b", e.get("title", ""))
    if m:
        cities[k].add(m.group(1))
for k, n in c.most_common():
    print(f"\n{k}: {n} events, total volume ${vol[k]:,.0f}, total liquidity ${liq[k]:,.0f}; cities ({len(cities[k])}): {sorted(cities[k])[:70]}")
    for x in ex[k]:
        print("   ", x)
# NYC example detail
for e in events:
    t = e.get("title", "")
    if ("New York" in t or "NYC" in t) and ("temperature" in t.lower() or "precip" in t.lower() or "rain" in t.lower()):
        print("\nNYC EVENT:", t, "| end", e.get("endDate"), "| vol", e.get("volume"), "| liq", e.get("liquidity"))
        ms = e.get("markets") or []
        if ms:
            print("   resolutionSource:", ms[0].get("resolutionSource"), "| feeType:", ms[0].get("feeType"), "| fees:", ms[0].get("makerBaseFee"), ms[0].get("takerBaseFee"))
            print("   description:", (ms[0].get("description") or "")[:900].replace("\n", " "))
            for m in ms[:12]:
                print("     ", (m.get("groupItemTitle") or m.get("question"))[:40], "| bid", m.get("bestBid"), "ask", m.get("bestAsk"), "spread", m.get("spread"), "vol", m.get("volume"), "liq", m.get("liquidity"))
        break
