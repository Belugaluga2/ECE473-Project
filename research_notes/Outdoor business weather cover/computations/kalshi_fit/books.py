"""Sample Kalshi order books for selected weather markets and summarize buy-YES / buy-NO depth."""
import json
import math
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
BASE = "https://api.elections.kalshi.com/trade-api/v2"
open_path, out_path = sys.argv[1], sys.argv[2]
prefixes = sys.argv[3:]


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


def fee(c, p):
    return 0.07 * c * p * (1 - p)


def walk(asks, max_price, target=None):
    """asks: list of (price, size) ascending. Return (contracts, premium, fee) up to max_price / target contracts."""
    n = prem = f = 0.0
    for p, s in asks:
        if p > max_price + 1e-9:
            break
        take = s if target is None else min(s, target - n)
        if take <= 0:
            break
        n += take
        prem += take * p
        f += fee(take, p)
        if target is not None and n >= target - 1e-9:
            break
    return n, prem, f


with open(open_path, encoding="utf-8") as fh:
    mk = json.load(fh)["markets"]
tickers = []
for ser, ms in mk.items():
    for m in ms:
        if any(m["ticker"].startswith(p) for p in prefixes):
            tickers.append((m["ticker"], m.get("yes_sub_title"), m.get("close_time")))
tickers.sort()
out = {"started_utc": datetime.now(timezone.utc).isoformat(), "books": {}}
print("start", out["started_utc"], "n tickers", len(tickers))
print(f"{'ticker':<36}{'sub':<22}{'ybid':>6}{'yask':>6}{'spr':>5} | buyYES: {'@best':>7}{'<=best+5c':>10}{'<=0.95 n':>10}{'avgP':>7} | buyNO: {'@best':>7}{'<=best+5c':>10}{'<=0.95 n':>10}{'avgP':>7}")
for t, sub, close in tickers:
    d = get(f"/markets/{t}/orderbook")
    ob = d.get("orderbook_fp") or d.get("orderbook") or {}
    out["books"][t] = {"fetched_utc": datetime.now(timezone.utc).isoformat(), "raw": ob, "sub": sub, "close": close}
    yes_bids = sorted([(float(p), float(s)) for p, s in (ob.get("yes_dollars") or [])])
    no_bids = sorted([(float(p), float(s)) for p, s in (ob.get("no_dollars") or [])])
    # buying YES fills against NO bids: YES ask price = 1 - NO bid
    yes_asks = sorted([(round(1 - p, 4), s) for p, s in no_bids])
    no_asks = sorted([(round(1 - p, 4), s) for p, s in yes_bids])
    ybid = yes_bids[-1][0] if yes_bids else float("nan")
    yask = yes_asks[0][0] if yes_asks else float("nan")
    spr = yask - ybid if yes_bids and yes_asks else float("nan")

    def side(asks):
        if not asks:
            return (0, 0, 0, float("nan"))
        best = asks[0][0]
        at_best = sum(s for p, s in asks if abs(p - best) < 1e-9)
        near, _, _ = walk(asks, best + 0.05)
        n95, prem95, f95 = walk(asks, 0.95)
        avg = (prem95 + f95) / n95 if n95 else float("nan")
        return (at_best, near, n95, avg)

    y, n = side(yes_asks), side(no_asks)
    print(f"{t:<36}{str(sub)[:20]:<22}{ybid:>6.2f}{yask:>6.2f}{spr:>5.2f} | buyYES: {y[0]:>7.0f}{y[1]:>10.0f}{y[2]:>10.0f}{y[3]:>7.3f} | buyNO: {n[0]:>7.0f}{n[1]:>10.0f}{n[2]:>10.0f}{n[3]:>7.3f}")
    time.sleep(0.15)
out["finished_utc"] = datetime.now(timezone.utc).isoformat()
print("end", out["finished_utc"])
with open(out_path, "w", encoding="utf-8") as fh:
    json.dump(out, fh)
