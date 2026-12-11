"""Draw the article picture (1200 x 675): Gujarat's districts coloured by alert level,
with the date and the main points in Gujarati. Reads news/img/<id>.spec.json (written by
article_draft.js), writes news/img/<id>.png and removes the spec.

Needs rsvg-convert (librsvg, which shapes Gujarati text correctly) and the Hind Vadodara
font installed; the workflow installs both.
"""
import glob
import html
import json
import os
import subprocess

ROOT = os.path.join(os.path.dirname(__file__), "..")
COL = ["#2e9e5b", "#f2c230", "#f08a24", "#d63a2a"]
LV = ["સારું", "ધ્યાન રાખો", "સાવધાન", "ગંભીર"]
W, H = 1200, 675


def svg(spec, geo):
    x0, x1, y0, y1 = 68.1, 74.55, 20.05, 24.75
    import math
    k0 = math.cos(math.radians(22.6))
    mx, my, mw, mh = 30, 70, 640, 580                       # map box
    sc = min(mw / ((x1 - x0) * k0), mh / (y1 - y0))
    ox, oy = mx + (mw - (x1 - x0) * k0 * sc) / 2, my + (mh - (y1 - y0) * sc) / 2
    P = lambda lo, la: (ox + (lo - x0) * k0 * sc, oy + (y1 - la) * sc)
    order = [d["slug"] for d in geo["districts"]]
    lv = dict(zip(spec["slugs"], spec["levels"]))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<rect width="{W}" height="{H}" fill="#f3f6f3"/>',
           f'<rect x="700" y="0" width="{W-700}" height="{H}" fill="#1b5632"/>']
    labels = []
    for d in geo["districts"]:
        c = COL[lv.get(d["slug"], 0)]
        p = "".join("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in (P(*pt) for pt in ring)) + "Z" for ring in d["rings"])
        out.append(f'<path d="{p}" fill="{c}" stroke="#ffffff" stroke-width="1.6" stroke-linejoin="round"/>')
        if d.get("area", 1) >= 0.18 and spec.get("names", {}).get(d["slug"]):
            x, y = P(*d["label"])
            labels.append(f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-family="Hind Vadodara" font-size="15" font-weight="600" fill="#16231b" '
                          f'stroke="#ffffff" stroke-width="3" paint-order="stroke">{html.escape(spec["names"][d["slug"]])}</text>')
    out += labels
    # Right panel text
    T = lambda x, y, s, size, w=700, fill="#ffffff": out.append(
        f'<text x="{x}" y="{y}" font-size="{size}" font-family="Hind Vadodara" font-weight="{w}" fill="{fill}">{html.escape(s)}</text>')
    T(740, 110, spec["head"], 52)
    T(740, 160, spec["date"], 30, 500, "#e6f1e9")
    y = 240
    for line in spec["lines"][:4]:
        out.append(f'<circle cx="752" cy="{y-9}" r="6" fill="#e9b61b"/>')
        T(770, y, line, 26, 500)
        y += 52
    # Legend, two rows
    T(740, 488, spec.get("legend", ""), 22, 500, "#cfe3d5")
    for i, (c, n) in enumerate(zip(COL, LV)):
        lx, ly = 740 + (i % 2) * 200, 508 + (i // 2) * 40
        out.append(f'<rect x="{lx}" y="{ly}" width="24" height="24" rx="5" fill="{c}" stroke="#ffffff" stroke-width="1.5"/>')
        T(lx + 34, ly + 19, n, 20, 500)
    T(740, 635, "gujarathavaman.in", 30, 700, "#e9b61b")
    T(30, 45, "જિલ્લાવાર ચેતવણી · મોડેલની આગાહી", 22, 600, "#1b5632")
    out.append("</svg>")
    return "\n".join(out)


def main():
    geo = json.load(open(os.path.join(ROOT, "geo", "gujarat-districts.json"), encoding="utf-8"))
    tpl = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    import re
    dists = re.findall(r"\['([a-z-]+)','([^']+)','([^']+)',[\d.]+,[\d.]+,\d+,\d+\]", tpl)
    for f in glob.glob(os.path.join(ROOT, "news", "img", "*.spec.json")):
        spec = json.load(open(f, encoding="utf-8"))
        spec["slugs"] = [s for s, _, _ in dists]
        spec["names"] = {s: gu for s, _, gu in dists}
        src = f.replace(".spec.json", ".svg")
        png = f.replace(".spec.json", ".png")
        open(src, "w", encoding="utf-8").write(svg(spec, geo))
        r = subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), "-o", png, src])
        os.remove(src)
        if r.returncode == 0:
            os.remove(f)
            print("image", os.path.basename(png))
        else:
            print("rsvg failed for", f)


if __name__ == "__main__":
    main()
