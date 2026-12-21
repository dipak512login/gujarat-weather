"""Second pass: other spellings for places the first pass missed or placed far away."""
import json, math, sys, time, urllib.parse
sys.path.insert(0, "scripts")
from common import DISTRICTS, get
HQ = {d[0]: (d[2], d[3]) for d in DISTRICTS}
ALT = {
 "amreli/jafrabad": ["Jafarabad", "Jafrabad"], "anand/tarapur": ["Tarapur"], "aravalli/shamlaji": ["Shamlaji", "Shamalaji", "Samlaji"],
 "bhavnagar/vallabhipur": ["Vallabhipur", "Vala", "Valabhipur"], "chhota-udaipur/*Chhota Udaipur": ["Chhota Udepur", "Chhota Udaipur", "Chota Udaipur"],
 "chhota-udaipur/jetpur-pavi": ["Jetpur", "Pavi Jetpur", "Jetpurpavi"], "dahod/*Dahod": ["Dohad", "Dahod"], "dahod/devgadh-baria": ["Devgadh Bariya", "Baria", "Devgadbaria"],
 "devbhoomi-dwarka/kalyanpur": ["Kalyanpur", "Kalyanpar"], "gir-somnath/gir-gadhada": ["Gadhada", "Girgadhada"], "gir-somnath/sutrapada": ["Sutrapada", "Sutrapara"],
 "junagadh/malia-hatina": ["Malia", "Maliya Hatina", "Malia Hatina"], "junagadh/vanthali": ["Vanthli", "Vanthali"], "kheda/mehmedabad": ["Mahemdavad", "Mehmadabad", "Mahmadabad"],
 "kheda/fagvel": ["Fagvel", "Phagvel"], "mahisagar/*Lunawada": ["Lunavada", "Lunawada"], "mehsana/satlasana": ["Satlasana", "Satlasna"], "morbi/*Morbi": ["Morvi", "Morbi"],
 "navsari/vansda": ["Bansda", "Vansda", "Vasda"], "patan/shankheshwar": ["Shankheshvar", "Sankheshwar", "Shankeshwar"], "patan/sarasvati": ["Vagdod"],
 "rajkot/vinchhiya": ["Vinchhia", "Vichhiya", "Vinchiya"], "sabarkantha/poshina": ["Poshina", "Posina"], "sabarkantha/vijaynagar": ["Vijaynagar", "Vijayanagar"],
 "surat/ambika": ["Ambika"], "tapi/nizar": ["Nizar", "Nijhar"], "tapi/dolvan": ["Dolvan", "Dolwan"], "vadodara/waghodia": ["Vaghodia", "Waghodia"],
 "valsad/nana-pondha": ["Nanapondha", "Nana Pondha", "Pondha"], "vav-tharad/deodar": ["Diyodar", "Deodar"], "vav-tharad/rah": ["Rah", "Raah"], "vav-tharad/lakhani": ["Lakhni", "Lakhani"],
 "amreli/kunkavav-vadia": ["Vadia", "Kunkavav", "Kunkawav"], "surat/mangrol": ["Mangrol"], "dahod/fatepura": ["Fatepura", "Fatehpura"],
 "banaskantha/hadad": ["Hadad"], "banaskantha/kankrej": ["Shihori", "Sihori"], "mahisagar/virpur": ["Virpur"], "dahod/sanjeli": ["Sanjeli"],
 "chhota-udaipur/kadwal": ["Kadwal", "Kadval"], "surat/umarpada": ["Umarpada"], "tapi/kukarmunda": ["Kukarmunda"], "tapi/ukai": ["Ukai"],
 "mahisagar/balasinor": ["Balasinor"], "surat/mahuva": ["Mahuva"], "ahmedabad/bavla": ["Bavla", "Bawla"], "banaskantha/deesa": ["Deesa", "Disa"],
}


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


out = {}
for k, qs in ALT.items():
    dist = k.split("/")[0]
    c = []
    for q in qs:
        try:
            r = get("https://geocoding-api.open-meteo.com/v1/search?" + urllib.parse.urlencode({"name": q, "count": 30, "language": "en", "country_code": "IN"}), tries=2)
        except Exception as e:
            print("fail", q, e)
            continue
        for x in r.get("results") or []:
            if x.get("admin1") == "Gujarat":
                c.append({"q": q, "name": x["name"], "lat": round(x["latitude"], 4), "lon": round(x["longitude"], 4),
                          "km": round(km(HQ[dist], (x["latitude"], x["longitude"]))), "admin2": x.get("admin2"),
                          "pop": x.get("population"), "fc": x.get("feature_code")})
        time.sleep(0.4)
    c.sort(key=lambda z: z["km"])
    out[k] = c[:6]
    print(k, c[:2])
json.dump(out, open("data/talukas_geo_alt.json", "w"), ensure_ascii=False, indent=1)
