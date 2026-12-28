"""Build /desi-vartaro/: Gujarat's traditional rain signs (દેશી વરતારો) with a કાતરા calculator, in simple Gujarati.

Everything date-related is worked out from astronomy at build time with scripts/panchang.py (PyEphem, Lahiri),
so nothing is typed in by hand: the Gujarati date of every day, the 195-day કાતરા table, the Sun's monsoon
nakshatra entry dates, and the Holi / Akhatrij dates (from data/panchang.json).
The folk readings (કાતરાનું ફળ, હોળીની ઝાળ, ટીટોડી ...) are shown as folk belief, never as a forecast.
The નક્ષત્રનું વાહન is left out on purpose: panchangs differ on it, and a wrong one would mislead.
"""
import html
import json
import os
from datetime import date, datetime, timedelta

import ephem

import news
import panchang as P

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
SLUG = "desi-vartaro"
GMON = ["જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટેમ્બર", "ઑક્ટોબર", "નવેમ્બર", "ડિસેમ્બર"]
VAAR = ["સોમવાર", "મંગળવાર", "બુધવાર", "ગુરુવાર", "શુક્રવાર", "શનિવાર", "રવિવાર"]
KATARA = ["માગશર", "પોષ", "મહા", "ફાગણ", "ચૈત્ર"]
# What the tradition says about rain from each month's કાતરા (the time is worked out below, not typed in)
KATARA_FAL = {
    "માગશર": "ચોમાસાની શરૂઆતનો, વાવણીના વરસાદનો સમય.",
    "પોષ": "ચોમાસાની સમયસર શરૂઆત અને વાવણી લાયક સારો વરસાદ.",
    "મહા": "પાકના વિકાસ માટેનો મહત્વનો વરસાદ. પરંપરા મુજબ મહામાં માવઠું કે ઝાકળ વધુ પડે તો 'ગર્ભ ધોવાઈ જાય' અને ચોમાસામાં ખેંચ આવે.",
    "ફાગણ": "પાછોતરો વરસાદ; તળાવ, કૂવા ભરાય તેવા વરસાદનો સંકેત.",
    "ચૈત્ર": "મોડો પાછોતરો વરસાદ, કે શિયાળાની શરૂઆતમાં માવઠાની શક્યતા.",
}
SMON = ["જાન્યુ", "ફેબ્રુ", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગ", "સપ્ટે", "ઑક્ટો", "નવે", "ડિસે"]
NCOL = ["#8fbbe8", "#5c9fe0", "#2f7fd1", "#1f63b0", "#174d8c", "#2a6f9e", "#3d8a8a", "#5b9a6a"]
KCOL = {"માગશર": "#4f6fd0", "પોષ": "#1f8ea3", "મહા": "#2e9e5b", "ફાગણ": "#d9701f", "ચૈત્ર": "#b8456f"}
MONSOON_NAK = list(range(3, 15))  # રોહિણી ... સ્વાતિ
DIRS = [  # (key, label, folk reading, tone, grid area)
    ("w", "પશ્ચિમ (આથમણી)", "સૌથી સારો સંકેત ગણાય: ચોમાસું સમયસર, સારો અને બધે વરસાદ, મબલખ પાક (સુકાળ).", "good", "w"),
    ("nw", "વાયવ્ય (ઉત્તર-પશ્ચિમ)", "સારો અને નિયમિત વરસાદ; વાવણી સમયસર થાય.", "good", "nw"),
    ("s", "દક્ષિણ (દખણાદી)", "મધ્યમ અને અનિયમિત વરસાદ: ક્યાંક વધુ, ક્યાંક ઓછો; પાછોતરા વરસાદની શક્યતા વધુ.", "mid", "s"),
    ("e", "પૂર્વ (ઉગમણી)", "ચિંતાનો સંકેત ગણાય: વરસાદ ખેંચાય, દુષ્કાળ જેવી સ્થિતિ કે પાકમાં જીવાત-રોગ.", "bad", "e"),
    ("n", "ઉત્તર (ઓતરાદી)", "વાવાઝોડું કે અતિવૃષ્ટિ: ભારે પવન સાથે વરસાદ કે કમોસમી આફત.", "bad", "n"),
    ("up", "સીધી ઉપર", "આકરો ઉનાળો અને અનિશ્ચિત ચોમાસું; અચાનક ભારે વરસાદની શક્યતા.", "mid", "c"),
]


def gdate(d, year=True, vaar=False):
    s = f"{d.day} {GMON[d.month - 1]}" + (f" {d.year}" if year else "")
    return s + (f" ({VAAR[d.weekday()]})" if vaar else "")


def tithi_name(t):
    paksha = "સુદ" if t < 15 else "વદ"
    k = t % 15
    return f"{paksha} {'પૂનમ' if t == 14 else 'અમાસ' if t == 29 else P.TITHI[k]}"


def guj(row):
    return f"{row[1]} {tithi_name(row[2])}" if row else ""


def days_table(start, end):
    """[(date, month label, tithi 0-29, sun nakshatra 0-26)] for each day, at Ahmedabad sunrise (udaya tithi)."""
    cache, out, d = {}, [], start
    while d <= end:
        sr, _ = P.sun_times(d)
        nm = float(ephem.previous_new_moon(sr))
        if nm not in cache:
            m, adhik = P.month_of(sr)
            cache[nm] = ("અધિક " if adhik else "") + m
        out.append((d, cache[nm], P.tithi_at(sr), int(P.pos(sr)[2] // P.SEG)))
        d += timedelta(days=1)
    return out


def nak_entries(year):
    f = lambda t: P.pos(t)[2]
    st, out = ephem.Date(f"{year}/5/1"), []
    for k in MONSOON_NAK + [15]:
        c = P.crossing(f, st, 1.0, k * P.SEG, span=40)
        out.append((k, P.ist(c)))
        st = c
    return out


CSS = """
.al{background:#fff4e0;border:2px solid #f0a020;border-radius:14px;padding:10px 14px;margin:10px 0}.al p{margin:4px 0;font-size:16px;line-height:1.5}
.cd{background:#fff;border:1px solid var(--line,#dfe6e1);border-radius:16px;padding:14px 16px;margin:14px 0}
.cd h2{font-size:20px;margin:0 0 8px}.cd h3{font-size:18px;margin:12px 0 4px}.cd p{font-size:17px;line-height:1.6;margin:6px 0}
.calc{border:2px solid #1b5632;background:linear-gradient(135deg,#f1f8f2,#e3f1e6)}
.calc label{display:block;font-size:17px;font-weight:700;margin:10px 0 4px}
.calc input[type=date]{font:inherit;font-size:18px;padding:8px 10px;border-radius:10px;border:1px solid #1b5632;background:#fff;max-width:100%}
.vb{font:inherit;font-size:16px;padding:9px 14px;border-radius:999px;border:2px solid #1b5632;background:#fff;color:#1b5632;cursor:pointer;font-weight:700;margin:3px 2px;line-height:1.2}
.vb[aria-pressed=true]{background:#1b5632;color:#fff}
.cmp{position:relative;width:min(100%,330px);aspect-ratio:1;margin:10px auto 4px;display:grid;grid-template:repeat(3,1fr)/repeat(3,1fr);gap:6px;
 grid-template-areas:"nw n ne" "w c e" "sw s se";background:radial-gradient(circle,#fff7e6 0 34%,#ffe7c2 35% 64%,transparent 65%);border-radius:50%}
.cmp:before{content:"";position:absolute;inset:6%;border:2px dashed #e0b77a;border-radius:50%;pointer-events:none}
.cmp button{position:relative;z-index:1;font:inherit;border:2px solid #c9621a;background:#fff;color:#7a3a0b;border-radius:16px;cursor:pointer;font-weight:800;font-size:15px;line-height:1.15;
 display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:4px;box-shadow:0 3px 0 #e0a36a;transition:transform .15s}
.cmp button i{font-style:normal;font-size:22px}.cmp button small{font-size:12px;font-weight:700;color:#9a5a26}
.cmp button:active{transform:translateY(2px);box-shadow:0 1px 0 #e0a36a}
.cmp button[aria-pressed=true]{background:#c9621a;color:#fff;border-color:#8f3f08}.cmp button[aria-pressed=true] small{color:#ffe7c2}
.cmp.wait button{animation:pl 1.6s ease-in-out infinite}@keyframes pl{0%,100%{box-shadow:0 3px 0 #e0a36a,0 0 0 0 #f0a02066}50%{box-shadow:0 3px 0 #e0a36a,0 0 0 7px #f0a02000}}
@media(prefers-reduced-motion:reduce){.cmp.wait button{animation:none}}
.cmp .mid{grid-area:c;display:flex;align-items:center;justify-content:center;font-size:44px;z-index:1}
.tap{text-align:center;font-weight:800;color:#b3540d;font-size:17px;margin:8px 0 0}
.res.good{border:2px solid #2e9e5b;background:#effaf2}.res.mid{border:2px solid #e9b61b;background:#fffaea}.res.bad{border:2px solid #d4553a;background:#fdf0ec}
.res .tg{display:inline-block;font-size:14px;font-weight:800;border-radius:999px;padding:3px 10px;margin-bottom:4px}
.res.good .tg{background:#dff0e3;color:#17552b}.res.mid .tg{background:#fdf1c9;color:#7a5a00}.res.bad .tg{background:#fde3dc;color:#8a2b14}
.hcd{background:linear-gradient(160deg,#fff3e0,#ffe3c2);border:2px solid #f0a020}
.when{display:inline-block;background:#fff;border:1px solid #f0a020;border-radius:999px;padding:5px 12px;font-size:15px;margin:4px 0}
.res{background:#fff;border-radius:14px;padding:12px 14px;margin:12px 0 4px;border:1px solid #cfe0d4}
.res .big{font-size:26px;font-weight:800;color:#0c3d73;margin:2px 0}.res p{margin:4px 0;font-size:17px;line-height:1.55}
.res .note{font-size:15px;color:#8a4b00}.res .fal{background:#f4f7f5;border-radius:10px;padding:8px 10px}
.wa{display:inline-block;margin-top:8px;background:#25d366;color:#fff!important;font-weight:700;border-radius:999px;padding:9px 16px;text-decoration:none;font-size:16px}
table.t{width:100%;border-collapse:collapse;font-size:16px;margin:6px 0}table.t th,table.t td{border-bottom:1px solid #e3e9e5;padding:8px 6px;text-align:left;vertical-align:top;line-height:1.45}
table.t th{background:#1b5632;color:#fff;font-size:15px}table.t small{color:#5b6a60;display:block;font-size:14px}table.t tr.now td{background:#fff6d6}
.nw{background:linear-gradient(135deg,#e8f1fb,#d9e9fa);border:2px solid #2f7fd1;border-radius:16px;padding:12px 16px;margin:14px 0}
.nw .big{font-size:26px;font-weight:800;color:#0c3d73;margin:2px 0}.nw p{margin:4px 0;font-size:17px}
.dirs{display:flex;flex-wrap:wrap;gap:4px;margin:6px 0}
ul.sm{padding-left:20px;margin:6px 0}ul.sm li{font-size:17px;line-height:1.6;margin:4px 0}
.sci{background:#ecf8f1;border-left:5px solid #2e9e5b;border-radius:10px;padding:10px 14px;margin:10px 0}.sci p{font-size:16px}
details.q{border-bottom:1px solid var(--line,#dfe6e1);padding:8px 0}details.q summary{cursor:pointer;font-weight:700;font-size:17px}details.q p{font-size:16px;line-height:1.6}
.src{font-size:14px;color:#5b6a60}.src a{color:#1b5632}
.ncd{display:flex;align-items:center;gap:12px;background:linear-gradient(135deg,#1f63b0,#2f7fd1);color:#fff;border-radius:16px;padding:12px 16px;margin:10px 0}
.ncd span{font-size:34px}.ncd small{display:block;font-size:14px;opacity:.9}.ncd b{font-size:21px;line-height:1.3}
ol.nql{list-style:none;padding:0;margin:10px 0;position:relative}ol.nql:before{content:"";position:absolute;left:31px;top:20px;bottom:20px;width:4px;border-radius:2px;background:linear-gradient(#8fbbe8,#1f63b0,#5b9a6a)}
.nq{display:flex;gap:12px;margin:0 0 10px;position:relative}
.nq .nd{flex:none;width:66px;height:66px;border-radius:18px;background:var(--c);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 0 0 4px #fff;z-index:1}
.nq .nd b{font-size:26px;line-height:1}.nq .nd small{font-size:13px;font-weight:700}
.nq .nb{flex:1;background:#f5f9fe;border:1px solid #d6e5f6;border-left:5px solid var(--c);border-radius:14px;padding:8px 12px;min-width:0}
.nq .nt{display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:wrap}.nq .nt b{font-size:19px;color:#0c3d73}
.nq .nx{font-size:13px;font-weight:800;border-radius:999px;padding:3px 10px;background:#e3eefb;color:#1f63b0;white-space:nowrap}
.nq p{margin:3px 0 0!important;font-size:15px!important;line-height:1.45!important;color:#3c4a41}.nq .nu{color:#5b6a60;font-size:14px!important}
.nq.on .nb{background:#fff6d6;border-color:#e9b61b}.nq.on .nx{background:#ffe066;color:#4a3500}.nq.nn .nx{background:#1f63b0;color:#fff}
.kms{display:grid;gap:12px;margin-top:10px}@media(min-width:760px){.kms{grid-template-columns:1fr 1fr}}
.km{border-radius:16px;border:2px solid var(--c);background:#fff;overflow:hidden;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.km .kh{background:var(--c);color:#fff;padding:8px 14px;display:flex;justify-content:space-between;align-items:center;gap:6px;font-size:18px}
.km .kt{background:#ffe066;color:#4a3500;border-radius:999px;padding:3px 10px;font-size:13px;font-weight:800;white-space:nowrap}
.km .kf{display:grid;grid-template-columns:1fr auto 1.25fr;align-items:stretch;gap:6px;padding:12px 12px 4px}
.km .ka,.km .kb{border-radius:12px;padding:8px 10px;display:flex;flex-direction:column;gap:2px}
.km .ka{background:#f1f4f8}.km .kb{background:linear-gradient(135deg,#e6f1fd,#d3e7fb)}
.km .ka small,.km .kb small{font-size:13px;color:#4d5d53;line-height:1.35}.km .ka b,.km .kb b{font-size:18px;line-height:1.25;color:#16231b}.km .kb b{color:#0c3d73}
.km .kar{display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--c);font-weight:800;text-align:center}
.km .kar span{font-size:26px;line-height:1}.km .kar small{font-size:12px;line-height:1.2}
.km .kl{margin:6px 12px 12px!important;font-size:16px!important;background:#fafbf7;border-radius:10px;padding:8px 10px;line-height:1.5}
.km.on{box-shadow:0 0 0 4px #ffe06699,0 4px 14px rgba(0,0,0,.12)}
.up{font-size:14px;color:#5b6a60;margin:6px 0 0}
"""

JS = r"""
(function(){
const V=window.VAR,$=id=>document.getElementById(id),DAY=864e5;
const GM=['જાન્યુઆરી','ફેબ્રુઆરી','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઑગસ્ટ','સપ્ટેમ્બર','ઑક્ટોબર','નવેમ્બર','ડિસેમ્બર'];
const TI=['પડવો','બીજ','ત્રીજ','ચોથ','પાંચમ','છઠ','સાતમ','આઠમ','નોમ','દશમ','અગિયારસ','બારસ','તેરસ','ચૌદસ'];
const t0=Date.UTC(...V.start.split('-').map((x,i)=>i==1?x-1:+x));
const iso=ms=>new Date(ms).toISOString().slice(0,10);
const idx=s=>Math.round((Date.UTC(...s.split('-').map((x,i)=>i==1?x-1:+x))-t0)/DAY);
const gd=ms=>{const d=new Date(ms);return d.getUTCDate()+' '+GM[d.getUTCMonth()]+' '+d.getUTCFullYear()};
const tn=t=>(t<15?'સુદ ':'વદ ')+(t==14?'પૂનમ':t==29?'અમાસ':TI[t%15]);
const lab=i=>{const r=V.d[i];return r?V.months[r[0]]+' '+tn(r[1]):''};
const nak=i=>{const r=V.d[i];return r?V.nak[r[2]]:''};
const today=new Date(),tIso=today.getFullYear()+'-'+String(today.getMonth()+1).padStart(2,'0')+'-'+String(today.getDate()).padStart(2,'0'),ti=idx(tIso);
/* current sun nakshatra */
if(V.d[ti]){const n=V.d[ti][2];let j=ti;while(V.d[j]&&V.d[j][2]===n)j++;
 $('nk').textContent=V.nak[n];$('nkt').textContent='આજે '+lab(ti)+'. સૂર્ય '+V.nak[n]+' નક્ષત્રમાં છે'+(V.d[j]?'; '+gd(t0+j*DAY)+'થી '+V.nak[V.d[j][2]]+' નક્ષત્ર બેસશે.':'.');}
{const L=[...document.querySelectorAll('.nq')],cur=L.find(x=>tIso>=x.dataset.from&&tIso<x.dataset.to),nxt=L.find(x=>x.dataset.from>tIso),cd=$('ncd');
 const dd=s=>Math.round((Date.UTC(...s.split('-').map((x,i)=>i==1?x-1:+x))-Date.UTC(today.getFullYear(),today.getMonth(),today.getDate()))/DAY);
 if(cur){cur.classList.add('on');const t=cur.querySelector('.nx');t.textContent='☔ હમણાં ચાલે છે';t.hidden=false}
 if(nxt){const t=nxt.querySelector('.nx'),n=dd(nxt.dataset.from);t.textContent=n+' દિવસ પછી';t.hidden=false;nxt.classList.add('nn');
  cd.innerHTML=`<span>⏳</span><div><small>${cur?'હવે પછીનું નક્ષત્ર':'ચોમાસાનું પહેલું નક્ષત્ર'}</small><b>${nxt.dataset.n} બેસવામાં ${n} દિવસ</b></div>`}
 else if(cur){cd.innerHTML=`<span>☔</span><div><small>અત્યારે</small><b>${cur.dataset.n} નક્ષત્ર ચાલે છે</b></div>`}else cd.hidden=true}
document.querySelectorAll('.km[data-from]').forEach(k=>{if(tIso>=k.dataset.from&&tIso<k.dataset.to){k.classList.add('on');k.querySelector('.kt').hidden=false}});
/* katara calculator */
const inp=$('kd'),out=$('kr');let q='';
inp.min=V.start;inp.max=iso(t0+(V.d.length-1-195)*DAY);
inp.value=(ti>=0&&ti<=V.d.length-1-195)?tIso:inp.min;
function calc(){const i=idx(inp.value);if(!(i>=0&&i+195<V.d.length)){out.innerHTML='<p>આ પેજમાં '+gd(t0)+' થી '+gd(t0+(V.d.length-1-195)*DAY)+' સુધીની તારીખ પસંદ કરી શકાય.</p>';return}
 const j=i+195,m=V.months[V.d[i][0]].replace('અધિક ',''),inS=V.season.includes(m);
 const qtxt=q==='dark'?'ઘાટા, લાલાશ કે સોનેરી ઝાંયવાળા કાતરા: પરંપરા મુજબ સારા વરસાદ અને સુકાળનો સંકેત.':q==='thin'?'આછા, તૂટક કે વિખરાયેલા કાતરા: પરંપરા મુજબ ઓછા વરસાદ કે ખેંચનો સંકેત.':'';
 const lt=$('kl').checked?' કાતરા વખતે વીજળી થઈ હોય તો ગર્ભ મજબૂત ગણાય: ગાજવીજ સાથે સારો વરસાદ.':'';
 out.innerHTML=`<p>તમે કાતરા જોયા: <b>${gd(t0+i*DAY)}</b> (${lab(i)})</p><p>195 દિવસ પછી, વરસાદની સંભવિત તારીખ:</p>`+
  `<p class="big">${gd(t0+j*DAY)} આસપાસ</p><p>${lab(j)} · સૂર્ય ${nak(j)} નક્ષત્રમાં</p>`+
  (V.fal[m]?`<p class="fal">${m}ના કાતરા: ${V.fal[m]}${qtxt?' '+qtxt:''}${lt}</p>`:(qtxt||lt?`<p class="fal">${qtxt}${lt}</p>`:''))+
  (inS?'':`<p class="note">⚠️ ${m} મહિનો કાતરા જોવાની પરંપરાગત ઋતુ (માગશરથી ચૈત્ર)માં નથી, એટલે આ ગણતરી માત્ર અંદાજ માટે છે.</p>`)+
  `<p class="note">આ લોકપરંપરાનો અંદાજ છે, આગાહી નથી. થોડા દિવસ આગળ-પાછળ થઈ શકે.</p>`;
 const msg=`🌧️ મારો દેશી વરતારો: ${gd(t0+i*DAY)} (${lab(i)})ના કાતરા પરથી, 195 દિવસના નિયમ મુજબ વરસાદ ${gd(t0+j*DAY)} (${lab(j)}) આસપાસ.\nતમારો વરતારો ગણો: ${V.url}`;
 out.innerHTML+=`<a class="wa" target="_blank" rel="noopener" href="https://wa.me/?text=${encodeURIComponent(msg)}">વોટ્સએપ પર શેર કરો</a>`}
inp.addEventListener('change',calc);inp.addEventListener('input',calc);$('kl').addEventListener('change',calc);
$('kq').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;q=q===b.dataset.q?'':b.dataset.q;
 $('kq').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.q===q?'true':'false'));calc()});
calc();
/* holi / akhatrij */
const D=V.dirs,SH={w:'પ',nw:'વાયવ્ય',s:'દ',e:'પૂ',n:'ઉ'},TG={good:'👍 સારો સંકેત',mid:'😐 મિશ્ર સંકેત',bad:'⚠️ ચિંતાનો સંકેત'};
['hd','ad'].forEach(id=>{const box=$(id),res=$(id+'r'),nm=box.dataset.n,ic=box.dataset.i,fire=id==='hd';
 box.innerHTML=D.filter(x=>fire||x[0]!=='up').map(x=>x[0]==='up'?`<button type="button" aria-pressed="false" data-k="up" style="grid-area:c;border-radius:50%"><i>🔥</i>${x[1]}</button>`
  :`<button type="button" aria-pressed="false" data-k="${x[0]}" style="grid-area:${x[4]}"><i>${ic}</i>${x[1].split(' (')[0]}<small>${(x[1].split(' (')[1]||'').replace(')','')}</small></button>`).join('')+(fire?'':'<div class="mid">🌬️</div>');
 box.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const x=D.find(y=>y[0]===b.dataset.k);box.classList.remove('wait');
  box.querySelectorAll('button').forEach(y=>y.setAttribute('aria-pressed',y===b?'true':'false'));
  const msg=`${fire?'🔥':'🌬️'} ${nm}: ${x[1]}. લોકમાન્યતા મુજબ: ${x[2]}\nતમારા ગામનો વરતારો જુઓ: ${V.url}`;
  res.className='res '+x[3];
  res.innerHTML=`<span class="tg">${TG[x[3]]}</span><p><b>${nm}: ${x[1]}</b></p><p>${x[2]}</p><p class="note">લોકમાન્યતા છે, આગાહી નથી. પ્રદેશ પ્રમાણે અર્થ અલગ હોઈ શકે.</p><a class="wa" target="_blank" rel="noopener" href="https://wa.me/?text=${encodeURIComponent(msg)}">વોટ્સએપ પર શેર કરો</a>`;
  res.hidden=false;res.scrollIntoView({behavior:'smooth',block:'nearest'})})});
})();
"""


def build():
    today = date.today()
    year = today.year + 1 if today.month >= 10 else today.year   # the monsoon this page looks ahead to
    start, end = date(year - 1, 10, 1), date(year, 12, 31)
    days = days_table(start, end)
    months = []
    for _, m, _, _ in days:
        if m not in months:
            months.append(m)
    e = html.escape
    url = SITE + SLUG + "/"

    # કાતરા month table: each month's span this season, and the same span + 195 days
    rows = ""
    for m in KATARA:
        span = [x for x in days if x[1] == m and x[0] < date(year, 6, 1)]
        if not span:
            continue
        a, b = span[0], span[-1]
        byd = {x[0]: x for x in days}
        ra, rb = byd.get(a[0] + timedelta(195)), byd.get(b[0] + timedelta(195))
        if not (ra and rb):
            continue
        sd = lambda d: f"{d.day} {SMON[d.month - 1]}"
        rows += (f'<div class="km" style="--c:{KCOL[m]}" data-from="{a[0].isoformat()}" data-to="{(b[0] + timedelta(1)).isoformat()}">'
                 f'<div class="kh"><b>☁️ {m}ના કાતરા</b><span class="kt" hidden>👀 હમણાં ચાલે છે</span></div>'
                 f'<div class="kf"><div class="ka"><small>આકાશમાં દેખાય</small><b>{sd(a[0])} – {sd(b[0])}</b><small>{year - 1 if a[0].year < year else year}</small></div>'
                 f'<div class="kar"><span>➜</span><small>+195<br>દિવસ</small></div>'
                 f'<div class="kb"><small>🌧️ વરસાદ {year}</small><b>{sd(ra[0])} – {sd(rb[0])}</b><small>{ra[1]} {tithi_name(ra[2])} → {rb[1]} {tithi_name(rb[2])}</small></div></div>'
                 f'<p class="kl">💬 {e(KATARA_FAL[m])}</p></div>')

    # Sun's monsoon nakshatras
    ent = nak_entries(year)
    byday = {x[0]: x for x in days}
    nrows = ""
    pairs = list(zip(ent, ent[1:]))
    for j, ((k, t), (_, t2)) in enumerate(pairs):
        d0, d1 = t.date(), t2.date()
        last = d1 - timedelta(1)
        col = NCOL[min(j * len(NCOL) // len(pairs), len(NCOL) - 1)]
        nrows += (f'<li class="nq" style="--c:{col}" data-from="{d0.isoformat()}" data-to="{d1.isoformat()}" data-n="{P.NAK[k]}">'
                  f'<div class="nd"><b>{d0.day}</b><small>{SMON[d0.month - 1]}</small></div>'
                  f'<div class="nb"><div class="nt"><b>{P.NAK[k]}</b><span class="nx" hidden></span></div>'
                  f'<p>🗓️ {guj(byday.get(d0))} · {VAAR[d0.weekday()]}, {t.strftime("%H:%M")} વાગ્યે</p>'
                  f'<p class="nu">⏳ {(d1 - d0).days} દિવસ · {last.day} {SMON[last.month - 1]} ({guj(byday.get(last))}) સુધી</p></div></li>')
    rohini = ent[0][1].date()

    # Holi and Akhatrij from the panchang's own festival list
    holi = akha = None
    try:
        pj = json.load(open(os.path.join(ROOT, "data", "panchang.json"), encoding="utf-8"))
        for ev in pj.get("events", []):
            dd = date.fromisoformat(ev["date"])
            if dd.year != year:
                continue
            if any(n.startswith("હોળી") for n in ev["names"]) and not holi:
                holi = dd
            if "અખાત્રીજ" in ev["names"] and not akha:
                akha = dd
    except Exception:  # noqa: BLE001
        pass
    holi_txt = f"📅 હોળી {year}: <b>{gdate(holi, True, True)}</b>, સાંજે હોલિકા દહન" if holi else ""
    akha_txt = f"📅 અખાત્રીજ {year}: <b>{gdate(akha, True, True)}</b>, વહેલી સવારે પવન જુઓ" if akha else ""

    title = f"દેશી વરતારો {year}: કાતરા કેલ્ક્યુલેટર, હોળીની ઝાળ અને ચોમાસાનાં નક્ષત્ર (Varsad Vartaro)"
    desc = (f"વરસાદના કાતરા જોયા? તારીખ નાખો અને 195 દિવસના દેશી નિયમ મુજબ વરસાદની સંભવિત તારીખ જાણો. "
            f"{year}નાં ચોમાસાનાં નક્ષત્ર (રોહિણી {gdate(rohini, False)}થી), હોળીની ઝાળ અને અખાત્રીજના પવનનો વરતારો, ટીટોડી અને લોકમાન્યતા, સરળ ગુજરાતીમાં.")
    faq = [
        ("વરસાદના કાતરા એટલે શું?",
         "શિયાળામાં અને વસંતમાં આકાશમાં ઊંચે દેખાતી વાદળોની જાળી, પટ્ટા કે રંગીન ભાતને ગામડાંમાં 'કાતરા' કહે છે. પરંપરા મુજબ તે ચોમાસાના વરસાદનો 'ગર્ભ' ગણાય છે."),
        ("કાતરાનો 195 દિવસનો નિયમ શું છે?",
         "લોકપરંપરા મુજબ કાતરા દેખાય તેના લગભગ સાડા છ મહિના (195 દિવસ) પછી તેનો વરસાદ પડે. ઉદાહરણ: પોષ સુદ પાંચમના કાતરાનો વરસાદ અષાઢ વદમાં ગણાય. ઉપરના કેલ્ક્યુલેટરમાં તારીખ નાખો તો ચોક્કસ તારીખ અને તિથિ મળશે."),
        ("હોળીની ઝાળ પરથી વરતારો કેવી રીતે જોવાય?",
         "હોલિકા દહનની પહેલી 10-15 મિનિટમાં જ્વાળા કઈ દિશામાં નમે છે તે જોવાય છે. પશ્ચિમ તરફની ઝાળ સૌથી સારો અને પૂર્વ તરફની ચિંતાનો સંકેત ગણાય છે. પ્રદેશ પ્રમાણે અર્થ થોડો અલગ હોઈ શકે."),
        ("શું દેશી વરતારો સાચો પડે?",
         "દેશી વરતારો વડીલોના અનુભવ પર આધારિત લોકપરંપરા છે. વિજ્ઞાને તેને ચોમાસાની આગાહી તરીકે સાબિત કર્યો નથી. વાવણી કે મોટા ખેતી નિર્ણય માટે IMDની સત્તાવાર આગાહી અને કૃષિ યુનિવર્સિટીની સલાહ જરૂર જુઓ."),
        (f"{year}માં રોહિણી નક્ષત્ર ક્યારે બેસશે?",
         f"સૂર્ય {gdate(rohini, True, True)}ના રોજ રોહિણી નક્ષત્રમાં પ્રવેશશે. ચોમાસાનાં બધાં નક્ષત્રની તારીખો આ પેજ પર છે."),
    ]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": title, "inLanguage": "gu", "description": desc,
           "datePublished": "2026-12-28", "dateModified": today.isoformat(), "mainEntityOfPage": url,
           "author": {"@type": "Organization", "name": "ગુજરાત હવામાન", "url": SITE},
           "publisher": {"@type": "Organization", "name": "ગુજરાત હવામાન", "url": SITE,
                         "logo": {"@type": "ImageObject", "url": SITE + "icons/favicon-192.png"}},
           "image": SITE + "icons/share-1200x630.png"},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
              {"@type": "ListItem", "position": 2, "name": "દેશી વરતારો", "item": url}]}]
    head = (f'<meta property="og:type" content="article"><meta property="og:title" content="{e(title)}">'
            f'<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}icons/share-1200x630.png">'
            + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
            + f"<style>{CSS}</style>")
    data = {"start": start.isoformat(), "months": months, "nak": P.NAK, "url": url, "season": KATARA, "fal": KATARA_FAL,
            "dirs": DIRS, "d": [[months.index(m), t, n] for _, m, t, n in days]}
    faq_html = "".join(f'<details class="q"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)

    body = f"""
<h1>🌾 દેશી વરતારો {year}: કાતરા, હોળીની ઝાળ અને ચોમાસાનાં નક્ષત્ર</h1>
<div class="al"><p><b>⚠️ આ લોકપરંપરા છે, હવામાનની આગાહી નથી.</b> વડીલો સદીઓથી આકાશ, પવન અને પશુ-પંખી જોઈને ચોમાસાનો અંદાજ કાઢે છે. તે અહીં સરળ ભાષામાં છે. વાવણી જેવા મોટા નિર્ણય માટે IMDની સત્તાવાર આગાહી જુઓ.</p></div>

<div class="cd calc"><h2>☁️ કાતરા કેલ્ક્યુલેટર: વરસાદ ક્યારે?</h2>
<p>આકાશમાં કાતરા જોયા હોય તે તારીખ પસંદ કરો. 195 દિવસ (સાડા છ મહિના)ના દેશી નિયમ મુજબ વરસાદની સંભવિત તારીખ અને તિથિ તરત દેખાશે.</p>
<label for="kd">કાતરા કઈ તારીખે જોયા?</label><input type="date" id="kd">
<label>કાતરા કેવા હતા? (મરજિયાત)</label><div id="kq"><button type="button" class="vb" aria-pressed="false" data-q="dark">ઘાટા, લાલાશ/સોનેરી</button><button type="button" class="vb" aria-pressed="false" data-q="thin">આછા, વિખરાયેલા</button></div>
<label style="font-weight:400"><input type="checkbox" id="kl"> કાતરા વખતે વીજળી થઈ હતી</label>
<div class="res" id="kr" aria-live="polite"><p>તારીખ પસંદ કરો.</p></div></div>

<div class="nw"><p><b>☀️ અત્યારે સૂર્ય કયા નક્ષત્રમાં?</b></p><p class="big" id="nk">—</p><p id="nkt"></p></div>

<div class="cd"><h2>📅 કયા મહિનાના કાતરાનો વરસાદ ક્યારે? ({year - 1}-{str(year)[2:]})</h2>
<p>જે મહિનામાં કાતરા દેખાય, તેનો વરસાદ લગભગ સાડા છ મહિને પડે. આ વર્ષની ખરી તારીખો પંચાંગ મુજબ ગણી છે.</p>
<div class="kms">{rows}</div></div>

<div class="cd"><h2>🌧️ ચોમાસું {year}: વરસાદનાં નક્ષત્ર ક્યારે બેસશે?</h2>
<p>સૂર્ય દર લગભગ 13-14 દિવસે નવા નક્ષત્રમાં જાય છે. ખેડૂતો રોહિણીથી સ્વાતિ સુધીનાં નક્ષત્રને ચોમાસાનાં નક્ષત્ર ગણે છે. તારીખો ખગોળીય ગણતરી (લાહિરી અયનાંશ) પરથી છે.</p>
<div class="ncd" id="ncd"></div><ol class="nql">{nrows}</ol>
<p class="up">નક્ષત્રનું વાહન (દેડકો, હાથી, ઘોડો...) દરેક પંચાંગ પોતાની ગણતરીથી લખે છે, એટલે અહીં આપ્યું નથી. <a href="/panchang/">આજનું પંચાંગ →</a></p></div>

<div class="cd hcd"><h2>🔥 હોળીની ઝાળ અને અખાત્રીજનો પવન</h2>
<p>હોળીના દિવસે હોલિકા પ્રગટ્યા પછીની પહેલી 10-15 મિનિટમાં ઝાળ કઈ દિશામાં નમે છે, અને અખાત્રીજે વહેલી સવારે પવન કઈ દિશાનો છે, તે પરથી ચોમાસાનો વરતારો કઢાય છે.</p>
<h3>🔥 હોળીની ઝાળ કઈ દિશા તરફ ગઈ?</h3><p class="when">{holi_txt}</p>
<p class="tap">👇 ઝાળ જે દિશા તરફ નમી, તે બટન દબાવો</p><div class="cmp wait" id="hd" data-n="હોળીની ઝાળ" data-i="🔥"></div><div class="res" id="hdr" hidden aria-live="polite"></div>
<h3>🌬️ અખાત્રીજે સવારે પવન કઈ દિશામાંથી આવ્યો?</h3><p class="when">{akha_txt}</p>
<p class="tap">👇 પવન જે દિશામાંથી આવ્યો, તે બટન દબાવો</p><div class="cmp wait" id="ad" data-n="અખાત્રીજનો પવન" data-i="💨"></div><div class="res" id="adr" hidden aria-live="polite"></div>
<p class="up">દિશાના અર્થ ગુજરાતની પ્રચલિત લોકમાન્યતા મુજબ છે; ગામ અને પ્રદેશ પ્રમાણે થોડા અલગ હોઈ શકે.</p></div>

<div class="cd"><h2>☁️ કાતરા એટલે શું, અને કેવી રીતે જોવા?</h2>
<p>ચોમાસા પહેલાં, ખાસ કરીને શિયાળામાં, આકાશમાં ઊંચે વાદળોની જાળી, પટ્ટા કે રંગબેરંગી ભાત દેખાય તેને ગામડાંમાં <b>'કાતરા'</b> કહે છે. પરંપરા મુજબ આ વરસાદનો 'ગર્ભ' છે, જે સાડા છ મહિને વરસે.</p>
<ul class="sm"><li><b>રંગ અને ઘનતા:</b> ઘાટા, ચોખ્ખા અને લાલાશ કે સોનેરી ઝાંયવાળા કાતરા સારા વરસાદનો સંકેત; આછા, તૂટક કે વિખરાયેલા કાતરા ઓછા વરસાદ કે ખેંચનો.</li>
<li><b>દિશા અને સમય:</b> કાતરા કઈ દિશામાં બંધાયા અને સૂર્યોદય-સૂર્યાસ્ત વખતે કેવા દેખાયા તે નોંધવામાં આવે છે.</li>
<li><b>વીજળી:</b> કાતરા વખતે વીજળી ચમકે તો ગર્ભ મજબૂત ગણાય: ચોમાસામાં ગાજવીજ સાથે સારો વરસાદ.</li>
<li><b>મહાનું માવઠું:</b> મહા મહિનામાં કમોસમી વરસાદ કે વધુ ઝાકળ પડે તો 'ગર્ભ ધોવાઈ ગયો' ગણાય, અને ચોમાસામાં ખેંચ આવે એવી માન્યતા છે.</li></ul>
<div class="sci"><p><b>🔬 વિજ્ઞાન શું કહે છે?</b> શિયાળામાં દેખાતા આ પાતળા, ઊંચા વાદળો મોટે ભાગે સિરસ (Cirrus) અને સિરોક્યુમ્યુલસ (Cirrocumulus) હોય છે. તે ઉપલા વાતાવરણના જેટ સ્ટ્રીમ અને પશ્ચિમી વિક્ષેપ (Western Disturbance) સાથે આવે છે. પણ આ વાદળો સાડા છ મહિના પછીના ચોમાસાના વરસાદની આગાહી કરે છે એવું વિજ્ઞાને હજી સાબિત કર્યું નથી. ચોમાસાનો લાંબા ગાળાનો અંદાજ અલ નીનો, IOD જેવા સંકેતો પરથી નીકળે છે: <a href="/chomasu-2027/">ચોમાસું 2027ના સંકેતો જુઓ →</a></p></div></div>

<div class="cd"><h2>🐦 પશુ-પંખી અને ઝાડના સંકેત</h2>
<ul class="sm"><li><b>ટીટોડીનાં ઈંડાં:</b> ટીટોડી નદીના પટમાં ઊંચાઈ પર ઈંડાં મૂકે તો વધુ વરસાદ (પૂર)ની શક્યતા, અને નીચાણમાં મૂકે તો ઓછા વરસાદનો અંદાજ.</li>
<li><b>કાગડાનો માળો:</b> કાગડો ઝાડની પૂર્વ કે પશ્ચિમ તરફની ડાળી પર માળો બાંધે તો સારો વરસાદ; ઝાડની ટોચ પર બાંધે તો દુષ્કાળ કે વાવાઝોડાની આશંકા.</li>
<li><b>ઝાડ પર ફાલ:</b> ઉનાળામાં આંબા પર વધુ મોર-કેરી, ખાખરા (કેસૂડા) પર વધુ ફૂલ, કે લીમડા પર વધુ લીંબોળી બેસે તો સારા ચોમાસાનો સંકેત ગણાય.</li></ul>
<p class="up">આ બધી લોકમાન્યતા છે; તમારા ગામમાં બીજી રીતે પણ જોવાતી હોય.</p></div>

<div class="cd"><h2>સામાન્ય પ્રશ્નો</h2>{faq_html}</div>

<div class="cd"><h2>સ્ત્રોત અને પદ્ધતિ</h2><p class="src">તિથિ, મહિના, નક્ષત્ર અને તહેવારની તારીખો આ વેબસાઇટના પંચાંગની ખગોળીય ગણતરી (PyEphem, લાહિરી અયનાંશ, અમદાવાદનો સૂર્યોદય) પરથી છે. લોકમાન્યતા ગુજરાતની પ્રચલિત પરંપરા અને ખેડૂતોના અનુભવ પર આધારિત છે, હવામાન વિજ્ઞાન પર નહીં. ખેતીના મોટા નિર્ણય (વાવણી, ખાતર, બિયારણ) પહેલાં <a href="https://mausam.imd.gov.in/" rel="noopener">IMD</a>ની સત્તાવાર આગાહી અને કૃષિ યુનિવર્સિટીની સલાહ જુઓ. ભૂલ જણાય તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p></div>
<script>window.VAR={json.dumps(data, ensure_ascii=False, separators=(",", ":"))};</script>
<script>{JS}</script>
"""
    out = os.path.join(ROOT, SLUG)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, url, head, body))
    return [SLUG]


if __name__ == "__main__":
    build()
