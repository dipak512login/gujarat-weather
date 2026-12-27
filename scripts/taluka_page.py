"""Taluka pages: /<district>/<taluka>/ for every taluka except the district headquarters taluka
(the district page covers that one). Light pages (about 30-40 KB): now, this week's weather
(rain, wind, dew and fog), a plain weekly bulletin with audio and WhatsApp, buttons to the
district's crop, livestock and panchang pages, a small district map and the nearest talukas.

Data: data/talukas.json (scripts/fetch_talukas.py), data/talukas_geo.json (locations),
geo/gujarat-districts.json (district outline for the map).
"""
import functools
import html
import json
import math
import os
from datetime import datetime, timedelta, timezone

import news
import groundwater
from talukas_list import TALUKAS, all_rows, key as key_of

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
IST = timezone(timedelta(hours=5, minutes=30))
E = html.escape
GMON = ["જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટેમ્બર", "ઑક્ટોબર", "નવેમ્બર", "ડિસેમ્બર"]
WDAY = ["સોમવાર", "મંગળવાર", "બુધવાર", "ગુરુવાર", "શુક્રવાર", "શનિવાર", "રવિવાર"]   # Python weekday order
WSHORT = ["સોમ", "મંગળ", "બુધ", "ગુરુ", "શુક્ર", "શનિ", "રવિ"]
DIR8 = ["ઉત્તર", "ઈશાન", "પૂર્વ", "અગ્નિ", "દક્ષિણ", "નૈઋત્ય", "પશ્ચિમ", "વાયવ્ય"]


def sky(c):
    c = c or 0
    if c <= 1:
        return "સાફ", "sun"
    if c == 2:
        return "થોડાં વાદળ", "part"
    if c == 3:
        return "વાદળછાયું", "cloud"
    if c in (45, 48):
        return "ધુમ્મસ", "fog"
    if c >= 95:
        return "વાવાઝોડું", "storm"
    return "વરસાદ", "rain"


ICON = {  # 24x24, stroke icons
    "sun": '<circle cx="12" cy="12" r="4.5" fill="#f2c230" stroke="none"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8" stroke="#e0a800"/>',
    "part": '<circle cx="8.5" cy="8.5" r="3.5" fill="#f2c230" stroke="none"/><path d="M7 19h10a4 4 0 0 0 .4-8A5.5 5.5 0 0 0 7 12.6 3.2 3.2 0 0 0 7 19z" fill="#fff" stroke="#7d8b84"/>',
    "cloud": '<path d="M6.5 19h11a4.5 4.5 0 0 0 .4-9A6 6 0 0 0 6.6 11 4 4 0 0 0 6.5 19z" fill="#dfe5e1" stroke="#7d8b84"/>',
    "rain": '<path d="M6.5 15h11a4 4 0 0 0 .4-8A5.5 5.5 0 0 0 6.6 8 3.6 3.6 0 0 0 6.5 15z" fill="#dfe5e1" stroke="#7d8b84"/><path d="M8 18l-1 3M12 18l-1 3M16 18l-1 3" stroke="#2f6fd0"/>',
    "storm": '<path d="M6.5 14h11a4 4 0 0 0 .4-8A5.5 5.5 0 0 0 6.6 7 3.6 3.6 0 0 0 6.5 14z" fill="#c9d0cc" stroke="#5d6a63"/><path d="M12.5 14l-2.5 4h3l-2 4" stroke="#e09a00"/>',
    "fog": '<path d="M4 9h16M3 13h18M5 17h14" stroke="#8b9690"/>',
}


def sky_say(c):
    """Sky in a sentence: આકાશ સાફ / થોડાં વાદળ / વાદળછાયું / ધુમ્મસ / વરસાદ."""
    t = sky(c)[0]
    return "આકાશ સાફ" if t == "સાફ" else t


def icon(kind, size=22, label=""):
    a = f'role="img" aria-label="{E(label)}"' if label else 'aria-hidden="true"'
    return (f'<svg {a} width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICON[kind]}</svg>')


def wind_level(w):
    w = w or 0
    return ("હળવો", "wl") if w <= 12 else ("મધ્યમ", "wm") if w <= 24 else ("તેજ", "ws")


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def gdate(iso):
    y, m, d = map(int, iso.split("-"))
    return f"{d} {GMON[m - 1]}"


class Day:
    """Gujarati ways to name day i of the week (0 = today)."""

    def __init__(self, days):
        self.days = days

    def wd(self, i):
        return datetime.fromisoformat(self.days[i]).weekday()

    def at(self, i):      # on that day
        return "આજે" if i == 0 else "કાલે" if i == 1 else WDAY[self.wd(i)] + "ે"

    def frm(self, i):     # from that day
        return "આજથી" if i == 0 else "કાલથી" if i == 1 else WDAY[self.wd(i)] + "થી"

    def of(self, i):      # that day's
        return "આજની" if i == 0 else "કાલની" if i == 1 else WDAY[self.wd(i)] + "ની"

    def name(self, i):
        return "આજ" if i == 0 else "કાલ" if i == 1 else WDAY[self.wd(i)]

    def many(self, idx):
        """આજે / મંગળ અને બુધવારે / મંગળ, બુધ અને શુક્રવારે (consecutive days as a range)."""
        idx = sorted(idx)
        if len(idx) == 1:
            return self.at(idx[0])
        if len(idx) >= 3 and idx[-1] - idx[0] == len(idx) - 1:
            return f"{self.name(idx[0])}થી {self.name(idx[-1])} સુધી"
        names = [WSHORT[self.wd(i)] if i > 1 else self.at(i) for i in idx[:-1]]
        return ", ".join(names) + " અને " + self.at(idx[-1])


def bulletin(x, gu, days, month):
    """The week's weather in plain Gujarati, as a list of paragraphs."""
    D = Day(days)
    n = len(days)
    mx, mn, pp, ps, w, c, fd = (x[k][:n] for k in ("mx", "mn", "pp", "ps", "w", "c", "fd"))
    out = []
    # rain
    wet = [i for i in range(n) if (pp[i] or 0) >= 50 or (ps[i] or 0) >= 2.5]
    maybe = [i for i in range(n) if i not in wet and (pp[i] or 0) >= 25 and (ps[i] or 0) >= 0.3]
    heavy = [i for i in wet if (ps[i] or 0) >= 20]
    if heavy:
        out.append(f"{D.many(heavy)} <b>ભારે વરસાદની શક્યતા</b> છે." + (f" {D.many([i for i in wet if i not in heavy])} પણ વરસાદ પડી શકે." if len(wet) > len(heavy) else ""))
    elif wet:
        out.append(f"{D.many(wet)} {gu}માં <b>વરસાદની શક્યતા</b> છે.")
    elif maybe:
        out.append(f"આ અઠવાડિયે મોટો વરસાદ નથી. {D.many(maybe)} હળવાં ઝાપટાંની થોડી શક્યતા છે.")
    else:
        cl = [i for i in range(n) if (c[i] or 0) == 3]
        out.append(f"આ અઠવાડિયે {gu}માં <b>વરસાદની કોઈ શક્યતા નથી</b>." + (f" {D.many(cl)} વાદળછાયું રહેશે, પણ વરસાદ નહીં પડે." if cl else ""))
    # season and temperature
    season = ("હાલ શિયાળો છે. " if month in (12, 1, 2) else "હાલ ઉનાળો છે. " if month in (3, 4, 5)
              else "હાલ ચોમાસું છે. " if month in (6, 7, 8, 9) else "")
    hi_lo, hi_hi, lo_lo, lo_hi = min(mx), max(mx), min(mn), max(mn)
    t = f"{season}દિવસે {hi_lo}°–{hi_hi}° અને રાત્રે {lo_lo}°–{lo_hi}° તાપમાન રહેશે."
    cold = next((i for i in range(1, n) if mn[i] <= mn[0] - 2), None)
    warm = next((i for i in range(1, n) if mn[i] >= mn[0] + 2), None)
    coldest = mn.index(lo_lo)
    tail = f" ({lo_lo}°)" if lo_lo <= 14 and cold is not None else ""
    if cold is not None and warm is not None:
        if warm < cold:
            t += f" {D.frm(warm)} રાતની ઠંડી થોડી ઘટશે, પણ <b>{D.frm(cold)} ફરી વધશે</b>{tail}."
        else:
            t += f" <b>{D.frm(cold)} રાતની ઠંડી વધશે</b>{tail}, {D.frm(warm)} ફરી થોડી ઘટશે."
    elif cold is not None:
        t += f" <b>{D.frm(cold)} રાતની ઠંડી વધશે</b>" + (f", {D.of(coldest)} રાત સૌથી ઠંડી ({lo_lo}°)." if lo_lo <= 14 else ".")
    elif warm is not None:
        t += f" {D.frm(warm)} રાતની ઠંડી થોડી ઘટશે."
    elif lo_lo <= 12:
        t += f" {D.of(coldest)} રાત સૌથી ઠંડી, {lo_lo}° આસપાસ."
    hot = next((i for i in range(1, n) if mx[i] >= mx[0] + 2), None)
    cool = next((i for i in range(1, n) if mx[i] <= mx[0] - 2), None)
    if hot is not None and cool is not None:
        t += (f" {D.frm(hot)} દિવસની ગરમી વધશે, {D.frm(cool)} ફરી ઘટશે." if hot < cool
              else f" {D.frm(cool)} દિવસની ગરમી થોડી ઘટશે, {D.frm(hot)} ફરી વધશે.")
    elif hot is not None:
        t += f" {D.frm(hot)} દિવસની ગરમી વધશે."
    elif cool is not None:
        t += f" {D.frm(cool)} દિવસની ગરમી થોડી ઘટશે."
    if hi_hi >= 40:
        k = mx.index(hi_hi)
        t += f" {D.at(k)} સૌથી વધુ {hi_hi}° ગરમી, બપોરે તડકાથી બચો."
    out.append(t)
    # dew and fog
    fog = [i for i in range(n) if fd[i] == 2]
    dew = [i for i in range(n) if fd[i] == 1]
    s = []
    if dew:
        s.append(f"{D.many(dew)} વહેલી સવારે ઝાકળ પડી શકે.")
    if fog:
        s.append(f"<b>{D.many(fog)} સવારે ધુમ્મસ</b> રહી શકે, રસ્તા પર વાહન ધીમે ચલાવો.")
    if s:
        out.append(" ".join(s))
    # wind
    strong = [i for i in range(n) if (w[i] or 0) >= 25]
    top = max(w)
    if strong:
        out.append(f"<b>{D.many(strong)} તેજ પવન</b> રહેશે, {top} કિમી/કલાક સુધી.")
    elif top >= 13:
        k = w.index(top)
        out.append(f"પવન હળવોથી મધ્યમ રહેશે. {D.at(k)} {top} કિમી/કલાક સુધી પવન રહેશે.")
    else:
        out.append("આખું અઠવાડિયું પવન હળવો રહેશે.")
    return out


def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


CSS = """
.locb[hidden]{display:none}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}.vsel{display:block;margin:8px 0 0}.vsel select{width:100%;min-height:46px;border:0;border-radius:12px;background:#fff;color:#14201a;font:inherit;font-size:16px;font-weight:600;padding:0 12px}
.bc{font-size:14px;color:#53635a;margin:0}.bc a{color:#1e5d8f}
h1.th{margin:2px 0 0;font-size:30px;line-height:1.25}.tsub{margin:0 0 10px;color:#53635a;font-size:15px}
.now{background:linear-gradient(160deg,#2b74ad,#1b4f7c);color:#fff;border-radius:20px;padding:16px 18px;margin:8px 0 0}
.now .row{display:flex;justify-content:space-between;align-items:center;gap:10px}
.now .lbl{font-size:14px;color:#d6e9fb}.now .tt{font-size:56px;font-weight:700;line-height:1}
.now p{margin:8px 0 12px;font-size:17px;line-height:1.5}
.locb{width:100%;min-height:46px;border:0;border-radius:12px;background:#e9b61b;color:#14201a;font:inherit;font-size:16px;font-weight:700;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:6px}
.locn{font-size:14px;color:#d6e9fb;margin:8px 0 0}.locn a{color:#fff}
h2.s{font-size:21px;margin:26px 0 2px}.leg{font-size:14px;color:#53635a;margin:0 0 8px;line-height:1.45}
.wkb{background:#fff;border-radius:16px;padding:4px;border:1px solid var(--line);overflow-x:auto}@media(max-width:430px){.wkb{margin:0 -12px}}
table.wkt{width:100%;border-collapse:collapse;table-layout:fixed;font-size:14.5px;min-width:318px}
table.wkt th,table.wkt td{text-align:center;padding:6px 1px;border-bottom:1px solid #eef2ef;position:static;background:none;vertical-align:middle}
table.wkt tr:last-child th,table.wkt tr:last-child td{border-bottom:0}
table.wkt th[scope=row]{text-align:left;font-size:12.5px;color:#36463c;line-height:1.2;padding-left:4px}table.wkt thead th:first-child{width:50px}
table.wkt thead th{font-size:13.5px}
.ch{display:inline-flex;flex-direction:column;align-items:center;justify-content:center;min-width:31px;max-width:100%;border-radius:8px;padding:2px 1px;line-height:1.15;font-weight:700}
.ch small{font-size:10px;font-weight:700}
.wl{background:#e3f4ea;color:#1b5632}.wm{background:#fff1c2;color:#6b4e00}.ws{background:#fde0cf;color:#8a3000}
.dw{background:#e0eaf8;color:#1d3f73;font-size:11px;padding:2px 2px}.fg{background:#e4e4ea;color:#33334a;font-size:11px;padding:2px 2px}.no{color:#7a8780;font-weight:500}
.cold{background:#e0eaf8;color:#1d3f73}.wet{background:#dbe9fb;color:#163f78}
.bul{background:#fff;border:1px solid #e6e0cc;border-radius:18px;padding:16px;margin:24px 0 0}
.bul h2{margin:0 0 10px;font-size:21px}.bul p{margin:0 0 10px;font-size:18px;line-height:1.6}
.bbt{display:flex;gap:8px;margin:0 0 12px}.bbt button,.bbt a{flex:1;min-height:46px;border:0;border-radius:12px;font:inherit;font-size:16px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:6px;cursor:pointer;text-decoration:none}
.bbt .say{background:#1b5632;color:#fff;flex:.8}.bbt .wa{flex:1.2}.bbt .wa{background:#25d366;color:#08311a}
.nxt{background:#fff4cc;border-radius:12px;padding:10px 12px;font-size:16px;font-weight:700;margin:4px 0 0}
.go{display:flex;flex-direction:column;gap:8px;margin:18px 0 0}
.go a{min-height:54px;border-radius:14px;color:#14201a;text-decoration:none;display:flex;align-items:center;justify-content:space-between;padding:0 16px;font-weight:700;font-size:18px}
.go a span{font-size:24px}
.map{background:#e7f0ea;border-radius:16px;margin:4px 0 0;padding:6px}.map svg{display:block;width:100%;height:auto}
.nb{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:10px 0 0}
.nb a{background:#d9ede1;border-radius:12px;padding:9px 4px;text-align:center;color:#14201a;text-decoration:none;font-size:15px;line-height:1.35}
.nb a b{color:#1b5632;font-size:17px}.nb a small{display:block;color:#53635a;font-size:12px}
details.q{border-bottom:1px solid var(--line);padding:8px 0}details.q summary{cursor:pointer;font-weight:700;font-size:17px}details.q p{margin:6px 0 0;font-size:17px}
.src{font-size:13px;color:#5b6a60;margin:22px 0 6px}
"""


def week_table(x, days):
    D = Day(days)
    n = len(days)
    head = "".join(f'<th scope="col">{"આજ" if i == 0 else WSHORT[D.wd(i)]}</th>' for i in range(n))
    rows = []
    rows.append('<tr><th scope="row">આકાશ</th>' + "".join(f"<td>{icon(sky(x['c'][i])[1], 22, sky(x['c'][i])[0])}</td>" for i in range(n)) + "</tr>")
    rows.append('<tr><th scope="row">ગરમી</th>' + "".join(f"<td>{x['mx'][i]}°</td>" for i in range(n)) + "</tr>")
    lo = min(x["mn"][:n])
    rows.append('<tr><th scope="row">ઠંડી</th>' + "".join(
        f'<td>{"<span class=\"ch cold\">" + str(v) + "°</span>" if v == lo and v <= 15 else str(v) + "°"}</td>' for v in x["mn"][:n]) + "</tr>")
    rows.append('<tr><th scope="row">વરસાદ</th>' + "".join(
        f'<td>{"<span class=\"ch wet\">" + str(v) + "%</span>" if (v or 0) >= 50 else str(v or 0) + "%"}</td>' for v in x["pp"][:n]) + "</tr>")
    rows.append('<tr><th scope="row">પવન<br><small>કિમી</small></th>' + "".join(
        f'<td><span class="ch {wind_level(v)[1]}">{v}<small>{wind_level(v)[0]}</small></span></td>' for v in x["w"][:n]) + "</tr>")
    rows.append('<tr><th scope="row">ઝાકળ<br>ધુમ્મસ</th>' + "".join(
        f'<td>{["<span class=\"no\">ના</span>", "<span class=\"ch dw\">ઝાકળ</span>", "<span class=\"ch fg\">ધુમ્મસ</span>"][v or 0]}</td>' for v in x["fd"][:n]) + "</tr>")
    return f'<div class="wkb"><table class="wkt"><thead><tr><th scope="col"><span style="position:absolute;width:1px;height:1px;overflow:hidden">દિવસ</span></th>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def district_map(dist, rows_geo, me, temps, outline):
    """Small SVG: district outline, a dot per taluka headquarters with today's max."""
    pts = [g for g in rows_geo.values()]
    rings = outline or []
    xs = [p[0] for r in rings for p in r] + [g[1] for g in pts]
    ys = [p[1] for r in rings for p in r] + [g[0] for g in pts]
    lon0, lon1, lat0, lat1 = min(xs), max(xs), min(ys), max(ys)
    k = math.cos(math.radians((lat0 + lat1) / 2))
    W = 340
    sx = (W - 24) / max((lon1 - lon0) * k, 1e-6)
    H = (lat1 - lat0) * sx + 24
    if H > 300:      # tall district: fit the height instead
        sx = (300 - 24) / (lat1 - lat0)
        H = 300
    X = lambda lon: 12 + (lon - lon0) * k * sx
    Y = lambda lat: 12 + (lat1 - lat) * sx
    path = "".join("M" + "L".join(f"{X(p[0]):.1f},{Y(p[1]):.1f}" for p in r) + "Z" for r in rings)
    dots = []
    boxes = [(X(lon) - 6, Y(lat) - 6, X(lon) + 6, Y(lat) + 6) for lat, lon in rows_geo.values()]
    for key, (lat, lon) in sorted(rows_geo.items(), key=lambda kv: kv[0] != me):
        name, t, href = temps[key]
        x, y = X(lon), Y(lat)
        mine = key == me
        label = f'{E(name)} {t}°' if t is not None else E(name)
        lw = (len(name) * 7.4 + 28) * (1.12 if mine else 1)
        mid = min(max(x - lw / 2, 2), W - 2 - lw)          # a label above or below, kept inside the map
        tries = [(x + 8, y + 4), (x - 8 - lw, y + 4), (mid, y - 9), (mid, y + 17)]
        best = None
        for x0, cy in tries:
            box = (x0, cy - 11, x0 + lw, cy + 3)
            if x0 < 2 or box[2] > W - 2:
                continue
            hits = sum(1 for b in boxes if not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]))
            if best is None or hits < best[0]:
                best = (hits, x0, cy)
            if hits == 0:
                break
        _, x0, ty = best or (0, x + 8, y + 4)
        tx, anchor = x0, "start"
        boxes.append((x0, ty - 11, x0 + lw, ty + 3))
        dots.append(f'<a href="{href}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if mine else 4.5}" fill="{"#d63a2a" if mine else "#1b5632"}" stroke="#fff" stroke-width="2"/>'
                    f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="{13 if mine else 11.5}" font-weight="{700 if mine else 600}" '
                    f'fill="#14201a" stroke="#e7f0ea" stroke-width="3" paint-order="stroke">{label}</text></a>')
    return (f'<div class="map"><svg viewBox="0 0 {W} {H:.0f}" role="img" aria-label="જિલ્લાના તાલુકાનો નકશો અને આજનું મહત્તમ તાપમાન">'
            f'<path d="{path}" fill="#fbfdfb" stroke="#9db5a6" stroke-width="1.2"/>{"".join(dots)}</svg></div>')


@functools.lru_cache(maxsize=1)
def villages():
    """{taluka key: [[LGD code, Gujarati, English, lat, lon], ...]} (scripts/villages_build.py)."""
    try:
        return json.load(open(os.path.join(ROOT, "data", "villages.json"), encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


@functools.lru_cache(maxsize=1)
def load():
    try:
        T = json.load(open(os.path.join(ROOT, "data", "talukas.json"), encoding="utf-8"))
        G = json.load(open(os.path.join(ROOT, "data", "talukas_geo.json"), encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        print("taluka pages skipped:", exc)
        return None, None, None
    try:
        O = {d["slug"]: d["rings"] for d in json.load(open(os.path.join(ROOT, "geo", "gujarat-districts.json"), encoding="utf-8"))["districts"]}
    except Exception:  # noqa: BLE001
        O = {}
    return T, G, O


def href_of(dist, slug):
    return f"/{dist}/" if slug == "*" else f"/{dist}/{slug}/"


def district_links(dist, gu_dist):
    """Buttons on a district page: every taluka of the district with today's max."""
    T, G, _ = load()
    if not T:
        return ""
    rows = [r for r in TALUKAS.get(dist, []) if r[0] != "*"]
    if not rows:
        return ""
    cells = []
    for slug, en, gu, _ in rows:
        x = T["t"].get(f"{dist}/{slug}")
        t = f"<b>{x['mx'][0]}°</b>" if x else ""
        cells.append(f'<a href="/{dist}/{slug}/">{E(gu)}<br>{t}</a>')
    return (f'<section style="margin:18px 0"><h2 style="font-size:21px;margin:0 0 8px">{E(gu_dist)} જિલ્લાના તાલુકાનું હવામાન</h2>'
            f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px" class="tlk">{"".join(cells)}</div></section>'
            '<style>.tlk a{background:#d9ede1;border-radius:12px;padding:9px 4px;text-align:center;color:#14201a;text-decoration:none;font-size:16px;line-height:1.35}.tlk a b{color:#1b5632}</style>')


def index():
    """{district: [[slug, Gujarati, English], ...]} for every taluka that has a page."""
    T, G, _ = load()
    out = {}
    if not T:
        return out
    for d, s, en, gu, _ in all_rows():
        if s != "*" and f"{d}/{s}" in T["t"] and f"{d}/{s}" in G:
            out.setdefault(d, []).append([s, gu, en])
    return out


def picker(dist, gu_dist):
    """The static links for the page as first sent (the page's script keeps them up to date)."""
    rows = index().get(dist, [])
    return (f"📍 તાલુકાનું હવામાન ({len(rows)})",
            "".join(f'<a href="/{dist}/{s}/">{E(g)}</a>' for s, g, _ in rows))


def urls():
    """(url, lastmod) of every taluka page, for the sitemap."""
    T, _, _ = load()
    if not T:
        return []
    day = (T.get("fetched_at") or "")[:10]
    return [(SITE + f"{d}/{s}/", day) for d, s, *_ in all_rows() if s != "*" and f"{d}/{s}" in T["t"]]


def build(dists):
    T, G, O = load()
    if not T:
        return 0
    GU = {d[0]: d[2] for d in dists}
    days = T["days"]
    fetched = datetime.fromisoformat(T["fetched_at"]).astimezone(IST)
    month = datetime.fromisoformat(days[0]).month
    upd = f"{gdate(days[0])}, {fetched.strftime('%I:%M %p').lstrip('0')} વાગ્યે અપડેટ"
    rows = list(all_rows())
    en_count = {}
    for d, s, en, *_ in rows:
        if s != "*":
            en_count[en] = en_count.get(en, 0) + 1
    # every place with a location and data: key -> (lat, lon), (name, today's max, link)
    place = {}
    for d, s, en, gu, _ in rows:
        k = key_of(d, s, en)
        g = G.get(k)
        if not g:
            continue
        x = T["t"].get(k)
        place[k] = (d, s, en, gu, tuple(g), x)
    n = 0
    for d, s, en, gu, _ in rows:
        if s == "*":
            continue
        k = key_of(d, s, en)
        if k not in place or not place[k][5]:
            continue
        x = place[k][5]
        dg = GU.get(d, d)
        same = en_count.get(en, 0) > 1
        gname = f"{gu} ({dg})" if same else gu
        dist_en = dists[[z[0] for z in dists].index(d)][1]
        as_dist = gu == dg or en.lower() == dist_en.lower()   # e.g. Jamnagar taluka in Jamnagar district: say "taluka" so it differs from the district page
        if as_dist:
            gname = f"{gu} તાલુકા"
        url = SITE + f"{d}/{s}/"
        sky0, ic0 = sky(x["c"][0])
        wl0 = wind_level(x["w"][0])[0]
        rain0 = "વરસાદ નહીં" if (x["pp"][0] or 0) < 25 else f"વરસાદની શક્યતા {x['pp'][0]}%"
        rain_s = "વરસાદ નહીં" if (x["pp"][0] or 0) < 25 else f"વરસાદ {x['pp'][0]}%"
        title = f"{gname}નું હવામાન આજે અને આવતીકાલે ({en}{' Taluka' if as_dist else ''}{' ' + dist_en if same else ''} Weather Today): {x['mx'][0]}°/{x['mn'][0]}°, {rain_s}"
        rain1 = "વરસાદ નહીં" if (x["pp"][1] or 0) < 25 else f"વરસાદ {x['pp'][1]}%"
        desc = (f"{gu} તાલુકો, {dg} જિલ્લો: આજે {gdate(days[0])} તાપમાન {x['mn'][0]}°–{x['mx'][0]}°, {rain0}, પવન {wl0} {x['w'][0]} કિમી. "
                f"આવતીકાલે: {x['mn'][1]}°–{x['mx'][1]}°, {rain1}. 7 દિવસનું હવામાન, ઝાકળ-ધુમ્મસ અને સરળ બુલેટિન.")
        paras = bulletin(x, gu, days, month)
        said = f"{gu}નું આ અઠવાડિયાનું હવામાન. " + " ".join(strip_tags(p) for p in paras)
        wa = f"🌦️ {gname}: આ અઠવાડિયાનું હવામાન\n\n" + "\n".join(strip_tags(p) for p in paras) + f"\n\nવધુ વિગત: {url}"
        # nearby: 6 nearest places in any district
        me_g = place[k][4]
        others = sorted((km(me_g, v[4]), kk) for kk, v in place.items() if kk != k)
        near = []
        for dkm, kk in others[:6]:
            d2, s2, en2, gu2, _, x2 = place[kk]
            nm = GU.get(d2, gu2) if s2 == "*" else gu2
            near.append(f'<a href="{href_of(d2, s2)}">{E(nm)}<br><b>{x2["mx"][0] if x2 else "—"}°</b><small>{round(dkm)} કિમી</small></a>')
        # map: this district's talukas
        mine = {kk: v[4] for kk, v in place.items() if v[0] == d}
        temps = {kk: ((GU.get(d, v[3]) if v[1] == "*" else v[3]), v[5]["mx"][0] if v[5] else None, href_of(v[0], v[1])) for kk, v in place.items() if v[0] == d}
        mp = district_map(d, mine, k, temps, O.get(d))
        qa = [(f"આજે {gu}માં વરસાદ પડશે?", strip_tags(paras[0]) if (x["pp"][0] or 0) >= 25 else f"આજે {gu}માં વરસાદની શક્યતા નથી (શક્યતા {x['pp'][0] or 0}%)."),
              (f"{gu}નું આજનું તાપમાન કેટલું છે?", f"આજે {gu}માં મહત્તમ {x['mx'][0]}° અને લઘુત્તમ {x['mn'][0]}° તાપમાન રહેવાની આગાહી છે."),
              (f"કાલે {gu}માં હવામાન કેવું રહેશે?", f"કાલે {sky_say(x['c'][1])}, {x['mn'][1]}° થી {x['mx'][1]}°, વરસાદની શક્યતા {x['pp'][1] or 0}%, પવન {wind_level(x['w'][1])[0]} {x['w'][1]} કિમી.")]
        crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": f"{dg} હવામાન", "item": SITE + f"{d}/"},
            {"@type": "ListItem", "position": 3, "name": f"{gu} હવામાન", "item": url}]}
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}
        head = (f'<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">'
                f'<meta property="og:image" content="{SITE}icons/share-1200x630.png">'
                f'<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>'
                f'<script type="application/ld+json">{json.dumps(faq, ensure_ascii=False)}</script><style>{CSS}</style>')
        H = {"h0": T["h0"], "ht": x["ht"], "hc": x["hc"], "hw": x["hw"]}
        vl = villages().get(k, [])
        vsel = ("" if not vl else
                f'<label class="vsel"><span class="sr">{E(gu)} તાલુકાનું ગામ પસંદ કરો</span><select id="vil"><option value="">🏡 ગામ પસંદ કરો ({len(vl)} ગામ)</option>'
                + "".join(f'<option value="{c}" data-p="{la},{lo}" data-g="{E(g)}">{E(g)} ({E(en)})</option>' for c, g, en, la, lo in vl)
                + "</select></label>")
        body = f"""
<nav class="bc" aria-label="Breadcrumb"><a href="/">ગુજરાત</a> › <a href="/{d}/">{E(dg)}</a> › {E(gu)}</nav>
<h1 class="th">{E(gu + (" તાલુકા" if as_dist else ""))} હવામાન</h1>
<p class="tsub">{E(gu)} તાલુકો, {E(dg)} જિલ્લો · {E(upd)}</p>
<section class="now" id="now">
 <div class="row"><div><div class="lbl" id="nl">હમણાં · {fetched.strftime('%H')}:00 આસપાસ</div><div class="tt" id="nt">{x['ht'][0]}°</div></div><div id="ni">{icon(ic0, 60, sky0)}</div></div>
 <p id="np">આજે {E(sky_say(x['c'][0]))}, {x['mn'][0]}° થી {x['mx'][0]}°, {E(rain0)}, પવન {E(wl0)} {x['w'][0]} કિમી.</p>
 <button type="button" class="locb" id="loc"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#14201a" stroke-width="2.2" stroke-linecap="round"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>મારા ગામનું હવામાન</button>
 {vsel}
 <p class="locn" id="locn" hidden></p>
</section>
<h2 class="s" id="wkh">આ અઠવાડિયાનું હવામાન</h2>
<p class="leg">પવન કિમી/કલાકમાં: હળવો 12 સુધી, મધ્યમ 13–24, તેજ 25થી વધુ. ઝાકળ-ધુમ્મસ વહેલી સવારનું.</p>
<div id="wk">{week_table(x, days)}</div>
<section class="bul" id="bul">
 <h2>આ અઠવાડિયાનું હવામાન બુલેટિન</h2>
 <div class="bbt"><button type="button" class="say spk-a" id="say">{news.SPK} સાંભળો</button><a class="wa" href="https://wa.me/?text={E(__import__('urllib.parse').parse.quote(wa))}" target="_blank" rel="noopener">{news.WA} WhatsApp પર મોકલો</a></div>
 {"".join(f"<p>{p}</p>" for p in paras)}
 <p class="nxt">પાક અને પશુપાલનની સલાહ માટે નીચેનાં બટન દબાવો ↓</p>
</section>
<nav class="go" aria-label="{E(dg)} માટે વધુ">
 <a href="/pashupalan/{d}/" style="background:#dcecc0">{E(dg)}: પશુપાલન સલાહ <span style="color:#1b5632">›</span></a>
 <a href="/crop-advice/{d}/" style="background:#ffe9a8">{E(dg)}: પાક પ્રમાણે સલાહ <span style="color:#7a5a00">›</span></a>
 <a href="/panchang/{d}/" style="background:#f9d3e3">આજનું પંચાંગ અને ચોઘડિયાં <span style="color:#8a1f50">›</span></a>
 <a href="/{d}/" style="background:#d4e3f7">આખા {E(dg)} જિલ્લાનું હવામાન <span style="color:#1d3f73">›</span></a>
</nav>
{groundwater.line(d, s)}
<h2 class="s">નજીકના તાલુકાનું હવામાન</h2>
<p class="leg">{E(dg)} જિલ્લાના તાલુકા અને આજનું મહત્તમ તાપમાન. નામ પર ટેપ કરો.</p>
{mp}
<div class="nb">{"".join(near)}</div>
<h2 class="s">ઝડપી જવાબ</h2>
{"".join(f'<details class="q"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in qa)}
<p class="src">આગાહી: ECMWF (Open-Meteo મારફતે, CC BY 4.0), {E(gu)} શહેરના સ્થાન માટે; દર 6 કલાકે અપડેટ. ઝાકળ-ધુમ્મસ ભેજ અને પવન પરથી અંદાજ છે. સત્તાવાર ચેતવણી માટે IMD જુઓ.</p>
<script>
const H={json.dumps(H)},SPK='{news.SPK}',DAYS={json.dumps(days)};
const $=i=>document.getElementById(i),esc=x=>String(x).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]);
const SKY=c=>c<=1?['સાફ','sun']:c==2?['થોડાં વાદળ','part']:c==3?['વાદળછાયું','cloud']:(c==45||c==48)?['ધુમ્મસ','fog']:c>=95?['વાવાઝોડું','storm']:['વરસાદ','rain'];
const ICON={json.dumps(ICON)};
const ic=(k,s,l)=>`<svg role="img" aria-label="${{l}}" width="${{s}}" height="${{s}}" viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${{ICON[k]}}</svg>`;
const ist=()=>new Date(Date.now()+(330+new Date().getTimezoneOffset())*6e4);
function hourNow(){{const n=ist(),h0=new Date(H.h0+':00'),i=Math.floor((n-h0)/36e5);
 if(i<1||i>=H.ht.length||H.ht[i]==null)return;const s=SKY(H.hc[i]);$('nt').textContent=H.ht[i]+'°';$('ni').innerHTML=ic(s[1],60,s[0]);
 $('nl').textContent='હમણાં · '+String(n.getHours()).padStart(2,'0')+':00 આસપાસ'}}
hourNow();
function speak(t,b){{if(!('speechSynthesis' in window))return;const v=speechSynthesis.getVoices().find(v=>/^gu/i.test(v.lang));
 if(b.dataset.on){{speechSynthesis.cancel();b.dataset.on='';b.innerHTML=SPK+' સાંભળો';b.classList.add('spk-a');return}}
 if(!v){{b.textContent='આ ફોનમાં ગુજરાતી અવાજ નથી';return}}speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.voice=v;u.lang=v.lang;u.rate=.9;
 b.dataset.on='1';b.innerHTML=SPK+' રોકો';b.classList.remove('spk-a');u.onend=u.onerror=()=>{{b.dataset.on='';b.innerHTML=SPK+' સાંભળો';b.classList.add('spk-a')}};speechSynthesis.speak(u)}}
$('say').onclick=e=>speak({json.dumps(said, ensure_ascii=False)},e.currentTarget);if('speechSynthesis' in window)speechSynthesis.getVoices();
const WS=['રવિ','સોમ','મંગળ','બુધ','ગુરુ','શુક્ર','શનિ'],WL=w=>w<=12?['હળવો','wl']:w<=24?['મધ્યમ','wm']:['તેજ','ws'];
function table(d,fd){{const n=7,lo=Math.min(...d.temperature_2m_min.slice(0,n).map(Math.round));let h='<div class="wkb"><table class="wkt"><thead><tr><th></th>';
 for(let i=0;i<n;i++)h+=`<th scope="col">${{i?WS[new Date(d.time[i]+'T12:00').getDay()]:'આજ'}}</th>`;h+='</tr></thead><tbody>';
 const row=(l,f)=>{{h+=`<tr><th scope="row">${{l}}</th>`;for(let i=0;i<n;i++)h+=`<td>${{f(i)}}</td>`;h+='</tr>'}};
 row('આકાશ',i=>{{const s=SKY(d.weather_code[i]);return ic(s[1],22,s[0])}});row('ગરમી',i=>Math.round(d.temperature_2m_max[i])+'°');
 row('ઠંડી',i=>{{const v=Math.round(d.temperature_2m_min[i]);return v==lo&&v<=15?`<span class="ch cold">${{v}}°</span>`:v+'°'}});
 row('વરસાદ',i=>{{const v=d.precipitation_probability_max[i]||0;return v>=50?`<span class="ch wet">${{v}}%</span>`:v+'%'}});
 row('પવન<br><small>કિમી</small>',i=>{{const v=Math.round(d.wind_speed_10m_max[i]),l=WL(v);return `<span class="ch ${{l[1]}}">${{v}}<small>${{l[0]}}</small></span>`}});
 row('ઝાકળ<br>ધુમ્મસ',i=>['<span class="no">ના</span>','<span class="ch dw">ઝાકળ</span>','<span class="ch fg">ધુમ્મસ</span>'][fd[i]]);
 return h+'</tbody></table></div>'}}
function fogdew(h,day){{let b=0;for(let i=0;i<h.time.length;i++){{const t=h.time[i];if(!t.startsWith(day)||+t.slice(11,13)>9)continue;
 const c=h.weather_code[i],rh=h.relative_humidity_2m[i],w=h.wind_speed_10m[i],cc=h.cloud_cover[i];if(rh==null||w==null)continue;
 if(c==45||c==48||(rh>=96&&w<=8))return 2;if(rh>=88&&w<=10&&(cc==null||cc<=50))b=1}}return b}}
function mrg(j){{for(const sec of ['daily','hourly','current']){{const o=j[sec];if(!o)continue;const n={{}};
 for(const k in o){{const m=k.match(/^(.*)_(ecmwf_ifs|best_match)$/);if(!m){{n[k]=o[k];continue}}const b=m[1];if(b in n&&m[2]==='best_match')continue;
  const a=o[b+'_ecmwf_ifs'],f=o[b+'_best_match'];n[b]=Array.isArray(a)||Array.isArray(f)?(a||f).map((v,i)=>v!=null?v:(f?f[i]:null)):(a!=null?a:f)}}j[sec]=n}}return j}}
function point(la,lo,known,code){{const b=$('loc'),nn=$('locn'),sel=$('vil');
 return fetch(`https://api.open-meteo.com/v1/forecast?latitude=${{la}}&longitude=${{lo}}&models=ecmwf_ifs,best_match&timezone=Asia%2FKolkata&forecast_days=7&current=temperature_2m,weather_code,wind_speed_10m&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,wind_speed_10m_max&hourly=weather_code,relative_humidity_2m,wind_speed_10m,cloud_cover`)
  .then(r=>r.json()).then(j=>{{j=mrg(j);const d=j.daily,c=j.current,s=SKY(c.weather_code),fd=d.time.map(t=>fogdew(j.hourly,t));
   $('nt').textContent=Math.round(c.temperature_2m)+'°';$('ni').innerHTML=ic(s[1],60,s[0]);
   const w=Math.round(d.wind_speed_10m_max[0]),pp=d.precipitation_probability_max[0]||0;
   $('np').textContent=`આજે ${{s[0]=='સાફ'?'આકાશ સાફ':s[0]}}, ${{Math.round(d.temperature_2m_min[0])}}° થી ${{Math.round(d.temperature_2m_max[0])}}°, ${{pp<25?'વરસાદ નહીં':'વરસાદની શક્યતા '+pp+'%'}}, પવન ${{WL(w)[0]}} ${{w}} કિમી.`;
   $('wk').innerHTML=table(d,fd);
   const done=nm=>{{$('nl').textContent='📍 '+(nm||'તમારું સ્થળ')+' · હમણાં';$('wkh').textContent=(nm?nm+'નું':'તમારા સ્થળનું')+' આ અઠવાડિયાનું હવામાન';
    nn.hidden=false;nn.innerHTML=(nm?'<b>'+esc(nm)+'</b>':'તમારા સ્થળ ('+la+', '+lo+')')+' મુજબ. બુલેટિન {E(gu)} તાલુકા મુજબ છે. <a href="'+location.pathname+'">તાલુકાનું હવામાન ફરી જુઓ</a>'
     +(code?'<br><small>ગામ: સરકારી યાદી (LGD); ગુજરાતી નામ અંગ્રેજી પરથી આપોઆપ બનાવેલ, સ્થાન: DataMeet (ODbL)</small>':nm?'<br><small>ગામનું નામ: © OpenStreetMap</small>':'')}};
   if(known){{done(known)}}else{{done('');fetch(`https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat=${{la}}&lon=${{lo}}&zoom=14&accept-language=gu`).then(r=>r.json())
    .then(g=>{{const a=g.address||{{}};done(a.village||a.hamlet||a.town||a.suburb||a.city_district||a.city||a.county||'')}}).catch(()=>{{}})}}
   if(!code){{b.hidden=true}}else{{b.hidden=false;b.disabled=false;b.lastChild.textContent='મારા ગામનું હવામાન'}}}})}}
$('loc').onclick=()=>{{const b=$('loc'),nn=$('locn');if(!navigator.geolocation){{nn.hidden=false;nn.textContent='આ ફોનમાં સ્થાન મળી શકતું નથી.';return}}
 b.disabled=true;b.lastChild.textContent='સ્થાન શોધાય છે…';
 navigator.geolocation.getCurrentPosition(p=>{{const la=p.coords.latitude.toFixed(3),lo=p.coords.longitude.toFixed(3);
  if($('vil'))$('vil').value='';point(la,lo,'',0).catch(()=>{{b.disabled=false;b.lastChild.textContent='ફરી પ્રયાસ કરો'}})}},
  ()=>{{b.disabled=false;b.lastChild.textContent='મારા ગામનું હવામાન';$('locn').hidden=false;$('locn').textContent='સ્થાનની પરવાનગી ન મળી. ફોનના Settingsમાં Location ચાલુ કરો, અથવા નીચેની યાદીમાંથી ગામ પસંદ કરો.'}},{{timeout:15000,maximumAge:600000}})}};
{{const v=$('vil');if(v){{const go=()=>{{const o=v.selectedOptions[0];if(!o||!o.value)return;const [la,lo]=o.dataset.p.split(',');
  try{{history.replaceState(null,'','#ગામ-'+o.value)}}catch(e){{}}$('nl').textContent='📍 '+o.dataset.g+' · લોડ થાય છે…';
  point(la,lo,o.dataset.g,o.value).catch(()=>{{$('nl').textContent='ફરી પ્રયાસ કરો'}})}};v.onchange=go;
 const m=decodeURIComponent(location.hash).match(/ગામ-(\\d+)/);if(m&&v.querySelector(`option[value="${{m[1]}}"]`)){{v.value=m[1];go()}}}}}}
</script>"""
        out = os.path.join(ROOT, d, s)
        os.makedirs(out, exist_ok=True)
        page = news.page(title, desc, url, head, body)
        open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page)
        n += 1
    return n
