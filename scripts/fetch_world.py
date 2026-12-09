"""Severe weather warnings around the world, from official sources (CAP standard).

  USA     US National Weather Service  https://api.weather.gov/alerts/active  (Severe + Extreme)
  Europe  MeteoAlarm (EUMETNET)        https://feeds.meteoalarm.org/feeds/meteoalarm-legacy-atom-<country>  (orange + red)
  Africa  National met services' CAP feeds, as listed by WMO's Severe Weather Information Centre
          https://severeweather.wmo.int/json/sources.json  (region I)

Writes data/world_alerts.json. Nothing is invented: a source that can't be read is reported as such.
"""
import re
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

from common import get, now_iso, save
from fetch_alerts import first, local, parse_cap, parse_time

NOW = datetime.now(timezone.utc)
KEEP = {"Extreme", "Severe"}

EUROPE = {  # MeteoAlarm feed slug: (country, lat, lon)
    "austria": ("Austria", 47.6, 14.1), "belgium": ("Belgium", 50.6, 4.6), "bosnia-herzegovina": ("Bosnia and Herzegovina", 44.2, 17.8),
    "bulgaria": ("Bulgaria", 42.7, 25.3), "croatia": ("Croatia", 45.1, 15.6), "cyprus": ("Cyprus", 35.0, 33.2),
    "czechia": ("Czechia", 49.8, 15.5), "denmark": ("Denmark", 56.0, 10.0), "estonia": ("Estonia", 58.6, 25.0),
    "finland": ("Finland", 64.5, 26.0), "france": ("France", 46.6, 2.4), "germany": ("Germany", 51.1, 10.4),
    "greece": ("Greece", 39.3, 22.0), "hungary": ("Hungary", 47.1, 19.4), "iceland": ("Iceland", 64.9, -18.6),
    "ireland": ("Ireland", 53.2, -8.0), "israel": ("Israel", 31.4, 35.0), "italy": ("Italy", 42.8, 12.5),
    "latvia": ("Latvia", 56.9, 24.6), "lithuania": ("Lithuania", 55.3, 23.9), "luxembourg": ("Luxembourg", 49.8, 6.1),
    "malta": ("Malta", 35.9, 14.4), "moldova": ("Moldova", 47.2, 28.5), "montenegro": ("Montenegro", 42.8, 19.3),
    "netherlands": ("Netherlands", 52.2, 5.5), "norway": ("Norway", 61.5, 9.0), "poland": ("Poland", 52.0, 19.4),
    "portugal": ("Portugal", 39.6, -8.0), "republic-of-north-macedonia": ("North Macedonia", 41.6, 21.7),
    "romania": ("Romania", 45.9, 24.9), "serbia": ("Serbia", 44.0, 20.9), "slovakia": ("Slovakia", 48.7, 19.7),
    "slovenia": ("Slovenia", 46.1, 14.9), "spain": ("Spain", 40.2, -3.6), "sweden": ("Sweden", 62.0, 15.0),
    "switzerland": ("Switzerland", 46.8, 8.2), "ukraine": ("Ukraine", 49.0, 31.4), "united-kingdom": ("United Kingdom", 54.0, -2.5),
}
US_STATES = {"AL": (32.8, -86.8), "AK": (64.0, -150.0), "AZ": (34.3, -111.7), "AR": (34.9, -92.4), "CA": (37.2, -119.5),
    "CO": (39.0, -105.5), "CT": (41.6, -72.7), "DE": (39.0, -75.5), "FL": (28.6, -82.4), "GA": (32.7, -83.4), "HI": (20.8, -156.3),
    "ID": (44.4, -114.6), "IL": (40.0, -89.2), "IN": (39.9, -86.3), "IA": (42.1, -93.5), "KS": (38.5, -98.4), "KY": (37.5, -85.3),
    "LA": (31.1, -92.0), "ME": (45.4, -69.2), "MD": (39.0, -76.8), "MA": (42.3, -71.8), "MI": (44.3, -85.4), "MN": (46.3, -94.3),
    "MS": (32.7, -89.7), "MO": (38.4, -92.5), "MT": (47.0, -109.6), "NE": (41.5, -99.8), "NV": (39.3, -116.6), "NH": (43.7, -71.6),
    "NJ": (40.2, -74.7), "NM": (34.4, -106.1), "NY": (42.9, -75.5), "NC": (35.6, -79.4), "ND": (47.5, -100.5), "OH": (40.3, -82.8),
    "OK": (35.6, -97.5), "OR": (43.9, -120.6), "PA": (40.9, -77.8), "RI": (41.7, -71.5), "SC": (33.9, -80.9), "SD": (44.4, -100.2),
    "TN": (35.9, -86.4), "TX": (31.5, -99.3), "UT": (39.3, -111.7), "VT": (44.1, -72.7), "VA": (37.5, -78.9), "WA": (47.4, -120.5),
    "WV": (38.6, -80.6), "WI": (44.6, -89.9), "WY": (43.0, -107.6), "DC": (38.9, -77.0), "PR": (18.2, -66.5), "GU": (13.4, 144.8),
    "AS": (-14.3, -170.7), "VI": (18.3, -64.9), "MP": (15.2, 145.7)}
ALT = {"czechia": ["czech-republic"], "bosnia-herzegovina": ["bosnia-and-herzegovina"]}


def cut(s, n):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def alive(expires):
    t = parse_time(expires)
    return not (t and t.tzinfo and t < NOW)


def usa():
    url = "https://api.weather.gov/alerts/active?status=actual&severity=Extreme,Severe"
    data = get(url, timeout=60)
    out = []
    for f in data.get("features", []):
        p = f.get("properties", {})
        if p.get("severity") not in KEEP or not alive(p.get("ends") or p.get("expires")):
            continue
        lat = lon = None
        g = f.get("geometry") or {}
        if g.get("type") == "Polygon" and g.get("coordinates"):
            ring = g["coordinates"][0]
            lon = round(sum(c[0] for c in ring) / len(ring), 2)
            lat = round(sum(c[1] for c in ring) / len(ring), 2)
        ugc = (p.get("geocode") or {}).get("UGC") or []
        states = sorted({u[:2] for u in ugc if len(u) >= 2})
        if lat is None and states and states[0] in US_STATES:
            lat, lon = US_STATES[states[0]]
        out.append({"region": "USA", "country": "United States", "states": states, "event": p.get("event"),
                    "severity": p.get("severity"), "urgency": p.get("urgency"), "certainty": p.get("certainty"),
                    "headline": cut(p.get("headline"), 220), "area": cut(p.get("areaDesc"), 260),
                    "onset": p.get("onset") or p.get("effective"), "expires": p.get("ends") or p.get("expires"),
                    "sender": p.get("senderName"), "description": cut(p.get("description"), 420),
                    "instruction": cut(p.get("instruction"), 300), "link": p.get("@id") or p.get("id"),
                    "lat": lat, "lon": lon})
    return out


def europe():
    out, ok, failed = [], 0, []
    for slug, (country, lat, lon) in EUROPE.items():
        body = None
        for s in [slug] + ALT.get(slug, []):
            try:
                body = get(f"https://feeds.meteoalarm.org/feeds/meteoalarm-legacy-atom-{s}", raw=True, timeout=40, tries=2)
                break
            except Exception:
                continue
        if body is None:
            failed.append(country)
            continue
        try:
            root = ET.fromstring(body)
        except ET.ParseError:
            failed.append(country)
            continue
        ok += 1
        groups = {}
        for e in root.iter():
            if local(e.tag) != "entry":
                continue
            sev = first(e, "severity")
            if sev not in KEEP or not alive(first(e, "expires")):
                continue
            key = (first(e, "event"), sev, first(e, "onset") or first(e, "effective"), first(e, "expires"))
            g = groups.setdefault(key, {"areas": [], "link": None, "urgency": first(e, "urgency")})
            g["areas"].append(first(e, "areadesc"))
            if not g["link"]:
                for l in e.iter():
                    if local(l.tag) == "link" and l.get("href"):
                        g["link"] = l.get("href")
                        break
        for (event, sev, onset, exp), g in groups.items():
            areas = sorted(set(a for a in g["areas"] if a))
            out.append({"region": "Europe", "country": country, "event": event, "severity": sev, "urgency": g["urgency"],
                        "headline": f"{event} — {country}", "area": cut(", ".join(areas), 260), "n_areas": len(areas),
                        "onset": onset, "expires": exp, "sender": "MeteoAlarm / " + country, "description": "",
                        "instruction": "", "link": g["link"], "lat": lat, "lon": lon})
    return out, ok, failed


def walk(obj):
    if isinstance(obj, dict):
        yield obj
        for v in obj.values():
            yield from walk(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk(v)


def africa():
    src = get("https://severeweather.wmo.int/json/sources.json", timeout=60)
    feeds = {}
    for d in walk(src):
        if str(d.get("region")) == "1" and d.get("capAlertFeed"):
            names = [b.get("name") for b in d.get("byLanguage", []) if b.get("name")]
            ll = (d.get("latlng") or "").split(",")
            try:
                lat, lon = float(ll[0]), float(ll[1])
            except (ValueError, IndexError):
                lat = lon = None
            feeds.setdefault(d["capAlertFeed"], (names[0] if names else d.get("sourceId", ""), lat, lon))
    out, ok, failed = [], 0, []
    for url, (name, slat, slon) in list(feeds.items())[:45]:
        country = name.split(":")[0].strip()
        try:
            root = ET.fromstring(get(url, raw=True, timeout=30, tries=2))
        except Exception:
            failed.append(country)
            continue
        ok += 1
        items = [e for e in root.iter() if local(e.tag) in ("item", "entry")][:12]
        for it in items:
            pub = parse_time(first(it, "pubdate") or first(it, "updated") or first(it, "published"))
            if pub and pub.tzinfo and NOW - pub > timedelta(days=4):
                continue
            link = first(it, "link")
            if not link:
                for l in it.iter():
                    if local(l.tag) == "link" and l.get("href"):
                        link = l.get("href")
                        break
            if not link:
                continue
            try:
                a = parse_cap(get(link, raw=True, timeout=25, tries=1))
            except Exception:
                continue
            time.sleep(0.1)
            if a.get("severity") not in ("Extreme", "Severe", "Moderate") or not alive(a.get("expires")):
                continue
            out.append({"region": "Africa", "country": country, "event": a["event"], "severity": a["severity"],
                        "urgency": a["urgency"], "headline": cut(a["headline"] or a["event"], 220), "area": cut(a["area"], 260),
                        "onset": a["onset"], "expires": a["expires"], "sender": a["sender"] or name,
                        "description": cut(a["description"], 420), "instruction": cut(a["instruction"], 300), "link": link,
                        "lat": a["lat"] if a["lat"] is not None else slat, "lon": a["lon"] if a["lon"] is not None else slon})
    return out, ok, failed, len(feeds)


def main():
    res = {"checked_at": now_iso(), "regions": {}, "alerts": []}
    try:
        u = usa()
        res["alerts"] += u
        res["regions"]["USA"] = {"ok": True, "count": len(u), "source": "US National Weather Service"}
    except Exception as exc:
        res["regions"]["USA"] = {"ok": False, "error": type(exc).__name__, "source": "US National Weather Service"}
    try:
        e, ok, failed = europe()
        res["alerts"] += e
        res["regions"]["Europe"] = {"ok": ok > 0, "count": len(e), "feeds_ok": ok, "failed": failed, "source": "MeteoAlarm"}
    except Exception as exc:
        res["regions"]["Europe"] = {"ok": False, "error": type(exc).__name__, "source": "MeteoAlarm"}
    try:
        a, ok, failed, n = africa()
        res["alerts"] += a
        res["regions"]["Africa"] = {"ok": ok > 0, "count": len(a), "feeds_ok": ok, "feeds": n, "failed": failed,
                                    "source": "National met services via WMO SWIC"}
    except Exception as exc:
        res["regions"]["Africa"] = {"ok": False, "error": type(exc).__name__, "source": "National met services via WMO SWIC"}
    save("data/world_alerts.json", res)


if __name__ == "__main__":
    main()
