"""Pull open markets for every Kalshi Climate and Weather series (public, unauthenticated)."""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE = "https://api.elections.kalshi.com/trade-api/v2"
series_path, out_path = sys.argv[1], sys.argv[2]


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


with open(series_path, encoding="utf-8") as f:
    series = json.load(f)["series"]

out = {"started_utc": datetime.now(timezone.utc).isoformat(), "markets": {}, "errors": {}}
for i, s in enumerate(series):
    t = s["ticker"]
    mk, cursor = [], None
    while True:
        p = {"series_ticker": t, "status": "open", "limit": 1000}
        if cursor:
            p["cursor"] = cursor
        d = get("/markets", p)
        if "_error" in d:
            out["errors"][t] = d["_error"]
            break
        mk.extend(d.get("markets", []))
        cursor = d.get("cursor")
        if not cursor or not d.get("markets"):
            break
    if mk:
        out["markets"][t] = mk
    time.sleep(0.12)
out["finished_utc"] = datetime.now(timezone.utc).isoformat()
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f)
print("series with open markets:", len(out["markets"]), "errors:", len(out["errors"]),
      "total open markets:", sum(len(v) for v in out["markets"].values()))
print(out["started_utc"], out["finished_utc"])
