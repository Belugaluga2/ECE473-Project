"""How often does a 'wet day' (daily total) actually have rain during service hours?

Hourly ASOS precipitation from the Iowa Environmental Mesonet (IEM) hourly-precip service.
Usage: python -I hourly_rain.py <out_json>
Only station id, network and dates are sent.
"""
import csv
import io
import json
import sys
import urllib.parse
import urllib.request
from collections import defaultdict

STATIONS = [
    ("New York (Central Park)", "NY_ASOS", "NYC", "America/New_York"),
    ("Boston (Logan)", "MA_ASOS", "BOS", "America/New_York"),
    ("Washington (Reagan)", "VA_ASOS", "DCA", "America/New_York"),
    ("Chicago (O'Hare)", "IL_ASOS", "ORD", "America/Chicago"),
    ("Atlanta", "GA_ASOS", "ATL", "America/New_York"),
    ("Miami", "FL_ASOS", "MIA", "America/New_York"),
    ("Dallas-Fort Worth", "TX_ASOS", "DFW", "America/Chicago"),
    ("Denver", "CO_ASOS", "DEN", "America/Denver"),
]
Y0, Y1 = 2010, 2025
SERVICE = range(11, 22)   # hours starting 11:00 .. 21:00  (11am-10pm)
DINNER = range(17, 22)    # 5pm-10pm
LUNCH = range(11, 15)     # 11am-3pm


def fetch(network, station, tz, year):
    q = urllib.parse.urlencode({
        "network": network, "station": station, "tz": tz,
        "year1": year, "month1": 5, "day1": 1, "year2": year, "month2": 10, "day2": 1,
    })
    url = "https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py?" + q
    req = urllib.request.Request(url, headers={"User-Agent": "python-urllib"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8", "replace")


out = {}
for city, net, stn, tz in STATIONS:
    days = defaultdict(lambda: [0.0] * 24)
    nrows = 0
    err = None
    for y in range(Y0, Y1 + 1):
        try:
            txt = fetch(net, stn, tz, y)
        except Exception as e:  # noqa: BLE001
            err = str(e)
            continue
        rd = csv.DictReader(io.StringIO(txt))
        for row in rd:
            v = row.get("valid") or ""
            p = row.get("precip_in") or row.get("precip") or ""
            try:
                p = float(p)
            except ValueError:
                continue
            if len(v) < 13:
                continue
            d, h = v[:10], int(v[11:13])
            if not ("05" <= d[5:7] <= "09"):
                continue
            days[d][h] += p
            nrows += 1
    if not days:
        out[city] = {"error": err or "no data", "rows": nrows}
        continue
    res = {"rows": nrows, "days_with_any_record": len(days)}
    for thr in (0.01, 0.10, 0.25):
        wet = [h for h in days.values() if sum(h) >= thr - 1e-9]
        n = len(wet)
        if not n:
            continue
        svc_any = sum(1 for h in wet if sum(h[i] for i in SERVICE) >= 0.01 - 1e-9)
        din_any = sum(1 for h in wet if sum(h[i] for i in DINNER) >= 0.01 - 1e-9)
        lun_any = sum(1 for h in wet if sum(h[i] for i in LUNCH) >= 0.01 - 1e-9)
        svc_share = sum(sum(h[i] for i in SERVICE) for h in wet) / sum(sum(h) for h in wet)
        din_share = sum(sum(h[i] for i in DINNER) for h in wet) / sum(sum(h) for h in wet)
        wet_hours_svc = sum(sum(1 for i in SERVICE if h[i] >= 0.01 - 1e-9) for h in wet) / n
        res[f"daily>={thr:.2f}in"] = {
            "wet_days_per_season": round(n / (Y1 - Y0 + 1), 1),
            "pct_with_rain_11am_10pm": round(100 * svc_any / n),
            "pct_with_rain_5pm_10pm": round(100 * din_any / n),
            "pct_with_rain_11am_3pm": round(100 * lun_any / n),
            "share_of_rain_volume_11am_10pm_pct": round(100 * svc_share),
            "share_of_rain_volume_5pm_10pm_pct": round(100 * din_share),
            "mean_wet_hours_of_11_service_hours": round(wet_hours_svc, 1),
        }
    out[city] = res
    print(city, json.dumps(res))

with open(sys.argv[1], "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
