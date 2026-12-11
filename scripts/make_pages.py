"""Build the site's HTML pages from template.html and the latest forecast.

Writes:
  index.html             home page (opens on the visitor's last district)
  <slug>/index.html      one page per district, e.g. /jamnagar/, with its own title,
                         description and address
  sitemap.xml, robots.txt

Each page gets the current temperature, sky and today's high/low written straight
into the HTML (the page's script then keeps them live), plus structured data
(JSON-LD), so Google can read the essentials without running JavaScript.
Runs in the workflow after every forecast update; run it locally after editing
template.html.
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
PUBLISHER = {"@type": "Person", "name": "Bhini ‘Farmer’", "url": SITE + "about/"}
DEFAULT = 10  # same default district as the page script


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def main():
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    dists = re.findall(r"\['([a-z-]+)','([^']+)','([^']+)',([\d.]+),([\d.]+),\d+,\d+\]", src)
    assert len(dists) >= 33, len(dists)
    wc = dict((int(k), v) for k, v in re.findall(r"(\d+):'([^']*)'", re.search(r"wc:\{([^}]*)\}", src).group(1)))

    try:
        S = json.load(open(os.path.join(ROOT, "data", "summary.json"), encoding="utf-8"))
        data = {d["slug"]: d for d in S.get("data", []) if "slug" in d} or dict(zip([d[0] for d in dists], S["data"]))
        updated = datetime.fromisoformat(S["fetched_at"]).astimezone(IST)
    except Exception as e:  # noqa: BLE001  (pages still build without numbers)
        print("no forecast data:", e)
        data, updated = {}, datetime.now(IST)
    mod = updated.isoformat(timespec="seconds")

    def hero(p, k):
        slug, en, gu = dists[k][:3]
        p = p.replace("{{D}}", gu)
        try:  # today's alerts as plain text (the page's script replaces them with the full cards)
            al = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]["alert"]["items"]
        except Exception:  # noqa: BLE001
            al = []
        acts = "".join(f'<div class="act"><b>{html.escape(x["title_gu"])}</b><p>{html.escape(x["advice_gu"])}</p></div>' for x in al[:4]) \
            or f'<div class="act"><b>{html.escape(gu)}માં આજે હવામાનની કોઈ ખાસ ચિંતા નથી.</b></div>'
        p = p.replace("<!--ACTS-->", acts, 1)
        d = data.get(slug)
        p = p.replace('<h1 id="place"></h1>', f'<h1 id="place">{html.escape(gu)}</h1>', 1)
        if not d:
            return p
        c, dl = d.get("current", {}), d.get("daily", {})
        r = lambda v: "—" if v is None else str(round(v))
        try:
            hi, lo = dl["temperature_2m_max"][0], dl["temperature_2m_min"][0]
        except (KeyError, IndexError):
            hi = lo = None
        p = p.replace('id="nowT">—<', f'id="nowT">{r(c.get("temperature_2m"))}°<', 1)
        sky = wc.get(c.get("weather_code"), "")
        p = p.replace('<p id="nowTxt"></p>',
                      f'<p id="nowTxt">{html.escape(sky)} · અનુભવાતું {r(c.get("apparent_temperature"))}°</p>', 1)
        p = p.replace('<p id="nowHL" class="num"></p>',
                      f'<p id="nowHL" class="num">આજે મહત્તમ {r(hi)}° · લઘુતમ {r(lo)}°</p>', 1)
        return p

    website = {"@context": "https://schema.org", "@type": "WebSite", "name": "ગુજરાત હવામાન",
               "alternateName": "Gujarat Havaman", "url": SITE, "inLanguage": "gu",
               "description": "ગુજરાતના દરેક જિલ્લા માટે હવામાન, ખેડૂત સલાહ અને ગુજરાતીમાં બોલતી ચેતવણી.",
               "publisher": PUBLISHER}

    arts = news.build(dists)
    news.build_yojana(arts)
    news.redirect("yojana", "government-schemes")
    def latest_box(items, head):
        """Small article cards under the bulletin: newest overall on the home page,
        this district's newest on a district page."""
        if not items:
            return ""
        cards = "".join(f'<a class="latest" href="/news/{x["id"]}/"><img src="{html.escape(str(x.get("image", "")))}" alt="" loading="lazy">'
                        f'<span><small>📰 {head}</small><b>{html.escape(x["title"])}</b></span></a>' for x in items)
        return ('<h3 style="margin:0 0 4px">📰 તાજા હવામાન સમાચાર</h3>' + cards +
                '<p style="margin:8px 0 18px"><a href="/news/">બધા લેખ →</a></p>')

    WD = ["સોમ", "મંગળ", "બુધ", "ગુરુ", "શુક્ર", "શનિ", "રવિ"]
    MONS = ["જાન્યુ", "ફેબ્રુ", "માર્ચ", "એપ્રિ", "મે", "જૂન", "જુલા", "ઑગ", "સપ્ટે", "ઑક્ટો", "નવે", "ડિસે"]
    dist_links = ('<h3 style="margin:0">જિલ્લાવાર હવામાન</h3><ul class="dlinks">'
                  + "".join(f'<li><a href="/{s_}/">{html.escape(g_)}</a></li>' for s_, _, g_, *_ in sorted(dists, key=lambda d: d[2]))
                  + '</ul><p style="margin:0 0 6px"><a href="/news/">📰 હવામાન લેખ</a> · <a href="/government-schemes/">🏛️ સરકારી યોજનાઓ</a> · '
                    '<a href="/world/">🌍 દુનિયાની ચેતવણીઓ</a> · <a href="/about/">ℹ️ આ વેબસાઇટ વિશે</a> · <a href="/about/#privacy">ગોપનીયતા</a></p>')
    src = src.replace("<!--DISTLINKS-->", dist_links, 1)

    def week(slug):
        """Seven days as plain text for the page HTML (the script redraws them as cards)."""
        try:
            dd = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]["daily"]
        except Exception:  # noqa: BLE001
            return ""
        out = []
        for x in dd:
            d = datetime.fromisoformat(x["date"])
            out.append(f'<div class="wd"><b>{WD[d.weekday()]} {d.day} {MONS[d.month-1]}</b> '
                       f'{round(x["min_c"])}° / {round(x["max_c"])}° · વરસાદ {x["rain_chance_pct"] or 0}%'
                       f'{" · " + html.escape(x["sky_gu"]) if x.get("sky_gu") else ""}</div>')
        return "".join(out)

    # Home page
    home = hero(src, DEFAULT).replace("<!--WEEK-->", week(dists[DEFAULT][0]), 1).replace("<!--JSONLD-->", ld(website), 1).replace("<!--LATEST-->", latest_box(arts[:1], "તાજો લેખ"), 1)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(home)

    hq = json.load(open(os.path.join(ROOT, "scripts", "hq.json"), encoding="utf-8"))
    for k, (slug, en, gu, lat, lon) in enumerate(dists):
        h = hq.get(slug)
        name = f"{gu} ({h['gu']})" if h else gu
        title = f"{name} હવામાન આજે: વરસાદ, તાપમાન, ખેડૂત સલાહ | ગુજરાત હવામાન"
        hq_gu = f" ({h['gu']})" if h else ""
        hq_en = f" ({h['en']})" if h else ""
        desc = (f"{gu} જિલ્લા{hq_gu}નું આજનું અને 7 દિવસનું હવામાન: વરસાદ, તાપમાન, પવન, ધુમ્મસ, "
                f"દવાના છંટકાવનો સમય અને ગુજરાતીમાં બોલતી ચેતવણી. દર 3 કલાકે અપડેટ. {en}{hq_en} weather forecast.")
        url = f"{SITE}{slug}/"
        page = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url,
                "inLanguage": "gu", "description": desc, "dateModified": mod, "publisher": PUBLISHER,
                "isPartOf": {"@type": "WebSite", "name": "ગુજરાત હવામાન", "url": SITE},
                "about": {"@type": "AdministrativeArea", "name": f"{gu} જિલ્લો", "alternateName": [f"{en} district"] + ([h["en"], h["gu"]] if h else []),
                          "containedInPlace": {"@type": "State", "name": "ગુજરાત"},
                          "geo": {"@type": "GeoCoordinates", "latitude": float(lat), "longitude": float(lon)}}}
        crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": f"{name} હવામાન", "item": url}]}
        p = src.replace('<meta charset="utf-8">',
                        f'<meta charset="utf-8">\n<base href="/">\n<meta name="gh-district" content="{slug}">', 1)
        p = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)}</title>", p, count=1)
        p = re.sub(r'<meta name="description" content="[^"]*">',
                   f'<meta name="description" content="{html.escape(desc)}">', p, count=1)
        p = p.replace('<link rel="canonical" href="https://gujarathavaman.in/">', f'<link rel="canonical" href="{url}">', 1)
        p = p.replace('<meta property="og:url" content="https://gujarathavaman.in/">', f'<meta property="og:url" content="{url}">', 1)
        p = re.sub(r'<meta property="og:title" content="[^"]*">',
                   f'<meta property="og:title" content="{html.escape(name)} હવામાન આજે | ગુજરાત હવામાન">', p, count=1)
        p = re.sub(r'<meta property="og:description" content="[^"]*">',
                   f'<meta property="og:description" content="{html.escape(desc)}">', p, count=1)
        p = p.replace("<!--JSONLD-->", ld(page) + "\n" + ld(crumbs), 1)
        p = hero(p, k).replace("<!--WEEK-->", week(slug), 1)
        mine = [x for x in arts if any(d[0] == slug for d in x.get("districts", []))][:3]
        p = p.replace("<!--LATEST-->", latest_box(mine, f"{gu}ના તાજા લેખ") if mine else latest_box(arts[:1], "તાજો લેખ"), 1)
        os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
        open(os.path.join(ROOT, slug, "index.html"), "w", encoding="utf-8").write(p)

    w = src.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/">\n<meta name="gh-page" content="world">', 1)
    w = re.sub(r"<title>.*?</title>", "<title>દુનિયામાં ગંભીર હવામાન ચેતવણીઓ | ગુજરાત હવામાન</title>", w, count=1)
    w = w.replace('<meta name="robots" content="max-image-preview:large">', '<meta name="robots" content="noindex, follow">', 1)
    w = w.replace('<link rel="canonical" href="https://gujarathavaman.in/">', f'<link rel="canonical" href="{SITE}world/">', 1)
    for ph in ("<!--LATEST-->", "<!--WEEK-->", "<!--ACTS-->", "<!--JSONLD-->"):
        w = w.replace(ph, "")
    os.makedirs(os.path.join(ROOT, "world"), exist_ok=True)
    open(os.path.join(ROOT, "world", "index.html"), "w", encoding="utf-8").write(w.replace("{{D}}", "ગુજરાત"))

    day = updated.date().isoformat()
    urls = [SITE] + [f"{SITE}{s}/" for s, *_ in dists]
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc><lastmod>{mod}</lastmod><changefreq>hourly</changefreq></url>\n" for u in urls)
        + "".join(f"  <url><loc>{SITE}news/{a['id']}/</loc><lastmod>{a['published_at']}</lastmod></url>\n" for a in arts)
        + f"  <url><loc>{SITE}government-schemes/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n"
        + "".join(f"  <url><loc>{SITE}news/tag/{t}/</loc><lastmod>{mod}</lastmod></url>\n" for t in sorted({t[0] for x in arts for t in x.get('topics', [])}))
        + f"  <url><loc>{SITE}news/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n"
        + f"  <url><loc>{SITE}about/</loc><lastmod>2026-12-11</lastmod><changefreq>monthly</changefreq></url>\n</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\nSitemap: {SITE}news-sitemap.xml\n")
    print(f"home + {len(dists)} district pages, data {'yes' if data else 'no'}, updated {mod} ({day})")


if __name__ == "__main__":
    main()
