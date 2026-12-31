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
# Gujarat's big APMCs first, in this order, region by region; every other yard after them, most crops first.
BIG = ["unjha", "deesa", "mehsana", "patan", "palanpur", "himatnagar", "sidhpur", "visnagar", "kadi", "harij", "thara", "dhanera",
       "rajkot", "gondal", "amreli", "jamnagar", "junagadh", "morbi", "botad", "bhavnagar", "jasdan", "mahuva", "savarkundla", "jetpur",
       "halvad", "dhoraji", "upleta", "visavadar", "porbandar", "wadhwan", "bhuj",
       "ahmedabad", "surat", "vadodara", "navsari", "anand", "dahod", "padra", "kapadvanj", "nadiad", "bharuch"]


def yard_order(m):
    return (BIG.index(m["id"]) if m["id"] in BIG else len(BIG), -len(m["crops"]), m["gu"])


WCH = "https://whatsapp.com/channel/0029VbF2trIIHphKmWQ7HA3q"


def channel_post(ms, crop_pages, main_date, today):
    """Today's prices as one WhatsApp channel post: for each main crop, the three highest prices among the latest reports."""
    fresh = [m for m in ms if m["date"] == main_date]
    lines = [f"📈 *આજના બજાર ભાવ* ({dl(main_date, True)}) · ₹ પ્રતિ 20 કિલો (1 મણ)", ""]
    for k in MAIN:
        rows = [(m, c) for m in fresh for c in m["crops"] if c["id"] == k]
        if not rows:
            continue
        rows.sort(key=lambda x: -x[1]["hi"])
        top = " · ".join(f"{m['gu']} {rs(c['hi'])}" for m, c in rows[:3])
        lines.append(f"*{crop_pages[k]['gu'] if k in crop_pages else k}:* ઊંચો ભાવ {top}")
    lines += ["", f"બધાં {len(ms)} યાર્ડના નીચા-ઊંચા ભાવ: https://gujarathavaman.in/{BASE}/",
              "⚠️ ભાવ માલની ગુણવત્તા પ્રમાણે બદલાય છે; વેચતાં પહેલાં યાર્ડમાં ખાતરી કરો. સ્ત્રોત: Agmarknet (ભારત સરકાર).",
              f"📲 ચેનલ ફોલો કરો: {WCH}"]
    return "\n".join(lines)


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
.rg{margin:22px 0 8px;font-size:20px;color:#fff;border-radius:12px;padding:8px 14px;display:flex;justify-content:space-between;align-items:baseline}.rg small{font-size:14px;font-weight:600;opacity:.9}.rg.rg-north-gujarat{background:#2f5d8a}.rg.rg-saurashtra-kutch{background:#a3591b}.rg.rg-central-south-gujarat{background:#2e6b3c}.yc.rg-north-gujarat{border-left:6px solid #2f5d8a}.yc.rg-saurashtra-kutch{border-left:6px solid #a3591b}.yc.rg-central-south-gujarat{border-left:6px solid #2e6b3c}.yc.rg-north-gujarat .yh{background:#e8f0f8}.yc.rg-saurashtra-kutch .yh{background:#fbefe3}.yc.rg-central-south-gujarat .yh{background:#e6f2e9}.yc.rg-north-gujarat.t1 .yh{background:#dde8f4}.yc.rg-saurashtra-kutch.t1 .yh{background:#f7e4d1}.yc.rg-central-south-gujarat.t1 .yh{background:#d9ecdf}.yc.rg-north-gujarat.t2 .yh{background:#f1f5fa}.yc.rg-saurashtra-kutch.t2 .yh{background:#fdf5ec}.yc.rg-central-south-gujarat.t2 .yh{background:#eef6f0}.yc[class*=rg-] .yh{margin:-10px -14px 4px;padding:10px 14px 8px;border-radius:14px 14px 0 0}.yc[class*=rg-] .yd{margin-top:6px}
.yc{background:#fff;border:1px solid var(--line,#dfe6e1);border-radius:16px;padding:10px 14px 6px;margin:10px 0}.yc.my{border:3px solid #e9b61b;background:#fffdf5}
.st{font:inherit;font-size:14px;font-weight:700;border:1.5px solid #c9a227;background:#fffaf0;color:#6b4e00;border-radius:999px;padding:3px 10px;margin-left:6px;cursor:pointer}.st.on{background:#e9b61b;color:#2a1d00;border-color:#e9b61b}.st.big{font-size:16px;padding:8px 14px;margin:6px 0}.hint{font-size:15px;background:#fffaf0;border:1px dashed #c9a227;border-radius:12px;padding:9px 12px;margin:8px 0}details.pick{margin:8px 0}details.pick summary{cursor:pointer;font-weight:800;font-size:17px;color:#6b4e00;padding:6px 0}.pk{display:flex;flex-wrap:wrap;gap:7px;margin:6px 0}.pc{font:inherit;font-size:15px;font-weight:700;border:1.5px solid #cfd8d2;background:#fff;border-radius:999px;padding:6px 12px;cursor:pointer}.pc.on{background:#e9b61b;border-color:#e9b61b}.minew{background:#fffaf0;border:2px solid #e9b61b;border-radius:16px;padding:4px 12px 8px;margin:10px 0}.minew .sh{margin:10px 0 4px}.mc{background:#fff;border-radius:12px;padding:8px 12px;margin:8px 0;border:1px solid #efe3c0}.mch{display:flex;gap:8px;align-items:baseline}.mch b{font-size:19px}.mch span{flex:1;font-size:13.5px;color:#5b6a60}.x{font:inherit;border:0;background:#f4f1ea;border-radius:8px;padding:2px 9px;cursor:pointer}.mr{display:flex;justify-content:space-between;gap:8px;padding:7px 0;border-top:1px solid #f1ece0;color:inherit;text-decoration:none;font-size:16.5px}.mr b{font-size:18px;color:#17552b}.mr small{display:block;font-size:12.5px;color:#5b6a60}.mall{display:block;font-weight:700;color:#1b5632;font-size:15px;padding:6px 0 2px;text-decoration:none}.addy{margin:10px 0}.addy label{display:block;font-weight:800;font-size:17px;color:#14361f;margin-bottom:5px}.addy select{width:100%;font:inherit;font-size:17px;padding:11px 12px;border:2px solid #1b5632;border-radius:12px;background:#fff;color:#14361f}.cpost{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 10px}.cpost button{font:inherit;font-size:16px;font-weight:800;background:#fff;border:2px solid #1b5632;color:#1b5632;border-radius:12px;padding:9px 14px;cursor:pointer}.cpost .wa{font-size:16px;padding:9px 14px}.lead{font-size:15px;color:#5b6a60;margin:2px 0 10px}.sh{font-size:20px;margin:22px 0 6px}.yh h3 a{text-decoration:none;color:#14361f}.yh h3{font-size:22px!important;font-weight:800}a.all{flex:1 1 100%;text-align:center;background:#1b5632;color:#fff;font-size:17px;font-weight:800;border-radius:12px;padding:11px;text-decoration:none}table.ct td a{font-size:18px;font-weight:800;color:#14361f;text-decoration:none}table.ct td a::after{content:' ›';color:#1b5632}.yh{display:flex;justify-content:space-between;gap:8px;align-items:baseline;flex-wrap:wrap}.yh h3{margin:0;font-size:19px}.yh h3 a{color:inherit}
.dt{font-size:14px;font-weight:700;border-radius:999px;padding:3px 10px;background:#e3f3e8;color:#17552b;white-space:nowrap}.dt.old{background:#fdeceb;color:#8a2b14}
.yd{font-size:14px;color:#5b6a60;margin:2px 0 6px}
.pr{display:grid;grid-template-columns:1fr auto;gap:0 10px;padding:9px 0 7px;border-top:1px solid #eef2ef;align-items:center}.lh{display:flex;gap:14px;text-align:right}.lh span{display:block;font-size:19px;font-weight:800;line-height:1.15;min-width:72px}.lh i{display:block;font-style:normal;font-size:12px;font-weight:700;color:#5b6a60}.lh span:last-child{color:#17552b}.av{grid-column:1/-1;font-size:13.5px;color:#5b6a60;margin-top:3px}.av .up{color:#17552b;font-weight:700}.av .dn{color:#8a2b14;font-weight:700}.sum{background:#f4f7f5;border-radius:14px;padding:10px 14px;margin:10px 0}.sum p{margin:5px 0;font-size:16.5px;line-height:1.55}.sum a{color:#1b5632;font-weight:700}table.tr{border-collapse:collapse;font-size:15px;margin:6px 0}table.tr td,table.tr th{padding:4px 10px 4px 0;text-align:left}table.tr th{font-size:13px;color:#5b6a60}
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

NOTE = ("<p>💡 ભાવ 20 કિલો (1 મણ) ના છે. નીચો અને ઊંચો ભાવ માલની ગુણવત્તા પ્રમાણે છે. નાના અક્ષરમાં આપેલો <b>સરેરાશ ભાવ</b> (મોડલ ભાવ) એટલે યાર્ડમાં સૌથી વધુ સોદા થયા તે ભાવ.</p>"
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
    """One crop: નીચો and ઊંચો ભાવ big (what Gujarat yards and papers quote), the average (modal) and its change small."""
    last, week = change(hist, m["id"], c["id"], m["date"])
    vn = var_name(c.get("variety"))
    var = f'<small>{e(vn)}</small>' if vn and vn.lower() not in ("other", "local", c["gu"].lower()) else ""
    ch = ""
    if last:
        v = last[0]
        ch = (" · ગયા ભાવ જેટલો" if v == 0 else f' · <span class="{"up" if v > 0 else "dn"}">{"▲" if v > 0 else "▼"} {rs(abs(v))}</span>')
    wk = (f' · અઠવાડિયે <span class="{"up" if week[0] > 0 else "dn" if week[0] < 0 else ""}">{"▲" if week[0] > 0 else "▼" if week[0] < 0 else "="} {rs(abs(week[0]))}</span>'
          if week else "")
    one = c["lo"] == c["hi"]
    nums = (f'<span class="lh1"><i>ભાવ</i>{rs(c["hi"])}</span>' if one
            else f'<span><i>નીચો</i>{rs(c["lo"])}</span><span><i>ઊંચો</i>{rs(c["hi"])}</span>')
    return (f'<div class="pr" data-c="{e(c["id"])} {e(c["gu"])}" data-id="{e(c["id"])}" data-lo="{c["lo"]}" data-hi="{c["hi"]}"{extra}><div class="n">{e(c["gu"])}{var}</div>'
            f'<div class="lh">{nums}</div><div class="av">સરેરાશ ભાવ {rs(c["mo"])}{ch}{wk}</div></div>')


def share_text(m):
    lines = [f"📈 {m['gu']} માર્કેટ યાર્ડના ભાવ ({dl(m['date'])}, ₹ પ્રતિ 20 કિલો)"]
    lines += [f"{c['gu']}: {rs(c['hi'])}" if c["lo"] == c["hi"] else f"{c['gu']}: નીચો {rs(c['lo'])}, ઊંચો {rs(c['hi'])}" for c in order(m["crops"])[:12]]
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


ORD = {2: "બીજા", 3: "ત્રીજા", 4: "ચોથા", 5: "પાંચમા", 6: "છઠ્ઠા", 7: "સાતમા", 8: "આઠમા", 9: "નવમા", 10: "દસમા"}


def yard_summary(m, ms, hist, crop_pages, today):
    """A few sentences made from this yard's own numbers, so each yard page says something of its own."""
    cs, rg = order(m["crops"]), dict(REGIONS).get(m["region"], "")
    out = [(f"<b>{e(dl(m['date'], True))}ના રોજ {e(m['gu'])} યાર્ડમાં {len(cs)} પાકના ભાવ નોંધાયા.</b>" if not stale(m, today)
            else f"<b>{e(m['gu'])} યાર્ડનો છેલ્લો અહેવાલ {e(dl(m['date'], True))}નો છે: {len(cs)} પાકના ભાવ.</b> નવો અહેવાલ આવતાં અહીં બદલાશે.")]
    main = ", ".join(f"{e(c['gu'])} {rs(c['hi'])}" if c["lo"] == c["hi"] else f"{e(c['gu'])} {rs(c['lo'])} થી {rs(c['hi'])}" for c in cs[:2])
    out.append(f"મુખ્ય પાક: {main} (20 કિલો).")
    up = dn = eq = 0
    for c in cs:
        last = change(hist, m["id"], c["id"], m["date"])[0]
        if last:
            up, dn, eq = up + (last[0] > 0), dn + (last[0] < 0), eq + (last[0] == 0)
    if up + dn + eq:
        bits = [f"{up} પાકના સરેરાશ ભાવ વધ્યા" if up else "", f"{dn} પાકના ઘટ્યા" if dn else "", f"{eq} પાકના સ્થિર રહ્યા" if eq else ""]
        bits = [b for b in bits if b]
        out.append("ગયા અહેવાલ કરતાં " + (", ".join(bits[:-1]) + " અને " + bits[-1] if len(bits) > 1 else bits[0]) + ".")
    for c in cs[:3]:
        if c["id"] not in crop_pages:
            continue
        rows = [(x, cc) for x, cc in crop_pages[c["id"]]["rows"] if x["region"] == m["region"]]
        if len(rows) < 2:
            continue
        his = sorted((cc["hi"] for _, cc in rows), reverse=True)
        rank = his.index(c["hi"]) + 1
        pos = ("એટલે આ વિસ્તારમાં સૌથી ઊંચો ભાવ અહીં છે" if rank == 1
               else f"એટલે ઊંચા ભાવમાં આ યાર્ડ {ORD.get(rank, f'{rank}મા')} ક્રમે છે")
        out.append(f'<a href="/{BASE}/{e(c["id"])}/">{e(c["gu"])}</a>: અહીં ઊંચો ભાવ {rs(c["hi"])}; {e(rg)}નાં {len(rows)} યાર્ડમાં '
                   f"ઊંચો ભાવ {rs(his[-1])} થી {rs(his[0])} વચ્ચે છે, {pos}.")
    trend = ""
    if cs:
        h = (hist.get(m["id"]) or {}).get(cs[0]["id"]) or {}
        pts = [d for d in sorted(h) if d <= m["date"]][-6:]
        if len(pts) >= 3:
            trend = (f'<p>{e(cs[0]["gu"])}નો સરેરાશ ભાવ, છેલ્લા {len(pts)} અહેવાલમાં:</p><table class="tr"><tr><th>તારીખ</th><th>સરેરાશ ભાવ</th></tr>'
                     + "".join(f"<tr><td>{e(dl(d))}</td><td>{rs(h[d])}</td></tr>" for d in reversed(pts)) + "</table>")
    return '<div class="sum">' + "".join(f"<p>{x}</p>" for x in out) + trend + "</div>"


PAKH = {"cumin": "jiru", "cotton": "kapas", "groundnut": "magfali", "wheat": "ghau", "castor": "erando"}

STAR = "<script>(function(){const k=%r,id=%r;let A=[];try{A=JSON.parse(localStorage.getItem(k)||'[]');if(!Array.isArray(A))A=[]}catch(e){}\nconst b=document.getElementById('stb'),l=document.getElementById('stl');function r(){const on=A.includes(id);b.textContent=on?'⭐ સાચવેલું (ફોનમાં)':'☆ મારા ભાવમાં સાચવો';b.classList.toggle('on',on);l.hidden=!on}\nb.onclick=()=>{const i=A.indexOf(id);i<0?A.push(id):A.splice(i,1);try{localStorage.setItem(k,JSON.stringify(A))}catch(e){}r()};r()})();</script>"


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
    yopts = ""
    for rid, rgu in REGIONS:
        yards = sorted((m for m in ms if m["region"] == rid), key=yard_order)
        if not yards:
            continue
        yopts += f'<optgroup label="{e(rgu)}">' + "".join(
            f'<option value="{e(m["id"])}">{e(m["gu"])} ({e(dgu.get(m["district"], m.get("district_gu") or ""))})</option>'
            for m in sorted(yards, key=lambda m: m["gu"])) + "</optgroup>"
        cards.append(f'<h2 class="rg rg-{rid}">{e(rgu)} <small>{len(yards)} યાર્ડ</small></h2>')
        for yi, m in enumerate(yards):
            cs = order(m["crops"])
            rows = "".join(row(c, m, hist, ' data-x="1"' if i >= 6 else "") for i, c in enumerate(cs))
            cards.append(f'<section class="yc rg-{rid} t{yi % 3}" id="y-{e(m["id"])}" data-y="{e(m["id"])}"><div class="yh"><h3><a href="/{BASE}/{e(m["id"])}/">{e(m["gu"])} યાર્ડ ›</a></h3>{badge(m, today)}</div>'
                         f'<p class="yd">{e(dgu.get(m["district"], m.get("district_gu", "")))} જિલ્લો · {len(cs)} પાક <button type="button" class="st" data-sy="{e(m["id"])}">☆ સાચવો</button></p>{rows}'
                         f'<div class="ya"><a class="all" href="/{BASE}/{e(m["id"])}/">બધા {len(cs)} પાકના ભાવ →</a><a class="wa" href="{e(share_text(m))}" rel="noopener">WhatsApp પર મોકલો</a></div></section>')
    opts = "".join(f'<option value="{e(m["id"])}">{e(m["gu"])}</option>' for m in sorted(ms, key=lambda m: m["gu"]))
    top = [(k, crop_pages[k]) for k in MAIN if k in crop_pages][:4]
    qa = [("આજના બજાર ભાવ ક્યાંથી આવે છે?", "ભારત સરકારના Agmarknet પોર્ટલ પર દરેક માર્કેટ યાર્ડ જે ભાવ નોંધાવે છે તે. દરેક યાર્ડ સાથે તેના અહેવાલની તારીખ લખેલી છે."),
          ("ભાવ કેટલા કિલોના છે?", "બધા ભાવ 20 કિલો (1 મણ) ના છે. Agmarknet ક્વિન્ટલ (100 કિલો)ના ભાવ આપે છે, તેને 5 વડે ભાગીને મણનો ભાવ બતાવ્યો છે."),
          ("મોડલ ભાવ એટલે શું?", "યાર્ડમાં તે દિવસે સૌથી વધુ સોદા જે ભાવે થયા તે ભાવ. નીચો અને ઊંચો ભાવ માલની ગુણવત્તા પ્રમાણે હોય છે."),
          ("રવિવારે ભાવ કેમ નથી બદલાતા?", "ઘણાં યાર્ડમાં રવિવારે અથવા રજાના દિવસે હરાજી થતી નથી. ત્યારે છેલ્લા કામકાજના દિવસના ભાવ તેની તારીખ સાથે બતાવીએ છીએ.")]
    qa += [(f"{v['gu']}નો ભાવ શું છે?", "; ".join(f"{m['gu']} {rs(c['lo'])} થી {rs(c['hi'])} ({dl(m['date'])})" for m, c in sorted(v["rows"], key=lambda x: -x[1]["hi"])[:4]) + " (20 કિલો).") for k, v in top]
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}
    is_today = main_date == today
    post = channel_post(ms, crop_pages, main_date, today)
    title = (f"આજના બજાર ભાવ ગુજરાત ({dl(main_date)})" if is_today else f"બજાર ભાવ ગુજરાત ({dl(main_date)})") + ": માર્કેટ યાર્ડ ભાવ, કપાસ, જીરું, મગફળી | APMC Rates"
    desc = (f"ગુજરાતનાં {len(ms)} માર્કેટ યાર્ડના ભાવ: " + ", ".join(f"{v['gu']} {rs(max(c['hi'] for _, c in v['rows']))} સુધી" for _, v in top)
            + f" (20 કિલો, {dl(main_date)}). દરેક પાકનો નીચો અને ઊંચો ભાવ, યાર્ડની તારીખ સાથે.")
    pick_ids = [k for k in MAIN if k in crop_pages] + sorted((k for k in crop_pages if k not in MAIN), key=lambda k: crop_pages[k]["gu"])
    pick = "".join(f'<button type="button" class="pc" data-sc="{e(k)}" data-n="{e(crop_pages[k]["gu"])}">☆ {e(crop_pages[k]["gu"])}</button>' for k in pick_ids)
    cn = json.dumps({k: crop_pages[k]["gu"] for k in pick_ids}, ensure_ascii=False).replace("</", "<\\/")
    js = r"""
(function(){const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const LS={get(k){try{const v=JSON.parse(localStorage.getItem(k)||'[]');return Array.isArray(v)?v:[]}catch(e){return[]}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
let Y=LS.get('gw-yards'),C=LS.get('gw-crops');try{const o=localStorage.getItem('gw-yard');if(o&&!Y.includes(o)){Y.push(o);LS.set('gw-yards',Y)}localStorage.removeItem('gw-yard')}catch(e){}
const CN=JSON.parse($('#cn').textContent),esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),R=v=>'₹'+Number(v).toLocaleString('en-IN');
function render(){
 $$('[data-sy]').forEach(b=>{const on=Y.includes(b.dataset.sy);b.textContent=on?'⭐ સાચવેલું':'☆ સાચવો';b.classList.toggle('on',on)});
 $$('[data-sc]').forEach(b=>{const on=C.includes(b.dataset.sc);b.classList.toggle('on',on);b.textContent=(on?'⭐ ':'☆ ')+b.dataset.n});
 let h='';
 C.forEach(cid=>{let rows=[];$$('#all .yc').forEach(c=>{const r=[...c.querySelectorAll('.pr')].find(x=>x.dataset.id===cid||x.dataset.id.startsWith(cid+'-'));
   if(r)rows.push({y:c.dataset.y,n:c.querySelector('h3 a').textContent.replace(' ›',''),lo:+r.dataset.lo,hi:+r.dataset.hi,d:(c.querySelector('.dt')||{}).textContent||''})});
  let mine=Y.length?rows.filter(r=>Y.includes(r.y)):[];const own=mine.length>0;if(!own)mine=rows.sort((a,b)=>b.hi-a.hi).slice(0,5);else mine.sort((a,b)=>b.hi-a.hi);
  h+=`<div class="mc"><div class="mch"><b>${esc(CN[cid]||cid)}</b><span>${own?'મારાં યાર્ડમાં':'સૌથી ઊંચા ભાવવાળાં યાર્ડ'}</span><button type="button" class="x" data-rc="${esc(cid)}" aria-label="કાઢો">✕</button></div>`
   +(mine.length?mine.map(r=>`<a class="mr" href="/bajar-bhav/${esc(r.y)}/"><span>${esc(r.n)}<small>${esc(r.d)}</small></span><span>${r.lo===r.hi?'':R(r.lo)+' – '}<b>${R(r.hi)}</b></span></a>`).join(''):'<p class="mut">આજે કોઈ યાર્ડમાં ભાવ નથી.</p>')
   +`<a class="mall" href="/bajar-bhav/${esc(cid)}/">બધાં યાર્ડમાં ${esc(CN[cid]||'')}નો ભાવ →</a></div>`});
 Y.forEach(id=>{const c=$('#y-'+id);if(c){const k=c.cloneNode(true);k.removeAttribute('id');k.classList.add('my');h+=k.outerHTML}});
 $('#mine').innerHTML=h;$('#mineW').hidden=!h;$('#mineHint').hidden=!!h}
document.addEventListener('click',e=>{const b=e.target.closest('[data-sy],[data-sc],[data-rc]');if(!b)return;e.preventDefault();
 if(b.dataset.sy){const i=Y.indexOf(b.dataset.sy);i<0?Y.push(b.dataset.sy):Y.splice(i,1);LS.set('gw-yards',Y)}
 else{const id=b.dataset.sc||b.dataset.rc,i=C.indexOf(id);i<0?C.push(id):C.splice(i,1);LS.set('gw-crops',C)}render()});
$$('#all [data-x]').forEach(r=>r.classList.add('hide'));render();const cb=$('#cpBtn');if(cb)cb.onclick=async()=>{const tx=JSON.parse($('#cpTx').textContent);try{await navigator.clipboard.writeText(tx);cb.textContent='✅ કૉપી થયું: હવે ચેનલમાં પેસ્ટ કરો'}catch(e){prompt('કૉપી કરો:',tx)}setTimeout(()=>{cb.textContent='📋 આજના મુખ્ય ભાવ કૉપી કરો'},3000)};const ay=$('#addy');if(ay)ay.onchange=()=>{const v=ay.value;if(v&&!Y.includes(v)){Y.push(v);LS.set('gw-yards',Y)}ay.value='';render();if(v){const w=$('#mineW');if(w)w.scrollIntoView({behavior:'smooth',block:'start'})}};
const q=$('#q');if(q)q.oninput=()=>{const v=q.value.trim().toLowerCase();let n=0;$$('#all .yc').forEach(c=>{let hit=0;c.querySelectorAll('.pr').forEach(r=>{const ok=!v||r.dataset.c.toLowerCase().includes(v);r.classList.toggle('hide',!ok||(!v&&r.hasAttribute('data-x')));hit+=ok});c.classList.toggle('hide',!!v&&!hit);n+=hit&&v?1:0});$$('#all .rg').forEach(h=>{let x=h.nextElementSibling,any=0;while(x&&x.classList.contains('yc')){if(!x.classList.contains('hide'))any=1;x=x.nextElementSibling}h.classList.toggle('hide',!any)});$('#nf').classList.toggle('hide',!v||n>0)}})();"""

    body = f"""<h1>📈 {"આજના બજાર ભાવ" if is_today else "બજાર ભાવ"}: ગુજરાતનાં માર્કેટ યાર્ડ</h1>
<p class="lead">{len(ms)} યાર્ડ · {sum(len(m['crops']) for m in ms)} ભાવ · મોટા ભાગના ભાવ {e(dl(main_date, True))}ના · ₹ પ્રતિ 20 કિલો (1 મણ)</p>
<div class="cpost"><button type="button" id="cpBtn">📋 આજના મુખ્ય ભાવ કૉપી કરો</button><a class="wa" id="cpWa" href="https://wa.me/?text={urllib.parse.quote(post)}">WhatsApp પર મોકલો</a></div>
<script type="application/json" id="cpTx">{json.dumps(post, ensure_ascii=False).replace("</", "<\\/")}</script>
<section id="mineW" class="minew" hidden><h2 class="sh">⭐ મારા ભાવ</h2><div id="mine"></div></section>
<div class="chips">{chips}</div>
<div class="tools"><input id="q" type="search" placeholder="🔎 પાક શોધો (જેમ કે કપાસ, જીરું)" aria-label="પાક શોધો">
<div class="addy"><label for="addy">📍 મારું યાર્ડ પસંદ કરો</label><select id="addy"><option value="">યાર્ડની યાદીમાંથી પસંદ કરો…</option>{yopts}</select></div>
<p id="mineHint" class="hint">⭐ યાર્ડ પસંદ કરો કે "☆ સાચવો" દબાવો: તમારાં યાર્ડ અને પાક ફક્ત તમારા ફોનમાં સચવાશે અને આ પાનું ખોલતાં સૌથી ઉપર દેખાશે.</p>
<details class="pick"><summary>⭐ મારા પાક પસંદ કરો</summary><div class="pk">{pick}</div></details>
<script type="application/json" id="cn">{cn}</script>
<p id="nf" class="nf hide">આ નામનો પાક આજે કોઈ યાર્ડના અહેવાલમાં નથી.</p>
<div id="all">{''.join(cards)}</div>
<div class="mi"><p>દરેક યાર્ડની તારીખ તેના નામ પાસે લખી છે.</p>{NOTE}</div>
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
        top3 = ", ".join(f"{c['gu']} {rs(c['lo'])}–{rs(c['hi'])}" for c in cs[:3])
        title = f"{m['gu']} માર્કેટ યાર્ડના ભાવ ({dl(m['date'])}): {', '.join(c['gu'] for c in cs[:3])} | {m['en']} APMC Rates"
        desc = f"{m['gu']} યાર્ડ ({dname} જિલ્લો), {dl(m['date'])}ના ભાવ: {top3} (20 કિલો). બધા {len(cs)} પાકનો નીચો અને ઊંચો ભાવ."
        links = "".join(f'<a class="lk" href="/{BASE}/{e(x["id"])}/">{e(x["gu"])} યાર્ડ</a>' for x in same)
        body = f"""<h1>📈 {e(m['gu'])} માર્કેટ યાર્ડના ભાવ</h1>
<div class="yh"><p class="yd">{e(dname)} જિલ્લો · {len(cs)} પાક · ₹ પ્રતિ 20 કિલો</p>{badge(m, today)}</div>
<p><button type="button" class="st big" id="stb">☆ મારા ભાવમાં સાચવો</button> <a id="stl" class="lk" href="/{BASE}/#mineW" hidden>⭐ મારા ભાવ જુઓ →</a></p>
<section class="yc">{rows}</section>
<div class="ya"><a class="wa" href="{e(share_text(m))}" rel="noopener">WhatsApp પર મોકલો</a><a class="lk" href="/{e(m['district'])}/">{e(dname)}નું હવામાન</a><a class="lk" href="/crop-advice/{e(m['district'])}/">પાક સલાહ</a>{links}<a class="lk" href="/{BASE}/">બધાં યાર્ડ →</a></div>
<h2 class="sh">📊 {e(m['gu'])} યાર્ડ: આજનો સાર</h2>
{yard_summary(m, ms, hist, crop_pages, today)}
<div class="mi">{NOTE}</div>{STAR % ("gw-yards", m["id"])}"""
        write(f"{BASE}/{m['id']}", title, desc, head(title, desc, SITE + f"{BASE}/{m['id']}/",
              [("ગુજરાત હવામાન", SITE), ("બજાર ભાવ", SITE + BASE + "/"), (f"{m['gu']} યાર્ડ", SITE + f"{BASE}/{m['id']}/")]), body)
        urls.append(f"{BASE}/{m['id']}")

    # ---------- crop pages ----------
    for k, v in crop_pages.items():
        rows = sorted(v["rows"], key=lambda x: (-x[1]["hi"], -x[1]["mo"]))
        top = rows[0]
        fresh = sum(1 for m, _ in rows if not stale(m, today))
        his = [c["hi"] for _, c in rows]
        reg = []
        for rid, rgu in REGIONS:
            rr = [x for x in rows if x[0]["region"] == rid]
            if rr:
                reg.append(f"{e(rgu)}: <b>{e(rr[0][0]['gu'])} {rs(rr[0][1]['hi'])}</b> ({len(rr)} યાર્ડ)")
        tr = "".join(f'<tr><td><a href="/{BASE}/{e(m["id"])}/">{e(m["gu"])}</a><br><small>{e(dl(m["date"]))}{" · છેલ્લો ભાવ" if stale(m, today) else ""}</small></td>'
                     f'<td>{rs(c["lo"])}</td><td><b>{rs(c["hi"])}</b></td><td><small>{rs(c["mo"])}</small><br>{arrow(change(hist, m["id"], k, m["date"])[0])}</td></tr>' for m, c in rows)
        title = f"{v['gu']}નો ભાવ{' આજે' if all(m['date'] == today for m, _ in rows) else ''} ({dl(max(m['date'] for m, _ in rows))}): ગુજરાતનાં માર્કેટ યાર્ડમાં | {k.replace('-', ' ').title()} Price Gujarat"
        desc = (f"{v['gu']}નો ભાવ {len(rows)} યાર્ડમાં: સૌથી ઊંચો ભાવ {top[0]['gu']} {rs(top[1]['hi'])} (20 કિલો). "
                "દરેક યાર્ડનો નીચો અને ઊંચો ભાવ, તારીખ સાથે.")
        body = f"""<h1>📈 {e(v['gu'])}નો ભાવ: ગુજરાતનાં માર્કેટ યાર્ડમાં</h1>
<p class="lead">{len(rows)} યાર્ડ · ઊંચા ભાવ પ્રમાણે ક્રમ · ₹ પ્રતિ 20 કિલો (1 મણ)</p>
<p><button type="button" class="st big" id="stb">☆ મારા ભાવમાં સાચવો</button> <a id="stl" class="lk" href="/{BASE}/#mineW" hidden>⭐ મારા ભાવ જુઓ →</a></p>
<table class="ct"><thead><tr><th>યાર્ડ (તારીખ)</th><th>નીચો</th><th>ઊંચો</th><th>સરેરાશ</th></tr></thead><tbody>{tr}</tbody></table>
<h2 class="sh">📊 {e(v['gu'])}નો ભાવ: આજનો સાર</h2>
<div class="mi"><p>સૌથી ઊંચો ભાવ: <b>{e(top[0]['gu'])} {rs(top[1]['hi'])}</b> (20 કિલો). {len(rows)} યાર્ડમાં ઊંચો ભાવ {rs(min(his))} થી {rs(max(his))} વચ્ચે છે.</p>
<p>{fresh} યાર્ડના ભાવ તાજા અહેવાલના છે{f"; બાકીના {len(rows) - fresh} યાર્ડમાં છેલ્લો ભાવ તેની તારીખ સાથે છે" if fresh < len(rows) else ""}.</p>
<p>ફરક ઘણી વાર ગુણવત્તા અને જાતને લીધે હોય છે; ફક્ત ભાવ જોઈને દૂરના યાર્ડમાં ન જાઓ, ભાડું પણ ગણો.</p></div>
{('<div class="sum"><p><b>વિસ્તાર પ્રમાણે સૌથી ઊંચો ભાવ</b></p>' + "".join(f"<p>{x}</p>" for x in reg) + "</div>") if len(reg) > 1 else ""}

<div class="ya">{f'<a class="lk" href="/pak-havaman/{PAKH[k]}/">🌾 {e(v["gu"])} અને હવામાન</a>' if k in PAKH else ""}<a class="lk" href="/{BASE}/">બધાં યાર્ડ →</a></div><div class="mi">{NOTE}</div>{STAR % ("gw-crops", k)}"""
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
