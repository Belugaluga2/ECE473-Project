"""Summarize open Kalshi weather markets by series (read-only analysis of saved JSON)."""
import json
import re
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="ascii", errors="replace")
with open(sys.argv[1], encoding="utf-8") as f:
    d = json.load(f)
with open(sys.argv[2], encoding="utf-8") as f:
    ser = {s["ticker"]: s for s in json.load(f)["series"]}
mode = sys.argv[3] if len(sys.argv) > 3 else "summary"
want = sys.argv[4:]


def fl(x):
    try:
        return float(x)
    except Exception:
        return 0.0


print("pull window:", d["started_utc"], "->", d["finished_utc"])
mk = d["markets"]
if mode == "summary":
    rows = []
    for t, ms in mk.items():
        s = ser.get(t, {})
        vol = sum(fl(m.get("volume_fp")) for m in ms)
        v24 = sum(fl(m.get("volume_24h_fp")) for m in ms)
        oi = sum(fl(m.get("open_interest_fp")) for m in ms)
        ev = len({m.get("event_ticker") for m in ms})
        closes = sorted({m.get("close_time", "")[:16] for m in ms})
        rows.append((t, s.get("frequency"), (s.get("title") or "")[:44], ev, len(ms), vol, v24, oi, closes[0], closes[-1],
                     (s.get("contract_url") or "").rsplit("/", 1)[-1]))
    rows.sort(key=lambda r: -r[6])
    print(f"{'series':<22}{'freq':<8}{'title':<46}{'ev':>3}{'mk':>4}{'vol':>11}{'vol24h':>10}{'OI':>10}  first_close        last_close        cert")
    for r in rows:
        print(f"{r[0]:<22}{str(r[1]):<8}{r[2]:<46}{r[3]:>3}{r[4]:>4}{r[5]:>11.0f}{r[6]:>10.0f}{r[7]:>10.0f}  {r[8]}  {r[9]}  {r[10]}")
    print("TOTAL open markets", sum(len(v) for v in mk.values()), "24h vol", sum(r[6] for r in rows), "OI", sum(r[7] for r in rows))
else:
    for t in want:
        ms = mk.get(t, [])
        print("\n######", t, "|", ser.get(t, {}).get("title"), "| open markets:", len(ms))
        evs = defaultdict(list)
        for m in ms:
            evs[m["event_ticker"]].append(m)
        for e, lst in sorted(evs.items()):
            m0 = lst[0]
            print(" EVENT", e, "| open", m0.get("open_time"), "| close", m0.get("close_time"), "| exp_expected", m0.get("expected_expiration_time"),
                  "| latest_exp", m0.get("latest_expiration_time"), "| early_close", m0.get("can_close_early"))
            print("   title:", m0.get("title"))
            print("   rules_primary:", (m0.get("rules_primary") or "")[:600])
            print("   rules_secondary:", (m0.get("rules_secondary") or "")[:700])
            for m in sorted(lst, key=lambda x: (fl(x.get("floor_strike") or 0), x["ticker"])):
                print(f"    {m['ticker']:<34} {str(m.get('strike_type')):<10} floor={m.get('floor_strike')} cap={m.get('cap_strike')} sub={str(m.get('yes_sub_title'))[:28]:<28}"
                      f" bid={m.get('yes_bid_dollars')} x{m.get('yes_bid_size_fp')} ask={m.get('yes_ask_dollars')} x{m.get('yes_ask_size_fp')}"
                      f" last={m.get('last_price_dollars')} vol={m.get('volume_fp')} v24={m.get('volume_24h_fp')} oi={m.get('open_interest_fp')}")
