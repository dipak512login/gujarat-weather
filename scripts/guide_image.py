"""Draw a picture for each guide article: news/img/<guide>.png (1200 x 675).

The picture carries the guide's headline in large Gujarati letters on the site's green, so
it works on the news list, on Google and in WhatsApp previews. It is saved in news/img,
the folder Pages CMS manages, and written into the guide's "image" field, so the editor
keeps it when the guide is saved. Existing pictures are left alone (use --force to redraw).
Needs rsvg-convert and the Hind Vadodara font.
Usage: python3 scripts/guide_image.py [--force]
"""
import glob
import html
import os
import re
import subprocess
import sys

import yaml

ROOT = os.path.join(os.path.dirname(__file__), "..")
W, H = 1200, 675
FONT = "Hind Vadodara"


def wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + ([cur] if cur else [])


def svg(title):
    lines = wrap(title, 24)
    if len(lines) > 4:
        lines = wrap(title, 30)[:4]
    size = 66 if len(lines) <= 3 else 56
    y0 = 330 - (len(lines) - 1) * size * 0.62
    rays = "".join(
        f'<line x1="{1040+86*c}" y1="{120+86*s}" x2="{1040+118*c}" y2="{120+118*s}" stroke="#e9b61b" stroke-width="12" stroke-linecap="round"/>'
        for c, s in [(1, 0), (0.71, 0.71), (0, 1), (-0.71, 0.71), (-1, 0), (-0.71, -0.71), (0, -1), (0.71, -0.71)])
    wheat = "".join(f'<ellipse cx="{1060+(-1)**j*16}" cy="{470+j*26}" rx="11" ry="22" fill="#e9b61b" transform="rotate({(-1)**j*28} {1060+(-1)**j*16} {470+j*26})"/>' for j in range(6))
    txt = "".join(f'<text x="70" y="{y0+j*size*1.25:.0f}" font-family="{FONT}" font-size="{size}" font-weight="700" fill="#ffffff">{html.escape(t)}</text>' for j, t in enumerate(lines))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="#1b5632"/><rect y="{H-14}" width="{W}" height="14" fill="#e9b61b"/>'
            f'<circle cx="1040" cy="120" r="62" fill="#e9b61b"/>{rays}'
            f'<line x1="1060" y1="450" x2="1060" y2="640" stroke="#e9b61b" stroke-width="8"/>{wheat}'
            f'<rect x="70" y="70" width="330" height="58" rx="29" fill="#e9b61b"/>'
            f'<text x="235" y="110" font-family="{FONT}" font-size="30" font-weight="700" fill="#16231b" text-anchor="middle">ખેડૂત માર્ગદર્શિકા</text>'
            f'{txt}<text x="70" y="{H-50}" font-family="{FONT}" font-size="34" font-weight="600" fill="#e9b61b">gujarathavaman.in</text></svg>')


def set_image(path, img):
    """Put image: <img> into the front matter, keeping the rest of the file exactly as it is."""
    src = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", src, re.S)
    head = m.group(1)
    if re.search(r"^image:.*$", head, re.M):
        head = re.sub(r"^image:.*$", f'image: "{img}"', head, count=1, flags=re.M)
    else:
        head += f'\nimage: "{img}"'
    open(path, "w", encoding="utf-8").write("---\n" + head + "\n---\n" + src[m.end():])


def main():
    force = "--force" in sys.argv
    os.makedirs(os.path.join(ROOT, "news", "img"), exist_ok=True)
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "content", "articles", "guide-*.md"))):
        name = os.path.basename(f)[:-3]
        meta = yaml.safe_load(re.match(r"---\n(.*?)\n---\n", open(f, encoding="utf-8").read(), re.S).group(1)) or {}
        png = os.path.join(ROOT, "news", "img", name + ".png")
        if force or not os.path.exists(png):
            subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), "-o", png], input=svg(str(meta.get("title", ""))).encode(), check=True)
            n += 1
        want = f"/news/img/{name}.png"
        if meta.get("image") != want:
            set_image(f, want)
    print(n, "guide pictures drawn")


if __name__ == "__main__":
    main()
