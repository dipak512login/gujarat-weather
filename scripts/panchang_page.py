"""Build /panchang/: today's Gujarati panchang, choghadiya and rahu kaal for the chosen district,
the sun's nakshatra (traditional rain nakshatras in the monsoon), and the next 7 days.

Numbers come from data/panchang.json (scripts/panchang.py). The page also reads it in the browser,
so it stays right after midnight even before the next build. Tradition is labelled as tradition.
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
GMON = ["જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટેમ્બર", "ઑક્ટોબર", "નવેમ્બર", "ડિસેમ્બર"]
RAIN_NAK = ["રોહિણી", "મૃગશીર્ષ", "આર્દ્રા", "પુનર્વસુ", "પુષ્ય", "આશ્લેષા", "મઘા", "પૂર્વા ફાલ્ગુની", "ઉત્તરા ફાલ્ગુની", "હસ્ત", "ચિત્રા", "સ્વાતિ"]

FAQ = [
    ("પંચક શું છે?", "ચંદ્ર ધનિષ્ઠા નક્ષત્રના બીજા અડધા ભાગથી રેવતી નક્ષત્રના અંત સુધી (કુંભ અને મીન રાશિમાં) હોય તે આશરે પાંચ દિવસને પંચક કહે છે. પરંપરા મુજબ આ સમયમાં કેટલાંક કામ ટાળવામાં આવે છે."),
    ("કમુરતાં ક્યારે હોય છે?", "સૂર્ય ધન રાશિમાં હોય (આશરે 16 ડિસેમ્બરથી ઉત્તરાયણ 14 જાન્યુઆરી સુધી) અને મીન રાશિમાં હોય (આશરે 15 માર્ચથી 14 એપ્રિલ સુધી) ત્યારે કમુરતાં ગણાય છે. પરંપરા મુજબ આ સમયમાં લગ્ન જેવાં શુભ કાર્યો થતાં નથી."),
    ("હોળાષ્ટક શું છે?", "ફાગણ સુદ આઠમથી હોળી (ફાગણ પૂનમ) સુધીના આઠ દિવસને હોળાષ્ટક કહે છે. પરંપરા મુજબ આ દિવસોમાં શુભ કાર્યો ટાળવામાં આવે છે."),
    ("ચોઘડિયું એટલે શું?", "સૂર્યોદયથી સૂર્યાસ્ત સુધીના દિવસને અને સૂર્યાસ્તથી બીજા સૂર્યોદય સુધીની રાતને આઠ-આઠ સરખા ભાગમાં વહેંચવામાં આવે છે. દરેક ભાગને ચોઘડિયું કહે છે. પરંપરામાં અમૃત, શુભ અને લાભ સારાં, ચલ સામાન્ય, અને ઉદ્વેગ, રોગ અને કાળ ટાળવા જેવાં ગણાય છે."),
    ("રાહુ કાળ શું છે?", "પરંપરા મુજબ દિવસના આઠ ભાગમાંથી એક ભાગને રાહુ કાળ ગણવામાં આવે છે, અને તે વારે વારે બદલાય છે. ઘણા લોકો આ સમયમાં નવું કામ શરૂ કરવાનું ટાળે છે."),
    ("ચોઘડિયાનો સમય દરેક જિલ્લામાં કેમ અલગ છે?", "ચોઘડિયું સૂર્યોદય અને સૂર્યાસ્ત પરથી ગણાય છે. કચ્છમાં સૂર્ય ડાંગ કે દાહોદ કરતાં થોડો મોડો ઊગે છે, એટલે સમય થોડી મિનિટ બદલાય છે. ઉપર જિલ્લો પસંદ કરો."),
    ("ગુજરાતી પંચાંગમાં મહિનો ક્યારે પૂરો થાય છે?", "ગુજરાતી પંચાંગમાં મહિનો અમાસે પૂરો થાય છે, અને નવું વર્ષ (વિક્રમ સંવત) દિવાળી પછી કારતક સુદ એકમે શરૂ થાય છે."),
    ("વરસાદી નક્ષત્ર શું છે?", "પરંપરામાં સૂર્ય જે નક્ષત્રમાં હોય તે પરથી ચોમાસાનો સમય ગણાય છે; રોહિણીથી સ્વાતિ સુધીનાં નક્ષત્રો વરસાદી નક્ષત્રો કહેવાય છે. આ પરંપરાગત માન્યતા છે; વરસાદની આગાહી માટે હવામાનની વૈજ્ઞાનિક આગાહી જુઓ."),
    ("આ પંચાંગ કેવી રીતે ગણાય છે?", "તિથિ, નક્ષત્ર અને યોગ સૂર્ય-ચંદ્રની ખગોળીય સ્થિતિ પરથી (લાહિરી અયનાંશ) અમદાવાદના સૂર્યોદય મુજબ ગણાય છે. સ્થાનિક છાપેલા પંચાંગ સાથે થોડી મિનિટનો ફરક હોઈ શકે. તહેવાર અને મુહૂર્ત માટે તમારા પંચાંગ કે ગોર મહારાજની સલાહ લો."),
]

CSS = """.mk{margin:12px 0 4px;padding:10px 12px;border-radius:12px;background:#fff6dc;border:1px solid #f1d58a}.mk p{margin:4px 0;font-size:16px;line-height:1.5}.fz{color:#a33a5b;font-size:14px}

.ctl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:12px 0 8px}
.ctl select{font:inherit;font-size:18px;padding:8px 12px;border-radius:10px;border:1px solid var(--line);background:#fff}
.pc{background:linear-gradient(135deg,#fff8e6,#fdecc8);border:2px solid #e9b61b;border-radius:18px;padding:16px 18px;margin:10px 0}
.pc .dt{font-size:16px;color:#5b4a1a;margin:0}.pc .big{font-size:26px;font-weight:700;margin:4px 0 2px;color:#3a2a00}.pc .vs{font-size:16px;margin:0 0 10px;color:#5b4a1a}
.pg{display:grid;gap:8px;grid-template-columns:repeat(2,1fr)}@media(min-width:700px){.pg{grid-template-columns:repeat(3,1fr)}}
.pg>div{background:#fff;border-radius:14px;padding:10px 12px;border-left:5px solid var(--a,#e9b61b);box-shadow:0 1px 3px #0001}.pg .wide{grid-column:1/-1}.t1{--a:#e9b61b}.t2{--a:#7c5cd6}.t3{--a:#2e9e5b}.t4{--a:#0f6aa8}.t5{--a:#e2608f}.t6{--a:#f08a24}.t7{--a:#5b7bb5}.t8{--a:#8a6d3b}.pg .sm{font-size:16px;line-height:1.35}.ak{font-style:normal;font-size:14px;font-weight:700;background:#fde4ec;color:#9c2a55;border-radius:8px;padding:2px 8px;margin-left:6px}.tag{display:inline-block;margin-top:4px;font-style:normal;font-size:12px;font-weight:700;background:#fff1c9;color:#7a5600;border-radius:6px;padding:1px 7px}.hcs{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 12px}.hc{font-size:14px;font-weight:600;padding:3px 10px;border-radius:999px;border:1px solid #ecd9a0;color:#5b4a1a}.tl{position:relative;margin:6px 2px 30px}.tlb{position:relative;height:30px;border-radius:10px;background:linear-gradient(90deg,#fff3c4,#ffe08a 50%,#ffd0a0);overflow:visible}.tlb i{position:absolute;top:4px;bottom:4px;border-radius:6px;opacity:.92}.nw{position:absolute;top:-6px;bottom:-6px;width:3px;background:#16231b;border-radius:2px;transform:translateX(-1px)}.nw span{position:absolute;top:-20px;left:50%;transform:translateX(-50%);font-size:11px;font-weight:700;background:#16231b;color:#fff;padding:1px 6px;border-radius:6px;white-space:nowrap}.tlt{position:relative;height:18px}.tlt u{position:absolute;top:4px;transform:translateX(-50%);font-size:11px;color:#5b6a60;text-decoration:none}.tlt u:first-child{transform:none}.tlt u:last-child{transform:translateX(-100%)}.tll{list-style:none;margin:0;padding:0;display:grid;gap:6px}.tll li{display:grid;grid-template-columns:14px 1fr auto;gap:2px 10px;align-items:center;padding:8px 10px;border-radius:12px;background:#f7f8f7}.tll li.on{background:#fff6dc;outline:2px solid #e9b61b}.tll .dot{width:14px;height:14px;border-radius:4px;grid-row:span 2}.tll b{font-size:16px}.tll span:not(.dot){font-weight:700;font-size:16px;text-align:right}.tll small{grid-column:2/4;font-size:13px;color:#5b6a60}.pps{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.pp{font-size:14px;font-weight:600;padding:5px 11px;border-radius:999px;color:#2b2b2b}.evl{list-style:none;margin:0;padding:0;display:grid;gap:8px}.evl li{display:flex;gap:12px;align-items:center;padding:8px;border-radius:14px;background:#fff7fa;border:1px solid #f6d7e3}.ed{flex:0 0 56px;text-align:center;background:#fff;border-radius:12px;padding:4px 0;border:1px solid #f1c6d6}.ed b{display:block;font-size:22px;line-height:1.1;color:#9c2a55}.ed small{display:block;font-size:11px;color:#6b5a60}.en p{margin:2px 0;font-size:16px;font-weight:600}.pg b{display:block;font-size:13px;color:#6b5a2a;font-weight:600}.pg span{font-size:18px;font-weight:700}.pg small{display:block;font-size:13px;color:#5b6a60}
.sbtn{display:inline-flex;align-items:center;gap:6px;margin:10px 8px 0 0;padding:8px 14px;border-radius:999px;background:#1b5632;color:#fff;border:0;font:inherit;font-size:16px;font-weight:700;cursor:pointer;text-decoration:none}
.sec{border-radius:16px;margin:18px 0;overflow:hidden;border:1px solid var(--line);background:#fff}
.sec>h2{margin:0;padding:12px 16px;font-size:20px;background:var(--c,#e8f1ea)}.sec>.in{padding:12px 16px}
.ch{display:grid;gap:6px;grid-template-columns:repeat(2,1fr)}@media(min-width:700px){.ch{grid-template-columns:repeat(4,1fr)}}
.ch div{border-radius:10px;padding:8px 10px;font-size:15px;border:1px solid transparent}.ch div b{display:block;font-size:17px}
.q2{background:#e3f3e7;color:#174d2a}.q1{background:#e6eefb;color:#1d3e72}.q0{background:#fdeceb;color:#7a1f1a}
.ch .cur{border:2px solid #16231b;box-shadow:0 2px 8px #0002}.ch .cur b:after{content:" · હમણાં";font-size:13px}
.lg{display:flex;gap:12px;flex-wrap:wrap;font-size:14px;margin:8px 0 0}.lg i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:4px;vertical-align:-1px}
table.wk{width:100%;border-collapse:collapse;font-size:16px}table.wk td,table.wk th{padding:8px 6px;border-bottom:1px solid var(--line);text-align:left}
details.q{border-bottom:1px solid var(--line);padding:8px 0}details.q summary{cursor:pointer;font-weight:700;font-size:17px}
.note{font-size:14px;color:#5b6a60;margin:8px 0 0}
.tabs{display:flex;gap:8px;margin:0 0 10px}.tabs button{font:inherit;font-size:16px;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:#fff;cursor:pointer}.tabs button[aria-pressed=true]{background:#1b5632;color:#fff;border-color:#1b5632}
"""


def _gdate(iso):
    y, m, d = map(int, iso.split("-"))
    return f"{d} {GMON[m - 1]} {y}"


CHG = ["ઉદ્વેગ", "ચલ", "લાભ", "અમૃત", "કાળ", "શુભ", "રોગ"]
CHQ = {"ઉદ્વેગ": 0, "ચલ": 1, "લાભ": 2, "અમૃત": 2, "કાળ": 0, "શુભ": 2, "રોગ": 0}
CHD = [3, 6, 2, 5, 1, 4, 0]  # day start by Python weekday (Mon=0): Mon અમૃત, Tue રોગ, Wed લાભ ... Sun ઉદ્વેગ
RAHU = [1, 6, 4, 5, 3, 2, 7]


def _mins(iso):
    h, m = iso.split("T")[1].split(":")[:2]
    return int(h) * 60 + int(m)


def _hm(m):
    m = round(m) % 1440
    return f"{((m // 60) + 11) % 12 + 1}:{m % 60:02d}"


def _static_times(S, k, day):
    """Sunrise, sunset, day choghadiya and rahu kaal for district k, written into the page for Google."""
    try:
        d = S["data"][k]["daily"]
        i = d["time"].index(day.isoformat())
        sr, ss = _mins(d["sunrise"][i]), _mins(d["sunset"][i])
    except Exception:
        return None
    wd, L = day.weekday(), (ss - sr) / 8
    day_ch = [(CHG[(CHD[wd] + j) % 7], sr + L * j, sr + L * (j + 1)) for j in range(8)]
    r = RAHU[wd]
    return {"sr": _hm(sr), "ss": _hm(ss), "day": day_ch, "rahu": (_hm(sr + L * r), _hm(sr + L * (r + 1)))}


def build(dists):
    S = json.load(open(os.path.join(ROOT, "data", "summary.json"), encoding="utf-8"))
    _page(dists, None, S)
    for i, one in enumerate(dists):
        _page(dists, one, S, i)


PJS = open(os.path.join(os.path.dirname(__file__), 'panchang_page.js'), encoding='utf-8').read()


def _page(dists, one, S, k=None):
    p = json.load(open(os.path.join(ROOT, "data", "panchang.json"), encoding="utf-8"))
    today = datetime.now(IST).date().isoformat()
    x = next((d for d in p["days"] if d["date"] == today), p["days"][1])
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    panch = re.search(r"//@panch\{(.*?)//@panch\}", src, re.S).group(1)
    e = html.escape
    line = f'{x["month"]}{" (અધિક)" if x["adhik"] else ""} {x["paksha"]} {x["tithi"]}'
    gu1 = one[2] if one else ""
    if one:
        title = f"{gu1}નાં આજનાં ચોઘડિયાં અને પંચાંગ: {line} | {one[1]} Choghadiya Today"
        desc = (f"{gu1}માં આજે {_gdate(x['date'])}, {x['vaar']}: આજનું ચોઘડિયું હમણાં કયું ચાલે છે, દિવસ-રાતનાં બધાં ચોઘડિયાં, રાહુ કાળ, સૂર્યોદય-સૂર્યાસ્ત અને પંચાંગ: "
                f"વિક્રમ સંવત {x['samvat']}, {line}, નક્ષત્ર {x['nak']}.")
        url = SITE + f"panchang/{one[0]}/"
    else:
        title = f"આજનું પંચાંગ અને આજનાં ચોઘડિયાં: {line} | Aaj Nu Panchang Gujarati"
        desc = (f"આજે {_gdate(x['date'])}, {x['vaar']}: વિક્રમ સંવત {x['samvat']}, {line}, નક્ષત્ર {x['nak']}, યોગ {x['yoga']}. "
                "આજનું ચોઘડિયું હમણાં કયું ચાલે છે, તમારા જિલ્લાનાં દિવસ-રાતનાં ચોઘડિયાં, રાહુ કાળ, સૂર્યોદય-સૂર્યાસ્ત અને વરસાદી નક્ષત્ર.")
        url = SITE + "panchang/"
    kk = k if one else next((i for i, d in enumerate(dists) if d[0] == "ahmedabad"), 0)
    tm = _static_times(S, kk, datetime.now(IST).date())
    place = gu1 or dists[kk][2]
    if tm:
        ch_html = ("<div class=\"ch\">" + "".join(f'<div class="q{CHQ[n]}"><b>{n}</b>{_hm(a)} – {_hm(b)}</div>' for n, a, b in tm["day"]) + "</div>"
                   f'<p class="note">{e(place)}: સૂર્યોદય સવારે {tm["sr"]}, સૂર્યાસ્ત સાંજે {tm["ss"]}, રાહુ કાળ {tm["rahu"][0]} થી {tm["rahu"][1]}.</p>')
    else:
        ch_html = "<p>ચોઘડિયું લોડ થાય છે…</p>"
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in
                         [("આજે કઈ તિથિ છે?", f"{_gdate(x['date'])}, {x['vaar']}: {line} (વિક્રમ સંવત {x['samvat']}). નક્ષત્ર {x['nak']}.")] + FAQ]}
    head = (f'<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">'
            f'<meta property="og:image" content="{SITE}icons/share-1200x630.png">'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style>')
    opts = "".join(f'<option value="{s}">{e(gu)}</option>' for s, _, gu, *_ in dists)
    faq = "".join(f'<details class="q"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
    body = f"""
<h1 id="ph">📅 {e(gu1 + ": ") if one else ""}આજનું પંચાંગ અને ચોઘડિયાં</h1>
<div class="ctl"><label for="ds"><b>જિલ્લો:</b></label><select id="ds">{opts}</select></div>
<div class="pc" id="pc">
 <p class="dt">{e(_gdate(x['date']))}, {e(x['vaar'])}</p>
 <p class="big">{e(line)}</p>
 <p class="vs">વિક્રમ સંવત {x['samvat']} · નક્ષત્ર {e(x['nak'])}</p>
</div>
<section class="sec" id="chs" style="--c:#e3f3e7"><h2>🕰️ આજનાં ચોઘડિયાં</h2><div class="in">{ch_html}</div></section>
<section class="sec" id="tls" style="--c:#efe7fb"><h2>⏰ આજના શુભ-અશુભ સમય</h2><div class="in"></div></section>
<section class="sec" id="rain" style="--c:#dbe9f7"><h2>🌧️ સૂર્ય નક્ષત્ર અને વરસાદી નક્ષત્ર</h2><div class="in"></div></section>
<section class="sec" id="wk" style="--c:#fff1c9"><h2>📆 આગામી 7 દિવસ</h2><div class="in"></div></section>
<section class="sec" id="fest" style="--c:#fde4ec"><h2>🎉 આગામી તહેવાર અને મોટી તિથિઓ</h2><div class="in"></div></section>
<section class="sec" style="--c:#eef1ef"><h2>❓ વારંવાર પૂછાતા પ્રશ્નો</h2><div class="in">{faq}</div></section>
<details class="sec" style="--c:#eef1ef;padding:0"><summary style="padding:12px 16px;font-weight:700;font-size:18px;cursor:pointer;background:#eef1ef">📍 બધા જિલ્લાનાં આજનાં ચોઘડિયાં</summary><p style="padding:8px 16px;line-height:2;margin:0">{" · ".join(f'<a href="/panchang/{d[0]}/">{e(d[2])}</a>' for d in dists)}</p></details>
<p class="note">🙏 આ માહિતી પરંપરાગત પંચાંગ મુજબ છે; તિથિ-નક્ષત્ર ખગોળીય ગણતરી (લાહિરી અયનાંશ) પરથી, આખા ગુજરાત માટે એક જ (અમદાવાદના સૂર્યોદય સમયે), જેમ છાપેલાં પંચાંગમાં હોય છે. ચોઘડિયું, રાહુ કાળ અને સૂર્યોદય-સૂર્યાસ્તનો સમય <b id="dsN">પસંદ કરેલા જિલ્લા</b>ના સૂર્યોદય-સૂર્યાસ્ત પરથી. સ્થાનિક છાપેલા પંચાંગ સાથે થોડી મિનિટનો ફરક હોઈ શકે; તહેવાર અને મુહૂર્ત માટે તમારું પંચાંગ જુઓ. હવામાનની આગાહી વૈજ્ઞાનિક મોડેલ પરથી છે, પંચાંગ પરથી નહીં.</p>
<script>
const D={json.dumps([{"slug": s, "gu": gu} for s, _, gu, *_ in dists], ensure_ascii=False)};
{panch}
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]);
const st={{get:k=>{{try{{return localStorage.getItem(k)}}catch(e){{return null}}}},set:(k,v)=>{{try{{localStorage.setItem(k,v)}}catch(e){{}}}}}};
const SPK='{news.SPK}';
{PJS}
const RAIN={json.dumps(RAIN_NAK, ensure_ascii=False)},GMON={json.dumps(GMON, ensure_ascii=False)};
const gd=s=>{{const [y,m,d]=s.split('-').map(Number);return d+' '+GMON[m-1]}};
let P=null,S=null,tab='day',slug=(location.pathname.match(/panchang[/]([a-z-]+)[/]/)||[])[1]||new URLSearchParams(location.search).get('d')||st.get('gw-d')||'ahmedabad';if(!D.some(d=>d.slug===slug))slug='ahmedabad';$('ds').value=slug;
function speak(text,btn){{if(!('speechSynthesis' in window))return;const v=speechSynthesis.getVoices().find(v=>/^gu/i.test(v.lang));
 if(btn.dataset.on){{speechSynthesis.cancel();btn.dataset.on='';btn.innerHTML=SPK+' સાંભળો';btn.classList.add('spk-a');return}}
 if(!v){{btn.textContent='આ ફોનમાં ગુજરાતી અવાજ નથી: Settings → Text-to-speech → Google → ગુજરાતી';return}}
 speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(text);u.voice=v;u.lang=v.lang;u.rate=.9;btn.dataset.on='1';btn.innerHTML=SPK+' રોકો';btn.classList.remove('spk-a');
 u.onend=u.onerror=()=>{{btn.dataset.on='';btn.innerHTML=SPK+' સાંભળો';btn.classList.add('spk-a')}};speechSynthesis.speak(u)}}
function times(){{const k=D.findIndex(d=>d.slug===slug);if(!S||k<0)return null;const d=S.data[k].daily,t=ymd(istNow()),i=Math.max(0,d.time.indexOf(t));
 return{{sr:isoMin(d.sunrise[i]),ss:isoMin(d.sunset[i]),nsr:d.sunrise[i+1]?isoMin(d.sunrise[i+1])+1440:isoMin(d.sunrise[i])+1440}}}}
function render(){{const x=pToday(P);if(!x)return;const T=times(),now=istNow(),nm=now.getHours()*60+now.getMinutes(),wd=now.getDay(),dn=D.find(d=>d.slug===slug).gu;if($('dsN'))$('dsN').textContent=dn;
 const sr=T?mm2(T.sr):pT(x.sunrise).h+':'+String(pT(x.sunrise).m).padStart(2,'0'),ss=T?mm2(T.ss):'';
 let rk='';if(T){{const r=rahu(T.sr,T.ss,wd);rk=`${{mm2(r[0])}} થી ${{mm2(r[1])}}`}}
 const said=`આજે ${{gd(x.date)}}, ${{x.vaar}}. વિક્રમ સંવત ${{x.samvat}}, ${{pLine(x)}}. ${{x.tithi}} તિથિ ${{gTime(x.tithi_end,x.date)}} સુધી, પછી ${{x.next_tithi}}. નક્ષત્ર ${{x.nak}}, ${{gTime(x.nak_end,x.date)}} સુધી. યોગ ${{x.yoga}}. ચંદ્ર ${{x.moon_rashi}} રાશિમાં.${{T?` ${{dn}}માં સૂર્યોદય સવારે ${{sr}} અને સૂર્યાસ્ત સાંજે ${{ss}}. રાહુ કાળ ${{rk}}.`:''}}`;
 $('pc').innerHTML=heroHTML(x,T,wd,nm,dn,sr,ss)+`${{(()=>{{const m=pMarks(P,x);return m.length?`<div class="mk">${{m.map(z=>`<p>${{z[0]}} ${{esc(z[2])}}</p>`).join('')}}</div>`:''}})()}}
 <button type="button" class="sbtn spk-a" id="say">${{SPK}} સાંભળો</button><a class="sbtn" style="background:#25d366;color:#08311a" href="https://wa.me/?text=${{encodeURIComponent('📅 આજનું પંચાંગ: '+x.vaar+', '+pLine(x)+' · નક્ષત્ર '+x.nak+'\\n'+location.origin+'/panchang/')}}" target="_blank" rel="noopener">{news.WA.replace(chr(34)+"22"+chr(34), chr(34)+"20"+chr(34))} WhatsApp પર મોકલો</a>`;
 $('say').onclick=e=>speak(said,e.target);
 $('tls').querySelector('.in').innerHTML=timelineHTML(x,T,wd,nm);
 const ci=$('chs').querySelector('.in');
 if(T){{const list=tab==='day'?chogs(T.sr,T.ss,T.nsr,wd).day:nightList(T,wd,nm),m2=nm;
  const cur=curChog(T,wd,nm);
  ci.innerHTML=`${{cur?`<p style="margin:0 0 10px;font-size:18px">⏱️ આજનું ચોઘડિયું હમણાં: <b class="q${{cur.q}}" style="padding:2px 10px;border-radius:8px">${{cur.n}}</b> <small>(${{mm2(cur.b)}} સુધી)</small></p>`:''}}<div class="tabs"><button type="button" data-tab="day" aria-pressed="${{tab==='day'}}">☀️ દિવસ</button><button type="button" data-tab="night" aria-pressed="${{tab==='night'}}">🌙 રાત</button></div>
  <div class="ch">${{list.map(z=>`<div class="q${{z.q}}${{m2>=z.a&&m2<z.b?' cur':''}}"><b>${{z.n}}</b>${{mm2(z.a)}} – ${{mm2(z.b)}}</div>`).join('')}}</div>
  <div class="lg"><span><i style="background:#bfe3c9"></i>સારું (અમૃત, શુભ, લાભ)</span><span><i style="background:#c9d8f3"></i>સામાન્ય (ચલ)</span><span><i style="background:#f6c9c5"></i>ટાળવું (ઉદ્વેગ, રોગ, કાળ)</span></div>
  <p class="note">${{esc(dn)}}ના સૂર્યોદય-સૂર્યાસ્ત મુજબ. પરંપરાગત માન્યતા.</p>`}}
 const rn=RAIN.includes(x.sun_nak);
 $('rain').querySelector('.in').innerHTML=`<p style="font-size:18px;margin:0 0 6px">☀️ સૂર્ય હાલ <b>${{esc(x.sun_nak)}}</b> નક્ષત્રમાં છે (${{gd(x.sun_nak_from)}} થી).</p>
 <p style="margin:0 0 6px">${{gd(x.sun_nak_next_on)}} થી સૂર્ય <b>${{esc(x.sun_nak_next)}}</b> નક્ષત્રમાં જશે.</p>
 <p style="margin:0 0 6px">${{rn?'🌧️ પરંપરામાં આ <b>વરસાદી નક્ષત્ર</b> ગણાય છે.':'વરસાદી નક્ષત્રો (રોહિણીથી સ્વાતિ) આશરે મે મહિનાના અંતથી નવેમ્બરની શરૂઆત સુધી રહે છે.'}}</p>
 <p class="note">વરસાદ પડશે કે નહીં તે માટે વૈજ્ઞાનિક આગાહી જુઓ: <a href="/${{slug}}/">${{esc(dn)}}નું 7 દિવસનું હવામાન →</a></p>`;
 const i0=P.days.indexOf(x);
 $('wk').querySelector('.in').innerHTML=`<table class="wk"><tr><th>તારીખ</th><th>તિથિ</th><th>નક્ષત્ર</th></tr>${{P.days.slice(i0,i0+7).map(y=>`<tr><td>${{gd(y.date)}}<br><small>${{esc(y.vaar)}}</small></td><td>${{esc(y.paksha+' '+y.tithi)}}${{y.special&&y.special.length?`<br><b class="fz">🎉 ${{esc(y.special.join(', '))}}</b>`:''}}</td><td>${{esc(y.nak)}}</td></tr>`).join('')}}</table>`;
 $('fest').querySelector('.in').innerHTML=festHTML(x)}}
document.addEventListener('click',ev=>{{const b=ev.target.closest('[data-tab]');if(b){{tab=b.dataset.tab;render()}}}});
$('ds').addEventListener('change',ev=>{{slug=ev.target.value;st.set('gw-d',slug);history.replaceState(null,'','/panchang/'+slug+'/');const dn=D.find(d=>d.slug===slug).gu;$('ph').textContent='📅 '+dn+': આજનું પંચાંગ અને ચોઘડિયાં';document.title=dn+'નાં આજનાં ચોઘડિયાં અને પંચાંગ | ગુજરાત હવામાન';render()}});
const J=p=>fetch(p+'?'+Math.floor(Date.now()/6e5),{{cache:'no-store'}}).then(r=>r.json());
J('/data/panchang.json').then(j=>{{P=j;render()}});J('/data/summary.json').then(j=>{{S=j;render()}}).catch(()=>{{}});
{{const h=istNow().getHours();if(h>=18||h<6)tab='night'}}
setInterval(render,60000);if('speechSynthesis' in window)speechSynthesis.getVoices();
</script>"""
    out = os.path.join(ROOT, "panchang", *([one[0]] if one else []))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(news.page(title, desc, url, head, body))
