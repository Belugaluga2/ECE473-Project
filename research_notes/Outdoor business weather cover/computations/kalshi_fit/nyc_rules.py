"""NYC daily high-temp and daily rain: full rules text, listing/close/settlement timing, bracket outcomes (saved JSON + live API)."""
import json
import re
import statistics as st
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
BASE = "https://api.elections.kalshi.com/trade-api/v2"
rain_hist, more_hist = sys.argv[1], sys.argv[2]


def get(path, params=None):
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    for a in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "research-client/1.0", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa
            time.sleep(1.5 * (a + 1))
    return {}


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


MON = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}


def ev_date(ticker):
    m = re.search(r"-(\d\d)([A-Z]{3})(\d\d)", ticker)
    return datetime(2000 + int(m.group(1)), MON[m.group(2)], int(m.group(3)), tzinfo=timezone.utc)


print("run at", datetime.now(timezone.utc).isoformat())
for t in ["KXHIGHNY-26NOV28-B52.5", "KXRAIN-26NOV28-NYC"]:
    m = get(f"/markets/{t}").get("market", {})
    print("\n######## LIVE MARKET OBJECT", t)
    for k in ["title", "subtitle", "yes_sub_title", "open_time", "close_time", "expected_expiration_time", "latest_expiration_time", "expiration_time",
              "settlement_timer_seconds", "can_close_early", "early_close_condition", "strike_type", "floor_strike", "cap_strike", "tick_size",
              "price_level_structure", "notional_value_dollars", "rules_primary", "rules_secondary"]:
        print(f"  {k}: {m.get(k)}")
for s in ["KXHIGHNY", "KXRAIN"]:
    d = get(f"/series/{s}").get("series", {})
    print("\n######## SERIES", s, {k: d.get(k) for k in ["title", "frequency", "category", "fee_type", "fee_multiplier", "contract_url", "contract_terms_url", "settlement_sources", "product_metadata"]})

# timing stats from settled markets
with open(rain_hist, encoding="utf-8") as f:
    rain = [m for m in json.load(f)["all_markets"] if m["ticker"].endswith("-NYC")]
with open(more_hist, encoding="utf-8") as f:
    high = json.load(f)["settled"]["KXHIGHNY"]
for name, ms in [("KXRAIN NYC", rain), ("KXHIGHNY", high)]:
    lead_open, close_off, settle_lag, exp_lag = [], [], [], []
    for m in ms:
        d0 = ev_date(m["ticker"])  # 00:00 UTC of event date
        day_end_est = d0 + timedelta(days=1, hours=5)  # midnight EST (UTC-5) ending the event day
        o, c = ts(m.get("open_time")), ts(m.get("close_time"))
        s_ = ts(m.get("settlement_ts")) if m.get("settlement_ts") else None
        if o and c:
            lead_open.append((day_end_est - timedelta(days=1) - o).total_seconds() / 3600)  # hours before the event day starts (EST)
            close_off.append((c - day_end_est).total_seconds() / 3600)
        if s_:
            settle_lag.append((s_ - day_end_est).total_seconds() / 3600)
    print(f"\n== {name}: n={len(ms)} settled markets (last 45 days)")
    if lead_open:
        print(f"  market opens: median {st.median(lead_open):.1f} h before the event day begins (midnight EST); min {min(lead_open):.1f}, max {max(lead_open):.1f}")
        cc = defaultdict(int)
        for x in close_off:
            cc[round(x, 1)] += 1
        print("  close_time minus midnight-EST end of event day, hours -> count:", dict(sorted(cc.items())))
    if settle_lag:
        sl = sorted(settle_lag)
        print(f"  settlement_ts minus end of event day (midnight EST): median {st.median(sl):.1f} h, p10 {sl[int(0.1*len(sl))]:.1f}, p90 {sl[int(0.9*len(sl))]:.1f}, max {sl[-1]:.1f}")
    oo = defaultdict(int)
    for m in ms:
        o = ts(m.get("open_time"))
        if o:
            oo[o.strftime("%H:%M")] += 1
    print("  open_time (UTC clock) -> count:", dict(sorted(oo.items())))

# rain outcomes NYC
res = [m.get("result") for m in rain]
print("\nKXRAIN NYC results:", {r: res.count(r) for r in set(res)}, "| early-closed markets (close before scheduled):")
ec = 0
for m in rain:
    c = ts(m.get("close_time"))
    d0 = ev_date(m["ticker"])
    if c and c < d0 + timedelta(days=1, hours=4, minutes=30):
        ec += 1
print("  closed more than 30 min before midnight EST:", ec, "of", len(rain), "(YES markets close early once rain is recorded)")

# high temp: bracket structure and where the outcome landed
ev = defaultdict(list)
for m in high:
    ev[m["event_ticker"]].append(m)
pos = defaultdict(int)
widths = defaultdict(int)
vals = []
for e, ms in sorted(ev.items()):
    ms = sorted(ms, key=lambda x: (x.get("strike_type") != "less", float(x.get("floor_strike") or -999)))
    kinds = [x.get("strike_type") for x in ms]
    for x in ms:
        if x.get("strike_type") == "between":
            widths[float(x["cap_strike"]) - float(x["floor_strike"]) + 1] += 1
    win = [x for x in ms if x.get("result") == "yes"]
    if len(win) == 1:
        w = win[0]
        if w["strike_type"] == "less":
            pos["low tail"] += 1
        elif w["strike_type"] == "greater":
            pos["high tail"] += 1
        else:
            order = sorted([x for x in ms if x["strike_type"] == "between"], key=lambda x: float(x["floor_strike"]))
            pos[f"bracket {order.index(w) + 1} of {len(order)}"] += 1
        vals.append((e, w.get("yes_sub_title"), w.get("expiration_value")))
print("\nKXHIGHNY events:", len(ev), "| markets per event:", sorted({len(v) for v in ev.values()}), "| bracket widths (deg F, inclusive) -> count:", dict(widths))
print("  winning position -> count:", dict(sorted(pos.items())))
tails = pos.get("low tail", 0) + pos.get("high tail", 0)
print(f"  outcome in a tail bin: {tails} of {sum(pos.values())} = {tails / max(1, sum(pos.values())):.2f}")
print("  last 8 outcomes:", vals[-8:])
vol_ev = sorted(sum(float(x.get("volume_fp") or 0) for x in v) for v in ev.values())
print(f"  contracts per event: median {st.median(vol_ev):.0f}, p10 {vol_ev[int(0.1*len(vol_ev))]:.0f}, p90 {vol_ev[int(0.9*len(vol_ev))]:.0f}")
win_vol = sorted(float(x.get("volume_fp") or 0) for v in ev.values() for x in v)
print(f"  contracts per bin market: median {st.median(win_vol):.0f}")
rv = sorted(float(m.get("volume_fp") or 0) for m in rain)
print(f"KXRAIN NYC contracts per day-market: median {st.median(rv):.0f}, p10 {rv[int(0.1*len(rv))]:.0f}, p90 {rv[int(0.9*len(rv))]:.0f}, min {rv[0]:.0f}, max {rv[-1]:.0f}")
ry = sorted(float(m.get("volume_fp") or 0) for m in rain if m.get("result") == "yes")
rn = sorted(float(m.get("volume_fp") or 0) for m in rain if m.get("result") == "no")
print(f"  on rain days (n={len(ry)}): median {st.median(ry):.0f}; on dry days (n={len(rn)}): median {st.median(rn):.0f}")
