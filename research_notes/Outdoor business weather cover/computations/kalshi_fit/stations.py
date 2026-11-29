"""Extract settlement station codes from Kalshi open-market rules text for rain and temperature series."""
import json
import re
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="ascii", errors="replace")
with open(sys.argv[1], encoding="utf-8") as f:
    mk = json.load(f)["markets"]
with open(sys.argv[2], encoding="utf-8") as f:
    hist = json.load(f)["all_markets"]

print("== KXRAIN daily rain (open + settled last 45 days): city -> station text")
seen = {}
for m in mk.get("KXRAIN", []) + hist:
    c = m["ticker"].rsplit("-", 1)[-1]
    r = m.get("rules_primary") or ""
    mm = re.search(r"precipitation at (.+?) in (.+?) (?:in|on) ", r)
    if mm and c not in seen:
        seen[c] = (mm.group(1), mm.group(2))
for c, v in sorted(seen.items()):
    print(f"  {c:<5} {v[0]:<40} {v[1]}")
print("n cities", len(seen))

print("\n== Daily temperature series: station text")
for ser, ms in sorted(mk.items()):
    if ser.startswith("KXHIGH") or ser.startswith("KXLOW"):
        r = ms[0].get("rules_primary") or ""
        mm = re.search(r"recorded at (.+?) for ", r)
        src = re.search(r"according to (.+?),", r)
        print(f"  {ser:<14} {mm.group(1) if mm else r[:80]:<45} | {src.group(1) if src else ''} | strikes/event: {len(ms)//max(1,len({x['event_ticker'] for x in ms}))}")

print("\n== Monthly rain / snow series: station text + strike list for latest event")
for ser, ms in sorted(mk.items()):
    if re.match(r"KXRAIN[A-Z]+M$", ser) or "SNOW" in ser:
        ev = defaultdict(list)
        for m in ms:
            ev[m["event_ticker"]].append(m)
        e = sorted(ev)[-1]
        r = ev[e][0].get("rules_primary") or ""
        strikes = sorted({str(x.get("floor_strike")) for x in ev[e]}, key=lambda s: float(s) if s not in ("None", "") else -1)
        print(f"  {ser:<18} {e:<28} open={ev[e][0].get('open_time','')[:10]} close={ev[e][0].get('close_time','')[:10]} strikes={','.join(strikes)[:60]} | {r[:150]}")
