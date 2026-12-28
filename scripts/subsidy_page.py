"""/khedut-subsidy/  Gujarat farmer subsidies: iKhedut how-to, the main assistance schemes, and fertiliser booking (FFS app).
Rule: an amount is shown only when an official source (myScheme / government announcement in the Assembly or Cabinet) states it,
with that source and the date checked. Anything not confirmed says "rate on iKhedut". Currently open applications come from
content/schemes/*.md (same cards as the schemes page), so dates stay exact and expire by themselves.
"""
import html
import json
import os

import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
URL = SITE + "khedut-subsidy/"
CHECKED = "27 ડિસેમ્બર 2026"
IK = "https://ikhedut.gujarat.gov.in/"
e = html.escape

# (icon, name, amount or None, who / condition, source line, link)
SCHEMES = [
    ("🚜", "ટ્રેક્ટર સહાય", "ખર્ચના 25% અથવા ₹1,00,000, બેમાંથી જે ઓછું",
     "ખાતેદાર ખેડૂત; સરકારની માન્ય યાદીના મોડેલ પર જ સહાય. 2025-26થી મર્યાદા ₹60,000 પરથી વધારીને ₹1 લાખ.",
     "કૃષિ મંત્રીની જાહેરાત (2025); 2026-27 માટે ₹800 કરોડની જોગવાઈ (વિધાનસભા, ફેબ્રુ. 2026)", IK),
    ("🛸", "ડ્રોનથી દવા/ખાતર છંટકાવ સહાય", "છંટકાવ ખર્ચના 90% અથવા ₹500 પ્રતિ એકર પ્રતિ છંટકાવ, જે ઓછું",
     "ખાતા દીઠ એક છંટકાવમાં વધુમાં વધુ 5 એકર સુધી સહાય.", "myScheme (ભારત સરકાર), કૃષિ વિભાગ ગુજરાત",
     "https://www.myscheme.gov.in/schemes/uadtas"),
    ("📱", "સ્માર્ટફોન ખરીદી સહાય", "ફોનની કિંમતના 40% અથવા ₹6,000, જે ઓછું",
     "ખાતેદાર ખેડૂત; ખાતા દીઠ એક વાર.", "myScheme (ભારત સરકાર); રાજ્ય બજેટ જાહેરાત",
     "https://www.myscheme.gov.in/schemes/sapsf"),
    ("🏚️", "મુખ્યમંત્રી પાક સંગ્રહ સ્ટ્રક્ચર (ખેતરમાં ગોડાઉન)", "વધુમાં વધુ ₹2,00,000 (600 ચો. ફૂટ સુધી)",
     "પહેલાં 300 ચો. ફૂટ માટે ₹1 લાખ હતા; 300 થી 600 ચો. ફૂટ વચ્ચે ચો. ફૂટ દીઠ પ્રમાણસર સહાય.",
     "રાજ્ય કેબિનેટ નિર્ણય, મે 2026", IK),
    ("🐄", "પ્રાકૃતિક ખેતી: દેશી ગાય નિભાવ સહાય", "₹900 પ્રતિ મહિને (વર્ષે ₹10,800), એક ગાય માટે",
     "દેશી ગાય આધારિત પૂરી પ્રાકૃતિક ખેતી કરતા ખેડૂત; 8-અ ખાતા દીઠ એક લાભાર્થી.", "myScheme (ભારત સરકાર), કૃષિ વિભાગ ગુજરાત",
     "https://www.myscheme.gov.in/schemes/smpacmetf"),
    ("🌱", "કપાસ ઉત્પાદકતા મિશન (કેન્દ્ર)", "હેક્ટર દીઠ ₹14,000 સુધી",
     "2026-27 થી 2030-31; રાજ્યના 21 જિલ્લા. અરજી આઇ-ખેડૂત પર.", "કૃષિ મંત્રીની જાહેરાત, જુલાઈ 2026", IK),
    ("💰", "PM-કિસાન સન્માન નિધિ", "વર્ષે ₹6,000, ત્રણ હપ્તામાં સીધા બેંક ખાતામાં",
     "e-KYC અને ફાર્મર રજીસ્ટ્રી (ખેડૂત ID) જરૂરી.", "pmkisan.gov.in", "https://pmkisan.gov.in/"),
    ("⚙️", "ખેત ઓજાર સહાય (પાવર ટીલર, રોટાવેટર, સનેડો, થ્રેશર વગેરે)", None,
     "સામાન્ય, અનુસૂચિત જાતિ (SC) અને અનુસૂચિત જનજાતિ (ST) ખેડૂતો માટે અલગ યોજના; સહાયનો દર સાધન અને વર્ગ પ્રમાણે જુદો.",
     "myScheme / આઇ-ખેડૂત", IK),
    ("🛻", "કિસાન પરિવહન યોજના (માલવાહક વાહન)", None,
     "600 થી 1500 કિલો ક્ષમતાના માલવાહક વાહન માટે સહાય.", "myScheme (ભારત સરકાર)", "https://www.myscheme.gov.in/schemes/kpyg"),
    ("💧", "ટપક અને ફુવારા સિંચાઈ", None,
     "ગુજરાત ગ્રીન રિવોલ્યુશન કંપની (GGRC) મારફતે; સહાયનો દર ખેડૂતના વર્ગ અને વિસ્તાર પ્રમાણે.", "GGRC", "https://ggrc.co.in/"),
    ("☀️", "સોલર પંપ (PM-કુસુમ)", None,
     "કેન્દ્ર અને રાજ્યની સંયુક્ત સહાય; વિગત અને અરજી માટે તમારી વીજ કંપની કે ખેતીવાડી કચેરીનો સંપર્ક કરો.",
     "pmkusum.mnre.gov.in", "https://pmkusum.mnre.gov.in/"),
]

DOCS = ["7/12 અને 8-અનો ઉતારો (નામ અને સર્વે નંબર સાચા હોય)", "આધાર કાર્ડ, આધાર સાથે જોડાયેલો મોબાઇલ નંબર",
        "બેંક પાસબુક (ખાતું આધાર સાથે જોડાયેલું, જેથી સહાય સીધી જમા થાય)", "ફાર્મર રજીસ્ટ્રી (ખેડૂત ID) જ્યાં માગે ત્યાં",
        "SC/ST હોય તો જાતિનો દાખલો; સાધન ખરીદ્યા પછી પાકું બિલ"]
STEPS = [
    ("યોજના ખુલે ત્યારે અરજી કરો", f'<a href="{IK}" rel="noopener" target="_blank">ikhedut.gujarat.gov.in</a> પર કે ગ્રામ પંચાયતના VCE / CSC કેન્દ્ર પરથી. દરેક યોજના થોડા દિવસ માટે જ ખુલે છે.'),
    ("વિગતો ધ્યાનથી ભરો", "નામ 7/12, આધાર અને બેંકમાં એક સરખું હોવું જોઈએ; ફરક હોય તો અરજી અટકી શકે."),
    ("અરજી નંબર સાચવો", "પ્રિન્ટ કે સ્ક્રીનશોટ રાખો; સ્થિતિ જોવા માટે એ જ જોઈશે."),
    ("સ્થિતિ જુઓ", "પોર્ટલ પર અરજી ‘બાકી’, ‘મંજૂર’ કે ‘નામંજૂર’ દેખાશે."),
    ("મંજૂરી પછી જ ખરીદી", "પૂર્વ-મંજૂરી મળે પછી સાધન ખરીદો, સહી કરેલી અરજી અને બિલ ખેતીવાડી કચેરીએ જમા કરો; સહાય બેંક ખાતામાં આવે છે."),
]
FAQ = [
    ("iKhedut (આઇ-ખેડૂત) પોર્ટલ શું છે?", "ગુજરાત સરકારના કૃષિ, ખેડૂત કલ્યાણ અને સહકાર વિભાગનું સત્તાવાર પોર્ટલ ikhedut.gujarat.gov.in, જ્યાં ખેતી, બાગાયત, પશુપાલન અને મત્સ્યોદ્યોગની સહાય યોજનાઓ માટે ઓનલાઇન અરજી થાય છે. આ પાનું તેની માર્ગદર્શિકા છે, સરકારી વેબસાઇટ નથી."),
    ("આઇ-ખેડૂત પર અરજી ક્યારે થાય છે?", "દરેક યોજના વર્ષમાં ચોક્કસ સમય માટે જ ખુલે છે. 2026-27 માટે મુખ્ય અરજી 27 માર્ચથી 26 એપ્રિલ 2026 સુધી ચાલુ હતી; કેટલીક યોજના વચ્ચે ફરી ખુલે છે. હાલ ચાલુ અરજી આ પાનાના ‘હાલ ચાલુ’ વિભાગમાં બતાવીએ છીએ."),
    ("ટ્રેક્ટર પર કેટલી સહાય મળે?", "2025-26થી ખર્ચના 25% અથવા ₹1,00,000, બેમાંથી જે ઓછું. ફક્ત માન્ય યાદીના મોડેલ પર."),
    ("ખાતર ઓનલાઇન કેવી રીતે બુક થાય?", "‘Framework for Fertilizer Sale’ (FFS) એપમાં પાક અને જમીનની વિગત ભરી QR કોડ મળે; એ ફોન લઈને માન્ય વિક્રેતા પાસેથી સબસિડીવાળું ખાતર મળે. તમારા જિલ્લામાં ચાલુ છે કે નહીં તે ગ્રામ સેવક કે ખેતીવાડી કચેરીમાં પૂછો."),
    ("સહાય માટે કોઈ પૈસા માગે તો?", "આઇ-ખેડૂત પર અરજી મફત છે. કોઈ એજન્ટને પૈસા, OTP કે બેંક વિગત ન આપો."),
]


T = "iKhedut પોર્ટલ 2026-27: ખેડૂત સહાય યોજના અને સબસિડી માર્ગદર્શિકા"
DSC = "આઇ-ખેડૂત (iKhedut) પર ખેડૂત સહાય યોજના: ટ્રેક્ટર 25% અથવા ₹1 લાખ, ડ્રોન છંટકાવ ₹500/એકર, સ્માર્ટફોન ₹6,000, પાક સંગ્રહ ₹2 લાખ. અરજી, દસ્તાવેજ અને ખાતર બુકિંગ."


# (category, short amount for the cards) per scheme, in SCHEMES order; categories drive the filter chips
CAT = ["m", "m", "m", "f", "c", "c", "c", "m", "m", "f", "f"]
CATS = [("all", "બધી", "#1b5632"), ("m", "🚜 સાધન અને વાહન", "#c9621a"), ("f", "🏗️ ખેતર સુવિધા", "#2f7fd1"), ("c", "💵 સીધી સહાય", "#2e9e5b")]
CCOL = {"m": ("#fff1e4", "#c9621a"), "f": ("#e6f1fd", "#2f7fd1"), "c": ("#e6f6ea", "#2e9e5b")}
# headline tiles: each figure is from SCHEMES above (same source, same check date)
HERO = [("🚜", "ટ્રેક્ટર", "₹1 લાખ", "સુધી"), ("🏚️", "ખેતરમાં ગોડાઉન", "₹2 લાખ", "સુધી"),
        ("🛸", "ડ્રોન છંટકાવ", "₹500", "પ્રતિ એકર"), ("💰", "PM-કિસાન", "₹6,000", "દર વર્ષે")]
FFS = [("📲", "એપ લો", "Play Storeમાંથી ‘Framework for Fertilizer Sale’"), ("📝", "વિગત ભરો", "પાક અને જમીનની વિગત"),
       ("🔳", "QR કોડ", "એપ QR કોડ આપશે"), ("🛒", "ખાતર લો", "માન્ય વિક્રેતા QR સ્કેન કરીને આપશે")]


def build():
    cards = []
    for k, (ic, name, amt, who, src, link) in enumerate(SCHEMES):
        c = CAT[k]
        bg, fg = CCOL[c]
        amt_html = (f'<p class="amt">{e(amt)}</p>' if amt else '<p class="amt na">સહાયનો દર: આઇ-ખેડૂત પર યોજનાની વિગતમાં જુઓ</p>')
        cards.append(f'<div class="sy" data-c="{c}" style="--bg:{bg};--fg:{fg}"><div class="syh"><span class="ic">{ic}</span><h3>{e(name)}</h3></div>{amt_html}'
                     f'<p class="who">👤 {e(who)}</p>'
                     f'<div class="sf2"><small>સ્ત્રોત: {e(src)}</small><a href="{e(link)}" target="_blank" rel="noopener">સત્તાવાર લિંક ↗</a></div></div>')
    try:
        opened = news.open_schemes()
    except Exception:  # noqa: BLE001
        opened = ""
    steps = "".join(f'<li><span class="n">{i}</span><div><b>{e(t)}</b><p>{d}</p></div></li>' for i, (t, d) in enumerate(STEPS, 1))
    docs = "".join(f'<li><label><input type="checkbox" data-i="{i}"><span>{e(d)}</span></label></li>' for i, d in enumerate(DOCS))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    hero = "".join(f'<div><i>{ic}</i><small>{e(t)}</small><b>{e(v)}</b><small>{e(u)}</small></div>' for ic, t, v, u in HERO)
    chips = "".join(f'<button type="button" data-c="{c}" aria-pressed="{"true" if c == "all" else "false"}" style="--k:{col}">{e(l)}</button>' for c, l, col in CATS)
    ffs = "".join(f'<div><i>{ic}</i><b>{i}. {e(t)}</b><small>{e(d)}</small></div>' for i, (ic, t, d) in enumerate(FFS, 1))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
                                                         {"@type": "ListItem", "position": 2, "name": "ખેડૂત સબસિડી", "item": URL}]}]}
    css = """.hero{background:linear-gradient(135deg,#1b5632,#2e7d4a);color:#fff;border-radius:20px;padding:16px;margin:10px 0 12px}
.hero h2{margin:0 0 2px;font-size:19px;color:#fff}.hero p{margin:0 0 10px;font-size:15px;opacity:.9}
.hg{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}@media(min-width:700px){.hg{grid-template-columns:repeat(4,1fr)}}
.hg div{background:#ffffff1c;border:1px solid #ffffff33;border-radius:14px;padding:10px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:1px}
.hg i{font-style:normal;font-size:30px;line-height:1.1}.hg b{font-size:24px;color:#ffe066;line-height:1.15}.hg small{font-size:13px;opacity:.95}
.safe{display:flex;gap:10px;align-items:center;background:#fdecea;border:2px solid #d4553a;border-radius:14px;padding:10px 14px;margin:10px 0;font-size:16px;line-height:1.45;color:#5a1a0c}.safe i{font-style:normal;font-size:28px}
.bx{background:#fff8e1;border:1px solid #e9b61b;border-radius:14px;padding:8px 14px;margin:10px 0}.bx p{margin:4px 0;font-size:15px;line-height:1.5}
.toc{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px 0}
.toc a{display:flex;flex-direction:column;align-items:center;gap:2px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 4px;font-weight:700;text-decoration:none;color:#16231b;font-size:14px;text-align:center;box-shadow:0 2px 6px rgba(0,0,0,.05)}
.toc a i{font-style:normal;font-size:26px}
h2.sec{display:flex;align-items:center;gap:8px;margin:22px 0 8px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0 10px}.chips button{font:inherit;font-size:15px;font-weight:700;border:2px solid var(--k);color:var(--k);background:#fff;border-radius:999px;padding:7px 12px;cursor:pointer}
.chips button[aria-pressed=true]{background:var(--k);color:#fff}
.sgrid{display:grid;gap:10px}@media(min-width:760px){.sgrid{grid-template-columns:1fr 1fr}}
.sy{background:#fff;border:1px solid var(--line);border-top:5px solid var(--fg);border-radius:16px;padding:12px 14px;display:flex;flex-direction:column;gap:6px;box-shadow:0 2px 8px rgba(0,0,0,.05)}
.sy[hidden]{display:none}.syh{display:flex;align-items:center;gap:10px}.syh h3{margin:0;font-size:18px;line-height:1.3}
.sy .ic{flex:none;width:48px;height:48px;border-radius:50%;background:var(--bg);display:flex;align-items:center;justify-content:center;font-size:26px}
.sy p{margin:0;font-size:16px;line-height:1.5}.sy .amt{font-size:18px;font-weight:800;color:var(--fg);background:var(--bg);border-radius:12px;padding:8px 12px}
.sy .amt.na{font-size:15px;font-weight:600;color:#5b6b61;background:#f3f6f3}.sy .who{color:#3c4a41}
.sf2{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;border-top:1px dashed var(--line);padding-top:6px;margin-top:auto}
.sf2 small{color:#5b6b61;font-size:13px;flex:1;min-width:150px}.sf2 a{font-size:14px;font-weight:700;color:var(--fg);border:1.5px solid var(--fg);border-radius:999px;padding:4px 10px;text-decoration:none;white-space:nowrap}
.ffs{background:linear-gradient(135deg,#e8f1fb,#d6e7fa);border:2px solid #8fb3df;border-radius:18px;padding:14px;margin:14px 0}.ffs h2{margin:0 0 6px}.ffs p{font-size:16px;line-height:1.55;margin:6px 0}
.fs{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin:10px 0}@media(min-width:700px){.fs{grid-template-columns:repeat(4,1fr)}}
.fs div{background:#fff;border-radius:14px;padding:10px;text-align:center;display:flex;flex-direction:column;gap:2px;position:relative}.fs i{font-style:normal;font-size:30px}.fs b{font-size:16px;color:#0c3d73}.fs small{font-size:13px;color:#3c4a41;line-height:1.35}
.tip{background:#fff;border-left:5px solid #2f7fd1;border-radius:10px;padding:8px 12px;font-size:15px!important}
ol.tl{list-style:none;padding:0;margin:8px 0;position:relative}ol.tl:before{content:"";position:absolute;left:19px;top:10px;bottom:10px;width:3px;background:#cfe0d4}
ol.tl li{display:flex;gap:12px;margin:0 0 12px;position:relative}ol.tl .n{flex:none;width:40px;height:40px;border-radius:50%;background:#1b5632;color:#fff;font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #f3f6f3}
ol.tl li div{background:#fff;border:1px solid var(--line);border-radius:14px;padding:8px 12px;flex:1}ol.tl b{font-size:17px}ol.tl p{margin:2px 0 0;font-size:15px;line-height:1.5}
.dcb{background:#fff;border:2px solid #e9b61b;border-radius:16px;padding:12px 14px;margin:10px 0}.dcb h3{margin:0 0 4px;display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}
.dcb .pg{font-size:14px;font-weight:800;background:#fff6d6;color:#7a5a00;border-radius:999px;padding:3px 10px}.dcb .bar{height:8px;background:#f1ead2;border-radius:6px;overflow:hidden;margin:6px 0 8px}.dcb .bar span{display:block;height:100%;width:0;background:#2e9e5b;transition:width .3s}
ul.dc{list-style:none;padding:0;margin:0}ul.dc li{margin:6px 0}ul.dc label{display:flex;gap:10px;align-items:flex-start;font-size:16px;line-height:1.45;cursor:pointer;background:#fafbf7;border-radius:10px;padding:8px 10px}
ul.dc input{width:22px;height:22px;flex:none;accent-color:#2e9e5b;margin:1px 0 0}ul.dc input:checked+span{color:#5b6b61;text-decoration:line-through}
.fq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:8px 0}.fq summary{font-weight:700;cursor:pointer;font-size:16px}.fq details[open]{border-color:#1b5632}.fq p{font-size:15px;line-height:1.55}
.more{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.more a{background:#eef4ef;border-radius:999px;padding:7px 13px;font-weight:700;text-decoration:none;color:#1b5632;font-size:15px}"""
    js = """<script>(function(){var cs=document.querySelectorAll('.chips button'),ss=document.querySelectorAll('.sy');
cs.forEach(function(b){b.addEventListener('click',function(){var c=b.dataset.c;cs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
ss.forEach(function(s){s.hidden=!(c==='all'||s.dataset.c===c)})})});
var bx=document.querySelectorAll('ul.dc input'),pg=document.getElementById('dpg'),br=document.getElementById('dbar'),K='gw-docs',st={};
try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
function up(){var n=0;bx.forEach(function(x){if(x.checked)n++});pg.textContent=n+' / '+bx.length+' તૈયાર'+(n===bx.length?' ✅':'');br.style.width=(100*n/bx.length)+'%'}
bx.forEach(function(x){x.checked=!!st[x.dataset.i];x.addEventListener('change',function(){st[x.dataset.i]=x.checked?1:0;try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}up()})});up()})()</script>"""
    body = f"""<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › ખેડૂત સબસિડી</p>
<h1>💰 iKhedut (આઇ-ખેડૂત) 2026-27: ખેડૂત સહાય યોજના, સબસિડી અને ખાતર બુકિંગ</h1>
<div class="hero"><h2>કઈ યોજનામાં કેટલી સહાય?</h2><p>મુખ્ય સહાય એક નજરે (વિગત નીચે)</p><div class="hg">{hero}</div></div>
<div class="safe"><i>🚫</i><div><b>અરજી મફત છે.</b> કોઈને પૈસા, OTP કે બેંક વિગત ન આપો. આ સરકારી વેબસાઇટ નથી.</div></div>
<div class="toc"><a href="#chalu"><i>📌</i>હાલ ચાલુ</a><a href="#sahay"><i>🏛️</i>સહાય યોજના</a><a href="#khatar"><i>🧪</i>ખાતર બુકિંગ</a><a href="#arji"><i>📝</i>અરજી કેવી રીતે</a><a href="#docs"><i>📂</i>દસ્તાવેજ</a><a href="#faq"><i>❓</i>પ્રશ્નો</a></div>
<div class="bx"><p>ગુજરાતના ખેડૂતો માટે મુખ્ય સહાય યોજનાઓ એક જગ્યાએ. <b>રકમ ફક્ત સરકારી સ્ત્રોતમાં લખી હોય ત્યારે જ</b> બતાવી છે (છેલ્લે ચકાસ્યું: {CHECKED}). નિયમ દર વર્ષે બદલાઈ શકે છે, એટલે અરજી પહેલાં આઇ-ખેડૂત પર યોજનાની વિગત જુઓ.</p></div>
<div id="chalu"></div>{opened or '<p>હાલ કોઈ ચાલુ અરજીની ચકાસેલી માહિતી નથી.</p>'}
<h2 class="sec" id="sahay">🏛️ મુખ્ય સહાય યોજનાઓ</h2><div class="chips">{chips}</div><div class="sgrid">{''.join(cards)}</div>
<div class="ffs" id="khatar"><h2>🧪 ખાતર બુકિંગ: FFS એપ</h2>
<p>ભારત સરકારની નવી વ્યવસ્થામાં સબસિડીવાળું રાસાયણિક ખાતર (યુરિયા, DAP વગેરે) મોબાઇલથી અગાઉથી બુક કરી શકાય છે. ગુજરાતમાં 12 નવેમ્બર 2026થી અમદાવાદ જિલ્લામાં પાયલોટ શરૂ થયો છે; બીજા જિલ્લામાં ધીમે ધીમે.</p>
<div class="fs">{ffs}</div>
<p class="tip">📵 સ્માર્ટફોન ન હોય તો વિક્રેતા, તાલુકા/જિલ્લા સંઘ કે સહકારી મંડળીમાંથી પણ અગાઉથી બુક થઈ શકે. ખાતર લેવા જાઓ ત્યારે એ જ ફોન સાથે રાખો.</p>
<p>તમારા જિલ્લામાં ચાલુ છે કે નહીં તે ગ્રામ સેવક કે નજીકની ખેતીવાડી કચેરીમાં પૂછો. <b>ખાતરની થેલી પર છાપેલા ભાવથી વધુ ન ચૂકવો.</b></p></div>
<h2 class="sec" id="arji">📝 આઇ-ખેડૂત પર અરજી: 5 પગલાં</h2><ol class="tl">{steps}</ol>
<div class="dcb" id="docs"><h3>📂 દસ્તાવેજ તૈયાર છે? <span class="pg" id="dpg"></span></h3><div class="bar"><span id="dbar"></span></div>
<p style="margin:0 0 6px;font-size:14px;color:#5b6b61">જે તૈયાર હોય તેના પર ટિક કરો; આ ફોનમાં યાદ રહેશે.</p><ul class="dc">{docs}</ul></div>
<div class="more"><a href="/government-schemes/">🏛️ બધી સરકારી યોજનાઓ</a><a href="/helpline/">📞 ખેડૂત હેલ્પલાઇન</a><a href="https://gjfr.agristack.gov.in/" target="_blank" rel="noopener">🪪 ફાર્મર રજીસ્ટ્રી ↗</a></div>
<h2 class="sec" id="faq">❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="fq">{faq}</div>
<p class="meta">માહિતી સરકારી સ્ત્રોત (myScheme, આઇ-ખેડૂત, સરકારી જાહેરાતો) પરથી. ભૂલ દેખાય તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p>{js}"""
    os.makedirs(os.path.join(ROOT, "khedut-subsidy"), exist_ok=True)
    open(os.path.join(ROOT, "khedut-subsidy", "index.html"), "w", encoding="utf-8").write(news.page(
        T,
        DSC,
        URL, news.og(T, DSC) + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{css}</style>', body))
    return ["khedut-subsidy"]
