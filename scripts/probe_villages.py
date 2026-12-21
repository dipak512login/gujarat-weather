"""One-off probe (test branch only): what village data does OpenStreetMap have for Gujarat?
Uses the public Overpass API, three queries, with pauses. Writes data/probe_villages.json."""
import json
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "gujarat-weather-dashboard (github.com/dipak512login/gujarat-weather; gujarathavaman.in@gmail.com)"}
EP = "https://overpass-api.de/api/interpreter"
OUT = {"errors": []}


def overpass(q):
    for attempt in range(3):
        try:
            req = urllib.request.Request(EP, data=urllib.parse.urlencode({"data": q}).encode(), headers=UA)
            return json.loads(urllib.request.urlopen(req, timeout=300).read())
        except Exception as e:  # noqa: BLE001
            OUT["errors"].append(str(e)[:200])
            time.sleep(60)
    return None


GJ = 'area["name"="Gujarat"]["admin_level"="4"]->.g;'
# 1) taluka boundaries
r = overpass(f'[out:json][timeout:240];{GJ}rel(area.g)["boundary"="administrative"]["admin_level"="6"];out tags;')
if r:
    OUT["talukas"] = sorted([[e["tags"].get("name"), e["tags"].get("name:gu"), e["id"]] for e in r["elements"]], key=lambda x: str(x[0]))
    OUT["taluka_count"] = len(OUT["talukas"])
time.sleep(40)
# 2) all villages and towns: how many, how many with Gujarati names
r = overpass(f'[out:json][timeout:280];{GJ}node(area.g)["place"~"^(village|hamlet|town)$"];out tags;')
if r:
    els = r["elements"]
    gu = lambda s: any("\u0a80" <= ch <= "\u0aff" for ch in (s or ""))
    OUT["places"] = {"total": len(els),
                     "by_type": {t: sum(1 for e in els if e["tags"].get("place") == t) for t in ("village", "hamlet", "town")},
                     "gujarati_name": sum(1 for e in els if e["tags"].get("name:gu") or gu(e["tags"].get("name")))}
time.sleep(40)
# 3) one taluka in full, to read by eye: Talaja
r = overpass(f'[out:json][timeout:200];{GJ}rel(area.g)["boundary"="administrative"]["admin_level"="6"]["name"~"Talaja"];map_to_area->.t;'
             'node(area.t)["place"~"^(village|hamlet|town)$"];out tags qt;')
if r:
    OUT["talaja"] = sorted([[e["tags"].get("name:gu") or "", e["tags"].get("name") or "", e["tags"].get("place")] for e in r["elements"]], key=lambda x: x[1])
json.dump(OUT, open("data/probe_villages.json", "w"), ensure_ascii=False, indent=1)
print({k: (len(v) if isinstance(v, list) else v) for k, v in OUT.items()})
