"""Build /chomasu-2027/: Monsoon 2027 signals for Gujarat farmers, in simple Gujarati.

Two layers of freshness:
- weekly, automatic: Niño 3.4 from data/enso.json (scripts/fetch_enso.py, NOAA CPC weekly file) draws the chart
  and the "આ અઠવાડિયે" box, worked out from the numbers themselves;
- monthly, written: content/monsoon2027.json (meter, probabilities, factors, past years, FAQ), each claim with
  its source and date, updated after NOAA's monthly ENSO discussion and IMD's forecasts.
This is a long-range signal page, never a forecast: it shows no rain amount of its own.
"""
import html
import json
import os
from datetime import datetime, timedelta, timezone

import drawings
import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
SLUG = "chomasu-2027"
IST = timezone(timedelta(hours=5, minutes=30))
GMON = ["જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટેમ્બર", "ઑક્ટોબર", "નવેમ્બર", "ડિસેમ્બર"]


def gdate(iso):
    y, m, d = map(int, iso[:10].split("-"))
    return f"{d} {GMON[m - 1]} {y}"


CSS = """
.al{background:#fff4e0;border:2px solid #f0a020;border-radius:14px;padding:10px 14px;margin:10px 0}.al p{margin:4px 0;font-size:16px;line-height:1.5}
.up{font-size:14px;color:#5b6a60;margin:6px 0 0}
.cd{background:#fff;border:1px solid var(--line,#dfe6e1);border-radius:16px;padding:14px 16px;margin:14px 0}
.cd h2{font-size:20px;margin:0 0 8px}.cd p{font-size:17px;line-height:1.6;margin:6px 0}
.mt{text-align:center}.mt svg{width:100%;max-width:340px;height:auto}.mt .lb{font-size:21px;font-weight:700;margin:2px 0}
.btn{font:inherit;font-size:16px;padding:8px 14px;border-radius:999px;border:1px solid #1b5632;background:#fff;color:#1b5632;cursor:pointer;font-weight:700}
.btn[aria-pressed=true]{background:#1b5632;color:#fff}
.wk{background:linear-gradient(135deg,#e8f1fb,#d9e9fa);border:2px solid #2f7fd1;border-radius:16px;padding:12px 16px;margin:14px 0}
.wk .big{font-size:30px;font-weight:800;margin:2px 0;color:#0c3d73}.wk p{margin:4px 0;font-size:17px;line-height:1.55}
ul.sm{padding-left:20px;margin:6px 0}ul.sm li{font-size:17px;line-height:1.6;margin:4px 0}
.ch{position:relative}.ch svg{width:100%;height:auto;display:block;touch-action:pan-y}
.tg{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}.tg .btn{font-size:14px;padding:6px 10px}
.tip{font-size:15px;background:#f4f7f5;border-radius:10px;padding:8px 10px;margin:8px 0 0;min-height:44px}
.pr{margin:10px 0}.pr .s{font-size:15px;font-weight:700;margin:0 0 4px}.pr .bar{display:flex;height:30px;border-radius:8px;overflow:hidden;font-size:13px;font-weight:700}
.pr .bar span{display:flex;align-items:center;justify-content:center;color:#fff;min-width:0;white-space:nowrap}
.pr .el{background:#d4553a}.pr .n{background:#8a948e}.pr .la{background:#2f7fd1}
.lg{display:flex;gap:12px;flex-wrap:wrap;font-size:14px;margin:6px 0}.lg i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:4px;vertical-align:-1px}
.tl{list-style:none;padding:0;margin:8px 0;position:relative}.tl:before{content:"";position:absolute;left:11px;top:6px;bottom:6px;width:3px;background:#d8e2db}
.tl li{position:relative;padding:0 0 14px 34px}.tl li:before{content:"";position:absolute;left:4px;top:5px;width:14px;height:14px;border-radius:50%;background:#fff;border:3px solid #1b5632}
.tl li.now:before{background:#e9b61b;border-color:#b58700}.tl b{display:block;font-size:16px}.tl span{font-size:16px}.tl small{display:block;font-size:13px;color:#5b6a60}
.fc{border-radius:14px;margin:8px 0;border:1px solid var(--line,#dfe6e1);overflow:hidden}
.fc summary{cursor:pointer;list-style:none;padding:12px 14px;display:flex;flex-direction:column;gap:4px;align-items:flex-start}.fc summary::-webkit-details-marker{display:none}
.fc summary b{font-size:17px}.fc summary small{display:block;font-size:15px;color:#3c4a41;font-weight:400}
.fc .t{flex:none;font-size:13px;font-weight:800;border-radius:999px;padding:4px 10px}.fc p{margin:0;padding:0 14px 12px;font-size:16px;line-height:1.6}
.t.bad,.t.heat{background:#fde3dc;color:#8a2b14}.t.good{background:#dff0e3;color:#17552b}.t.wait{background:#eef0f2;color:#3c4a41}
.fc.bad,.fc.heat{border-left:6px solid #d4553a}.fc.good{border-left:6px solid #2e9e5b}.fc.wait{border-left:6px solid #8a948e}
.pp{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0 10px}.pc2{display:grid;grid-template-columns:1fr auto 1fr;gap:8px;align-items:center}
.pc2 div{border-radius:12px;padding:10px;text-align:center;background:#f4f7f5}.pc2 b{display:block;font-size:20px}.pc2 small{font-size:14px}
.pc2 .good{background:#dff0e3}.pc2 .bad{background:#fde3dc}.pc2 .wait{background:#eef0f2}.pc2 .ar{background:none;font-size:24px;padding:0}
details.q{border-bottom:1px solid var(--line,#dfe6e1);padding:8px 0}details.q summary{cursor:pointer;font-weight:700;font-size:17px}details.q p{font-size:16px;line-height:1.6}
.src{font-size:14px;color:#5b6a60}.src a{color:#1b5632}
.dg{display:grid;gap:12px}@media(min-width:760px){.dg{grid-template-columns:1fr 1fr}}.dg figure{margin:0;background:#f7fafd;border-radius:14px;padding:8px 10px}.dg figure p{font-size:15.5px;margin:4px 0}
.dg figcaption{display:inline-block;font-weight:800;font-size:16px;border-radius:999px;padding:3px 12px;margin:0 0 4px}.dg .lt{background:#dff0e3;color:#17552b}.dg .et{background:#fde3dc;color:#8a2b14}
.ans{background:#fff;border:3px solid #2f7fd1;border-radius:18px;padding:14px 16px;margin:14px 0}.ans h2{font-size:22px;margin:0 0 8px;color:#0c3d73}
.ans .sa{background:#e8f1fb;border-radius:12px;padding:10px 12px;font-size:18px;line-height:1.6;margin:0 0 10px}.ans h3{font-size:17px;margin:12px 0 4px}
.ans p,.ans li{font-size:17px;line-height:1.6}.ans ul{padding-left:20px;margin:4px 0}.ans .tr{display:inline-block;background:#fff4d6;border:1px solid #e9b61b;border-radius:999px;padding:3px 12px;font-weight:700;font-size:15px;margin:8px 0 4px}
.qk{display:grid;gap:10px;margin:10px 0}@media(min-width:760px){.qk{grid-template-columns:1fr 1fr}}
.qa{background:#fff;border:1px solid var(--line,#dfe6e1);border-left:6px solid #2e9e5b;border-radius:14px;padding:12px 14px}.qa h3{font-size:18px;margin:0 0 6px}
.qa .sa{font-size:17px;line-height:1.6;margin:0 0 6px;font-weight:600}.qa p{font-size:16px;line-height:1.6;margin:4px 0}
ol.mj{list-style:none;padding:0;margin:10px 0;display:grid;gap:8px}ol.mj li{background:#f2f7fd;border-left:5px solid #2f7fd1;border-radius:12px;padding:8px 12px;font-size:15.5px;line-height:1.55}
"""

JS = r"""
(function(){
const E=window.ENSO||{},M=window.MON||{},$=id=>document.getElementById(id),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const MS=['જાન્યુ','ફેબ્રુ','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઑગસ્ટ','સપ્ટે','ઑક્ટો','નવે','ડિસે'],gd=s=>{const d=new Date(s+'T12:00:00');return d.getDate()+' '+MS[d.getMonth()]};
const str=a=>a>=2?'ખૂબ મજબૂત અલ નીનો':a>=1.5?'મજબૂત અલ નીનો':a>=1?'મધ્યમ અલ નીનો':a>=0.5?'નબળો અલ નીનો':a>-0.5?'સામાન્ય (ન્યૂટ્રલ)':a>-1?'નબળી લા નીના':'લા નીના';
/* this week */
const W=E.weeks||[];
if(W.length>=2){const [d1,a1]=W[W.length-1],[,a0]=W[W.length-2],df=Math.round((a1-a0)*10)/10,pr=E.prev_record;
 const tr=df>=0.2?'ગયા અઠવાડિયા કરતાં વધ્યો':df<=-0.2?'ગયા અઠવાડિયા કરતાં ઘટ્યો':'ગયા અઠવાડિયા જેટલો જ';
 const pk0=W.reduce((m,x)=>Math.max(m,x[1]),-9),rec=pr&&a1>pr[1]&&a1>=pk0?` ${(E.first_week||'1990').slice(0,4)}થી NOAAના આ સાપ્તાહિક આંકડામાં આટલો ઊંચો આંક ક્યારેય નથી નોંધાયો (આ પહેલાંનો સૌથી ઊંચો: ${pr[1]>0?'+':''}${pr[1]}°, ${gd(pr[0])} ${pr[0].slice(0,4)}).`:'';
 const peak=W.reduce((b,x)=>x[1]>b[1]?x:b,W[0]),fall=Math.round((peak[1]-a1)*10)/10;
 const after=fall>=0.5?` ટોચ (${gd(peak[0])}: +${peak[1]}°) પછી તે ${fall}° નીચે આવ્યો છે, એટલે ઓસરવાનું શરૂ થયું હોય એવું લાગે છે.`:'';
 $('wkv').textContent=(a1>0?'+':'')+a1+'°';
 $('wkt').textContent=`${gd(d1)}ના અઠવાડિયાનો આંક: ${str(a1)}. ${tr} (${a0>0?'+':''}${a0}° → ${a1>0?'+':''}${a1}°).${rec}${after}`;
 $('wkn').textContent=`આ પરંપરાગત Niño 3.4 આંક છે (પેસિફિકનું પાણી સરેરાશ 1991-2020 કરતાં કેટલું ગરમ). NOAAનો સત્તાવાર "relative" આંક ગરમ થતી દુનિયાની અસર બાદ કરીને ગણાય છે, એટલે તે થોડો ઓછો હોય છે. સ્ત્રોત: NOAA CPC, દર સોમવારે અપડેટ.`;
}else{$('wkt').textContent='NOAAના આ અઠવાડિયાના આંકડા થોડી વારમાં આવશે.'}
/* chart */
const R=E.ref||{},S=[{k:'2026',n:'2026-27 (હાલ)',c:'#d4553a',w:4},{k:'2015',n:'2015-16',c:'#e9a23b',w:2.2},{k:'1997',n:'1997-98',c:'#7c5cd6',w:2.2}],on={'2026':1,'2015':1,'1997':1};
const box=$('chart');
function draw(){if(!box)return;const Wd=360,Hd=230,l=34,r=8,t=12,b=34,X0=0,X1=76,Y0=-2,Y1=4.2,x=v=>l+(v-X0)/(X1-X0)*(Wd-l-r),y=v=>t+(Y1-v)/(Y1-Y0)*(Hd-t-b);
 let g=`<svg viewBox="0 0 ${Wd} ${Hd}" role="img" aria-label="Niño 3.4 chart: this year against 1997 and 2015">`;
 g+=`<rect x="${x(61)}" y="${t}" width="${x(78)-x(61)}" height="${Hd-t-b}" fill="#2f7fd1" opacity=".10"/><text x="${(x(61)+x(Math.min(78,X1)))/2}" y="${t+12}" font-size="11" text-anchor="middle" fill="#0c3d73" font-weight="700">આવતું ચોમાસું</text>`;
 for(let v=-2;v<=4;v+=1){g+=`<line x1="${l}" x2="${Wd-r}" y1="${y(v)}" y2="${y(v)}" stroke="#e3e9e5"/><text x="${l-5}" y="${y(v)+4}" font-size="11" text-anchor="end" fill="#5b6a60">${v>0?'+':''}${v}°</text>`}
 g+=`<line x1="${l}" x2="${Wd-r}" y1="${y(.5)}" y2="${y(.5)}" stroke="#d4553a" stroke-dasharray="4 4" opacity=".6"/><line x1="${l}" x2="${Wd-r}" y1="${y(-.5)}" y2="${y(-.5)}" stroke="#2f7fd1" stroke-dasharray="4 4" opacity=".6"/>`;
 [['એપ્રિલ',0],['ઑગ',17.5],['ડિસે',35],['એપ્રિલ',52],['ઑગ',69.5]].forEach(([n,w])=>{g+=`<text x="${x(w)}" y="${Hd-b+15}" font-size="11" text-anchor="middle" fill="#5b6a60">${n}</text>`});
 g+=`<text x="${x(17.5)}" y="${Hd-4}" font-size="10" text-anchor="middle" fill="#5b6a60">અલ નીનોનું વર્ષ</text><text x="${x(61)}" y="${Hd-4}" font-size="10" text-anchor="middle" fill="#5b6a60">પછીનું વર્ષ</text>`;
 S.slice().reverse().forEach(s=>{const p=(R[s.k]||[]).filter(q=>q[0]<=X1);if(!on[s.k]||!p.length)return;g+=`<polyline fill="none" stroke="${s.c}" stroke-width="${s.w}" stroke-linejoin="round" points="${p.map(q=>x(q[0]).toFixed(1)+','+y(q[1]).toFixed(1)).join(' ')}"/>`;
  if(s.k==='2026'){const z=p[p.length-1];g+=`<circle cx="${x(z[0])}" cy="${y(z[1])}" r="5" fill="${s.c}"/>`}});
 g+=`<line id="cur" x1="0" x2="0" y1="${t}" y2="${Hd-b}" stroke="#16231b" stroke-width="1" opacity="0"/></svg>`;
 box.innerHTML=g;const sv=box.querySelector('svg'),cur=sv.querySelector('#cur');
 const pick=ev=>{const rc=sv.getBoundingClientRect(),cx=(ev.touches?ev.touches[0].clientX:ev.clientX)-rc.left,v=X0+(cx/rc.width*Wd-l)/(Wd-l-r)*(X1-X0),wk=Math.round(v);if(wk<0||wk>X1)return;
  cur.setAttribute('x1',x(wk));cur.setAttribute('x2',x(wk));cur.setAttribute('opacity','.5');
  const mo=new Date(2026,3,1+wk*7),lab=MS[mo.getMonth()]+(wk>=39?' (પછીનું વર્ષ)':'');
  $('tip').innerHTML=`<b>${esc(lab)}</b>: `+S.filter(s=>on[s.k]).map(s=>{const q=(R[s.k]||[]).find(q=>q[0]===wk);return `<span style="color:${s.c};font-weight:700">${esc(s.n)}</span> ${q?(q[1]>0?'+':'')+q[1]+'°':'—'}`}).join(' · ')};
 sv.addEventListener('click',pick);sv.addEventListener('touchstart',pick,{passive:true});sv.addEventListener('mousemove',pick)}
const tg=$('tg');if(tg){tg.innerHTML=S.map(s=>`<button type="button" class="btn" aria-pressed="true" data-k="${s.k}" style="border-color:${s.c}"><i style="display:inline-block;width:10px;height:10px;border-radius:50%;background:${s.c};margin-right:4px"></i>${esc(s.n)}</button>`).join('');
 tg.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;on[k]=on[k]?0:1;b.setAttribute('aria-pressed',on[k]?'true':'false');draw()})}
if((R['2026']||[]).length)draw();else if(box)box.innerHTML='<p>ચાર્ટના આંકડા થોડી વારમાં આવશે.</p>';
/* past years */
const P=M.past||[],pp=$('pp'),pc=$('pc');
function past(i){const x=P[i];if(!x)return;const sp=t=>{const k=t.indexOf(' (');return k<0?[t,'']:[t.slice(0,k),t.slice(k+2).replace(/\)$/,'')]},a=sp(x.y0_txt),b=sp(x.y1_txt);pc.innerHTML=`<div class="bad"><small>${esc(x.y0)} (અલ નીનો વર્ષ)</small><b>${esc(a[0])}</b><small>${esc(a[1])}</small></div><div class="ar">→</div><div class="${x.y1_tone}"><small>${esc(x.y1)} (પછીનું વર્ષ)</small><b>${esc(b[0])}</b><small>${esc(b[1])}</small></div>`;
 pp.querySelectorAll('button').forEach((b,j)=>b.setAttribute('aria-pressed',j===i?'true':'false'));$('ps').textContent='સ્ત્રોત: '+x.src+'. આખા ભારતનો ચોમાસાનો વરસાદ, સરેરાશ (LPA)ના ટકામાં.'}
if(pp){pp.innerHTML=P.map((x,i)=>`<button type="button" class="btn" aria-pressed="false">${esc(x.pair)}</button>`).join('');pp.addEventListener('click',e=>{const b=e.target.closest('button');if(b)past([...pp.children].indexOf(b))});past(0)}
/* meter why */
const mb=$('mb');if(mb)mb.addEventListener('click',()=>{const w=$('mw'),o=w.hidden;w.hidden=!o;mb.setAttribute('aria-expanded',o?'true':'false')});
})();
"""


def meter_svg(level):
    # semicircle in three zones: 0 bad (left), 1 mixed, 2 good (right); needle at the middle of the zone
    import math
    cx, cy, r = 170, 150, 120

    def arc(a0, a1, col):
        p0 = (cx + r * math.cos(math.pi * (1 - a0)), cy - r * math.sin(math.pi * (1 - a0)))
        p1 = (cx + r * math.cos(math.pi * (1 - a1)), cy - r * math.sin(math.pi * (1 - a1)))
        return f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}" stroke="{col}" stroke-width="34" fill="none"/>'
    a = (level + 0.5) / 3
    nx, ny = cx + (r - 30) * math.cos(math.pi * (1 - a)), cy - (r - 30) * math.sin(math.pi * (1 - a))
    return (f'<svg viewBox="0 0 340 175" role="img" aria-label="ચોમાસું મીટર">'
            + arc(0, 1 / 3 - .005, "#e9846a") + arc(1 / 3 + .005, 2 / 3 - .005, "#c9cfcb") + arc(2 / 3 + .005, 1, "#7cc290")
            + '<text x="52" y="170" font-size="14" text-anchor="middle" fill="#8a2b14" font-weight="700">નબળું</text>'
              '<text x="170" y="20" font-size="14" text-anchor="middle" fill="#3c4a41" font-weight="700">મિશ્ર</text>'
              '<text x="288" y="170" font-size="14" text-anchor="middle" fill="#17552b" font-weight="700">સારું</text>'
            + f'<line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="#16231b" stroke-width="6" stroke-linecap="round"/>'
            + f'<circle cx="{cx}" cy="{cy}" r="10" fill="#16231b"/></svg>')


def build():
    try:
        M = json.load(open(os.path.join(ROOT, "content", "monsoon2027.json"), encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return
    try:
        E = json.load(open(os.path.join(ROOT, "data", "enso.json"), encoding="utf-8"))
        if not E.get("ok"):
            E = {}
    except Exception:  # noqa: BLE001
        E = {}
    e = html.escape
    wk_date = (E.get("weeks") or [[None]])[-1][0]
    last = max([d for d in (M["analysis_date"], wk_date) if d])
    title = "ચોમાસું 2027 કેવું રહેશે? ગુજરાતમાં ચોમાસું ક્યારે બેસશે, વરસાદના સંકેતો (Monsoon 2027)"
    desc = ("2027નું ચોમાસું કેવું રહેશે અને ગુજરાતમાં ક્યારે બેસશે? અલ નીનો, લા નીના, IMDની તારીખો અને વાવણી લાયક વરસાદના સીધા જવાબ, સરળ ગુજરાતીમાં. "
            f"દર અઠવાડિયે નવા આંકડા. અપડેટ: {gdate(last)}.")
    url = SITE + SLUG + "/"
    MA = M.get("main") or {}
    QK = M.get("quick") or []
    faq = M.get("faq") or []
    faq_ld = ([(MA["q"], MA["short"] + " " + MA["gujarat"])] if MA else []) + [(x["q"], x["a"] + " " + x["more"]) for x in QK] + faq
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": title, "inLanguage": "gu", "description": desc,
           "datePublished": "2026-12-27", "dateModified": last, "mainEntityOfPage": url,
           "author": {"@type": "Organization", "name": "ગુજરાત હવામાન", "url": SITE},
           "publisher": {"@type": "Organization", "name": "ગુજરાત હવામાન", "url": SITE,
                         "logo": {"@type": "ImageObject", "url": SITE + "icons/favicon-192.png"}},
           "image": SITE + "icons/share-1200x630.png"},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_ld]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
              {"@type": "ListItem", "position": 2, "name": "ચોમાસું 2027", "item": url}]}]
    head = (f'<meta property="og:type" content="article"><meta property="og:title" content="{e(title)}">'
            f'<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}icons/share-1200x630.png">'
            f'<meta property="article:modified_time" content="{last}">'
            + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
            + f"<style>{CSS}</style>")
    m = M["meter"]
    pr = M["probs"]
    bars = "".join(
        f'<div class="pr"><p class="s">{e(r["season"])}</p><div class="bar">'
        + "".join(f'<span class="{c}" style="width:{v}%">{str(v) + "%" if v >= 9 else ""}</span>' for c, v in (("el", r["el"]), ("n", r["n"]), ("la", r["la"])) if v > 0)
        + "</div></div>" for r in pr["rows"])
    tl = "".join(f'<li class="{"now" if x.get("state") == "now" else ""}"><b>{e(x["when"])}{" · હમણાં" if x.get("state") == "now" else ""}</b>'
                 f'<span>{e(x["what"])}</span><small>{e(x["src"])}</small></li>' for x in M["timeline"])
    tone = {"bad": "ચોમાસા માટે નબળું", "good": "ચોમાસા માટે સારું", "wait": "રાહ જુઓ", "heat": "ગરમીનું જોખમ"}
    fac = "".join(f'<details class="fc {x["tone"]}"><summary><span class="t {x["tone"]}">{tone[x["tone"]]}</span><span><b>{e(x["name"])}</b>'
                  f'<small>{e(x["short"])}</small></span></summary><p>{e(x["long"])}</p></details>' for x in M["factors"])
    summ = "".join(f"<li>{e(s)}</li>" for s in M["summary"])
    main_html = ""
    if MA:
        main_html = (f'<div class="ans" id="kevu"><h2>🌧️ {e(MA["q"])}</h2><p class="sa"><b>ટૂંકો જવાબ:</b> {e(MA["short"])}</p>'
                     f'<h3>📍 અત્યારે શું સ્થિતિ છે</h3><ul>{summ}</ul>'
                     f'<h3>🗺️ ગુજરાત માટે તેનો અર્થ</h3><p>{e(MA["gujarat"])}</p>'
                     f'<h3>👨‍🌾 ખેડૂતો અત્યારે શું કરે</h3><p>{e(M["farmer"][0])} <a href="#khedut">ખેડૂત માટેની બધી સલાહ નીચે →</a></p>'
                     f'<h3>📅 ક્યારે પાકી ખબર પડશે</h3><ul>{"".join(f"<li>{e(w)}</li>" for w in MA["when"])}</ul>'
                     f'<p class="tr">ભરોસો: 🟡 {e(MA["trust"])}</p>'
                     f'<p class="src">સ્રોત: {e(MA["src"])} · છેલ્લે અપડેટ: {e(gdate(last))}. આ પેજ દરેક નવી સત્તાવાર આગાહી પછી અપડેટ થાય છે.</p></div>')
    qk_html = "".join(
        f'<div class="qa"><h3>❓ {e(x["q"])}</h3><p class="sa">{e(x["a"])}</p><p>{e(x["more"])}</p>'
        + (f'<p><a href="{e(x["link"][0])}">{e(x["link"][1])}</a></p>' if x.get("link") else "")
        + f'<p class="src">સ્રોત: {e(x["src"])}</p></div>' for x in QK)
    if qk_html:
        qk_html = f'<div class="cd" id="jawab"><h2>⚡ ચોમાસા 2027ના ઝડપી જવાબો</h2><div class="qk">{qk_html}</div></div>'
    farm = "".join(f"<li>{e(s)}</li>" for s in M["farmer"])
    faq_html = "".join(f'<details class="q"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    srcs = "".join(f'<li><a href="{e(u)}" rel="noopener">{e(n)}</a></li>' for n, u in M["sources"])
    data = json.dumps({"weeks": (E.get("weeks") or [])[-12:], "ref": E.get("ref") or {}, "prev_record": E.get("prev_record"),
                       "first_week": E.get("first_week")}, ensure_ascii=False, separators=(",", ":"))
    body = f"""
<h1>🌧️ ચોમાસું 2027 કેવું રહેશે? ગુજરાતમાં ચોમાસું ક્યારે બેસશે</h1>

<div class="cd mt"><h2>ચોમાસું મીટર</h2>{meter_svg(m['level'])}<p class="lb">{e(m['label'])}</p>
<button type="button" class="btn" id="mb" aria-expanded="false">કેમ? જુઓ</button><p id="mw" hidden>{e(m['why'])}</p></div>
{main_html}
<div class="al"><p><b>⚠️ આ આગાહી નથી, લાંબા ગાળાનો સંકેત છે.</b> ચોમાસાની સત્તાવાર આગાહી IMD એપ્રિલ 2027માં આપશે. અહીં બતાવેલા સંકેત દર અઠવાડિયે બદલાઈ શકે છે.</p>
<p class="up">અલ નીનો આંકડા: {e(gdate(wk_date)) if wk_date else '—'} · વિશ્લેષણ: {e(gdate(M['analysis_date']))} · આગામી મોટું અપડેટ: {e(gdate(M['next_big_update']))}</p></div>
{qk_html}


<div class="wk"><p><b>📅 આ અઠવાડિયે: અલ નીનો કેટલો મજબૂત?</b></p><p class="big" id="wkv">—</p><p id="wkt"></p><p class="up" id="wkn"></p></div>


<div class="cd" id="samjo"><h2>📚 સમજો: અલ નીનો અને લા નીના એટલે શું?</h2>
<p>ભારતથી હજારો કિમી દૂર, <b>પેસિફિક મહાસાગર</b>માં દરિયાનું પાણી ક્યારેક વધુ ગરમ, ક્યારેક વધુ ઠંડું થાય છે. તેનાથી દુનિયાના પવન અને વરસાદ બદલાય છે, અને આપણું ચોમાસું પણ.</p>
<div class="dg"><figure><figcaption class="lt">🌧️ લા નીના</figcaption>{drawings.enso("la")}
<p>પૂર્વથી પશ્ચિમ તરફના પવન <b>જોરદાર</b> ફૂંકાય છે. ગરમ પાણી અને વરસાદનાં વાદળ <b>એશિયા તરફ</b> ભેગાં થાય છે. ભારતમાં ચોમાસું <b>સામાન્ય રીતે સારું</b> રહે છે.</p></figure>
<figure><figcaption class="et">☀️ અલ નીનો</figcaption>{drawings.enso("el")}
<p>આ પવન <b>નબળા</b> પડે છે, એટલે ગરમ પાણી અને વરસાદ પેસિફિકના <b>પૂર્વ તરફ</b> ખસી જાય છે. ભારતમાં ચોમાસું <b>નબળું પડી શકે</b>, પણ દર વખતે એવું થતું નથી.</p></figure></div>
<p class="up">બંને ન હોય ત્યારે સ્થિતિ <b>સામાન્ય (ન્યૂટ્રલ)</b> કહેવાય. ચોમાસા પર હિંદ મહાસાગરનું તાપમાન (IOD) અને બીજાં પરિબળ પણ અસર કરે છે. ચિત્રો સમજ માટે છે, માપ પ્રમાણે નથી.</p></div>

<div class="cd" id="aagman"><h2>🧭 ચોમાસું ભારત અને ગુજરાત સુધી કેવી રીતે પહોંચે છે?</h2>
<figure style="margin:0">{drawings.monsoon_map()}</figure>
<ol class="mj">
<li><b>☀️ જમીન તપે:</b> મે-જૂનમાં ભારતની જમીન દરિયા કરતાં ઘણી વધુ ગરમ થાય છે, એટલે જમીન પર હવાનું દબાણ હળવું થાય છે.</li>
<li><b>🌬️ દરિયાનો ભેજવાળો પવન ખેંચાય:</b> હિંદ મહાસાગર પરથી નૈઋત્ય (દક્ષિણ-પશ્ચિમ) દિશાનો ભેજવાળો પવન ભારત તરફ આવે છે. એટલે તેને <b>નૈઋત્યનું ચોમાસું</b> કહે છે.</li>
<li><b>🌴 પહેલાં કેરળ, 1 જૂન:</b> ત્યાંથી ચોમાસું બે શાખામાં આગળ વધે છે: <b>અરબી સમુદ્રની</b> અને <b>બંગાળની ખાડીની</b>.</li>
<li><b>🌊 ગુજરાતમાં અરબી સમુદ્રની શાખા:</b> પશ્ચિમ કિનારે ઉપર ચઢતાં મુંબઈ (11 જૂન), પછી દક્ષિણ ગુજરાત: સુરત (19 જૂન), પછી અમદાવાદ (21 જૂન). કચ્છમાં સૌથી છેલ્લે: ભુજ (30 જૂન).</li>
<li><b>🇮🇳 8 જુલાઈ સુધીમાં આખો દેશ:</b> છેક ઉત્તર-પશ્ચિમ ભારત સુધી ચોમાસું પહોંચી જાય છે.</li></ol>
<p class="up">આ <b>સામાન્ય (સરેરાશ) તારીખો</b> છે; દર વર્ષે ચોમાસું થોડા દિવસ વહેલું કે મોડું આવે છે. સ્ત્રોત: <a href="https://mausam.imd.gov.in/backend/assets/press_release_pdf/IMD_Press_release_new_onset_and_withdrawal_dates%28Final%29.pdf" rel="noopener">IMD, ચોમાસાના આગમનની નવી સામાન્ય તારીખો (1961-2019ના આધારે, 2020)</a>. નકશો સમજ માટે છે, સત્તાવાર નકશો નથી.</p></div>

<div class="cd"><h2>📈 આ વર્ષનો અલ નીનો અને 1997, 2015ના મોટા અલ નીનો</h2>
<p>લાઇન જેટલી ઊંચી, તેટલો અલ નીનો મજબૂત. લાલ ડેશવાળી લાઇન (+0.5°) ઉપર એટલે અલ નીનો, વાદળી લાઇન (−0.5°) નીચે એટલે લા નીના. વાદળી પટ્ટો = આવતું ચોમાસું. ચાર્ટ પર દબાવો: તે મહિનાના આંક.</p>
<div class="tg" id="tg"></div><div class="ch" id="chart"></div><p class="tip" id="tip">ચાર્ટ પર આંગળી મૂકો.</p>
<p class="up">1997 અને 2015ની લાઇન બતાવે છે કે મોટો અલ નીનો પછીના ચોમાસા સુધીમાં કેટલો ઝડપથી ઓસરી ગયો હતો. સ્ત્રોત: NOAA CPC સાપ્તાહિક Niño 3.4.</p></div>

<div class="cd"><h2>🎲 ચોમાસા સુધી કઈ સ્થિતિની કેટલી શક્યતા?</h2>
<div class="lg"><span><i style="background:#d4553a"></i>અલ નીનો</span><span><i style="background:#8a948e"></i>સામાન્ય</span><span><i style="background:#2f7fd1"></i>લા નીના</span></div>
{bars}<p class="up">સ્ત્રોત: {e(pr['source'])}. ચોમાસા (જૂન-સપ્ટેમ્બર) માટે લા નીના સામાન્ય રીતે સારી અને અલ નીનો નબળી ગણાય.</p></div>

<div class="cd"><h2>🗓️ હવે શું થશે: જૂન સુધીનો સમયપત્રક</h2><ul class="tl">{tl}</ul></div>

<div class="cd"><h2>🔍 ચોમાસાને અસર કરતાં પરિબળો</h2><p>દરેક પર દબાવો: વિગત.</p>{fac}</div>

<div class="cd"><h2>⏪ ભૂતકાળમાં મોટા અલ નીનો પછી શું થયું?</h2><div class="pp" id="pp"></div><div class="pc2" id="pc"></div><p class="up" id="ps"></p>
<p>ત્રણેય મોટા અલ નીનો પછીના વર્ષે ભારતમાં ચોમાસું સામાન્ય કે સામાન્યથી સારું રહ્યું. પણ ત્રણ જ ઉદાહરણ છે, અને દરેક વર્ષે બીજાં પરિબળ (IOD, ચોમાસાનું આગમન) પણ અલગ હતાં.</p></div>

<div class="cd" id="khedut" style="border:2px solid #2e9e5b"><h2>👨‍🌾 ખેડૂત માટે અત્યારે શું?</h2><ul class="sm">{farm}</ul></div>

<div class="cd"><h2>🌾 દેશી વરતારો</h2><p>કાતરા, હોળીની ઝાળ અને અખાત્રીજના પવન પરથી વડીલો કેવો વરતારો કાઢે છે? કાતરા જોયા હોય તો તારીખ નાખો અને 195 દિવસના નિયમ મુજબ વરસાદની તારીખ જુઓ: <a href="/desi-vartaro/">દેશી વરતારો કેલ્ક્યુલેટર →</a></p></div>

<div class="cd"><h2>સામાન્ય પ્રશ્નો</h2>{faq_html}</div>

<div class="cd"><h2>સ્ત્રોત અને પદ્ધતિ</h2><p class="src">આ પેજ ગુજરાત હવામાન (gujarathavaman.in) તૈયાર કરે છે, જે સરકારી સંસ્થા નથી. દરેક આંકડો તેના સ્ત્રોત અને તારીખ સાથે છે; અમે પોતાનો કોઈ વરસાદનો આંકડો કે ટકાવારી આપતા નથી.</p><ul class="src">{srcs}</ul></div>
<script>window.ENSO={data};window.MON={json.dumps({"past": M["past"]}, ensure_ascii=False)};</script>
<script>{JS}</script>
"""
    out = os.path.join(ROOT, SLUG)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, url, head, body))
