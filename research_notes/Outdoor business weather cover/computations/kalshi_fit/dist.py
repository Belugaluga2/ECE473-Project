"""Great-circle distance from Kalshi settlement stations (api.weather.gov coords) to dining districts (OSM Nominatim)."""
import json
import math
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="ascii", errors="replace")
UA = {"User-Agent": "weather-distance-research/1.0", "Accept": "application/json"}
PLAN = {
    "KNYC": ["Times Square, Manhattan, New York", "East Village, Manhattan, New York", "Financial District, Manhattan, New York",
             "Williamsburg, Brooklyn, New York", "Astoria, Queens, New York", "Downtown Brooklyn, New York", "Flushing, Queens, New York"],
    "KORD": ["River North, Chicago, Illinois", "West Loop, Chicago, Illinois", "Wicker Park, Chicago, Illinois", "Lincoln Park, Chicago, Illinois"],
    "KMDW": ["River North, Chicago, Illinois", "West Loop, Chicago, Illinois", "Wicker Park, Chicago, Illinois", "Lincoln Park, Chicago, Illinois"],
    "KMIA": ["South Beach, Miami Beach, Florida", "Wynwood, Miami, Florida", "Brickell, Miami, Florida", "Coconut Grove, Miami, Florida"],
    "KLAX": ["Downtown Los Angeles, California", "Santa Monica, California", "West Hollywood, California", "Venice, Los Angeles, California", "Pasadena, California"],
    "KSFO": ["Mission District, San Francisco, California", "North Beach, San Francisco, California"],
    "KDCA": ["Dupont Circle, Washington, DC", "Georgetown, Washington, DC"],
    "KHOU": ["Montrose, Houston, Texas", "Downtown Houston, Texas"],
    "KBOS": ["North End, Boston, Massachusetts", "Back Bay, Boston, Massachusetts"],
    "KPHL": ["Rittenhouse Square, Philadelphia, Pennsylvania", "Fishtown, Philadelphia, Pennsylvania"],
    "KAUS": ["Sixth Street, Austin, Texas", "South Congress, Austin, Texas"],
    "KSEA": ["Capitol Hill, Seattle, Washington", "Pike Place Market, Seattle, Washington"],
    "KDEN": ["LoDo, Denver, Colorado"],
    "KDFW": ["Deep Ellum, Dallas, Texas", "Uptown, Dallas, Texas"],
    "KATL": ["Midtown, Atlanta, Georgia"],
    "KMSY": ["French Quarter, New Orleans, Louisiana"],
    "KLAS": ["Las Vegas Strip, Nevada"],
    "KSAN": ["Gaslamp Quarter, San Diego, California"],
    "KMSP": ["North Loop, Minneapolis, Minnesota"],
    "KPHX": ["Old Town Scottsdale, Arizona", "Downtown Phoenix, Arizona"],
}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode())


def hav(lat1, lon1, lat2, lon2):
    R = 3958.8
    p1, p2 = math.radians(lat1), math.radians(lat2)
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


print("pulled", datetime.now(timezone.utc).isoformat())
cache = {}
for st, places in PLAN.items():
    try:
        d = get(f"https://api.weather.gov/stations/{st}")
        lon, lat = d["geometry"]["coordinates"]
        name = d["properties"]["name"]
    except Exception as e:  # noqa
        print(st, "station lookup failed", e)
        continue
    print(f"\n{st} {name} ({lat:.4f}, {lon:.4f})")
    for p in places:
        if p not in cache:
            try:
                r = get("https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": p, "format": "json", "limit": 1}))
                cache[p] = (float(r[0]["lat"]), float(r[0]["lon"]), r[0].get("display_name", "")[:70]) if r else None
            except Exception as e:  # noqa
                cache[p] = None
            time.sleep(1.1)
        c = cache[p]
        if not c:
            print(f"   {p:<50} geocode failed")
            continue
        print(f"   {p:<50} {hav(lat, lon, c[0], c[1]):>5.1f} mi   ({c[0]:.4f}, {c[1]:.4f}) {c[2]}")
