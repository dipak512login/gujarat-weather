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


def event_detail(eid):
    """Track timeline (observed + forecast points), affected places and rain/overview maps."""
    out = {"source_agency": None, "timeline": None, "locations": None, "images": {}, "episode": None}
    if not eid:
        return out
    try:
        ev = get(f"https://www.gdacs.org/gdacsapi/api/events/geteventdata?eventtype=TC&eventid={eid}", timeout=60, tries=2)
    except Exception as exc:
        print("event data failed:", exc)
        return out
    p = ev.get("properties", {})
    out["source_agency"] = p.get("source")
    out["affected"] = p.get("affectedcountries") or []
    imgs = p.get("images") or {}
    out["images"] = {k: imgs.get(k) for k in ("rainaccumulationmap", "rainmap", "overviewmap", "overviewmap_zoom",
                                                "cloudmap", "storm_surge_maxheight") if isinstance(imgs.get(k), str) and "{" not in imgs.get(k)}
    res = ((p.get("impacts") or [{}])[0] or {}).get("resource") or {}
    for key in ("timeline", "locations"):
        u = res.get(key)
        if u:
            try:
                out[key] = trim(get(u, timeout=60, tries=2))
            except Exception as exc:
                print(key, "failed:", exc)
    eps = p.get("episodes") or []
    if eps and (eps[-1] or {}).get("details"):
        try:
            ep = get(eps[-1]["details"], timeout=60, tries=2)
            epp = ep.get("properties", ep) if isinstance(ep, dict) else {}
            out["episode"] = trim({k: v for k, v in epp.items() if k not in ("images", "htmldescription", "geometry")})
        except Exception as exc:
            print("episode failed:", exc)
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


if __name__ == "__main__":
    main()
