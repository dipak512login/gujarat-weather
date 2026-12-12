"""Draw one link-preview picture per district: icons/share/<slug>.png (1200 x 630).

Gujarat's map with the district highlighted, and the district name in Gujarati.
WhatsApp, Facebook and others show it when a district page or its crop-advice page
is shared. The pictures carry no forecast numbers, so they are made once; run this
again only after changing the design (needs rsvg-convert and the Hind Vadodara font).
"""
import html
import json
import math
import os
import re
import subprocess

ROOT = os.path.join(os.path.dirname(__file__), "..")
W, H = 1200, 630


def svg(geo, slug, name):
    x0, x1, y0, y1 = 68.1, 74.55, 20.05, 24.75
    k0 = math.cos(math.radians(22.6))
    mx, my, mw, mh = 24, 24, 600, 582
    sc = min(mw / ((x1 - x0) * k0), mh / (y1 - y0))
    ox, oy = mx + (mw - (x1 - x0) * k0 * sc) / 2, my + (mh - (y1 - y0) * sc) / 2
    P = lambda lo, la: (ox + (lo - x0) * k0 * sc, oy + (y1 - la) * sc)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<rect width="{W}" height="{H}" fill="#f3f6f3"/>', f'<rect x="650" width="{W-650}" height="{H}" fill="#1b5632"/>']
    hi = None
    for d in geo["districts"]:
        p = "".join("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in (P(*pt) for pt in ring)) + "Z" for ring in d["rings"])
        if d["slug"] == slug:
            hi = p
        else:
            out.append(f'<path d="{p}" fill="#cfe3d3" stroke="#ffffff" stroke-width="1.5" stroke-linejoin="round"/>')
    if hi:
        out.append(f'<path d="{hi}" fill="#e9b61b" stroke="#1b5632" stroke-width="3" stroke-linejoin="round"/>')
    fs = 78 if len(name) <= 8 else 64 if len(name) <= 12 else 52
    t = lambda x, y, s, w, c, txt: f'<text x="{x}" y="{y}" font-family="Hind Vadodara" font-size="{s}" font-weight="{w}" fill="{c}">{html.escape(txt)}</text>'
    out += [t(700, 120, 34, 600, "#cfe3d3", "ગુજરાત હવામાન"),
            t(700, 250, fs, 700, "#ffffff", name),
            t(700, 330, 38, 600, "#e9b61b", "હવામાન અને પાક સલાહ"),
            t(700, 390, 28, 500, "#ffffff", "આગામી 7 દિવસ · ખેડૂતો માટે"),
            t(700, 432, 28, 500, "#ffffff", "ગુજરાતીમાં વાંચો અને સાંભળો"),
            f'<rect x="700" y="500" width="430" height="64" rx="32" fill="#e9b61b"/>',
            f'<text x="915" y="543" text-anchor="middle" font-family="Hind Vadodara" font-size="32" font-weight="700" fill="#16231b">gujarathavaman.in</text>',
            "</svg>"]
    return "\n".join(out)


def main():
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    dists = re.findall(r"\['([a-z-]+)','([^']+)','([^']+)',[\d.]+,[\d.]+,\d+,\d+\]", src)
    geo = json.load(open(os.path.join(ROOT, "geo", "gujarat-districts.json"), encoding="utf-8"))
    os.makedirs(os.path.join(ROOT, "icons", "share"), exist_ok=True)
    for slug, _, gu in dists:
        out = os.path.join(ROOT, "icons", "share", slug + ".png")
        subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), "-o", out], input=svg(geo, slug, gu).encode(), check=True)
    print(len(dists), "pictures")


if __name__ == "__main__":
    main()
