"""Global model forecasts for our own weather map: ECMWF IFS and NOAA GFS, 15 days, South Asia.

For each model and forecast step this writes two small PNG "data images" (the browser decodes the pixels):
  a<NNN>.png  R = wind u (m/s), G = wind v (m/s), B = temperature at 2 m (deg C)
  b<NNN>.png  R = rain rate (mm/day, square-root scale), G = sea-level pressure (hPa), B = cloud cover (%)
plus index.json with the grid, the scales, each model's run time and the valid time of every step.

Sources and licences
  ECMWF IFS open data, 0.25 deg  - CC BY 4.0 (credit ECMWF)      via the ecmwf-opendata package
  NOAA GFS 0.25 deg              - US government, public domain   via NOMADS grib filter
Usage: python3 scripts/fetch_models.py OUTDIR
"""
import json
import os
import sys
import time
import traceback
import urllib.request
from datetime import datetime, timedelta, timezone

import numpy as np
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else "mapdata"
LAT_N, LAT_S, LON_W, LON_E, RES = 40.0, 0.0, 55.0, 100.0, 0.5
LATS = np.arange(LAT_N, LAT_S - 1e-6, -RES)      # 81 rows, north first
LONS = np.arange(LON_W, LON_E + 1e-6, RES)       # 91 columns
STEPS = list(range(0, 121, 6)) + list(range(132, 361, 12))   # hours: 6-hourly to day 5, then 12-hourly to day 15
SCALE = {"u": [-40, 40], "v": [-40, 40], "t": [-20, 50], "rain_sqrt_max": 300, "msl": [960, 1040], "cloud": [0, 100]}
UA = {"User-Agent": "gujarat-weather-dashboard (github.com/dipak512login/gujarat-weather)"}
LOG = []


def log(*a):
    msg = " ".join(str(x) for x in a)
    print(msg, flush=True)
    LOG.append(msg)


def q(arr, lo, hi):
    return np.clip(np.round((arr - lo) / (hi - lo) * 255), 0, 255).astype(np.uint8)


def write_step(folder, i, u, v, t, rain, msl, cloud):
    a = np.dstack([q(u, *SCALE["u"]), q(v, *SCALE["v"]), q(t, *SCALE["t"])])
    r = np.clip(np.sqrt(np.maximum(rain, 0) / SCALE["rain_sqrt_max"]) * 255, 0, 255).astype(np.uint8)
    b = np.dstack([r, q(msl, *SCALE["msl"]), q(cloud, *SCALE["cloud"])])
    Image.fromarray(a, "RGB").save(f"{folder}/a{i:03d}.png")
    Image.fromarray(b, "RGB").save(f"{folder}/b{i:03d}.png")


def grib_fields(path):
    """Yield (shortName, step, startStep, values on our grid) for every message in a GRIB file."""
    import eccodes
    with open(path, "rb") as f:
        while True:
            g = eccodes.codes_grib_new_from_file(f)
            if g is None:
                break
            try:
                name = eccodes.codes_get(g, "shortName")
                step = int(eccodes.codes_get(g, "endStep"))
                start = int(eccodes.codes_get(g, "startStep"))
                nj, ni = eccodes.codes_get(g, "Nj"), eccodes.codes_get(g, "Ni")
                lat1, lon1 = eccodes.codes_get(g, "latitudeOfFirstGridPointInDegrees"), eccodes.codes_get(g, "longitudeOfFirstGridPointInDegrees")
                dj, di = eccodes.codes_get(g, "jDirectionIncrementInDegrees"), eccodes.codes_get(g, "iDirectionIncrementInDegrees")
                jpos = eccodes.codes_get(g, "jScansPositively")
                vals = eccodes.codes_get_values(g).reshape(nj, ni)
                lat_axis = lat1 + (np.arange(nj) * dj if jpos else -np.arange(nj) * dj)
                lon_axis = (lon1 + np.arange(ni) * di) % 360
                rows = [int(np.argmin(np.abs(lat_axis - la))) for la in LATS]
                cols = [int(np.argmin(np.abs(lon_axis - (lo % 360)))) for lo in LONS]
                yield name, step, start, vals[np.ix_(rows, cols)]
            finally:
                eccodes.codes_release(g)


def ecmwf(folder):
    from ecmwf_opendata import Client
    client = Client(source="aws")
    run = client.latest(type="fc", step=360, param="2t")          # newest 00 or 12 UTC run that reaches day 15
    log("ECMWF run", run)
    params = ["10u", "10v", "2t", "msl", "tp", "tcc"]
    path = "/tmp/ecmwf.grib2"
    try:
        client.retrieve(date=run, time=run.hour, type="fc", step=STEPS, param=params, target=path)
    except Exception as exc:                                       # cloud cover not offered: go on without it
        log("retrying without tcc:", exc)
        params.remove("tcc")
        client.retrieve(date=run, time=run.hour, type="fc", step=STEPS, param=params, target=path)
    data = {}
    for name, step, start, arr in grib_fields(path):
        data[(name, step)] = arr
    os.remove(path)
    names = {"u": "10u", "v": "10v", "t": "2t", "msl": "msl", "tp": "tp", "cloud": "tcc"}
    return run.replace(tzinfo=timezone.utc), data, names, lambda tp: tp * 1000.0, lambda t: t - 273.15, lambda p: p / 100.0


def gfs(folder):
    now = datetime.now(timezone.utc)
    cycle = None
    for back in range(0, 30, 6):                                   # newest cycle whose day-15 file exists
        c = (now - timedelta(hours=back)).replace(minute=0, second=0, microsecond=0)
        c = c.replace(hour=c.hour - c.hour % 6)
        if nomads(c, 360, probe=True):
            cycle = c
            break
    if not cycle:
        raise RuntimeError("no complete GFS cycle found")
    log("GFS run", cycle)
    data = {}
    for s in STEPS:
        path = nomads(cycle, s)
        for name, step, start, arr in grib_fields(path):
            if name == "tp" and start != 0:                          # keep the accumulation from the start of the run
                continue
            key = {"10u": "10u", "10v": "10v", "2t": "2t", "prmsl": "msl", "tp": "tp", "tcc": "tcc"}.get(name)
            if key:
                data[(key, s)] = arr
        os.remove(path)
        time.sleep(0.6)
    names = {"u": "10u", "v": "10v", "t": "2t", "msl": "msl", "tp": "tp", "cloud": "tcc"}
    return cycle, data, names, lambda tp: tp, lambda t: t - 273.15, lambda p: p / 100.0


def nomads(cycle, step, probe=False):
    d, h = cycle.strftime("%Y%m%d"), cycle.strftime("%H")
    f = f"gfs.t{h}z.pgrb2.0p25.f{step:03d}"
    q_ = (f"file={f}&dir=%2Fgfs.{d}%2F{h}%2Fatmos&subregion=&leftlon={LON_W}&rightlon={LON_E}&toplat={LAT_N}&bottomlat={LAT_S}"
          "&var_UGRD=on&var_VGRD=on&lev_10_m_above_ground=on&var_TMP=on&lev_2_m_above_ground=on"
          "&var_PRMSL=on&lev_mean_sea_level=on&var_APCP=on&lev_surface=on&var_TCDC=on&lev_entire_atmosphere=on")
    url = "https://nomads.ncep.noaa.gov/cgi-bin/filter_gfs_0p25.pl?" + q_
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                body = r.read()
            if probe:
                return body[:4] == b"GRIB"
            path = f"/tmp/gfs_{step:03d}.grib2"
            with open(path, "wb") as fh:
                fh.write(body)
            return path
        except Exception as exc:
            if probe:
                return False
            log(f"GFS f{step:03d} attempt {attempt + 1}: {exc}")
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"GFS f{step:03d} failed")


def build(key, fetch):
    folder = f"{OUT}/{key}"
    os.makedirs(folder, exist_ok=True)
    run, data, n, tp_mm, k2c, pa2hpa = fetch(folder)
    zeros = np.zeros((len(LATS), len(LONS)))
    steps, valid = [], []
    prev_tp, prev_s = None, None
    for s in STEPS:
        if (n["u"], s) not in data or (n["t"], s) not in data:
            log(key, "missing step", s)
            continue
        tp = data.get((n["tp"], s))
        tp = tp_mm(tp) if tp is not None else (prev_tp if prev_tp is not None else zeros)
        if prev_tp is None or s == 0:
            rate = zeros
        else:
            rate = np.maximum(tp - prev_tp, 0) / (s - prev_s) * 24.0   # mm per day, averaged over the interval
        cloud = data.get((n["cloud"], s))
        write_step(folder, len(steps), data[(n["u"], s)], data[(n["v"], s)], k2c(data[(n["t"], s)]), rate,
                   pa2hpa(data.get((n["msl"], s), np.full_like(zeros, 101300.0))),
                   cloud if cloud is not None else zeros)
        steps.append(s)
        valid.append((run + timedelta(hours=s)).strftime("%Y-%m-%dT%H:%MZ"))
        prev_tp, prev_s = tp, s
    log(key, "steps written", len(steps), "cloud" if any(k[0] == n["cloud"] for k in data) else "no cloud")
    return {"run": run.strftime("%Y-%m-%dT%HZ"), "steps": steps, "valid": valid,
            "has_cloud": any(k[0] == n["cloud"] for k in data)}


def main():
    os.makedirs(OUT, exist_ok=True)
    index = {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"),
             "grid": {"lat0": LAT_N, "lon0": LON_W, "res": RES, "nlat": len(LATS), "nlon": len(LONS)},
             "scale": SCALE, "models": {},
             "credit": {"ecmwf": "ECMWF IFS open data, CC BY 4.0", "gfs": "NOAA NCEP GFS, public domain"}}
    for key, fn in (("ecmwf", ecmwf), ("gfs", gfs)):
        t0 = time.time()
        try:
            index["models"][key] = build(key, fn)
        except Exception as exc:
            log(key, "FAILED:", exc)
            log(traceback.format_exc()[-1500:])
        log(key, f"{time.time() - t0:.0f}s")
    with open(f"{OUT}/index.json", "w") as f:
        json.dump(index, f, separators=(",", ":"))
    with open(f"{OUT}/log.txt", "w") as f:
        f.write("\n".join(LOG)[-20000:])


if __name__ == "__main__":
    main()
