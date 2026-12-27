"""Build /crop-advice/ (પાક સલાહ): weather-based risk for every main crop of a district.

The crop list, district crop lists and risk rules are taken straight from template.html
(CROPS, DCROPS, cropRisk and the //@rules blocks), so the page and the farmer panel on
the district pages always say the same thing. The page itself reads data/summary.json
and data/imd.json in the browser, like the main page.
"""
import html
import json
import os
import re

import news
import mandi_page
import calendar_page
from crop_guide import G

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"


def _js(src):
    rules = "\n".join(re.findall(r"//@rules\{(.*?)//@rules\}", src, re.S))
    crops = src[src.index("const CROPS=["):src.index("let CROPMORE=false;")]
    a = src.index("function cropRisk(")
    risk = src[a:src.index("return{lv,lines}}", a) + len("return{lv,lines}}")]
    return rules, crops, risk


CSS = """
.ctl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:14px 0}
.ctl select{font:inherit;font-size:18px;padding:8px 12px;border-radius:10px;border:1px solid var(--line);background:#fff}
.cards{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}
.cc{background:#fff;border:1px solid var(--line);border-left:7px solid #9bc7a6;border-radius:14px;padding:12px 16px}
.cc.l1{border-left-color:#e9b61b}.cc.l2{border-left-color:#d9572b}
.cc h3{margin:0;font-size:21px;display:flex;justify-content:space-between;gap:8px;align-items:center}
.cc ul{margin:6px 0 0;padding-left:20px;font-size:16px}
.lvb{font-size:14px;padding:2px 10px;border-radius:999px;background:#d7ecd9;white-space:nowrap}.l1 .lvb{background:#f8e3a6}.l2 .lvb{background:#f6c3b0}
details{margin:16px 0}summary{cursor:pointer;font-weight:700;font-size:18px}
.btns a{display:inline-block;margin:4px 8px 4px 0;padding:8px 14px;border-radius:999px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink);font-size:16px}
.cal{background:#eef7f0;border-radius:10px;padding:7px 10px;margin:8px 0;font-size:15px;line-height:1.6}.cal a{font-weight:700}.calon{background:#1b5632;color:#fff;border-radius:999px;padding:1px 8px;font-size:12px}.mnd{background:#fff8e1;border-radius:10px;padding:7px 10px;margin:8px 0;font-size:15px;line-height:1.6}.mnd a{font-weight:700}.btns a{display:inline-flex;align-items:center;gap:6px}.wa{background:#25d366!important;color:#08311a!important;border-color:#1fb457!important;font-weight:700}
.stg{display:inline-block;font-size:15px;background:#eef4ef;border-radius:8px;padding:2px 10px;margin:6px 0 2px}
.cc h4{margin:10px 0 0;font-size:16px;color:#1b5632}.cc .ok{color:var(--mut)}.cc .dry{margin:8px 0 0;font-size:15px}
.tm{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 16px;margin:0 0 14px}.tm h2{margin:0 0 4px;font-size:20px}.tm ul{margin:0;padding-left:20px;font-size:16px}
.rg{border:1px solid #00000014;border-radius:14px;margin:8px 0;background:#fff;overflow:hidden}.rg>summary{cursor:pointer;list-style:none;padding:12px 14px;font-weight:700;font-size:18px;background:var(--c);display:flex;align-items:center;gap:8px}.rg>summary::-webkit-details-marker{display:none}.rg>summary span{margin-left:auto;font-size:14px;font-weight:600;color:#3d4a42}.rg>summary:after{content:'▾';color:#3d4a42}.rg[open]>summary:after{content:'▴'}.rgt{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;padding:10px}.rgt a{display:flex;flex-direction:column;gap:2px;padding:10px 12px;border-radius:12px;background:var(--c);text-decoration:none;color:#16231b;border:1px solid #00000012;box-shadow:0 2px 0 #00000012}.rgt a b{font-size:16px}.rgt a small{font-size:13px;color:#3d4a42}.rgt a.on{outline:2px solid #1b5632}
"""


def build(arts, dists):
    _build(arts, dists, None)
    for d in dists:
        _build(arts, dists, d)


def _build(arts, dists, one):
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    rules, crops, risk = _js(src)
    names = {k: gu for k, gu in re.findall(r"\['([a-z]+)','([^']+)','[^']+',\[", crops)}
    dcrops = dict(re.findall(r"'([a-z-]+)':'([a-z ]+)'", crops[crops.index("const DCROPS"):]))
    url = SITE + "crop-advice/"
    title = "હવામાન મુજબ પાક વિશે સલાહ: તમારા જિલ્લાના પાક માટે આગામી 3 દિવસ | ગુજરાત હવામાન"
    desc = "ગુજરાતના દરેક જિલ્લાના મુખ્ય પાક (જીરું, ઘઉં, કપાસ, મગફળી, ચણા, બટાટા, કેરી અને વધુ) માટે આગામી 3 દિવસના હવામાનનું જોખમ અને સરળ સલાહ."
    img = SITE + "icons/share-1200x630.png"
    if one:
        s1, gu1 = one[0], one[2]
        url = SITE + f"crop-advice/{s1}/"
        title = f"{gu1}ના પાક માટે હવામાન સલાહ: આગામી 3 દિવસ | {one[1]} Crop Weather Advice (Pak Salah)"
        mc = ", ".join(names[c] for c in dcrops.get(s1, "").split() if c in names)
        desc = f"{gu1} જિલ્લાના મુખ્ય પાક ({mc}) માટે અત્યારની અવસ્થા, હવામાનની અસર, અત્યારે શું કરવું અને આગામી 3 દિવસનો ખેતીકામનો સમય."
        if os.path.exists(os.path.join(ROOT, "icons", "share", s1 + ".png")):
            img = SITE + f"icons/share/{s1}.png"
    guides = [a for a in arts if a.get("kind") == "special"][:8]
    glist = "".join(f'<li><a href="/news/{a["id"]}/">{html.escape(str(a["title"]))}</a></li>' for a in guides)
    regions = [("🏜️ કચ્છ", "#fbe9d0", ["kutch"]),
               ("🌾 ઉત્તર ગુજરાત", "#e3efc9", ["banaskantha", "vav-tharad", "patan", "mehsana", "sabarkantha", "aravalli", "gandhinagar"]),
               ("🥜 સૌરાષ્ટ્ર", "#fff1c9", ["rajkot", "morbi", "surendranagar", "jamnagar", "devbhoomi-dwarka", "porbandar", "junagadh", "gir-somnath", "amreli", "bhavnagar", "botad"]),
               ("🌿 મધ્ય ગુજરાત", "#e0eaf8", ["ahmedabad", "kheda", "anand", "vadodara", "panchmahal", "mahisagar", "dahod", "chhota-udaipur"]),
               ("🥭 દક્ષિણ ગુજરાત", "#dcefe2", ["bharuch", "narmada", "surat", "tapi", "navsari", "valsad", "dang"])]
    gname = {s_: gu for s_, _, gu, *_ in dists}
    seen = {x for _, _, xs in regions for x in xs}
    rest = [s_ for s_ in gname if s_ not in seen]
    if rest:
        regions.append(("📍 બીજા જિલ્લા", "#eef1ef", rest))
    cur = one[0] if one else ""

    def tile(s_):
        cs = [names[c] for c in dcrops.get(s_, "").split() if c in names][:3]
        on = ' class="on"' if s_ == cur else ""
        return f'<a href="/crop-advice/{s_}/"{on}><b>{html.escape(gname[s_])}</b><small>{html.escape(" · ".join(cs))}</small></a>'
    dl = "".join(
        f'<details class="rg" style="--c:{c}"{" open" if cur in xs else ""}><summary>{t} <span>{len([x for x in xs if x in gname])} જિલ્લા</span></summary>'
        f'<div class="rgt">{"".join(tile(x) for x in xs if x in gname)}</div></details>'
        for t, c, xs in regions)
    opts = "".join(f'<option value="{s}">{html.escape(gu)}</option>' for s, _, gu, *_ in dists)
    head = (f'<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">'
            f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><style>{CSS}</style>')
    gjs = json.dumps(G, ensure_ascii=False)
    mcjs = json.dumps(mandi_page.crop_links(), ensure_ascii=False)
    caljs = json.dumps(calendar_page.lines(), ensure_ascii=False)
    body = f"""
<h1>🌾 {(one[2] + "ના પાક માટે હવામાન સલાહ") if one else "હવામાન મુજબ પાક વિશે સલાહ"}</h1>
<p>તમારો જિલ્લો પસંદ કરો: આગામી 3 દિવસનું હવામાન તમારા જિલ્લાના મુખ્ય પાક પર શું અસર કરી શકે, તે અહીં એક સાથે દેખાશે. દરેક પાક માટે: અત્યારની અવસ્થા, હવામાનની અસર, અત્યારે શું કરવું અને ખેતરમાં શું તપાસવું. હવામાનની સલાહ રોજ આગાહી પ્રમાણે બદલાય છે.</p>
<div class="ctl"><label for="ds"><b>જિલ્લો:</b></label><select id="ds">{opts}</select></div>
<p id="st" class="crumb">આગાહી લોડ થાય છે…</p>
<div id="tmg"></div>
<div class="cards" id="main"></div>
<details id="moreBox" hidden><summary>+ બીજા પાક (આ ઋતુના)</summary><div class="cards" id="more" style="margin-top:12px"></div></details>
<div class="btns" id="btns"></div>
<p class="crumb" style="font-size:15px">⚠️ આ સલાહ હવામાનની આગાહી પરથી અમે તૈયાર કરી છે. સત્તાવાર કૃષિ-હવામાન સલાહ ભારત મૌસમ વિભાગ (IMD) અને કૃષિ યુનિવર્સિટીઓ દર મંગળવારે અને શુક્રવારે બહાર પાડે છે; તે IMDની <b>મેઘદૂત</b> એપમાં જોઈ શકો છો. કોઈ પણ દવા કે ખાતર વાપરતાં પહેલાં નજીકના કૃષિ વિજ્ઞાન કેન્દ્ર (KVK) કે કૃષિ અધિકારીની સલાહ લો.</p>
{news.open_schemes(district=one[0] if one else None)}
{f'<h2>ખેડૂતો માટે માર્ગદર્શિકા</h2><ul>{glist}</ul>' if glist else ''}
<h2>જિલ્લા પ્રમાણે મુખ્ય પાક</h2>
<p class="crumb">વિસ્તાર ખોલો અને તમારો જિલ્લો દબાવો. દરેક જિલ્લામાં તે જિલ્લાના મુખ્ય પાક પહેલાં બતાવીએ છીએ. યાદી અંદાજિત છે; તમારો પાક ન દેખાય તો "બીજા પાક" ખોલો.</p>
<div class="rgs">{dl}</div>
<script>
let S=null;const H={{}};
const MC={mcjs};const CAL={caljs};
{rules}
{crops}
{risk}
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]);
const st={{get:k=>{{try{{return localStorage.getItem(k)}}catch(e){{return null}}}},set:(k,v)=>{{try{{localStorage.setItem(k,v)}}catch(e){{}}}}}};
const LV=['જોખમ ઓછું','જોખમ મધ્યમ','જોખમ વધુ'];
let slug=(location.pathname.match(/crop-advice[/]([a-z-]+)[/]/)||[])[1]||new URLSearchParams(location.search).get('d')||st.get('gw-d')||'ahmedabad';if(!D.some(d=>d.slug===slug))slug='ahmedabad';$('ds').value=slug;
const GD={gjs},DAY=i=>i===0?'આજે':i===1?'આવતીકાલે':new Date(S.data[0].daily.time[i]+'T12:00').toLocaleDateString('gu-IN',{{weekday:'long'}});
const MON=['જાન્યુ.','ફેબ્રુ.','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઑગ.','સપ્ટે.','ઑક્ટો.','નવે.','ડિસે.'],DT=x=>+x.slice(8)+' '+MON[+x.slice(5,7)-1];
function calLine(c){{const w=(CAL[slug]||{{}})[c[0]];if(!w)return '';const n=new Date(),t=Math.round((Date.UTC(2025,n.getMonth(),n.getDate())-Date.UTC(2025,0,1))/864e5)+1;
 const on=w.some(([,,s,e])=>e==null?(t>=s&&t<s+7):(s<=e?(t>=s&&t<=e):(t>=s||t<=e)));const f=(CAL._from||{{}})[slug];
 return `<p class="cal">🗓️ <b>વાવણીનો સામાન્ય સમય</b>${{on?' <span class="calon">હાલ ચાલુ</span>':''}}: ${{w.map(x=>`${{esc(x[0])}}: ${{esc(x[1])}}`).join(' · ')}} <a href="/vavetar-calendar/#d-${{slug}}">કેલેન્ડર ›</a>${{f?' <small>(મૂળ જિલ્લાની યોજના મુજબ)</small>':''}}</p>`}}
function mandiLine(c){{const m=MC[c[0]];if(!m)return '';const here=m.d[slug]||[],u=m.u||'/bajar-bhav/',nm=esc(m.g||c[1]);
 if(!here.length)return `<p class="mnd"><a href="${{u}}">📈 ${{nm}}ના બજાર ભાવ: ગુજરાતનાં યાર્ડમાં જુઓ ›</a></p>`;
 return `<p class="mnd">📈 <b>વેચાણ ભાવ</b> (20 કિલો, મોડલ): ${{here.map(y=>`${{esc(y[0])}} ₹${{Number(y[1]).toLocaleString('en-IN')}} <small>(${{DT(y[2])}})</small>`).join(' · ')}} <a href="${{u}}">બધા યાર્ડ ›</a></p>`}}
function stage(c,m){{return (GD[c[0]]||[]).find(x=>x.m.includes(m))}}
function dryDays(k){{return [0,1,2].filter(i=>(g(k,'precipitation_probability_max',i)||0)<25&&(g(k,'precipitation_sum',i)||0)<1).length}}
function card(c,k){{const r=cropRisk(c[0],k),m=new Date().getMonth()+1,s=stage(c,m),ok=r.lv===0&&r.lines.length===1;
 const li=a=>a.map(x=>`<li>${{esc(x)}}</li>`).join('');
 let dry='';if(s&&s.h){{const n=dryDays(k);dry=`<p class="dry">${{n===3?'☀️ કાપણી અને સૂકવણી માટે આગામી 3 દિવસ કોરા રહેવાની શક્યતા.':n===0?'🌧️ આગામી 3 દિવસ વરસાદની શક્યતા: કાપણી કે સૂકવણી મુલતવી રાખો, પાક ઢાંકી રાખો.':'⛅ આગામી 3 દિવસમાંથી '+n+' દિવસ કોરા: કાપણીનું આયોજન આગાહી જોઈને કરો.'}}</p>`}}
 return `<div class="cc l${{r.lv}}"><h3>${{esc(c[1])}} <span class="lvb">${{LV[r.lv]}}</span></h3>${{s?`<span class="stg">અવસ્થા: ${{esc(s.s)}}</span>`:''}}${{calLine(c)}}${{mandiLine(c)}}
 <h4>🌦️ હવામાનની અસર (આગામી 3 દિવસ)</h4><ul${{ok?' class="ok"':''}}>${{li(r.lines)}}</ul>${{dry}}
 ${{s?`<h4>✅ અત્યારે શું કરવું</h4><ul>${{li(s.do)}}</ul><h4>🔍 ખેતરમાં શું તપાસવું</h4><ul>${{li(s.watch)}}</ul>`:''}}</div>`}}
function timing(k){{const hr=new Date(Date.now()+(330+new Date().getTimezoneOffset())*6e4).getHours(),D3=[0,1,2];const sp=D3.find(i=>sprayDay(k,i));
 const et=D3.reduce((a,i)=>a+(g(k,'et0_fao_evapotranspiration',i)||0),0),rn=D3.reduce((a,i)=>a+(g(k,'precipitation_sum',i)||0),0),w=Math.max(...D3.map(i=>g(k,'wind_speed_10m_max',i)||0)),tn=Math.min(...D3.map(i=>g(k,'temperature_2m_min',i)));
 const L=[sp!=null?`🧴 ${{sp>0?'આજે નહીં — ':''}}દવા કે ખાતરનો છંટકાવ કરવો જ હોય તો ${{DAY(sp)}} અનુકૂળ છે (વરસાદ નહીં, પવન ધીમો). ${{sp>0?'સવારે ઝાકળ ઊડે પછી છાંટો.':hr<10?'સવારે ઝાકળ ઊડે પછી કે સાંજે છાંટો.':'આજે સાંજે છાંટો, સવારનો સમય વીતી ગયો છે.'}}`:'🧴 આગામી 3 દિવસ છંટકાવ માટે અનુકૂળ નથી (વરસાદ, પવન કે ભેજ). શક્ય હોય તો મુલતવી રાખો.',
  `💧 આગામી 3 દિવસમાં પાક જમીનમાંથી આશરે ${{Math.round(et)}} મિમી પાણી વાપરશે, જ્યારે વરસાદ આશરે ${{Math.round(rn)}} મિમી. ${{rn>=et?'પિયતની ઉતાવળ નથી.':'પિયતનું આયોજન પાકની અવસ્થા અને જમીનના ભેજ પ્રમાણે કરો.'}}`];
 if(w>=25)L.push(`💨 પવન ${{Math.round(w)}} કિમી/કલાક સુધી: પિયત અને છંટકાવ પવન ઓછો હોય ત્યારે કરો.`);
 if(tn<=6)L.push(`🥶 રાત્રે તાપમાન ${{Math.round(tn)}}° સુધી: હિમ (ઠાર) સામે સાંજે હળવું પિયત રક્ષણ આપે છે.`);
 return `<div class="tm"><h2>🗓️ આગામી 3 દિવસ: ખેતીકામનો સમય</h2><ul>${{L.map(x=>`<li>${{esc(x)}}</li>`).join('')}}</ul></div>`}}
function render(){{const k=D.findIndex(d=>d.slug===slug),d=D[k],m=new Date().getMonth()+1,season=CROPS.filter(c=>c[3].includes(m));
 const main=(DCROPS[slug]||'').split(' ').map(x=>season.find(c=>c[0]===x)).filter(Boolean),mine=main.length?main:season,rest=season.filter(c=>!mine.includes(c));
 document.title=d.gu+'ના પાક માટે હવામાન સલાહ | ગુજરાત હવામાન';
 const link=location.origin+'/crop-advice/'+slug+'/';
 $('btns').innerHTML=`<a href="/${{slug}}/">🌤️ ${{esc(d.gu)}}નું પૂરું હવામાન</a><a class="wa" href="https://wa.me/?text=${{encodeURIComponent(d.gu+'ના પાક માટે આગામી 3 દિવસની હવામાન સલાહ: '+link)}}" target="_blank" rel="noopener">{news.WA}WhatsApp પર મોકલો</a>`;
 if(!S){{$('main').innerHTML='';return}}
 $('tmg').innerHTML=timing(k);
 $('st').textContent=`${{d.gu}} · આ ઋતુના મુખ્ય પાક · અવસ્થા સામાન્ય સમયે વાવેલા પાક પ્રમાણે`;
 $('main').innerHTML=mine.map(c=>card(c,k)).join('');
 $('moreBox').hidden=!rest.length;$('more').innerHTML=rest.map(c=>card(c,k)).join('')}}
$('ds').addEventListener('change',e=>{{slug=e.target.value;st.set('gw-d',slug);history.replaceState(null,'','/crop-advice/'+slug+'/');document.querySelector('h1').textContent='🌾 '+D.find(x=>x.slug===slug).gu+'ના પાક માટે હવામાન સલાહ';render();if(!H[slug])J('/data/d/'+slug+'.json').then(x=>{{H[slug]=x.hourly;render()}}).catch(()=>{{}})}});
const J=p=>fetch(p+'?'+Math.floor(Date.now()/6e5),{{cache:'no-store'}}).then(r=>r.ok?r.json():Promise.reject(r.status));
render();
J('/data/summary.json').then(j=>{{S=j;render();J('/data/d/'+slug+'.json').then(x=>{{H[slug]=x.hourly;render()}}).catch(()=>{{}})}}).catch(()=>{{$('st').textContent='આગાહી હમણાં લોડ થઈ શકી નથી. થોડી વાર પછી ફરી પ્રયાસ કરો.'}});
</script>"""
    out = os.path.join(ROOT, "crop-advice", *([one[0]] if one else []))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, url, head, body))
