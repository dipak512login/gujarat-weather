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


def build():
    cards = []
    for ic, name, amt, who, src, link in SCHEMES:
        amt_html = (f'<p class="amt">{e(amt)}</p>' if amt else '<p class="amt na">સહાયનો દર: આઇ-ખેડૂત પર યોજનાની વિગતમાં જુઓ</p>')
        cards.append(f'<div class="sy"><h3>{ic} {e(name)}</h3>{amt_html}<p>{e(who)}</p>'
                     f'<small>સ્ત્રોત: {e(src)} · <a href="{e(link)}" target="_blank" rel="noopener">સત્તાવાર લિંક</a></small></div>')
    try:
        opened = news.open_schemes()
    except Exception:  # noqa: BLE001
        opened = ""
    steps = "".join(f"<li><b>{e(t)}</b><br>{d}</li>" for t, d in STEPS)
    docs = "".join(f"<li>{e(d)}</li>" for d in DOCS)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
                                                         {"@type": "ListItem", "position": 2, "name": "ખેડૂત સબસિડી", "item": URL}]}]}
    css = """.sy{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px;margin:10px 0}.sy h3{margin:0 0 4px;font-size:18px}
.sy p{margin:4px 0;font-size:16px;line-height:1.5}.sy .amt{font-size:18px;font-weight:800;color:#1b5632;background:#eef7f0;border-radius:10px;padding:6px 10px}
.sy .amt.na{font-size:15px;font-weight:600;color:#5b6b61;background:#f3f6f3}.sy small{color:#5b6b61;font-size:13px}
.bx{background:#fff8e1;border:2px solid #e9b61b;border-radius:14px;padding:10px 14px;margin:12px 0}.bx p{margin:4px 0;font-size:16px}
.ffs{background:#e8f1fb;border:2px solid #8fb3df;border-radius:16px;padding:12px 14px;margin:14px 0}.ffs h2{margin:0 0 6px}.ffs li,.st li,.dc li{margin:6px 0;font-size:16px;line-height:1.5}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.toc a{background:#1b5632;color:#fff;border-radius:999px;padding:7px 13px;font-weight:700;text-decoration:none;font-size:15px}
.fq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:8px 0}.fq summary{font-weight:700;cursor:pointer}"""
    body = f"""<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › ખેડૂત સબસિડી</p>
<h1>💰 iKhedut (આઇ-ખેડૂત) 2026-27: ખેડૂત સહાય યોજના, સબસિડી અને ખાતર બુકિંગ</h1>
<div class="bx"><p>ગુજરાતના ખેડૂતો માટે મુખ્ય સહાય યોજનાઓ એક જગ્યાએ. <b>રકમ ફક્ત સરકારી સ્ત્રોતમાં લખી હોય ત્યારે જ</b> બતાવી છે (છેલ્લે ચકાસ્યું: {CHECKED}). નિયમ દર વર્ષે બદલાઈ શકે છે, એટલે અરજી પહેલાં આઇ-ખેડૂત પર યોજનાની વિગત જુઓ.</p>
<p>⚠️ અરજી મફત છે. કોઈને પૈસા, OTP કે બેંક વિગત ન આપો. આ સરકારી વેબસાઇટ નથી.</p></div>
<div class="toc"><a href="#chalu">હાલ ચાલુ</a><a href="#sahay">સહાય યોજનાઓ</a><a href="#khatar">ખાતર બુકિંગ</a><a href="#arji">અરજી કેવી રીતે</a><a href="#faq">પ્રશ્નો</a></div>
<div id="chalu"></div>{opened or '<p>હાલ કોઈ ચાલુ અરજીની ચકાસેલી માહિતી નથી.</p>'}
<h2 id="sahay">🏛️ મુખ્ય સહાય યોજનાઓ</h2>{''.join(cards)}
<div class="ffs" id="khatar"><h2>🧪 ખાતર બુકિંગ: FFS એપ</h2>
<p>ભારત સરકારની નવી વ્યવસ્થામાં સબસિડીવાળું રાસાયણિક ખાતર (યુરિયા, DAP વગેરે) મોબાઇલથી અગાઉથી બુક કરી શકાય છે. ગુજરાતમાં 12 નવેમ્બર 2026થી અમદાવાદ જિલ્લામાં પાયલોટ શરૂ થયો છે; બીજા જિલ્લામાં ધીમે ધીમે.</p>
<ol><li>Android ફોનમાં Google Play Storeમાંથી <b>‘Framework for Fertilizer Sale’</b> એપ લો.</li>
<li>પાક અને જમીનની વિગત ભરો; એપ <b>QR કોડ</b> આપશે.</li>
<li>ખાતર લેવા જાઓ ત્યારે એ જ ફોન સાથે રાખો; માન્ય વિક્રેતા QR સ્કેન કરીને ખાતર આપશે.</li>
<li>સ્માર્ટફોન ન હોય તો વિક્રેતા, તાલુકા/જિલ્લા સંઘ કે સહકારી મંડળીમાંથી પણ અગાઉથી બુક થઈ શકે.</li></ol>
<p>તમારા જિલ્લામાં ચાલુ છે કે નહીં તે ગ્રામ સેવક કે નજીકની ખેતીવાડી કચેરીમાં પૂછો. ખાતરની થેલી પર છાપેલા ભાવથી વધુ ન ચૂકવો.</p></div>
<h2 id="arji">📝 આઇ-ખેડૂત પર અરજી કેવી રીતે કરવી</h2><ol class="st">{steps}</ol>
<h3>📂 તૈયાર રાખવાના દસ્તાવેજ</h3><ul class="dc">{docs}</ul>
<p>વધુ: <a href="/government-schemes/">બધી સરકારી યોજનાઓ અને જાહેરાતો</a> · <a href="/helpline/">ખેડૂત હેલ્પલાઇન</a> · <a href="https://gjfr.agristack.gov.in/" target="_blank" rel="noopener">ફાર્મર રજીસ્ટ્રી</a></p>
<h2 id="faq">❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="fq">{faq}</div>
<p class="meta">માહિતી સરકારી સ્ત્રોત (myScheme, આઇ-ખેડૂત, સરકારી જાહેરાતો) પરથી. ભૂલ દેખાય તો <a href="/sudhara-ane-fariyad/">જણાવો</a>.</p>"""
    os.makedirs(os.path.join(ROOT, "khedut-subsidy"), exist_ok=True)
    open(os.path.join(ROOT, "khedut-subsidy", "index.html"), "w", encoding="utf-8").write(news.page(
        T,
        DSC,
        URL, news.og(T, DSC) + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{css}</style>', body))
    return ["khedut-subsidy"]
