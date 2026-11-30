"""Stats on settled Kalshi daily-rain markets: outcomes, volume, hourly spreads at set purchase times."""
import json
import re
import statistics as st
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
with open(sys.argv[1], encoding="utf-8") as f:
    d = json.load(f)
MON = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}


def fl(x, default=None):
    try:
        return float(x)
    except Exception:
        return default


def event_date(ticker):
    m = re.search(r"-(\d\d)([A-Z]{3})(\d\d)-", ticker)
    return datetime(2000 + int(m.group(1)), MON[m.group(2)], int(m.group(3)), tzinfo=timezone.utc)


allm = d["all_markets"]
print("pulled", d["pulled_utc"], "all settled markets:", len(allm))
dates = sorted({event_date(m["ticker"]).date() for m in allm})
print("event dates:", dates[0], "->", dates[-1], "n days", len(dates))
cities_all = sorted({m["ticker"].rsplit("-", 1)[-1] for m in allm})
print("cities in series:", len(cities_all), cities_all)
# all-city summary
byc = defaultdict(list)
for m in allm:
    byc[m["ticker"].rsplit("-", 1)[-1]].append(m)
print("\ncity  n  yes_rate  med_vol  mean_vol  med_oi(final)")
tot_vol = []
for c, ms in sorted(byc.items()):
    res = [1 if m.get("result") == "yes" else 0 for m in ms if m.get("result") in ("yes", "no")]
    vols = [fl(m.get("volume_fp"), 0) for m in ms]
    tot_vol.extend(vols)
    print(f"{c:<5}{len(ms):>3}{(sum(res)/len(res) if res else float('nan')):>9.2f}{st.median(vols):>9.0f}{st.mean(vols):>10.0f}")
print("ALL cities: median volume per market", st.median(tot_vol), "mean", round(st.mean(tot_vol)), "n", len(tot_vol))


def at(candles, ts):
    """Return last candle with end_period_ts <= ts."""
    best = None
    for c in candles:
        if c.get("end_period_ts", 0) <= ts:
            if best is None or c["end_period_ts"] > best["end_period_ts"]:
                best = c
    return best


def quote(c):
    if not c:
        return None
    yb = c.get("yes_bid", {})
    ya = c.get("yes_ask", {})
    b = fl(yb.get("close_dollars", yb.get("close")))
    a = fl(ya.get("close_dollars", ya.get("close")))
    return b, a, fl(c.get("open_interest_fp", c.get("open_interest")), 0)


print("\nPurchase-time quotes (hourly candle close). 'two-sided' = bid>0 and ask<1.")
for label, day_off, hour_utc in [("noon ET day before (17:00 UTC D-1)", -1, 17), ("6pm ET day before (23:00 UTC D-1)", -1, 23),
                                  ("9am ET on the day (14:00 UTC D)", 0, 14), ("noon ET on the day (17:00 UTC D)", 0, 17)]:
    print("\n==", label)
    print("city   n  two_sided  med_spread  mean_spread  med_mid  yes_rate  mean_ask  brier(mid)  med_OI_at_time")
    for city in sys.argv[2:]:
        rows = []
        for m in byc.get(city, []):
            cs = d["candles"].get(m["ticker"])
            if not isinstance(cs, list) or not cs:
                continue
            ev = event_date(m["ticker"])
            ts = int((ev + timedelta(days=day_off, hours=hour_utc)).timestamp())
            q = quote(at(cs, ts))
            if not q or q[0] is None or q[1] is None:
                continue
            res = 1 if m.get("result") == "yes" else 0
            rows.append((q[0], q[1], q[2], res))
        if not rows:
            print(city, "no data")
            continue
        two = [r for r in rows if r[0] > 0 and r[1] < 1]
        spreads = [r[1] - r[0] for r in two]
        mids = [(r[0] + r[1]) / 2 for r in two]
        brier = st.mean([((r[0] + r[1]) / 2 - r[3]) ** 2 for r in two]) if two else float("nan")
        print(f"{city:<5}{len(rows):>4}{len(two)/len(rows):>10.2f}{(st.median(spreads) if spreads else float('nan')):>12.3f}{(st.mean(spreads) if spreads else float('nan')):>13.3f}"
              f"{(st.median(mids) if mids else float('nan')):>9.2f}{st.mean([r[3] for r in rows]):>10.2f}{st.mean([r[1] for r in rows]):>10.3f}{brier:>12.3f}{st.median([r[2] for r in rows]):>12.0f}")

# contested-only spreads (mid between .10 and .90) at noon ET day before, pooled
print("\nContested markets only (mid 0.10-0.90), pooled over selected cities:")
for label, day_off, hour_utc in [("noon ET D-1", -1, 17), ("9am ET D", 0, 14)]:
    sp = []
    for city in sys.argv[2:]:
        for m in byc.get(city, []):
            cs = d["candles"].get(m["ticker"])
            if not isinstance(cs, list) or not cs:
                continue
            ev = event_date(m["ticker"])
            q = quote(at(cs, int((ev + timedelta(days=day_off, hours=hour_utc)).timestamp())))
            if q and q[0] is not None and q[1] is not None and q[0] > 0 and q[1] < 1 and 0.10 <= (q[0] + q[1]) / 2 <= 0.90:
                sp.append(q[1] - q[0])
    if sp:
        sp.sort()
        print(f"  {label}: n={len(sp)} median={st.median(sp):.3f} mean={st.mean(sp):.3f} p75={sp[int(0.75*len(sp))]:.3f} p90={sp[int(0.9*len(sp))]:.3f}")
