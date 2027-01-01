"""Build /aavtikal-nu-havaman/: tomorrow's weather for all 34 districts on one page
("આવતીકાલનું હવામાન" is one of the most searched weather phrases in Gujarati).

Numbers come from api/v1/<district>.json, the same files the district pages and the public API use,
so this page never disagrees with them. Rebuilt with every forecast update.
"""
import html
import json
import os
from datetime import datetime, timedelta, timezone

import news
from common import REGIONS

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
IST = timezone(timedelta(hours=5, minutes=30))
WD = ["સોમવાર", "મંગળવાર", "બુધવાર", "ગુરુવાર", "શુક્રવાર", "શનિવાર", "રવિવાર"]
GMON = ["જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટેમ્બર", "ઑક્ટોબર", "નવેમ્બર", "ડિસેમ્બર"]
SLUG = "aavtikal-nu-havaman"


def _r(v):  # half-up, same as the page script
    return int(v + 0.5) if v >= 0 else -int(-v + 0.5)


def _list(names):
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " અને " + names[-1]


def _emo(c):
    return "⛈️" if c >= 95 else "🌧️" if 51 <= c <= 82 else "🌫️" if c in (45, 48) else "☁️" if c == 3 else "⛅" if c == 2 else "☀️"


CSS = """.rj{display:flex;gap:6px;overflow-x:auto;padding:2px 0 8px;margin:6px 0}.rj a{flex:none;background:#1b5632;color:#fff;border-radius:999px;padding:7px 13px;font-weight:800;font-size:14px;text-decoration:none}
.rg h2{display:flex;align-items:center;gap:8px;font-size:19px;margin:18px 0 8px}
.dg2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}@media(min-width:700px){.dg2{grid-template-columns:repeat(4,minmax(0,1fr))}}
.dc2{display:flex;flex-direction:column;gap:3px;background:#fff;border:1px solid var(--line,#dfe6e1);border-radius:14px;padding:9px 10px;text-decoration:none;color:#16231b;border-top:5px solid var(--k,#c7d9a8)}
.dc2.rn{--k:#2f7fd1;background:#f1f7fe}.dc2.wd{--k:#7b6ad1}.dc2 .n{display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:16px}.dc2 .n i{font-style:normal;font-size:22px}
.dc2 .tp{display:flex;gap:5px;font-weight:800;font-variant-numeric:tabular-nums}.dc2 .tp span{border-radius:8px;padding:1px 7px;font-size:15px}.dc2 .lo{background:#e2edfb;color:#1f4f8f}.dc2 .hi{background:#fde6d6;color:#8a3d10}
.dc2 small{font-size:13px;color:#4d5d53;line-height:1.35}.dc2 .rr{font-weight:800;color:#1f63b0}
.tw{background:linear-gradient(135deg,#fff8e6,#fdecc8);border:2px solid #e9b61b;border-radius:18px;padding:14px 16px;margin:10px 0}
.tw p{margin:6px 0;font-size:17px;line-height:1.55}.tw .dt{font-size:15px;color:#5b4a1a;margin:0}
.hl{display:grid;gap:8px;grid-template-columns:repeat(2,minmax(0,1fr));margin:12px 0}
.hl div{background:#fff;border-radius:12px;padding:10px 12px;border-left:5px solid var(--a,#e9b61b)}.hl small{display:block;font-size:13px;color:#5b6a60}.hl b{font-size:18px}
table.tt{width:100%;border-collapse:collapse;font-size:16px;margin:8px 0}table.tt th,table.tt td{padding:8px 6px;border-bottom:1px solid var(--line,#dfe6e1);text-align:left;vertical-align:top}
table.tt th{font-size:14px;color:#5b6a60}table.tt td:nth-child(2),table.tt td:nth-child(5){white-space:nowrap}table.tt td:nth-child(4),table.tt td:nth-child(5){font-size:14px}table.tt th,table.tt td{padding:8px 4px}table.tt td a{font-weight:700}.wet{color:#0f5aa8;font-weight:700}
details.q{border-bottom:1px solid var(--line,#dfe6e1);padding:8px 0}details.q summary{cursor:pointer;font-weight:700;font-size:17px}
.st{background:#fdeceb;border-radius:10px;padding:8px 12px;font-size:15px}.note{font-size:14px;color:#5b6a60}"""


def build(dists):
    rows, mins, days = [], [], []
    for slug, en, gu, *_ in dists:
        try:
            d = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]["daily"]
            d0, d1 = d[0], d[1]
            mins.append([x["min_c"] for x in d])
            days = [x["date"] for x in d]
        except Exception:  # noqa: BLE001
            continue
        rows.append({"slug": slug, "en": en, "gu": gu, "date": d1["date"], "lo": _r(d1["min_c"]), "hi": _r(d1["max_c"]),
                     "p": d1.get("rain_chance_pct") or 0, "mm": d1.get("rain_mm") or 0, "w": _r(d1.get("wind_max_kmh") or 0),
                     "sky": (d1.get("sky_gu") or "").strip(), "dm": _r(d1["min_c"] - d0["min_c"]), "wc": d1.get("weather_code") or 0})
    if len(rows) < 20:
        return
    date = max(set(r["date"] for r in rows), key=[r["date"] for r in rows].count)
    rows = [r for r in rows if r["date"] == date]
    dt = datetime.fromisoformat(date)
    dlabel = f"{WD[dt.weekday()]}, {dt.day} {GMON[dt.month - 1]} {dt.year}"
    dshort = f"{dt.day} {GMON[dt.month - 1]}"
    cold = min(rows, key=lambda r: r["lo"])
    hot = max(rows, key=lambda r: r["hi"])
    wet = [r["gu"] for r in sorted(rows, key=lambda r: -r["p"]) if r["p"] >= 15]
    windy = [r["gu"] for r in rows if r["w"] >= 30]
    colder = sum(1 for r in rows if r["dm"] <= -2)
    warmer = sum(1 for r in rows if r["dm"] >= 2)
    e = html.escape

    rain_line = (f"{_list(wet[:6])}{' સહિત ' + str(len(wet)) + ' જિલ્લામાં' if len(wet) > 6 else 'માં'} વરસાદની શક્યતા છે."
                 if wet else "આવતીકાલે ગુજરાતના કોઈ જિલ્લામાં વરસાદની શક્યતા નથી.")
    trend = ("મોટા ભાગના જિલ્લામાં સવારની ઠંડી આજ કરતાં વધશે." if colder >= len(rows) / 2 else
             "મોટા ભાગના જિલ્લામાં સવારની ઠંડી આજ કરતાં ઘટશે." if warmer >= len(rows) / 2 else
             "મોટા ભાગના જિલ્લામાં તાપમાન આજ જેવું જ રહેશે.")
    summ = (f"{rain_line} સૌથી વધુ ઠંડી {cold['gu']}માં ({cold['lo']}°) અને સૌથી વધુ ગરમી {hot['gu']}માં ({hot['hi']}°) રહેશે. {trend}"
            + (f" {_list(windy)}માં પવન જોરદાર રહેશે." if windy else ""))
    cold_line = ""
    n7 = min(len(m) for m in mins) if mins else 0
    if dt.month in (11, 12, 1, 2) and n7 >= 5:
        avg = [sum(m[i] for m in mins) / len(mins) for i in range(n7)]
        lo_i = min(range(n7), key=lambda i: avg[i])
        dd = datetime.fromisoformat(days[lo_i])
        lo_d = f"{dd.day} {GMON[dd.month - 1]}"
        de = datetime.fromisoformat(days[n7 - 1])
        end_d = f"{de.day} {GMON[de.month - 1]}"
        diff = avg[n7 - 1] - avg[0]
        way = ("ઠંડી ધીમે ધીમે ઘટશે" if diff >= 1.5 else "ઠંડી વધશે" if diff <= -1.5 else "ઠંડી લગભગ આવી જ રહેશે")
        cold_line = (f"આગાહી મુજબ {end_d} સુધી ગુજરાતમાં {way}. રાજ્યનું સરેરાશ લઘુતમ તાપમાન {_r(min(avg))} થી "
                     f"{_r(max(avg))} ડિગ્રી સેલ્સિયસ વચ્ચે રહેશે" + (f", અને {lo_d}ની આસપાસ સૌથી વધુ ઠંડી રહેશે." if 0 < lo_i < n7 - 1 else "."))
    hook = ("ક્યાં વરસાદ?" if wet else "ઠંડી ક્યાં વધુ?" if dt.month in (11, 12, 1, 2) else "ગરમી ક્યાં વધુ?" if dt.month in (3, 4, 5) else "તાપમાન, પવન")
    title = f"આવતીકાલનું હવામાન, {dshort}: {hook} ગુજરાતના 34 જિલ્લા"
    desc = (f"{dlabel}. {rain_line} સૌથી વધુ ઠંડી {cold['gu']}માં {cold['lo']}°, સૌથી વધુ ગરમી {hot['gu']}માં {hot['hi']}°. "
            + (cold_line.split(". ")[0] + ". " if cold_line else "")
            + "અમદાવાદ, સુરત, રાજકોટ, વડોદરા સહિત દરેક જિલ્લાનું તાપમાન, વરસાદ અને પવન.")
    url = SITE + SLUG + "/"
    faq = [("આવતીકાલે ગુજરાતમાં વરસાદ પડશે?", rain_line),
           ("આવતીકાલે સૌથી વધુ ઠંડી ક્યાં રહેશે?", f"{cold['gu']}માં લઘુતમ તાપમાન આશરે {cold['lo']}° રહેવાની ધારણા છે."),
           ("આવતીકાલે સૌથી વધુ ગરમી ક્યાં રહેશે?", f"{hot['gu']}માં મહત્તમ તાપમાન આશરે {hot['hi']}° રહેવાની ધારણા છે."),
           *([("ગુજરાતમાં ઠંડી ક્યાં સુધી રહેશે?", cold_line)] if cold_line else []),
           ("આ આગાહી ક્યાંથી આવે છે?", "યુરોપના ECMWF મોડેલ (9 કિમી) પરથી, સાથે GFS, ICON, UKMO અને ECMWF AI મોડેલ અને 51 શક્યતાઓની સરખામણી. "
            "દર 3 કલાકે અપડેટ. સત્તાવાર ચેતવણી માટે IMD જુઓ.")]
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url, "inLanguage": "gu", "description": desc,
           "dateModified": datetime.now(IST).isoformat(timespec="minutes"),
           "isPartOf": {"@type": "WebSite", "name": "ગુજરાત હવામાન", "url": SITE}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
              {"@type": "ListItem", "position": 2, "name": "આવતીકાલનું હવામાન", "item": url}]}]
    head = (f'<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">'
            f'<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}icons/share-1200x630.png">'
            + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
            + f"<style>{CSS}</style>")
    by = {r["slug"]: r for r in rows}
    reg_html = ""
    for rg, sl in REGIONS:
        cards = ""
        for x in sorted((by[z] for z in sl if z in by), key=lambda r: r["gu"]):
            cls = "rn" if x["p"] >= 15 else "wd" if x["w"] >= 30 else ""
            rain = f'<span class="rr">વરસાદ {x["p"]}%</span>' if x["p"] >= 15 else "વરસાદ નહીં"
            cards += (f'<a class="dc2 {cls}" href="/{x["slug"]}/"><span class="n">{e(x["gu"])}<i>{_emo(x["wc"])}</i></span>'
                      f'<span class="tp"><span class="lo">{x["lo"]}°</span><span class="hi">{x["hi"]}°</span></span>'
                      f'<small>{e(x["sky"] or "")}</small><small style="white-space:nowrap">{rain} · 💨 {x["w"]} km/h</small></a>')
        reg_html += f'<section class="rg" id="r{REGIONS.index((rg, sl))}"><h2>📍 {e(rg)}</h2><div class="dg2">{cards}</div></section>'
    jump = "".join(f'<a href="#r{k}">{e(rg)}</a>' for k, (rg, _) in enumerate(REGIONS))
    CITY = [("ahmedabad", "ahmedabad-city", "અમદાવાદ"), ("surat", "surat-city", "સુરત"), ("vadodara", "vadodara", "વડોદરા"),
            ("rajkot", "rajkot", "રાજકોટ"), ("bhavnagar", "bhavnagar", "ભાવનગર"), ("jamnagar", "jamnagar", "જામનગર"),
            ("junagadh", "junagadh-city", "જૂનાગઢ"), ("gandhinagar", "gandhinagar", "ગાંધીનગર"), ("kutch", "bhuj", "ભુજ"),
            ("mehsana", "mehsana", "મહેસાણા")]
    try:  # the city pages' own numbers, so the table agrees with the page it links to
        tk = json.load(open(os.path.join(ROOT, "data", "talukas.json"), encoding="utf-8"))
        ti = tk["days"].index(date)
    except Exception:  # noqa: BLE001
        tk, ti = {"t": {}}, -1

    def cval(d, t):
        z = tk["t"].get(f"{d}/{t}") if ti >= 0 else None
        if z and ti < len(z.get("mn", [])):
            return z["mn"][ti], z["mx"][ti], z["pp"][ti]
        return by[d]["lo"], by[d]["hi"], by[d]["p"]
    city_html = ""
    for d, t, cn in CITY:
        if d not in by or not os.path.exists(os.path.join(ROOT, d, t, "index.html")):
            continue
        lo, hi, pp = cval(d, t)
        rn = f'<span class="wet">વરસાદ {pp}%</span>' if pp >= 15 else "વરસાદ નહીં"
        city_html += f'<tr><td><a href="/{d}/{t}/">{e(cn)}</a></td><td>{lo}° / {hi}°</td><td>{rn}</td></tr>'

    faq_html = "".join(f'<details class="q"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    body = f"""
<h1>📅 આવતીકાલનું ગુજરાતનું હવામાન</h1>
<p id="stale" class="st" hidden>આ આંકડા {e(dlabel)}ના છે. નવી આગાહી થોડી વારમાં અહીં આવશે.</p>
<div class="tw"><p class="dt">{e(dlabel)}</p><p>{e(summ)}</p>{f"<p>🥶 {e(cold_line)}</p>" if cold_line else ""}</div>
<div class="hl">
 <div style="--a:#2f7fd1"><small>🥶 સૌથી વધુ ઠંડી</small><b>{e(cold['gu'])} {cold['lo']}°</b></div>
 <div style="--a:#e2603a"><small>🌡️ સૌથી વધુ ગરમી</small><b>{e(hot['gu'])} {hot['hi']}°</b></div>
 <div style="--a:#0f5aa8"><small>🌧️ વરસાદવાળા જિલ્લા</small><b>{len(wet)} / {len(rows)}</b></div>
 <div style="--a:#7b6ad1"><small>💨 જોરદાર પવન</small><b>{len(windy)} જિલ્લા</b></div>
</div>
<h2>મોટાં શહેરોમાં આવતીકાલનું હવામાન</h2>
<table class="tt"><tr><th>શહેર</th><th>લઘુતમ / મહત્તમ</th><th>વરસાદ</th></tr>{city_html}</table>
<h2>જિલ્લાવાર આવતીકાલનું હવામાન</h2>
<p class="note">વાદળી = સવારનું લઘુતમ, નારંગી = બપોરનું મહત્તમ તાપમાન. 💨 = પવન. જિલ્લા પર દબાવો: તાલુકાવાર, કલાકવાર અને 15 દિવસનું હવામાન.</p>
<nav class="rj" aria-label="વિસ્તાર">{jump}</nav>{reg_html}
<h2>સામાન્ય પ્રશ્નો</h2>{faq_html}
<p class="note">સ્ત્રોત: ECMWF IFS 9 કિમી અને બીજાં 4 મોડેલ, Open-Meteo દ્વારા. આગાહી છે, ખાતરી નથી. સત્તાવાર ચેતવણી માટે <a href="https://mausam.imd.gov.in/" rel="noopener">IMD</a>.</p>
<script>(function(){{try{{const n=new Date(Date.now()+(330+new Date().getTimezoneOffset())*6e4),t=n.getFullYear()+'-'+String(n.getMonth()+1).padStart(2,'0')+'-'+String(n.getDate()).padStart(2,'0');if(t>='{date}')document.getElementById('stale').hidden=false}}catch(e){{}}}})()</script>
"""
    out = os.path.join(ROOT, SLUG)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, url, head, body))
