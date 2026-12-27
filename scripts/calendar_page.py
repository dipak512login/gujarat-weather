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
    css = """.ctl{margin:12px 0}.ctl select{font:inherit;font-size:18px;padding:9px 11px;border:2px solid #cfd8d2;border-radius:10px;width:100%;background:#fff}
.dsec{background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 14px;margin:12px 0}.dsec h2{margin:4px 0 8px;font-size:20px}
.js .dsec{display:none}.js .dsec.on{display:block}.ct{width:100%;border-collapse:collapse;font-size:16px}.ct th,.ct td{text-align:left;vertical-align:top;padding:8px 6px;border-top:1px solid var(--line);line-height:1.5}
.ct th{width:34%;font-weight:800}.now[hidden]{display:none!important}.now{display:block;margin-top:4px;background:#1b5632;color:#fff;border-radius:999px;padding:2px 9px;font-size:12px;width:max-content}
.na,.fb{background:#f3f6f3;border-radius:10px;padding:8px 10px;font-size:15px}.lk{font-size:15px}.bx{background:#fff8e1;border:2px solid #e9b61b;border-radius:14px;padding:10px 14px;margin:12px 0}.bx p{margin:4px 0;font-size:16px}
.fq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:8px 0}.fq summary{font-weight:700;cursor:pointer}"""
    js = """document.documentElement.classList.add('js');(function(){const sel=document.getElementById('dsel');let d=null;try{d=localStorage.getItem('gw-d')}catch(e){}
const h=(location.hash.match(/^#d-([a-z-]+)/)||[])[1];if(h)d=h;if(!d||!document.getElementById('d-'+d))d='ahmedabad';sel.value=d;
const n=new Date(),t=Math.round((Date.UTC(2025,n.getMonth(),n.getDate())-Date.UTC(2025,0,1))/864e5)+1;
document.querySelectorAll('tr[data-w]').forEach(r=>{const w=JSON.parse(r.dataset.w);if(w.some(([s,e])=>e==null?(t>=s&&t<s+7):(s<=e?(t>=s&&t<=e):(t>=s||t<=e))))r.querySelector('.now').hidden=false});
function show(){document.querySelectorAll('.dsec').forEach(x=>x.classList.toggle('on',x.dataset.d===sel.value));try{localStorage.setItem('gw-d',sel.value)}catch(e){}}
sel.addEventListener('change',()=>{show();history.replaceState(null,'','#d-'+sel.value)});show()})();"""
    body = f"""<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › વાવેતર કેલેન્ડર</p>
<h1>🗓️ ગુજરાત પાક વાવેતર કેલેન્ડર: જિલ્લા પ્રમાણે વાવણીનો સમય</h1>
<div class="bx"><p>તમારો જિલ્લો પસંદ કરો: મુખ્ય પાકનો <b>વાવણીનો સામાન્ય સમય</b>, પિયત અને બિનપિયત અલગ. જે પાકનો સમય અત્યારે ચાલે છે તેના પર “હાલ વાવણી સમય” લખેલું દેખાશે.</p>
<p>સ્ત્રોત: ICAR-CRIDA અને કૃષિ યુનિવર્સિટીઓની જિલ્લા કૃષિ આકસ્મિક યોજના. વરસાદ મોડો કે વહેલો હોય તો સમય બદલાય; વાવણીનો નિર્ણય વરસાદ અને જમીનના ભેજ પ્રમાણે કરો.</p></div>
<div class="ctl"><label for="dsel"><b>જિલ્લો:</b></label><select id="dsel">{''.join(opts)}</select></div>
{''.join(secs)}
<h2>❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="fq">{''.join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)}</div>
<p class="meta">સ્ત્રોત: <a href="{e(cal['source_url'])}" target="_blank" rel="noopener">ICAR-CRIDA District Agriculture Contingency Plans</a>, વિભાગ 1.12 (વાવણીનો સામાન્ય સમય). કાપણીનો સમય આ યોજનામાં નથી, એટલે અહીં બતાવ્યો નથી. ભૂલ દેખાય તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p>
<script>{js}</script>"""
    os.makedirs(os.path.join(ROOT, SLUG), exist_ok=True)
    open(os.path.join(ROOT, SLUG, "index.html"), "w", encoding="utf-8").write(news.page(
        "ગુજરાત પાક વાવેતર કેલેન્ડર: જિલ્લા પ્રમાણે કપાસ, મગફળી, ઘઉં, જીરું વાવણીનો સમય | Crop Sowing Calendar",
        "ગુજરાતના દરેક જિલ્લા માટે કપાસ, મગફળી, ઘઉં, જીરું, ચણા, બાજરી, એરંડા અને વધુ પાકનો વાવણીનો સામાન્ય સમય, પિયત અને બિનપિયત. સ્ત્રોત: ICAR જિલ્લા યોજના.",
        URL, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{css}</style>', body))
    return [SLUG]
