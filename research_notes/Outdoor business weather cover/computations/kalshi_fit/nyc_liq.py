"""NYC daily high-temp and rain: second order-book snapshot with size ladders, hourly-candle spreads, trade sizes."""
import json
import statistics as st
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
BASE = "https://api.elections.kalshi.com/trade-api/v2"
more_hist, out_path = sys.argv[1], sys.argv[2]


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


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


out = {"books": {}}
print("== ORDER BOOKS, snapshot start", datetime.now(timezone.utc).isoformat())
print("Buying YES fills against resting NO bids (YES ask = 1 - NO bid). avg = average price paid per contract incl. 7% taker fee; '-' = not fillable at <= $0.99")
targets = [100, 500, 1000, 2500, 5000]
hdr = f"{'ticker':<38}{'side':<5}{'bid':>6}{'ask':>6}{'spr':>5}{'@best':>7}{'<=+2c':>7}{'<=+5c':>7}" + "".join(f"{'avg@' + str(t):>10}" for t in targets)
print(hdr)
tick = ["KXHIGHNY-26NOV28-T52", "KXHIGHNY-26NOV28-B52.5", "KXHIGHNY-26NOV28-B54.5", "KXHIGHNY-26NOV28-B56.5", "KXHIGHNY-26NOV28-B58.5", "KXHIGHNY-26NOV28-T59",
        "KXRAIN-26NOV28-NYC", "KXRAINWKND-26NOV28-NYC", "KXRAINDNYC-261231-0", "KXPRECIPDAYSWEEKDAYS-01DEC26-01JUN27-NYC", "KXSNOWDAYS-01DEC26-01APR27-NYC",
        "KXNYCSNOWM-26DEC-2", "KXRAINNYCM-26DEC-3"]
for t in tick:
    d = get(f"/markets/{t}/orderbook")
    ob = d.get("orderbook_fp") or {}
    out["books"][t] = {"at": datetime.now(timezone.utc).isoformat(), "raw": ob}
    yb = sorted((fl(p), fl(s)) for p, s in (ob.get("yes_dollars") or []))
    nb = sorted((fl(p), fl(s)) for p, s in (ob.get("no_dollars") or []))
    for side, bids, opp in (("YES", yb, nb), ("NO", nb, yb)):
        asks = sorted((round(1 - p, 4), s) for p, s in opp)
        bid = bids[-1][0] if bids else float("nan")
        if not asks:
            print(f"{t:<38}{side:<5}{bid:>6.2f}{'  none':>6}")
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
        print(f"{t:<38}{side:<5}{bid:>6.2f}{best:>6.2f}{best - bid:>5.2f}{at_best:>7.0f}{w2:>7.0f}{w5:>7.0f}" + "".join(cells))
    time.sleep(0.15)
print("snapshot end", datetime.now(timezone.utc).isoformat())

# hourly candles for KXHIGHNY, last 30 settled events
with open(more_hist, encoding="utf-8") as f:
    high = json.load(f)["settled"]["KXHIGHNY"]
ev = defaultdict(list)
for m in high:
    ev[m["event_ticker"]].append(m)
events = sorted(ev)[-30:]
rows = defaultdict(list)
oi_rows = defaultdict(list)
ncand = 0
for e in events:
    for m in ev[e]:
        o, c = ts(m["open_time"]), ts(m["close_time"])
        d = get(f"/series/KXHIGHNY/markets/{m['ticker']}/candlesticks", {"start_ts": int(o.timestamp()) - 3600, "end_ts": int(c.timestamp()) + 3600, "period_interval": 60})
        cs = d.get("candlesticks") or []
        ncand += len(cs)
        for label, off in (("open+2h (noon ET day before)", 2), ("open+8h (6pm ET day before)", 8), ("open+23h (9am ET on the day)", 23), ("open+26h (noon ET on the day)", 26)):
            tgt = int((o + timedelta(hours=off)).timestamp())
            best = None
            for k in cs:
                if k.get("end_period_ts", 0) <= tgt and (best is None or k["end_period_ts"] > best["end_period_ts"]):
                    best = k
            if not best:
                continue
            b = fl((best.get("yes_bid") or {}).get("close_dollars"))
            a = fl((best.get("yes_ask") or {}).get("close_dollars"))
            oi = fl(best.get("open_interest_fp"), 0)
            if b is None or a is None:
                continue
            rows[label].append((b, a))
            oi_rows[label].append((e, oi))
        time.sleep(0.1)
print(f"\n== KXHIGHNY hourly-candle quotes, last {len(events)} settled events ({events[0]} .. {events[-1]}), {ncand} candles")
print(f"{'time':<32}{'n bins':>7}{'two-sided':>10}{'contested n':>12}{'med spread':>11}{'mean':>7}{'p90':>6}{'median event OI':>16}")
for label, q in rows.items():
    two = [(b, a) for b, a in q if b > 0 and a < 1]
    cont = sorted(a - b for b, a in two if 0.10 <= (a + b) / 2 <= 0.90)
    byev = defaultdict(float)
    for e, oi in oi_rows[label]:
        byev[e] += oi
    print(f"{label:<32}{len(q):>7}{len(two)/len(q):>10.2f}{len(cont):>12}{(st.median(cont) if cont else float('nan')):>11.3f}{(st.mean(cont) if cont else float('nan')):>7.3f}{(cont[int(0.9*len(cont))] if cont else float('nan')):>6.2f}{st.median(byev.values()):>16.0f}")

# trades for the two most recent settled KXHIGHNY events
print("\n== KXHIGHNY trade sizes, two most recent settled events")
for e in events[-2:]:
    sizes = []
    for m in ev[e]:
        cursor = None
        while True:
            p = {"ticker": m["ticker"], "limit": 1000}
            if cursor:
                p["cursor"] = cursor
            d = get("/markets/trades", p)
            tr = d.get("trades") or []
            sizes.extend(fl(x.get("count_fp"), 0) for x in tr)
            cursor = d.get("cursor")
            if not cursor or not tr:
                break
            time.sleep(0.1)
    sizes.sort()
    if sizes:
        print(f"  {e}: trades={len(sizes)} contracts={sum(sizes):.0f} median={st.median(sizes):.1f} p90={sizes[int(0.9*len(sizes))]:.0f} p99={sizes[int(0.99*len(sizes))]:.0f} max={sizes[-1]:.0f} trades>=1000: {sum(1 for s in sizes if s >= 1000)}")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f)
