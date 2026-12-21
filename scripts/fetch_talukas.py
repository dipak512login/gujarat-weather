"""7-day weather for every taluka headquarters, from Open-Meteo (same models as the districts:
ECMWF IFS, with Open-Meteo best match only where ECMWF has no value).

Writes data/talukas.json, kept small on purpose (it is committed every run):
  days         the 7 dates
  h0           the first hour of the hourly arrays (IST, next 30 hours)
  t[key]       key "district/slug" (district headquarters: "district/*English name"):
               mx, mn       daily max / min temperature (whole °C)
               pp, ps       daily rain chance (%) and rain amount (mm, one decimal)
               w            daily highest wind (km/h)
               c            daily weather code
               fd           early-morning dew or fog each day: 0 none, 1 dew, 2 fog
               ht, hc, hw   next 30 hours: temperature, weather code, wind

Runs at most every 6 hours (the forecast models update about that often), to stay well inside
Open-Meteo's free daily limit. Locations: data/talukas_geo.json.
"""
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(__file__))
from common import get, now_iso, save  # noqa: E402
from fetch_weather import FALLBACK, FC, MAIN, pick, url  # noqa: E402
from talukas_list import all_rows, key  # noqa: E402

IST = timezone(timedelta(hours=5, minutes=30))
OUT = "data/talukas.json"
DAILY = ["weather_code", "temperature_2m_max", "temperature_2m_min", "precipitation_probability_max",
         "precipitation_sum", "wind_speed_10m_max"]
HOURLY = ["temperature_2m", "weather_code", "wind_speed_10m", "relative_humidity_2m", "cloud_cover"]
BATCH = 90
PAUSE = 40   # seconds between requests: Open-Meteo's free tier allows 600 location-calls a minute


def fresh_enough():
    try:
        old = json.load(open(OUT, encoding="utf-8"))
        age = datetime.now(timezone.utc) - datetime.fromisoformat(old["fetched_at"])
        return age < timedelta(hours=5, minutes=30) and "--force" not in sys.argv
    except Exception:
        return False


def fog_dew(h, day):
    """0 none, 1 dew, 2 fog, judged from midnight to 9 am of that day."""
    best = 0
    for i, t in enumerate(h["time"]):
        if not t.startswith(day) or int(t[11:13]) > 9:
            continue
        code, rh, w, cc = h["weather_code"][i], h["relative_humidity_2m"][i], h["wind_speed_10m"][i], h["cloud_cover"][i]
        if None in (rh, w):
            continue
        if code in (45, 48) or (rh >= 96 and w <= 8):
            return 2
        if rh >= 88 and w <= 10 and (cc is None or cc <= 50):
            best = 1
    return best


def r0(v):
    return None if v is None else round(v)


def main():
    if fresh_enough():
        print("talukas: data less than 6 hours old, not fetched")
        return
    geo = json.load(open("data/talukas_geo.json", encoding="utf-8"))
    time.sleep(PAUSE)   # the district requests just ran: let the per-minute allowance refill
    keys = [key(d, s, en) for d, s, en, *_ in all_rows()]
    keys = list(dict.fromkeys(k for k in keys if k in geo))
    now = datetime.now(IST).strftime("%Y-%m-%dT%H:00")
    out, days = {}, None
    for b in range(0, len(keys), BATCH):
        part = keys[b:b + BATCH]
        lat = ",".join(str(geo[k][0]) for k in part)
        lon = ",".join(str(geo[k][1]) for k in part)
        params = dict(latitude=lat, longitude=lon, daily=",".join(DAILY), hourly=",".join(HOURLY), forecast_days=8)
        resp, two = None, True
        for wait in (0, 70, 70):       # a "too many requests" answer clears within a minute
            time.sleep(wait)
            try:
                resp = get(url(FC, models=f"{MAIN},{FALLBACK}", **params), tries=1)
                break
            except Exception as exc:
                print("talukas: request failed:", str(exc)[:120])
        if resp is None:
            print("talukas: ECMWF request failed three times, best match only")
            time.sleep(70)
            resp, two = get(url(FC, **params), tries=2), False
        resp = resp if isinstance(resp, list) else [resp]
        if len(resp) != len(part):
            raise SystemExit(f"talukas: expected {len(part)} places, got {len(resp)}")
        for k, loc in zip(part, resp):
            d, h = loc["daily"], loc["hourly"]
            if two:
                d = {"time": d["time"], **{v: pick(d, v) for v in DAILY}}
                h = {"time": h["time"], **{v: pick(h, v) for v in HOURLY}}
            today = now[:10]
            i0 = d["time"].index(today) if today in d["time"] else 0
            rng = range(i0, i0 + 7)
            days = days or [d["time"][i] for i in rng]
            j0 = h["time"].index(now) if now in h["time"] else 0
            hs = slice(j0, j0 + 30)
            out[k] = {
                "mx": [r0(d["temperature_2m_max"][i]) for i in rng],
                "mn": [r0(d["temperature_2m_min"][i]) for i in rng],
                "pp": [r0(d["precipitation_probability_max"][i]) for i in rng],
                "ps": [None if d["precipitation_sum"][i] is None else round(d["precipitation_sum"][i], 1) for i in rng],
                "w": [r0(d["wind_speed_10m_max"][i]) for i in rng],
                "c": [d["weather_code"][i] for i in rng],
                "fd": [fog_dew(h, d["time"][i]) for i in rng],
                "ht": [r0(v) for v in h["temperature_2m"][hs]],
                "hc": h["weather_code"][hs],
                "hw": [r0(v) for v in h["wind_speed_10m"][hs]],
            }
        time.sleep(PAUSE)
    save(OUT, {"fetched_at": now_iso(), "source": "ECMWF IFS via Open-Meteo (CC BY 4.0)", "days": days, "h0": now, "t": out})


if __name__ == "__main__":
    main()
