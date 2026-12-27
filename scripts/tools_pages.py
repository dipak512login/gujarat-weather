"""Two farmer utility pages, linked from the menu and footer:
  /helpline/  tap-to-call numbers, each checked against an official or government source (date below)
  /sadhan/    simple calculators that need no outside data: મણ-કિલો-ક્વિન્ટલ, land units, milk payment by fat
Nothing is collected or sent anywhere; the calculators run on the phone.
"""
import html
import json
import os

import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
CHECKED = "27 ડિસેમ્બર 2026"
e = html.escape

# (group, name, number to dial, shown number, note, source)
LINES = [
    ("ખેતી", "કિસાન કોલ સેન્ટર", "18001801551", "1800-180-1551", "ખેતી, પાક, રોગ-જીવાત, યોજનાના પ્રશ્નો; ગુજરાતીમાં, સવારે 6 થી રાત્રે 10, બધા દિવસ, મફત.", "mkisan.gov.in, કૃષિ મંત્રાલય"),
    ("પશુપાલન", "પશુ એમ્બ્યુલન્સ (કરુણા)", "1962", "1962", "બીમાર કે ઘાયલ પશુ-પક્ષી માટે સરકારી પશુ એમ્બ્યુલન્સ, મફત.", "પશુપાલન વિભાગ, ગુજરાત સરકાર"),
    ("આપત્તિ", "જિલ્લા કંટ્રોલ રૂમ", "1077", "1077", "પૂર, વાવાઝોડું, વીજળી પડવી જેવી આપત્તિમાં. મોબાઇલથી કરો તો આગળ જિલ્લાનો STD કોડ લગાવો.", "ગુજરાત રાજ્ય આપત્તિ વ્યવસ્થાપન (GSDMA), જિલ્લા વેબસાઇટ"),
    ("આપત્તિ", "રાજ્ય કંટ્રોલ રૂમ", "1070", "1070", "રાજ્ય ઇમરજન્સી ઓપરેશન સેન્ટર, ગાંધીનગર, 24 કલાક.", "ગુજરાત સરકાર, રાહત કમિશનર"),
    ("આરોગ્ય", "ઇમરજન્સી એમ્બ્યુલન્સ", "108", "108", "માણસ માટે ઇમરજન્સી એમ્બ્યુલન્સ, 24 કલાક, મફત.", "ગુજરાત સરકાર"),
    ("વીજળી", "PGVCL (સૌરાષ્ટ્ર-કચ્છ)", "19122", "19122 / 1800 233 155333", "વીજળી બંધ, ફોલ્ટ, ખેતીવાડી ફીડરની ફરિયાદ.", "pgvcl.com"),
    ("વીજળી", "UGVCL (ઉત્તર ગુજરાત)", "19121", "19121 / 1800 233 155335", "વીજળી બંધ, ફોલ્ટ, ખેતીવાડી ફીડરની ફરિયાદ.", "GUVNL જાહેરાત"),
    ("વીજળી", "MGVCL (મધ્ય ગુજરાત)", "19124", "19124 / 1800 233 2670", "વીજળી બંધ, ફોલ્ટ, ખેતીવાડી ફીડરની ફરિયાદ.", "GUVNL જાહેરાત"),
    ("વીજળી", "DGVCL (દક્ષિણ ગુજરાત)", "19123", "19123 / 1800 233 3003", "વીજળી બંધ, ફોલ્ટ, ખેતીવાડી ફીડરની ફરિયાદ.", "GUVNL જાહેરાત"),
]
CSS = """.hl{border:1px solid var(--line,#dfe6e1);border-radius:16px;padding:10px 14px;margin:10px 0;background:#fff}
.hl h3{margin:0 0 2px;font-size:18px}.hl p{margin:4px 0;font-size:16px;line-height:1.5}.hl small{color:#5b6a60;font-size:13px}
.call{display:inline-block;margin:6px 0 2px;background:#1b5632;color:#fff!important;font-size:22px;font-weight:800;border-radius:12px;padding:8px 16px;text-decoration:none}
.gh{font-size:20px;margin:20px 0 4px}.bx{background:#fff8e1;border:2px solid #e9b61b;border-radius:14px;padding:10px 14px;margin:10px 0}.bx p{margin:4px 0;font-size:16px}
.cal{border:1px solid var(--line,#dfe6e1);border-radius:16px;padding:12px 14px;margin:14px 0;background:#fff}.cal h2{font-size:20px;margin:0 0 8px}
.cal label{display:block;font-size:15px;font-weight:700;margin:8px 0 3px}.cal input,.cal select{font:inherit;font-size:18px;padding:9px 11px;border:2px solid #cfd8d2;border-radius:10px;width:100%;box-sizing:border-box;background:#fff}
.out{background:#eef7f0;border-radius:12px;padding:10px 12px;margin:10px 0 2px;font-size:18px;line-height:1.7}.out b{font-size:21px}.cal .nt{font-size:14px;color:#5b6a60}.fqd{background:#fff;border:1px solid var(--line,#dfe6e1);border-radius:12px;padding:10px 12px;margin:8px 0}.fqd summary{font-weight:700;cursor:pointer}"""


def _write(slug, title, desc, body, crumb, faq=()):
    url = SITE + slug + "/"
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE}, {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]}
    if faq:
        crumbs = {k: v for k, v in ld.items() if k != "@context"}
        ld = {"@context": "https://schema.org", "@graph": [crumbs, {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
        body += '<h2>❓ વારંવાર પૂછાતા પ્રશ્નો</h2>' + "".join(f'<details class="fqd"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, "index.html"), "w", encoding="utf-8").write(news.page(
        title, desc, url, news.og(title, desc) + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style>', body))


def build():
    groups = []
    for g in dict.fromkeys(x[0] for x in LINES):
        cards = "".join(f'<div class="hl"><h3>{e(n)}</h3><a class="call" href="tel:{t}">📞 {e(shown)}</a><p>{e(note)}</p><small>સ્ત્રોત: {e(src)}</small></div>'
                        for gg, n, t, shown, note, src in LINES if gg == g)
        groups.append(f'<h2 class="gh">{e(g)}</h2>{cards}')
    _write("helpline", "ખેડૂત હેલ્પલાઇન નંબર: કિસાન કોલ સેન્ટર, PGVCL ફરિયાદ, 1962",
           "ગુજરાતના ખેડૂતો માટે ચકાસેલા હેલ્પલાઇન નંબર: કિસાન કોલ સેન્ટર 1800-180-1551, પશુ એમ્બ્યુલન્સ 1962, આપત્તિ 1077/1070, વીજળી ફરિયાદ. દબાવીને સીધો ફોન.",
           f"""<h1>📞 ખેડૂત હેલ્પલાઇન નંબર: કિસાન કોલ સેન્ટર, વીજળી ફરિયાદ, પશુ એમ્બ્યુલન્સ</h1><div class="bx"><p>નંબર પર દબાવો એટલે સીધો ફોન લાગશે. દરેક નંબર સરકારી સ્ત્રોત પરથી ચકાસેલો છે (છેલ્લે ચકાસ્યું: {CHECKED}).</p>
<p>⚠️ કોઈ પણ ફોન પર બેંક ખાતું, OTP કે આધાર નંબર ન આપો; સરકારી હેલ્પલાઇન OTP માગતી નથી.</p></div>{''.join(groups)}
<p class="nt">કોઈ નંબર બંધ કે ખોટો લાગે તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p>""", "હેલ્પલાઇન", faq=[
        ("કિસાન કોલ સેન્ટર નંબર શું છે?", "1800-180-1551. આખા દેશમાં એક જ મફત નંબર; સવારે 6 થી રાત્રે 10, બધા દિવસ, ગુજરાતીમાં ખેતીના પ્રશ્નોના જવાબ."),
        ("PGVCL ફરિયાદ નંબર શું છે?", "19122 અથવા 1800 233 155333 (મફત). ઉત્તર ગુજરાત માટે UGVCL 19121, મધ્ય ગુજરાત માટે MGVCL 19124, દક્ષિણ ગુજરાત માટે DGVCL 19123."),
        ("બીમાર પશુ માટે કયો નંબર?", "1962: સરકારી પશુ એમ્બ્યુલન્સ (કરુણા), મફત."),
        ("પૂર કે વાવાઝોડા વખતે કોને ફોન કરવો?", "જિલ્લા કંટ્રોલ રૂમ 1077 (મોબાઇલથી જિલ્લાનો STD કોડ સાથે) અથવા રાજ્ય કંટ્રોલ રૂમ 1070.")])

    js = r"""
(function(){const $=id=>document.getElementById(id),f=(v,d=2)=>isFinite(v)?(+v.toFixed(d)).toLocaleString('en-IN'):'—';
function w(){const k=parseFloat($('wv').value)||0,u=$('wu').value,kg=u==='mann'?k*20:u==='q'?k*100:u==='t'?k*1000:k;
 $('wo').innerHTML=`<b>${f(kg/20)} મણ</b> = ${f(kg)} કિલો = ${f(kg/100)} ક્વિન્ટલ`;const r=parseFloat($('wr').value);
 $('wp').innerHTML=r>0?`₹${f(r,0)} પ્રતિ મણ = <b>₹${f(r*5,0)} પ્રતિ ક્વિન્ટલ</b> · ${f(kg/20)} મણનું કુલ <b>₹${f(r*kg/20,0)}</b>`:''}
function l(){const v=parseFloat($('lv').value)||0,u=$('lu').value,gv=parseFloat($('lg').value)||16,G=101.17,m2=u==='g'?v*G:u==='a'?v*4046.86:u==='h'?v*10000:u==='v'?v*gv*G:v;
 $('lo').innerHTML=`<b>${f(m2/G)} ગુંઠા</b> = ${f(m2/4046.86,3)} એકર = ${f(m2/10000,3)} હેક્ટર = ${f(m2/(gv*G),2)} વીઘા<br>${f(m2,0)} ચો. મીટર`}
function m(){const L=parseFloat($('ml').value)||0,fat=parseFloat($('mf').value)||0,r=parseFloat($('mr').value)||0,kg=L*1.03,fk=kg*fat/100;
 $('mo').innerHTML=`${f(L)} લિટર ≈ ${f(kg)} કિલો દૂધ · ફેટ <b>${f(fk,3)} કિલો</b>`+(r>0?`<br>કુલ ચુકવણી ≈ <b>₹${f(fk*r,0)}</b> (દૂધ દીઠ ≈ ₹${f(L?fk*r/L:0)} / લિટર)`:'')}
['wv','wu','wr'].forEach(i=>$(i).addEventListener('input',w));['lv','lu','lg'].forEach(i=>$(i).addEventListener('input',l));['ml','mf','mr'].forEach(i=>$(i).addEventListener('input',m));w();l();m()})();"""
    _write("sadhan", "ખેડૂત કેલ્ક્યુલેટર: મણ-ક્વિન્ટલ, વીઘા-એકર-ગુંઠા, દૂધ ફેટ",
           "મફત ખેડૂત કેલ્ક્યુલેટર: મણ, કિલો, ક્વિન્ટલ અને ભાવ; ગુંઠા, વીઘા, એકર, હેક્ટર; દૂધના ફેટ પરથી ચુકવણી. ફોનમાં જ ગણતરી, કોઈ માહિતી મોકલાતી નથી.",
           f"""<h1>🧮 ખેડૂત કેલ્ક્યુલેટર: મણ-ક્વિન્ટલ, જમીન માપ, દૂધ ફેટ</h1><p>ગણતરી તમારા ફોનમાં જ થાય છે; કોઈ માહિતી ક્યાંય મોકલાતી નથી.</p>
<div class="cal"><h2>⚖️ મણ, કિલો, ક્વિન્ટલ અને ભાવ</h2>
<label for="wv">વજન</label><input id="wv" type="number" inputmode="decimal" value="10" min="0">
<label for="wu">એકમ</label><select id="wu"><option value="mann">મણ (20 કિલો)</option><option value="kg">કિલો</option><option value="q">ક્વિન્ટલ (100 કિલો)</option><option value="t">ટન</option></select>
<label for="wr">ભાવ ₹ પ્રતિ મણ (વૈકલ્પિક)</label><input id="wr" type="number" inputmode="decimal" placeholder="જેમ કે 1900">
<div class="out" id="wo"></div><div class="out" id="wp"></div><p class="nt">યાર્ડના ભાવ ક્વિન્ટલમાં હોય તો 5 વડે ભાગો એટલે મણનો ભાવ. <a href="/bajar-bhav/">આજના બજાર ભાવ →</a></p></div>
<div class="cal"><h2>📐 જમીન: ગુંઠા, વીઘા, એકર, હેક્ટર</h2>
<label for="lv">જમીન</label><input id="lv" type="number" inputmode="decimal" value="1" min="0">
<label for="lu">એકમ</label><select id="lu"><option value="v">વીઘા</option><option value="g">ગુંઠા</option><option value="a">એકર</option><option value="h">હેક્ટર</option><option value="m">ચો. મીટર</option></select>
<label for="lg">તમારા વિસ્તારમાં 1 વીઘા = કેટલા ગુંઠા?</label><input id="lg" type="number" inputmode="decimal" value="16" min="1">
<div class="out" id="lo"></div><p class="nt">વીઘાનું માપ ગામ-વિસ્તાર પ્રમાણે જુદું હોય છે, એટલે ઉપર તમારા વિસ્તારનું માપ લખો. 1 એકર = 40 ગુંઠા, 1 હેક્ટર = 2.471 એકર, 1 ગુંઠા = 101.17 ચો. મીટર. સરકારી રેકર્ડ (7/12) હેક્ટર-આરમાં હોય છે.</p></div>
<div class="cal"><h2>🥛 દૂધના ફેટ પરથી ચુકવણી</h2>
<label for="ml">દૂધ (લિટર)</label><input id="ml" type="number" inputmode="decimal" value="10" min="0">
<label for="mf">ફેટ (%)</label><input id="mf" type="number" inputmode="decimal" value="6.5" step="0.1" min="0">
<label for="mr">તમારી મંડળીનો ભાવ ₹ પ્રતિ કિલો ફેટ</label><input id="mr" type="number" inputmode="decimal" placeholder="મંડળીના ભાવપત્રક મુજબ">
<div class="out" id="mo"></div><p class="nt">અંદાજ: 1 લિટર દૂધ ≈ 1.03 કિલો. દરેક ડેરી સંઘ પોતાની રીતે (ફેટ, SNF) ભાવ ગણે છે, એટલે સાચી ચુકવણી માટે મંડળીનું ભાવપત્રક જુઓ.</p></div>
<script>{js}</script>""", "ખેડૂત સાધનો", faq=[
        ("1 મણ એટલે કેટલા કિલો?", "ગુજરાતના યાર્ડમાં 1 મણ = 20 કિલો. 1 ક્વિન્ટલ = 100 કિલો = 5 મણ."),
        ("1 વીઘા એટલે કેટલા ગુંઠા?", "વિસ્તાર પ્રમાણે જુદું: ઘણી જગ્યાએ 16 ગુંઠા, ક્યાંક વધુ-ઓછું. 1 એકર = 40 ગુંઠા, 1 હેક્ટર = 2.471 એકર."),
        ("ક્વિન્ટલનો ભાવ મણમાં કેવી રીતે ફેરવવો?", "ક્વિન્ટલના ભાવને 5 વડે ભાગો. ઉદાહરણ: ₹9,500 પ્રતિ ક્વિન્ટલ = ₹1,900 પ્રતિ મણ.")])
    return ["helpline", "sadhan"]
