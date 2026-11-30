"""Patio-season wet-day counts from NOAA daily station records via the ACIS web service.

Usage: python -I rain_days.py <out_json>
No personal data is sent: only station id, dates and element name.
"""
import json
import statistics as st
import sys
import urllib.request
from datetime import date

STATIONS = {
    "New York (Central Park)": "KNYC",
    "Boston (Logan)": "KBOS",
    "Philadelphia": "KPHL",
    "Washington (Reagan)": "KDCA",
    "Chicago (O'Hare)": "KORD",
    "Minneapolis": "KMSP",
    "Atlanta": "KATL",
    "Miami": "KMIA",
    "Dallas-Fort Worth": "KDFW",
    "Austin (Camp Mabry)": "KATT",
    "Denver": "KDEN",
    "Seattle": "KSEA",
    "San Francisco (SFO)": "KSFO",
    "Los Angeles (LAX)": "KLAX",
}
Y0, Y1 = 1996, 2025
THRESH = [0.01, 0.10, 0.25, 0.50]


def fetch(sid):
    body = json.dumps({
        "sid": sid, "sdate": f"{Y0}-01-01", "edate": f"{Y1}-12-31",
        "elems": [{"name": "pcpn"}], "meta": ["name"],
    }).encode()
    req = urllib.request.Request(
        "https://data.rcc-acis.org/StnData", data=body,
        headers={"Content-Type": "application/json", "User-Agent": "python-urllib"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)


def val(s):
    if s == "T":
        return 0.0
    try:
        return float(s)
    except ValueError:
        return None  # missing


def summarize(xs):
    m = st.mean(xs)
    sd = st.stdev(xs)
    return {"mean": round(m, 1), "sd": round(sd, 1), "cv": round(sd / m, 2) if m else None,
            "min": min(xs), "max": max(xs)}


out = {}
for city, sid in STATIONS.items():
    try:
        d = fetch(sid)
    except Exception as e:  # noqa: BLE001
        out[city] = {"error": str(e)}
        continue
    rows = d["data"]
    res = {"station": d.get("meta", {}).get("name"), "sid": sid}
    for label, months in (("May-Sep", range(5, 10)), ("Apr-Oct", range(4, 11))):
        per_year = {t: [] for t in THRESH}
        wk = {t: [] for t in (0.01, 0.10)}  # Fri-Sun wet days
        wk_n = []
        miss_total = 0
        for y in range(Y0, Y1 + 1):
            cnt = {t: 0 for t in THRESH}
            wcnt = {t: 0 for t in wk}
            nwk = 0
            miss = 0
            for ds, ps in rows:
                yy, mm, dd = map(int, ds.split("-"))
                if yy != y or mm not in months:
                    continue
                p = val(ps)
                dow = date(yy, mm, dd).weekday()  # Mon=0
                is_wk = dow in (4, 5, 6)
                nwk += is_wk
                if p is None:
                    miss += 1
                    continue
                for t in THRESH:
                    if p >= t:
                        cnt[t] += 1
                for t in wk:
                    if is_wk and p >= t:
                        wcnt[t] += 1
            miss_total += miss
            for t in THRESH:
                per_year[t].append(cnt[t])
            for t in wk:
                wk[t].append(wcnt[t])
            wk_n.append(nwk)
        res[label] = {
            "missing_days_total": miss_total,
            "wet_days": {f">={t:.2f}in": summarize(per_year[t]) for t in THRESH},
            "weekend_FriSatSun_wet_days": {f">={t:.2f}in": summarize(wk[t]) for t in wk},
            "weekend_days_per_season": round(st.mean(wk_n), 1),
        }
    out[city] = res

with open(sys.argv[1], "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)

# compact print
for city, r in out.items():
    if "error" in r:
        print(city, "ERROR", r["error"])
        continue
    for label in ("May-Sep", "Apr-Oct"):
        w = r[label]["wet_days"]
        k = r[label]["weekend_FriSatSun_wet_days"]
        print(f"{city:26s} {label} miss={r[label]['missing_days_total']:3d} | "
              + " | ".join(f"{t}: {v['mean']}+/-{v['sd']} [{v['min']}-{v['max']}] cv={v['cv']}" for t, v in w.items())
              + f" || wkend>=0.01: {k['>=0.01in']['mean']}+/-{k['>=0.01in']['sd']} [{k['>=0.01in']['min']}-{k['>=0.01in']['max']}]"
              + f" wkend>=0.10: {k['>=0.10in']['mean']}+/-{k['>=0.10in']['sd']} [{k['>=0.10in']['min']}-{k['>=0.10in']['max']}]")
