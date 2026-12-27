"""Build the APMC price pages from data/mandi.json and data/mandi_hist.json (scripts/fetch_mandi.py):

  /bajar-bhav/              all yards by region: search, "my yard" kept on the phone, crop shortcuts
  /bajar-bhav/<yard>/       one yard: every crop with modal, min-max and change since its last report
  /bajar-bhav/<crop>/       one crop across yards (crops reported by 2+ yards)

Rules: every price shows its yard, its report date and the unit (₹ per 20 kg, મણ). An old report is labelled
"છેલ્લો ભાવ" with its date; nothing is called today's price unless the yard reported today. No predictions.
"""
import html
import json
import os
import urllib.parse
from datetime import datetime, timedelta, timezone

import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
BASE = "bajar-bhav"
IST = timezone(timedelta(hours=5, minutes=30))
WD = ["સોમ", "મંગળ", "બુધ", "ગુરુ", "શુક્ર", "શનિ", "રવિ"]
GM = ["જાન્યુ.", "ફેબ્રુ.", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટે.", "ઑક્ટો.", "નવે.", "ડિસે."]
REGIONS = [("north-gujarat", "ઉત્તર ગુજરાત"), ("saurashtra-kutch", "સૌરાષ્ટ્ર અને કચ્છ"), ("central-south-gujarat", "મધ્ય અને દક્ષિણ ગુજરાત")]
MAIN = ["cotton", "groundnut", "cumin", "castor", "wheat", "sesame", "mustard", "bajra", "jowar", "green-gram", "bengal-gram", "red-gram"]
e = html.escape


def dl(iso, wd=False):
    d = datetime.fromisoformat(iso)
    return (f"{WD[d.weekday()]}, " if wd else "") + f"{d.day} {GM[d.month - 1]}"


def rs(v):
    return f"₹{v:,}"


def order(crops):
    rank = {c: i for i, c in enumerate(MAIN)}
    return sorted(crops, key=lambda c: (rank.get(c["id"], 99), c["gu"]))


def change(hist, yard, crop, date):
    """(difference since the yard's previous report within 7 days, that date) and (week change, date)."""
    h = (hist.get(yard) or {}).get(crop) or {}
    cur = h.get(date)
    if cur is None:
        return None, None
    prev = [d for d in sorted(h) if d < date]
    d0 = datetime.fromisoformat(date)
    last = None
    if prev and (d0 - datetime.fromisoformat(prev[-1])).days <= 7:
        last = (cur - h[prev[-1]], prev[-1])
    wk = [d for d in prev if 5 <= (d0 - datetime.fromisoformat(d)).days <= 9]
    week = (cur - h[wk[-1]], wk[-1]) if wk else None
    return last, week


def arrow(x):
    if not x:
        return ""
    v, d = x
    if v == 0:
        return f'<span class="ch eq" title="{e(dl(d))} જેટલો">= સ્થિર</span>'
    return f'<span class="ch {"up" if v > 0 else "dn"}" title="{e(dl(d))} કરતાં">{"▲" if v > 0 else "▼"} {rs(abs(v))}</span>'


CSS = """
.mi{background:#fff8e1;border:2px solid #e9b61b;border-radius:14px;padding:10px 14px;margin:10px 0}.mi p{margin:4px 0;font-size:16px;line-height:1.5}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.chips a{background:#1b5632;color:#fff;border-radius:999px;padding:7px 13px;font-weight:700;font-size:16px;text-decoration:none}
.tools{display:grid;gap:8px;margin:12px 0}.tools input,.tools select{font:inherit;font-size:17px;padding:10px 12px;border:2px solid #cfd8d2;border-radius:12px;width:100%;box-sizing:border-box;background:#fff}
.rg{margin:18px 0 6px;font-size:21px}
.yc{background:#fff;border:1px solid var(--line,#dfe6e1);border-radius:16px;padding:10px 14px 6px;margin:10px 0}.yc.my{border:3px solid #e9b61b;background:#fffdf5}
.yh{display:flex;justify-content:space-between;gap:8px;align-items:baseline;flex-wrap:wrap}.yh h3{margin:0;font-size:19px}.yh h3 a{color:inherit}
.dt{font-size:14px;font-weight:700;border-radius:999px;padding:3px 10px;background:#e3f3e8;color:#17552b;white-space:nowrap}.dt.old{background:#fdeceb;color:#8a2b14}
.yd{font-size:14px;color:#5b6a60;margin:2px 0 6px}
.pr{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:8px 0;border-top:1px solid #eef2ef;align-items:center}
.pr .n{font-size:17px;font-weight:700}.pr .n small{display:block;font-weight:400;font-size:13px;color:#5b6a60}
.pr .v{text-align:right;font-size:19px;font-weight:800}.pr .v small{display:block;font-size:13px;font-weight:400;color:#5b6a60}
.ch{display:inline-block;font-size:13px;font-weight:700;border-radius:6px;padding:1px 6px;margin-top:2px}.ch.up{background:#e3f3e8;color:#17552b}.ch.dn{background:#fdeceb;color:#8a2b14}.ch.eq{background:#eef0f2;color:#3c4a41}
.more{display:block;width:100%;font:inherit;font-weight:700;color:#1b5632;background:#f4f7f5;border:0;border-radius:10px;padding:8px;margin:6px 0;cursor:pointer}
.ya{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}.ya a{font-size:15px;font-weight:700;border-radius:10px;padding:7px 11px;text-decoration:none}
.wa{background:#25d366;color:#08331a}.lk{background:#eef4f0;color:#1b5632}
.hide{display:none}.nf{font-size:16px;background:#f4f7f5;border-radius:12px;padding:10px 12px}
table.ct{width:100%;border-collapse:collapse;font-size:16px}table.ct th,table.ct td{padding:8px 4px;border-bottom:1px solid #e3e9e5;text-align:left;vertical-align:top}
table.ct th{font-size:13px;color:#5b6a60}table.ct td b{font-size:18px}
details.q{border-bottom:1px solid var(--line,#dfe6e1);padding:8px 0}details.q summary{cursor:pointer;font-weight:700;font-size:17px}details.q p{font-size:16px;line-height:1.6}
"""

NOTE = ("<p>💡 ભાવ 20 કિલો (1 મણ) ના છે. <b>મોડલ ભાવ</b> એટલે યાર્ડમાં સૌથી વધુ સોદા થયા તે ભાવ; નીચો-ઊંચો ભાવ ગુણવત્તા પ્રમાણે છે.</p>"
        "<p>⚠️ ભાવ માલની ગુણવત્તા, ભેજ અને હરાજી પ્રમાણે બદલાય છે. <b>વેચતાં પહેલાં યાર્ડમાં ખાતરી કરો.</b> "
        "સ્ત્રોત: Agmarknet (ભારત સરકાર), યાર્ડના છેલ્લા અહેવાલ મુજબ. આ સરકારી વેબસાઇટ નથી.</p>")


def head(title, desc, url, crumbs):
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]},
          {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url, "inLanguage": "gu", "description": desc,
           "dateModified": datetime.now(IST).isoformat(timespec="minutes"), "isPartOf": {"@type": "WebSite", "name": "ગુજરાત હવામાન", "url": SITE}}]
    return (f'<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">'
            f'<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}icons/share-1200x630.png">'
            + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld) + f"<style>{CSS}</style>")


def write(path, title, desc, hd, body):
    os.makedirs(os.path.join(ROOT, path), exist_ok=True)
    open(os.path.join(ROOT, path, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, SITE + path + "/", hd, body))


def row(c, m, hist, extra=""):
    last, week = change(hist, m["id"], c["id"], m["date"])
    wk = f' <span class="ch {"up" if week[0] > 0 else "dn" if week[0] < 0 else "eq"}">અઠવાડિયે {"▲" if week[0] > 0 else "▼" if week[0] < 0 else "="} {rs(abs(week[0]))}</span>' if week else ""
    vn = var_name(c.get("variety"))
    var = f'<small>{e(vn)}</small>' if vn and vn.lower() not in ("other", "local", c["gu"].lower()) else ""
    return (f'<div class="pr" data-c="{e(c["id"])} {e(c["gu"])}"{extra}><div class="n">{e(c["gu"])}{var}</div>'
            f'<div class="v">{rs(c["mo"])}<small>{rs(c["lo"])}–{rs(c["hi"])}</small>{arrow(last)}{wk}</div></div>')


def share_text(m):
    lines = [f"📈 {m['gu']} માર્કેટ યાર્ડના ભાવ ({dl(m['date'])}, ₹ પ્રતિ 20 કિલો)"]
    lines += [f"{c['gu']}: {rs(c['mo'])} ({rs(c['lo'])}–{rs(c['hi'])})" for c in order(m["crops"])[:12]]
    lines += ["વેચતાં પહેલાં યાર્ડમાં ખાતરી કરો.", f"{SITE}{BASE}/{m['id']}/"]
    return "https://wa.me/?text=" + urllib.parse.quote("\n".join(lines))


REF = {"main": None}  # the date most yards reported; set in build()


def stale(m, today):
    """Older than the date most yards reported, or 3+ days old: shown as "છેલ્લો ભાવ" with its date."""
    return ((REF["main"] and m["date"] < REF["main"])
            or (datetime.fromisoformat(today) - datetime.fromisoformat(m["date"])).days >= 3)


def badge(m, today):
    few = (f' <span class="dt old">ફક્ત {len(m["crops"])} પાકનો ભાવ મળ્યો</span>' if len(m.get("crops") or []) <= 2 else "")
    return (f'<span class="dt old">છેલ્લો ભાવ · {e(dl(m["date"]))}</span>' if stale(m, today)
            else f'<span class="dt">{e(dl(m["date"], True))}ના ભાવ</span>') + few


# Agmarknet variety names as sent, cleaned for display (spelling, and names that only repeat the crop)
VAR_FIX = {"cucumbar": "Cucumber", "soyabeen": "", "guaar": "", "bhindi": "", "methi": "", "coriander": "", "methiseeds": "",
           "green chilly": "", "green ginger": "", "sapota": "", "banana - ripe": "Ripe", "jowar ( white)": "White", "jowar (yellow)": "Yellow",
           "desi(whole)": "Desi (Whole)", "shanker 6 (b) 30mm fine": "Shankar-6 (B) 30mm Fine", "coriander seed": "", "cowpea (veg)": "",
           "a-1, green": "A-1 Green", "white (whole)": "White (Whole)", "deshi": "Desi", "deshi red": "Desi Red"}


def var_name(v):
    k = (v or "").strip().lower()
    return VAR_FIX.get(k, (v or "").strip())


def build(dists):
    try:
        D = json.load(open(os.path.join(ROOT, "data", "mandi.json"), encoding="utf-8"))
        hist = json.load(open(os.path.join(ROOT, "data", "mandi_hist.json"), encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return []
    ms = D.get("markets") or []
    if not ms:
        return []
    today = datetime.now(IST).date().isoformat()
    dgu = {s: gu for s, en, gu, *_ in dists}
    dates = [m["date"] for m in ms]
    main_date = max(set(dates), key=dates.count)
    REF["main"] = main_date
    urls = [BASE]

    # ---------- main page ----------
    by_crop = {}
    for m in ms:
        for c in m["crops"]:
            by_crop.setdefault(c["id"], {"gu": c["gu"], "rows": []})["rows"].append((m, c))
    crop_pages = {k: v for k, v in by_crop.items() if len(v["rows"]) >= 2}
    chips = "".join(f'<a href="/{BASE}/{k}/">{e(crop_pages[k]["gu"])}</a>' for k in MAIN if k in crop_pages)
    cards = []
    for rid, rgu in REGIONS:
        yards = [m for m in ms if m["region"] == rid]
        if not yards:
            continue
        cards.append(f'<h2 class="rg">{e(rgu)}</h2>')
        for m in yards:
            cs = order(m["crops"])
            rows = "".join(row(c, m, hist, ' data-x="1"' if i >= 6 else "") for i, c in enumerate(cs))
            more = f'<button type="button" class="more" data-n="{len(cs)}">બધા {len(cs)} પાક જુઓ ▾</button>' if len(cs) > 6 else ""
            cards.append(f'<section class="yc" id="y-{e(m["id"])}" data-y="{e(m["id"])}"><div class="yh"><h3><a href="/{BASE}/{e(m["id"])}/">{e(m["gu"])} યાર્ડ</a></h3>{badge(m, today)}</div>'
                         f'<p class="yd">{e(dgu.get(m["district"], m.get("district_gu", "")))} જિલ્લો · {len(cs)} પાક</p>{rows}{more}'
                         f'<div class="ya"><a class="lk" href="/{BASE}/{e(m["id"])}/">બધા ભાવ →</a><a class="wa" href="{e(share_text(m))}" rel="noopener">WhatsApp પર મોકલો</a></div></section>')
    opts = "".join(f'<option value="{e(m["id"])}">{e(m["gu"])}</option>' for m in sorted(ms, key=lambda m: m["gu"]))
    top = [(k, crop_pages[k]) for k in MAIN if k in crop_pages][:4]
    qa = [("આજના બજાર ભાવ ક્યાંથી આવે છે?", "ભારત સરકારના Agmarknet પોર્ટલ પર દરેક માર્કેટ યાર્ડ જે ભાવ નોંધાવે છે તે. દરેક યાર્ડ સાથે તેના અહેવાલની તારીખ લખેલી છે."),
          ("ભાવ કેટલા કિલોના છે?", "બધા ભાવ 20 કિલો (1 મણ) ના છે. Agmarknet ક્વિન્ટલ (100 કિલો)ના ભાવ આપે છે, તેને 5 વડે ભાગીને મણનો ભાવ બતાવ્યો છે."),
          ("મોડલ ભાવ એટલે શું?", "યાર્ડમાં તે દિવસે સૌથી વધુ સોદા જે ભાવે થયા તે ભાવ. નીચો અને ઊંચો ભાવ માલની ગુણવત્તા પ્રમાણે હોય છે."),
          ("રવિવારે ભાવ કેમ નથી બદલાતા?", "ઘણાં યાર્ડમાં રવિવારે અથવા રજાના દિવસે હરાજી થતી નથી. ત્યારે છેલ્લા કામકાજના દિવસના ભાવ તેની તારીખ સાથે બતાવીએ છીએ.")]
    qa += [(f"{v['gu']}નો ભાવ શું છે?", "; ".join(f"{m['gu']} {rs(c['mo'])} ({dl(m['date'])})" for m, c in sorted(v["rows"], key=lambda x: -x[1]["mo"])[:4]) + " (20 કિલો).") for k, v in top]
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}
    is_today = main_date == today
    title = (f"આજના બજાર ભાવ ગુજરાત ({dl(main_date)})" if is_today else f"બજાર ભાવ ગુજરાત ({dl(main_date)})") + ": માર્કેટ યાર્ડ ભાવ, કપાસ, જીરું, મગફળી | APMC Rates"
    desc = (f"ગુજરાતનાં {len(ms)} માર્કેટ યાર્ડના ભાવ: " + ", ".join(f"{v['gu']} {rs(max(c['mo'] for _, c in v['rows']))}" for _, v in top)
            + f" (20 કિલો, {dl(main_date)}). દરેક પાકનો નીચો, ઊંચો અને મોડલ ભાવ, યાર્ડની તારીખ સાથે.")
    js = r"""
(function(){const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];let my='';try{my=localStorage.getItem('gw-yard')||''}catch(e){}
function mine(){const sel=$('#myy');if(sel)sel.value=my;$$('.yc').forEach(c=>c.classList.toggle('my',c.dataset.y===my));if(my){const c=$('#y-'+my),f=$('#myslot');if(c&&f){f.innerHTML='';f.appendChild(c.cloneNode(true));f.querySelector('.yc').id='';wire(f)}}else if($('#myslot'))$('#myslot').innerHTML=''}
function wire(root){root.querySelectorAll('.more').forEach(b=>{b.onclick=()=>{const c=b.closest('.yc'),o=c.classList.toggle('open');c.querySelectorAll('[data-x]').forEach(r=>r.classList.toggle('hide',!o));b.textContent=o?'ઓછા બતાવો ▴':'બધા '+b.dataset.n+' પાક જુઓ ▾'}});root.querySelectorAll('[data-x]').forEach(r=>r.classList.add('hide'))}
wire(document);const s=$('#myy');if(s)s.onchange=()=>{my=s.value;try{localStorage.setItem('gw-yard',my)}catch(e){}mine()};mine();
const q=$('#q');if(q)q.oninput=()=>{const v=q.value.trim().toLowerCase();let n=0;$$('#all .yc').forEach(c=>{let hit=0;c.querySelectorAll('.pr').forEach(r=>{const ok=!v||r.dataset.c.toLowerCase().includes(v);r.classList.toggle('hide',!ok||(!v&&r.hasAttribute('data-x')&&!c.classList.contains('open')));hit+=ok});c.classList.toggle('hide',!!v&&!hit);n+=hit&&v?1:0});$$('#all .rg').forEach(h=>{let x=h.nextElementSibling,any=0;while(x&&x.classList.contains('yc')){if(!x.classList.contains('hide'))any=1;x=x.nextElementSibling}h.classList.toggle('hide',!any)});$$('#all .more').forEach(b=>b.classList.toggle('hide',!!v));$('#nf').classList.toggle('hide',!v||n>0)}})();"""
    body = f"""<h1>📈 {"આજના બજાર ભાવ" if is_today else "બજાર ભાવ"}: ગુજરાતનાં માર્કેટ યાર્ડ</h1>
<div class="mi"><p><b>{len(ms)} યાર્ડ, {sum(len(m['crops']) for m in ms)} ભાવ.</b> મોટા ભાગના યાર્ડના ભાવ {e(dl(main_date, True))}ના છે; દરેક યાર્ડની તારીખ તેના નામ પાસે લખી છે.</p>{NOTE}</div>
<div class="chips">{chips}</div>
<div class="tools"><input id="q" type="search" placeholder="🔎 પાક શોધો (જેમ કે કપાસ, જીરું)" aria-label="પાક શોધો">
<select id="myy" aria-label="મારું યાર્ડ"><option value="">⭐ મારું યાર્ડ પસંદ કરો (ફોનમાં યાદ રહેશે)</option>{opts}</select></div>
<div id="myslot"></div><p id="nf" class="nf hide">આ નામનો પાક આજે કોઈ યાર્ડના અહેવાલમાં નથી.</p>
<div id="all">{''.join(cards)}</div>
<h2>સામાન્ય પ્રશ્નો</h2>{''.join(f'<details class="q"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in qa)}
<script>{js}</script>"""
    hd = head(title, desc, SITE + BASE + "/", [("ગુજરાત હવામાન", SITE), ("બજાર ભાવ", SITE + BASE + "/")])
    hd += f'<script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>'
    write(BASE, title, desc, hd, body)

    # ---------- yard pages ----------
    for m in ms:
        cs = order(m["crops"])
        dname = dgu.get(m["district"], m.get("district_gu", ""))
        rows = "".join(row(c, m, hist) for c in cs)
        same = [x for x in ms if x["district"] == m["district"] and x["id"] != m["id"]]
        top3 = ", ".join(f"{c['gu']} {rs(c['mo'])}" for c in cs[:3])
        title = f"{m['gu']} માર્કેટ યાર્ડના ભાવ ({dl(m['date'])}): {', '.join(c['gu'] for c in cs[:3])} | {m['en']} APMC Rates"
        desc = f"{m['gu']} યાર્ડ ({dname} જિલ્લો), {dl(m['date'])}ના ભાવ: {top3} (20 કિલો). બધા {len(cs)} પાકનો નીચો, ઊંચો અને મોડલ ભાવ."
        links = "".join(f'<a class="lk" href="/{BASE}/{e(x["id"])}/">{e(x["gu"])} યાર્ડ</a>' for x in same)
        body = f"""<h1>📈 {e(m['gu'])} માર્કેટ યાર્ડના ભાવ</h1>
<div class="yh"><p class="yd">{e(dname)} જિલ્લો · {len(cs)} પાક · ₹ પ્રતિ 20 કિલો</p>{badge(m, today)}</div>
<section class="yc">{rows}</section>
<div class="ya"><a class="wa" href="{e(share_text(m))}" rel="noopener">WhatsApp પર મોકલો</a><a class="lk" href="/{e(m['district'])}/">{e(dname)}નું હવામાન</a><a class="lk" href="/crop-advice/{e(m['district'])}/">પાક સલાહ</a>{links}<a class="lk" href="/{BASE}/">બધાં યાર્ડ →</a></div>
<div class="mi">{NOTE}</div>"""
        write(f"{BASE}/{m['id']}", title, desc, head(title, desc, SITE + f"{BASE}/{m['id']}/",
              [("ગુજરાત હવામાન", SITE), ("બજાર ભાવ", SITE + BASE + "/"), (f"{m['gu']} યાર્ડ", SITE + f"{BASE}/{m['id']}/")]), body)
        urls.append(f"{BASE}/{m['id']}")

    # ---------- crop pages ----------
    for k, v in crop_pages.items():
        rows = sorted(v["rows"], key=lambda x: -x[1]["mo"])
        hi, lo = rows[0], rows[-1]
        tr = "".join(f'<tr><td><a href="/{BASE}/{e(m["id"])}/">{e(m["gu"])}</a><br><small>{e(dl(m["date"]))}{" · છેલ્લો ભાવ" if stale(m, today) else ""}</small></td>'
                     f'<td><b>{rs(c["mo"])}</b><br><small>{rs(c["lo"])}–{rs(c["hi"])}</small></td><td>{arrow(change(hist, m["id"], k, m["date"])[0])}</td></tr>' for m, c in rows)
        title = f"{v['gu']}નો ભાવ{' આજે' if all(m['date'] == today for m, _ in rows) else ''} ({dl(max(m['date'] for m, _ in rows))}): ગુજરાતનાં માર્કેટ યાર્ડમાં | {k.replace('-', ' ').title()} Price Gujarat"
        desc = (f"{v['gu']}નો ભાવ {len(rows)} યાર્ડમાં: સૌથી ઊંચો {hi[0]['gu']} {rs(hi[1]['mo'])}, સૌથી નીચો {lo[0]['gu']} {rs(lo[1]['mo'])} (20 કિલો, મોડલ ભાવ). "
                "દરેક યાર્ડની તારીખ અને નીચો-ઊંચો ભાવ.")
        body = f"""<h1>📈 {e(v['gu'])}નો ભાવ: ગુજરાતનાં માર્કેટ યાર્ડમાં</h1>
<div class="mi"><p>સૌથી ઊંચો મોડલ ભાવ: <b>{e(hi[0]['gu'])} {rs(hi[1]['mo'])}</b> · સૌથી નીચો: <b>{e(lo[0]['gu'])} {rs(lo[1]['mo'])}</b> (20 કિલો).</p>
<p>ફરક ઘણી વાર ગુણવત્તા અને જાતને લીધે હોય છે; ફક્ત ભાવ જોઈને દૂરના યાર્ડમાં ન જાઓ, ભાડું પણ ગણો.</p></div>
<table class="ct"><thead><tr><th>યાર્ડ (તારીખ)</th><th>મોડલ (નીચો–ઊંચો)</th><th>ફેરફાર</th></tr></thead><tbody>{tr}</tbody></table>
<div class="ya"><a class="lk" href="/{BASE}/">બધાં યાર્ડ →</a></div><div class="mi">{NOTE}</div>"""
        write(f"{BASE}/{k}", title, desc, head(title, desc, SITE + f"{BASE}/{k}/",
              [("ગુજરાત હવામાન", SITE), ("બજાર ભાવ", SITE + BASE + "/"), (v["gu"], SITE + f"{BASE}/{k}/")]), body)
        urls.append(f"{BASE}/{k}")
    return urls


def yards_by_district():
    """{district slug: [[yard id, yard name], ...]} for links from the district pages."""
    try:
        ms = json.load(open(os.path.join(ROOT, "data", "mandi.json"), encoding="utf-8"))["markets"]
    except Exception:  # noqa: BLE001
        return {}
    out = {}
    for m in ms:
        out.setdefault(m["district"], []).append([m["id"], m["gu"]])
    return out


# crop-advice crop id -> mandi crop id (variety ids like wheat-lokwan count as wheat)
ADV = {"jiru": "cumin", "ghau": "wheat", "rayado": "mustard", "chana": "bengal-gram", "batata": "potato", "keri": "mango",
       "kapas": "cotton", "magfali": "groundnut", "erando": "castor", "bajri": "bajra", "tal": "sesame", "variyali": "fennel",
       "dhana": "coriander-seed", "dungli": "onion", "kel": "banana", "tuver": "red-gram", "makai": "maize", "jowar": "jowar",
       "jaguvar": "jowar", "mag": "green-gram", "adad": "black-gram", "isabgol": "isabgol", "lasan": "garlic", "tameta": "tomato"}


def crop_links():
    """For the crop-advice cards: {adv id: {"u": crop price page or "", "d": {district: [[yard, modal, date], ...]}}}."""
    try:
        ms = json.load(open(os.path.join(ROOT, "data", "mandi.json"), encoding="utf-8"))["markets"]
    except Exception:  # noqa: BLE001
        return {}
    count = {}
    for m in ms:
        for c in m["crops"]:
            count[c["id"]] = count.get(c["id"], 0) + 1
    out = {}
    for adv, mid in ADV.items():
        d, gname = {}, ""
        for m in ms:
            rows = [c for c in m["crops"] if c["id"] == mid or c["id"].startswith(mid + "-")]
            if rows:
                c = next((r for r in rows if r["id"] == mid), rows[0])
                gname = gname or c["gu"]
                d.setdefault(m["district"], []).append([m["gu"], c["mo"], m["date"]])
        if d:
            out[adv] = {"u": f"/{BASE}/{mid}/" if count.get(mid, 0) >= 2 else "", "g": gname, "d": d}
    return out
