"""Daytime snapshot: NYC daily high-temp and rain markets (all open events), quotes plus order-book size ladders."""
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
BASE = "https://api.elections.kalshi.com/trade-api/v2"
out_path = sys.argv[1]


def get(path, params=None):
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    for a in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "research-client/1.0", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa
            time.sleep(1.5 * (a + 1))
    return {}


def fl(x, d=None):
    try:
        return float(x)
    except Exception:
        return d


def fee(c, p):
    return 0.07 * c * p * (1 - p)


targets = [100, 500, 1000, 2500, 5000, 10000]
out = {"start": datetime.now(timezone.utc).isoformat(), "markets": {}, "books": {}}
print("snapshot start", out["start"])
sel = []
for series, flt in [("KXHIGHNY", None), ("KXLOWTNYC", None), ("KXRAIN", "-NYC"), ("KXRAINWKND", "-NYC"), ("KXRAINDNYC", None), ("KXRAINSNYC", None)]:
    ms = get("/markets", {"series_ticker": series, "status": "open", "limit": 1000}).get("markets", [])
    for m in ms:
        if flt is None or m["ticker"].endswith(flt):
            sel.append(m)
            out["markets"][m["ticker"]] = m
    time.sleep(0.15)
sel.sort(key=lambda m: (m["event_ticker"], fl(m.get("floor_strike"), -999) if m.get("strike_type") != "less" else -1000))
print(f"{'ticker':<30}{'sub':<16}{'open(UTC)':<17}{'close(UTC)':<17}{'vol':>9}{'oi':>8} | {'side':<4}{'bid':>5}{'ask':>5}{'spr':>5}{'@best':>7}{'<=+2c':>7}{'<=+5c':>7}" + "".join(f"{'avg@' + str(t):>10}" for t in targets))
for m in sel:
    t = m["ticker"]
    ob = (get(f"/markets/{t}/orderbook").get("orderbook_fp")) or {}
    out["books"][t] = {"at": datetime.now(timezone.utc).isoformat(), "raw": ob}
    yb = sorted((fl(p), fl(s)) for p, s in (ob.get("yes_dollars") or []))
    nb = sorted((fl(p), fl(s)) for p, s in (ob.get("no_dollars") or []))
    head = f"{t:<30}{str(m.get('yes_sub_title'))[:14]:<16}{m.get('open_time', '')[5:16]:<17}{m.get('close_time', '')[5:16]:<17}{fl(m.get('volume_fp'), 0):>9.0f}{fl(m.get('open_interest_fp'), 0):>8.0f} | "
    for side, bids, opp in (("YES", yb, nb), ("NO", nb, yb)):
        asks = sorted((round(1 - p, 4), s) for p, s in opp)
        bid = bids[-1][0] if bids else float("nan")
        if not asks:
            print(head + f"{side:<4}{bid:>5.2f} none")
            head = " " * len(head)
            continue
        best = asks[0][0]
        at_best = sum(s for p, s in asks if abs(p - best) < 1e-9)
        w2 = sum(s for p, s in asks if p <= best + 0.02 + 1e-9)
        w5 = sum(s for p, s in asks if p <= best + 0.05 + 1e-9)
        cells = []
        for tg in targets:
            need, cost = tg, 0.0
            for p, s in asks:
                if p > 0.99:
                    break
                take = min(s, need)
                cost += take * p + fee(take, p)
                need -= take
                if need <= 1e-9:
                    break
            cells.append(f"{cost / tg:>10.3f}" if need <= 1e-9 else f"{'-':>10}")
        print(head + f"{side:<4}{bid:>5.2f}{best:>5.2f}{best - bid:>5.2f}{at_best:>7.0f}{w2:>7.0f}{w5:>7.0f}" + "".join(cells))
        head = " " * len(head)
    time.sleep(0.12)
out["end"] = datetime.now(timezone.utc).isoformat()
print("snapshot end", out["end"])
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f)
