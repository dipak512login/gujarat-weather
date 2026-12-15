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


def build(days=40):
    today = datetime.now(IST).date()
    out = [day_info(today + timedelta(days=i)) for i in range(-1, days)]
    path = os.path.join(ROOT, "data", "panchang.json")
    json.dump({"updated": datetime.now(IST).isoformat(timespec="minutes"), "place": "અમદાવાદ", "days": out},
              open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    return out


if __name__ == "__main__":
    for x in build()[:4]:
        print(x)
