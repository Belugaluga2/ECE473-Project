"""Daily rain agreement between a Kalshi settlement station and nearby stations (ACIS StnData, public)."""
import json
import math
import sys
import time
import urllib.request
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
out_path = sys.argv[1]
START, END = "2006-01-01", "2025-12-31"
GROUPS = {
    "New York (settles Central Park KNYC)": ["KNYC", "KLGA", "KJFK", "KEWR", "KTEB"],
    "Chicago (rain settles O'Hare KORD; temp settles Midway KMDW)": ["KORD", "KMDW", "KPWK"],
    "Los Angeles (settles LAX KLAX)": ["KLAX", "KCQT", "KSMO", "KBUR", "KLGB"],
    "Miami (settles KMIA)": ["KMIA", "KOPF", "KTMB", "KFLL"],
    "San Francisco (settles SFO KSFO)": ["KSFO", "SFOC1", "KOAK"],
    "Washington DC (settles Reagan KDCA)": ["KDCA", "KIAD", "KBWI"],
    "Houston (settles Hobby KHOU)": ["KHOU", "KIAH"],
    "Boston (settles Logan KBOS)": ["KBOS", "KBED", "KOWD"],
}


def fetch(sid):
    body = json.dumps({"sid": sid, "sdate": START, "edate": END, "elems": [{"name": "pcpn"}], "meta": ["name", "ll", "sids"]}).encode()
    req = urllib.request.Request("https://data.rcc-acis.org/StnData", data=body, headers={"Content-Type": "application/json", "User-Agent": "research-client/1.0"})
    for a in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except Exception as e:  # noqa
            time.sleep(2)
    return {"error": "failed"}


def hav(a, b):
    lon1, lat1 = a
    lon2, lat2 = b
    R = 3958.8
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi, dl = p2 - p1, math.radians(lon2 - lon1)
    h = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def val(x):
    if x in ("M", "", None):
        return None
    if x == "T":
        return 0.0
    try:
        return float(str(x).rstrip("A"))
    except Exception:
        return None


def corr(xs, ys):
    n = len(xs)
    if n < 3:
        return float("nan")
    mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if sx == 0 or sy == 0:
        return float("nan")
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy)


store = {}
print("pulled", datetime.now(timezone.utc).isoformat(), "period", START, END)
for g, sids in GROUPS.items():
    data = {}
    for s in sids:
        d = fetch(s)
        if "data" not in d:
            print("  no data for", s, d.get("error"))
            continue
        data[s] = d
        store[s] = d
        time.sleep(0.3)
    base = sids[0]
    if base not in data:
        continue
    bmeta = data[base]["meta"]
    bser = {row[0]: val(row[1]) for row in data[base]["data"]}
    print(f"\n== {g}: base {base} = {bmeta.get('name')} ll={bmeta.get('ll')}")
    print(f"{'other':<7}{'name':<34}{'miles':>6} | season  {'n':>5} {'P(wet base)':>11} {'P(wet oth)':>10} {'P(oth wet|base wet)':>20} {'P(oth dry|base wet)':>20} {'P(base dry|oth wet)':>20} {'phi':>6} {'r amt':>6} {'r amt wetdays':>13}")
    for s in sids[1:]:
        if s not in data:
            continue
        m = data[s]["meta"]
        dist = hav(bmeta["ll"], m["ll"])
        oser = {row[0]: val(row[1]) for row in data[s]["data"]}
        for season, months in [("all", range(1, 13)), ("JJA", (6, 7, 8)), ("DJF", (12, 1, 2)), ("May-Sep", (5, 6, 7, 8, 9))]:
            xs, ys = [], []
            for day, x in bser.items():
                y = oser.get(day)
                if x is None or y is None or int(day[5:7]) not in months:
                    continue
                xs.append(x)
                ys.append(y)
            n = len(xs)
            if n < 100:
                continue
            wb = [1 if x >= 0.01 else 0 for x in xs]
            wo = [1 if y >= 0.01 else 0 for y in ys]
            both = sum(1 for a, b in zip(wb, wo) if a and b)
            pb, po = sum(wb) / n, sum(wo) / n
            p_o_given_b = both / sum(wb) if sum(wb) else float("nan")
            p_b_given_o = both / sum(wo) if sum(wo) else float("nan")
            phi = corr(wb, wo)
            r = corr(xs, ys)
            wx = [(x, y) for x, y in zip(xs, ys) if x >= 0.01 or y >= 0.01]
            rw = corr([a for a, _ in wx], [b for _, b in wx])
            print(f"{s:<7}{str(m.get('name'))[:32]:<34}{dist:>6.1f} | {season:<7} {n:>5} {pb:>11.3f} {po:>10.3f} {p_o_given_b:>20.3f} {1-p_o_given_b:>20.3f} {1-p_b_given_o:>20.3f} {phi:>6.2f} {r:>6.2f} {rw:>13.2f}")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump({k: {"meta": v["meta"]} for k, v in store.items()}, f)
