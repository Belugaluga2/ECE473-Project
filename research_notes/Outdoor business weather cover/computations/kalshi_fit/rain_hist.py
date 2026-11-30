"""Pull settled Kalshi daily-rain markets (KXRAIN) for selected cities plus hourly candles."""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE = "https://api.elections.kalshi.com/trade-api/v2"
out_path = sys.argv[1]
series = sys.argv[2]
days = int(sys.argv[3])
cities = set(sys.argv[4:])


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
            return {"_error": e.code, "_body": e.read().decode("utf-8", "replace")[:300]}
        except Exception as e:  # noqa
            if a < tries - 1:
                time.sleep(2)
                continue
            return {"_error": str(e)}


now = int(time.time())
mk, cursor = [], None
while True:
    p = {"series_ticker": series, "status": "settled", "limit": 1000, "min_close_ts": now - days * 86400}
    if cursor:
        p["cursor"] = cursor
    d = get("/markets", p)
    if "_error" in d:
        print("error", d)
        break
    mk.extend(d.get("markets", []))
    cursor = d.get("cursor")
    if not cursor or not d.get("markets"):
        break
    time.sleep(0.15)
print("settled markets in window:", len(mk))
sel = [m for m in mk if (not cities) or m["ticker"].rsplit("-", 1)[-1] in cities]
print("selected:", len(sel))
out = {"pulled_utc": datetime.now(timezone.utc).isoformat(), "all_markets": mk, "candles": {}}
for m in sel:
    t = m["ticker"]
    o = int(datetime.fromisoformat(m["open_time"].replace("Z", "+00:00")).timestamp())
    c = int(datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
    d = get(f"/series/{series}/markets/{t}/candlesticks", {"start_ts": o - 3600, "end_ts": c + 3600, "period_interval": 60})
    out["candles"][t] = d.get("candlesticks", d)
    time.sleep(0.12)
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f)
print("done", datetime.now(timezone.utc).isoformat())
