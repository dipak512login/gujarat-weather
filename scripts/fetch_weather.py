"""Weather, soil and air quality for every Gujarat district, from Open-Meteo.

Writes:
  data/summary.json      all districts: current conditions, 7-day daily forecast,
                         current air quality, last-30-days rain and growing degree days
  data/d/<slug>.json     one district: next 48 hours, hour by hour (weather, soil, AQI)

LIVE API: Open-Meteo forecast + air-quality APIs. With the repository secret
OPENMETEO_API_KEY set, the commercial "customer-" endpoints are used instead.
"""
import os
import urllib.parse
from datetime import datetime, timedelta, timezone

from common import DISTRICTS, get, now_iso, save

KEY = os.environ.get("OPENMETEO_API_KEY", "").strip()
FC = "https://customer-api.open-meteo.com/v1/forecast" if KEY else "https://api.open-meteo.com/v1/forecast"
AQ = ("https://customer-air-quality-api.open-meteo.com/v1/air-quality" if KEY
      else "https://air-quality-api.open-meteo.com/v1/air-quality")
IST = timezone(timedelta(hours=5, minutes=30))

LAT = ",".join(str(d[2]) for d in DISTRICTS)
LON = ",".join(str(d[3]) for d in DISTRICTS)

DAILY = ["weather_code", "temperature_2m_max", "temperature_2m_min", "apparent_temperature_max",
         "apparent_temperature_min", "relative_humidity_2m_max", "relative_humidity_2m_min",
         "dew_point_2m_mean", "wind_speed_10m_max", "wind_gusts_10m_max", "wind_direction_10m_dominant",
         "precipitation_probability_max", "precipitation_sum", "uv_index_max",
         "shortwave_radiation_sum", "et0_fao_evapotranspiration", "sunrise", "sunset"]
CURRENT = ["temperature_2m", "apparent_temperature", "relative_humidity_2m", "dew_point_2m",
           "wind_speed_10m", "wind_direction_10m", "wind_gusts_10m", "visibility", "weather_code",
           "precipitation", "is_day"]
HOURLY = ["temperature_2m", "apparent_temperature", "relative_humidity_2m", "dew_point_2m",
          "precipitation_probability", "precipitation", "weather_code", "visibility",
          "wind_speed_10m", "wind_gusts_10m", "wind_direction_10m", "uv_index", "is_day",
          "soil_moisture_0_to_1cm", "soil_moisture_3_to_9cm", "soil_moisture_9_to_27cm",
          "soil_temperature_0cm", "soil_temperature_6cm", "soil_temperature_18cm",
          "shortwave_radiation", "et0_fao_evapotranspiration"]


def url(base, **params):
    if KEY:
        params["apikey"] = KEY
    params.setdefault("latitude", LAT)
    params.setdefault("longitude", LON)
    params.setdefault("timezone", "Asia/Kolkata")
    return base + "?" + urllib.parse.urlencode(params, safe=",")


def as_list(x):
    return x if isinstance(x, list) else [x]


def check(resp, what):
    resp = as_list(resp)
    if len(resp) != len(DISTRICTS):
        raise SystemExit(f"{what}: expected {len(DISTRICTS)} locations, got {len(resp)}")
    return resp


MAIN = "ecmwf_ifs"        # ECMWF IFS HRES 9 km: the main model
FALLBACK = "best_match"   # Open-Meteo's best model mix, only where ECMWF has no value (e.g. rain probability, UV)
AI_MODELS = ["ecmwf_aifs025_single", "ecmwf_aifs025"]  # ECMWF's AI model (AIFS); first name that works
STATS = {}


def pick(sec, var):
    """Prefer the ECMWF value; fall back to best_match element by element."""
    a, b = sec.get(f"{var}_{MAIN}"), sec.get(f"{var}_{FALLBACK}")
    if a is None and b is None:
        return sec.get(var)
    if isinstance(a, list) or isinstance(b, list):
        a = a or [None] * len(b or [])
        b = b or [None] * len(a)
        out = [x if x is not None else y for x, y in zip(a, b)]
        st = STATS.setdefault(var, [0, 0])
        st[0] += sum(1 for x in a if x is not None)
        st[1] += sum(1 for x, y in zip(a, b) if x is None and y is not None)
        return out
    return a if a is not None else b


def merged(what, sections, **params):
    """One request for both models, merged per value. Falls back to best_match alone if that fails."""
    try:
        resp = check(get(url(FC, models=f"{MAIN},{FALLBACK}", **params)), what)
        for loc in resp:
            for sec_name, names in sections.items():
                sec = loc.get(sec_name) or {}
                new = {"time": sec.get("time")} if "time" in sec else {}
                for v in names:
                    new[v] = pick(sec, v)
                loc[sec_name] = new
        return resp, MAIN
    except Exception as exc:
        print(f"{what}: ECMWF request failed ({exc}); using best_match")
        return check(get(url(FC, **params)), what), FALLBACK


def ai_compare():
    """Daily max/min temperature and rain from ECMWF's IFS and its AI model, for an agreement check."""
    for m in AI_MODELS:
        try:
            r = check(get(url(FC, models=f"{MAIN},{m}", daily="temperature_2m_max,temperature_2m_min,precipitation_sum",
                              forecast_days=7), tries=2), "ai")
            out = []
            for loc in r:
                d = loc["daily"]
                out.append({k: {"tmax": d.get(f"temperature_2m_max_{mm}"), "tmin": d.get(f"temperature_2m_min_{mm}"),
                                "rain": d.get(f"precipitation_sum_{mm}")} for k, mm in (("ifs", MAIN), ("ai", m))})
            if any(o["ai"]["tmax"] for o in out):
                return out, m
        except Exception as exc:
            print("AI model", m, "failed:", exc)
    return None, None


def main():
    daily, model = merged("daily", {"daily": DAILY, "current": CURRENT}, daily=",".join(DAILY),
                          current=",".join(CURRENT), forecast_days=7)
    hourly, _ = merged("hourly", {"hourly": HOURLY}, hourly=",".join(HOURLY), forecast_hours=48)
    past, _ = merged("past", {"daily": ["precipitation_sum", "temperature_2m_max", "temperature_2m_min"]},
                     daily="precipitation_sum,temperature_2m_max,temperature_2m_min", past_days=30, forecast_days=1)
    cmp, ai_model = ai_compare()
    try:  # 16-day outlook (best available model per place); days 8-16 are shown as a rough guide only
        ext = check(get(url(FC, daily="weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,precipitation_sum",
                            forecast_days=16)), "ext")
    except (Exception, SystemExit) as exc:  # optional
        print("16-day outlook unavailable:", exc)
        ext = [None] * len(DISTRICTS)
    try:
        aq = check(get(url(AQ, current="us_aqi,pm2_5,pm10", hourly="us_aqi,pm2_5", forecast_days=3)), "aqi")
    except Exception as exc:  # air quality is optional: keep going without it
        print("air quality unavailable:", exc)
        aq = [None] * len(DISTRICTS)

    hour_now = datetime.now(IST).strftime("%Y-%m-%dT%H:00")
    out = []
    for i, (slug, name, _, _) in enumerate(DISTRICTS):
        p = past[i]["daily"]
        rain = [v or 0 for v in p["precipitation_sum"][:30]]
        gdd = [max(0, ((hi or 0) + (lo or 0)) / 2 - 10)
               for hi, lo in zip(p["temperature_2m_max"][:30], p["temperature_2m_min"][:30])]
        a = aq[i] or {}
        out.append({
            "daily": daily[i]["daily"],
            "current": daily[i].get("current"),
            "aqi": a.get("current"),
            "past30": {"rain_mm": round(sum(rain), 1), "rain_days": sum(1 for v in rain if v >= 2.5),
                       "gdd_base10": round(sum(gdd), 1)},
            # model values to set beside IMD's measurements: yesterday's max, today's min
            "model_check": {"yday_max": p["temperature_2m_max"][29] if len(p["temperature_2m_max"]) > 29 else None,
                            "today_min": p["temperature_2m_min"][30] if len(p["temperature_2m_min"]) > 30 else None},
            "cmp": cmp[i] if cmp else None,
            "ext": (ext[i] or {}).get("daily"),
            "yday": {"max": p["temperature_2m_max"][29] if len(p["temperature_2m_max"]) > 29 else None,
                     "min": p["temperature_2m_min"][29] if len(p["temperature_2m_min"]) > 29 else None,
                     "rain": p["precipitation_sum"][29] if len(p["precipitation_sum"]) > 29 else None},
        })
        # per-district hourly file, next 48 hours, with matching hourly AQI
        h = hourly[i]["hourly"]
        ah = (a.get("hourly") or {})
        amap = {t: (ah.get("us_aqi", [None] * len(ah.get("time", [])))[k], ah.get("pm2_5", [None] * len(ah.get("time", [])))[k])
                for k, t in enumerate(ah.get("time", [])) if t >= hour_now}
        h["us_aqi"] = [amap.get(t, (None, None))[0] for t in h["time"]]
        h["pm2_5"] = [amap.get(t, (None, None))[1] for t in h["time"]]
        save(f"data/d/{slug}.json", {"fetched_at": now_iso(), "district": name, "hourly": h})

    share = {k: round(v[0] / (v[0] + v[1]), 2) if (v[0] + v[1]) else None for k, v in STATS.items()}
    save("data/summary.json", {"fetched_at": now_iso(),
                               "source": "ECMWF IFS 9 km via Open-Meteo (CC BY 4.0), gaps filled by Open-Meteo best match; air quality: CAMS",
                               "model": model, "ai_model": ai_model, "ecmwf_share": share,
                               "districts": [d[1] for d in DISTRICTS], "data": out})


if __name__ == "__main__":
    main()
