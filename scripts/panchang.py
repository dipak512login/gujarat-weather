"""Gujarati panchang computed from astronomy (no outside data): writes data/panchang.json.

Calendar: Gujarati amanta months (month ends on amas), Vikram Samvat starting Kartak sud 1,
udaya tithi (the tithi at sunrise). Positions from PyEphem; sidereal positions use the Lahiri
ayanamsa. Sunrise/sunset for Ahmedabad; the page shifts sunrise-based parts per district.
"""
import json
import math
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
    return {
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
    ("કારતક", 10, "sr", "દેવઊઠી અગિયારસ"), ("કારતક", 14, "sr", "દેવ દિવાળી"),
    ("માગશર", 10, "sr", "ગીતા જયંતી"), ("માગશર", 14, "sr", "દત્ત જયંતી"),
    ("મહા", 4, "sr", "વસંત પંચમી"), ("મહા", 28, "mid", "મહાશિવરાત્રિ"),
    ("ફાગણ", 14, "ss", "હોળી (હોલિકા દહન)"),   # ધુળેટી: the day after Holi (added below)
    ("ચૈત્ર", 0, "sr", "ચૈત્રી નવરાત્રિ શરૂ"), ("ચૈત્ર", 8, "sr", "રામ નવમી"), ("ચૈત્ર", 14, "sr", "હનુમાન જયંતી"),
    ("વૈશાખ", 2, "sr", "અખાત્રીજ"),
    ("જેઠ", 10, "sr", "ભીમ અગિયારસ"), ("જેઠ", 14, "sr", "વટ સાવિત્રી પૂનમ"),
    ("અષાઢ", 1, "sr", "અષાઢી બીજ (રથયાત્રા)"), ("અષાઢ", 10, "sr", "દેવપોઢી અગિયારસ"), ("અષાઢ", 14, "sr", "ગુરુ પૂર્ણિમા"),
    ("શ્રાવણ", 14, "sr", "રક્ષાબંધન"), ("શ્રાવણ", 20, "sr", "રાંધણ છઠ"), ("શ્રાવણ", 21, "sr", "શીતળા સાતમ"),
    ("શ્રાવણ", 22, "mid", "જન્માષ્ટમી"),
    ("ભાદરવો", 3, "sr", "ગણેશ ચતુર્થી"), ("ભાદરવો", 13, "sr", "અનંત ચૌદસ"), ("ભાદરવો", 29, "sr", "સર્વપિતૃ અમાસ"),
    ("આસો", 0, "sr", "નવરાત્રિ શરૂ"), ("આસો", 9, "sr", "દશેરા"), ("આસો", 14, "sr", "શરદ પૂનમ"),
    ("આસો", 27, "ss", "ધનતેરસ"), ("આસો", 28, "sr", "કાળી ચૌદસ"), ("આસો", 29, "ss", "દિવાળી"),
]


def tithi_at(d):
    return int(elong(d) // 12)


def _d(day, h=0, m=0):
    return ephem.Date(datetime(day.year, day.month, day.day, h, m, tzinfo=IST).astimezone(timezone.utc).replace(tzinfo=None))


def calendar_marks(start, n):
    """Per date: tithi at sunrise/sunset/midnight and the month; then festivals, Ekadashi, Purnima, Amas."""
    rows = []
    for i in range(n + 1):
        day = start + timedelta(days=i)
        sr, ss = sun_times(day)
        month, adhik = month_of(sr)
        rows.append({"date": day, "month": month, "adhik": adhik, "sr": tithi_at(sr), "ss": tithi_at(ss),
                     "mid": tithi_at(_d(day + timedelta(days=1)))})
    marks = {}
    for mo, t, at, name in FESTIVALS:
        hit = [r for r in rows[:-1] if r["month"] == mo and not r["adhik"] and r[at] == t]
        if not hit and at == "sr":   # a tithi that never touches a sunrise (kshaya): the day it falls in
            hit = [r for r, nx in zip(rows, rows[1:]) if r["month"] == mo and not r["adhik"] and r["sr"] == (t - 1) % 30 and nx["sr"] == (t + 1) % 30]
        for r in hit[:1]:
            marks.setdefault(r["date"].isoformat(), []).append(name)
    for k in [k for k, v in marks.items() if "હોળી (હોલિકા દહન)" in v]:
        marks.setdefault((date.fromisoformat(k) + timedelta(days=1)).isoformat(), []).insert(0, "ધુળેટી")
    prev = None
    for r in rows[:-1]:
        k = r["date"].isoformat()
        same = prev is not None and prev == r["sr"]   # a tithi over two sunrises: mark only the first day
        prev = r["sr"]
        if same:
            continue
        if r["sr"] in (10, 25):
            marks.setdefault(k, []).append("અગિયારસ (એકાદશી)") if not any("અગિયારસ" in x for x in marks.get(k, [])) else None
        elif r["sr"] == 14 and not any("પૂન" in x or "પૂર્ણિમા" in x or "દિવાળી" in x or "રક્ષા" in x or "હોળી" in x or "ધુળેટી" in x or "જયંતી" in x for x in marks.get(k, [])):
            marks.setdefault(k, []).append("પૂનમ")
        elif r["sr"] == 29 and not any("અમાસ" in x or "દિવાળી" in x for x in marks.get(k, [])):
            marks.setdefault(k, []).append("અમાસ")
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


def build(days=40, ahead=150):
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
    # Uttarayan / Makar Sankranti: the Sun enters Makar (270°)
    for a, b, r in kam:
        if r == "ધન" and b:
            marks.setdefault(b, []).insert(0, "ઉત્તરાયણ (મકરસંક્રાંતિ)")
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
    events = [{"date": k, "names": v} for k, v in sorted(marks.items()) if k >= today.isoformat()]
    path = os.path.join(ROOT, "data", "panchang.json")
    json.dump({"updated": datetime.now(IST).isoformat(timespec="minutes"), "place": "અમદાવાદ", "days": out,
               "events": events, "panchak": panchak, "kamurta": kam, "holashtak": hol},
              open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    return out


if __name__ == "__main__":
    for x in build()[:4]:
        print(x)
