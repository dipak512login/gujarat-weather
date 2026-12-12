"""Build /crop-advice/ (પાક સલાહ): weather-based risk for every main crop of a district.

The crop list, district crop lists and risk rules are taken straight from template.html
(CROPS, DCROPS, cropRisk and the //@rules blocks), so the page and the farmer panel on
the district pages always say the same thing. The page itself reads data/summary.json
and data/imd.json in the browser, like the main page.
"""
import html
import os
import re

import news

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
.btns a{display:inline-flex;align-items:center;gap:6px}.wa{background:#25d366!important;color:#08311a!important;border-color:#1fb457!important;font-weight:700}
.dl{columns:2;font-size:16px}.dl li{break-inside:avoid}
"""


def build(arts, dists):
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    rules, crops, risk = _js(src)
    names = {k: gu for k, gu in re.findall(r"\['([a-z]+)','([^']+)','[^']+',\[", crops)}
    dcrops = dict(re.findall(r"'([a-z-]+)':'([a-z ]+)'", crops[crops.index("const DCROPS"):]))
    url = SITE + "crop-advice/"
    title = "પાક મુજબ હવામાન સલાહ: તમારા જિલ્લાના પાક માટે આગામી 3 દિવસ | ગુજરાત હવામાન"
    desc = "ગુજરાતના દરેક જિલ્લાના મુખ્ય પાક (જીરું, ઘઉં, કપાસ, મગફળી, ચણા, બટાટા, કેરી અને વધુ) માટે આગામી 3 દિવસના હવામાનનું જોખમ અને સરળ સલાહ."
    guides = [a for a in arts if a.get("kind") == "special"][:8]
    glist = "".join(f'<li><a href="/news/{a["id"]}/">{html.escape(str(a["title"]))}</a></li>' for a in guides)
    dl = "".join(
        f'<li><a href="/crop-advice/?d={s}">{html.escape(gu)}</a>: {html.escape(", ".join(names[c] for c in dcrops.get(s, "").split() if c in names))}</li>'
        for s, _, gu, *_ in dists)
    opts = "".join(f'<option value="{s}">{html.escape(gu)}</option>' for s, _, gu, *_ in dists)
    head = (f'<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">'
            f'<meta property="og:image" content="{SITE}icons/share-1200x630.png"><style>{CSS}</style>')
    body = f"""
<h1>🌾 પાક મુજબ હવામાન સલાહ</h1>
<p>તમારો જિલ્લો પસંદ કરો: આગામી 3 દિવસનું હવામાન તમારા જિલ્લાના મુખ્ય પાક પર શું અસર કરી શકે, તે અહીં એક સાથે દેખાશે. સલાહ રોજ આગાહી પ્રમાણે આપોઆપ બદલાય છે.</p>
<div class="ctl"><label for="ds"><b>જિલ્લો:</b></label><select id="ds">{opts}</select></div>
<p id="st" class="crumb">આગાહી લોડ થાય છે…</p>
<div class="cards" id="main"></div>
<details id="moreBox" hidden><summary>+ બીજા પાક (આ ઋતુના)</summary><div class="cards" id="more" style="margin-top:12px"></div></details>
<div class="btns" id="btns"></div>
<p id="imd"></p>
<p class="crumb" style="font-size:15px">⚠️ આ ફક્ત હવામાન આધારિત જાણકારી છે. કોઈ પણ દવા, ખાતર કે પગલું લેતાં પહેલાં કૃષિ વૈજ્ઞાનિક, નજીકના કૃષિ વિજ્ઞાન કેન્દ્ર (KVK) કે IMD ની કૃષિ-હવામાન સલાહ જરૂર લો.</p>
{f'<h2>ખેડૂતો માટે માર્ગદર્શિકા</h2><ul>{glist}</ul>' if glist else ''}
<h2>જિલ્લા પ્રમાણે મુખ્ય પાક</h2>
<p class="crumb">દરેક જિલ્લામાં તે જિલ્લાના મુખ્ય પાક પહેલાં બતાવીએ છીએ. યાદી અંદાજિત છે; તમારો પાક ન દેખાય તો "બીજા પાક" ખોલો.</p>
<ul class="dl">{dl}</ul>
<script>
let S=null;
{rules}
{crops}
{risk}
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]);
const st={{get:k=>{{try{{return localStorage.getItem(k)}}catch(e){{return null}}}},set:(k,v)=>{{try{{localStorage.setItem(k,v)}}catch(e){{}}}}}};
const LV=['જોખમ ઓછું','જોખમ મધ્યમ','જોખમ વધુ'];
let slug=new URLSearchParams(location.search).get('d')||st.get('gw-d')||'ahmedabad';if(!D.some(d=>d.slug===slug))slug='ahmedabad';$('ds').value=slug;
function card(c,k){{const r=cropRisk(c[0],k);return `<div class="cc l${{r.lv}}"><h3>${{esc(c[1])}} <span class="lvb">${{LV[r.lv]}}</span></h3><ul>${{r.lines.map(x=>`<li>${{esc(x)}}</li>`).join('')}}</ul></div>`}}
function render(){{const k=D.findIndex(d=>d.slug===slug),d=D[k],m=new Date().getMonth()+1,season=CROPS.filter(c=>c[3].includes(m));
 const main=(DCROPS[slug]||'').split(' ').map(x=>season.find(c=>c[0]===x)).filter(Boolean),mine=main.length?main:season,rest=season.filter(c=>!mine.includes(c));
 document.title=d.gu+'ના પાક માટે હવામાન સલાહ | ગુજરાત હવામાન';
 const link=location.origin+'/crop-advice/?d='+slug;
 $('btns').innerHTML=`<a href="/${{slug}}/">🌤️ ${{esc(d.gu)}}નું પૂરું હવામાન</a><a class="wa" href="https://wa.me/?text=${{encodeURIComponent(d.gu+'ના પાક માટે આગામી 3 દિવસની હવામાન સલાહ: '+link)}}" target="_blank" rel="noopener">{news.WA}WhatsApp પર મોકલો</a>`;
 if(!S){{$('main').innerHTML='';return}}
 $('st').textContent=`${{d.gu}} · આગામી 3 દિવસ · આ ઋતુના મુખ્ય પાક`;
 $('main').innerHTML=mine.map(c=>card(c,k)).join('');
 $('moreBox').hidden=!rest.length;$('more').innerHTML=rest.map(c=>card(c,k)).join('')}}
$('ds').addEventListener('change',e=>{{slug=e.target.value;st.set('gw-d',slug);history.replaceState(null,'','?d='+slug);render()}});
const J=p=>fetch(p+'?'+Math.floor(Date.now()/6e5),{{cache:'no-store'}}).then(r=>r.ok?r.json():Promise.reject(r.status));
render();
J('/data/summary.json').then(j=>{{S=j;render()}}).catch(()=>{{$('st').textContent='આગાહી હમણાં લોડ થઈ શકી નથી. થોડી વાર પછી ફરી પ્રયાસ કરો.'}});
J('/data/imd.json').then(j=>{{const a=j.documents&&j.documents.agromet;if(a&&a.ok)$('imd').innerHTML=`📄 સત્તાવાર પાક સલાહ: <a href="${{esc(a.url)}}" target="_blank" rel="noopener">IMD કૃષિ-હવામાન સલાહ બુલેટિન (ગુજરાત)${{a.bulletin_no?' · નં. '+esc(a.bulletin_no):''}}${{a.issued?' · '+esc(a.issued):''}} (PDF)</a>`}}).catch(()=>{{}});
</script>"""
    os.makedirs(os.path.join(ROOT, "crop-advice"), exist_ok=True)
    open(os.path.join(ROOT, "crop-advice", "index.html"), "w", encoding="utf-8").write(news.page(title, desc, url, head, body))
