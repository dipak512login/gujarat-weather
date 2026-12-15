"""Build /pashupalan/ (animal husbandry) and /pashupalan/<district>/.

Live part: today's and the next 3 days' livestock comfort for the chosen district (heat stress by
THI, cold nights, damp fodder, wind), with what to do / what to avoid and a Gujarati listen button.
The rules are the //@pashu block in template.html, so the hub and the district panel always agree.
Fixed part: seasonal care, milking animals, calves and pregnant animals, fodder and water, goats and
sheep, FAQ, helpline and schemes, guides, and the vet note. Prevention only: no medicines or doses.
"""
import html
import json
import os
import re
from datetime import datetime, timedelta, timezone

import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
IST = timezone(timedelta(hours=5, minutes=30))

SEASONS = [
    ("શિયાળો: ઠંડીથી બચાવ", "❄️", [11, 12, 1, 2],
     ["રાત્રે વાછરડાં, ગાભણ અને નબળાં પશુઓને કોઢમાં બાંધો, જ્યાં ઠંડો પવન ન આવે.",
      "કોઢની ખુલ્લી બાજુ રાત્રે કંતાન કે તાડપત્રીના પડદા રાખો; ઉપરથી થોડી હવા આવવા દો.",
      "નીચે સૂકું ઘાસ કે પરાળ પાથરો. ઝાકળથી પથારી ભીની થાય તો સવારે બદલો.",
      "તડકો આવે પછી પાણી પીવડાવો; બહુ ઠંડું પાણી પશુ ઓછું પીએ છે.",
      "દિવસે તડકામાં ખુલ્લામાં રાખો; શિયાળામાં ભૂખ વધે, એટલે સૂકો ચારો પૂરતો રાખો."],
     ["વહેલી સવારે નવડાવવું.", "ભીની, ઠંડી જમીન પર સૂવા દેવું."]),
    ("ઉનાળો: ગરમીથી બચાવ", "☀️", [3, 4, 5, 6],
     ["બપોરે 12 થી 4 પશુઓને છાંયડામાં રાખો. કોઢનાં પતરાં પર ઘાસ પાથરો કે ભીના કોથળા રાખો.",
      "ચોખ્ખું, ઠંડું પાણી દિવસ-રાત મળતું રહે; ગરમીમાં પશુ ઘણું વધારે પાણી પીએ છે.",
      "ગાય-ભેંસને દિવસમાં બે વાર નવડાવો કે શરીર પર પાણી છાંટો. ભેંસને ગરમી વધુ લાગે છે.",
      "દાણ અને લીલો ચારો સવારે વહેલા અને સાંજે આપો; કોઢમાં બંને બાજુથી હવા આવવા દો."],
     ["બપોરે ચરાવવા કે કામે લઈ જવું.", "બંધ, હવા વગરના વાડામાં બાંધવું.", "બપોરે ભારે દાણ આપવું."]),
    ("ચોમાસું અને માવઠું: ભેજ અને વીજળીથી બચાવ", "🌧️", [7, 8, 9, 10],
     ["વાડામાં પાણી ન ભરાય તે માટે નિકાલ કરો; ભીની જમીનથી ખરી સડે અને આઉનો સોજો થઈ શકે.",
      "સૂકો ચારો ઢાંકીને ઊંચી, કોરી જગ્યાએ રાખો.",
      "ઇતરડી, માખી અને મચ્છર વધે છે; પશુઓ અને કોઢ રોજ તપાસો.",
      "દોહન પછી આંચળ સાફ અને કોરાં રાખો.",
      "ચોમાસા પહેલાંની રસી માટે દૂધ મંડળી કે પશુ દવાખાને પૂછો."],
     ["વીજળી થતી હોય ત્યારે પશુઓને ઝાડ નીચે કે વીજળીના થાંભલા પાસે બાંધવા.",
      "ભીનો કે ફૂગ લાગેલો ચારો ખવડાવવો.", "ગંદું, ભરાયેલું પાણી પીવા દેવું."]),
]

SECTIONS = [
    ("🐄 દૂધાળ ગાય-ભેંસ", [
        "રોજ એક જ સમયે દોહન કરો. દોહન પહેલાં હાથ, વાસણ અને આંચળ સાફ કરો.",
        "ભેંસનું કાળું શરીર ગરમી વધુ પકડે છે, એટલે ઉનાળામાં તેને પાણી અને છાંયડો વધુ જોઈએ.",
        "ગીર અને કાંકરેજ જેવી દેશી ઓલાદો ગરમી સારી રીતે સહન કરે છે, પણ પાણી અને છાંયડો બધાને જોઈએ.",
        "દાણ કે ચારો અચાનક ન બદલો; નવો ચારો 7 થી 10 દિવસમાં ધીમે ધીમે વધારો."]),
    ("🍼 વાછરડાં અને ગાભણ પશુઓ", [
        "જન્મ પછી પહેલા કલાકમાં વાછરડાંને ખીરું (પહેલું દૂધ) જરૂર પીવડાવો.",
        "વાછરડાંને ઠંડી, ભેજ અને પવન સૌથી વધુ નડે છે; રાત્રે કોરી, બંધ જગ્યાએ રાખો.",
        "ગાભણ પશુને લપસણી જગ્યા, ઊંચા-નીચા રસ્તા અને લાંબી મુસાફરીથી બચાવો.",
        "વિયાણ નજીક હોય ત્યારે અલગ, સાફ જગ્યા તૈયાર રાખો."]),
    ("🌾 ઘાસચારો અને પાણી", [
        "લીલો અને સૂકો બંને ચારો આપો; ફક્ત સૂકો ચારો આપવાથી દૂધ ઘટે છે.",
        "સૂકા ચારાનો ઢગલો જમીનથી ઊંચો રાખો અને માવઠા કે ઝાકળ પહેલાં ઢાંકી દો, નહીંતર ફૂગ લાગે.",
        "વધારાનો લીલો ચારો સાઇલેજ બનાવીને ઉનાળા માટે સાચવી શકાય; રીત પશુ દવાખાના કે ડેરી સંઘ પાસેથી શીખો.",
        "પાણીની કૂંડી રોજ સાફ કરો. ખનિજ મિશ્રણ કેટલું આપવું તે પશુ ચિકિત્સક કે ડેરી સંઘ પાસેથી જાણો."]),
    ("🐐 બકરાં અને ઘેટાં", [
        "બકરાં-ઘેટાંને ભેજ અને વરસાદ નડે છે; વાડો ઊંચો અને કોરો રાખો.",
        "ઠંડી રાત્રે બચ્ચાંને બંધ જગ્યાએ રાખો.",
        "ઉનાળામાં બપોરે નહીં, સવાર-સાંજ ચરાવો.",
        "એકસાથે ઘણાં પશુ બીમાર પડે તો તરત પશુ દવાખાને જાણ કરો."]),
]

# Fodder crops to sow, by season (general guidance for Gujarat).
FODDER = [
    ("શિયાળુ (ઓક્ટોબર-નવેમ્બર વાવેતર)", "રજકો, ઓટ (જવ), મકાઈ"),
    ("ઉનાળુ (ફેબ્રુઆરી-માર્ચ, પિયત હોય તો)", "જુવાર, મકાઈ, બાજરી"),
    ("ચોમાસુ (જૂન-જુલાઈ)", "જુવાર, મકાઈ, બાજરી, ગુવાર"),
]

# When to call the vet at once. Signs only: no diagnosis, no medicines.
SIGNS = [
    "દૂધ અચાનક ઘણું ઘટી જાય",
    "પશુ ખાવાનું કે વાગોળવાનું બંધ કરે",
    "શરીર બહુ ગરમ લાગે, ધ્રૂજે કે સુસ્ત પડી રહે",
    "નાક કે મોઢામાંથી પાણી, ફીણ કે લાળ પડે",
    "આઉ (આંચળ) સોજેલું, ગરમ કે કઠણ લાગે, કે દૂધમાં ફેરફાર દેખાય",
    "પશુ લંગડાય, કે ખરી વચ્ચે ઘા દેખાય",
    "શ્વાસ ઝડપી ચાલે, કે પેટ ફૂલી જાય",
]

FAQ = [
    ("ઠંડી રાત્રે ગાય-ભેંસ અને વાછરડાંને કેવી રીતે સાચવવાં?",
     "રાત્રે વાછરડાં, ગાભણ અને નબળાં પશુઓને કોઢમાં રાખો જ્યાં ઠંડો પવન ન આવે. નીચે સૂકું ઘાસ પાથરો, કોઢની ખુલ્લી બાજુ કંતાનના પડદા રાખો, અને વહેલી સવારે નવડાવશો નહીં."),
    ("ગરમીમાં દૂધ કેમ ઘટે છે, અને શું કરવું?",
     "ગરમીમાં પશુ ઓછું ખાય છે, એટલે દૂધ ઘટે છે. બપોરે છાંયડો, પૂરતું ઠંડું પાણી, દિવસમાં બે વાર નવડાવવું, અને દાણ સવાર-સાંજ આપવાથી ફાયદો થાય છે."),
    ("ભીનો ચારો ખવડાવી શકાય?",
     "ના. ભીના ચારામાં ફૂગ લાગે છે, જે પશુ માટે નુકસાનકારક છે. સૂકો ચારો ઢાંકીને ઊંચી, કોરી જગ્યાએ રાખો, અને ફૂગ લાગેલો ચારો ફેંકી દો."),
    ("પશુઓને રસી ક્યારે મુકાવવી?",
     "ખરવા-મોવાસાની રસી સામાન્ય રીતે વર્ષમાં બે વાર અને ગળસૂંઢાની રસી ચોમાસા પહેલાં મુકાય છે. ગામમાં કેમ્પ ક્યારે છે તે દૂધ મંડળી કે સરકારી પશુ દવાખાને પૂછો."),
    ("પશુ બીમાર લાગે તો ક્યાં ફોન કરવો?",
     "ગુજરાતમાં 1962 પર મફત ફોન કરો. આ સરકારી પશુ હેલ્પલાઇન ફરતું પશુ દવાખાનું કે કરુણા એનિમલ એમ્બ્યુલન્સ મોકલે છે. નજીકના પશુ દવાખાના કે પશુ ચિકિત્સકનો પણ સંપર્ક કરી શકાય."),
]

CSS = """
.ctl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:12px 0 8px}
.ctl select{font:inherit;font-size:18px;padding:8px 12px;border-radius:10px;border:1px solid var(--line);background:#fff}
.jump{display:flex;gap:8px;overflow-x:auto;padding:4px 0 10px;margin:0 0 6px;scrollbar-width:none}.jump::-webkit-scrollbar{display:none}
.jump a{flex:none;padding:7px 12px;border-radius:999px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink);font-size:15px;font-weight:600}
.box{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin:12px 0}
.dsum{font-size:18px;line-height:1.6;background:#f3f6f3;border-left:6px solid #1b5632;border-radius:12px;padding:12px 16px;margin:8px 0}
.days{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}.days div{flex:1;min-width:92px;border-radius:12px;padding:8px 10px}
.sbtn,.btns a{display:inline-flex;align-items:center;gap:6px;margin:4px 8px 4px 0;padding:8px 14px;border-radius:999px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink);font:inherit;font-size:16px;cursor:pointer}
.sbtn{background:#1b5632;color:#fff;border-color:#1b5632;font-weight:700}
.wa{background:#25d366!important;color:#08311a!important;border-color:#1fb457!important;font-weight:700}
.sos{display:flex;align-items:center;gap:12px;flex-wrap:wrap;background:#fdeceb;border:1px solid #f3c2be;border-radius:14px;padding:12px 16px;margin:12px 0}
.sos b{font-size:19px;flex:1;min-width:200px}.sos a.call{background:#c62828;color:#fff;font-weight:700;padding:9px 16px;border-radius:999px;text-decoration:none;font-size:17px}
.sos small{flex-basis:100%;color:#6b2a25;font-size:14px}
.sec{border-radius:16px;margin:18px 0;overflow:hidden;border:1px solid var(--line);background:#fff;scroll-margin-top:12px}
.sec>h2{margin:0;padding:12px 16px;font-size:20px;background:var(--c,#e8f1ea);color:#16231b}
.sec>.in{padding:12px 16px}
.acc{border:1px solid var(--line);border-radius:12px;margin:8px 0;background:#fff}
.acc>summary{cursor:pointer;list-style:none;padding:12px 14px;font-weight:700;font-size:18px;display:flex;align-items:center;gap:8px}
.acc>summary::-webkit-details-marker{display:none}.acc>summary:after{content:"▾";margin-left:auto;color:#6b7a70;transition:transform .2s}
.acc[open]>summary:after{transform:rotate(180deg)}.acc>div{padding:0 14px 12px}
.acc .now{font-size:13px;background:#1b5632;color:#fff;border-radius:999px;padding:2px 8px;font-weight:600}
.acc ul{margin:4px 0 6px;padding-left:20px;font-size:16px;line-height:1.55}.acc h4{margin:8px 0 2px;font-size:16px}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips span{background:#fdeceb;border:1px solid #f3c2be;border-radius:12px;padding:8px 12px;font-size:16px}
.tiles{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}
.tiles div{border-radius:12px;padding:10px 12px;background:var(--t,#f3f6f3)}.tiles b{display:block;font-size:15px;color:#3d4a42}.tiles span{font-size:17px;font-weight:700}
details.q{border-bottom:1px solid var(--line);padding:8px 0}details.q summary{cursor:pointer;font-weight:700;font-size:17px}
.note{font-size:14px;color:#5b6a60;margin:8px 0 0}
"""


def _js(src):
    rules = "\n".join(re.findall(r"//@rules\{(.*?)//@rules\}", src, re.S))
    pashu = re.search(r"//@pashu\{(.*?)//@pashu\}", src, re.S).group(1)
    return rules, pashu


def build(arts, dists):
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    rules, pashu = _js(src)
    month = datetime.now(IST).month
    animal = [a for a in arts if re.search(r"પશુ|ગાય|ભેંસ|દૂધ|ડેરી|ચારો|બકર|ઘેટ|વાછર", str(a.get("title", "")))][:8]
    _build(arts, dists, None, rules, pashu, month, animal)
    for d in dists:
        _build(arts, dists, d, rules, pashu, month, animal)


def _build(arts, dists, one, rules, pashu, month, animal):
    url = SITE + "pashupalan/" + (f"{one[0]}/" if one else "")
    gu1 = one[2] if one else ""
    title = (f"{gu1}માં પશુપાલન: ગાય-ભેંસ માટે આજનું હવામાન અને સંભાળ | {one[1]} Livestock Weather Advice" if one else
             "પશુપાલન અને ડેરી: હવામાન પ્રમાણે ગાય-ભેંસ, વાછરડાં અને બકરાંની સંભાળ | Gujarat Livestock Weather Advice")
    desc = (f"{gu1} જિલ્લામાં આજે અને આગામી 3 દિવસ ગાય-ભેંસ, વાછરડાં અને બકરાં માટે ગરમી (THI), ઠંડી અને ભેજનું જોખમ, શું કરવું અને શું ટાળવું. ગુજરાતીમાં સાંભળો." if one else
            "ગુજરાતના દરેક જિલ્લા માટે પશુઓ પર હવામાનની અસર: ગરમીનો તણાવ (THI), ઠંડી, ભેજ અને ચારો. મોસમ પ્રમાણે સંભાળ, વાછરડાં, ઘાસચારો, 1962 પશુ હેલ્પલાઇન. ગુજરાતીમાં સાંભળો.")
    img = SITE + (f"icons/share/{one[0]}.png" if one and os.path.exists(os.path.join(ROOT, "icons", "share", one[0] + ".png")) else "icons/share-1200x630.png")
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    head = (f'<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">'
            f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script><style>{CSS}</style>')
    opts = "".join(f'<option value="{s}">{html.escape(gu)}</option>' for s, _, gu, *_ in dists)
    li = lambda xs: "".join(f"<li>{html.escape(x)}</li>" for x in xs)
    seas = "".join(
        f'<details class="acc"{" open" if month in ms else ""}><summary>{ic} {html.escape(n)}{" <span class=now>અત્યારે</span>" if month in ms else ""}</summary><div>'
        f'<h4>✅ શું કરવું</h4><ul>{li(do)}</ul><h4>⛔ શું ન કરવું</h4><ul>{li(av)}</ul>'
        f'<button type="button" class="sbtn" data-say="{html.escape(n + ". શું કરવું. " + " ".join(do) + " શું ન કરવું. " + " ".join(av))}">▶ સાંભળો</button></div></details>'
        for n, ic, ms, do, av in SEASONS)
    secs = "".join(f'<details class="acc"><summary>{html.escape(t)}</summary><div><ul>{li(xs)}</ul>'
                   f'<button type="button" class="sbtn" data-say="{html.escape(re.sub(r"[^઀-૿ 0-9,.()-]", "", t).strip() + ". " + " ".join(xs))}">▶ સાંભળો</button></div></details>' for t, xs in SECTIONS)
    faq = "".join(f'<details class="q"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ)
    guides = "".join(f'<li><a href="/news/{a["id"]}/">{html.escape(str(a["title"]))}</a></li>' for a in animal)
    dlinks = " · ".join(f'<a href="/pashupalan/{s}/">{html.escape(gu)}</a>' for s, _, gu, *_ in dists)
    upd = datetime.now(IST).strftime("%d-%m-%Y %H:%M")
    body = f"""
<h1 id="ph">🐄 {html.escape(gu1 + "માં " if one else "")}પશુપાલન અને ડેરી: હવામાન પ્રમાણે સંભાળ</h1>
<p style="margin:4px 0">જિલ્લો પસંદ કરો: આજે ગાય-ભેંસ, વાછરડાં અને બકરાં માટે શું કરવું, તે જુઓ કે ▶ દબાવીને સાંભળો.</p>
<div class="ctl"><label for="ds"><b>જિલ્લો:</b></label><select id="ds">{opts}</select></div>
<nav class="jump"><a href="#live">📅 આજની સલાહ</a><a href="#help">📞 1962</a><a href="#season">🌦️ ઋતુ</a><a href="#animals">🐄 પશુ</a><a href="#signs">🚨 ચિહ્નો</a><a href="#vaccine">💉 રસી</a><a href="#fodder">🌾 ચારો</a><a href="#sahay">📝 સહાય</a><a href="#faq">❓ પ્રશ્નો</a></nav>
<div class="box" id="live" style="scroll-margin-top:12px;border:2px solid #1b5632"><p class="crumb">આગાહી લોડ થાય છે…</p></div>
<div class="sos" id="help"><b>📞 પશુ બીમાર છે? 1962 પર મફત ફોન કરો</b><a class="call" href="tel:1962">ફોન કરો</a>
<small>સરકારી પશુ હેલ્પલાઇન: ફરતું પશુ દવાખાનું કે કરુણા એનિમલ એમ્બ્યુલન્સ આવે છે. દૂધ મંડળીના મંત્રી અને નજીકના પશુ દવાખાનાનો નંબર પણ ફોનમાં સાચવી રાખો.</small></div>

<section class="sec" id="season" style="--c:#dcefe2"><h2>🌦️ ઋતુ પ્રમાણે સંભાળ</h2><div class="in">{seas}</div></section>

<section class="sec" id="animals" style="--c:#fbeccc"><h2>🐄 કયા પશુની કેવી સંભાળ?</h2><div class="in">{secs}</div></section>

<section class="sec" id="signs" style="--c:#fbd9d6"><h2>🚨 આ દેખાય તો તરત પશુ ચિકિત્સકને બોલાવો</h2><div class="in">
<div class="chips">{"".join(f"<span>{html.escape(x)}</span>" for x in SIGNS)}</div>
<p class="note">ઘરગથ્થુ ઉપાયમાં સમય ન બગાડો; તરત 1962 પર ફોન કરો.</p>
<button type="button" class="sbtn" data-say="{html.escape("આ દેખાય તો તરત પશુ ચિકિત્સકને બોલાવો. " + ". ".join(SIGNS) + ". ઘરગથ્થુ ઉપાયમાં સમય ન બગાડો, તરત 1962 પર ફોન કરો.")}">▶ સાંભળો</button></div></section>

<section class="sec" id="vaccine" style="--c:#e6e0f5"><h2>💉 રસી: યાદ રાખો</h2><div class="in">
<div class="tiles" style="--t:#f1edfa"><div><b>ખરવા-મોવાસા</b><span>વર્ષમાં 2 વાર</span></div><div><b>ગળસૂંઢો</b><span>ચોમાસા પહેલાં</span></div><div><b>કૃમિ, ઇતરડી</b><span>પશુ ચિકિત્સકને પૂછો</span></div></div>
<p class="note">ગામમાં રસી કેમ્પની તારીખ દૂધ મંડળી કે સરકારી પશુ દવાખાને પૂછો.</p></div></section>

<section class="sec" id="fodder" style="--c:#e3efc9"><h2>🌾 કઈ ઋતુમાં કયો ઘાસચારો વાવવો?</h2><div class="in">
<div class="tiles" style="--t:#f2f7e6">{"".join(f"<div><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in FODDER)}</div>
<p class="note">જાત અને વાવેતરનો સમય તમારા વિસ્તાર પ્રમાણે કૃષિ યુનિવર્સિટી કે ગ્રામ સેવક પાસેથી જાણો.</p></div></section>

<section class="sec" id="sahay" style="--c:#d9e8f6"><h2>📝 સરકારી સહાય</h2><div class="in">
<p style="margin:0 0 6px;font-size:17px">દૂધાળ પશુ, કોઢ, ડેરી ફાર્મ, ચાફ કટર અને બકરાં એકમ માટે સહાયની અરજી <a href="https://ikhedut.gujarat.gov.in/" target="_blank" rel="noopener"><b>i-Khedut પોર્ટલ</b></a> પર “પશુપાલનની યોજનાઓ” માં થાય છે.</p>
<details class="acc"><summary>📄 કયા દસ્તાવેજ જોઈએ?</summary><div><ul><li>આધાર કાર્ડ</li><li>બેંક પાસબુક</li><li>જમીન કે રહેઠાણનો પુરાવો</li><li>જરૂર હોય તો દૂધ મંડળીનો દાખલો</li></ul></div></details>
<p class="note">તારીખ, સહાયની રકમ અને પાત્રતા પોર્ટલ પર કે તાલુકા પશુપાલન કચેરીએ જ ખાતરી કરો. · <a href="/government-schemes/">સરકારી જાહેરાતો</a></p></div></section>

<section class="sec" id="faq" style="--c:#eef1ef"><h2>❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="in">{faq}</div></section>
{f'<section class="sec" style="--c:#eef1ef"><h2>📰 પશુપાલન વિશેના લેખ</h2><div class="in"><ul>{guides}</ul></div></section>' if guides else ''}
<p class="note">🩺 આ માહિતી હવામાન પ્રમાણે સંભાળ અને બચાવ માટે છે; રોગનું નિદાન કે દવાની ભલામણ નથી. પશુ બીમાર લાગે તો 1962 પર ફોન કરો કે પશુ ચિકિત્સકની સલાહ લો.<br>આગાહી: Open-Meteo (ECMWF). ગરમીની અસર તાપમાન અને ભેજ પરથી (ડેરી વિજ્ઞાનનો THI માપદંડ). અપડેટ: {upd} IST.</p>
<details class="acc"><summary>📍 બધા જિલ્લાનું પશુપાલન હવામાન</summary><div><p style="line-height:2;margin:0">{dlinks}</p></div></details>
<script>
let S=null;
{rules}
{pashu}
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]);
const ink=h=>{{const n=parseInt(h.slice(1),16),r=n>>16,g2=n>>8&255,b=n&255;return (r*299+g2*587+b*114)/1000>150?'#16231b':'#ffffff'}};
const st={{get:k=>{{try{{return localStorage.getItem(k)}}catch(e){{return null}}}},set:(k,v)=>{{try{{localStorage.setItem(k,v)}}catch(e){{}}}}}};
let slug=(location.pathname.match(/pashupalan[/]([a-z-]+)[/]/)||[])[1]||new URLSearchParams(location.search).get('d')||st.get('gw-d')||'ahmedabad';if(!D.some(d=>d.slug===slug))slug='ahmedabad';$('ds').value=slug;
const day=()=>S&&new Date().getHours()>=18&&S.data[0].daily.time.length>1?1:0;
const DL=i=>i===0?'આજે':i===1?'આવતીકાલે':new Date(S.data[0].daily.time[i]+'T12:00').toLocaleDateString('gu-IN',{{weekday:'long'}});
function head(){{const k=D.findIndex(d=>d.slug===slug);$('ph').textContent='🐄 '+D[k].gu+'માં પશુપાલન અને ડેરી: હવામાન પ્રમાણે સંભાળ';document.title=D[k].gu+'માં પશુપાલન: આજનું હવામાન અને સંભાળ | ગુજરાત હવામાન'}}
function render(){{if(!S)return;const k=D.findIndex(d=>d.slug===slug),i0=day(),p=pashuDay(k,i0),li=a=>a.map(x=>`<li>${{esc(x)}}</li>`).join('');
 const days=[0,1,2].filter(i=>i<S.data[0].daily.time.length).map(i=>{{const q=pashuDay(k,i);return `<div style="background:${{PCOL[q.lv]}};color:${{ink(PCOL[q.lv])}}"><b style="font-size:14px">${{DL(i)}}</b><div style="font-size:22px">${{q.ico}}</div><div style="font-size:14px">${{pashuShort(q)}}</div></div>`}}).join('');
 const link=location.origin+'/pashupalan/'+slug+'/';
 $('live').innerHTML=`<h2 style="margin:0 0 6px;font-size:22px">${{esc(D[k].gu)}}: પશુઓ માટે ${{i0?'આવતીકાલનું':'આજનું'}} હવામાન</h2>
 <div class="days">${{days}}</div><p style="margin:8px 0 0;font-weight:700;font-size:18px">${{p.lv?'🟡':'🟢'}} ${{esc(pashuTag(p))}}</p><p class="dsum">${{esc(pashuHead(k,i0))}}</p>
 <div class="btns"><button type="button" class="sbtn" id="pl">▶ પશુપાલન સલાહ સાંભળો</button><a class="wa" href="https://wa.me/?text=${{encodeURIComponent('🐄 '+D[k].gu+': પશુઓ માટે હવામાન સલાહ (ગુજરાતીમાં સાંભળો): '+link)}}" target="_blank" rel="noopener">WhatsApp પર મોકલો</a><a href="/${{slug}}/">🌤️ ${{esc(D[k].gu)}}નું પૂરું હવામાન</a></div>
 <div class="tiles" style="grid-template-columns:repeat(auto-fill,minmax(240px,1fr));margin-top:8px">${{p.todo.length>1?`<div style="background:#e8f4ec"><b>✅ શું કરવું</b><ul style="margin:4px 0 0;padding-left:20px">${{li(p.todo.slice(1))}}</ul></div>`:''}}${{p.avoid.length?`<div style="background:#fdeceb"><b>⛔ શું ન કરવું</b><ul style="margin:4px 0 0;padding-left:20px">${{li(p.avoid)}}</ul></div>`:''}}</div>`;
 document.title=(location.pathname.length>13?D[k].gu+'માં પશુપાલન: આજનું હવામાન અને સંભાળ':'{html.escape("પશુપાલન અને ડેરી: હવામાન પ્રમાણે સંભાળ")}')+' | ગુજરાત હવામાન'}}
document.addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;
 if(b.id==='pl'){{const k=D.findIndex(d=>d.slug===slug);pSpeak(pashuSay(k,day()),b,'▶ પશુપાલન સલાહ સાંભળો');return}}
 if(b.dataset.say)pSpeak(b.dataset.say,b,'▶ સાંભળો')}});
$('ds').addEventListener('change',e=>{{slug=e.target.value;st.set('gw-d',slug);history.replaceState(null,'','/pashupalan/'+slug+'/');head();render()}});
fetch('/data/summary.json?'+Math.floor(Date.now()/6e5),{{cache:'no-store'}}).then(r=>r.json()).then(j=>{{S=j;render()}}).catch(()=>{{$('live').innerHTML='<p>આગાહી હમણાં લોડ થઈ શકી નથી. થોડી વાર પછી ફરી પ્રયાસ કરો.</p>'}});
if('speechSynthesis' in window)speechSynthesis.getVoices();
</script>"""
    out = os.path.join(ROOT, "pashupalan", *([one[0]] if one else []))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, url, head, body))
