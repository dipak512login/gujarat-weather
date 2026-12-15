"""Build /pashupalan/ (animal husbandry) and /pashupalan/<district>/.

Live part: today's and the next 3 days' livestock comfort for the chosen district (heat stress by
THI, cold nights, damp fodder, wind), with what to do / what to avoid and a Gujarati listen button.
The rules are the //@pashu block in template.html, so the hub and the district panel always agree.
Fixed part: seasonal care, milking animals, calves and pregnant animals, fodder and water, goats and
sheep, FAQ, helpline and schemes, guides, and the vet note. Prevention only: no medicines or doses.
"""
import html
import json
import os
import re
from datetime import datetime, timedelta, timezone

import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
IST = timezone(timedelta(hours=5, minutes=30))

SEASONS = [
    ("શિયાળો અને ઠંડી", "❄️", [11, 12, 1, 2],
     ["વાછરડાં, ગાભણ અને નબળાં પશુઓને રાત્રે બંધ, પવન ન લાગે તેવી જગ્યાએ રાખો.",
      "નીચે સૂકું ઘાસ કે પરાળ પાથરો; ઝાકળથી ભીની પથારી સવારે બદલો.",
      "શેડની ખુલ્લી બાજુ કંતાન કે તાડપત્રીથી ઢાંકો, પણ ઉપરથી હવાની અવરજવર રાખો.",
      "પીવાનું પાણી તડકો આવે પછી આપો; બહુ ઠંડું પાણી પશુ ઓછું પીએ છે.",
      "શિયાળામાં ભૂખ વધે છે: સૂકો ચારો પૂરતો રાખો."],
     ["વહેલી સવારે નવડાવવું.", "ભીની, ઠંડી જમીન પર સૂવા દેવું."]),
    ("ઉનાળો અને ગરમી", "☀️", [3, 4, 5, 6],
     ["બપોરે 12 થી 4 પશુઓને છાંયડામાં રાખો; શેડનાં પતરાં પર ઘાસ પાથરો.",
      "ચોખ્ખું, ઠંડું પાણી દિવસ-રાત મળતું રહે; ગરમીમાં પશુ બમણું પાણી પીએ છે.",
      "ગાય-ભેંસને દિવસમાં બે વાર નવડાવો કે પાણી છાંટો; ભેંસને ખાસ જરૂર.",
      "દાણ અને લીલો ચારો સવારે વહેલા અને સાંજે આપો."],
     ["બપોરે ચરાવવા કે કામે લઈ જવું.", "બંધ, હવા વગરના વાડામાં બાંધવું.", "બપોરે ભારે દાણ આપવું."]),
    ("ચોમાસું અને ભેજ", "🌧️", [7, 8, 9, 10],
     ["વાડાની જમીન કોરી રાખો; પાણી ભરાય નહીં તે માટે નિકાલ કરો.",
      "સૂકો ચારો ઢાંકીને ઊંચી જગ્યાએ રાખો.",
      "ઇતરડી, માખી, ખરી-પગની તકલીફ અને અચાનક તાવ પર રોજ નજર રાખો.",
      "દોહન પછી આંચળ સાફ અને કોરાં રાખો.",
      "ચોમાસા પહેલાંની રસી માટે પશુ દવાખાનાનો સંપર્ક કરો."],
     ["ભીનો કે ફૂગ લાગેલો ચારો ખવડાવવો.", "ગંદું, ભરાયેલું પાણી પીવા દેવું."]),
]

SECTIONS = [
    ("🐄 દૂધાળ પશુઓ (ગાય-ભેંસ)", [
        "રોજ એક જ સમયે દોહન કરો; દોહન પહેલાં અને પછી આંચળ સાફ રાખો.",
        "દૂધ અચાનક ઘટે, આંચળ ગરમ કે સોજેલું લાગે તો પશુ ચિકિત્સકને બતાવો.",
        "ભેંસનું કાળું શરીર ગરમી વધુ શોષે છે; ઉનાળામાં તેને પાણી અને છાંયડાની વધુ જરૂર.",
        "ગીર અને કાંકરેજ જેવી દેશી ઓલાદો ગરમી સારી રીતે સહન કરે છે, પણ પાણી અને છાંયડો બધાને જોઈએ."]),
    ("🍼 વાછરડાં અને ગાભણ પશુઓ", [
        "જન્મ પછી પહેલા કલાકમાં વાછરડાંને ખીરું (પહેલું દૂધ) જરૂર પીવડાવો.",
        "વાછરડાંને ઠંડી, ભેજ અને પવનથી સૌથી વધુ જોખમ; રાત્રે બંધ, કોરી જગ્યાએ રાખો.",
        "ગાભણ પશુને લપસણી જગ્યા, ઊંચા-નીચા રસ્તા અને લાંબી મુસાફરીથી બચાવો.",
        "વિયાણ નજીક હોય ત્યારે અલગ, સાફ જગ્યા તૈયાર રાખો."]),
    ("🌾 ઘાસચારો અને પાણી", [
        "લીલો અને સૂકો ચારો બંને આપો; માત્ર સૂકો ચારો દૂધ ઘટાડે છે.",
        "સૂકો ચારો વરસાદ અને ભેજથી બચાવો; ફૂગ લાગેલો ચારો ન ખવડાવો.",
        "પાણીની કૂંડી રોજ સાફ કરો; ચોખ્ખું પાણી હંમેશાં મળતું રહે.",
        "ખનિજ મિશ્રણ અને મીઠું ઉપયોગી છે; કેટલું આપવું તે પશુ ચિકિત્સક કે ડેરી સંઘ પાસેથી જાણો."]),
    ("🐐 બકરાં અને ઘેટાં", [
        "બકરાં-ઘેટાંને ભેજ અને વરસાદ ગમતો નથી; વાડો ઊંચો અને કોરો રાખો.",
        "ઠંડી રાત્રે બચ્ચાંને બંધ જગ્યાએ રાખો.",
        "ઉનાળામાં બપોરે ચરાવવાનું ટાળો; સવાર-સાંજ ચરાવો.",
        "અચાનક ઘણાં પશુ બીમાર પડે તો તરત પશુ દવાખાને જાણ કરો."]),
]

FAQ = [
    ("ઠંડી રાત્રે ગાય-ભેંસ અને વાછરડાંને કેવી રીતે સાચવવાં?",
     "વાછરડાં, ગાભણ અને નબળાં પશુઓને બંધ, પવન ન લાગે તેવી જગ્યાએ રાખો, નીચે સૂકું ઘાસ પાથરો, અને શેડની ખુલ્લી બાજુ કંતાનથી ઢાંકો. વહેલી સવારે નવડાવવાનું ટાળો."),
    ("ગરમીમાં દૂધ કેમ ઘટે છે, અને શું કરવું?",
     "ગરમી અને ભેજ વધે ત્યારે પશુ ઓછું ખાય છે, એટલે દૂધ ઘટે છે. બપોરે છાંયડો, પૂરતું ઠંડું પાણી, દિવસમાં બે વાર નવડાવવું, અને દાણ સવાર-સાંજ આપવાથી ફાયદો થાય છે."),
    ("ભીનો ચારો ખવડાવી શકાય?",
     "ના. ભીના ચારામાં ફૂગ લાગે છે, જે પશુ માટે નુકસાનકારક છે. સૂકો ચારો ઢાંકીને ઊંચી, કોરી જગ્યાએ રાખો, અને ફૂગ લાગેલો ચારો ફેંકી દો."),
    ("પશુ બીમાર લાગે તો ક્યાં ફોન કરવો?",
     "ગુજરાતમાં 1962 પર મફત ફોન કરો. આ સરકારી પશુ હેલ્પલાઇન છે, જે ફરતા પશુ દવાખાના કે કરુણા એનિમલ એમ્બ્યુલન્સને મોકલે છે. નજીકના પશુ દવાખાના કે પશુ ચિકિત્સકનો પણ સંપર્ક કરી શકાય."),
    ("THI એટલે શું?",
     "THI (તાપમાન-ભેજ સૂચકાંક) તાપમાન અને ભેજ બંને પરથી ગણાય છે, અને બતાવે છે કે ગરમી પશુઓને કેટલી લાગે છે. 72 થી ઓછો હોય તો તણાવ નથી, 72 થી 79 ઓછો, 80 થી 89 મધ્યમ, અને 90 કે વધુ હોય તો વધુ તણાવ."),
]

CSS = """
.ctl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:14px 0}
.ctl select{font:inherit;font-size:18px;padding:8px 12px;border-radius:10px;border:1px solid var(--line);background:#fff}
.box{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin:12px 0}
.dsum{font-size:18px;line-height:1.6;background:#fff;border-left:6px solid #1b5632;border-radius:12px;padding:12px 16px;margin:8px 0}
.days{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}.days div{flex:1;min-width:92px;border-radius:12px;padding:8px 10px}
.sbtn,.btns a{display:inline-flex;align-items:center;gap:6px;margin:4px 8px 4px 0;padding:8px 14px;border-radius:999px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink);font:inherit;font-size:16px;cursor:pointer}
.sbtn{background:#1b5632;color:#fff;border-color:#1b5632;font-weight:700}
.wa{background:#25d366!important;color:#08311a!important;border-color:#1fb457!important;font-weight:700}
.seas{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}.seas .box.now{border:2px solid #1b5632}
.box h3{margin:0 0 6px;font-size:20px}.box ul{margin:4px 0 6px;padding-left:20px;font-size:16px}.box h4{margin:8px 0 2px;font-size:16px}
details.q{border-bottom:1px solid var(--line);padding:8px 0}details.q summary{cursor:pointer;font-weight:700;font-size:17px}
"""


def _js(src):
    rules = "\n".join(re.findall(r"//@rules\{(.*?)//@rules\}", src, re.S))
    pashu = re.search(r"//@pashu\{(.*?)//@pashu\}", src, re.S).group(1)
    return rules, pashu


def build(arts, dists):
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    rules, pashu = _js(src)
    month = datetime.now(IST).month
    animal = [a for a in arts if re.search(r"પશુ|ગાય|ભેંસ|દૂધ|ડેરી|ચારો|બકર|ઘેટ|વાછર", str(a.get("title", "")))][:8]
    _build(arts, dists, None, rules, pashu, month, animal)
    for d in dists:
        _build(arts, dists, d, rules, pashu, month, animal)


def _build(arts, dists, one, rules, pashu, month, animal):
    url = SITE + "pashupalan/" + (f"{one[0]}/" if one else "")
    gu1 = one[2] if one else ""
    title = (f"{gu1}માં પશુપાલન: ગાય-ભેંસ માટે આજનું હવામાન અને સંભાળ | {one[1]} Livestock Weather Advice" if one else
             "પશુપાલન અને ડેરી: હવામાન પ્રમાણે ગાય-ભેંસ, વાછરડાં અને બકરાંની સંભાળ | Gujarat Livestock Weather Advice")
    desc = (f"{gu1} જિલ્લામાં આજે અને આગામી 3 દિવસ ગાય-ભેંસ, વાછરડાં અને બકરાં માટે ગરમી (THI), ઠંડી અને ભેજનું જોખમ, શું કરવું અને શું ટાળવું. ગુજરાતીમાં સાંભળો." if one else
            "ગુજરાતના દરેક જિલ્લા માટે પશુઓ પર હવામાનની અસર: ગરમીનો તણાવ (THI), ઠંડી, ભેજ અને ચારો. મોસમ પ્રમાણે સંભાળ, વાછરડાં, ઘાસચારો, 1962 પશુ હેલ્પલાઇન. ગુજરાતીમાં સાંભળો.")
    img = SITE + (f"icons/share/{one[0]}.png" if one and os.path.exists(os.path.join(ROOT, "icons", "share", one[0] + ".png")) else "icons/share-1200x630.png")
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    head = (f'<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">'
            f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script><style>{CSS}</style>')
    opts = "".join(f'<option value="{s}">{html.escape(gu)}</option>' for s, _, gu, *_ in dists)
    li = lambda xs: "".join(f"<li>{html.escape(x)}</li>" for x in xs)
    seas = "".join(
        f'<div class="box{" now" if month in ms else ""}"><h3>{ic} {html.escape(n)}{" <small style=\'font-size:14px;color:#1b5632\'>· અત્યારની ઋતુ</small>" if month in ms else ""}</h3>'
        f'<h4>✅ શું કરવું</h4><ul>{li(do)}</ul><h4>⛔ શું ટાળવું</h4><ul>{li(av)}</ul>'
        f'<button type="button" class="sbtn" data-say="{html.escape(n + ". શું કરવું. " + " ".join(do) + " શું ટાળવું. " + " ".join(av))}">▶ સાંભળો</button></div>'
        for n, ic, ms, do, av in SEASONS)
    secs = "".join(f'<div class="box"><h3>{html.escape(t)}</h3><ul>{li(xs)}</ul>'
                   f'<button type="button" class="sbtn" data-say="{html.escape(re.sub(r"[^઀-૿ 0-9,.()-]", "", t).strip() + ". " + " ".join(xs))}">▶ સાંભળો</button></div>' for t, xs in SECTIONS)
    faq = "".join(f'<details class="q"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ)
    guides = "".join(f'<li><a href="/news/{a["id"]}/">{html.escape(str(a["title"]))}</a></li>' for a in animal)
    dlinks = " · ".join(f'<a href="/pashupalan/{s}/">{html.escape(gu)}</a>' for s, _, gu, *_ in dists)
    upd = datetime.now(IST).strftime("%d-%m-%Y %H:%M")
    body = f"""
<h1>🐄 {html.escape(gu1 + "માં " if one else "")}પશુપાલન અને ડેરી: હવામાન પ્રમાણે સંભાળ</h1>
<p>ગરમી, ઠંડી, ભેજ અને પવનની ગાય-ભેંસ, વાછરડાં અને બકરાં-ઘેટાં પર શું અસર થશે, અને આજે શું કરવું, તે તમારા જિલ્લાની આગાહી પરથી.</p>
<div class="ctl"><label for="ds"><b>જિલ્લો:</b></label><select id="ds">{opts}</select></div>
<div class="box" id="live"><p class="crumb">આગાહી લોડ થાય છે…</p></div>

<h2>મોસમ પ્રમાણે પશુઓની સંભાળ</h2>
<div class="seas">{seas}</div>

<h2>પશુ પ્રમાણે સંભાળ</h2>
<div class="seas">{secs}</div>

<h2>મદદ અને યોજનાઓ</h2>
<div class="box"><ul>
<li><b>📞 1962: મફત પશુ હેલ્પલાઇન.</b> ગુજરાત સરકારની આ સેવા ફોન પર ફરતું પશુ દવાખાનું કે કરુણા એનિમલ એમ્બ્યુલન્સ મોકલે છે.</li>
<li><b>🏥 નજીકનું પશુ દવાખાનું</b> અને તમારી <b>દૂધ મંડળી / ડેરી સંઘ</b>: રસીકરણ, કૃત્રિમ બીજદાન અને પશુ આરોગ્ય કેમ્પની માહિતી માટે.</li>
<li><b>📝 પશુપાલન યોજનાઓ:</b> દુધાળ પશુ ખરીદી, ડેરી ફાર્મ, શેડ વગેરેની સહાય માટે અરજી <a href="https://ikhedut.gujarat.gov.in/" target="_blank" rel="noopener">i-Khedut પોર્ટલ</a> પર “પશુપાલનની યોજનાઓ” વિભાગમાં થાય છે. પાત્રતા અને તારીખો પોર્ટલ પર જ તપાસો.</li>
<li>સરકારી જાહેરાતો: <a href="/government-schemes/">સરકારી યોજનાઓ અને જાહેરાતો</a></li>
</ul></div>

<h2>વારંવાર પૂછાતા પ્રશ્નો</h2>
<div class="box">{faq}</div>
{f'<h2>પશુપાલન વિશેના લેખ</h2><ul>{guides}</ul>' if guides else ''}
<div class="box" style="border-left:6px solid #e0483c"><p style="margin:0">🩺 <b>મહત્વની સૂચના:</b> અહીંની માહિતી હવામાન પ્રમાણે પશુઓની સંભાળ અને બચાવ માટે છે; કોઈ રોગનું નિદાન કે દવા/ડોઝની ભલામણ નથી. પશુ બીમાર લાગે તો 1962 પર ફોન કરો કે પશુ ચિકિત્સકની સલાહ લો.</p>
<p class="crumb" style="margin:8px 0 0">આગાહી: Open-Meteo (ECMWF). ગરમીનો તણાવ THI (તાપમાન-ભેજ સૂચકાંક) પરથી, ડેરી વિજ્ઞાનમાં વપરાતા માપદંડ પ્રમાણે. પાનું અપડેટ: {upd} IST.</p></div>
<h2>બધા જિલ્લા</h2>
<p style="line-height:2">{dlinks}</p>
<script>
let S=null;
{rules}
{pashu}
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]);
const ink=h=>{{const n=parseInt(h.slice(1),16),r=n>>16,g2=n>>8&255,b=n&255;return (r*299+g2*587+b*114)/1000>150?'#16231b':'#ffffff'}};
const st={{get:k=>{{try{{return localStorage.getItem(k)}}catch(e){{return null}}}},set:(k,v)=>{{try{{localStorage.setItem(k,v)}}catch(e){{}}}}}};
let slug=(location.pathname.match(/pashupalan[/]([a-z-]+)[/]/)||[])[1]||new URLSearchParams(location.search).get('d')||st.get('gw-d')||'ahmedabad';if(!D.some(d=>d.slug===slug))slug='ahmedabad';$('ds').value=slug;
const day=()=>S&&new Date().getHours()>=18&&S.data[0].daily.time.length>1?1:0;
const DL=i=>i===0?'આજે':i===1?'આવતીકાલે':new Date(S.data[0].daily.time[i]+'T12:00').toLocaleDateString('gu-IN',{{weekday:'long'}});
function render(){{if(!S)return;const k=D.findIndex(d=>d.slug===slug),i0=day(),p=pashuDay(k,i0),li=a=>a.map(x=>`<li>${{esc(x)}}</li>`).join('');
 const days=[0,1,2].filter(i=>i<S.data[0].daily.time.length).map(i=>{{const q=pashuDay(k,i);return `<div style="background:${{PCOL[q.lv]}};color:${{ink(PCOL[q.lv])}}"><b style="font-size:14px">${{DL(i)}}</b><div style="font-size:22px">${{q.ico}}</div><div style="font-size:14px">${{PLV[q.lv]}} · THI ${{q.thi}}</div></div>`}}).join('');
 const link=location.origin+'/pashupalan/'+slug+'/';
 $('live').innerHTML=`<h2 style="margin:0 0 6px;font-size:22px">${{esc(D[k].gu)}}: પશુઓ માટે ${{i0?'આવતીકાલનું':'આજનું'}} હવામાન</h2>
 <div class="days">${{days}}</div><p class="dsum">${{esc(pashuHead(k,i0))}}</p>
 <div class="btns"><button type="button" class="sbtn" id="pl">▶ પશુપાલન સલાહ સાંભળો</button><a class="wa" href="https://wa.me/?text=${{encodeURIComponent('🐄 '+D[k].gu+': પશુઓ માટે હવામાન સલાહ (ગુજરાતીમાં સાંભળો): '+link)}}" target="_blank" rel="noopener">WhatsApp પર મોકલો</a><a href="/${{slug}}/">🌤️ ${{esc(D[k].gu)}}નું પૂરું હવામાન</a></div>
 ${{p.todo.length>1?`<h4>✅ શું કરવું</h4><ul>${{li(p.todo.slice(1))}}</ul>`:''}}${{p.avoid.length?`<h4>⛔ શું ટાળવું</h4><ul>${{li(p.avoid)}}</ul>`:''}}`;
 document.title=(location.pathname.length>13?D[k].gu+'માં પશુપાલન: આજનું હવામાન અને સંભાળ':'{html.escape("પશુપાલન અને ડેરી: હવામાન પ્રમાણે સંભાળ")}')+' | ગુજરાત હવામાન'}}
document.addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;
 if(b.id==='pl'){{const k=D.findIndex(d=>d.slug===slug);pSpeak(pashuSay(k,day()),b,'▶ પશુપાલન સલાહ સાંભળો');return}}
 if(b.dataset.say)pSpeak(b.dataset.say,b,'▶ સાંભળો')}});
$('ds').addEventListener('change',e=>{{slug=e.target.value;st.set('gw-d',slug);history.replaceState(null,'','/pashupalan/'+slug+'/');render()}});
fetch('/data/summary.json?'+Math.floor(Date.now()/6e5),{{cache:'no-store'}}).then(r=>r.json()).then(j=>{{S=j;render()}}).catch(()=>{{$('live').innerHTML='<p>આગાહી હમણાં લોડ થઈ શકી નથી. થોડી વાર પછી ફરી પ્રયાસ કરો.</p>'}});
if('speechSynthesis' in window)speechSynthesis.getVoices();
</script>"""
    out = os.path.join(ROOT, "pashupalan", *([one[0]] if one else []))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, url, head, body))
