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
ENS = ("https://customer-ensemble-api.open-meteo.com/v1/ensemble" if KEY
       else "https://ensemble-api.open-meteo.com/v1/ensemble")
IST = timezone(timedelta(hours=5, minutes=30))

LAT = ",".join(str(d[2]) for d in DISTRICTS)
LON = ",".join(str(d[3]) for d in DISTRICTS)

DAILY = ["weather_code", "cloud_cover_mean", "temperature_2m_max", "temperature_2m_min", "apparent_temperature_max",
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


OTHER_MODELS = [("icon", "icon_global"), ("gfs", "gfs_global"), ("ukmo", "ukmo_global_deterministic_10km")]
WET_MM = 1.0   # a day counts as rainy in a model or ensemble member at 1 mm or more


def other_models():
    """Daily rain and temperature from DWD ICON, NOAA GFS and UK Met Office, to count how many models agree."""
    names = ",".join(m for _, m in OTHER_MODELS)
    try:
        r = check(get(url(FC, models=names, daily="temperature_2m_max,temperature_2m_min,precipitation_sum", forecast_days=7), tries=2), "models")
    except (Exception, SystemExit) as exc:
        print("other models failed:", exc)
        return None
    out = []
    for loc in r:
        d = loc["daily"]
        out.append({k: {"tmax": d.get(f"temperature_2m_max_{m}"), "tmin": d.get(f"temperature_2m_min_{m}"),
                        "rain": d.get(f"precipitation_sum_{m}")} for k, m in OTHER_MODELS})
    return out


def pct(v, q):
    v = sorted(v)
    if not v:
        return None
    i = (len(v) - 1) * q
    lo = int(i)
    return round(v[lo] + (v[min(lo + 1, len(v) - 1)] - v[lo]) * (i - lo), 1)


def ensemble(old):
    """ECMWF IFS 0.25 ensemble (51 members), 15 days: per day the share of members with rain and the likely amount.
    Fetched at most twice a day (it is a heavy request); the last good result is kept otherwise."""
    prev = (old or {}).get("ens_meta") or {}
    if prev.get("at"):
        age = (datetime.now(timezone.utc) - datetime.fromisoformat(prev["at"])).total_seconds() / 3600
        if age < 11.5 and all((d or {}).get("ens") for d in (old or {}).get("data", [])):
            print(f"ensemble: kept ({age:.1f} h old)")
            return [d.get("ens") for d in old["data"]], prev
    try:
        r = check(get(url(ENS, models="ecmwf_ifs025", hourly="precipitation", forecast_days=15), tries=2, timeout=120), "ensemble")
    except (Exception, SystemExit) as exc:
        print("ensemble failed:", exc)
        if old and old.get("data"):
            return [d.get("ens") for d in old["data"]], prev
        return [None] * len(DISTRICTS), {}
    out = []
    for loc in r:
        h = loc.get("hourly") or {}
        keys = [k for k in h if k == "precipitation" or k.startswith("precipitation_member")]
        days = sorted({t[:10] for t in h.get("time", [])})
        tot = {d: [0.0] * len(keys) for d in days}
        cnt = {d: 0 for d in days}
        for j, t in enumerate(h.get("time", [])):
            d = t[:10]
            cnt[d] += 1
            for m, k in enumerate(keys):
                v = h[k][j]
                if v is not None:
                    tot[d][m] += v
        e = {"time": [], "p": [], "lo": [], "hi": [], "n": len(keys)}
        for d in days:
            if cnt[d] < 20:   # a part day at the end of the range
                continue
            vals = tot[d]
            wet = [v for v in vals if v >= WET_MM]
            e["time"].append(d)
            e["p"].append(round(100 * len(wet) / len(vals)) if vals else None)
            e["lo"].append(pct(wet, 0.25) if len(wet) >= 3 else None)
            e["hi"].append(pct(wet, 0.75) if len(wet) >= 3 else None)
        out.append(e)
    print("ensemble:", len(keys), "members,", len(out[0]["time"]) if out else 0, "days")
    return out, {"at": now_iso(), "model": "ECMWF IFS 0.25 ensemble", "members": len(keys)}


def verify_update(out_rows, past):
    """Daily record of 'what we said' (forecast for tomorrow) against 'what the model analysis shows happened'.
    The second part comes from the model's own analysis of the day, not from rain gauges."""
    path = "data/verify.json"
    try:
        import json
        v = json.load(open(path, encoding="utf-8"))
    except Exception:
        v = {"note": "forecast for the next day vs ECMWF analysis of that day (model, not rain gauges)", "said": {}, "days": {}}
    today = datetime.now(IST).strftime("%Y-%m-%d")
    for i, (slug, *_r) in enumerate(DISTRICTS):
        d = out_rows[i]["daily"]
        if len(d.get("time", [])) > 1:
            tom = d["time"][1]
            if slug not in v["said"].setdefault(tom, {}):   # first forecast of the day is kept, so it is a real day-ahead forecast
                v["said"][tom][slug] = {"tmax": d["temperature_2m_max"][1], "tmin": d["temperature_2m_min"][1],
                                        "rain": d["precipitation_sum"][1], "made": today}
        p = past[i]["daily"]
        for j, t in enumerate(p.get("time", [])):
            if t >= today or t not in v["said"] or slug not in v["said"][t]:
                continue
            v["days"].setdefault(t, {})[slug] = {"f": v["said"][t][slug],
                                                 "o": {"tmax": p["temperature_2m_max"][j], "tmin": p["temperature_2m_min"][j], "rain": p["precipitation_sum"][j]}}
    keep = sorted(v["days"])[-60:]
    v["days"] = {k: v["days"][k] for k in keep}
    cut = (datetime.now(IST) - timedelta(days=62)).strftime("%Y-%m-%d")
    v["said"] = {k: x for k, x in v["said"].items() if k >= cut}
    save(path, v)
    # per district summary of the last 30 days: did 'rain / no rain' come true, and the average temperature error
    summ = {}
    for slug, *_r in DISTRICTS:
        rows = [v["days"][k][slug] for k in sorted(v["days"])[-30:] if slug in v["days"][k]]
        rows = [r for r in rows if r["f"]["rain"] is not None and r["o"]["rain"] is not None]
        if not rows:
            continue
        hit = sum(1 for r in rows if (r["f"]["rain"] >= WET_MM) == (r["o"]["rain"] >= WET_MM))
        terr = [abs(r["f"]["tmax"] - r["o"]["tmax"]) for r in rows if r["f"]["tmax"] is not None and r["o"]["tmax"] is not None]
        summ[slug] = {"days": len(rows), "rain_ok": hit, "tmax_err": round(sum(terr) / len(terr), 1) if terr else None}
    return summ


def main():
    try:
        import json
        old = json.load(open("data/summary.json", encoding="utf-8"))
    except Exception:
        old = None
    daily, model = merged("daily", {"daily": DAILY, "current": CURRENT}, daily=",".join(DAILY),
                          current=",".join(CURRENT), forecast_days=7)
    hourly, _ = merged("hourly", {"hourly": HOURLY}, hourly=",".join(HOURLY), forecast_hours=48)
    past, _ = merged("past", {"daily": ["precipitation_sum", "temperature_2m_max", "temperature_2m_min"]},
                     daily="precipitation_sum,temperature_2m_max,temperature_2m_min", past_days=30, forecast_days=1)
    cmp, ai_model = ai_compare()
    others = other_models()
    ens, ens_meta = ensemble(old)
    try:  # 16-day outlook (best available model per place); days 8-16 are shown as a rough guide only
        ext = check(get(url(FC, daily="weather_code,cloud_cover_mean,temperature_2m_max,temperature_2m_min,precipitation_probability_max,precipitation_sum",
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
            "cmp": dict(cmp[i] if cmp else {}, **(others[i] if others else {})) or None,
            "ens": ens[i] if ens else None,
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

    try:
        vs = verify_update(out, past)
        for i, (slug, *_r) in enumerate(DISTRICTS):
            out[i]["verify"] = vs.get(slug)
    except Exception as exc:
        print("verify record failed:", type(exc).__name__, exc)
    share = {k: round(v[0] / (v[0] + v[1]), 2) if (v[0] + v[1]) else None for k, v in STATS.items()}
    save("data/summary.json", {"fetched_at": now_iso(),
                               "source": "ECMWF IFS 9 km via Open-Meteo (CC BY 4.0), gaps filled by Open-Meteo best match; compared with ECMWF AIFS, DWD ICON, NOAA GFS, UKMO and the ECMWF 51-member ensemble; air quality: CAMS",
                               "ens_meta": ens_meta,
                               "model": model, "ai_model": ai_model, "ecmwf_share": share,
                               "districts": [d[1] for d in DISTRICTS], "data": out})


if __name__ == "__main__":
    main()
