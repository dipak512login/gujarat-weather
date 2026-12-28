"""/borewell/  Borewell guide for Gujarat farmers: groundwater status (CGWB 2024), checks before drilling, cost
calculator (farmer enters his own rates; no rates of ours), borewell recharge (CGWB guidance), child-safety rules
(Supreme Court 2010 orders), NOC rule for agriculture (CGWA 2020), FAQ. No unverified numbers.
"""
import html
import json
import os

import drawings
import groundwater
import news
from talukas_list import TALUKAS

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
SLUG = "borewell"
URL = SITE + SLUG + "/"
e = html.escape
T = "બોરવેલ માર્ગદર્શિકા ગુજરાત: બોર રિચાર્જ, ખર્ચ ગણતરી અને સલામતી"
DSC = ("બોર કરાવતાં પહેલાં શું તપાસવું, તમારા તાલુકામાં ભૂગર્ભજળ કેટલું, બોરવેલ રિચાર્જ કેવી રીતે કરવું, "
       "ફૂટના ભાવ પરથી કુલ ખર્ચ ગણતરી અને ખુલ્લા બોર માટે સલામતીના નિયમ. સ્ત્રોત: CGWB.")
CHECKED = "27 ડિસેમ્બર 2026"
INGRES = "https://ingres.iith.ac.in/"
CGWB_GUIDE = "https://cgwb.gov.in/cgwbpnm/public/uploads/documents/1679997242339591060file.pdf"
FAQ = [
    ("ખેતી માટે બોર કરાવવા સરકારની મંજૂરી (NOC) જોઈએ?", "કેન્દ્રીય ભૂગર્ભજળ સત્તામંડળ (CGWA)ના 2020ના નિયમ મુજબ ખેતીના ઉપયોગ માટે ભૂગર્ભજળ ખેંચવા NOCની જરૂર નથી. રાજ્યના નિયમ વધુ કડક હોય તો તે લાગુ પડે; ખેતીવીજ જોડાણ માટે વીજ કંપનીમાં અલગ અરજી થાય છે."),
    ("બંધ થયેલો કે ઓછું પાણી આપતો બોર રિચાર્જ કરી શકાય?", "હા. CGWB મુજબ ચાલુ અને બંધ થયેલા બંને પ્રકારના બોર, કૂવા અને ટ્યૂબવેલ રિચાર્જ માટે વાપરી શકાય. પાણી ફિલ્ટર કરીને જ બોરમાં જવા દો."),
    ("મારા તાલુકામાં ભૂગર્ભજળની સ્થિતિ કેવી રીતે જોવી?", "ભારત સરકારના INGRES પોર્ટલ (ingres.iith.ac.in) પર રાજ્ય ગુજરાત, પછી જિલ્લો અને તાલુકો પસંદ કરો: તાલુકો સલામત, અર્ધ-જોખમી, જોખમી કે અતિ-શોષિત છે તે દેખાશે."),
    ("ખુલ્લો બોર હોય તો શું કરવું?", "તરત જ સ્ટીલની પ્લેટ વેલ્ડ કરીને કે બોલ્ટવાળા ઢાંકણથી બંધ કરો. નકામો બોર હોય તો માટી, કાંકરા અને પથ્થરથી નીચેથી ઉપર સુધી પૂરો ભરી દો. ખુલ્લા બોરમાં બાળક પડવાના અકસ્માત દર વર્ષે થાય છે."),
]


def taluka_lists(dists):
    out = []
    for d, _, dgu, *_ in dists:
        cells = []
        for slug, en, gu, _ in TALUKAS.get(d, []):
            st = groundwater.status(d, slug)
            if not st:
                continue
            if "new" in st:
                c, lab = "new", "નવો (2025)"
            else:
                c, lab = st["c"], groundwater.LBL[st["c"]]
            col = groundwater.COL.get(c, "#eef1ef")
            cells.append(f'<a href="/{d}/{slug}/" style="background:{col}"><b>{e(gu)}</b><small>{e(lab)}</small></a>')
        bad = sum(1 for x in cells if "સલામત" not in x and "નવો" not in x)
        out.append(f'<details class="gwd"><summary>{e(dgu)} <span>{bad} તાલુકા સલામત નથી</span></summary><div class="gwl">{"".join(cells)}</div></details>')
    return "".join(out)


def build(dists):
    calc = """<div class="cal"><h2>🧮 બોરનો કુલ ખર્ચ ગણો</h2><p class="nt">તમારા ડ્રિલરે આપેલા ભાવ લખો; અમે કોઈ ભાવ ધારતા નથી. ગણતરી ફોનમાં જ થાય છે.</p>
<label for="bd">બોરની ઊંડાઈ (ફૂટ)</label><input id="bd" type="number" inputmode="decimal" placeholder="જેમ કે 400">
<label for="br">ડ્રિલિંગ ભાવ ₹ પ્રતિ ફૂટ</label><input id="br" type="number" inputmode="decimal" placeholder="ડ્રિલરનો ભાવ">
<label for="cf">કેસિંગ પાઇપ (ફૂટ)</label><input id="cf" type="number" inputmode="decimal" placeholder="જેમ કે 60">
<label for="cr">કેસિંગ ભાવ ₹ પ્રતિ ફૂટ</label><input id="cr" type="number" inputmode="decimal" placeholder="પાઇપનો ભાવ">
<label for="ox">બીજો ખર્ચ ₹ (પંપ, કેબલ, પાઇપ, વાયરિંગ, મજૂરી)</label><input id="ox" type="number" inputmode="decimal" placeholder="0">
<div class="out" id="bo">ઉપરની વિગત ભરો.</div></div>"""
    js = """(function(){const $=i=>document.getElementById(i),v=i=>parseFloat($(i).value)||0,f=x=>Math.round(x).toLocaleString('en-IN');
function c(){const d=v('bd')*v('br'),k=v('cf')*v('cr'),o=v('ox'),t=d+k+o;
$('bo').innerHTML=t?`ડ્રિલિંગ ₹${f(d)} + કેસિંગ ₹${f(k)} + બીજો ₹${f(o)}<br><b>કુલ ≈ ₹${f(t)}</b>${v('bd')?`<br>ફૂટ દીઠ સરેરાશ ≈ ₹${f(t/v('bd'))}`:''}`:'ઉપરની વિગત ભરો.'}
['bd','br','cf','cr','ox'].forEach(i=>$(i).addEventListener('input',c))})();"""
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
                                                         {"@type": "ListItem", "position": 2, "name": "બોરવેલ માર્ગદર્શિકા", "item": URL}]}]}
    css = """.bx{background:#fff8e1;border:1px solid #e9b61b;border-radius:14px;padding:8px 14px;margin:12px 0}.bx p{margin:4px 0;font-size:15.5px}
.toc{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px 0}.toc a{display:flex;flex-direction:column;align-items:center;gap:2px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 4px;font-weight:700;text-decoration:none;color:#16231b;font-size:14px;text-align:center;box-shadow:0 2px 6px rgba(0,0,0,.05)}.toc a i{font-style:normal;font-size:26px}
.hb{background:linear-gradient(135deg,#0f4c6e,#1f7aa8);color:#fff;border-radius:20px;padding:14px 16px;margin:10px 0}.hb h2{color:#fff;margin:0 0 4px;font-size:19px}.hb p{margin:4px 0;font-size:15px;opacity:.92}
.sb{display:flex;height:34px;border-radius:10px;overflow:hidden;margin:10px 0 6px}.sb span{display:flex;align-items:center;justify-content:center;font-weight:800;font-size:14px;color:#16231b;min-width:0}
.sl{display:flex;flex-wrap:wrap;gap:6px 12px;font-size:13.5px}.sl i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:4px;vertical-align:-1px}
.s0{background:#7cc290}.s1{background:#f2c230}.s2{background:#f08a24}.s3{background:#d4553a;color:#fff!important}.s4{background:#c9d2cd}
.card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 14px;margin:14px 0}.card p b,.card .pts b{display:inline;font-size:inherit;margin:0}.card ol.stp b{font-size:16px;margin:0 0 2px}
.gwg{display:grid;grid-template-columns:1fr 1fr;gap:6px;align-items:start}.gwg .gwd{margin:0}.gwg .gwd[open]{grid-column:1/-1}.gwd>summary{flex-direction:column;gap:0!important}.gwd>summary span{margin-left:0!important}.card h2{margin:4px 0 8px;font-size:20px}.card p{font-size:16px;line-height:1.6}
.pts{list-style:none;padding:0;margin:8px 0;display:grid;gap:8px}.pts li{display:flex;gap:10px;align-items:flex-start;background:#f4f8f6;border-radius:12px;padding:8px 10px;font-size:15.5px;line-height:1.5}.pts li i{font-style:normal;font-size:22px;flex:none}
ol.stp{list-style:none;padding:0;margin:8px 0;display:grid;gap:8px;counter-reset:s}@media(min-width:760px){ol.stp{grid-template-columns:1fr 1fr}}
ol.stp li{counter-increment:s;position:relative;background:var(--sb,#f4f8f6);border-radius:14px;padding:10px 12px 10px 52px;font-size:15.5px;line-height:1.5;border:1px solid #00000010}
ol.stp li:before{content:counter(s);position:absolute;left:10px;top:10px;width:32px;height:32px;border-radius:50%;background:var(--sc,#1b5632);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
ol.stp b{display:block;font-size:16px;margin-bottom:2px}
.warn{background:#fdecea;border:2px solid #d9572b;border-radius:18px;padding:12px 14px;margin:14px 0}.warn h2{margin:4px 0 8px;font-size:20px}.warn li{margin:6px 0;font-size:15.5px;line-height:1.5}
.cal{border:2px solid #1f7aa8;border-radius:18px;padding:12px 14px;margin:14px 0;background:linear-gradient(135deg,#f2f9fd,#e3f1f9)}.cal h2{font-size:20px;margin:0 0 8px}
.cal .g2{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}.cal label{display:block;font-size:14.5px;font-weight:700;margin:8px 0 3px}.cal input{font:inherit;font-size:18px;padding:9px 11px;border:2px solid #b8cfdc;border-radius:10px;width:100%;box-sizing:border-box;background:#fff}
.out{background:#fff;border-radius:12px;padding:10px 12px;margin:10px 0 2px;font-size:17px;line-height:1.7;border-left:6px solid #1f7aa8}.out b{font-size:22px;color:#0f4c6e}.nt{font-size:14px;color:#5b6a60}
.gwd{border:1px solid var(--line);border-radius:12px;margin:6px 0;background:#fff}.gwd>summary{cursor:pointer;padding:10px 12px;font-weight:700;display:flex;gap:8px}.gwd>summary span{margin-left:auto;font-size:13px;font-weight:600;color:#5b6a60}.gwl{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:6px;padding:8px}.gwl a{display:flex;flex-direction:column;padding:8px 10px;border-radius:10px;text-decoration:none;color:#16231b;font-size:15px}.gwl small{font-size:12px}
.fq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:8px 0}.fq summary{font-weight:700;cursor:pointer}
.fig{background:#f7faf8;border-radius:14px;padding:6px;margin:8px 0}.fig figcaption{font-size:13px;color:#5b6a60;text-align:center;margin:2px 0 4px}"""
    calc = calc.replace('<label for="bd">', '<div class="g2"><div><label for="bd">').replace('<label for="br">', '</div><div><label for="br">').replace(
        '<label for="cf">', '</div><div><label for="cf">').replace('<label for="cr">', '</div><div><label for="cr">').replace('<label for="ox">', '</div></div><label for="ox">')
    tot = 252
    seg = [("s0", 184, "સલામત"), ("s1", 24, "અર્ધ-જોખમી"), ("s2", 10, "જોખમી"), ("s3", 22, "અતિ-શોષિત"), ("s4", 12, "ખારું")]
    bar = "".join(f'<span class="{c}" style="width:{n/tot*100:.1f}%">{n if n >= 10 else ""}</span>' for c, n, _ in seg)
    leg = "".join(f'<span><i class="{c}"></i>{lab} {n}</span>' for c, n, lab in seg)
    body = f"""<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › બોરવેલ માર્ગદર્શિકા</p>
<h1>💧 બોરવેલ માર્ગદર્શિકા: બોર કરાવતાં પહેલાં, ખર્ચ, રિચાર્જ અને સલામતી</h1>
<div class="hb"><h2>📊 ગુજરાતના 252 તાલુકામાં ભૂગર્ભજળ (2024)</h2><p>દર વર્ષે જમીનમાં જેટલું પાણી ભરાય, તેમાંથી કેટલું ખેંચાય છે તે પરથી શ્રેણી.</p>
<div class="sb">{bar}</div><div class="sl">{leg}</div></div>
<div class="bx"><p>બોર એક મોટો ખર્ચ છે અને દરેક બોરમાં પાણી મળે તેવું નથી. અહીં સરકારી સ્ત્રોત (CGWB, સુપ્રીમ કોર્ટ, CGWA) પરથી મુખ્ય માહિતી, ચિત્રો સાથે સાદી ભાષામાં (છેલ્લે ચકાસ્યું: {CHECKED}).</p></div>
<div class="toc"><a href="#jamin"><i>🪨</i>જમીન નીચે પાણી</a><a href="#sthiti"><i>📊</i>તાલુકાની સ્થિતિ</a><a href="#pahela"><i>🔍</i>બોર પહેલાં</a><a href="#kharch"><i>🧮</i>ખર્ચ ગણતરી</a><a href="#recharge"><i>♻️</i>રિચાર્જ</a><a href="#salamati"><i>⚠️</i>સલામતી</a></div>
<div class="card" id="jamin"><h2>🪨 જમીન નીચે પાણી ક્યાં હોય છે?</h2>
<figure class="fig">{drawings.ground_section()}<figcaption>ચિત્ર: સમજ માટે, માપ પ્રમાણે નથી.</figcaption></figure>
<ul class="pts"><li><i>🌧️</i><span><b>વરસાદ જમીનમાં ઊતરે</b> અને માટી નીચેના રેતી-કાંકરાના સ્તરમાં ભરાય. આ ભરાયેલા સ્તરની ઉપરની સપાટી એટલે <b>પાણીનું તળ</b>.</span></li>
<li><i>🪨</i><span>ગુજરાતનો આશરે 60% વિસ્તાર <b>સખત પથ્થરવાળો</b> છે: ત્યાં પાણી ફક્ત અમુક તિરાડોમાં હોય છે. એટલે બાજુબાજુના બે બોરમાં પણ પાણી અલગ મળે.</span></li>
<li><i>⬇️</i><span>ભરાય તેના કરતાં વધુ ખેંચીએ તો <b>તળ દર વર્ષે નીચે જાય</b>, અને બોર વધુ ઊંડો કરવો પડે.</span></li></ul></div>
<div class="card" id="sthiti"><h2>📊 ભૂગર્ભજળ કેટલું ખેંચાય છે?</h2>
<figure class="fig">{drawings.draw_gauge()}</figure>
<p>રાજ્યમાં દર વર્ષે ભરાતા (ખેંચી શકાય તેવા) ભૂગર્ભજળમાંથી સરેરાશ 54% ખેંચાય છે. પણ 22 તાલુકામાં ખેંચાણ ભરાણ કરતાં વધુ છે (અતિ-શોષિત): ત્યાં પાણીનું તળ નીચે જાય છે. સરકારી અહેવાલ મુજબ અતિ-શોષિત તાલુકા મોટા ભાગે ઉત્તર ગુજરાત અને કચ્છમાં છે.</p>
<h3>📍 તમારા તાલુકાની સ્થિતિ</h3><p class="nt">જિલ્લા પર દબાવો: દરેક તાલુકાની 2024ની શ્રેણી. તાલુકા પર દબાવો તો તેનું હવામાન અને ભૂગર્ભજળની વિગત ખુલશે. 2025માં બનેલા નવા તાલુકા માટે તેના પાનામાં મૂળ તાલુકાની સ્થિતિ બતાવી છે. વધુ વિગત: <a href="{INGRES}" target="_blank" rel="noopener">INGRES (ભારત સરકાર)</a>.</p><div class="gwg">{taluka_lists(dists)}</div>
<p class="nt">સ્ત્રોત: કેન્દ્રીય ભૂગર્ભજળ બોર્ડ (CGWB), National Compilation on Dynamic Ground Water Resources of India 2024 (ગુજરાતનાં પરિશિષ્ટ). શ્રેણી: સલામત = 70% સુધી, અર્ધ-જોખમી = 70–90%, જોખમી = 90–100%, અતિ-શોષિત = 100%થી વધુ ખેંચાણ.</p></div>
<div class="card" id="pahela"><h2>🔍 બોર કરાવતાં પહેલાં: 6 પગલાં</h2><ol class="stp">
<li><b>📊 તાલુકાની સ્થિતિ જુઓ</b>અતિ-શોષિત કે જોખમી તાલુકામાં નવો બોર કરાવતાં પહેલાં ખાસ વિચારો; શક્ય હોય તો જૂના બોર કે કૂવાનું રિચાર્જ પહેલાં કરો.</li>
<li><b>🏘️ આસપાસના બોરની માહિતી લો</b>પડોશીના બોર કેટલા ફૂટે સફળ થયા, કેટલું પાણી આપે છે, કેટલા નિષ્ફળ ગયા.</li>
<li><b>🧭 વૈજ્ઞાનિક સ્થળ તપાસ</b>ભૂસ્તરશાસ્ત્રી (geologist) પાસે ભૂસ્તરીય તપાસ અને જરૂર હોય તો રેઝિસ્ટિવિટી સર્વે. સખત પથ્થરમાં સ્થળ પસંદગી ખૂબ મહત્ત્વની છે.</li>
<li><b>📝 ડ્રિલર સાથે લેખિત નક્કી કરો</b>ફૂટ દીઠ ભાવ, કેસિંગ પાઇપ કેટલા ફૂટ અને કયો, વધુમાં વધુ ઊંડાઈ, પાણી ન મળે તો કેટલી ચુકવણી, અને સ્થળ પર સલામતી (વાડ, ઢાંકણ).</li>
<li><b>🧪 પાણીની ચકાસણી</b>ગુજરાતના ઘણા જિલ્લામાં અમુક જગ્યાએ ફ્લોરાઇડ, નાઇટ્રેટ કે ખારાશ વધુ મળે છે. પીવા કે પશુ માટે વાપરતાં પહેલાં સરકારી લેબમાં તપાસ કરાવો.</li>
<li><b>⚡ વીજ જોડાણ</b>ખેતી પંપ માટે તમારી વીજ કંપની (PGVCL, UGVCL, MGVCL, DGVCL)માં અરજી કરો. <a href="/helpline/">હેલ્પલાઇન નંબર ›</a></li></ol></div>
<div id="kharch">{calc}</div>
<div class="card" id="recharge"><h2>♻️ બોરવેલ રિચાર્જ: વરસાદનું પાણી પાછું જમીનમાં</h2>
<p>CGWB મુજબ ચાલુ અને બંધ થયેલા બંને પ્રકારના બોર, ટ્યૂબવેલ અને કૂવા રિચાર્જ માટે વાપરી શકાય. મુખ્ય નિયમ: <b>પાણી ગાળીને જ બોરમાં જવા દો</b>, નહીં તો કાંપ અને ગંદકીથી બોર બગડે.</p>
<figure class="fig">{drawings.recharge_pit()}<figcaption>ચિત્ર: સમજ માટે. ખાડાનું માપ અને ડિઝાઇન નીચેની CGWB માર્ગદર્શિકા મુજબ નક્કી કરો.</figcaption></figure>
<ol class="stp" style="--sc:#1f7aa8">
<li style="--sb:#eef6fb"><b>ફિલ્ટર ખાડો</b>બોરની આસપાસ ખાડો કરી તળિયે મોટા કાંકરા (પથ્થર), તેના પર ઝીણી કપચી અને ઉપર રેતીનું સ્તર. ખેતર કે છાપરાનું પાણી પહેલાં આ ખાડામાં આવે.</li>
<li style="--sb:#eef6fb"><b>પહેલું પાણી બહાર</b>ચોમાસાના પહેલા વરસાદનું ગંદું પાણી રિચાર્જમાં ન જવા દો.</li>
<li style="--sb:#eef6fb"><b>દવા, ખાતર કે ગટરનું પાણી ક્યારેય નહીં</b>ભૂગર્ભજળ એક વાર ખરાબ થાય તો સુધરવું મુશ્કેલ છે.</li>
<li style="--sb:#eef6fb"><b>દર વર્ષે સફાઈ</b>ચોમાસા પહેલાં રેતીનું ઉપરનું સ્તર બદલો કે સાફ કરો.</li></ol>
<p>વિગતવાર ડિઝાઇન: <a href="{CGWB_GUIDE}" target="_blank" rel="noopener">CGWB: ભૂગર્ભજળ કૃત્રિમ રિચાર્જ માર્ગદર્શિકા (PDF)</a>. ગામ સ્તરે ચેકડેમ અને તળાવ રિચાર્જ માટે ગ્રામ પંચાયત કે GWRDCનો સંપર્ક કરો.</p></div>
<div class="warn" id="salamati"><h2>⚠️ ખુલ્લો બોર: બાળકોની સલામતી (સુપ્રીમ કોર્ટના નિયમ)</h2>
<figure class="fig" style="background:#fff">{drawings.safety()}</figure><ul>
<li>બોર કરાવતાં પહેલાં જમીનમાલિકે સ્થાનિક સત્તાવાળા (ગ્રામ પંચાયત/તાલુકા કચેરી)ને જાણ કરવી.</li>
<li>ડ્રિલિંગ વખતે બોરની આસપાસ કાંટાળા તારની વાડ કે બીજી આડશ.</li>
<li>કેસિંગની આસપાસ 0.50 × 0.50 × 0.60 મીટરનો સિમેન્ટ-કોંક્રીટનો ઓટલો (0.30 મીટર જમીન ઉપર, 0.30 મીટર નીચે).</li>
<li>બોરનું મોં સ્ટીલની પ્લેટ વેલ્ડ કરીને કે બોલ્ટવાળા ઢાંકણથી બંધ.</li>
<li>નકામો બોર માટી, કાંકરા, પથ્થરથી તળિયેથી જમીન સુધી પૂરો ભરી દેવો.</li>
<li>પંપ રિપેર વખતે પણ બોર ખુલ્લો ન છોડો.</li></ul>
<p><b>બાળક પડે તો:</b> તરત 108 અને જિલ્લા કંટ્રોલ રૂમ 1077 પર ફોન કરો.</p>
<p class="nt">સ્ત્રોત: સુપ્રીમ કોર્ટ, રિટ અરજી (સિવિલ) 36/2009, આદેશ 11.02.2010 અને 06.08.2010.</p></div>
<h2 id="faq">❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="fq">{faq}</div>
<p class="meta">સ્ત્રોત: CGWB (Dynamic Ground Water Resources of Gujarat 2024; Guide on Artificial Recharge; ભૂગર્ભજળ FAQ), GWRDC-CGWB અહેવાલ 2017 (અતિ-શોષિત વિસ્તાર), CGWA ભૂગર્ભજળ માર્ગદર્શિકા 2020, સુપ્રીમ કોર્ટના આદેશ 2010. ચિત્રો સમજ માટે છે, માપ પ્રમાણે નથી. પાણી મળશે જ તેની કોઈ ખાતરી આ માર્ગદર્શિકા આપતી નથી. ભૂલ દેખાય તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p>
<script>{js}</script>"""
    os.makedirs(os.path.join(ROOT, SLUG), exist_ok=True)
    open(os.path.join(ROOT, SLUG, "index.html"), "w", encoding="utf-8").write(news.page(
        T, DSC, URL, news.og(T, DSC) + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{css}</style>', body))
    return [SLUG]
