"""Active tropical cyclones worldwide, from GDACS (Global Disaster Alert and Coordination System).

Writes data/cyclones.json:
  {"checked_at", "ok", "error"?, "storms": [ {id, name, basin, alert, lat, lon, from, to,
    severity_text, max_wind_kmh, countries, report, geometry: GeoJSON FeatureCollection} ]}
Geometry is GDACS's own: observed and forecast track points/lines and wind-buffer polygons.
Nothing is invented: if GDACS can't be read, "ok" is false and the list is empty.

LIVE API: https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH?eventlist=TC
For official Indian warnings the authority is IMD's RSMC New Delhi (rsmcnewdelhi.imd.gov.in).
"""
import os
from datetime import datetime, timedelta, timezone

from common import get, now_iso, save

API = "https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH"


def basin(lat, lon):
    if lat is None or lon is None:
        return "Other"
    if 0 <= lat <= 32 and 40 <= lon <= 100:
        return "North Indian Ocean"
    if lat > 0 and 100 < lon <= 180:
        return "West Pacific"
    if lat > 0 and (-180 <= lon < -80 or lon > 180):
        return "East/Central Pacific"
    if lat > 0 and -100 <= lon <= 0:
        return "Atlantic"
    if lat < 0 and 20 <= lon <= 90:
        return "South-West Indian Ocean"
    if lat < 0 and (lon > 90 or lon < -120):
        return "Australia / South Pacific"
    return "Other"


def round_coords(c):
    if isinstance(c, (int, float)):
        return round(c, 3)
    return [round_coords(x) for x in c]


def thin(coords, keep=150):
    """Round to 2 decimals and drop vertices so a ring has at most `keep` points."""
    if not coords:
        return coords
    if isinstance(coords[0], (int, float)):
        return [round(coords[0], 2), round(coords[1], 2)]
    if isinstance(coords[0][0], (int, float)):
        step = max(1, len(coords) // keep)
        pts = coords[::step]
        if pts[-1] != coords[-1]:
            pts.append(coords[-1])
        return [[round(x, 2), round(y, 2)] for x, y, *_ in pts]
    return [thin(c, keep) for c in coords]


def wanted(props):
    """Keep the storm centre, track segments, the uncertainty cone and the overall wind areas."""
    cls = str(props.get("Class", ""))
    label = str(props.get("polygonlabel", ""))
    if cls == "Point_Centroid" or cls.startswith("Line_") or cls == "Poly_Cones":
        return True
    return cls.startswith("Poly_") and label.endswith("km/h")


def trim(obj, depth=0):
    """Keep JSON small: round floats, cap long lists."""
    if isinstance(obj, float):
        return round(obj, 3)
    if isinstance(obj, list):
        return [trim(x, depth + 1) for x in obj[:400]]
    if isinstance(obj, dict):
        return {k: trim(v, depth + 1) for k, v in obj.items()}
    return obj


def num(x):
    try:
        v = float(str(x).strip().rstrip(">"))
        return v
    except (TypeError, ValueError):
        return None


def compact_track(tl):
    """GDACS timeline -> list of points: observed (fc False) then latest forecast (fc True)."""
    items = ((tl or {}).get("channel") or {}).get("item") or []
    if isinstance(items, dict):
        items = [items]
    pts = []
    for it in items:
        lat, lon = num(it.get("latitude")), num(it.get("longitude"))
        if lat is None or lon is None:
            continue
        ws, wg = num(it.get("wind_speed")), num(it.get("wind_gusts"))
        st = it.get("storm_status")
        st = st[0] if isinstance(st, list) and st else st
        when = None
        try:
            when = datetime.strptime(it.get("advisory_datetime", ""), "%d %b %Y %H:%M").strftime("%Y-%m-%dT%H:%MZ")
        except ValueError:
            pass
        pr = num(it.get("pressure"))
        pts.append({"t": when, "lat": round(lat, 2), "lon": round(lon, 2),
                    "wind": round(ws * 3.6) if ws else None, "gust": round(wg * 3.6) if wg else None,
                    "pressure": round(pr) if pr else None, "status": st,
                    "fc": str(it.get("actual")).lower() != "true", "now": str(it.get("current")).lower() == "true",
                    "adv": it.get("advisory_number"), "country": it.get("country") or "",
                    "pop39": int(num(it.get("pop39")) or 0), "pop74": int(num(it.get("pop74")) or 0)})
    obs = [p for p in pts if not p["fc"]]
    last_adv = max((p["adv"] for p in pts if p["fc"]), default=None, key=lambda a: num(a) or 0)
    fc = [p for p in pts if p["fc"] and p["adv"] == last_adv]
    return obs + fc


def add_rain(track):
    """Model rainfall (Open-Meteo) on the day the storm centre is forecast at each forecast point."""
    fc = [p for p in track if p["fc"] and p["t"]][:10]
    if not fc:
        return
    lat = ",".join(str(p["lat"]) for p in fc)
    lon = ",".join(str(p["lon"]) for p in fc)
    try:
        r = get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
                "&daily=precipitation_sum,wind_gusts_10m_max&forecast_days=10&timezone=UTC", timeout=60, tries=2)
    except Exception as exc:
        print("rain along track failed:", exc)
        return
    r = r if isinstance(r, list) else [r]
    for p, loc in zip(fc, r):
        d = loc.get("daily") or {}
        day = p["t"][:10]
        if day in d.get("time", []):
            i = d["time"].index(day)
            p["rain_mm"] = d["precipitation_sum"][i]


IMG_DIR = "data/img"
KEPT_IMAGES = set()


def save_image(url, stem):
    """GDACS doesn't let other sites show its images, so keep a copy beside the page."""
    try:
        body = get(url, raw=True, timeout=60, tries=2)
    except Exception as exc:
        print("image failed:", url, exc)
        return None
    kind = "png" if body[:8] == b"\x89PNG\r\n\x1a\n" else "jpg" if body[:3] == b"\xff\xd8\xff" else "gif" if body[:4] == b"GIF8" else None
    if not kind or len(body) > 3_000_000:
        print("not an image or too big:", url)
        return None
    os.makedirs(IMG_DIR, exist_ok=True)
    path = f"{IMG_DIR}/{stem}.{kind}"
    old = open(path, "rb").read() if os.path.exists(path) else None
    if old != body:
        with open(path, "wb") as f:
            f.write(body)
    KEPT_IMAGES.add(os.path.basename(path))
    return path


def event_detail(eid):
    """Track (observed + forecast), affected places and rain/overview maps for one storm."""
    out = {"source_agency": None, "track": [], "places": [], "images": {}, "affected": []}
    if not eid:
        return out
    try:
        ev = get(f"https://www.gdacs.org/gdacsapi/api/events/geteventdata?eventtype=TC&eventid={eid}", timeout=60, tries=2)
    except Exception as exc:
        print("event data failed:", exc)
        return out
    p = ev.get("properties", {})
    out["source_agency"] = p.get("source")
    out["affected"] = [c.get("countryname") or c.get("name") for c in (p.get("affectedcountries") or []) if isinstance(c, dict)]
    imgs = p.get("images") or {}
    out["images"] = {}   # GDACS map images are not used: they draw national borders (see README)
    for k in ():
        u = imgs.get(k)
        if not isinstance(u, str) or "{" in u or not u.startswith("http"):
            continue
        local_path = save_image(u, f"{eid}_{k}")
        if local_path:
            out["images"][k] = local_path
    res = ((p.get("impacts") or [{}])[0] or {}).get("resource") or {}
    if res.get("timeline"):
        try:
            out["track"] = compact_track(get(res["timeline"], timeout=90, tries=2))
            add_rain(out["track"])
        except Exception as exc:
            print("timeline failed:", exc)
    if res.get("locations"):
        try:
            loc = get(res["locations"], timeout=60, tries=2)
            rows = loc if isinstance(loc, list) else (loc.get("features") or loc.get("locations") or loc.get("data") or [])
            for r in rows[:25]:
                r = r.get("properties", r) if isinstance(r, dict) else {}
                out["places"].append({k: v for k, v in r.items() if isinstance(v, (str, int, float)) and len(str(v)) < 80})
        except Exception as exc:
            print("locations failed:", exc)
    return out


def main():
    out = {"checked_at": now_iso(), "ok": False, "source": "GDACS (EC-JRC / UN-OCHA)", "storms": []}
    today = datetime.now(timezone.utc).date()
    q = f"{API}?eventlist=TC&fromdate={today - timedelta(days=21)}&todate={today}&alertlevel=green;orange;red"
    try:
        data = get(q, timeout=60)
    except Exception as exc:
        out["error"] = f"GDACS could not be read: {type(exc).__name__}"
        save("data/cyclones.json", out)
        return
    for f in data.get("features", []):
        p = f.get("properties", {})
        if str(p.get("iscurrent", "")).lower() != "true":
            continue
        coords = (f.get("geometry") or {}).get("coordinates") or [None, None]
        lon, lat = (coords + [None, None])[:2] if isinstance(coords, list) else (None, None)
        sev = p.get("severitydata") or {}
        geom = None
        gurl = (p.get("url") or {}).get("geometry")
        if gurl:
            try:
                g = get(gurl, timeout=60, tries=2)
                feats = []
                for gf in g.get("features", []):
                    gg = gf.get("geometry") or {}
                    gp = gf.get("properties", {})
                    if not gg.get("type") or not wanted(gp):
                        continue
                    feats.append({"type": "Feature",
                                  "geometry": {"type": gg["type"], "coordinates": thin(gg.get("coordinates", []))},
                                  "properties": {k: gp.get(k) for k in ("Class", "class", "polygonlabel", "forecast",
                                                                         "trackdate", "todate", "windspeed", "alertlevel",
                                                                         "name", "description") if k in gp}})
                geom = {"type": "FeatureCollection", "features": feats}
            except Exception as exc:
                print("geometry failed:", exc)
        detail = event_detail(p.get("eventid"))
        name = p.get("eventname") or p.get("name") or "Tropical cyclone"
        wind = sev.get("severity") if str(sev.get("severityunit", "")).lower().startswith("km") else None
        out["storms"].append({
            "id": p.get("eventid"), "name": name, "basin": basin(lat, lon), "alert": p.get("alertlevel"),
            "lat": lat, "lon": lon, "from": p.get("fromdate"), "to": p.get("todate"),
            "severity_text": sev.get("severitytext") or p.get("description"),
            "max_wind_kmh": round(wind) if isinstance(wind, (int, float)) else None,
            "countries": p.get("country") or "", "report": (p.get("url") or {}).get("report"),
            "geometry": geom, **detail,
        })
    out["ok"] = True
    save("data/cyclones.json", out)
    # remove images of storms that are no longer active
    if os.path.isdir(IMG_DIR):
        for f in os.listdir(IMG_DIR):
            if f not in KEPT_IMAGES:
                os.remove(os.path.join(IMG_DIR, f))


if __name__ == "__main__":
    main()
