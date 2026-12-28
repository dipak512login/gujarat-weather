"""Explanatory drawings (inline SVG, Gujarati labels) for the borewell and monsoon pages.

Plain shapes only, no outside images: they load with the page, stay sharp on any phone and Google can read the labels.
The monsoon map is drawn from the site's own map files (Natural Earth land, India point-of-view borders, Gujarat districts);
it is a sketch for explanation, not an official map.
"""
import json
import math
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")
F = 'font-family="Hind Vadodara, Noto Sans Gujarati, sans-serif"'


def _svg(w, h, label, body):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" {F} '
            f'style="width:100%;max-width:560px;height:auto;display:block;margin:6px auto">{body}</svg>')


def _t(x, y, s, size=11, w=600, c="#16231b", a="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{a}" {extra}>{s}</text>'


ARROW = ('<defs><marker id="ah{id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
         '<path d="M0 0L10 5L0 10z" fill="{c}"/></marker></defs>')


def arrow_def(i, c):
    return ARROW.replace("{id}", i).replace("{c}", c)


# ---------------------------------------------------------------- borewell
def ground_section():
    """Under the ground: soil, water-bearing sand and gravel, hard rock with water only in cracks; a borewell; rain soaking in."""
    b = [arrow_def("g1", "#2f7fd1"), arrow_def("g2", "#d4553a"),
         '<rect width="360" height="56" fill="#e4f1fb"/>',
         '<circle cx="36" cy="22" r="11" fill="#f8b818"/>',
         '<g fill="#fff" stroke="#b9c9d6"><ellipse cx="120" cy="20" rx="26" ry="11"/><ellipse cx="140" cy="16" rx="18" ry="10"/></g>',
         '<g stroke="#5c9fe0" stroke-width="2" stroke-linecap="round"><path d="M108 34l-4 9M122 34l-4 9M136 34l-4 9"/></g>',
         '<rect y="56" width="360" height="8" fill="#6fae4f"/>',
         '<rect y="64" width="360" height="40" fill="#c49a6c"/>',
         '<rect y="104" width="360" height="52" fill="#e7cf91"/>',
         '<g fill="#c9ad6b">' + "".join(f'<circle cx="{x}" cy="{y}" r="2.2"/>' for x in range(14, 360, 22) for y in (114, 130, 146)) + '</g>',
         '<rect y="122" width="360" height="34" fill="#5c9fe0" opacity=".28"/>',
         '<path d="M0 122H360" stroke="#1f63b0" stroke-width="2" stroke-dasharray="6 4"/>',
         '<rect y="156" width="360" height="94" fill="#9aa3a8"/>',
         '<g stroke="#2f7fd1" stroke-width="3" fill="none" stroke-linecap="round"><path d="M40 170l30 22 20 8"/><path d="M250 178l40 18 30 4"/><path d="M120 212l40 14"/></g>',
         # borewell
         '<rect x="214" y="40" width="16" height="200" fill="#e9eef1" stroke="#55606a"/>',
         '<rect x="214" y="40" width="16" height="118" fill="#7b8790"/>',
         '<rect x="210" y="30" width="24" height="12" rx="2" fill="#2e7d4a"/>',
         '<rect x="216" y="222" width="12" height="16" rx="2" fill="#d4553a"/>',
         '<path d="M222 218V48" stroke="#d4553a" stroke-width="2" marker-end="url(#ahg2)"/>',
         # rain soaking in
         '<g stroke="#2f7fd1" stroke-width="2.4" marker-end="url(#ahg1)"><path d="M70 60V116"/><path d="M110 60V116"/><path d="M300 60V116"/></g>',
         _t(8, 84, "માટી", 12, 700, "#3b2a17"),
         _t(8, 116, "રેતી-કાંકરા", 12, 700, "#5a4512"),
         _t(240, 118, "પાણીનું તળ", 11, 700, "#1f63b0"),
         _t(8, 150, "પાણી ભરેલું સ્તર", 11, 700, "#0c3d73"),
         _t(8, 244, "સખત પથ્થર: પાણી ફક્ત તિરાડોમાં", 12, 700, "#ffffff"),
         _t(238, 68, "કેસિંગ પાઇપ", 11, 700, "#16231b"),
         _t(238, 232, "પંપ", 11, 700, "#ffffff"),
         _t(160, 26, "વરસાદ જમીનમાં ઊતરે", 11, 700, "#1f63b0")]
    return _svg(360, 250, "જમીન નીચે પાણી ક્યાં હોય છે: માટી, પાણી ભરેલું રેતી-કાંકરાનું સ્તર, સખત પથ્થરની તિરાડો અને બોરવેલ", "".join(b))


def draw_gauge():
    """How much of the yearly refill is pumped out: the four CGWB categories, and Gujarat's 54%."""
    x0, w = 20, 320
    X = lambda p: x0 + w * p / 120
    z = [(0, 70, "#7cc290", "સલામત"), (70, 90, "#f2c230", "અર્ધ-જોખમી"), (90, 100, "#f08a24", "જોખમી"), (100, 120, "#d4553a", "અતિ-શોષિત")]
    b = ["".join(f'<rect x="{X(a):.1f}" y="44" width="{X(c)-X(a):.1f}" height="26" fill="{col}"/>' for a, c, col, _ in z),
         "".join(_t(f"{(X(a)+X(c))/2 + (0 if i < 2 else (-10 if i == 2 else 8)):.1f}", 88 if i < 2 else (38 if i == 3 else 30), lab, 10.5, 800, "#16231b", "middle") for i, (a, c, _, lab) in enumerate(z)),
         "".join(_t(f"{X(p):.1f}", 104, f"{p}%", 10, 600, "#4d5d53", "middle") for p in (0, 70, 90, 100)),
         _t(f"{X(120):.1f}", 104, "100%+", 10, 600, "#4d5d53", "end"),
         f'<path d="M{X(54):.1f} 40V74" stroke="#16231b" stroke-width="3"/><circle cx="{X(54):.1f}" cy="36" r="5" fill="#16231b"/>',
         _t(f"{X(54):.1f}", 26, "ગુજરાત સરેરાશ 54%", 12, 800, "#16231b", "middle"),
         _t(180, 126, "વર્ષે ભરાતા પાણીમાંથી કેટલું ખેંચાય છે", 12, 700, "#1b5632", "middle")]
    return _svg(360, 136, "ભૂગર્ભજળ ખેંચાણનું માપ: 70% સુધી સલામત, 70-90% અર્ધ-જોખમી, 90-100% જોખમી, 100%થી વધુ અતિ-શોષિત; ગુજરાત સરેરાશ 54%", "".join(b))


def recharge_pit():
    """CGWB-style borewell recharge: water from the field passes through sand, gravel and stones; the casing in the pit has holes wrapped in mesh."""
    b = [arrow_def("r1", "#2f7fd1"), arrow_def("r2", "#8a5a2b"),
         '<rect width="360" height="60" fill="#eef7fb"/><rect y="60" width="360" height="190" fill="#c49a6c"/>',
         '<rect y="54" width="360" height="8" fill="#6fae4f"/>',
         # pit layers
         '<rect x="96" y="62" width="168" height="44" fill="#f0dca0"/>',
         '<rect x="96" y="106" width="168" height="40" fill="#cdb58a"/>',
         '<g fill="#c3a777">' + "".join(f'<circle cx="{x}" cy="{y}" r="2.4"/>' for x in range(104, 262, 12) for y in (116, 128, 140)) + '</g>',
         '<rect x="96" y="146" width="168" height="56" fill="#8e8a84"/>',
         '<g fill="#6f6b66" stroke="#55514d">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="7"/>' for x in range(108, 262, 22) for y in (160, 186)) + '</g>',
         '<rect x="96" y="62" width="168" height="140" fill="none" stroke="#5a4512" stroke-width="2"/>',
         # casing with holes in the pit
         '<rect x="172" y="28" width="16" height="222" fill="#7b8790" stroke="#55606a"/>',
         '<g fill="#e9eef1">' + "".join(f'<rect x="175" y="{y}" width="10" height="4" rx="1"/>' for y in range(112, 200, 10)) + '</g>',
         '<rect x="168" y="24" width="24" height="8" rx="2" fill="#2e7d4a"/>',
         # water in from the field, first rain out
         '<path d="M6 50C40 50 60 56 98 70" stroke="#2f7fd1" stroke-width="4" fill="none" marker-end="url(#ahr1)"/>',
         '<path d="M40 52C40 30 30 20 12 18" stroke="#8a5a2b" stroke-width="3" fill="none" stroke-dasharray="5 3" marker-end="url(#ahr2)"/>',
         '<g stroke="#2f7fd1" stroke-width="2.2" marker-end="url(#ahr1)"><path d="M130 70V196"/><path d="M230 70V196"/><path d="M180 206V244"/></g>',
         _t(268, 88, "રેતી", 12, 800, "#5a4512"),
         _t(268, 130, "ઝીણી કપચી", 12, 800, "#5a4512"),
         _t(268, 176, "મોટા પથ્થર", 12, 800, "#3b3a37"),
         _t(196, 22, "બોરવેલ", 12, 800, "#1b5632"),
         _t(4, 80, "ખેતરનું પાણી", 11, 800, "#ffffff"),
         _t(46, 14, "પહેલા વરસાદનું ગંદું પાણી બહાર", 10.5, 700, "#8a5a2b"),
         _t(6, 222, "કેસિંગમાં કાણાં,", 11, 700, "#ffffff"),
         _t(6, 236, "ઉપર જાળી વીંટેલી", 11, 700, "#ffffff")]
    return _svg(360, 250, "બોરવેલ રિચાર્જ ખાડો: ખેતરનું પાણી રેતી, ઝીણી કપચી અને મોટા પથ્થરમાંથી ગળાઈને કાણાંવાળી કેસિંગ દ્વારા બોરમાં જાય; પહેલા વરસાદનું ગંદું પાણી બહાર", "".join(b))


def safety():
    """Supreme Court rules for a borewell: welded or bolted steel cap, concrete platform 0.50 x 0.50 m, 0.30 m above and 0.30 m below ground, fence while drilling."""
    b = ['<rect width="360" height="110" fill="#f3f8f4"/><rect y="110" width="360" height="90" fill="#c49a6c"/><rect y="104" width="360" height="8" fill="#6fae4f"/>',
         # fence
         '<g stroke="#6b4a1e" stroke-width="4">' + "".join(f'<path d="M{x} 50V110"/>' for x in (22, 62, 298, 338)) + '</g>',
         '<g stroke="#55606a" stroke-width="1.5" fill="none"><path d="M22 62H62M22 78H62M22 94H62M298 62H338M298 78H338M298 94H338"/></g>',
         # platform 0.3 above + 0.3 below
         '<rect x="135" y="80" width="90" height="60" fill="#b8bec2" stroke="#6f777d" stroke-width="2"/>',
         '<path d="M135 110H225" stroke="#6f777d" stroke-dasharray="4 3"/>',
         '<rect x="172" y="60" width="16" height="140" fill="#7b8790" stroke="#55606a"/>',
         '<rect x="166" y="52" width="28" height="10" rx="2" fill="#2b3a44"/>',
         '<g fill="#e9b61b"><circle cx="170" cy="57" r="2"/><circle cx="190" cy="57" r="2"/></g>',
         # dimensions
         '<g stroke="#d4553a" stroke-width="1.5"><path d="M232 80V110M228 80H236M228 110H236"/><path d="M232 110V140M228 140H236"/><path d="M135 150H225M135 146V154M225 146V154"/></g>',
         _t(240, 98, "0.30 મી ઉપર", 11, 800, "#d4553a"),
         _t(240, 130, "0.30 મી નીચે", 11, 800, "#ffffff"),
         _t(180, 166, "ઓટલો 0.50 × 0.50 મી", 11.5, 800, "#ffffff", "middle"),
         _t(180, 40, "સ્ટીલનું ઢાંકણ: વેલ્ડ કે બોલ્ટથી બંધ", 12, 800, "#16231b", "middle"),
         '<path d="M180 44V50" stroke="#16231b" stroke-width="1.5"/>',
         _t(42, 40, "વાડ", 12, 800, "#6b4a1e", "middle"), _t(318, 40, "વાડ", 12, 800, "#6b4a1e", "middle"),
         _t(180, 192, "નકામો બોર? તળિયેથી ઉપર સુધી માટી-પથ્થરથી પૂરો ભરો", 11, 800, "#ffffff", "middle")]
    return _svg(360, 200, "સલામત બોરવેલ: સ્ટીલનું ઢાંકણ વેલ્ડ કે બોલ્ટથી, 0.50 × 0.50 મીટરનો સિમેન્ટનો ઓટલો 0.30 મીટર જમીન ઉપર અને 0.30 મીટર નીચે, ડ્રિલિંગ વખતે વાડ", "".join(b))


# ---------------------------------------------------------------- monsoon
def enso(kind):
    """Pacific Ocean from Asia (left) to South America (right). La Nina: strong east-to-west winds pile warm water and rain clouds
    near Asia, usually good for India's monsoon. El Nino: weak winds, warm water and rain move east, India's monsoon can weaken."""
    el = kind == "el"
    warm = ('<path d="M150 96H340V150H150z" fill="url(#wm)"/>' if el else '<path d="M20 96H210V150H20z" fill="url(#wm)"/>')
    cool = ('<path d="M20 96H150V150H20z" fill="#9cc6ef"/>' if el else '<path d="M210 96H340V150H210z" fill="#9cc6ef"/>')
    cx = 260 if el else 90
    cloud = (f'<g fill="#fff" stroke="#9fb2bf"><ellipse cx="{cx}" cy="46" rx="34" ry="15"/><ellipse cx="{cx+22}" cy="38" rx="22" ry="13"/><ellipse cx="{cx-20}" cy="40" rx="18" ry="11"/></g>'
             f'<g stroke="#2f7fd1" stroke-width="2.4" stroke-linecap="round">' + "".join(f'<path d="M{cx+d} 62l-5 12"/>' for d in (-22, -8, 6, 20)) + '</g>')
    sun = '<circle cx="48" cy="40" r="13" fill="#f8b818"/><g stroke="#f8b818" stroke-width="3" stroke-linecap="round"><path d="M48 18v-6M48 68v-6M26 40h-6M76 40h-6"/></g>' if el else ""
    wind = ('<path d="M300 82H200" stroke="#5b6b61" stroke-width="2.5" stroke-dasharray="5 4" marker-end="url(#ahw)"/>' if el else
            '<g stroke="#1b5632" stroke-width="4" marker-end="url(#ahw)"><path d="M330 82H200"/><path d="M200 82H90"/></g>')
    india = (_t(20, 172, "ભારત તરફ: વરસાદ ઓછો, ચોમાસું નબળું પડી શકે", 11.5, 800, "#8a2b14") if el else
             _t(20, 172, "ભારત તરફ: ભેજ અને વરસાદ, ચોમાસું સામાન્ય રીતે સારું", 11.5, 800, "#17552b"))
    b = [arrow_def("w", "#1b5632" if not el else "#5b6b61"),
         '<defs><linearGradient id="wm" x1="0" x2="1"><stop offset="0" stop-color="#f08a24"/><stop offset="1" stop-color="#d4553a"/></linearGradient></defs>',
         '<rect width="360" height="96" fill="#eaf3fb"/>', warm, cool,
         '<path d="M20 96H340" stroke="#1f63b0" stroke-width="1.5"/>',
         '<path d="M0 70Q10 96 20 150H0z" fill="#8fbf6e"/><path d="M360 70Q350 96 340 150H360z" fill="#8fbf6e"/>',
         sun, cloud, wind,
         _t(4, 64, "એશિયા", 10.5, 800, "#1b5632"), _t(356, 64, "અમેરિકા", 10.5, 800, "#1b5632", "end"),
         _t(180, 140, "પેસિફિક મહાસાગર", 11, 700, "#ffffff", "middle"),
         _t(255 if el else 115, 122, "ગરમ પાણી", 12, 800, "#ffffff", "middle"),
         _t(205, 78 if el else 76, "પવન નબળો" if el else "પવન જોરદાર", 11, 800, "#5b6b61" if el else "#1b5632", "middle"),
         india]
    return _svg(360, 182, ("અલ નીનો: પેસિફિકમાં પૂર્વ તરફ ગરમ પાણી અને વરસાદ, પવન નબળો; ભારતમાં ચોમાસું નબળું પડી શકે" if el else
                           "લા નીના: પવન જોરદાર, ગરમ પાણી અને વરસાદ એશિયા તરફ; ભારતમાં ચોમાસું સામાન્ય રીતે સારું"), "".join(b))


# IMD normal onset dates (new normals, 1961-2019; IMD press release, April 2020)
ONSET = [("કેરળ", 76.9, 8.5, "1 જૂન", -6, 4), ("મુંબઈ", 72.85, 19.05, "11 જૂન", 6, 3),
         ("સુરત", 72.83, 21.17, "19 જૂન", 6, 4), ("અમદાવાદ", 72.57, 23.02, "21 જૂન", 6, -2), ("ભુજ", 69.67, 23.24, "30 જૂન", -6, -6)]


def monsoon_map():
    lon0, lon1, lat0, lat1 = 60.0, 98.0, 3.0, 37.5
    k = math.cos(math.radians(20))
    W = 360
    sc = W / ((lon1 - lon0) * k)
    H = round((lat1 - lat0) * sc)
    P = lambda lo, la: ((lo - lon0) * k * sc, (lat1 - la) * sc)

    def path(rings):
        out = []
        for r in rings:
            pts = [P(x, y) for x, y in r]
            if not any(-40 < x < W + 40 and -40 < y < H + 40 for x, y in pts):
                continue
            out.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
        return "".join(out)

    land, borders, guj = "", "", ""
    try:
        g = json.load(open(os.path.join(ROOT, "geo", "world-land.json"), encoding="utf-8"))
        rings = []
        for f in g["features"]:
            gm = f["geometry"]
            polys = gm["coordinates"] if gm["type"] == "MultiPolygon" else [gm["coordinates"]]
            for poly in polys:
                rings.extend(poly[:1])
        land = f'<path d="{path(rings)}" fill="#e9efe3" stroke="#b9c7ad" stroke-width=".6"/>'
        b = json.load(open(os.path.join(ROOT, "geo", "world-borders-ind.json"), encoding="utf-8"))
        ls = b["lines"]
        segs = []
        for ln in ls:
            pts = [P(x, y) for x, y in (ln if isinstance(ln[0], (list, tuple)) else [])]
            if pts and any(-20 < x < W + 20 and -20 < y < H + 20 for x, y in pts):
                segs.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts))
        borders = f'<path d="{"".join(segs)}" fill="none" stroke="#8a948e" stroke-width=".7"/>'
        gd = json.load(open(os.path.join(ROOT, "geo", "gujarat-districts.json"), encoding="utf-8"))
        guj = f'<path d="{path([r for d in gd["districts"] for r in d["rings"]])}" fill="#f8d36a" stroke="#d9a520" stroke-width=".5"/>'
    except Exception:  # noqa: BLE001
        pass
    xy = {n: P(lo, la) for n, lo, la, *_ in ONSET}
    # Arabian Sea branch: from the south-west sea, to Kerala, up the west coast to Gujarat
    a = [P(64, 5), P(72, 7.5), xy["કેરળ"], P(73.2, 14), xy["મુંબઈ"], xy["સુરત"], xy["અમદાવાદ"], xy["ભુજ"]]
    bay = [P(86, 6), P(89.5, 14), P(90, 22.5), P(85, 25.5), P(79, 27.5), P(74, 29.5)]
    smooth = lambda pts: "M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts[:1]) + "".join(f" L{x:.1f},{y:.1f}" for x, y in pts[1:])
    body = [arrow_def("m", "#1f63b0"),
            f'<rect width="{W}" height="{H}" fill="#cfe4f6"/>', land, borders, guj,
            f'<path d="{smooth(a)}" fill="none" stroke="#1f63b0" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" opacity=".85" marker-end="url(#ahm)"/>',
            f'<path d="{smooth(bay)}" fill="none" stroke="#1f63b0" stroke-width="4" stroke-dasharray="8 5" stroke-linejoin="round" opacity=".7" marker-end="url(#ahm)"/>',
            _t(f"{P(61, 15)[0]:.1f}", f"{P(61, 15)[1]:.1f}", "અરબી સમુદ્રની શાખા", 11, 800, "#0c3d73"),
            _t(f"{P(86.5, 12)[0]:.1f}", f"{P(86.5, 12)[1]:.1f}", "બંગાળની ખાડીની શાખા", 11, 800, "#0c3d73", "end"),
            _t(f"{P(72, 31.2)[0]:.1f}", f"{P(72, 31.2)[1]:.1f}", "8 જુલાઈ: આખો દેશ", 11, 800, "#1b5632", "middle"),
            _t(f"{P(68.5, 25.6)[0]:.1f}", f"{P(68.5, 25.6)[1]:.1f}", "ગુજરાત", 12, 800, "#8a5a00", "middle")]
    for n, lo, la, dt, dx, dy in ONSET:
        x, y = xy[n]
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#d4553a" stroke="#fff" stroke-width="1.5"/>')
        body.append(_t(f"{x+dx:.1f}", f"{y+dy:.1f}", f"{n} {dt}", 11, 800, "#16231b", "end" if dx < 0 else "start",
                       'paint-order="stroke" stroke="#ffffff" stroke-width="3"'))
    return _svg(W, H, "ચોમાસું ભારતમાં કેવી રીતે આવે: નૈઋત્યના પવન 1 જૂને કેરળ, 11 જૂને મુંબઈ, 19 જૂને સુરત, 21 જૂને અમદાવાદ અને 30 જૂને ભુજ; 8 જુલાઈ સુધીમાં આખો દેશ (IMD સામાન્ય તારીખો)", "".join(body))
