"""Active tropical cyclones worldwide, from GDACS (Global Disaster Alert and Coordination System).

Writes data/cyclones.json:
  {"checked_at", "ok", "error"?, "storms": [ {id, name, basin, alert, lat, lon, from, to,
    severity_text, max_wind_kmh, countries, report, geometry: GeoJSON FeatureCollection} ]}
Geometry is GDACS's own: observed and forecast track points/lines and wind-buffer polygons.
Nothing is invented: if GDACS can't be read, "ok" is false and the list is empty.

LIVE API: https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH?eventlist=TC
For official Indian warnings the authority is IMD's RSMC New Delhi (rsmcnewdelhi.imd.gov.in).
"""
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
                    if not gg.get("type"):
                        continue
                    gp = gf.get("properties", {})
                    feats.append({"type": "Feature",
                                  "geometry": {"type": gg["type"], "coordinates": round_coords(gg.get("coordinates", []))},
                                  "properties": {k: gp.get(k) for k in ("Class", "class", "polygonlabel", "forecast",
                                                                         "trackdate", "todate", "windspeed", "alertlevel",
                                                                         "name", "description") if k in gp}})
                geom = {"type": "FeatureCollection", "features": feats}
            except Exception as exc:
                print("geometry failed:", exc)
        name = p.get("eventname") or p.get("name") or "Tropical cyclone"
        wind = sev.get("severity") if str(sev.get("severityunit", "")).lower().startswith("km") else None
        out["storms"].append({
            "id": p.get("eventid"), "name": name, "basin": basin(lat, lon), "alert": p.get("alertlevel"),
            "lat": lat, "lon": lon, "from": p.get("fromdate"), "to": p.get("todate"),
            "severity_text": sev.get("severitytext") or p.get("description"),
            "max_wind_kmh": round(wind) if isinstance(wind, (int, float)) else None,
            "countries": p.get("country") or "", "report": (p.get("url") or {}).get("report"),
            "geometry": geom,
        })
    out["ok"] = True
    save("data/cyclones.json", out)


if __name__ == "__main__":
    main()
