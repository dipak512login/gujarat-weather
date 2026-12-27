"""/bagayat/  Horticulture hub: mango orchard alert (Dec-May, from the site's own mango weather-risk rule for every
mango district), today's fruit and vegetable yard prices, horticulture crop advice links, horticulture subsidies
(component names with official links; amounts only where an official source states them), FAQ.
"""
import html
import json
import os
import re

import crop_page
import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
SLUG = "bagayat"
URL = SITE + SLUG + "/"
e = html.escape
T = "બાગાયતી ખેતી ગુજરાત: કેરી, શાકભાજીના ભાવ, હવામાન સલાહ અને બાગાયત યોજના"
DSC = ("ગુજરાતના બાગાયતી ખેડૂતો માટે: આંબાવાડિયા હવામાન એલર્ટ, આજના શાકભાજી અને ફળના યાર્ડ ભાવ, કેરી, કેળ, બટાટા, "
       "ડુંગળી, જીરું માટે સલાહ અને આઇ-ખેડૂત પર બાગાયત સહાય યોજના.")
# mandi ids shown in the price table (fruits, vegetables, spices) - in this order
VEG = ["tomato", "potato", "onion", "garlic", "brinjal", "okra", "green-chilli", "bottle-gourd", "bitter-gourd", "cabbage",
       "cauliflower", "cluster-bean", "cowpea", "little-gourd", "carrot", "peas", "lemon", "green-ginger"]
FRUIT = ["mango", "banana", "papaya", "sapota"]
SPICE = ["cumin", "fennel", "coriander-seed", "fenugreek-seed", "ajwain", "isabgol"]
HORT_ADV = [("keri", "🥭 આંબો (કેરી)"), ("kel", "🍌 કેળ"), ("batata", "🥔 બટાટા"), ("dungli", "🧅 ડુંગળી"),
            ("jiru", "🌿 જીરું"), ("variyali", "🌿 વરિયાળી"), ("dhana", "🌿 ધાણા")]
SUBS = [("🏠 સંરક્ષિત ખેતી: ગ્રીનહાઉસ, નેટહાઉસ, પ્લાસ્ટિક મલ્ચિંગ, પ્લગ નર્સરી", "https://www.myscheme.gov.in/schemes/afpc"),
        ("📦 ઓજાર, ગ્રેડિંગ અને કાપણી પછીનાં સાધનો (પ્લાસ્ટિક કેરેટ, વજન કાંટા, તાડપત્રી)", "https://www.myscheme.gov.in/schemes/atesgephmgchrt2"),
        ("✂️ કાપણીનાં ઓજાર સહાય", "https://www.myscheme.gov.in/hi/schemes/htagchrt-2"),
        ("🚜 મિની ટ્રેક્ટર (20 HP સુધી) અને પાવર ટીલર", "https://ikhedut.gujarat.gov.in/"),
        ("💧 ટપક અને ફુવારા સિંચાઈ (GGRC)", "https://ggrc.co.in/")]
FAQ = [
    ("આંબાવાડિયા એલર્ટ શું છે?", "ડિસેમ્બરથી મે સુધી, આંબાવાળા દરેક જિલ્લા માટે આગામી 3 દિવસની આગાહી પરથી મોર, નાની કેરી અને ઉતારા પર હવામાનનું જોખમ (માવઠું, ભેજ, ઠંડી, ગરમ પવન, ભારે પવન). દવાનું નામ કે માત્રા આપતા નથી; તે માટે KVK કે બાગાયત અધિકારીની સલાહ લો."),
    ("બાગાયતમાં કેટલી સહાય યોજના છે?", "2026-27 માટે આઇ-ખેડૂત પોર્ટલ પર બાગાયતના 94 ઘટક ખુલ્યા હતા (ખેતીના 42 અને પશુપાલનના 12 ઉપરાંત). અરજી દર વર્ષે ચોક્કસ સમય માટે ખુલે છે."),
    ("શાકભાજીના ભાવ ક્યાંથી આવે છે?", "ગુજરાતનાં માર્કેટ યાર્ડના રોજના અહેવાલ (Agmarknet, ભારત સરકાર) પરથી, 20 કિલોનો મોડલ ભાવ. દરેક ભાવની સાથે તેની તારીખ લખી છે."),
]


def _mango_districts():
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    dc = src[src.index("const DCROPS"):]
    return [s for s, cs in re.findall(r"'([a-z-]+)':'([a-z ]+)'", dc) if "keri" in cs.split()]


def _prices():
    try:
        ms = json.load(open(os.path.join(ROOT, "data", "mandi.json"), encoding="utf-8"))["markets"]
    except Exception:  # noqa: BLE001
        return ""
    count = {}
    for m in ms:
        for c in m["crops"]:
            count[c["id"]] = count.get(c["id"], 0) + 1

    def table(ids, title):
        rows = []
        for cid in ids:
            got = []
            for m in ms:
                for c in m["crops"]:
                    if c["id"] == cid or c["id"].startswith(cid + "-"):
                        got.append((m, c))
                        break
            if not got:
                continue
            got.sort(key=lambda x: -x[1]["mo"])
            gu = got[0][1]["gu"]
            name = f'<a href="/bajar-bhav/{cid}/">{e(gu)}</a>' if count.get(cid, 0) >= 2 else e(gu)
            cells = " · ".join(f'{e(m["gu"].split(" (")[0])} ₹{c["mo"]:,} <small>({int(m["date"][8:])}/{int(m["date"][5:7])})</small>' for m, c in got[:3])
            rows.append(f"<tr><th>{name}</th><td>{cells}</td></tr>")
        return f'<h3>{title}</h3><table class="pt">{"".join(rows)}</table>' if rows else ""
    return table(VEG, "🥬 શાકભાજી") + table(FRUIT, "🍎 ફળ") + table(SPICE, "🌿 મસાલા પાક")


def build(dists):
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    rules, crops, risk = crop_page._js(src)
    mango = _mango_districts()
    gname = {s: gu for s, _, gu, *_ in dists}
    adv = "".join(f'<li><a href="/crop-advice/">{e(n)}</a></li>' for _, n in HORT_ADV)
    mlinks = " · ".join(f'<a href="/crop-advice/{s}/">{e(gname[s])}</a>' for s in mango if s in gname)
    subs = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, u in SUBS)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
                                                         {"@type": "ListItem", "position": 2, "name": "બાગાયતી ખેતી", "item": URL}]}]}
    css = """.bx{background:#fff8e1;border:2px solid #e9b61b;border-radius:14px;padding:10px 14px;margin:12px 0}.bx p{margin:4px 0;font-size:16px}
.ma{background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 14px;margin:12px 0}.ma h2{margin:4px 0 8px}
.mr{display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-top:1px solid var(--line)}.mr b{min-width:96px}.mr span.lv{white-space:nowrap;border-radius:999px;padding:1px 9px;font-size:13px;font-weight:700}
.l0{background:#d7ecd9}.l1{background:#f8e3a6}.l2{background:#f6c3b0}.mr p{margin:0;font-size:15px;line-height:1.5;flex:1}
.pt{width:100%;border-collapse:collapse;font-size:15px}.pt th,.pt td{text-align:left;vertical-align:top;padding:7px 5px;border-top:1px solid var(--line);line-height:1.5}.pt th{width:30%}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.toc a{background:#1b5632;color:#fff;border-radius:999px;padding:7px 13px;font-weight:700;text-decoration:none;font-size:15px}
.fq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:8px 0}.fq summary{font-weight:700;cursor:pointer}.lst li{margin:6px 0;font-size:16px}"""
    js = f"""let S=null;const H={{}};
{rules}
{crops}
{risk}
(function(){{const M={json.dumps(mango)},N={json.dumps({s: gname[s] for s in mango if s in gname}, ensure_ascii=False)},box=document.getElementById('ma'),m=new Date().getMonth()+1;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]),LV=['જોખમ ઓછું','જોખમ મધ્યમ','જોખમ વધુ'];
if(![12,1,2,3,4,5].includes(m)){{box.innerHTML='<p>આંબાવાડિયા એલર્ટ ડિસેમ્બરથી મે (મોરથી ઉતારા સુધી) દરમિયાન દેખાય છે.</p>';return}}
fetch('/data/summary.json?'+Math.floor(Date.now()/6e5),{{cache:'no-store'}}).then(r=>r.json()).then(j=>{{S=j;
 const rows=M.map(s=>{{const k=D.findIndex(d=>d.slug===s);if(k<0)return null;const r=cropRisk('keri',k);return {{s,r}}}}).filter(Boolean).sort((a,b)=>b.r.lv-a.r.lv);
 box.innerHTML=rows.map(x=>`<div class="mr"><b><a href="/crop-advice/${{x.s}}/">${{esc(N[x.s]||x.s)}}</a></b><p><span class="lv l${{x.r.lv}}">${{LV[x.r.lv]}}</span> ${{esc(x.r.lines[0])}}</p></div>`).join('')}}).catch(()=>{{box.innerHTML='<p>આગાહી હમણાં લોડ થઈ શકી નથી.</p>'}})}})();"""
    body = f"""<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › બાગાયતી ખેતી</p>
<h1>🥭 બાગાયતી ખેતી ગુજરાત: આંબાવાડિયા એલર્ટ, શાકભાજીના ભાવ અને બાગાયત યોજના</h1>
<div class="bx"><p>ફળ, શાકભાજી અને મસાલા પાક ઝડપથી બગડે છે અને હવામાનના અચાનક ફેરફારથી સૌથી વધુ નુકસાન પામે છે. અહીં એક જ જગ્યાએ: આંબાવાડિયા માટે હવામાન જોખમ, આજના યાર્ડ ભાવ, પાક સલાહ અને બાગાયત સહાય.</p></div>
<div class="toc"><a href="#keri">આંબાવાડિયા એલર્ટ</a><a href="#bhav">આજના ભાવ</a><a href="#salah">પાક સલાહ</a><a href="#yojana">બાગાયત યોજના</a></div>
<div class="ma" id="keri"><h2>🥭 આંબાવાડિયા એલર્ટ: આગામી 3 દિવસ</h2><div id="ma"><p>આગાહી લોડ થાય છે…</p></div>
<p class="meta">આંબાવાળા જિલ્લા: {mlinks}. મોર, નાની કેરી અને ઉતારા પર માવઠું, ભેજ, ઠંડી અને પવનનું જોખમ. દવા કે માત્રા માટે KVK કે બાગાયત અધિકારીની સલાહ લો.</p></div>
<p><a class="toc-a" href="/kesar-keri/" style="display:inline-flex;background:#f07c1b;color:#fff;border-radius:999px;padding:9px 15px;font-weight:700;text-decoration:none">🥭 કેસર કેરી: તાલાલા ભાવ અને સિઝન ›</a> <a href="/kesar-keri/ambani-sambhal/" style="display:inline-flex;background:#fff;color:#1b5632;border:2px solid #1b5632;border-radius:999px;padding:7px 14px;font-weight:700;text-decoration:none">🌳 આંબાની મહિનાવાર સંભાળ ›</a></p>
<h2 id="bhav">📈 આજના ફળ, શાકભાજી અને મસાલા ભાવ (20 કિલો, મોડલ)</h2>{_prices()}
<p><a href="/bajar-bhav/">બધા યાર્ડના બધા ભાવ ›</a></p>
<h2 id="salah">🌱 બાગાયતી પાક માટે હવામાન સલાહ</h2><ul class="lst">{adv}</ul>
<p>જિલ્લો પસંદ કરીને દરેક પાકની અવસ્થા, હવામાનની અસર અને અત્યારે શું કરવું તે જુઓ. વાવણીનો સમય: <a href="/vavetar-calendar/">વાવેતર કેલેન્ડર ›</a></p>
<h2 id="yojana">🏛️ બાગાયત સહાય યોજના (આઇ-ખેડૂત)</h2>
<p>2026-27 માટે આઇ-ખેડૂત પર <b>બાગાયતના 94 ઘટક</b> ખુલ્યા હતા. મુખ્ય વિભાગ:</p><ul class="lst">{subs}</ul>
<p>સહાયનો દર ઘટક અને ખેડૂતના વર્ગ (સામાન્ય, SC, ST, નાના-સીમાંત) પ્રમાણે જુદો છે; અરજી વખતે આઇ-ખેડૂત પર ઘટકની વિગતમાં જુઓ. મુખ્ય ખેતી સબસિડી અને અરજીની રીત: <a href="/khedut-subsidy/">ખેડૂત સબસિડી ›</a></p>
<h2>❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="fq">{faq}</div>
<p class="meta">ભાવ: Agmarknet (ભારત સરકાર), યાર્ડના અહેવાલ મુજબ. હવામાન: અમારી આગાહી. ભૂલ દેખાય તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p>
<script>{js}</script>"""
    os.makedirs(os.path.join(ROOT, SLUG), exist_ok=True)
    open(os.path.join(ROOT, SLUG, "index.html"), "w", encoding="utf-8").write(news.page(
        T, DSC, URL, news.og(T, DSC) + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{css}</style>', body))
    return [SLUG]
