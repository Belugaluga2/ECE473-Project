"""Settled-market volumes for temp/weekend series and trade-size stats for recent rain/temp markets."""
import json
import statistics as st
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
BASE = "https://api.elections.kalshi.com/trade-api/v2"
out_path = sys.argv[1]


def get(path, params=None, tries=6):
    url = BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    for a in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "research-client/1.0", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and a < tries - 1:
                time.sleep(min(30, 1.5 * 2 ** a))
                continue
            return {"_error": e.code}
        except Exception as e:  # noqa
            if a < tries - 1:
                time.sleep(2)
                continue
            return {"_error": str(e)}


def fl(x, d=0.0):
    try:
        return float(x)
    except Exception:
        return d


now = int(time.time())
out = {"pulled_utc": datetime.now(timezone.utc).isoformat(), "settled": {}, "trades": {}}
print("pulled", out["pulled_utc"])
for series in ["KXHIGHNY", "KXHIGHCHI", "KXHIGHMIA", "KXLOWTNYC", "KXRAINWKND", "KXHIGHLAX"]:
    mk, cursor = [], None
    while True:
        p = {"series_ticker": series, "status": "settled", "limit": 1000, "min_close_ts": now - 45 * 86400}
        if cursor:
            p["cursor"] = cursor
        d = get("/markets", p)
        if "_error" in d:
            print("error", series, d)
            break
        mk.extend(d.get("markets", []))
        cursor = d.get("cursor")
        if not cursor or not d.get("markets"):
            break
        time.sleep(0.15)
    out["settled"][series] = mk
    ev = defaultdict(float)
    for m in mk:
        ev[m["event_ticker"]] += fl(m.get("volume_fp"))
    vols = sorted(ev.values())
    per_mkt = [fl(m.get("volume_fp")) for m in mk]
    if series == "KXRAINWKND":
        byc = defaultdict(list)
        for m in mk:
            byc[m["ticker"].rsplit("-", 1)[-1]].append(fl(m.get("volume_fp")))
        for c in ("NYC", "CHI", "MIA", "LAX"):
            v = byc.get(c, [])
            if v:
                print(f"  KXRAINWKND {c}: n={len(v)} median vol/market={st.median(v):.0f} min={min(v):.0f} max={max(v):.0f}")
    if vols:
        print(f"{series}: events={len(vols)} markets={len(mk)} median contracts/event={st.median(vols):.0f} "
              f"p10={vols[int(0.1*len(vols))]:.0f} p90={vols[int(0.9*len(vols))]:.0f}; median per market={st.median(per_mkt):.0f}")

# trades for the most recent settled markets
for t in sys.argv[2:]:
    tr, cursor = [], None
    while True:
        p = {"ticker": t, "limit": 1000}
        if cursor:
            p["cursor"] = cursor
        d = get("/markets/trades", p)
        if "_error" in d:
            print("error", t, d)
            break
        tr.extend(d.get("trades", []))
        cursor = d.get("cursor")
        if not cursor or not d.get("trades"):
            break
        time.sleep(0.12)
    out["trades"][t] = tr
    sizes = sorted(fl(x.get("count_fp")) for x in tr)
    if sizes:
        big = sum(1 for s in sizes if s >= 500)
        print(f"{t}: trades={len(sizes)} contracts={sum(sizes):.0f} median={st.median(sizes):.1f} p90={sizes[int(0.9*len(sizes))]:.0f} "
              f"p99={sizes[int(0.99*len(sizes))]:.0f} max={sizes[-1]:.0f} trades>=500: {big}")
    else:
        print(t, "no trades")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f)
