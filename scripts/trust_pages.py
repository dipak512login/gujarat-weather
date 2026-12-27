"""Three short trust pages linked from the footer on every page:
/sudhara-ane-fariyad/ (how to report a mistake, our promise, list of corrections from data/corrections.json),
/strot-ane-paddhati/ (where every number comes from and how often it changes),
/asvikaran/ (disclaimer).
"""
import html
import json
import os

import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
GMON = ["જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટેમ્બર", "ઑક્ટોબર", "નવેમ્બર", "ડિસેમ્બર"]
MAIL = "gujarathavaman.in@gmail.com"
CSS = (".tp p,.tp li{font-size:17px;line-height:1.65}.tp h2{font-size:21px;margin:22px 0 8px}"
       ".tp .bx{background:#fff8e1;border:2px solid #e9b61b;border-radius:14px;padding:12px 16px;margin:12px 0}"
       ".tp .cl{list-style:none;padding:0}.tp .cl li{border-left:5px solid #2e9e5b;background:#f4f7f5;border-radius:0 10px 10px 0;padding:8px 12px;margin:8px 0}"
       ".tp .cl b{display:block;font-size:14px;color:#1b5632}.tp table{width:100%;border-collapse:collapse}.tp td{border-bottom:1px solid #dfe6e1;padding:8px 4px;vertical-align:top;font-size:16px}"
       ".tp td:first-child{font-weight:700;width:34%}")


def gdate(iso):
    y, m, d = map(int, iso.split("-"))
    return f"{d} {GMON[m - 1]} {y}"


def _write(slug, title, desc, body, crumb):
    url = SITE + slug + "/"
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]}
    head = (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style>')
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, "index.html"), "w", encoding="utf-8").write(
        news.page(title, desc, url, head, f'<div class="tp">{body}</div>'))


def build():
    e = html.escape
    try:
        cor = json.load(open(os.path.join(ROOT, "data", "corrections.json"), encoding="utf-8"))["items"]
    except Exception:  # noqa: BLE001
        cor = []
    cl = "".join(f'<li><b>{e(gdate(c["date"]))}</b>{e(c["what"])}</li>' for c in cor) or "<li>હજુ કોઈ સુધારો નોંધાયો નથી.</li>"
    _write("sudhara-ane-fariyad", "સુધારા અને ફરિયાદ: ભૂલ જણાય તો જણાવો | ગુજરાત હવામાન",
           "ગુજરાત હવામાન પર કોઈ આંકડો, ચેતવણી કે સલાહ ખોટી લાગે તો કેવી રીતે જણાવવું, અમે શું કરીએ છીએ અને અત્યાર સુધી કરેલા સુધારા.",
           f"""<h1>✍️ સુધારા અને ફરિયાદ</h1>
<div class="bx"><p><b>કોઈ આંકડો, ચેતવણી, યોજનાની તારીખ કે સલાહ ખોટી લાગે તો અમને જરૂર જણાવો.</b></p>
<p>✉️ ઇમેઇલ: <a href="mailto:{MAIL}?subject=%E0%AA%B8%E0%AB%81%E0%AA%A7%E0%AA%BE%E0%AA%B0%E0%AB%8B">{MAIL}</a></p></div>
<h2>ઇમેઇલમાં શું લખવું</h2><ul>
<li>કયું પાનું (લિંક કૉપી કરીને મોકલો) અને કયો જિલ્લો કે તાલુકો.</li>
<li>શું ખોટું લાગ્યું, અને સાચું શું છે (શક્ય હોય તો સ્ત્રોત કે ફોટો).</li>
<li>તારીખ અને સમય, કારણ કે હવામાનના આંકડા દર થોડા કલાકે બદલાય છે.</li></ul>
<h2>અમે શું કરીએ છીએ</h2><ul>
<li>3 કામકાજના દિવસમાં જવાબ આપવાનો પ્રયત્ન કરીએ છીએ.</li>
<li>ભૂલ સાચી હોય તો સુધારીએ છીએ અને નીચેની યાદીમાં તારીખ સાથે નોંધીએ છીએ.</li>
<li>હવામાનની આગાહી મોડેલ પરથી બને છે; આગાહી અને ખરેખર હવામાનમાં ફરક ભૂલ ગણાતો નથી, પણ તેની પણ જાણ કરશો તો અમારા ચોકસાઈના રેકોર્ડમાં મદદ થશે.</li></ul>
<h2>અત્યાર સુધીના સુધારા</h2><ul class="cl">{cl}</ul>
<p>આ વેબસાઇટ Bhini ‘Farmer’ ચલાવે છે; તે સરકારી સંસ્થા નથી. વધુ માહિતી: <a href="/about/">અમારા વિશે</a>.</p>""", "સુધારા અને ફરિયાદ")

    rows = [
        ("હવામાનની આગાહી (તાપમાન, વરસાદ, પવન)", "યુરોપનું ECMWF IFS મોડેલ (9 કિમી), Open-Meteo દ્વારા. દર 3 કલાકે અપડેટ."),
        ("વરસાદની શક્યતા (%)", "ECMWFના 51 રનમાંથી કેટલા રનમાં દિવસનો વરસાદ 1 મિમી કે વધુ છે."),
        ("ભરોસો (ઊંચો / મધ્યમ / ઓછો)", "51 રન અને પાંચ મોડેલ (ECMWF, ECMWF AI, ICON, GFS, UKMO) કેટલાં સહમત છે."),
        ("ચેતવણીનો રંગ (નકશો, જિલ્લા પાના)", "અમારા મોડેલના નિયમ અને સત્તાવાર ચેતવણી (NDMA SACHET, IMD બુલેટિન), જે વધારે હોય તે. સત્તાવાર ચેતવણી પર સ્ત્રોતનું નામ લખેલું હોય છે."),
        ("IMD ચેતવણી અને બુલેટિન", "IMDના રોજના રાષ્ટ્રીય બુલેટિનમાંથી ગુજરાતનો ભાગ, દર કલાકે તપાસાય છે; બુલેટિનની તારીખ અને સમય સાથે."),
        ("છંટકાવનો સમય", "કલાકવાર આગાહી: વરસાદ શક્યતા 40%+, પવન 15 km/h+ કે આંચકા 25 km/h+ હોય તે કલાક 'ન છાંટો'. સળંગ 2 સલામત કલાક હોય તો જ દિવસ છંટકાવ માટે સારો."),
        ("પાક અને પશુપાલન સલાહ", "હવામાનના આંકડા પરથી અમારા સામાન્ય નિયમ. દવા કે ડોઝની ભલામણ નથી; સ્થાનિક કૃષિ અધિકારી સાથે મેળવો."),
        ("પંચાંગ", "સૂર્ય-ચંદ્રની સ્થિતિ પરથી ગણતરી (લાહિરી અયનાંશ, જિલ્લાના સૂર્યોદય પ્રમાણે). છાપેલા પંચાંગ સાથે એક-બે મિનિટનો ફરક શક્ય."),
        ("ચોમાસું 2027 પાનું", "NOAA CPCનો સાપ્તાહિક અલ નીનો આંક (દર સોમવારે), અને દર મહિને NOAA, WMO, IMD, INCOISના અહેવાલ પરથી વિશ્લેષણ."),
        ("સરકારી યોજનાઓ", "સરકારની જાહેરાત અને સત્તાવાર પોર્ટલ. દરેક યોજના પર 'છેલ્લે ચકાસ્યું' તારીખ; ચોક્કસ છેલ્લી તારીખ ન હોય તો અંદાજિત તારીખ લખતા નથી."),
    ]
    tr = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in rows)
    _write("strot-ane-paddhati", "સ્ત્રોત અને પદ્ધતિ: આંકડા ક્યાંથી આવે છે | ગુજરાત હવામાન",
           "ગુજરાત હવામાન પરની આગાહી, ચેતવણી, છંટકાવનો સમય, પંચાંગ અને યોજનાની માહિતી ક્યાંથી આવે છે અને કેટલી વાર અપડેટ થાય છે.",
           f"""<h1>📚 સ્ત્રોત અને પદ્ધતિ</h1><p>આ વેબસાઇટ પરનો દરેક આંકડો ક્યાંથી આવે છે અને કેવી રીતે ગણાય છે, તે અહીં સાદી ભાષામાં છે.</p>
<table>{tr}</table>
<h2>અમે શું નથી કરતા</h2><ul><li>પોતાની રીતે ચેતવણી કે આગાહીના આંકડા બનાવીને સત્તાવાર તરીકે બતાવતા નથી.</li>
<li>જૂનો આંકડો 'આજનો' કહીને બતાવતા નથી; દરેક આંકડા સાથે તેની તારીખ હોય છે.</li><li>જાહેરાત કે વ્યક્તિગત ટ્રેકિંગ કરતા નથી.</li></ul>
<p>ભૂલ જણાય તો: <a href="/sudhara-ane-fariyad/">સુધારા અને ફરિયાદ</a>.</p>""", "સ્ત્રોત અને પદ્ધતિ")

    _write("asvikaran", "અસ્વીકરણ (Disclaimer) | ગુજરાત હવામાન",
           "ગુજરાત હવામાન સરકારી વેબસાઇટ નથી. આગાહી, ચેતવણી અને ખેતી સલાહ કેવી રીતે વાપરવી અને તેની મર્યાદા.",
           f"""<h1>⚖️ અસ્વીકરણ</h1><ul>
<li>ગુજરાત હવામાન (gujarathavaman.in) સરકારી કે IMDની વેબસાઇટ નથી. સત્તાવાર ચેતવણી માટે <a href="https://mausam.imd.gov.in/" rel="noopener">IMD</a> અને સ્થાનિક તંત્રની સૂચના માનો.</li>
<li>હવામાનની આગાહી કમ્પ્યુટર મોડેલ પરથી બને છે અને ખોટી પણ પડી શકે છે, ખાસ કરીને 3 દિવસથી આગળ.</li>
<li>પાક, છંટકાવ, પિયત અને પશુપાલનની સલાહ સામાન્ય માર્ગદર્શન છે. દવા, ખાતર કે ડોઝ માટે કૃષિ યુનિવર્સિટી, સ્થાનિક કૃષિ અધિકારી કે પશુ ડૉક્ટરની સલાહ લો.</li>
<li>યોજનાઓની માહિતી ચકાસેલી તારીખ સુધી સાચી છે; અરજી કરતાં પહેલાં સત્તાવાર પોર્ટલ પર ખાતરી કરો.</li>
<li>પંચાંગ ખગોળીય ગણતરી પરથી છે; ધાર્મિક વિધિ માટે તમારા પંડિત કે છાપેલા પંચાંગને માન્ય ગણો.</li>
<li>આ વેબસાઇટ પરની માહિતીના આધારે લીધેલા નિર્ણયથી થતા નુકસાન માટે અમે જવાબદાર નથી.</li></ul>
<p>પ્રશ્ન કે સુધારા માટે: <a href="mailto:{MAIL}">{MAIL}</a> · <a href="/sudhara-ane-fariyad/">સુધારા અને ફરિયાદ</a></p>""", "અસ્વીકરણ")
