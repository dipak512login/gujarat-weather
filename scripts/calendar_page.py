"""/vavetar-calendar/  Sowing calendar by district, from ICAR-CRIDA District Agriculture Contingency Plans (section 1.12),
transcribed into content/crop_calendar.json. Also gives the crop-advice cards a 'sowing time' line (lines()).
Only sowing windows: the plans give no harvest dates, so none are shown.
"""
import html
import json
import os
from datetime import date

import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
SLUG = "vavetar-calendar"
URL = SITE + SLUG + "/"
e = html.escape
MON = ["", "જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટેમ્બર", "ઑક્ટોબર", "નવેમ્બર", "ડિસેમ્બર"]
WK = ["", "1લું", "2જું", "3જું", "4થું"]
SEASON = {"kr": "ખરીફ (બિનપિયત/વરસાદ આધારિત)", "ki": "ખરીફ (પિયત)", "rr": "રવી (બિનપિયત)", "ri": "રવી (પિયત)", "su": "ઉનાળુ"}
SHORT = {"kr": "ખરીફ બિનપિયત", "ki": "ખરીફ પિયત", "rr": "રવી બિનપિયત", "ri": "રવી પિયત", "su": "ઉનાળુ"}
MDAYS = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def load():
    try:
        return json.load(open(os.path.join(ROOT, "content", "crop_calendar.json"), encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def _parse(x, end):
    """'6w3' / '6d15' / '6' -> (text, month, day)."""
    if "w" in x:
        m, w = map(int, x.split("w"))
        d = (7 * w if w < 4 else MDAYS[m]) if end else 7 * (w - 1) + 1
        return f"{MON[m]} {WK[w]} અઠવાડિયું", m, d
    if "d" in x:
        m, d = map(int, x.split("d"))
        return f"{d} {MON[m]}", m, d
    m = int(x)
    return MON[m], m, (MDAYS[m] if end else 1)


def doy(m, d):
    return date(2025, m, min(d, MDAYS[m])).timetuple().tm_yday


def window(a, b):
    """-> (text, start doy, end doy or None)."""
    ta, ma, da = _parse(a, False)
    if not b:
        return f"{ta} થી", doy(ma, da), None
    tb, mb, db = _parse(b, True)
    if a == b and "w" not in a and "d" not in a:
        return f"{ta} મહિનો", doy(ma, da), doy(mb, db)
    if "w" in a and "w" in b and ma == mb:
        return f"{MON[ma]}: {WK[int(a.split('w')[1])]} થી {WK[int(b.split('w')[1])]} અઠવાડિયું", doy(ma, da), doy(mb, db)
    return f"{ta} થી {tb}", doy(ma, da), doy(mb, db)


def district_rows(cal, slug):
    """-> (rows, from_slug). rows: [(crop id, season, text, s, e)] in plan order."""
    src = slug if slug in cal["districts"] else cal.get("fallback", {}).get(slug)
    if not src or src not in cal["districts"]:
        return [], None
    rows = []
    for crop, season, a, b in cal["districts"][src]:
        t, s, en = window(a, b)
        rows.append((crop, season, t, s, en))
    return rows, src


def lines():
    """For crop-advice cards: {district: {crop id: [[season short, text, s, e], ...]}, '_from': {district: source district}}."""
    cal = load()
    if not cal:
        return {}
    out, frm = {}, {}
    for slug in list(cal["districts"]) + list(cal.get("fallback", {})):
        rows, src = district_rows(cal, slug)
        if not rows:
            continue
        if src != slug:
            frm[slug] = src
        for crop, season, t, s, en in rows:
            out.setdefault(slug, {}).setdefault(crop, []).append([SHORT[season], t, s, en])
    out["_from"] = frm
    return out


T = "પાક વાવેતર કેલેન્ડર ગુજરાત: જિલ્લા પ્રમાણે વાવણીનો સમય"
DSC = "ગુજરાતના દરેક જિલ્લા માટે કપાસ, મગફળી, ઘઉં, જીરું, ચણા, બાજરી, એરંડા અને વધુ પાકનો વાવણીનો સામાન્ય સમય, પિયત અને બિનપિયત. સ્ત્રોત: ICAR જિલ્લા યોજના."


def build(dists):
    cal = load()
    if not cal:
        return []
    names = cal["names"]
    gname = {s: gu for s, _, gu, *_ in dists}
    secs, opts = [], []
    for s, _, gu, *_ in dists:
        rows, src = district_rows(cal, s)
        opts.append(f'<option value="{s}">{e(gu)}</option>')
        if not rows:
            body = '<p class="na">આ જિલ્લાની યોજનામાં વાવણી સમયનું કોષ્ટક નથી.</p>'
        else:
            by = {}
            for crop, season, t, st, en in rows:
                by.setdefault(crop, []).append((season, t, st, en))
            trs = "".join(
                f'<tr data-w="{e(json.dumps([[x[2], x[3]] for x in v]))}"><th>{e(names.get(c, c))}<span class="now" hidden>હાલ વાવણી સમય</span></th>'
                f'<td>{"<br>".join(f"<b>{e(SHORT[x[0]])}:</b> {e(x[1])}" for x in v)}</td></tr>' for c, v in by.items())
            note = (f'<p class="fb">આ જિલ્લાની યોજનામાં કોષ્ટક ખાલી છે, એટલે મૂળ જિલ્લા <b>{e(gname.get(src, src))}</b>ની યોજના બતાવી છે.</p>'
                    if src != s else "")
            body = f'{note}<table class="ct"><tr><th>પાક</th><td><b>વાવણીનો સામાન્ય સમય</b></td></tr>{trs}</table>'
        secs.append(f'<section class="dsec" id="d-{s}" data-d="{s}"><h2>📍 {e(gu)}</h2>{body}'
                    f'<p class="lk"><a href="/crop-advice/{s}/">{e(gu)}ના પાક માટે હવામાન સલાહ ›</a> · <a href="/{s}/">{e(gu)}નું હવામાન ›</a></p></section>')
    faq = [("ગુજરાતમાં કપાસનું વાવેતર ક્યારે થાય?", "મોટા ભાગના જિલ્લામાં વરસાદ આધારિત કપાસ જૂનના 2જા-3જા અઠવાડિયાથી જુલાઈના 1લા-2જા અઠવાડિયા સુધી, અને પિયત કપાસ મે મહિનાના છેલ્લા અઠવાડિયાથી જૂન સુધી. તમારા જિલ્લાનો સમય ઉપરના કોષ્ટકમાં જુઓ."),
           ("ઘઉંનું વાવેતર ક્યારે કરવું?", "પિયત ઘઉં માટે મોટા ભાગના જિલ્લામાં નવેમ્બરનું 2જું થી 4થું અઠવાડિયું સામાન્ય સમય છે; કેટલાક જિલ્લામાં ડિસેમ્બરના 2જા અઠવાડિયા સુધી."),
           ("આ સમય કોણે નક્કી કર્યો છે?", "ICAR-CRIDA અને ગુજરાતની કૃષિ યુનિવર્સિટીઓએ તૈયાર કરેલી દરેક જિલ્લાની ‘કૃષિ આકસ્મિક યોજના’ (District Agriculture Contingency Plan)માં આપેલો વાવણીનો સામાન્ય સમય. વરસાદ મોડો કે વહેલો હોય ત્યારે સમય બદલાય છે.")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
                                                         {"@type": "ListItem", "position": 2, "name": "વાવેતર કેલેન્ડર", "item": URL}]}]}
    jd = {"names": names, "dn": gname, "d": {}, "from": {}}
    for sl, *_ in dists:
        rows, src = district_rows(cal, sl)
        if rows:
            jd["d"][sl] = [[c, se, st, en, t] for c, se, t, st, en in rows]
            if src != sl:
                jd["from"][sl] = src
    crop_opts = "".join(f'<option value="{k}">{e(v)}</option>' for k, v in sorted(names.items(), key=lambda x: x[1])
                        if any(r[0] == k for rr in jd["d"].values() for r in rr))
    css = """.ctl{margin:12px 0}.ctl label{display:block;font-weight:800;margin:0 0 4px}.ctl select{font:inherit;font-size:18px;padding:10px 12px;border:2px solid #1b5632;border-radius:12px;width:100%;background:#fff;font-weight:700}
.vt{display:flex;background:#e8efe9;border-radius:999px;padding:4px;margin:12px 0;gap:4px}.vt button{flex:1;font:inherit;font-size:15px;font-weight:800;border:0;border-radius:999px;padding:9px 6px;background:none;color:#1b5632;cursor:pointer}.vt button[aria-pressed=true]{background:#1b5632;color:#fff}
.hn{background:linear-gradient(135deg,#1b5632,#2e7d4a);color:#fff;border-radius:18px;padding:14px 16px;margin:12px 0}.hn h2{margin:0 0 6px;font-size:20px;color:#fff}.hn p{margin:4px 0;font-size:15px;opacity:.92}
.cps{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 4px}.cps span{background:#fff;color:#16231b;border-radius:999px;padding:6px 12px;font-weight:800;font-size:15px}.cps span small{font-weight:600;color:#5b6b61;margin-left:4px}
.cps.soon span{background:#ffe9a8}.hn .lb{font-size:14px;font-weight:800;color:#ffe066;margin:10px 0 0}
.wx{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:10px 0 0}.wx div{background:#ffffff1f;border:1px solid #ffffff33;border-radius:12px;padding:8px;text-align:center}.wx b{display:block;font-size:20px;color:#ffe066}.wx small{font-size:12.5px;display:block;line-height:1.3}
.wxn{font-size:13px!important;margin-top:8px!important}
.sch{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}.sch button{font:inherit;font-size:14px;font-weight:800;border:2px solid var(--k);color:var(--k);background:#fff;border-radius:999px;padding:6px 12px;cursor:pointer}.sch button[aria-pressed=true]{background:var(--k);color:#fff}
.gc{background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 10px 6px;margin:10px 0}
.gh,.gr{display:grid;grid-template-columns:104px 1fr;align-items:center;gap:6px}.gh .ms{display:grid;grid-template-columns:repeat(12,1fr);font-size:11px;font-weight:700;color:#5b6b61;text-align:center}
.gr{padding:5px 0;border-top:1px solid #eef2ef;cursor:pointer}.gr .cn{font-size:14.5px;font-weight:800;line-height:1.2}.gr .cn small{display:block;font-size:11.5px;color:#1b5632;font-weight:800}
.tr{position:relative;height:26px;background:repeating-linear-gradient(90deg,#f4f7f5 0 calc(100%/12 - 1px),#e3e9e5 calc(100%/12 - 1px) calc(100%/12));border-radius:6px}
.tr i{position:absolute;top:3px;bottom:3px;border-radius:5px;background:var(--k);opacity:.9}.tr i.op{background:linear-gradient(90deg,var(--k),transparent)}
.tr .td{position:absolute;top:-3px;bottom:-3px;width:2px;background:#d4553a;z-index:1}.gh .tl{font-size:11px;color:#d4553a;font-weight:800}
.gd{grid-column:1/-1;background:#f6faf7;border-radius:10px;padding:8px 10px;margin:4px 0 2px;font-size:15px;line-height:1.55}.gd a{font-weight:700;color:#1b5632}
.lg{display:flex;gap:10px;flex-wrap:wrap;font-size:13px;margin:6px 0}.lg span{display:flex;align-items:center;gap:4px}.lg i{width:14px;height:10px;border-radius:3px;display:inline-block}
.dsec{background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 14px;margin:12px 0}.dsec h2{margin:4px 0 8px;font-size:19px}
.js .dsec{display:none}.js .dsec.on{display:block}.ct{width:100%;border-collapse:collapse;font-size:16px}.ct th,.ct td{text-align:left;vertical-align:top;padding:8px 6px;border-top:1px solid var(--line);line-height:1.5}
.ct th{width:34%;font-weight:800}.now[hidden]{display:none!important}.now{display:block;margin-top:4px;background:#1b5632;color:#fff;border-radius:999px;padding:2px 9px;font-size:12px;width:max-content}
.na,.fb{background:#f3f6f3;border-radius:10px;padding:8px 10px;font-size:15px}.lk{font-size:15px}.bx{background:#fff8e1;border:1px solid #e9b61b;border-radius:14px;padding:8px 14px;margin:12px 0}.bx p{margin:4px 0;font-size:15px}
.ss{display:grid;gap:10px;margin:10px 0}@media(min-width:700px){.ss{grid-template-columns:repeat(3,1fr)}}.ss div{border-radius:16px;padding:12px 14px;border-top:6px solid var(--k);background:#fff;border-left:1px solid var(--line);border-right:1px solid var(--line);border-bottom:1px solid var(--line)}
.ss h3{margin:0 0 4px;font-size:18px}.ss p{margin:4px 0;font-size:15px;line-height:1.55}
ol.ck{list-style:none;padding:0;margin:8px 0;display:grid;gap:8px}ol.ck li{display:flex;gap:10px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 12px;font-size:15.5px;line-height:1.5}ol.ck li i{font-style:normal;font-size:26px;flex:none}
.fq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:8px 0}.fq summary{font-weight:700;cursor:pointer}"""
    js = """document.documentElement.classList.add('js');(function(){const V=window.CAL,$=id=>document.getElementById(id),sel=$('dsel'),csel=$('csel');
const SC={kr:['ખરીફ બિનપિયત','#2e9e5b','k'],ki:['ખરીફ પિયત','#1b7a44','k'],rr:['રવી બિનપિયત','#5c9fe0','r'],ri:['રવી પિયત','#2f6fc0','r'],su:['ઉનાળુ','#e08a24','s']};
const MS=['જા','ફે','મા','એ','મે','જૂ','જુ','ઑ','સ','ઑ','ન','ડિ'];
const n=new Date(),T=Math.round((Date.UTC(2025,n.getMonth(),n.getDate())-Date.UTC(2025,0,1))/864e5)+1,pc=d=>(d-1)/365*100;
let d=null,view='d',sf='all',open=null;try{d=localStorage.getItem('gw-d')}catch(e){}
const h=(location.hash.match(/^#d-([a-z-]+)/)||[])[1];if(h)d=h;if(!d||!document.getElementById('d-'+d))d='ahmedabad';sel.value=d;
const inW=(s,e,t)=>e==null?(t>=s&&t<s+14):(s<=e?(t>=s&&t<=e):(t>=s||t<=e));
const until=(s,t)=>(s-t+365)%365;
document.querySelectorAll('tr[data-w]').forEach(r=>{const w=JSON.parse(r.dataset.w);if(w.some(([s,e])=>inW(s,e,T)))r.querySelector('.now').hidden=false});
const bars=(s,e,k)=>e==null?`<i class="op" style="--k:${k};left:${pc(s)}%;width:${14/365*100}%"></i>`:s<=e?`<i style="--k:${k};left:${pc(s)}%;width:${Math.max(1.2,(e-s+1)/365*100)}%"></i>`
 :`<i style="--k:${k};left:${pc(s)}%;width:${(366-s)/365*100}%"></i><i style="--k:${k};left:0;width:${e/365*100}%"></i>`;
const head=()=>`<div class="gh"><span class="tl">| આજે</span><div class="ms">${MS.map(m=>`<span>${m}</span>`).join('')}</div></div>`;
const tl=`<span class="td" style="left:${pc(T)}%"></span>`;
function hero(){const R=(V.d[sel.value]||[]),now={},soon={};
 R.forEach(([c,se,s,e])=>{if(inW(s,e,T))now[c]=1;else{const u=until(s,T);if(u>0&&!(c in soon&&soon[c]<u))soon[c]=u}});
 Object.keys(now).forEach(c=>delete soon[c]);const nm=c=>V.names[c]||c;
 $('hnD').textContent=V.dn[sel.value];
 $('hnNow').innerHTML=Object.keys(now).length?Object.keys(now).map(c=>`<span>🌱 ${nm(c)}</span>`).join(''):'<span style="background:#ffffff33;color:#fff">આ સમયે મુખ્ય પાકનો વાવણી સમય નથી</span>';
 const sk=Object.entries(soon).sort((a,b)=>a[1]-b[1]).slice(0,4);$('hnSoonL').hidden=$('hnSoon').hidden=!sk.length;
 $('hnSoon').innerHTML=sk.map(([c,u])=>`<span>${nm(c)}<small>${u} દિવસ પછી</small></span>`).join('');
 $('hnFrom').hidden=!V.from[sel.value];$('hnFrom').textContent=V.from[sel.value]?`આ જિલ્લાની યોજનામાં કોષ્ટક નથી, એટલે ${V.dn[V.from[sel.value]]}ની યોજના પરથી.`:'';wx()}
function wx(){const s=sel.value,box=$('wx');box.innerHTML='';$('wxn').hidden=true;
 Promise.all([fetch('/api/v1/'+s+'.json').then(r=>r.json()),fetch('/data/d/'+s+'.json').then(r=>r.json()).catch(()=>null)]).then(([a,b])=>{if(sel.value!==s)return;
  const dl=(a.district||{}).daily||[],rain=dl.reduce((x,y)=>x+(y.rain_mm||0),0),ch=Math.max(0,...dl.map(y=>y.rain_chance_pct||0));let sm=null,st=null;
  if(b&&b.hourly){const H=b.hourly,i=Math.max(0,H.time.findIndex(t=>new Date(t)>=new Date())-1);sm=H.soil_moisture_3_to_9cm?H.soil_moisture_3_to_9cm[i]:null;st=H.soil_temperature_6cm?H.soil_temperature_6cm[i]:null}
  const smP=sm!=null?Math.round(sm*100):null,smT=smP==null?'—':smP<12?'સૂકી':smP>35?'ભીની':'મધ્યમ';
  box.innerHTML=`<div><small>આગામી 7 દિવસ વરસાદ</small><b>${rain<0.5?'નહીં':Math.round(rain)+' મિમી'}</b><small>વધુમાં વધુ શક્યતા ${ch}%</small></div>`+
   `<div><small>જમીનનો ભેજ (3-9 સેમી)</small><b>${smP==null?'—':smP+'%'}</b><small>${smT}</small></div>`+
   `<div><small>જમીનનું તાપમાન (6 સેમી)</small><b>${st==null?'—':Math.round(st)+'°'}</b><small>${st==null?'':st>=15&&st<=25?'રવી વાવણી માટે યોગ્ય':'રવી માટે 15-25° યોગ્ય'}</small></div>`;
  $('wxn').hidden=false}).catch(()=>{box.innerHTML='<div style="grid-column:1/-1"><small>હવામાનના આંકડા હમણાં મળ્યા નથી.</small></div>'})}
function gantt(){const box=$('gantt'),ok=se=>sf==='all'||SC[se][2]===sf;let html=head();
 if(view==='d'){const R=(V.d[sel.value]||[]).filter(r=>ok(r[1])),by={};R.forEach(r=>(by[r[0]]=by[r[0]]||[]).push(r));
  const keys=Object.keys(by);if(!keys.length){box.innerHTML='<p class="na">આ ઋતુ માટે આ જિલ્લામાં પાક નથી.</p>';return}
  keys.forEach(c=>{const rr=by[c],nw=rr.some(r=>inW(r[2],r[3],T));
   html+=`<div class="gr" data-c="${c}"><div class="cn">${V.names[c]||c}${nw?'<small>● હાલ વાવણી</small>':''}</div><div class="tr">${rr.map(r=>bars(r[2],r[3],SC[r[1]][1])).join('')}${tl}</div>`+
    (open===c?`<div class="gd">${rr.map(r=>`<b style="color:${SC[r[1]][1]}">${SC[r[1]][0]}:</b> ${r[4]}`).join('<br>')}<br><a href="/crop-advice/${sel.value}/">${V.dn[sel.value]}ના પાક માટે હવામાન સલાહ ›</a></div>`:'')+`</div>`});
 }else{const c=csel.value;let any=0;Object.keys(V.dn).forEach(s=>{const rr=(V.d[s]||[]).filter(r=>r[0]===c&&ok(r[1]));if(!rr.length)return;any=1;
   html+=`<div class="gr" data-s="${s}"><div class="cn">${V.dn[s]}</div><div class="tr">${rr.map(r=>bars(r[2],r[3],SC[r[1]][1])).join('')}${tl}</div>`+
    (open===s?`<div class="gd">${rr.map(r=>`<b style="color:${SC[r[1]][1]}">${SC[r[1]][0]}:</b> ${r[4]}`).join('<br>')}<br><a href="/crop-advice/${s}/">${V.dn[s]}ના પાક માટે હવામાન સલાહ ›</a></div>`:'')+`</div>`});
  if(!any){box.innerHTML='<p class="na">આ ઋતુમાં આ પાક કોઈ જિલ્લાની યોજનામાં નથી.</p>';return}}
 box.innerHTML=html}
function show(){document.querySelectorAll('.dsec').forEach(x=>x.classList.toggle('on',view==='d'&&x.dataset.d===sel.value));$('dwrap').hidden=view!=='d';$('cwrap').hidden=view!=='c';$('hn').hidden=view!=='d';
 $('gT').textContent=view==='d'?`📅 ${V.dn[sel.value]}: આખા વર્ષનું વાવણી ચિત્ર`:`📅 ${V.names[csel.value]}: જિલ્લા પ્રમાણે વાવણી સમય`;gantt()}
sel.addEventListener('change',()=>{open=null;try{localStorage.setItem('gw-d',sel.value)}catch(e){}history.replaceState(null,'','#d-'+sel.value);hero();show()});
csel.addEventListener('change',()=>{open=null;show()});
$('vt').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;view=b.dataset.v;open=null;$('vt').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));show()});
$('sch').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;sf=b.dataset.s;$('sch').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));gantt()});
$('gantt').addEventListener('click',e=>{const r=e.target.closest('.gr');if(!r||e.target.closest('a'))return;const k=r.dataset.c||r.dataset.s;open=open===k?null:k;gantt()});
if(csel.querySelector('option[value=kapas]'))csel.value='kapas';hero();show()})();"""
    seasons = [("🌧️ ખરીફ (ચોમાસું)", "#2e9e5b", "ચોમાસાના વરસાદ સાથે વવાતા પાક: કપાસ, મગફળી, બાજરી, ડાંગર, તલ, કઠોળ. બિનપિયત પાકની વાવણી વાવણી લાયક વરસાદ પડ્યા પછી જ થાય; પિયત હોય તો થોડી વહેલી પણ થઈ શકે."),
               ("❄️ રવી (શિયાળુ)", "#2f6fc0", "ચોમાસું પૂરું થયા પછી ઠંડીમાં વવાતા પાક: ઘઉં, ચણા, જીરું, રાયડો, એરંડા. ઠંડી બરાબર શરૂ થાય અને જમીનનું તાપમાન ઘટે ત્યારે વાવણી સારી ગણાય; જમીનમાં સંગ્રહાયેલો ભેજ કે પિયત જરૂરી."),
               ("☀️ ઉનાળુ", "#e08a24", "શિયાળો પૂરો થતાં પિયતથી લેવાતા પાક: ઉનાળુ મગફળી, બાજરી, તલ, મગ. પાણીની પૂરી વ્યવસ્થા હોય ત્યાં જ.")]
    ss = "".join(f'<div style="--k:{k}"><h3>{t}</h3><p>{e(x)}</p></div>' for t, k, x in seasons)
    checks = [("🌧️", "<b>વરસાદ અને ભેજ જુઓ:</b> કેલેન્ડરનો સમય સામાન્ય વર્ષનો છે. બિનપિયત વાવણી વાવણી લાયક વરસાદ અને જમીનમાં પૂરતો ભેજ થયા પછી જ કરો."),
              ("📅", "<b>આગામી 7 દિવસની આગાહી જુઓ:</b> વાવણી પછી તરત ભારે વરસાદ કે લાંબો ખાલી ગાળો હોય તો બીજ બગડી શકે. <a href=\"/\">તમારા જિલ્લાની આગાહી ›</a>"),
              ("🌾", "<b>પ્રમાણિત બીજ લો:</b> માન્ય વિક્રેતા કે કૃષિ યુનિવર્સિટીનું બીજ, પાકું બિલ સાથે. જાત તમારા વિસ્તાર માટે ભલામણ કરેલી હોય."),
              ("🧪", "<b>બીજ માવજત કરો:</b> વાવતાં પહેલાં ભલામણ મુજબ બીજ માવજત કરવાથી શરૂઆતના રોગ ઓછા થાય. ગ્રામ સેવક કે કૃષિ વિજ્ઞાન કેન્દ્રને પૂછો."),
              ("🗓️", "<b>મોડું થાય તો:</b> સમય વીતી જાય અને વરસાદ મોડો હોય તો ટૂંકા ગાળાની જાત કે બીજો પાક વિચારો; કૃષિ વિજ્ઞાન કેન્દ્રની સલાહ લો.")]
    ck = "".join(f"<li><i>{a}</i><span>{b}</span></li>" for a, b in checks)
    leg = "".join(f'<span><i style="background:{c}"></i>{l}</span>' for l, c in (("ખરીફ બિનપિયત", "#2e9e5b"), ("ખરીફ પિયત", "#1b7a44"), ("રવી બિનપિયત", "#5c9fe0"), ("રવી પિયત", "#2f6fc0"), ("ઉનાળુ", "#e08a24")))
    body = f"""<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › વાવેતર કેલેન્ડર</p>
<h1>🗓️ ગુજરાત પાક વાવેતર કેલેન્ડર: જિલ્લા પ્રમાણે વાવણીનો સમય</h1>
<div class="bx"><p>જિલ્લો પસંદ કરો: હમણાં કયા પાકની વાવણીનો સમય છે, આવતા દિવસોમાં શું આવે છે, અને આખા વર્ષનું ચિત્ર. સ્ત્રોત: ICAR-CRIDA અને કૃષિ યુનિવર્સિટીઓની જિલ્લા કૃષિ આકસ્મિક યોજના (સામાન્ય વર્ષનો સમય).</p></div>
<div class="vt" id="vt"><button type="button" data-v="d" aria-pressed="true">📍 જિલ્લા પ્રમાણે</button><button type="button" data-v="c" aria-pressed="false">🌾 પાક પ્રમાણે સરખાવો</button></div>
<div class="ctl" id="dwrap"><label for="dsel">📍 તમારો જિલ્લો</label><select id="dsel">{''.join(opts)}</select></div>
<div class="ctl" id="cwrap" hidden><label for="csel">🌾 પાક પસંદ કરો</label><select id="csel">{crop_opts}</select></div>
<div class="hn" id="hn"><h2>🌱 <span id="hnD"></span>માં હમણાં શું વવાય?</h2><div class="cps" id="hnNow"></div>
<p class="lb" id="hnSoonL">⏳ હવે પછી કયા પાકનો વારો</p><div class="cps soon" id="hnSoon"></div><p id="hnFrom" hidden></p>
<p class="lb">🌦️ વાવણી પહેલાં હવામાન (આ અઠવાડિયું)</p><div class="wx" id="wx"></div><p class="wxn" id="wxn" hidden>જમીનનો ભેજ અને તાપમાન મોડેલનો અંદાજ છે (Open-Meteo); ખેતરમાં હાથથી ભેજ જરૂર તપાસો. <a href="/" style="color:#ffe066">પૂરી આગાહી ›</a></p></div>
<h2 id="gT" style="margin:18px 0 4px"></h2>
<div class="sch" id="sch"><button type="button" data-s="all" aria-pressed="true" style="--k:#1b5632">બધી ઋતુ</button><button type="button" data-s="k" aria-pressed="false" style="--k:#2e9e5b">🌧️ ખરીફ</button><button type="button" data-s="r" aria-pressed="false" style="--k:#2f6fc0">❄️ રવી</button><button type="button" data-s="s" aria-pressed="false" style="--k:#e08a24">☀️ ઉનાળુ</button></div>
<div class="lg">{leg}<span><i style="background:#d4553a;width:3px"></i>આજે</span></div>
<div class="gc" id="gantt"></div><p style="font-size:14px;color:#5b6b61;margin:0">પાકની લાઇન પર ટૅપ કરો: ચોક્કસ અઠવાડિયું અને સલાહની લિંક. ઝાંખો થતો પટ્ટો = યોજનામાં ફક્ત શરૂઆતની તારીખ છે.</p>
{''.join(secs)}
<h2>🌦️ ત્રણ ઋતુ, ત્રણ જાતની વાવણી</h2><div class="ss">{ss}</div>
<h2>✅ વાવણી પહેલાં 5 વાત</h2><ol class="ck">{ck}</ol>
<h2>❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="fq">{''.join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)}</div>
<p class="meta">સ્ત્રોત: <a href="{e(cal['source_url'])}" target="_blank" rel="noopener">ICAR-CRIDA District Agriculture Contingency Plans</a>, વિભાગ 1.12 (વાવણીનો સામાન્ય સમય). કાપણીનો સમય આ યોજનામાં નથી, એટલે અહીં બતાવ્યો નથી. ભૂલ દેખાય તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p>
<script>window.CAL={json.dumps(jd, ensure_ascii=False, separators=(",", ":"))};</script>
<script>{js}</script>"""
    os.makedirs(os.path.join(ROOT, SLUG), exist_ok=True)
    open(os.path.join(ROOT, SLUG, "index.html"), "w", encoding="utf-8").write(news.page(
        T, DSC, URL, news.og(T, DSC) + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{css}</style>', body))
    return [SLUG]
