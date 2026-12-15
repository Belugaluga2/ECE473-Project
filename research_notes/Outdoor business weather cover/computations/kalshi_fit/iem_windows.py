"""How often does a calendar-day 'rain' trigger coincide with rain during business hours? (IEM ASOS hourly precip)"""
import csv
import io
import math
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
out_dir = sys.argv[1]
STATIONS = [("NYC", "NY_ASOS", "America/New_York", "New York Central Park"),
            ("ORD", "IL_ASOS", "America/Chicago", "Chicago O'Hare"),
            ("MIA", "FL_ASOS", "America/New_York", "Miami Intl"),
            ("LAX", "CA_ASOS", "America/Los_Angeles", "Los Angeles Intl"),
            ("HOU", "TX_ASOS", "America/Chicago", "Houston Hobby"),
            ("BOS", "MA_ASOS", "America/New_York", "Boston Logan"),
            ("SEA", "WA_ASOS", "America/Los_Angeles", "Seattle-Tacoma")]
WINDOWS = {"lunch+dinner 11-23h": list(range(11, 23)), "dinner 17-23h": list(range(17, 23)),
           "evening 18-01h": [18, 19, 20, 21, 22, 23, 24], "retail 10-20h": list(range(10, 20)), "9-17h": list(range(9, 17))}


def corr(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else float("nan")


print("pulled", datetime.now(timezone.utc).isoformat(), "period 2016-01-01..2025-12-31 (local time, hour stamp as given by IEM)")
for st, net, tz, name in STATIONS:
    rows = []
    for y1, y2 in [(2016, 2018), (2019, 2021), (2022, 2023), (2024, 2025)]:
        q = urllib.parse.urlencode({"network": net, "station": st, "sts": f"{y1}-01-01T00:00Z", "ets": f"{y2 + 1}-01-01T12:00Z", "tz": tz})
        req = urllib.request.Request("https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py?" + q, headers={"User-Agent": "weather-research/1.0"})
        txt = None
        for a in range(4):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    txt = r.read().decode("utf-8", "replace")
                break
            except Exception as e:  # noqa
                time.sleep(3)
        if not txt:
            print(st, "fetch failed", y1)
            continue
        rows.extend(list(csv.DictReader(io.StringIO(txt))))
        time.sleep(1.0)
    with open(f"{out_dir}/{st}_hourly.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["valid", "precip_in"])
        for r in rows:
            w.writerow([r.get("valid"), r.get("precip_in")])
    day = defaultdict(lambda: defaultdict(float))  # date -> hour -> precip
    for r in rows:
        try:
            v = datetime.strptime(r["valid"], "%Y-%m-%d %H:%M")
            p = float(r["precip_in"])
        except Exception:
            continue
        if not (2016 <= v.year <= 2025):
            continue
        day[v.date()][v.hour] += p
    dates = sorted(day)
    print(f"\n== {st} {name}: {len(dates)} days with hourly records")
    print(f"{'window':<22}{'season':<9}{'n':>5}{'P(day wet)':>11}{'P(win wet)':>11}{'P(win wet|day wet)':>19}{'false-pos share':>16}{'phi':>6} | 1mm loss: {'P(win>=0.04)':>12}{'P(.|day wet)':>13}{'FP share':>9}{'phi':>6}")
    for wname, hours in WINDOWS.items():
        for season, months in [("all", range(1, 13)), ("May-Sep", (5, 6, 7, 8, 9)), ("Nov-Mar", (11, 12, 1, 2, 3))]:
            Y, D, D4 = [], [], []
            for i, d in enumerate(dates):
                if d.month not in months:
                    continue
                tot = sum(day[d].values())
                wsum = 0.0
                for h in hours:
                    if h < 24:
                        wsum += day[d].get(h, 0.0)
                    else:  # hour 24 = 00h next day
                        nd = dates[i + 1] if i + 1 < len(dates) else None
                        if nd and (nd - d).days == 1:
                            wsum += day[nd].get(h - 24, 0.0)
                Y.append(1 if tot >= 0.01 - 1e-9 else 0)
                D.append(1 if wsum >= 0.01 - 1e-9 else 0)
                D4.append(1 if wsum >= 0.04 - 1e-9 else 0)
            n = len(Y)
            if n < 200 or sum(Y) == 0:
                continue
            py, pd, pd4 = sum(Y) / n, sum(D) / n, sum(D4) / n
            pdy = sum(1 for a, b in zip(Y, D) if a and b) / sum(Y)
            pd4y = sum(1 for a, b in zip(Y, D4) if a and b) / sum(Y)
            print(f"{wname:<22}{season:<9}{n:>5}{py:>11.3f}{pd:>11.3f}{pdy:>19.3f}{1-pdy:>16.3f}{corr(Y, D):>6.2f} | {'':<10}{pd4:>12.3f}{pd4y:>13.3f}{1-pd4y:>9.3f}{corr(Y, D4):>6.2f}")
