"""One-off builder for data/villages.json: every village of Gujarat by taluka.

Sources (run by hand when the official list changes):
  - Local Government Directory (LGD, lgdirectory.gov.in), "All Villages of a State", Gujarat:
    official current village list with taluka, English name and, for a few, the Gujarati name.
  - DataMeet village boundaries (ODbL), joined on the Census 2001 village code: location
    (middle of the village area).
  - Gujarati names that LGD lacks: converted from the English name with AI4Bharat IndicXlit,
    word by word (data/village_words_gu.json), so they may differ slightly from local spelling.

Output: {"taluka key": [[LGD code, Gujarati, English, lat, lon], ...]} for talukas with a page.
Usage: python3 scripts/villages_build.py <lgd villages .json rows> <locations .json>
"""
import json, math, re, sys
sys.path.insert(0, "scripts")
from talukas_list import TALUKAS, key

ALIAS = {"Bansda": "vansda", "Chikada": "chikda", "Chorasi": "choryasi", "Gir Gadhda": "gir-gadhada", "Kothmba": "kothamba",
         "Nanapodha": "nana-pondha", "Uchchhal": "uchhal", "Vinchchiya": "vinchhiya", "Kalol Gandhinagar": "kalol",
         "Raah": "rah", "Anklesvar": "ankleshwar", "Devgadbaria": "devgadh-baria", "Saraswati": "sarasvati", "Shankheshvar": "shankheshwar", "Vaghodia": "waghodia", "Kadval": "kadwal", "Govindguru Limdi": "govind-guru-limdi", "Dharnidhar": "dharnidhar",
         # district headquarters talukas (own pages since Dec 2026); city wards stay out
         "Junagadh": "junagadh-rural", "Anand Rural": "anand", "Jamnagar Rural": "jamnagar", "Vadodara Rural": "vadodara",
         "Patan-Veraval": "veraval", "Morvi": "morbi", "Dohad": "dahod", "Nandod": "nandod", "Mahesana": "mehsana"}
DIST = {"banaskantha": "banaskantha", "kachchh": "kutch", "panchmahals": "panchmahal", "dohad": "dahod", "mahesana": "mehsana",
        "thedangs": "dang", "dang": "dang", "dangs": "dang", "devbhumidwarka": "devbhoomi-dwarka", "chhotaudepur": "chhota-udaipur", "arvalli": "aravalli",
        "sabarkantha": "sabarkantha", "vavtharad": "vav-tharad"}


def norm(s):
    return re.sub(r"[^a-z]", "", s.lower())


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def main(rows_path, loc_path):
    V = [r + [""] * 13 for r in json.load(open(rows_path, encoding="utf-8"))[5:]]
    LOC = json.load(open(loc_path))
    W = json.load(open("data/village_words_gu.json", encoding="utf-8"))
    G = json.load(open("data/talukas_geo.json", encoding="utf-8"))
    slug_of = {}
    for d, rows in TALUKAS.items():
        for s, en, gu, hq in rows:
            if s != "*":
                for nm in (en, hq, en.split("(")[0], s):
                    slug_of[(d, norm(nm))] = s
    out, skipped = {}, {}
    for r in V:
        dname, tname, code, en, loc_gu, status = r[2], r[4], r[5], r[7], r[8], r[9]
        if status != "Inhabitant" or not en:
            continue
        d = DIST.get(norm(dname), norm(dname).replace(" ", "-"))
        d = {x: x for x in TALUKAS}.get(d) or next((x for x in TALUKAS if norm(x) == norm(dname)), None)
        if not d:
            skipped[dname] = skipped.get(dname, 0) + 1
            continue
        s = slug_of.get((d, norm(ALIAS.get(tname, tname))))
        if not s:
            continue                      # district headquarters taluka or a city ward: no taluka page
        k = key(d, s, "")
        loc = LOC.get(code)
        if not loc:
            continue
        hq = G.get(k)
        if hq and km(hq, loc[:2]) > 60:
            skipped["too far"] = skipped.get("too far", 0) + 1
            continue                      # location too far from its taluka: leave it out
        if any("\u0a80" <= c <= "\u0aff" for c in loc_gu):
            gu = loc_gu
        else:
            gu = "".join(W.get(p, p) for p in re.split(r"(\s+|-|\(|\)|\.)", en) if p)
            gu = re.sub(r"નો\.\s?(\d)", r"નં.\1", gu).strip()
        out.setdefault(k, []).append([int(code), gu, en, loc[0], loc[1]])
    for k in out:
        out[k].sort(key=lambda v: v[1])
    json.dump(dict(sorted(out.items())), open("data/villages.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    n = sum(len(v) for v in out.values())
    print(f"{n} villages in {len(out)} talukas; districts not matched: {skipped}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
