"""ખેડૂત સમાચાર pages, from the edition Muse writes in the shared repo (read by fetch_khedut_news.py).

  khedut-samachar/index.html        lead story, cards, category / district / crop filters, edition time
  khedut-samachar/<id>/index.html   one page per story: body, ખેડૂત માટે અર્થ box, sources, share, listen, related
  data/khedut_teaser.json           newest stories for the home and district pages (top 3 for the district)
Articles are shown exactly as written (amounts and dates are not recalculated). Markdown is rendered with
raw HTML escaped, images dropped and links limited to http(s) and site paths.
Called by make_pages.py; returns the page paths for sitemap.xml and adds the last 2 days to news-sitemap.xml.
"""
import html
import json
import os
import re
import shutil
import urllib.parse
from datetime import datetime, timedelta

import markdown

import news
import sitebar

ROOT = news.ROOT
SITE = news.SITE
IST = news.IST
BASE = "khedut-samachar"
SHOW_DAYS = 30  # stories listed on the index; older pages stay up while they are in the archive

CAT = {"market": "બજાર", "policy": "નીતિ", "scheme": "યોજના", "weather-crop": "હવામાન અને પાક", "trade": "વેપાર",
       "agri-business": "કૃષિ વ્યવસાય"}
CAT_COL = {"market": ("#e6f3ea", "#1b5632"), "policy": ("#eaf1fc", "#1d3e72"), "scheme": ("#fff4d6", "#6b4a00"),
           "weather-crop": ("#e3f2fb", "#0d4a6e"), "trade": ("#f3e9f8", "#5a2a72"), "agri-business": ("#fdeee3", "#7a3b0c")}
# ids the edition may use that differ from the site's district slugs
ALIAS = {"devbhumi-dwarka": "devbhoomi-dwarka", "dwarka": "devbhoomi-dwarka", "kachchh": "kutch", "kachh": "kutch",
         "ahmadabad": "ahmedabad", "panchmahals": "panchmahal", "dangs": "dang", "the-dangs": "dang", "chhotaudaipur": "chhota-udaipur",
         "banas-kantha": "banaskantha", "sabar-kantha": "sabarkantha", "mahesana": "mehsana", "vav": "vav-tharad"}
REGION = {
    "saurashtra": ("સૌરાષ્ટ્ર", ["rajkot", "jamnagar", "devbhoomi-dwarka", "porbandar", "junagadh", "gir-somnath", "amreli", "bhavnagar",
                                 "botad", "morbi", "surendranagar"]),
    "north-gujarat": ("ઉત્તર ગુજરાત", ["banaskantha", "vav-tharad", "patan", "mehsana", "sabarkantha", "aravalli", "gandhinagar"]),
    "central-gujarat": ("મધ્ય ગુજરાત", ["ahmedabad", "kheda", "anand", "vadodara", "panchmahal", "dahod", "mahisagar", "chhota-udaipur"]),
    "south-gujarat": ("દક્ષિણ ગુજરાત", ["bharuch", "narmada", "surat", "tapi", "navsari", "valsad", "dang"]),
}
CROP = {"kapas": "કપાસ", "cotton": "કપાસ", "magfali": "મગફળી", "groundnut": "મગફળી", "jiru": "જીરું", "cumin": "જીરું",
        "ghau": "ઘઉં", "wheat": "ઘઉં", "eranda": "એરંડા", "erando": "એરંડા", "castor": "એરંડા", "rayado": "રાયડો", "mustard": "રાયડો",
        "chana": "ચણા", "batata": "બટાટા", "potato": "બટાટા", "tameta": "ટામેટા", "tomato": "ટામેટા", "dungli": "ડુંગળી",
        "onion": "ડુંગળી", "lasan": "લસણ", "garlic": "લસણ", "keri": "કેરી", "mango": "કેરી", "kel": "કેળ", "banana": "કેળ",
        "shakbhaji": "શાકભાજી", "vegetables": "શાકભાજી", "bajri": "બાજરી", "bajra": "બાજરી", "tal": "તલ", "sesame": "તલ",
        "variyali": "વરિયાળી", "fennel": "વરિયાળી", "dhana": "ધાણા", "coriander": "ધાણા", "isabgol": "ઇસબગુલ", "tuver": "તુવેર",
        "mag": "મગ", "adad": "અડદ", "makai": "મકાઈ", "maize": "મકાઈ", "jowar": "જુવાર", "dangar": "ડાંગર", "paddy": "ડાંગર",
        "sherdi": "શેરડી", "sugarcane": "શેરડી", "soybean": "સોયાબીન", "marcha": "મરચાં", "chilli": "મરચાં", "dudh": "દૂધ",
        "milk": "દૂધ", "pashu": "પશુ", "livestock": "પશુ", "machhi": "માછલી", "fish": "માછલી", "khatar": "ખાતર", "fertiliser": "ખાતર"}
MON_S = ["જાન્યુ.", "ફેબ્રુ.", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઓગસ્ટ", "સપ્ટે.", "ઓક્ટો.", "નવે.", "ડિસે."]


def e(s):
    return html.escape(str(s or ""))


def dshort(d):
    t = datetime.strptime(d[:10], "%Y-%m-%d")
    return f"{t.day} {MON_S[t.month - 1]}"


def md(text):
    """Markdown with any raw HTML shown as text, no images, and only http(s) or site links."""
    out = markdown.markdown(html.escape(text or "", quote=False), extensions=["sane_lists"])
    out = re.sub(r"<img[^>]*>", "", out)

    def link(m):
        href = html.unescape(m.group(1))
        if href.startswith("/") and not href.startswith("//"):
            return f'<a href="{e(href)}">'
        if re.match(r"https?://", href):
            return f'<a href="{e(href)}" target="_blank" rel="noopener">'
        return "<a>"
    return re.sub(r'<a href="([^"]*)"[^>]*>', link, out)


def places(a, names):
    """(set of district slugs, or {"gujarat"} for statewide; Gujarati label)."""
    raw = [ALIAS.get(str(x).strip().lower(), str(x).strip().lower()) for x in (a.get("districts") or ["gujarat"])]
    if not raw or "gujarat" in raw:
        return {"gujarat"}, "આખું ગુજરાત"
    ds, lab = set(), []
    for x in raw:
        if x in REGION:
            ds.update(REGION[x][1])
            lab.append(REGION[x][0])
        elif x in names:
            ds.add(x)
    # name a region once, then the districts outside it
    inreg = set().union(*[set(REGION[x][1]) for x in raw if x in REGION]) if any(x in REGION for x in raw) else set()
    rest = [names[x] for x in raw if x in names and x not in inreg]
    lab += rest
    if not ds:
        return {"gujarat"}, "આખું ગુજરાત"
    label = ", ".join(lab[:3]) + (f" +{len(lab) - 3}" if len(lab) > 3 else "")
    return ds, label


def crops_gu(a):
    seen, out = set(), []
    for c in a.get("crops") or []:
        g = CROP.get(str(c).lower())
        if g and g not in seen:
            seen.add(g)
            out.append(g)
    return out


def deadline_badge(d, today):
    """Static badge (the page JS recomputes it on the reader's own date). Red: last day or the day before,
    amber: 3 days, normal: up to 7 days and later; grey: મુદત પૂરી."""
    if not d:
        return ""
    left = (datetime.strptime(d, "%Y-%m-%d").date() - today).days
    if left < 0:
        cls, txt = "x", "મુદત પૂરી"
    elif left == 0:
        cls, txt = "r", "આજે છેલ્લો દિવસ"
    elif left == 1:
        cls, txt = "r", "આવતીકાલે છેલ્લો દિવસ"
    elif left <= 3:
        cls, txt = "a", f"{left} દિવસ બાકી"
    else:
        cls, txt = "n", f"{left} દિવસ બાકી" if left <= 7 else ""
    return (f'<span class="ksdl ksdl-{cls}" data-dl="{e(d)}">⏰ છેલ્લી તારીખ {e(dshort(d))}'
            f'{" · " + txt if txt else ""}</span>')


CSS = """
.kschips{display:flex;gap:8px;overflow-x:auto;padding:2px 0 8px;margin:0 -2px;scrollbar-width:none}.kschips::-webkit-scrollbar{display:none}
.kschips button{flex:none;border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:9px 15px;font:inherit;font-size:16px;font-weight:600;color:var(--ink);cursor:pointer;min-height:44px}
.kschips button.on{background:var(--band);border-color:var(--band);color:#fff}
.ksf{display:flex;gap:10px;flex-wrap:wrap;margin:4px 0 12px}.ksf label{font-size:15px;color:var(--mut);display:flex;flex-direction:column;gap:3px;flex:1 1 150px}
.ksf select{font:inherit;font-size:17px;padding:10px 12px;border:1.5px solid var(--line);border-radius:12px;background:#fff;min-height:46px;color:var(--ink)}
.ksed{font-size:15px;color:var(--mut);margin:0 0 12px;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.ksold{background:#fdeceb;color:#8a1c12;font-weight:700;border-radius:999px;padding:3px 10px;font-size:14px}
.kssam{background:#fff4d6;color:#6b4a00;font-weight:700;border-radius:999px;padding:3px 10px;font-size:14px}
.kswarn{background:#fff8e1;border:2px solid #e9b61b;border-radius:12px;padding:10px 14px;margin:0 0 14px;font-size:16px}
.ksc{display:block;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin:0 0 12px;text-decoration:none;color:inherit}
.ksc h2,.ksc h3{margin:6px 0 4px;line-height:1.35;color:var(--ink)}.ksc h3{font-size:20px}.ksc h2{font-size:25px}
.ksc p{margin:4px 0 6px;font-size:17px;color:#3a463e;line-height:1.55}.ksc.lead{border:2px solid var(--band);padding:18px}
.ksm{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:14px;color:var(--mut)}
.kscat{font-weight:700;border-radius:999px;padding:2px 10px;font-size:13px}
.ksdl{font-weight:700;border-radius:999px;padding:2px 10px;font-size:13px;background:#eef1ef;color:#2c3a31}
.ksdl-r{background:#c62828;color:#fff}.ksdl-a{background:#f5b700;color:#2b1d00}.ksdl-x{background:#d5d9d6;color:#3d4a42}
.ksnone{background:#fff;border:1px dashed var(--line);border-radius:14px;padding:16px;text-align:center;color:var(--mut)}
.ksh{font-size:21px;margin:22px 0 10px}
.kslead{font-size:20px;line-height:1.6;color:#2c3a31;font-weight:600;margin:8px 0 14px}
.fbox{background:#fff8e1;border:2px solid #e9b61b;border-left-width:8px;border-radius:14px;padding:12px 16px;margin:22px 0}
.fbox h2{margin:0 0 6px;font-size:22px;color:#5a3d00}.fbox p{margin:6px 0}
.kssrc{font-size:16px}.kssrc li{margin:6px 0}
.ksnote{font-size:15px;color:var(--mut);border-top:1px solid var(--line);padding-top:10px;margin-top:20px}
.pic{background:#eaf1fc;color:#1d3e72}
"""

# The badge and "old" label follow the reader's own date (the page itself is built every hour).
DATE_JS = r"""<script>(function(){
var t=new Date(Date.now()+19800000).toISOString().slice(0,10),T=Date.parse(t+'T00:00:00Z');
var M=['જાન્યુ.','ફેબ્રુ.','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઓગસ્ટ','સપ્ટે.','ઓક્ટો.','નવે.','ડિસે.'];
function ds(d){return (+d.slice(8,10))+' '+M[+d.slice(5,7)-1]}
document.querySelectorAll('[data-dl]').forEach(function(b){var d=b.getAttribute('data-dl'),n=Math.round((Date.parse(d+'T00:00:00Z')-T)/864e5),c,x;
 if(n<0){c='x';x='મુદત પૂરી'}else if(n===0){c='r';x='આજે છેલ્લો દિવસ'}else if(n===1){c='r';x='આવતીકાલે છેલ્લો દિવસ'}else if(n<=3){c='a';x=n+' દિવસ બાકી'}else{c='n';x=n<=7?n+' દિવસ બાકી':''}
 b.className='ksdl ksdl-'+c;b.textContent='⏰ છેલ્લી તારીખ '+ds(d)+(x?' · '+x:'')});
document.querySelectorAll('[data-edate]').forEach(function(b){var d=b.getAttribute('data-edate');if(d<t||b.getAttribute('data-estatus')==='stale'){b.hidden=false;b.textContent='જૂના સમાચાર · '+ds(d)}});
})();</script>"""

FILTER_JS = r"""<script>(function(){
var cards=[].slice.call(document.querySelectorAll('.ksc[data-cat]')),cat='',dist='',crop='',none=document.getElementById('ksNone');
try{var s=localStorage.getItem('gw-ksd');if(s!==null)dist=s}catch(e){}
var sel=document.getElementById('ksDist'),cs=document.getElementById('ksCrop');if(sel){if([].some.call(sel.options,function(o){return o.value===dist}))sel.value=dist;else dist=''}
function apply(){var n=0;cards.forEach(function(c){var ds=' '+c.getAttribute('data-d')+' ',ok=(!cat||c.getAttribute('data-cat')===cat)&&(!dist||ds.indexOf(' gujarat ')>=0||ds.indexOf(' '+dist+' ')>=0)&&(!crop||(' '+c.getAttribute('data-crop')+' ').indexOf(' '+crop+' ')>=0);c.hidden=!ok;if(ok)n++});
 document.querySelectorAll('.ksgrp').forEach(function(g){g.hidden=!g.querySelector('.ksc:not([hidden])')});if(none)none.hidden=n>0}
document.querySelectorAll('#ksCat button').forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-v');document.querySelectorAll('#ksCat button').forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});apply()})});
if(sel)sel.addEventListener('change',function(){dist=sel.value;try{localStorage.setItem('gw-ksd',dist)}catch(e){}apply()});
if(cs)cs.addEventListener('change',function(){crop=cs.value;apply()});apply();
})();</script>"""

# Share the story as a picture (WhatsApp status / groups): drawn on the phone, nothing is uploaded.
PIC_JS = r"""<script>(function(){var b=document.getElementById('ksPic');if(!b)return;var A=JSON.parse(document.getElementById('ksPicData').textContent);
function lines(c,t,w,max){var ws=String(t).split(/\s+/),out=[],cur='';ws.forEach(function(x){var y=cur?cur+' '+x:x;if(c.measureText(y).width>w&&cur){out.push(cur);cur=x}else cur=y});if(cur)out.push(cur);
 if(out.length>max){out=out.slice(0,max);out[max-1]=out[max-1].replace(/\s*\S*$/,'')+' …'}return out}
function rr(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
async function draw(){var F='"Hind Vadodara","Noto Sans Gujarati",sans-serif';try{await Promise.all([document.fonts.load('700 60px "Hind Vadodara"'),document.fonts.load('600 36px "Hind Vadodara"')])}catch(e){}
 var W=1080,H=1350,o=document.createElement('canvas');o.width=W;o.height=H;var c=o.getContext('2d');
 c.fillStyle='#f3f7f2';c.fillRect(0,0,W,H);c.fillStyle='#1b5632';c.fillRect(0,0,W,150);
 c.fillStyle='#fff';c.font='700 46px '+F;c.fillText('ગુજરાત હવામાન · ખેડૂત સમાચાર',60,92);
 var y=230;c.font='700 32px '+F;var cw=c.measureText(A.cat).width+44;c.fillStyle=A.cc[0];rr(c,60,y-44,cw,60,30);c.fill();c.fillStyle=A.cc[1];c.fillText(A.cat,82,y-3);
 c.fillStyle='#55625a';c.font='600 30px '+F;c.fillText(A.when,60+cw+24,y-4);y+=70;
 c.fillStyle='#16231b';c.font='700 62px '+F;lines(c,A.title,W-120,6).forEach(function(l){c.fillText(l,60,y);y+=84});y+=10;
 c.fillStyle='#2c3a31';c.font='500 38px '+F;lines(c,A.sum,W-120,5).forEach(function(l){c.fillText(l,60,y);y+=56});y+=26;
 if(A.box){c.font='500 34px '+F;var bl=lines(c,A.box,W-180,Math.max(1,Math.min(5,Math.floor((H-200-y-80)/50)))),bh=80+bl.length*50;
  c.fillStyle='#fff8e1';rr(c,60,y,W-120,bh,24);c.fill();c.fillStyle='#e9b61b';c.fillRect(60,y,12,bh);
  c.fillStyle='#5a3d00';c.font='700 36px '+F;c.fillText('👨‍🌾 ખેડૂત માટે અર્થ',96,y+56);c.fillStyle='#3a2a00';c.font='500 34px '+F;bl.forEach(function(l,i){c.fillText(l,96,y+110+i*50)})}
 c.fillStyle='#1b5632';c.fillRect(0,H-110,W,110);c.fillStyle='#fff';c.font='700 36px '+F;c.fillText('gujarathavaman.in/khedut-samachar',60,H-44);
 return new Promise(function(r){o.toBlob(r,'image/png')})}
b.addEventListener('click',async function(){var t=b.innerHTML;b.textContent='ચિત્ર બને છે…';try{var bl=await draw(),f=new File([bl],A.id+'.png',{type:'image/png'});
 if(navigator.canShare&&navigator.canShare({files:[f]})){await navigator.share({files:[f],text:A.title+'\n'+location.href})}
 else{var a=document.createElement('a');a.href=URL.createObjectURL(bl);a.download=A.id+'.png';document.body.appendChild(a);a.click();a.remove()}
 try{goatcounter.count({path:'ks-picture',title:'ks-picture',event:true})}catch(e){}}catch(e){}b.innerHTML=t})})();</script>"""

AUDIO = news.AUDIO_JS.replace("'.art > p, .art > h2, .art > ul > li'",
                              "'.kslead, .art > p, .art > h2, .art > ul > li, .art > ol > li, .fbox h2, .fbox p, .fbox li'")


def card(a, names, today, lead=False):
    ds, plab = places(a, names)
    bg, fg = CAT_COL.get(a["category"], ("#eef1ef", "#16231b"))
    h = "h2" if lead else "h3"
    cg = " ".join(sorted({str(c).lower() for c in a.get("crops") or []}))
    return (f'<a class="ksc{" lead" if lead else ""}" href="/{BASE}/{e(a["id"])}/" data-cat="{e(a["category"])}" data-d="{e(" ".join(sorted(ds)))}" data-crop="{e(cg)}">'
            f'<div class="ksm"><span class="kscat" style="background:{bg};color:{fg}">{e(CAT.get(a["category"], a["category"]))}</span>'
            f'<span>📍 {e(plab)}</span>{deadline_badge(a.get("deadline"), today)}</div>'
            f'<{h}>{e(a["title_gu"])}</{h}><p>{e(a["summary_gu"])}</p>'
            f'<div class="ksm">🕗 {e(news.when(a["published"]))}</div></a>')


def edition_line(ed, st):
    if not ed:
        return ""
    d = ed.get("date") or ed.get("published_at", "")[:10]
    lab = ('<span class="kssam">નમૂના આવૃત્તિ</span>' if ed.get("status") == "sample" else "")
    return (f'<p class="ksed">🗞️ આવૃત્તિ: <b>{e(news.when(ed.get("published_at") or d + "T07:00:00+05:30"))}</b>{lab}'
            f'<span class="ksold" data-edate="{e(d)}" data-estatus="{e(ed.get("status"))}" hidden></span></p>'
            + ("" if st.get("ok") else f'<p class="kswarn">⚠️ તાજી આવૃત્તિ મળી નથી (ચકાસ્યું: {e(news.when(st["checked_at"]))}). '
                                        f'છેલ્લી મળેલી આવૃત્તિ બતાવી છે; તેની તારીખ ઉપર લખી છે.</p>'))


def build(dists):
    names = {d[0]: d[2] for d in dists}
    try:
        st = json.load(open(os.path.join(ROOT, "data", "khedut_news.json"), encoding="utf-8"))
    except Exception:  # noqa: BLE001
        st = {"ok": False, "checked_at": datetime.now(IST).isoformat(timespec="seconds"), "edition": None}
    try:
        arc = json.load(open(os.path.join(ROOT, "data", "khedut_news_archive.json"), encoding="utf-8"))["articles"]
    except Exception:  # noqa: BLE001
        arc = {}
    ed = st.get("edition") or None
    cur = {a["id"]: a for a in (ed or {}).get("articles") or [] if not a.get("withdrawn")}
    allart = dict(arc)
    allart.update(cur)
    now = datetime.now(IST)
    today = now.date()
    byd = sorted(allart.values(), key=lambda a: a["published"], reverse=True)
    listed = [a for a in byd if a["id"] in cur or datetime.fromisoformat(a["published"]) >= now - timedelta(days=SHOW_DAYS)]
    curl = [a for a in listed if a["id"] in cur]
    older = [a for a in listed if a["id"] not in cur]

    out = os.path.join(ROOT, BASE)
    if os.path.isdir(out):  # pages of stories that left the archive go; the 404 page covers them
        for sub in os.listdir(out):
            if os.path.isdir(os.path.join(out, sub)) and sub not in allart:
                shutil.rmtree(os.path.join(out, sub))
    os.makedirs(out, exist_ok=True)
    head = news.og("ખેડૂત સમાચાર | ગુજરાત હવામાન", "ખેડૂતની નજરે બજાર, નીતિ, યોજના અને હવામાનના સમાચાર, ગુજરાતીમાં.") + f"<style>{CSS}</style>"

    # ---- index
    body = ('<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › ખેડૂત સમાચાર</p><h1>📰 ખેડૂત સમાચાર</h1>'
            '<p class="meta">બજાર, નીતિ, યોજના અને હવામાનના સમાચાર: દરેક સમાચારમાં “ખેડૂત માટે અર્થ”. સવારે અને સાંજે નવી આવૃત્તિ.</p>')
    body += edition_line(ed, st)
    if listed:
        cats = [c for c in CAT if any(a["category"] == c for a in listed)]
        body += ('<div class="kschips" id="ksCat" role="group" aria-label="વિભાગ"><button type="button" class="on" data-v="" aria-pressed="true">બધા</button>'
                 + "".join(f'<button type="button" data-v="{c}" aria-pressed="false">{e(CAT[c])}</button>' for c in cats) + "</div>")
        crops = sorted({str(c).lower() for a in listed for c in a.get("crops") or [] if str(c).lower() in CROP}, key=lambda c: CROP[c])
        cropopt, seen = "", set()
        for c in crops:  # one entry per Gujarati name (kapas and cotton are the same crop)
            if CROP[c] in seen:
                continue
            seen.add(CROP[c])
            cropopt += f'<option value="{c}">{e(CROP[c])}</option>'
        body += ('<div class="ksf"><label>જિલ્લો<select id="ksDist"><option value="">બધા જિલ્લા</option>'
                 + "".join(f'<option value="{d[0]}">{e(d[2])}</option>' for d in sorted(dists, key=lambda d: d[2])) + "</select></label>"
                 + (f'<label>પાક<select id="ksCrop"><option value="">બધા પાક</option>{cropopt}</select></label>' if len(seen) > 1 else "")
                 + "</div>")
        if curl:
            body += '<div class="ksgrp">' + card(curl[0], names, today, lead=True) + "".join(card(a, names, today) for a in curl[1:]) + "</div>"
        if older:
            body += '<div class="ksgrp"><h2 class="ksh">અગાઉના સમાચાર</h2>' + "".join(card(a, names, today) for a in older) + "</div>"
        body += '<p class="ksnone" id="ksNone" hidden>આ પસંદગી માટે હાલ કોઈ સમાચાર નથી. બીજો વિભાગ કે “બધા જિલ્લા” પસંદ કરો.</p>'
    else:
        body += ('<p class="ksnone">હાલ ખેડૂત સમાચાર ઉપલબ્ધ નથી. નવી આવૃત્તિ મળતાં જ અહીં દેખાશે.<br>'
                 'ત્યાં સુધી <a href="/bajar-bhav/">આજના બજારભાવ</a> અને <a href="/khedut-subsidy/">ખેડૂત સબસિડી</a> જુઓ.</p>')
    body += ('<p class="ksnote">ગુજરાત હવામાન ડેસ્ક. દરેક સમાચાર નીચે મૂળ સ્ત્રોતની લિંક છે. ભાવ, યોજના કે તારીખ માટે '
             'હંમેશાં સત્તાવાર પોર્ટલ કે યાર્ડમાં ખાતરી કરો. આ સરકારી વેબસાઇટ નથી.</p>')
    body += DATE_JS + FILTER_JS
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "ખેડૂત સમાચાર", "url": f"{SITE}{BASE}/", "inLanguage": "gu",
          "publisher": news.ORG, "mainEntity": {"@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "url": f"{SITE}{BASE}/{a['id']}/"} for i, a in enumerate(listed[:20])]}}
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(news.page(
        "ખેડૂત સમાચાર: બજાર, નીતિ, યોજના અને હવામાન | ગુજરાત હવામાન",
        "ગુજરાતના ખેડૂતો માટે ગુજરાતીમાં સમાચાર: બજારભાવ, ટેકાના ભાવ, સરકારી યોજના, છેલ્લી તારીખ અને હવામાનની પાક પર અસર.",
        f"{SITE}{BASE}/", head + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>', body))

    # ---- one page per story
    urls = [BASE]
    for a in byd:
        url = f"{SITE}{BASE}/{a['id']}/"
        ds, plab = places(a, names)
        bg, fg = CAT_COL.get(a["category"], ("#eef1ef", "#16231b"))
        upd = a.get("updated") or a["published"]
        cg = crops_gu(a)
        meta = f'પ્રકાશિત: {e(news.when(a["published"]))}' + (f' · અપડેટ: {e(news.when(upd))}' if upd[:16] != a["published"][:16] else "")
        def score(b):
            pb = places(b, names)[0]
            return (2 * (b["category"] == a["category"]) + len(set(b.get("crops") or []) & set(a.get("crops") or []))
                    + (1 if (pb & ds) or "gujarat" in pb or "gujarat" in ds else 0), b["published"])
        rel = sorted((b for b in listed if b["id"] != a["id"]), key=score, reverse=True)[:3]
        share = "https://wa.me/?text=" + urllib.parse.quote(f"{a['title_gu']}\n\n{a['summary_gu']}\n\n{url}")
        srcs = "".join(f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["name"])}</a></li>'
                       for s in a["sources"] if isinstance(s, dict) and str(s.get("url", "")).startswith("http"))
        picd = json.dumps({"id": a["id"], "title": a["title_gu"], "sum": a["summary_gu"], "cat": CAT.get(a["category"], a["category"]),
                           "cc": [bg, fg], "when": news.when(a["published"]),
                           "box": re.sub(r"[*_#>`\[\]]|\(https?://[^)]*\)", "", a["farmer_box_gu_md"]).strip()}, ensure_ascii=False).replace("</", "<\\/")
        old = a["id"] not in cur
        sample = a.get("edition_status") == "sample" or (not old and (ed or {}).get("status") == "sample")
        b = (f'<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › <a href="/{BASE}/">ખેડૂત સમાચાર</a> › {e(CAT.get(a["category"], a["category"]))}</p>'
             f'<div class="ksm" style="margin-top:8px"><span class="kscat" style="background:{bg};color:{fg}">{e(CAT.get(a["category"], a["category"]))}</span>'
             f'<span>📍 {e(plab)}</span>{" · 🌱 " + e(", ".join(cg)) if cg else ""}{deadline_badge(a.get("deadline"), today)}</div>'
             f'<h1>{e(a["title_gu"])}</h1><p class="meta">{meta}'
             f'{" · <span class=kssam>નમૂના આવૃત્તિ</span>" if sample else ""}'
             f' <span class="ksold" data-edate="{e(a["published"][:10])}" data-estatus="" hidden></span></p>'
             f'<p class="kslead">{e(a["summary_gu"])}</p>'
             f'<div class="btns top"><button type="button" class="btn home spk-a" id="listen">{news.SPK} સાંભળો</button>'
             f'<button type="button" class="btn stop" id="listenStop" hidden>■ બંધ કરો</button>'
             f'<a class="btn wa" href="{share}" target="_blank" rel="noopener">{news.WA} WhatsApp</a>'
             f'<button type="button" class="btn pic" id="ksPic">🖼️ ચિત્ર તરીકે મોકલો</button></div>'
             '<p class="meta" id="novoice" hidden>આ ફોનમાં ગુજરાતી અવાજ નથી. ફોનના Settings માં “Text-to-speech” શોધો → Speech Services by Google → Install voice data → ગુજરાતી ડાઉનલોડ કરો.</p>'
             f'<div class="art">{md(a["body_gu_md"])}</div>'
             f'<div class="fbox"><h2>👨‍🌾 ખેડૂત માટે અર્થ</h2>{md(a["farmer_box_gu_md"])}</div>'
             + (f'<h2>સ્ત્રોત</h2><ul class="kssrc">{srcs}</ul>' if srcs else "")
             + '<p class="ksnote">ગુજરાત હવામાન ડેસ્ક, ઉપરના સ્ત્રોતોના આધારે. ભાવ, યોજના કે છેલ્લી તારીખ માટે સત્તાવાર પોર્ટલ કે યાર્ડમાં ખાતરી કરો. આ સરકારી વેબસાઇટ નથી.</p>'
             + (('<h2 class="ksh">આ પણ વાંચો</h2>' + "".join(card(r, names, today) for r in rel)) if rel else "")
             + f'<div class="btns"><a class="btn home" href="/{BASE}/">📰 બધા ખેડૂત સમાચાર</a> <a class="btn home" href="/bajar-bhav/">📈 બજારભાવ</a></div>'
             + f'<script type="application/json" id="ksPicData">{picd}</script>' + DATE_JS + PIC_JS + AUDIO)
        lda = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": a["title_gu"][:110], "description": a["summary_gu"],
               "datePublished": a["published"], "dateModified": upd, "inLanguage": "gu", "mainEntityOfPage": url,
               "image": [SITE + "icons/share-1200x630.png"], "author": {"@type": "Organization", "name": "ગુજરાત હવામાન", "url": SITE + "about/"},
               "publisher": news.ORG, "articleSection": CAT.get(a["category"], a["category"]),
               "isBasedOn": [s["url"] for s in a["sources"] if isinstance(s, dict) and str(s.get("url", "")).startswith("http")]}
        crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "ખેડૂત સમાચાર", "item": f"{SITE}{BASE}/"},
            {"@type": "ListItem", "position": 3, "name": a["title_gu"][:110], "item": url}]}
        os.makedirs(os.path.join(out, a["id"]), exist_ok=True)
        open(os.path.join(out, a["id"], "index.html"), "w", encoding="utf-8").write(news.page(
            f"{a['title_gu']} | ખેડૂત સમાચાર", a["summary_gu"], url,
            news.og(a["title_gu"], a["summary_gu"]).replace('content="website"', 'content="article"')
            + f'<meta property="article:published_time" content="{e(a["published"])}"><meta property="article:modified_time" content="{e(upd)}">'
            + f"<style>{CSS}</style>" + ('<meta name="robots" content="noindex">' if sample else "")
            + f'<script type="application/ld+json">{json.dumps(lda, ensure_ascii=False)}</script>'
            + f'<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>', b))
        if not sample:
            urls.append(f"{BASE}/{a['id']}")

    # ---- teaser for the home and district pages
    tz = {"ok": bool(st.get("ok")), "checked_at": st.get("checked_at"),
          "date": (ed or {}).get("date"), "published_at": (ed or {}).get("published_at"), "status": (ed or {}).get("status"),
          "items": [{"id": a["id"], "t": a["title_gu"], "s": a["summary_gu"], "c": a["category"], "cl": CAT.get(a["category"], a["category"]),
                     "d": sorted(places(a, names)[0]), "pl": places(a, names)[1], "dl": a.get("deadline"), "p": a["published"]}
                    for a in listed[:12]]}
    json.dump(tz, open(os.path.join(ROOT, "data", "khedut_teaser.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    # ---- Google News sitemap: add stories from the last 2 days next to the weather articles
    nsp = os.path.join(ROOT, "news-sitemap.xml")
    recent = [a for a in byd if datetime.fromisoformat(a["published"]) >= now - timedelta(days=2) and a.get("edition_status") != "sample"
              and not (a["id"] in cur and (ed or {}).get("status") == "sample")]
    if recent and os.path.exists(nsp):
        x = open(nsp, encoding="utf-8").read()
        add = "".join(f'  <url><loc>{SITE}{BASE}/{a["id"]}/</loc><news:news><news:publication><news:name>ગુજરાત હવામાન</news:name>'
                      f'<news:language>gu</news:language></news:publication><news:publication_date>{a["published"]}</news:publication_date>'
                      f'<news:title>{html.escape(a["title_gu"])}</news:title></news:news></url>\n' for a in recent)
        open(nsp, "w", encoding="utf-8").write(x.replace("</urlset>", add + "</urlset>"))
    return urls
