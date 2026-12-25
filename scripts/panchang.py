"""Gujarati panchang computed from astronomy (no outside data): writes data/panchang.json.

Calendar: Gujarati amanta months (month ends on amas), Vikram Samvat starting Kartak sud 1,
udaya tithi (the tithi at sunrise). Positions from PyEphem; sidereal positions use the Lahiri
ayanamsa. Sunrise/sunset for Ahmedabad; the page shifts sunrise-based parts per district.
"""
import json
import math
import sys
import os
from datetime import date, datetime, timedelta, timezone

import ephem

ROOT = os.path.join(os.path.dirname(__file__), "..")
IST = timezone(timedelta(hours=5, minutes=30))

TITHI = ["પડવો", "બીજ", "ત્રીજ", "ચોથ", "પાંચમ", "છઠ", "સાતમ", "આઠમ", "નોમ", "દશમ", "અગિયારસ", "બારસ", "તેરસ", "ચૌદસ"]
NAK = ["અશ્વિની", "ભરણી", "કૃત્તિકા", "રોહિણી", "મૃગશીર્ષ", "આર્દ્રા", "પુનર્વસુ", "પુષ્ય", "આશ્લેષા", "મઘા",
       "પૂર્વા ફાલ્ગુની", "ઉત્તરા ફાલ્ગુની", "હસ્ત", "ચિત્રા", "સ્વાતિ", "વિશાખા", "અનુરાધા", "જ્યેષ્ઠા", "મૂળ",
       "પૂર્વાષાઢા", "ઉત્તરાષાઢા", "શ્રવણ", "ધનિષ્ઠા", "શતભિષા", "પૂર્વા ભાદ્રપદ", "ઉત્તરા ભાદ્રપદ", "રેવતી"]
YOGA = ["વિષ્કુંભ", "પ્રીતિ", "આયુષ્માન", "સૌભાગ્ય", "શોભન", "અતિગંડ", "સુકર્મા", "ધૃતિ", "શૂલ", "ગંડ", "વૃદ્ધિ",
        "ધ્રુવ", "વ્યાઘાત", "હર્ષણ", "વજ્ર", "સિદ્ધિ", "વ્યતિપાત", "વરીયાન", "પરિઘ", "શિવ", "સિદ્ધ", "સાધ્ય", "શુભ",
        "શુક્લ", "બ્રહ્મ", "ઇન્દ્ર", "વૈધૃતિ"]
RASHI = ["મેષ", "વૃષભ", "મિથુન", "કર્ક", "સિંહ", "કન્યા", "તુલા", "વૃશ્ચિક", "ધન", "મકર", "કુંભ", "મીન"]
# Month named by the sun's sidereal sign at the new moon that starts it (Mesh -> Vaishakh ...).
MONTH_BY_RASHI = ["વૈશાખ", "જેઠ", "અષાઢ", "શ્રાવણ", "ભાદરવો", "આસો", "કારતક", "માગશર", "પોષ", "મહા", "ફાગણ", "ચૈત્ર"]
KARANA = ["બવ", "બાલવ", "કૌલવ", "તૈતિલ", "ગર", "વણિજ", "વિષ્ટિ (ભદ્રા)"]
RASHI_AKSHAR = ["અ, લ, ઈ", "બ, વ, ઉ", "ક, છ, ઘ", "ડ, હ", "મ, ટ", "પ, ઠ, ણ", "ર, ત", "ન, ય", "ભ, ધ, ફ, ઢ", "ખ, જ", "ગ, શ, સ, ષ", "દ, ચ, ઝ, થ"]
RUTU = ["શિશિર", "વસંત", "ગ્રીષ્મ", "વર્ષા", "શરદ", "હેમંત"]   # by the Sun's sidereal rashi, two each from Makar
# Ekadashi names by amant (Gujarati) month and paksha
EKADASHI = {("કારતક", "સુદ"): "પ્રબોધિની (દેવઊઠી)", ("કારતક", "વદ"): "ઉત્પત્તિ", ("માગશર", "સુદ"): "મોક્ષદા", ("માગશર", "વદ"): "સફલા",
            ("પોષ", "સુદ"): "પુત્રદા", ("પોષ", "વદ"): "ષટતિલા", ("મહા", "સુદ"): "જયા", ("મહા", "વદ"): "વિજયા",
            ("ફાગણ", "સુદ"): "આમલકી", ("ફાગણ", "વદ"): "પાપમોચિની", ("ચૈત્ર", "સુદ"): "કામદા", ("ચૈત્ર", "વદ"): "વરૂથિની",
            ("વૈશાખ", "સુદ"): "મોહિની", ("વૈશાખ", "વદ"): "અપરા", ("જેઠ", "સુદ"): "નિર્જળા (ભીમ)", ("જેઠ", "વદ"): "યોગિની",
            ("અષાઢ", "સુદ"): "દેવશયની (દેવપોઢી)", ("અષાઢ", "વદ"): "કામિકા", ("શ્રાવણ", "સુદ"): "પવિત્રા", ("શ્રાવણ", "વદ"): "અજા",
            ("ભાદરવો", "સુદ"): "પરિવર્તિની", ("ભાદરવો", "વદ"): "ઇન્દિરા", ("આસો", "સુદ"): "પાશાંકુશા", ("આસો", "વદ"): "રમા"}
VAAR = ["સોમવાર", "મંગળવાર", "બુધવાર", "ગુરુવાર", "શુક્રવાર", "શનિવાર", "રવિવાર"]  # Python weekday order
SEG = 360 / 27


def ayanamsa(d):
    """Lahiri (Chitrapaksha) ayanamsa in degrees; d is an ephem.Date."""
    years = (float(d) - float(ephem.Date("2000/1/1 12:00"))) / 365.25
    return 23.85711 + (50.2788 * years + 0.000111 * years * years) / 3600


def lon(body, d):
    body.compute(d, epoch=d)
    return math.degrees(ephem.Ecliptic(body, epoch=d).lon) % 360


def pos(d):
    s, m = lon(ephem.Sun(), d), lon(ephem.Moon(), d)
    a = ayanamsa(d)
    return s, m, (s - a) % 360, (m - a) % 360


def elong(d):
    s, m, _, _ = pos(d)
    return (m - s) % 360


def crossing(f, start, step, target, span=3.0):
    """Time after start when angle f(t) (degrees, increasing) reaches target; bisection."""
    def diff(t):
        return ((f(t) - target + 540) % 360) - 180
    a = ephem.Date(start)
    b = a
    while True:
        b = ephem.Date(b + step)
        if diff(b) >= 0 or b - a > span:
            break
        a = b
    for _ in range(40):
        mid = ephem.Date((a + b) / 2)
        if diff(mid) >= 0:
            b = mid
        else:
            a = mid
    return ephem.Date(b)


def ist(d):
    return ephem.Date(d).datetime().replace(tzinfo=timezone.utc).astimezone(IST)


def sun_times(day, lat="23.0225", lng="72.5714"):
    o = ephem.Observer()
    o.lat, o.lon, o.elevation, o.pressure, o.horizon = lat, lng, 53, 0, "-0:34"
    o.date = ephem.Date(datetime(day.year, day.month, day.day, 0, 0, tzinfo=IST).astimezone(timezone.utc).replace(tzinfo=None))
    return o.next_rising(ephem.Sun()), o.next_setting(ephem.Sun())


def hm(d):
    return ist(d).strftime("%Y-%m-%dT%H:%M")


def month_of(d):
    nm = ephem.previous_new_moon(d)
    r = int(pos(nm)[2] // 30)
    nxt = ephem.next_new_moon(ephem.Date(nm + 1))
    adhik = int(pos(nxt)[2] // 30) == r  # two new moons in one sign: the first month is adhik
    return MONTH_BY_RASHI[r], adhik


def day_info(day):
    sr, ss = sun_times(day)
    s, m, ss_sid, ms_sid = pos(sr)
    e = (m - s) % 360
    t = int(e // 12)  # 0..29
    t_end = crossing(elong, sr, 0.05, (t + 1) * 12 % 360)
    paksha = "સુદ" if t < 15 else "વદ"
    k = t % 15
    tname = "પૂનમ" if t == 14 else "અમાસ" if t == 29 else TITHI[k]
    nk = int(ms_sid // SEG)
    moon_sid = lambda d: pos(d)[3]
    nk_end = crossing(moon_sid, sr, 0.05, (nk + 1) * SEG % 360)
    yg_f = lambda d: (pos(d)[2] + pos(d)[3]) % 360
    yg = int(yg_f(sr) // SEG)
    yg_end = crossing(yg_f, sr, 0.05, (yg + 1) * SEG % 360)
    month, adhik = month_of(sr)
    # Vikram Samvat (Gujarati): new year on Kartak sud 1.
    gy = day.year
    vs = gy + 57 if (day.month >= 10 and month in ("કારતક", "માગશર", "પોષ")) else gy + 56
    sun_f = lambda d: pos(d)[2]
    snk = int(ss_sid // SEG)
    snk_next = crossing(sun_f, sr, 1.0, (snk + 1) * SEG % 360, span=20)
    snk_from = crossing(sun_f, ephem.Date(sr - 16), 1.0, snk * SEG, span=20)
    nt = (t + 1) % 30
    nsr, _ = sun_times(day + timedelta(days=1))
    # karanas between this sunrise and the next (half-tithis); Bhadra = vishti
    kar, tt = [], ephem.Date(sr)
    while tt < nsr and len(kar) < 6:
        kn = int(elong(tt) // 6)
        ke = crossing(elong, tt, 0.02, (kn + 1) * 6 % 360)
        nm = "કિંસ્તુઘ્ન" if kn == 0 else "શકુનિ" if kn == 57 else "ચતુષ્પાદ" if kn == 58 else "નાગ" if kn == 59 else KARANA[(kn - 1) % 7]
        kar.append([nm, hm(tt), hm(ke)])
        tt = ephem.Date(ke + 1e-4)
    # Moon's rashi and when it changes before the next sunrise
    mr = int(ms_sid // 30)
    mr_end = crossing(moon_sid, sr, 0.05, (mr + 1) * 30 % 360)
    # tithi kind: vriddhi (touches two sunrises) or a kshaya tithi skipped between this sunrise and the next
    t_next = int(elong(nsr) // 12)
    t_prev = int(elong(sun_times(day - timedelta(days=1))[0]) // 12)
    kshaya = (t_next - t) % 30 == 2
    tname_of = lambda i: "પૂનમ" if i == 14 else "અમાસ" if i == 29 else TITHI[i % 15]
    shak = vs - 135 if month in ("કારતક", "માગશર", "પોષ", "મહા", "ફાગણ") else vs - 134
    return {
        "karana": kar, "moon_rashi_end": hm(mr_end) if mr_end < nsr else None, "next_moon_rashi": RASHI[(mr + 1) % 12],
        "akshar": RASHI_AKSHAR[mr], "next_akshar": RASHI_AKSHAR[(mr + 1) % 12],
        "vriddhi": t in (t_prev, t_next), "kshaya": tname_of((t + 1) % 30) if kshaya else None,
        "shak": shak, "rutu": RUTU[int(((ss_sid - 270) % 360) // 60)], "ayana": "ઉત્તરાયણ" if (ss_sid - 270) % 360 < 180 else "દક્ષિણાયન",
        "date": day.isoformat(), "vaar": VAAR[day.weekday()], "samvat": vs, "month": month, "adhik": adhik,
        "paksha": paksha, "tithi": tname, "tithi_no": k + 1, "tithi_end": hm(t_end),
        "next_tithi": ("પૂનમ" if nt == 14 else "અમાસ" if nt == 29 else TITHI[nt % 15]),
        "nak": NAK[nk], "nak_end": hm(nk_end), "next_nak": NAK[(nk + 1) % 27],
        "yoga": YOGA[yg], "yoga_end": hm(yg_end),
        "moon_rashi": RASHI[int(ms_sid // 30)], "sun_rashi": RASHI[int(ss_sid // 30)],
        "sun_nak": NAK[snk], "sun_nak_from": ist(snk_from).date().isoformat(),
        "sun_nak_next": NAK[(snk + 1) % 27], "sun_nak_next_on": ist(snk_next).date().isoformat(),
        "sunrise": hm(sr), "sunset": hm(ss),
    }


# ---- Big tithis, festivals, Panchak, Kamurta (kharmas) and Holashtak --------------------------------
# Tithi index t: 0..14 = sud 1..15 (14 = પૂનમ), 15..29 = vad 1..15 (29 = અમાસ). Months are amant (Gujarati).
# "at": the moment whose tithi decides the day: sunrise for most, sunset (pradosh) for Holi and Diwali,
# midnight (nishita) for Mahashivratri and Janmashtami. Not observed in an adhik month.
FESTIVALS = [
    ("કારતક", 0, "sr", "બેસતું વર્ષ (નૂતન વર્ષ)"), ("કારતક", 1, "sr", "ભાઈબીજ"), ("કારતક", 4, "sr", "લાભ પાંચમ"),
    ("કારતક", 14, "sr", "દેવ દિવાળી"),
    ("માગશર", 10, "sr", "ગીતા જયંતી"), ("માગશર", 14, "sr", "દત્ત જયંતી"),
    ("મહા", 4, "sr", "વસંત પંચમી"), ("મહા", 28, "mid", "મહાશિવરાત્રિ"),
    ("ફાગણ", 14, "ss", "હોળી (હોલિકા દહન)"),   # ધુળેટી: the day after Holi (added below)
    ("ચૈત્ર", 0, "sr", "ચૈત્રી નવરાત્રિ શરૂ"), ("ચૈત્ર", 8, "sr", "રામ નવમી"), ("ચૈત્ર", 14, "sr", "હનુમાન જયંતી"),
    ("વૈશાખ", 2, "sr", "અખાત્રીજ"),
    ("જેઠ", 14, "sr", "વટ સાવિત્રી પૂનમ"),
    ("અષાઢ", 1, "sr", "અષાઢી બીજ (રથયાત્રા)"), ("અષાઢ", 14, "sr", "ગુરુ પૂર્ણિમા"),
    ("શ્રાવણ", 14, "sr", "રક્ષાબંધન"), ("શ્રાવણ", 20, "sr", "રાંધણ છઠ"), ("શ્રાવણ", 21, "sr", "શીતળા સાતમ"),
    ("શ્રાવણ", 22, "mid", "જન્માષ્ટમી"),
    ("ભાદરવો", 3, "sr", "ગણેશ ચતુર્થી"), ("ભાદરવો", 13, "sr", "અનંત ચૌદસ"), ("ભાદરવો", 29, "sr", "સર્વપિતૃ અમાસ"),
    ("આસો", 0, "sr", "નવરાત્રિ શરૂ"), ("આસો", 9, "sr", "દશેરા"), ("આસો", 14, "sr", "શરદ પૂનમ"),
    ("આસો", 27, "ss", "ધનતેરસ"), ("આસો", 28, "sr", "કાળી ચૌદસ"), ("આસો", 29, "ss", "દિવાળી"),
]


def gtime(d):
    x = ist(d)
    h = x.hour
    part = "પરોઢે" if h < 6 else "સવારે" if h < 12 else "બપોરે" if h < 16 else "સાંજે" if h < 20 else "રાત્રે"
    return f"{part} {h % 12 or 12}:{x.minute:02d}"


def moon_rise(day, lat="23.0225", lng="72.5714", after_h=0):
    o = ephem.Observer()
    o.lat, o.lon, o.pressure = lat, lng, 0
    o.date = _d(day, after_h)
    try:
        r = o.next_rising(ephem.Moon())
    except Exception:
        return None
    return r if ist(r).date() == day else None


def tithi_at(d):
    return int(elong(d) // 12)


def _d(day, h=0, m=0):
    return ephem.Date(datetime(day.year, day.month, day.day, h, m, tzinfo=IST).astimezone(timezone.utc).replace(tzinfo=None))


def calendar_marks(start, n):
    """Per date: tithi at sunrise / sunset / midnight / noon / moonrise and the month; then festivals, named Ekadashis,
    Purnima, Amas and the monthly vrats (Pradosh, Sankashti and Vinayak Chaturthi, Masik Shivratri, Durgashtami),
    Guru- and Ravi-Pushya, and the 12 sankrantis."""
    rows = []
    for i in range(n + 1):
        day = start + timedelta(days=i)
        sr, ss = sun_times(day)
        nsr, _ = sun_times(day + timedelta(days=1))
        month, adhik = month_of(sr)
        mrise = moon_rise(day, after_h=12)
        nk_sr = int(pos(sr)[3] // SEG)
        nk_ss = int(pos(ss)[3] // SEG)
        rows.append({"date": day, "month": month, "adhik": adhik, "wd": day.weekday(), "sr": tithi_at(sr), "ss": tithi_at(ss),
                     "mid": tithi_at(_d(day + timedelta(days=1))), "noon": tithi_at(_d(day, 13)),
                     "mr": tithi_at(mrise) if mrise else None, "mrise": mrise, "pushya": 7 in (nk_sr, nk_ss)})
    marks = {}
    add = lambda k, v: marks.setdefault(k, []).append(v)
    for mo, t, at, name in FESTIVALS:
        hit = [r for r in rows[:-1] if r["month"] == mo and not r["adhik"] and r[at] == t]
        if not hit and at == "sr":   # a tithi that never touches a sunrise (kshaya): the day it falls in
            hit = [r for r, nx in zip(rows, rows[1:]) if r["month"] == mo and not r["adhik"] and r["sr"] == (t - 1) % 30 and nx["sr"] == (t + 1) % 30]
        if hit:
            add(hit[0]["date"].isoformat(), name)
    for k in [k for k, v in marks.items() if "હોળી (હોલિકા દહન)" in v]:
        marks.setdefault((date.fromisoformat(k) + timedelta(days=1)).isoformat(), []).insert(0, "ધુળેટી")
    seen = set()
    for r, prev in zip(rows[:-1], [None] + rows[:-2]):
        k, t, mo = r["date"].isoformat(), r["sr"], r["month"]
        pk = "સુદ" if t < 15 else "વદ"
        once = lambda tag: (tag, mo, pk) not in seen and not seen.add((tag, mo, pk))   # one mark per month and paksha
        names = marks.get(k, [])
        if t in (10, 25) and once("ek"):
            nm = ("પદ્મિની" if pk == "સુદ" else "પરમા") if r["adhik"] else EKADASHI.get((mo, pk), "")
            add(k, f"{nm} એકાદશી".strip())
        elif t == 14 and once("pu") and not any(w in x for x in names for w in ("પૂન", "પૂર્ણિમા", "રક્ષા", "હોળી", "ધુળેટી", "જયંતી", "દિવાળી")):
            add(k, "પૂનમ")
        elif t == 29 and once("am") and not any("અમાસ" in x or "દિવાળી" in x for x in names):
            add(k, "અમાસ")
        if r["ss"] in (12, 27) and once("pr"):
            add(k, {0: "સોમ પ્રદોષ", 1: "ભૌમ પ્રદોષ", 5: "શનિ પ્રદોષ"}.get(r["wd"], "પ્રદોષ"))
        if r["mr"] == 18 and once("sk"):
            add(k, f"{'અંગારકી ' if r['wd'] == 1 else ''}સંકષ્ટ ચતુર્થી (ચંદ્રોદય {gtime(r['mrise'])})")
        if r["noon"] == 3 and mo != "ભાદરવો" and once("vi"):
            add(k, "વિનાયક ચતુર્થી")
        if r["mid"] == 28 and mo != "મહા" and once("sh"):
            add(k, "માસિક શિવરાત્રિ")
        if t == 7 and once("du"):
            add(k, "દુર્ગાષ્ટમી")
        if r["pushya"] and r["wd"] in (3, 6):
            add(k, "ગુરુપુષ્યામૃત યોગ" if r["wd"] == 3 else "રવિપુષ્યામૃત યોગ")
    # the 12 sankrantis (the Sun entering each sidereal rashi)
    sun_sid = lambda d: pos(d)[2]
    tt, end = _d(start), _d(start + timedelta(days=n))
    while tt < end:
        k = int(sun_sid(tt) // 30)
        c = crossing(sun_sid, tt, 1.0, (k + 1) * 30 % 360, span=40)
        if c >= end:
            break
        r2 = (k + 1) % 12
        nm = "ઉત્તરાયણ - મકરસંક્રાંતિ" if r2 == 9 else f"{RASHI[r2]} સંક્રાંતિ"
        marks.setdefault(ist(c).date().isoformat(), []).insert(0, f"{nm} ({gtime(c)})")
        tt = ephem.Date(c + 1)
    return marks


def periods(f, enter, leave, start, end, step, span=None):
    """Spans when angle f (degrees) is inside [enter, leave) (wrapping past 360), overlapping [start, end].
    Scans forward in steps and bisects each entry and exit; a span already running at start is dropped
    unless its start was seen (start should be far enough back)."""
    width = (leave - enter) % 360 or 360
    inside = lambda t: (f(t) - enter) % 360 < width

    def edge(a, b, want):   # first moment in (a, b] where inside() == want
        for _ in range(40):
            m = ephem.Date((a + b) / 2)
            if inside(m) == want:
                b = m
            else:
                a = m
        return ephem.Date(b)
    out, t, was, opened = [], ephem.Date(start), inside(ephem.Date(start)), None
    while t < end:
        n = ephem.Date(t + step)
        now = inside(n)
        if now and not was:
            opened = edge(t, n, True)
        elif was and not now and opened is not None:
            out.append((opened, edge(t, n, False)))
            opened = None
        was, t = now, n
    if opened is not None:
        out.append((opened, None))
    return out


def build(days=40, ahead=400):
    today = datetime.now(IST).date()
    out = [day_info(today + timedelta(days=i)) for i in range(-1, days)]
    marks = calendar_marks(today - timedelta(days=1), ahead)
    for x in out:
        x["special"] = marks.get(x["date"], [])
    t0, t1 = _d(today - timedelta(days=1)), _d(today + timedelta(days=ahead))
    moon_sid, sun_sid = (lambda d: pos(d)[3]), (lambda d: pos(d)[2])
    # Panchak: the Moon from the second half of Dhanishtha to the end of Revati (Kumbh and Meen, 300°-360°)
    panchak = [[hm(a), hm(b) if b else None] for a, b in periods(moon_sid, 300, 0, ephem.Date(t0 - 8), t1, 0.1) if b is None or b > t0]
    # Kamurta (kharmas): the Sun in Dhanu (240°-270°) or Meen (330°-360°)
    kam = sorted([[ist(a).date().isoformat(), ist(b).date().isoformat() if b else None, r] for e, l, r in ((240, 270, "ધન"), (330, 0, "મીન"))
                  for a, b in periods(sun_sid, e, l, ephem.Date(t0 - 35), t1, 1.0) if b is None or b > t0])
    # Vinchhudo: the Moon in Vrishchik (210°-240°)
    vinchhudo = [[hm(a), hm(b) if b else None] for a, b in periods(moon_sid, 210, 240, ephem.Date(t0 - 4), t1, 0.1) if b is None or b > t0]
    # Guru and Shukra ast: within 11° (Jupiter) or 10° (Venus) of the Sun, by day
    ast = []
    for name, body, lim in (("ગુરુ", ephem.Jupiter(), 11), ("શુક્ર", ephem.Venus(), 10)):
        cur = None
        for i in range(ahead):
            day = today - timedelta(days=1) + timedelta(days=i)
            dd = _d(day, 6)
            body.compute(dd)
            sun = ephem.Sun(dd)
            close = math.degrees(ephem.separation(body, sun)) < lim
            if close and not cur:
                cur = [name, day.isoformat(), day.isoformat()]
            elif close:
                cur[2] = day.isoformat()
            elif cur:
                ast.append(cur)
                cur = None
        if cur:
            ast.append(cur)
    # Holashtak: Phagan sud 8 to Phagan Purnima (Holi)
    hol, cur = [], None
    for i in range(ahead):
        day = today - timedelta(days=1) + timedelta(days=i)
        sr, _ = sun_times(day)
        mo, ad = month_of(sr)
        holi = next((k for k, v in marks.items() if "હોળી (હોલિકા દહન)" in v), None)
        on = mo == "ફાગણ" and not ad and 7 <= tithi_at(sr) <= 14 and (holi is None or day.isoformat() <= holi)
        if on and not cur:
            cur = [day.isoformat(), day.isoformat()]
        elif on:
            cur[1] = day.isoformat()
        elif cur:
            hol.append(cur)
            cur = None
    if cur:
        hol.append(cur)
    for x in out:
        x["special"] = marks.get(x["date"], [])
    # Chaturmas (Devshayani to Prabodhini Ekadashi) and Shraddh paksha (Bhadarvo Purnima to Amas), when in range
    find = lambda w: sorted(k for k, v in marks.items() if any(w in z for z in v))
    spans = []
    ds, pb = find("દેવશયની"), find("પ્રબોધિની")
    for a in ds:
        b = next((x for x in pb if x > a), None)
        spans.append(["ચાતુર્માસ", a, b])
    for x in out[:1]:
        pass
    sh = [k for k in sorted(marks) if "સર્વપિતૃ અમાસ" in marks[k]]
    for b in sh:
        a = (date.fromisoformat(b) - timedelta(days=15)).isoformat()
        spans.append(["શ્રાદ્ધ પક્ષ", a, b])
    # moonrise and moonset for each district, today and the next 7 days
    sys.path.insert(0, os.path.dirname(__file__))
    from common import DISTRICTS
    moon = {}
    for slug, _en, la, lo, *_ in DISTRICTS:
        rows = []
        for i in range(8):
            day = today + timedelta(days=i)
            o = ephem.Observer()
            o.lat, o.lon, o.pressure, o.date = str(la), str(lo), 0, _d(day)
            try:
                rr = o.next_rising(ephem.Moon())
                st = o.next_setting(ephem.Moon())
            except Exception:
                rr = st = None
            rows.append([day.isoformat(), hm(rr) if rr and ist(rr).date() == day else None, hm(st) if st and ist(st).date() == day else None])
        moon[slug] = rows
    events = [{"date": k, "names": v} for k, v in sorted(marks.items()) if k >= today.isoformat()]
    path = os.path.join(ROOT, "data", "panchang.json")
    json.dump({"updated": datetime.now(IST).isoformat(timespec="minutes"), "place": "અમદાવાદ", "days": out,
               "events": events, "panchak": panchak, "kamurta": kam, "holashtak": hol, "vinchhudo": vinchhudo,
               "ast": ast, "spans": spans, "moon": moon},
              open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    return out


if __name__ == "__main__":
    for x in build()[:4]:
        print(x)
