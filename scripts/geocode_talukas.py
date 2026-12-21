"""One-off: find the location of every taluka headquarters with Open-Meteo's geocoding
(GeoNames data, CC BY 4.0) and write data/talukas_geo.json for checking by hand.
For each name, keeps the Gujarat match nearest to its district headquarters."""
import json, math, sys, time, urllib.parse
sys.path.insert(0, "scripts")
from common import DISTRICTS, get
from talukas_list import all_rows

HQ = {d[0]: (d[2], d[3]) for d in DISTRICTS}

def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))

out = {}
for dist, slug, en, gu, hq in all_rows():
    key = f"{dist}/{slug if slug != '*' else '_hq_' + en.lower().replace(' ', '-')}"
    cands = []
    for q in dict.fromkeys([hq, hq.replace(" ", ""), en]):
        try:
            r = get("https://geocoding-api.open-meteo.com/v1/search?" + urllib.parse.urlencode(
                {"name": q, "count": 20, "language": "en", "country_code": "IN"}), tries=2)
        except Exception as e:
            print("fail", q, e); continue
        for x in r.get("results") or []:
            if x.get("admin1") != "Gujarat":
                continue
            d = km(HQ[dist], (x["latitude"], x["longitude"]))
            cands.append({"q": q, "name": x["name"], "lat": round(x["latitude"], 4), "lon": round(x["longitude"], 4),
                          "km": round(d), "admin2": x.get("admin2"), "pop": x.get("population"), "fc": x.get("feature_code")})
        time.sleep(0.4)
    cands.sort(key=lambda c: c["km"])
    out[key] = {"en": en, "hq": hq, "best": cands[0] if cands else None, "others": cands[1:4]}
    print(key, out[key]["best"])
json.dump(out, open("data/talukas_geo_raw.json", "w"), ensure_ascii=False, indent=1)
