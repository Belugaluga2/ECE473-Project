"""List markets of any status for given Kalshi series (public API): status, open/close, volume, rules."""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
BASE = "https://api.elections.kalshi.com/trade-api/v2"


def get(path, params=None, tries=5):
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
            return {"_error": str(e)}


print("pulled", datetime.now(timezone.utc).isoformat())
for s in sys.argv[1:]:
    d = get("/markets", {"series_ticker": s, "limit": 200})
    ms = d.get("markets", [])
    h = get("/historical/markets", {"series_ticker": s, "limit": 200})
    hs = h.get("markets", []) if isinstance(h, dict) else []
    print(f"\n### {s}: live-tier markets={len(ms)} historical-tier markets={len(hs)}")
    seen_rules = False
    for m in sorted(ms + hs, key=lambda x: x.get("close_time", ""))[-12:]:
        lead = ""
        try:
            o = datetime.fromisoformat(m["open_time"].replace("Z", "+00:00"))
            c = datetime.fromisoformat(m["close_time"].replace("Z", "+00:00"))
            lead = f"{(c - o).total_seconds() / 86400:.1f}d"
        except Exception:
            pass
        print(f"  {m['ticker']:<38} {m.get('status'):<10} open={m.get('open_time','')[:16]} close={m.get('close_time','')[:16]} life={lead:<7} vol={m.get('volume_fp')} res={m.get('result')} sub={str(m.get('yes_sub_title'))[:30]}")
        if not seen_rules:
            print("     rules:", (m.get("rules_primary") or "")[:400])
            print("     rules2:", (m.get("rules_secondary") or "")[:500].replace("\n", " "))
            seen_rules = True
    time.sleep(0.2)
