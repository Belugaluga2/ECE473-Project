"""NYC: how well does Central Park's daily max temperature (and rain) represent other NYC stations? (ACIS, public)"""
import json
import math
import sys
import time
import urllib.request
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
START, END = "2006-01-01", "2025-12-31"


def post(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "User-Agent": "research-client/1.0"})
    for a in range(4):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read().decode())
        except Exception as e:  # noqa
            time.sleep(2)
    return {}


def hav(a, b):
    R = 3958.8
    p1, p2 = math.radians(a[1]), math.radians(b[1])
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(b[0] - a[0]) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def num(x):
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
    mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else float("nan")


print("run", datetime.now(timezone.utc).isoformat(), "period", START, END)
# 1. station inventory in the five boroughs bbox
meta = post("https://data.rcc-acis.org/StnMeta", {"bbox": "-74.06,40.56,-73.72,40.92", "elems": "maxt,pcpn", "sdate": "2016-01-01", "edate": "2025-12-31",
                                                   "meta": ["name", "ll", "sids", "valid_daterange"]})
print("\nACIS stations in NYC bbox reporting maxt or pcpn in 2016-2025:")
for m in sorted(meta.get("meta", []), key=lambda z: z.get("name", "")):
    vr = m.get("valid_daterange", [[], []])
    print(f"  {m.get('name', '')[:34]:<36} ll={m.get('ll')} sids={[s for s in m.get('sids', [])][:3]} maxt={vr[0]} pcpn={vr[1]}")

data = {}
for sid in ["KNYC", "KLGA", "KJFK", "KEWR", "KTEB"]:
    d = post("https://data.rcc-acis.org/StnData", {"sid": sid, "sdate": START, "edate": END, "elems": [{"name": "maxt"}, {"name": "pcpn"}], "meta": ["name", "ll"]})
    data[sid] = d
    time.sleep(0.3)
base = data["KNYC"]
bt = {r[0]: num(r[1]) for r in base["data"]}
print(f"\nDaily MAX TEMPERATURE vs Central Park ({base['meta']['name']}):")
print(f"{'stn':<6}{'miles':>6} {'season':<8}{'n':>5}{'mean diff (oth-NYC)':>20}{'MAE':>6}{'RMSE':>6}{'r':>7}{'|d|=0':>7}{'|d|<=1':>8}{'|d|<=2':>8}{'|d|<=3':>8}{'|d|>=5':>8}{'same 2F bin':>12}{'r of day-to-day chg':>20}")
for sid in ["KLGA", "KJFK", "KEWR", "KTEB"]:
    o = data[sid]
    ot = {r[0]: num(r[1]) for r in o["data"]}
    dist = hav(base["meta"]["ll"], o["meta"]["ll"])
    for season, months in [("all", range(1, 13)), ("JJA", (6, 7, 8)), ("DJF", (12, 1, 2)), ("Apr-Oct", (4, 5, 6, 7, 8, 9, 10))]:
        days = sorted(k for k in bt if bt[k] is not None and ot.get(k) is not None and int(k[5:7]) in months)
        xs = [bt[k] for k in days]
        ys = [ot[k] for k in days]
        n = len(xs)
        dif = [y - x for x, y in zip(xs, ys)]
        mae = sum(abs(d) for d in dif) / n
        rmse = math.sqrt(sum(d * d for d in dif) / n)
        same_bin = sum(1 for x, y in zip(xs, ys) if (int(x) // 2) == (int(y) // 2)) / n  # even-aligned 2F bins (e.g. 52-53)
        # day-to-day change correlation (consecutive days only)
        cx, cy = [], []
        for i in range(1, len(days)):
            a, b = days[i - 1], days[i]
            if (datetime.strptime(b, "%Y-%m-%d") - datetime.strptime(a, "%Y-%m-%d")).days == 1:
                cx.append(bt[b] - bt[a])
                cy.append(ot[b] - ot[a])
        print(f"{sid:<6}{dist:>6.1f} {season:<8}{n:>5}{sum(dif)/n:>20.2f}{mae:>6.2f}{rmse:>6.2f}{corr(xs, ys):>7.3f}"
              f"{sum(1 for d in dif if d == 0)/n:>7.2f}{sum(1 for d in dif if abs(d) <= 1)/n:>8.2f}{sum(1 for d in dif if abs(d) <= 2)/n:>8.2f}{sum(1 for d in dif if abs(d) <= 3)/n:>8.2f}{sum(1 for d in dif if abs(d) >= 5)/n:>8.2f}{same_bin:>12.2f}{corr(cx, cy):>20.3f}")
print("\nThreshold-event agreement (business-type triggers), all days 2006-2025:")
print(f"{'stn':<6}{'event':<26}{'P(NYC)':>8}{'P(oth)':>8}{'P(oth|NYC)':>11}{'P(NYC|oth)':>11}{'phi':>6}")
for sid in ["KLGA", "KJFK"]:
    ot = {r[0]: num(r[1]) for r in data[sid]["data"]}
    for label, f, months in [("max >= 90F (Jun-Aug)", lambda t: t >= 90, (6, 7, 8)), ("max < 50F (Apr-May,Oct-Nov)", lambda t: t < 50, (4, 5, 10, 11)),
                             ("max < 60F (May-Sep)", lambda t: t < 60, (5, 6, 7, 8, 9)), ("max <= 32F (Dec-Feb)", lambda t: t <= 32, (12, 1, 2)), ("max >= 70F (Mar-May)", lambda t: t >= 70, (3, 4, 5))]:
        days = [k for k in bt if bt[k] is not None and ot.get(k) is not None and int(k[5:7]) in months]
        a = [1 if f(bt[k]) else 0 for k in days]
        b = [1 if f(ot[k]) else 0 for k in days]
        both = sum(1 for x, y in zip(a, b) if x and y)
        print(f"{sid:<6}{label:<26}{sum(a)/len(a):>8.3f}{sum(b)/len(b):>8.3f}{(both/sum(a) if sum(a) else float('nan')):>11.2f}{(both/sum(b) if sum(b) else float('nan')):>11.2f}{corr(a, b):>6.2f}")
