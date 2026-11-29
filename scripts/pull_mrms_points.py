"""Pull NOAA MRMS daily rainfall at the project's farm, station and New York points (doc 40).

Why. On 2026-11-19 Kalshi certified custom rain contracts that settle on NOAA's Multi-Radar/
Multi-Sensor (MRMS) Multi-Sensor QPE Pass 2 product for the 0.01-degree grid cell containing any
point in the contiguous United States (rulebook USPRECIPTOTAL2). The project's monthly-rain
contracts settle on an airport gauge 26 to 55 miles from the farm. This script collects what the
new contracts would have settled on at each farm, so doc 40 can compare it with the airport gauge.

What it downloads. One file a day from NOAA's public archive (Open Data Dissemination, Amazon S3
bucket noaa-mrms-pds, no login): the 24-hour Pass 2 accumulation ending 06:00 UTC, which is local
midnight in Central Standard Time (one hour off in the Mountain and Eastern zones). Each file is
about 3 MB and is deleted after its points are read. The archive starts on 2020-10-14.

For every point it records the value of the grid cell containing the point and, for farm points,
the mean over the farm's 0.25-degree PRF grid cell (625 MRMS cells).

Run from the repo root (needs the `eccodes` package, which is not a project dependency:
`pip install eccodes`):

    python scripts/pull_mrms_points.py [--start 2020-10-15] [--end 2026-10-31] [--hour 6]
                                       [--workers 6] [--refresh]

Outputs:
    data/raw/mrms/mrms_daily_points.csv        one row per day and point (gitignored; reruns
                                               skip days already present unless --refresh)
    data/processed/mrms_daily_points.csv       the same file, committed (about 2 MB) so doc 40
                                               reproduces without the download
About 2,200 files and 6.5 GB of transfer for the full period; 15 to 25 minutes with 6 workers.
"""
from __future__ import annotations

import argparse
import gzip
import os
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "mrms"
PROCESSED = ROOT / "data" / "processed"
BUCKET = "https://noaa-mrms-pds.s3.amazonaws.com"
PRODUCT = "MultiSensor_QPE_24H_Pass2_00.00"
CENTRAL_PARK = (40.779, -73.969)          # the point named in Kalshi's referenced contract
HALF_CELL = 0.125                         # PRF grid cells are 0.25 degrees


def points() -> pd.DataFrame:
    """Farm points (farms.yaml), their PRF grid centres and stations (study_grids.csv), Central Park."""
    farms = yaml.safe_load((ROOT / "data" / "scenarios" / "farms.yaml").read_text(encoding="utf-8"))
    farms = farms["farms"] if isinstance(farms, dict) else farms
    grids = pd.read_csv(PROCESSED / "study_grids.csv")
    rows = []
    for g in grids.itertuples():
        rows.append({"point_id": f"{g.site}_{g.role}", "kind": g.role, "site": g.site, "lat": g.lat, "lon": g.lon,
                     "grid_id": int(g.grid_id), "grid_lat": g.grid_center_lat, "grid_lon": g.grid_center_lon})
    site_grid = {(g.site, g.role): g for g in grids.itertuples()}
    for f in farms:
        g = site_grid.get((f["site"], "farm"))
        rows.append({"point_id": f["farm_id"], "kind": "farm", "site": f["site"], "lat": f["lat"], "lon": f["lon"],
                     "grid_id": int(g.grid_id) if g is not None else -1,
                     "grid_lat": g.grid_center_lat if g is not None else np.nan,
                     "grid_lon": g.grid_center_lon if g is not None else np.nan})
    rows.append({"point_id": "NYC_central_park", "kind": "station", "site": "NYC", "lat": CENTRAL_PARK[0],
                 "lon": CENTRAL_PARK[1], "grid_id": -1, "grid_lat": np.nan, "grid_lon": np.nan})
    return pd.DataFrame(rows).drop_duplicates("point_id").reset_index(drop=True)


def url_for(day: date, hour: int) -> str:
    stamp = f"{day:%Y%m%d}-{hour:02d}0000"
    return f"{BUCKET}/CONUS/{PRODUCT}/{day:%Y%m%d}/MRMS_{PRODUCT}_{stamp}.grib2.gz"


def read_grid(raw: bytes):
    """Decode one MRMS GRIB2 message: (values[nj, ni] in mm, north latitude, west longitude 0-360, step)."""
    import eccodes
    with tempfile.NamedTemporaryFile(suffix=".grib2", delete=False) as tmp:
        tmp.write(raw)
        name = tmp.name
    try:
        with open(name, "rb") as f:
            gid = eccodes.codes_grib_new_from_file(f)
            ni, nj = eccodes.codes_get(gid, "Ni"), eccodes.codes_get(gid, "Nj")
            lat0 = eccodes.codes_get(gid, "latitudeOfFirstGridPointInDegrees")
            lon0 = eccodes.codes_get(gid, "longitudeOfFirstGridPointInDegrees")
            step = eccodes.codes_get(gid, "iDirectionIncrementInDegrees")
            vals = eccodes.codes_get_values(gid).reshape(nj, ni)
            eccodes.codes_release(gid)
    finally:
        os.unlink(name)
    return vals, lat0, lon0, step


def cell_index(lat: float, lon: float, lat0: float, lon0: float, step: float) -> tuple[int, int]:
    """Row and column of the cell whose centre is nearest the point (cells are `step` wide, centred on the
    grid coordinates, rows north to south, longitudes 0-360)."""
    return int(round((lat0 - lat) / step)), int(round(((lon % 360.0) - lon0) / step))


def sample(vals, lat0, lon0, step, pts: pd.DataFrame) -> list[tuple[str, float, float]]:
    out = []
    for p in pts.itertuples():
        j, i = cell_index(p.lat, p.lon, lat0, lon0, step)
        v = float(vals[j, i])
        v = np.nan if v < 0 else v                               # negative codes mean no coverage
        g = np.nan
        if p.kind == "farm" and np.isfinite(p.grid_lat):
            j0, i0 = cell_index(p.grid_lat + HALF_CELL, p.grid_lon - HALF_CELL, lat0, lon0, step)
            j1, i1 = cell_index(p.grid_lat - HALF_CELL, p.grid_lon + HALF_CELL, lat0, lon0, step)
            box = vals[j0:j1, i0:i1]
            box = box[box >= 0]
            g = float(box.mean()) if box.size else np.nan
        out.append((p.point_id, v, g))
    return out


def one_day(day: date, hour: int, pts: pd.DataFrame) -> list[dict]:
    """Rows for one day; NaN values if the file is missing after three tries."""
    last = ""
    for attempt in range(3):
        try:
            r = requests.get(url_for(day, hour), timeout=120)
            if r.status_code == 404:
                last = "404"
                break
            r.raise_for_status()
            vals, lat0, lon0, step = read_grid(gzip.decompress(r.content))
            return [{"date": day.isoformat(), "point_id": pid, "mm_point": v, "mm_prf_cell": g, "status": "ok"}
                    for pid, v, g in sample(vals, lat0, lon0, step, pts)]
        except Exception as e:                                   # noqa: BLE001  (retry any transfer or decode error)
            last = type(e).__name__
            time.sleep(2 * (attempt + 1))
    return [{"date": day.isoformat(), "point_id": p, "mm_point": np.nan, "mm_prf_cell": np.nan, "status": last}
            for p in pts["point_id"]]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--start", default="2020-10-15")
    ap.add_argument("--end", default="2026-10-31")
    ap.add_argument("--hour", type=int, default=6, help="UTC hour the 24-hour accumulation ends")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--refresh", action="store_true")
    a = ap.parse_args(argv)

    RAW.mkdir(parents=True, exist_ok=True)
    out = RAW / "mrms_daily_points.csv"
    pts = points()
    have = pd.read_csv(out) if out.exists() and not a.refresh else pd.DataFrame(
        columns=["date", "point_id", "mm_point", "mm_prf_cell", "status"])
    done = set(have.loc[have["status"] == "ok", "date"])
    days = [d for d in (date.fromisoformat(a.start) + timedelta(n) for n in
                        range((date.fromisoformat(a.end) - date.fromisoformat(a.start)).days + 1))
            if d.isoformat() not in done]
    print(f"{len(pts)} points, {len(days)} days to fetch ({len(done)} already saved)", flush=True)
    rows, t0 = [], time.time()
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        futs = [ex.submit(one_day, d, a.hour, pts) for d in days]
        for n, f in enumerate(as_completed(futs), 1):
            rows += f.result()
            if n % 100 == 0 or n == len(futs):
                print(f"{n}/{len(futs)} days, {time.time() - t0:.0f} s", flush=True)
                pd.concat([have[have["status"] == "ok"], pd.DataFrame(rows)]).sort_values(
                    ["date", "point_id"]).to_csv(out, index=False)
    allrows = pd.concat([have[have["status"] == "ok"], pd.DataFrame(rows)]).sort_values(["date", "point_id"])
    allrows.to_csv(out, index=False)
    allrows.to_csv(PROCESSED / "mrms_daily_points.csv", index=False, float_format="%.2f")
    bad = allrows[allrows["status"] != "ok"]["date"].nunique()
    print(f"wrote {out} and data/processed/mrms_daily_points.csv: {allrows['date'].nunique()} days, "
          f"{bad} without a file", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
