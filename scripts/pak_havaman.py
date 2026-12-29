"""/pak-havaman/ (પાક અને હવામાન): what weather five main Gujarat crops need, and which weather hurts them.

Every fact on these pages comes from an official or research source listed under it (ICAR institutes, ICAR-CRIDA,
the Govt of India oilseeds mission, ICRISAT). Season months come from scripts/crop_guide.py, the same table that
/crop-advice/ uses. Live parts, rebuilt with every data run: this month's crop stage and what to watch (crop_guide),
and today's market price range from data/mandi.json. No pesticide, fertiliser or dose advice: for that the page
points to the KVK or the agriculture university.
"""
import html
import json
import os
from datetime import datetime, timedelta, timezone

import news
from crop_guide import G

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
BASE = "pak-havaman"
IST = timezone(timedelta(hours=5, minutes=30))
MON = ["જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઓગસ્ટ", "સપ્ટેમ્બર", "ઓક્ટોબર", "નવેમ્બર", "ડિસેમ્બર"]
e = html.escape

S = {  # sources: key -> (name shown, url)
    "icar_cumin": ("ICAR: ટૂંકા ગાળાની જીરાની જાત CZC-94 (ICAR-CAZRI, જોધપુર)", "https://icar.org.in/hi/node/1278"),
    "vikas_cumin": ("Vikaspedia (ભારત સરકાર): જીરાના રોગ અને તેને અનુકૂળ હવામાન", "https://vikaspedia.in/agriculture/crop-production/integrated-pest-managment/ipm-for-spice-crops/ipm-strategies-for-cumin/diseases-and-symptoms"),
    "nrcss": ("ICAR-NRC બીજ મસાલા (અજમેર), Int. J. Seed Spices: જીરામાં સંરક્ષિત ખેતી", "https://epubs.icar.org.in/index.php/IJSS/article/download/187293/68789/567515"),
    "crida_cotton": ("ICAR-CRIDA અને CICR: વરસાદ આધારિત કપાસ માટે જિલ્લાવાર ટેક્નોલોજી", "https://www.icar-crida.res.in/assets/img/Books/2004-05/Cotton.pdf"),
    "cicr_deficit": ("ICAR-CICR નાગપુર: ઓછા વરસાદમાં કપાસ માટે સલાહ (2023)", "https://cicr.icar.gov.in/wp-content/uploads/Cotton-Advisory-Contingency-measures-for-deficit-rainfal-2023.pdf"),
    "cicr_climate": ("ICAR-CICR: Cotton in the Climate Trap", "https://cicr.icar.gov.in/wp-content/uploads/PA_13_Climate_trap.pdf"),
    "ncc_rain": ("National Cotton Council (અમેરિકા): ખુલ્લા જીંડવા પર ભારે વરસાદની અસર", "https://www.cotton.org/tech/physiology/cpt/fiberquality/upload/CPT-Nov92-REPOP.pdf"),
    "dgr": ("ICAR-મગફળી સંશોધન નિયામકાલય (DGR), જૂનાગઢ: પાણીની ખેંચમાં મગફળી", "https://krishi.icar.gov.in/jspui/bitstream/123456789/37126/1/...............chapter%201%20%28Recent%20Advances%20in%20Crop%20Physiology%29.pdf"),
    "icrisat": ("ICRISAT: મગફળીમાં અફલાટોક્સિનનું નિયંત્રણ", "https://issca.icrisat.org/template/assets/pdf/15_Holistic%20solutions%20for%20aflatoxin%20management.pdf"),
    "ippj": ("Indian Phytopathology (ICAR e-Pubs): હવામાન અને મગફળીમાં અફલાટોક્સિન", "https://epubs.icar.org.in/index.php/IPPJ/article/download/18398/8888/40548"),
    "indfarm_wheat": ("Indian Farming (ICAR): મોડી વાવણી અને ગરમી સહન કરતી ઘઉંની જાતો", "https://epubs.icar.org.in/index.php/IndFarm/article/download/84320/34690/215369"),
    "jwr": ("Journal of Cereal Research (ICAR-IIWBR): ઘઉંમાં અંતિમ ગરમીનો તણાવ", "https://epubs.icar.org.in/index.php/JWR/article/download/79252/36743/231022"),
    "indfarm_agromet": ("Indian Farming (ICAR), જાન્યુ. 2025: સૂકા વિસ્તારોમાં હવામાનના આત્યંતિક બનાવો", "https://epubs.icar.org.in/index.php/IndFarm/article/download/163896/59175/452093"),
    "nmoop": ("ભારત સરકાર, કૃષિ મંત્રાલય, તેલીબિયાં વિભાગ (NMOOP): દિવેલાની રજૂઆત (SlideShare પર)", "https://www.slideshare.net/aashishaabhi/castor28032017pptx"),
    "unseasonal": ("Business Standard: ગુજરાતમાં 2010ના કમોસમી વરસાદથી ખેતીનું નુકસાન", "https://www.business-standard.com/article/markets/unseasonal-rains-cost-rs-3-312-cr-to-state-agriculture-111031100025_1.html"),
}

CROPS = [
    {"id": "jiru", "gu": "જીરું", "mandi": "cumin", "en": "Cumin",
     "intro": "જીરું શિયાળાનો (રવી) પાક છે, અને ગુજરાત તથા રાજસ્થાન તેના મુખ્ય વિસ્તાર છે. આ પાક હવામાન પ્રત્યે ખૂબ સંવેદનશીલ છે: થોડા દિવસનું વાદળછાયું, ભેજવાળું હવામાન પણ આખો પાક બગાડી શકે છે.",
     "need": [("જીરાના છોડને સારી વૃદ્ધિ માટે <b>ઠંડું અને સૂકું હવામાન</b> જોઈએ.", "icar_cumin")],
     "risk": [("<b>ચરમી (કાળિયો, અલ્ટરનેરિયા બ્લાઇટ):</b> ભીના હવામાનમાં, 20 થી 32 ડિગ્રી સેલ્સિયસ તાપમાન સાથે વધુ ભેજ અને વાદળછાયું હવામાન હોય ત્યારે આ રોગ ઝડપથી ફેલાય છે. ફૂલ આવે ત્યારે તે ફાટી નીકળે તો દાણા પૂરા બંધાતા નથી.", "vikas_cumin"),
              ("<b>ભૂકી છારો:</b> ફેબ્રુઆરી-માર્ચમાં ફૂલ વખતે વાદળછાયા હવામાનમાં આવે છે; 20 થી 25 ડિગ્રી સેલ્સિયસ, ઠંડું ભેજવાળું હવામાન અથવા 80 ટકાથી વધુ ભેજ તેને અનુકૂળ છે.", "vikas_cumin"),
              ("<b>વાદળછાયું હવામાન:</b> ફૂલ અને દાણા બેસવાના સમયે પશ્ચિમી વિક્ષેપને લીધે થતું વાદળછાયું હવામાન મોટું જોખમ છે; ડિસેમ્બર-જાન્યુઆરીની ખૂબ ઠંડી પણ નુકસાન કરે છે.", "nrcss"),
              ("<b>અચાનક ગરમી અને સૂકા પવન:</b> ફેબ્રુઆરી-માર્ચમાં દિવસનું તાપમાન અચાનક વધે અને સૂકા પવન ફૂંકાય તો ઉત્પાદન ઘટે છે.", "icar_cumin")],
     "watch": "વાદળ અને ભેજની આગાહી જુઓ: ફૂલ વખતે બે-ત્રણ દિવસ વાદળછાયું, ભેજવાળું હવામાન રહે તો તરત ખેતર તપાસો અને KVK કે કૃષિ યુનિવર્સિટીની સલાહ લો."},
    {"id": "kapas", "gu": "કપાસ", "mandi": "cotton", "en": "Cotton",
     "intro": "કપાસ ચોમાસાનો (ખરીફ) પાક છે, અને ગુજરાતમાં મોટા ભાગે વરસાદ આધારિત વવાય છે. વાવણીનો સમય, ફૂલ-જીંડવા વખતે ભેજ અને વીણી વખતે સૂકું હવામાન, આ ત્રણ તેના માટે સૌથી અગત્યનાં છે.",
     "need": [("કપાસ 43 ડિગ્રી સેલ્સિયસ જેટલી ગરમી સહન કરી શકે છે, પણ તાપમાન 21 ડિગ્રીથી નીચે જાય તો તેની વૃદ્ધિ સારી થતી નથી.", "crida_cotton"),
              ("જીંડવા બેસે ત્યારે <b>ગરમ દિવસ અને ઠંડી રાત</b>, એટલે કે દિવસ અને રાતના તાપમાનમાં મોટો ફરક, જીંડવા અને રૂના સારા વિકાસ માટે અનુકૂળ છે.", "crida_cotton"),
              ("<b>વાવણી:</b> ત્રણ દિવસમાં કુલ આશરે 70 મિલીમીટર વરસાદ પડે અને દિવસનું તાપમાન 35 ડિગ્રી સુધી નીચે આવે પછી સમયસર વાવણી કરવી; કોરામાં વાવણી જોખમી છે.", "cicr_deficit")],
     "risk": [("<b>ફૂલ અને જીંડવા વખતે પાણીની ખેંચ:</b> આ સમયે ભેજ ન મળે તો ઉત્પાદન ઘટે છે.", "cicr_climate"),
              ("<b>ખુલ્લા જીંડવા પર ભારે વરસાદ:</b> રૂનો રંગ ઝાંખો પડે છે અને ગુણવત્તા તથા ઉત્પાદન બંને ઘટે છે.", "ncc_rain"),
              ("<b>કમોસમી વરસાદ:</b> સપ્ટેમ્બરથી નવેમ્બરના કમોસમી વરસાદે ગુજરાતમાં કપાસ, મગફળી અને દિવેલાને મોટું નુકસાન કર્યું હોવાના દાખલા છે.", "unseasonal")],
     "watch": "વીણીના દિવસોમાં વરસાદની આગાહી જુઓ: વરસાદ પહેલાં ખુલ્લા જીંડવા વીણી લો, અને વીણેલો કપાસ ઢાંકેલી, કોરી જગ્યાએ રાખો."},
    {"id": "magfali", "gu": "મગફળી", "mandi": "groundnut", "en": "Groundnut",
     "intro": "મગફળી સૌરાષ્ટ્રનો મુખ્ય પાક છે: ચોમાસામાં વરસાદ આધારિત, અને ઉનાળામાં પિયતથી. તેના ડોડવા જમીનમાં બેસે છે, એટલે વરસાદની વહેંચણી અને કાઢણી પછી સુકવણી ઉત્પાદન અને ગુણવત્તા બંને નક્કી કરે છે.",
     "need": [("મગફળીને <b>ગરમ ઋતુ</b> અને 500 થી 1,000 મિલીમીટર જેટલો, <b>સરખી રીતે વહેંચાયેલો વરસાદ</b> જોઈએ.", "dgr")],
     "risk": [("<b>ડોડવા બેસતી વખતે વરસાદની ખેંચ:</b> ડોડવાના વિકાસ વખતે સૂકા ગાળા આવે તો અફલાટોક્સિન (ઝેરી ફૂગ) થવાનું જોખમ નોંધપાત્ર વધે છે.", "ippj"),
              ("<b>કાઢણી વખતે વરસાદ:</b> કાઢણી વખતે કે પછી વરસાદથી ડોડવા ભીના થાય તો પણ અફલાટોક્સિનનું જોખમ વધે છે.", "ippj"),
              ("<b>સુકવણી:</b> ડોડવા લાંબો સમય જમીન સાથે ન રાખવા, ખુલ્લી જમીનને બદલે તાડપત્રી પર સૂકવવા, અને ભેજ 10 ટકાથી નીચે આવે પછી જ ભરવા.", "icrisat")],
     "watch": "કાઢણી પહેલાં 4-5 દિવસની આગાહી જુઓ: વરસાદ ન હોય એવા દિવસો પસંદ કરો, અને સૂકવવા માટે તાડપત્રી તૈયાર રાખો."},
    {"id": "ghau", "gu": "ઘઉં", "mandi": "wheat", "en": "Wheat",
     "intro": "ઘઉં શિયાળાનો (રવી) પિયત પાક છે. ગુજરાતમાં તેના માટે સૌથી મોટું હવામાન જોખમ ઠંડી નહીં, પણ ફેબ્રુઆરી-માર્ચમાં દાણા ભરાતી વખતે આવતી ગરમી છે.",
     "need": [("દાણા ભરાવાના સમયે સરેરાશ મહત્તમ તાપમાન 30 ડિગ્રી સેલ્સિયસથી વધે તો ઉત્પાદન પર અસર થાય છે: યોગ્ય તાપમાનથી દર 1 ડિગ્રી વધારે ગરમીએ આશરે 3 થી 4 ટકા ઉત્પાદન ઘટે છે.", "indfarm_wheat")],
     "risk": [("<b>મોડી વાવણી:</b> મોડા વવાયેલા ઘઉં દાણા ભરાતી વખતે ગરમીમાં સપડાય છે; આ અંતિમ ગરમીથી દાણા ભરાવાનો સમય ટૂંકો થાય છે અને દાણા ચીમળાયેલા, હલકા રહે છે.", "indfarm_wheat"),
              ("<b>ફૂલ પછી 31 ડિગ્રીથી વધુ ગરમી:</b> દાણા ભરાવાની ઝડપ ઘટાડે છે.", "jwr"),
              ("<b>અચાનક ઠંડી:</b> શિયાળામાં તાપમાન અચાનક ગગડે તો ફૂલ કે દાણા બેસવાના સમયે ઘઉં અને રાઈને નુકસાન થઈ શકે છે.", "indfarm_agromet")],
     "watch": "ફેબ્રુઆરી-માર્ચમાં મહત્તમ તાપમાનની આગાહી જુઓ: દાણા ભરાતી વખતે ગરમી 33-35 ડિગ્રી તરફ જાય તો પિયતનું આયોજન કૃષિ નિષ્ણાતની સલાહ મુજબ કરો."},
    {"id": "erando", "gu": "દિવેલા (એરંડા)", "mandi": "castor", "en": "Castor",
     "intro": "દિવેલા (એરંડા) ગુજરાતનો મોટો તેલીબિયાં પાક છે, જે ઉત્તર ગુજરાત અને કચ્છ-સૌરાષ્ટ્રમાં વરસાદ આધારિત અને પિયત બંને રીતે વવાય છે. લાંબો પાક હોવાથી તે ચોમાસું અને શિયાળો બંને ઋતુ જુએ છે.",
     "need": [("<b>મધ્યમ તાપમાન (20 થી 26 ડિગ્રી સેલ્સિયસ) અને ઓછો ભેજ</b> હોય ત્યારે દિવેલાનું ઉત્પાદન સૌથી સારું આવે છે.", "nmoop"),
              ("દિવેલા લાંબા સૂકા ગાળા સહન કરી શકે છે.", "nmoop")],
     "risk": [("<b>પાણી ભરાવું:</b> દિવેલા ખેતરમાં પાણી ભરાઈ રહે તે સહન કરી શકતા નથી; ભારે વરસાદ પછી નિકાલની વ્યવસ્થા રાખો.", "nmoop"),
              ("<b>કમોસમી વરસાદ:</b> સપ્ટેમ્બરથી નવેમ્બરના કમોસમી વરસાદે ગુજરાતમાં દિવેલાને પણ મોટું નુકસાન કર્યું હોવાના દાખલા છે.", "unseasonal")],
     "watch": "ભારે વરસાદની આગાહી હોય ત્યારે ખેતરમાંથી પાણીના નિકાલની તૈયારી રાખો; વીણી વખતે વરસાદ ન હોય એવા દિવસો પસંદ કરો."},
]

CSS = """
.ph{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0 12px}.ph span{background:#eef4f0;border-radius:999px;padding:5px 12px;font-size:15px;font-weight:700;color:#17552b}
.pc2{background:#fff;border:1px solid #dfe6e1;border-radius:16px;padding:12px 16px;margin:12px 0}.pc2 h2{font-size:20px;margin:2px 0 8px}
.pc2 li{font-size:16.5px;line-height:1.6;margin:6px 0}.pc2 li sup a{font-size:12px;color:#1b5632;text-decoration:none;font-weight:700}
.now{background:#fff8e1;border:2px solid #e9b61b;border-radius:16px;padding:12px 16px;margin:12px 0}.now h2{font-size:20px;margin:2px 0 6px}.now p{margin:5px 0;font-size:16.5px;line-height:1.55}
.pr2{background:#eef4f0;border-radius:14px;padding:10px 14px;margin:12px 0}.pr2 p{margin:4px 0;font-size:16.5px}.pr2 a{font-weight:800;color:#1b5632}
.lk2{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}.lk2 a{background:#1b5632;color:#fff;border-radius:12px;padding:9px 13px;font-weight:700;text-decoration:none;font-size:16px}
ol.src{font-size:14.5px;line-height:1.5;color:#3c4a41}ol.src a{color:#1b5632;word-break:break-word}
.cg{display:grid;gap:10px;margin:12px 0}.cg a{display:block;background:#fff;border:1px solid #dfe6e1;border-radius:16px;padding:12px 16px;text-decoration:none;color:inherit}
.cg b{font-size:20px;color:#14361f}.cg small{display:block;font-size:15px;color:#5b6a60;margin-top:3px}
"""


def months(c):
    st = G.get(c["id"], [])
    sow = [s for s in st if "વાવણી" in s["s"]]
    har = [s for s in st if s.get("h")]
    f = lambda xs: " અને ".join(dict.fromkeys(MON[m - 1] for s in xs for m in s["m"]))
    return f(sow), f(har)


def stage_now(c, m):
    for s in G.get(c["id"], []):
        if m in s["m"]:
            return s
    return None


def price(c, ms):
    rows = [(y, x) for y in ms for x in y["crops"] if x["id"] == c["mandi"]]
    if not rows:
        return ""
    top = max(rows, key=lambda r: r[1]["hi"])
    his = sorted(r[1]["hi"] for r in rows)
    date = max(y["date"] for y, _ in rows)
    d = datetime.fromisoformat(date)
    t0 = datetime.fromisoformat(top[0]["date"])
    td = f" ({t0.day} {MON[t0.month - 1]}નો ભાવ)" if top[0]["date"] != date else ""
    return (f'<div class="pr2"><p><b>💰 {e(c["gu"])}નો ભાવ:</b> {len(rows)} યાર્ડમાં ઊંચો ભાવ ₹{his[0]:,} થી ₹{his[-1]:,} (20 કિલો); '
            f'સૌથી ઊંચો {e(top[0]["gu"])} યાર્ડમાં ₹{top[1]["hi"]:,}{td}. છેલ્લો અહેવાલ: {d.day} {MON[d.month - 1]}.</p>'
            f'<p><a href="/bajar-bhav/{e(c["mandi"])}/">બધાં યાર્ડના ભાવ જુઓ →</a></p></div>')


def build(dists):
    try:
        ms = json.load(open(os.path.join(ROOT, "data", "mandi.json"), encoding="utf-8")).get("markets", [])
    except Exception:  # noqa: BLE001
        ms = []
    now = datetime.now(IST)
    m = now.month
    urls = []
    for c in CROPS:
        sow, har = months(c)
        used = []

        def cite(k):
            if k not in used:
                used.append(k)
            n = used.index(k) + 1
            return f'<sup><a href="#s{n}">[{n}]</a></sup>'

        need = "".join(f"<li>{t} {cite(k)}</li>" for t, k in c["need"])
        risk = "".join(f"<li>{t} {cite(k)}</li>" for t, k in c["risk"])
        st = stage_now(c, m)
        nowbox = (f'<div class="now"><h2>📅 {MON[m - 1]}માં {e(c["gu"])}</h2><p><b>પાકની અવસ્થા:</b> {e(st["s"])}.</p>'
                  + "".join(f"<p>👀 {e(w)}</p>" for w in st.get("watch", [])[:3])
                  + f'<p>🌦️ {e(c["watch"])}</p></div>') if st else (
                  f'<div class="now"><h2>📅 {MON[m - 1]}માં {e(c["gu"])}</h2><p>આ મહિને સામાન્ય રીતે {e(c["gu"])}નો પાક ખેતરમાં નથી હોતો.</p>'
                  f'<p>🌦️ {e(c["watch"])}</p></div>')
        src = "".join(f'<li id="s{i + 1}"><a href="{e(S[k][1])}" rel="noopener">{e(S[k][0])}</a></li>' for i, k in enumerate(used))
        title = f"{c['gu']} અને હવામાન: કેવું હવામાન જોઈએ, કયું હવામાન નુકસાન કરે | {c['en']} Weather Gujarat"
        desc = (f"{c['gu']}ના પાક માટે જરૂરી તાપમાન અને વરસાદ, હવામાનનાં મુખ્ય જોખમ, {MON[m - 1]}માં પાકની અવસ્થા અને આજનો બજાર ભાવ. "
                "ICAR અને સંશોધન સંસ્થાઓના સ્ત્રોત સાથે.")
        body = f"""<h1>🌾 {e(c['gu'])} અને હવામાન</h1>
<div class="ph">{f'<span>વાવણી: {e(sow)}</span>' if sow else ''}{f'<span>કાપણી/વીણી: {e(har)}</span>' if har else ''}</div>
<p style="font-size:17px;line-height:1.6">{c['intro']}</p>
{nowbox}
<section class="pc2"><h2>✅ {e(c['gu'])}ને કેવું હવામાન જોઈએ</h2><ul>{need}</ul></section>
<section class="pc2"><h2>⚠️ હવામાનનાં મુખ્ય જોખમ</h2><ul>{risk}</ul></section>
{price(c, ms)}
<div class="lk2"><a href="/crop-advice/">👨‍🌾 મારા જિલ્લાની પાક સલાહ</a><a href="/vavetar-calendar/">📅 વાવેતર કેલેન્ડર</a><a href="/">🌦️ આજનું હવામાન</a></div>
<div class="mi" style="background:#f4f7f5;border-radius:14px;padding:10px 14px"><p style="font-size:15.5px;line-height:1.55">ℹ️ આ પાનું પાક અને હવામાનની સામાન્ય માહિતી આપે છે. દવા, ખાતર કે તેના ડોઝ માટે તમારા જિલ્લાના કૃષિ વિજ્ઞાન કેન્દ્ર (KVK), કૃષિ યુનિવર્સિટી કે ખેતીવાડી અધિકારીની સલાહ લો. વાવણી-કાપણીના મહિના ગુજરાતનો સામાન્ય સમય છે; જાત અને વિસ્તાર પ્રમાણે ફરક પડે છે.</p></div>
<h2 style="font-size:19px">📚 સ્ત્રોત</h2><ol class="src">{src}</ol>
<p class="yd">છેલ્લે બદલાયું: {now.day} {MON[now.month - 1]} {now.year}</p>
<p><a href="/{BASE}/">← બધા પાક અને હવામાન</a></p>"""
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": f"{c['gu']} અને હવામાન", "inLanguage": "gu",
               "description": desc, "dateModified": now.isoformat(timespec="minutes"), "mainEntityOfPage": SITE + f"{BASE}/{c['id']}/",
               "author": {"@type": "Person", "name": "Bhini 'Farmer'"}, "publisher": {"@type": "Organization", "name": "ગુજરાત હવામાન", "url": SITE},
               "citation": [S[k][1] for k in used]},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
                  {"@type": "ListItem", "position": 2, "name": "પાક અને હવામાન", "item": SITE + BASE + "/"},
                  {"@type": "ListItem", "position": 3, "name": c["gu"], "item": SITE + f"{BASE}/{c['id']}/"}]}]
        hd = (f'<meta property="og:type" content="article"><meta property="og:title" content="{e(c["gu"])} અને હવામાન">'
              f'<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}icons/share-1200x630.png">'
              + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld) + f"<style>{CSS}</style>")
        path = f"{BASE}/{c['id']}"
        os.makedirs(os.path.join(ROOT, path), exist_ok=True)
        open(os.path.join(ROOT, path, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, SITE + path + "/", hd, body))
        urls.append(path)

    cards = "".join(
        f'<a href="/{BASE}/{c["id"]}/"><b>{e(c["gu"])} ›</b><small>{e(" · ".join(x for x in months(c) if x) )}'
        f'{" · હમણાં: " + e(stage_now(c, m)["s"]) if stage_now(c, m) else ""}</small></a>' for c in CROPS)
    title = "પાક અને હવામાન: જીરું, કપાસ, મગફળી, ઘઉં, દિવેલાને કેવું હવામાન જોઈએ | Crop Weather Gujarat"
    desc = "ગુજરાતના મુખ્ય પાક માટે જરૂરી હવામાન, હવામાનનાં જોખમ અને આ મહિને પાકની અવસ્થા, ICAR અને સંશોધન સંસ્થાઓના સ્ત્રોત સાથે."
    body = f"""<h1>🌾 પાક અને હવામાન</h1>
<p style="font-size:17px;line-height:1.6">દરેક પાકને કેવું હવામાન જોઈએ અને કયું હવામાન નુકસાન કરે, તે સંશોધન સંસ્થાઓના સ્ત્રોત સાથે. દરેક પાનામાં આ મહિને પાકની અવસ્થા અને આજનો બજાર ભાવ પણ છે.</p>
<div class="cg">{cards}</div>
<div class="lk2"><a href="/crop-advice/">👨‍🌾 મારા જિલ્લાની પાક સલાહ</a><a href="/vavetar-calendar/">📅 વાવેતર કેલેન્ડર</a><a href="/bajar-bhav/">📈 બજાર ભાવ</a></div>"""
    hd = (f'<meta property="og:type" content="website"><meta property="og:title" content="પાક અને હવામાન">'
          f'<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}icons/share-1200x630.png"><style>{CSS}</style>')
    os.makedirs(os.path.join(ROOT, BASE), exist_ok=True)
    open(os.path.join(ROOT, BASE, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, SITE + BASE + "/", hd, body))
    return [BASE] + urls
