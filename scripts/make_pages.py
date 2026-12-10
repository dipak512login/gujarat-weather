"""Make one page per district (/<slug>/index.html) plus sitemap.xml and robots.txt.

Each page is the main dashboard with its own title, description and address, opened
on that district, so Google can list "Jamnagar weather" and similar searches.
The pages only change when index.html changes. Run after editing index.html.
"""
import html
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"


def main():
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    dists = re.findall(r"\['([a-z-]+)','([^']+)','([^']+)',[\d.]+,[\d.]+,\d+,\d+\]", src)
    assert len(dists) >= 33, len(dists)
    for slug, en, gu in dists:
        title = f"{gu} હવામાન આજે: વરસાદ, તાપમાન, ખેડૂત સલાહ | ગુજરાત હવામાન"
        desc = (f"{gu} જિલ્લાનું આજનું અને 7 દિવસનું હવામાન: વરસાદ, તાપમાન, પવન, ધુમ્મસ, "
                f"દવાના છંટકાવનો સમય અને ગુજરાતીમાં બોલતી ચેતવણી. દર 3 કલાકે અપડેટ. {en} weather forecast.")
        url = f"{SITE}{slug}/"
        p = src.replace('<meta charset="utf-8">',
                        f'<meta charset="utf-8">\n<base href="/">\n<meta name="gh-district" content="{slug}">', 1)
        p = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)}</title>", p, count=1)
        p = re.sub(r'<meta name="description" content="[^"]*">',
                   f'<meta name="description" content="{html.escape(desc)}">', p, count=1)
        p = p.replace('<link rel="canonical" href="https://gujarathavaman.in/">', f'<link rel="canonical" href="{url}">', 1)
        p = p.replace('<meta property="og:url" content="https://gujarathavaman.in/">', f'<meta property="og:url" content="{url}">', 1)
        p = re.sub(r'<meta property="og:title" content="[^"]*">',
                   f'<meta property="og:title" content="{html.escape(gu)} હવામાન આજે | ગુજરાત હવામાન">', p, count=1)
        p = re.sub(r'<meta property="og:description" content="[^"]*">',
                   f'<meta property="og:description" content="{html.escape(desc)}">', p, count=1)
        os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
        open(os.path.join(ROOT, slug, "index.html"), "w", encoding="utf-8").write(p)
    urls = [SITE] + [f"{SITE}{s}/" for s, _, _ in dists]
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc><changefreq>hourly</changefreq></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    print(f"{len(dists)} district pages, sitemap with {len(urls)} addresses")


if __name__ == "__main__":
    main()
