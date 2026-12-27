"""Kesar mango pages.

  kesar-keri/                    season card (Talala auction via the shared repo when Muse publishes it; otherwise the
                                 season calendar and last season's figures), mango yard prices, orchard weather alert,
                                 season calendar, past seasons, Gir Kesar GI facts, FAQ
  kesar-keri/ambani-sambhal/     month-by-month mango tree care with the same live weather alert, Gujarat varieties
Every figure has a named source. No pesticide, fertiliser or hormone doses (the page says to ask the KVK).
"""
import html
import json
import os
from datetime import datetime

import bagayat_page
import crop_page
import news

ROOT = news.ROOT
SITE = news.SITE
IST = news.IST
e = html.escape
SLUG = "kesar-keri"
CARE = "kesar-keri/ambani-sambhal"

SRC = {
    "s26": ("ગુજરાત સમાચાર, 19 જૂન 2026 (તાલાલા યાર્ડના આંકડા)",
            "https://english.gujaratsamachar.com/news/gujarat/gir-kesar-mango-season-ends-sales-nearly-double-from-last-year-98816971881.html"),
    "d26": ("DeshGujarat, 20 એપ્રિલ 2026 (હરાજીનો પહેલો દિવસ)",
            "https://deshgujarat.com/2026/04/20/kesar-mango-season-kicks-off-at-talala-10400-boxes-arrive-on-day-1/"),
    "s25": ("DeshGujarat, 14 એપ્રિલ 2026 (2025ની સિઝનના યાર્ડના આંકડા)",
            "https://deshgujarat.com/2026/04/14/talala-market-yard-to-kick-off-kesar-mango-season-on-april-19/"),
    "gi": ("ભારત સરકાર, GI રજિસ્ટ્રી: ગીર કેસર કેરી, અરજી નં. 185", "https://search.ipindia.gov.in/GIRPublic/Application/Details/185"),
    "jauh": ("જૂનાગઢ કૃષિ યુનિવર્સિટી: બાગાયત ભલામણો", "https://www.jau.in/storage/document/dynamic_document//recommendationshorticulture_20260204_1136.pdf"),
    "jaup": ("જૂનાગઢ કૃષિ યુનિવર્સિટી: પાક સંરક્ષણ ભલામણો", "https://www.jau.in/storage/document/dynamic_document//plant_protection_recommendations_20260619_1700.pdf"),
    "nhbi": ("રાષ્ટ્રીય બાગાયત બોર્ડ (NHB): આંબાનું પિયત", "https://www.nhb.gov.in/pdf/fruits/mango/man006.pdf"),
    "nhbd": ("રાષ્ટ્રીય બાગાયત બોર્ડ (NHB): ફળ ખરવું", "https://www.nhb.gov.in/pdf/fruits/mango/man003.pdf"),
    "nhbv": ("રાષ્ટ્રીય બાગાયત બોર્ડ (NHB): આંબાની જાતો", "https://nhb.gov.in/pdf/fruits/mango/man013.pdf"),
    "icar": ("ICAR, Indian Horticulture: આંબામાં જીવાત વ્યવસ્થાપન", "https://epubs.icar.org.in/index.php/IndHort/article/download/117195/45396/473163"),
    "cish": ("ICAR-CISH, Indian Horticulture: ઘનિષ્ઠ વાવેતર", "https://epubs.icar.org.in/index.php/IndHort/article/download/146134/55936/431221"),
    "apeda": ("APEDA: રાજ્ય પ્રમાણે આંબાની વ્યાપારી જાતો", "https://apeda.gov.in/apedawebsite/SubHead_Products/Mango.htm"),
    "ishs": ("ISHS (આંતરરાષ્ટ્રીય બાગાયત વિજ્ઞાન સંસ્થા): ગુજરાતની આંબાની જાતો", "https://ishs.org/ishs-article/24_5/"),
    "nau": ("નવસારી કૃષિ યુનિવર્સિટી: પરિયા કેન્દ્રની આંબાની સંકર જાતો", "https://nau.in/assets/uploads/ada49-10.-achivements_new.pdf"),
    "iari": ("ICAR, Indian Horticulture: આંબાની નવી જાતો", "https://epubs.icar.org.in/index.php/IndHort/article/download/117187/45388/473154"),
}


def src_list(keys):
    return '<ul class="ksrc">' + "".join(f'<li><a href="{e(SRC[k][1])}" target="_blank" rel="noopener">{e(SRC[k][0])}</a></li>' for k in keys) + "</ul>"


def cite(k):
    return f'<a class="cs" href="{e(SRC[k][1])}" target="_blank" rel="noopener" title="{e(SRC[k][0])}">સ્ત્રોત</a>'


PAST = [  # Talala yard, as reported (boxes of 10 kg, average ₹ per box)
    ("2025", 449450, 560, None, "s25"),
    ("2026", 944500, 570, 61, "s26"),
]

CSS = """
.kc{border-radius:18px;padding:16px;margin:12px 0;border:2px solid}.kc h2{margin:0 0 6px;font-size:22px}.kc p{margin:4px 0;font-size:17px}
.kc.pre{background:#fff8e1;border-color:#e9b61b}.kc.on{background:#e6f3ea;border-color:#1b5632}.kc.post{background:#eef1ef;border-color:#c5cec8}
.kbig{display:flex;flex-wrap:wrap;gap:10px;margin:8px 0}.kbig div{background:#fff;border-radius:12px;padding:8px 12px;flex:1 1 130px}
.kbig b{display:block;font-size:24px;line-height:1.2}.kbig small{color:var(--mut);font-size:14px}
.cs{font-size:13px;color:var(--mut);margin-left:4px}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.toc a{background:#1b5632;color:#fff;border-radius:999px;padding:8px 14px;font-weight:700;text-decoration:none;font-size:15px;min-height:40px;display:inline-flex;align-items:center}
.ma{background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 14px;margin:12px 0}.ma h2{margin:4px 0 8px}
.mr{display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-top:1px solid var(--line)}.mr b{min-width:96px}.mr span.lv{white-space:nowrap;border-radius:999px;padding:1px 9px;font-size:13px;font-weight:700}
.l0{background:#d7ecd9}.l1{background:#f8e3a6}.l2{background:#f6c3b0}.mr p{margin:0;font-size:15px;line-height:1.5;flex:1}
.cal{display:grid;gap:8px;margin:10px 0}.cal div{display:flex;gap:10px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 12px}
.cal div.now{border:2px solid #e9b61b;background:#fffbea}.cal .m{flex:none;min-width:88px;font-weight:700;color:#1b5632;font-size:15px}.cal p{margin:0;font-size:16px}
.cal .tag{display:inline-block;background:#e9b61b;color:#2b1d00;border-radius:999px;font-size:12px;font-weight:700;padding:1px 8px;margin-left:6px}
.bars{display:grid;gap:10px;margin:10px 0}.bar{background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 12px}
.bar .t{display:flex;justify-content:space-between;font-weight:700}.bar .g{height:12px;background:#eef1ef;border-radius:99px;margin:6px 0;overflow:hidden}.bar .g i{display:block;height:100%;background:#f07c1b;border-radius:99px}
.bar small{color:var(--mut);font-size:14px}
.pt{width:100%;border-collapse:collapse;font-size:15px}.pt th,.pt td{text-align:left;vertical-align:top;padding:7px 5px;border-top:1px solid var(--line);line-height:1.5}
.gi{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px;margin:12px 0}.gi li{margin:5px 0}
.fq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:8px 0}.fq summary{font-weight:700;cursor:pointer;min-height:28px}
.big{display:flex;justify-content:center;gap:8px;background:var(--band);color:#fff;font-weight:700;padding:14px;border-radius:14px;text-decoration:none;font-size:18px;margin:10px 0}
.big.o{background:#fff;color:var(--band);border:2px solid var(--band)}
.ksrc{font-size:15px}.ksrc li{margin:5px 0}
.st{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px;margin:12px 0}.st.now{border:2px solid #e9b61b;background:#fffbea}
.st h3{margin:0 0 4px;font-size:20px}.st .w{font-size:14px;font-weight:700;color:#1b5632}.st ul{margin:6px 0 0;padding-left:20px}.st li{margin:5px 0;font-size:16px}
.vg{display:grid;gap:10px;margin:10px 0}.vg div{background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 14px}.vg b{font-size:18px}.vg p{margin:3px 0 0;font-size:16px}
.warn{background:#fdeceb;border-radius:14px;padding:10px 14px;margin:12px 0;font-size:16px}
"""


def alert_js(mango, names, rules, crops, risk, box="ma"):
    return f"""let S=null;const H={{}};
{rules}
{crops}
{risk}
(function(){{const M={json.dumps(mango)},N={json.dumps(names, ensure_ascii=False)},box=document.getElementById('{box}'),m=new Date().getMonth()+1;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]),LV=['જોખમ ઓછું','જોખમ મધ્યમ','જોખમ વધુ'];
if(![12,1,2,3,4,5].includes(m)){{box.innerHTML='<p>આંબાવાડિયા એલર્ટ ડિસેમ્બરથી મે (મોરથી ઉતારા સુધી) દરમિયાન દેખાય છે.</p>';return}}
fetch('/data/summary.json?'+Math.floor(Date.now()/6e5),{{cache:'no-store'}}).then(r=>r.json()).then(j=>{{S=j;
 const rows=M.map(s=>{{const k=D.findIndex(d=>d.slug===s);if(k<0)return null;const r=cropRisk('keri',k);return {{s,r}}}}).filter(Boolean).sort((a,b)=>b.r.lv-a.r.lv);
 box.innerHTML=rows.map(x=>`<div class="mr"><b><a href="/crop-advice/${{x.s}}/">${{esc(N[x.s]||x.s)}}</a></b><p><span class="lv l${{x.r.lv}}">${{LV[x.r.lv]}}</span> ${{esc(x.r.lines[0])}}</p></div>`).join('')}}).catch(()=>{{box.innerHTML='<p>આગાહી હમણાં લોડ થઈ શકી નથી.</p>'}})}})();"""


# month-number lists for highlighting "this month" in the reader's own date
NOW_JS = r"""<script>(function(){var m=new Date(Date.now()+19800000).getUTCMonth()+1;document.querySelectorAll('[data-m]').forEach(function(x){
if(x.getAttribute('data-m').split(',').indexOf(String(m))>=0){x.classList.add('now');var h=x.querySelector('.m,h3');if(h&&!h.querySelector('.tag'))h.insertAdjacentHTML('beforeend','<span class="tag">આ મહિને</span>')}})})();</script>"""


def season_card(now, tal):
    """Before, during or after the Talala season. Live numbers only from Muse's file, only if 3 days old or newer."""
    d = (tal or {}).get("data")
    if d:
        age = (now.date() - datetime.strptime(d["date"], "%Y-%m-%d").date()).days
        if 0 <= age <= 3 and not d.get("season_end"):
            avg = f'<div><b>₹{d["avg"]:,}</b><small>સરેરાશ / બોક્સ</small></div>' if d.get("avg") else ""
            box = f'<div><b>{d["boxes"]:,}</b><small>બોક્સ આવ્યાં</small></div>' if d.get("boxes") else ""
            return (f'<div class="kc on"><h2>🟢 તાલાલા યાર્ડ: {e(news.when(d["date"] + "T18:00:00+05:30").split(",")[0])}નો ભાવ</h2>'
                    f'<div class="kbig"><div><b>₹{d["lo"]:,}–{d["hi"]:,}</b><small>{e(d.get("unit") or "10 કિલોનું બોક્સ")}</small></div>{avg}{box}</div>'
                    f'<p>ભાવ ગુણવત્તા, પાકવાની અવસ્થા અને હરાજી પ્રમાણે બદલાય છે. વેચતાં પહેલાં યાર્ડમાં ખાતરી કરો.</p>'
                    f'<p class="meta">સ્ત્રોત: <a href="{e(d["source"]["url"])}" target="_blank" rel="noopener">{e(d["source"]["name"])}</a></p></div>')
    m = now.month
    last = PAST[-1]
    lastline = (f'2026ની સિઝનમાં તાલાલા યાર્ડમાં 19 એપ્રિલથી 18 જૂન સુધી {last[3]} દિવસ હરાજી ચાલી: '
                f'<b>{last[1]:,} બોક્સ</b> (10 કિલો), સરેરાશ <b>₹{last[2]} / બોક્સ</b>. {cite("s26")}')
    if m in (12, 1, 2, 3):
        return (f'<div class="kc pre"><h2>⏳ 2027ની સિઝન હજુ શરૂ થઈ નથી</h2><p>અત્યારે આંબામાં મોરનો સમય છે. તાલાલા યાર્ડ હરાજીની તારીખ દર વર્ષે '
                f'જાહેર કરે છે; શરૂ થતાં જ અહીં રોજનો ભાવ દેખાશે.</p><p>{lastline}</p></div>')
    if m in (4, 5, 6):
        return (f'<div class="kc pre"><h2>🥭 કેસરની સિઝન: તાલાલાનો આજનો ભાવ હજુ મળ્યો નથી</h2><p>યાર્ડનો ભાવ મળતાં અહીં દેખાશે. ત્યાં સુધી નીચે બીજા યાર્ડના કેરીના ભાવ જુઓ.</p>'
                f'<p>{lastline}</p></div>')
    return f'<div class="kc post"><h2>✅ કેસરની સિઝન પૂરી</h2><p>{lastline}</p><p>આગામી સિઝન એપ્રિલ-મે 2027માં. અત્યારે બગીચાની સંભાળનો સમય: <a href="/{CARE}/">મહિનાવાર કેલેન્ડર ›</a></p></div>'


def yard_mango():
    try:
        ms = json.load(open(os.path.join(ROOT, "data", "mandi.json"), encoding="utf-8"))["markets"]
    except Exception:  # noqa: BLE001
        return ""
    rows = []
    for m in ms:
        for c in m["crops"]:
            if c["id"] == "mango" or c["id"].startswith("mango-"):
                var = c.get("variety") or ""
                rows.append(f'<tr><th>{e(m["gu"].split(" (")[0])}</th><td>₹{c["lo"]:,}–{c["hi"]:,} <small>(મોડલ ₹{c["mo"]:,})</small><br>'
                            f'<small>{e(var) if var else "જાત લખી નથી"} · {int(m["date"][8:])}/{int(m["date"][5:7])}</small></td></tr>')
    if not rows:
        return '<p>આજે કોઈ યાર્ડે કેરીનો ભાવ મોકલ્યો નથી.</p>'
    return ('<table class="pt">' + "".join(rows) + '</table><p class="meta">20 કિલોનો ભાવ, Agmarknet (ભારત સરકાર). યાર્ડ જાત લખે નહીં ત્યારે તે કેસર જ હોય એવું નથી. '
            'તાલાલાનો ભાવ 10 કિલોના બોક્સનો હોય છે, એટલે બંને સીધા સરખાવશો નહીં.</p>')


CAL = [("12,1,2", "ડિસે–ફેબ્રુ", "મોર આવે. ભેજ, ઝાકળ અને માવઠું મોર અને ફળ બેસવામાં નુકસાન કરે.", "jauh"),
       ("2,3,4", "ફેબ્રુ–એપ્રિલ", "ફળ બેસે અને ખરે. ફળ બેસ્યા પછીનું પિયત ખરણ ઘટાડે.", "nhbi"),
       ("4,5,6", "એપ્રિલ–જૂન", "ઉતારો અને તાલાલા યાર્ડમાં હરાજી (2026: 19 એપ્રિલથી 18 જૂન).", "s26"),
       ("7,8,9", "જુલાઈ–સપ્ટે", "ઉતારા પછી છટણી અને ખાતર; નવું વાવેતર ચોમાસામાં.", "cish"),
       ("10,11", "ઓક્ટો–નવે", "મોર પહેલાંનો આરામ: વારંવાર પિયત ન આપવું.", "nhbi")]

FAQ = [
    ("તાલાલામાં કેસર કેરીની હરાજી ક્યારે શરૂ થાય?",
     "તારીખ દર વર્ષે તાલાલા યાર્ડ જાહેર કરે છે. 2026માં હરાજી 19 એપ્રિલે શરૂ થઈ અને 18 જૂને પૂરી થઈ (61 દિવસ)."),
    ("તાલાલા યાર્ડમાં કેરીનું એક બોક્સ કેટલા કિલોનું હોય?", "10 કિલોનું. યાર્ડના ભાવ બોક્સ દીઠ હોય છે, જ્યારે બીજાં યાર્ડના Agmarknet ભાવ 20 કિલોના હોય છે."),
    ("ગઈ સિઝનમાં તાલાલામાં કેસરનો સરેરાશ ભાવ કેટલો હતો?",
     "2026ની સિઝનમાં આશરે 9,44,500 બોક્સ સરેરાશ ₹570 પ્રતિ બોક્સે વેચાયાં; 2025માં 4,49,450 બોક્સ સરેરાશ ₹560 પ્રતિ બોક્સે."),
    ("ગીર કેસર કેરીને GI ટેગ ક્યારે મળ્યો?",
     "ગીર કેસર કેરી ભૌગોલિક સંકેત (GI) અરજી નં. 185 તરીકે નોંધાયેલી છે; નોંધણી પ્રમાણપત્ર 24 જૂન 2011નું છે. નોંધાયેલ અરજદાર ગુજરાત એગ્રો ઇન્ડસ્ટ્રીઝ કોર્પોરેશન છે."),
    ("અત્યારે આંબાવાડિયામાં શું ધ્યાન રાખવું?",
     "ડિસેમ્બરથી ફેબ્રુઆરી મોરનો સમય છે: ભેજ, ઝાકળ અને માવઠાથી મોર અને ફળ બેસવામાં નુકસાન થાય છે અને મધિયો વધે છે. તમારા જિલ્લાનું જોખમ આ પાના પરના આંબાવાડિયા એલર્ટમાં જુઓ."),
]

STAGES = [
    ("10,11", "ઓક્ટોબર–નવેમ્બર", "મોર પહેલાંનો આરામ", [
        ("ફૂલની સિઝનના 2–3 મહિના પહેલાં વારંવાર પિયત ન આપો.", "nhbi"),
        ("આ સમયે થ્રિપ્સ (ઓગસ્ટ–ડિસેમ્બર) અને પાનની ગાંઠ કરતી માખી (સપ્ટેમ્બર–ઓક્ટોબર) વધુ જોવા મળે છે; પાન પર નજર રાખો.", "jaup")]),
    ("12,1,2", "ડિસેમ્બર–ફેબ્રુઆરી", "મોર", [
        ("કેસરને દિવસે 25–30° અને રાત્રે 15–18° તાપમાન માફક આવે. વધુ ભેજ, ઝાકળ, મોડો કે કમોસમી વરસાદ મોર, પરાગનયન અને ફળ બેસવામાં નુકસાન કરે.", "jauh"),
        ("મધિયો (હોપર) જાન્યુઆરીથી માર્ચમાં વધુ આવે છે. મોર પર ચીકણું પડ કે કાળી ફૂગ દેખાય તો KVKની સલાહ લો.", "jaup"),
        ("મોર નીકળે ત્યારે જૈવિક (લીમડા આધારિત) ઉપાય ઉપયોગી ગણાય છે; કયો અને કેટલો, તે KVK પાસેથી જાણો.", "icar")]),
    ("2,3,4", "ફેબ્રુઆરી–એપ્રિલ", "ફળ બેસવું અને ખરવું", [
        ("ઝાડ પૂરા ફાલમાં હોય ત્યારે ફળ બેસ્યા પછી સામાન્ય રીતે 2–3 પિયત અપાય છે: ફળ વધુ ટકે, ખરણ ઘટે અને કદ-ગુણવત્તા સુધરે.", "nhbi"),
        ("ફળ ત્રણ તબક્કે ખરે છે: નાનું ફળ (ટાંકણીના માથા જેવું), ફળ બેસ્યા પછી, અને મે મહિને. છેલ્લું ખરણ ઉપજ પર સૌથી વધુ અસર કરે છે.", "nhbd")]),
    ("4,5,6", "એપ્રિલ–જૂન", "ઉતારો", [
        ("ફળમાખીથી બચવા ખરેલાં અને સડેલાં ફળ ભેગાં કરીને જમીનમાં દાટી દો.", "icar"),
        ("ફળમાખી માટે ફેરોમોન આધારિત ટ્રેપ અને જૂનાગઢ કૃષિ યુનિવર્સિટીની ભલામણ કરેલી પદ્ધતિ વિશે KVKને પૂછો.", "jaup"),
        ("તાલાલા યાર્ડનો રોજનો ભાવ કેસર કેરી પાના પર જુઓ.", None)]),
    ("7,8,9", "જુલાઈ–સપ્ટેમ્બર", "ઉતારા પછી અને નવું વાવેતર", [
        ("ઝાડનો ઘેરાવો જાળવવા દર વર્ષે છટણી અને પોષણ ઝાડની અવસ્થા પ્રમાણે અપાય છે; માત્રા માટે KVK કે બાગાયત અધિકારીની સલાહ લો.", "cish"),
        ("નવું વાવેતર ચોમાસામાં (જુલાઈ–ઓગસ્ટ) થાય છે.", "cish"),
        ("ડાળી કોરી ખાતી ઇયળ (શૂટ બોરર) જુલાઈથી સપ્ટેમ્બરમાં વધુ જોવા મળે છે.", "jaup")]),
]

VARS = [
    ("કેસર (ગીર કેસર)", "સૌરાષ્ટ્ર, ગીર વિસ્તાર. ગીર કેસરને 2011થી GI નોંધણી. મુખ્ય બજાર: તાલાલા યાર્ડ.", "gi"),
    ("હાફૂસ (આલ્ફોન્સો)", "મધ્યમ કદ, નારંગી-પીળો રંગ, રેસા વગરનો ગર. ગુજરાતમાં વધુ ભેજ અને વરસાદવાળા દક્ષિણ ગુજરાત માટે વધુ માફક.", "ishs"),
    ("રાજાપુરી", "ઓછા વરસાદ અને સૂકા હવામાનવાળા મધ્ય અને ઉત્તર ગુજરાતમાં વવાય છે.", "ishs"),
    ("સોનપરી", "નવસારી કૃષિ યુનિવર્સિટીના પરિયા કેન્દ્રની સંકર જાત (હાફૂસ × બનેશાન), 2000માં બહાર પડી. વધુ ઉપજ અને દર વર્ષે ફાલ.", "nau"),
    ("નીલફોન્સો", "પરિયા કેન્દ્રની સંકર જાત (નીલમ × હાફૂસ), 1986માં બહાર પડી.", "nau"),
    ("આમ્રપાલી", "ભારતીય કૃષિ સંશોધન સંસ્થા (IARI), નવી દિલ્હીએ 1970ના દાયકામાં વિકસાવેલી સંકર જાત.", "iari"),
    ("જમાદાર, તોતાપુરી, નીલમ, દશેરી, લંગડો", "APEDAની યાદી મુજબ ગુજરાતમાં વ્યાપારી રીતે વવાતી બીજી જાતો.", "apeda"),
]


def build(dists):
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    rules, crops, risk = crop_page._js(src)
    mango = bagayat_page._mango_districts()
    gname = {s: gu for s, _, gu, *_ in dists}
    names = {s: gname[s] for s in mango if s in gname}
    try:
        tal = json.load(open(os.path.join(ROOT, "data", "kesar_talala.json"), encoding="utf-8"))
    except Exception:  # noqa: BLE001
        tal = None
    now = datetime.now(IST)
    ajs = alert_js(mango, names, rules, crops, risk)
    mlinks = " · ".join(f'<a href="/crop-advice/{s}/">{e(gname[s])}</a>' for s in mango if s in gname)
    share = lambda t, u: "https://wa.me/?text=" + __import__("urllib.parse").parse.quote(f"{t}\n{u}")

    # ---- /kesar-keri/
    url = f"{SITE}{SLUG}/"
    T = "Kesar Keri Bhav 2027: તાલાલા કેસર કેરી ભાવ અને સિઝન"
    D = ("કેસર કેરીના ભાવ (Kesar mango price): તાલાલા ગીર યાર્ડની હરાજી, બોક્સનો ભાવ, ગઈ સિઝનના આંકડા, "
         "આંબાવાળા જિલ્લાઓ માટે હવામાન એલર્ટ અને ગીર કેસર GI માહિતી.")
    mx = max(p[1] for p in PAST)
    bars = "".join(f'<div class="bar"><div class="t"><span>{y}</span><span>{b:,} બોક્સ</span></div><div class="g"><i style="width:{b * 100 // mx}%"></i></div>'
                   f'<small>સરેરાશ ₹{a} / બોક્સ{f" · {d} દિવસ" if d else ""} {cite(k)}</small></div>' for y, b, a, d, k in PAST)
    cal = "".join(f'<div data-m="{m}"><span class="m">{e(n)}</span><p>{e(t)} {cite(k)}</p></div>' for m, n, t, k in CAL)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    body = f"""<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › <a href="/bagayat/">બાગાયતી ખેતી</a> › કેસર કેરી</p>
<h1>🥭 કેસર કેરી ભાવ 2027: તાલાલા યાર્ડ, સિઝન અને આંબાવાડિયા એલર્ટ</h1>
<div class="btns top"><a class="btn wa" href="{share("કેસર કેરી: તાલાલા યાર્ડ ભાવ, સિઝન અને આંબાવાડિયા એલર્ટ", url)}" target="_blank" rel="noopener">{news.WA} WhatsApp</a></div>
{season_card(now, tal)}
<div class="toc"><a href="#alert">આંબાવાડિયા એલર્ટ</a><a href="#bhav">યાર્ડના ભાવ</a><a href="#cal">સિઝન કેલેન્ડર</a><a href="#past">ગઈ સિઝન</a><a href="/{CARE}/">આંબાની સંભાળ</a></div>
<div class="ma" id="alert"><h2>🌦️ આંબાવાડિયા એલર્ટ: આગામી 3 દિવસ</h2><div id="ma"><p>આગાહી લોડ થાય છે…</p></div>
<p class="meta">આંબાવાળા જિલ્લા: {mlinks}. મોર, નાની કેરી અને ઉતારા પર માવઠું, ભેજ, ઠંડી અને પવનનું જોખમ. દવા કે માત્રા માટે KVK કે બાગાયત અધિકારીની સલાહ લો.</p></div>
<h2 id="bhav">📈 આજે યાર્ડમાં કેરીના ભાવ</h2>{yard_mango()}
<h2 id="cal">📅 કેસરનું સિઝન કેલેન્ડર</h2><div class="cal">{cal}</div>
<a class="big o" href="/{CARE}/">🌳 મહિનાવાર આંબાની સંભાળ અને ગુજરાતની આંબાની જાતો ›</a>
<h2 id="past">📊 તાલાલા યાર્ડ: ગઈ સિઝનો</h2><div class="bars">{bars}</div>
<p class="meta">યાર્ડે જાહેર કરેલા આંકડા, અખબારી અહેવાલ મુજબ. 2026ની હરાજીના પહેલા દિવસે 10,400 બોક્સ આવ્યાં; સારી કેરીનું બોક્સ ₹1,250 સુધી અને નબળી ગુણવત્તાનું આશરે ₹450 વેચાયું. {cite("d26")}</p>
<div class="gi"><h2 style="margin:0 0 6px">🏷️ ગીર કેસર: GI ટેગ</h2><ul>
<li>ગીર કેસર કેરી ભૌગોલિક સંકેત (GI) અરજી નં. 185 તરીકે નોંધાયેલી છે. {cite("gi")}</li>
<li>નોંધણી પ્રમાણપત્ર: 24 જૂન 2011. નોંધાયેલ અરજદાર: ગુજરાત એગ્રો ઇન્ડસ્ટ્રીઝ કોર્પોરેશન લિ. {cite("gi")}</li>
<li>“ગીર કેસર” નામ નોંધાયેલા ગીર વિસ્તારની કેરી માટે જ વાપરી શકાય.</li></ul></div>
<h2>❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="fq">{faq}</div>
<h2>🔗 આ પણ જુઓ</h2><p><a href="/bagayat/">બાગાયતી ખેતી</a> · <a href="/khedut-samachar/">ખેડૂત સમાચાર</a> · <a href="/bajar-bhav/">બધા બજારભાવ</a> · <a href="/khedut-subsidy/">બાગાયત સહાય (iKhedut)</a> · <a href="/crop-advice/gir-somnath/">ગીર સોમનાથ પાક સલાહ</a></p>
<h2>સ્ત્રોત</h2>{src_list(["s26", "d26", "s25", "gi", "jauh", "nhbi", "cish"])}
<p class="meta">ગુજરાત હવામાન સરકારી વેબસાઇટ નથી. ભાવ યાર્ડના અહેવાલ મુજબ; વેચતાં પહેલાં યાર્ડમાં ખાતરી કરો. ભૂલ દેખાય તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p>
<script>{ajs}</script>{NOW_JS}"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": T, "url": url, "inLanguage": "gu", "dateModified": now.isoformat(timespec="seconds"), "publisher": news.ORG},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "બાગાયતી ખેતી", "item": SITE + "bagayat/"},
            {"@type": "ListItem", "position": 3, "name": "કેસર કેરી", "item": url}]}]}
    os.makedirs(os.path.join(ROOT, SLUG), exist_ok=True)
    open(os.path.join(ROOT, SLUG, "index.html"), "w", encoding="utf-8").write(news.page(
        T, D, url, news.og(T, D) + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style>', body))

    # ---- /kesar-keri/ambani-sambhal/
    curl = f"{SITE}{CARE}/"
    T2 = "આંબાની સંભાળ: મહિનાવાર કેલેન્ડર અને જાતો (Mango Care)"
    D2 = ("આંબાવાડિયાની મહિનાવાર સંભાળ: મોર, ફળ ખરવું, મધિયો, ફળમાખી, પિયત અને વાવેતર. "
          "ગુજરાતની જાતો: કેસર, હાફૂસ, રાજાપુરી, સોનપરી.")
    st = "".join(f'<div class="st" data-m="{m}"><span class="w">{e(w)}</span><h3>{e(t)}</h3><ul>'
                 + "".join(f'<li>{e(x)}{" " + cite(k) if k else ""}</li>' for x, k in items) + "</ul></div>" for m, w, t, items in STAGES)
    st = st.replace("કેસર કેરી પાના પર જુઓ.", f'<a href="/{SLUG}/">કેસર કેરી પાના</a> પર જુઓ.')
    vg = "".join(f'<div><b>{e(n)}</b><p>{e(t)} {cite(k)}</p></div>' for n, t, k in VARS)
    fq2 = [("આંબામાં ફૂલ પહેલાં પિયત ક્યારે બંધ કરવું?", "રાષ્ટ્રીય બાગાયત બોર્ડ મુજબ ફૂલની સિઝનના 2–3 મહિના પહેલાં વારંવાર પિયત ન આપવું. ફળ બેસ્યા પછી સામાન્ય રીતે 2–3 પિયત અપાય છે."),
           ("કેસરના મોરને શાનાથી નુકસાન થાય?", "જૂનાગઢ કૃષિ યુનિવર્સિટી મુજબ મોર વખતે વધુ ભેજ, ઝાકળ, મોડો કે કમોસમી વરસાદ મોર, પરાગનયન અને ફળ બેસવામાં નુકસાન કરે છે."),
           ("દક્ષિણ ગુજરાત માટે કઈ આંબાની જાત માફક?", "ગુજરાતમાં હાફૂસ (આલ્ફોન્સો) વધુ ભેજ અને વરસાદવાળા દક્ષિણ ગુજરાતમાં વધુ માફક છે, જ્યારે રાજાપુરી મધ્ય અને ઉત્તર ગુજરાતના સૂકા હવામાનમાં વવાય છે. નવસારી કૃષિ યુનિવર્સિટીની સોનપરી જાત પણ દક્ષિણ ગુજરાતમાં વવાય છે.")]
    faq2 = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in fq2)
    body2 = f"""<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › <a href="/{SLUG}/">કેસર કેરી</a> › આંબાની સંભાળ</p>
<h1>🌳 આંબાની સંભાળ: મહિનાવાર કેલેન્ડર (કેસર અને બીજી જાતો)</h1>
<p class="meta">જૂનાગઢ અને નવસારી કૃષિ યુનિવર્સિટી, રાષ્ટ્રીય બાગાયત બોર્ડ અને ICARની ભલામણોના આધારે. દરેક વાક્ય પાસે તેનો સ્ત્રોત છે.</p>
<div class="btns top"><a class="btn wa" href="{share("આંબાની સંભાળ: મહિનાવાર કેલેન્ડર", curl)}" target="_blank" rel="noopener">{news.WA} WhatsApp</a></div>
<div class="warn">⚠️ અહીં કોઈ દવા, ખાતર કે હોર્મોનની માત્રા લખી નથી. જીવાત કે રોગ દેખાય તો દવા અને માત્રા માટે તમારા <b>KVK કે બાગાયત અધિકારી</b>ની સલાહ લો. કિસાન કોલ સેન્ટર: <a href="tel:18001801551">1800-180-1551</a></div>
<div class="toc"><a href="#alert">આ અઠવાડિયાનું જોખમ</a><a href="#cal">મહિનાવાર સંભાળ</a><a href="#jat">ગુજરાતની જાતો</a><a href="/{SLUG}/">કેસર ભાવ</a></div>
<div class="ma" id="alert"><h2>🌦️ આંબાવાડિયા એલર્ટ: આગામી 3 દિવસ</h2><div id="ma"><p>આગાહી લોડ થાય છે…</p></div></div>
<h2 id="cal">📅 મહિનાવાર સંભાળ</h2>{st}
<h2 id="jat">🥭 ગુજરાતની આંબાની જાતો</h2><div class="vg">{vg}</div>
<h2>❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="fq">{faq2}</div>
<a class="big" href="/{SLUG}/">🥭 કેસર કેરી: તાલાલા યાર્ડ ભાવ અને સિઝન ›</a>
<h2>સ્ત્રોત</h2>{src_list(["jauh", "jaup", "nhbi", "nhbd", "nhbv", "icar", "cish", "ishs", "nau", "iari", "apeda", "gi"])}
<p class="meta">ગુજરાત હવામાન સરકારી વેબસાઇટ નથી. ભૂલ દેખાય તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p>
<script>{ajs}</script>{NOW_JS}"""
    ld2 = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": T2[:110], "description": D2, "inLanguage": "gu", "mainEntityOfPage": curl,
         "dateModified": now.date().isoformat(), "author": {"@type": "Organization", "name": "ગુજરાત હવામાન", "url": SITE + "about/"},
         "publisher": news.ORG, "image": [SITE + "icons/share-1200x630.png"], "citation": [SRC[k][1] for k in ("jauh", "jaup", "nhbi", "nau")]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in fq2]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "કેસર કેરી", "item": url},
            {"@type": "ListItem", "position": 3, "name": "આંબાની સંભાળ", "item": curl}]}]}
    os.makedirs(os.path.join(ROOT, CARE), exist_ok=True)
    open(os.path.join(ROOT, CARE, "index.html"), "w", encoding="utf-8").write(news.page(
        T2, D2, curl, news.og(T2, D2) + f'<script type="application/ld+json">{json.dumps(ld2, ensure_ascii=False)}</script><style>{CSS}</style>', body2))
    return [SLUG, CARE]
