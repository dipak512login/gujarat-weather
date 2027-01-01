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
import glob
import html
import json
import os
import time
import re
from datetime import datetime, timedelta, timezone

import crop_page
import pak_havaman
import pashu_page
import panchang
import panchang_page
import tomorrow_page
import sitebar
import trust_pages
import mandi_page
import tools_pages
import subsidy_page
import calendar_page
import bagayat_page
import borewell_page
import khedut_news
import kesar_page
import monsoon_page
import vartaro_page
import taluka_page
import news

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
IST = timezone(timedelta(hours=5, minutes=30))
PUBLISHER = {"@type": "Person", "name": "Bhini ‘Farmer’", "url": SITE + "about/"}
import math as _m


def rng12(a, b):
    """12-hour range like the page: 3–4 PM, 11 AM–1 PM."""
    def c(t):
        h = int(t[11:13])
        return h % 12 or 12, ('AM' if h < 12 else 'PM')
    (h1, p1), (h2, p2) = c(a), c(b)
    if (h1, p1) == (h2, p2):
        return f"{h1} {p1}"
    return f"{h1}–{h2} {p2}" if p1 == p2 else f"{h1} {p1}–{h2} {p2}"


def round(v, n=None):  # noqa: A001  half-up, the same as the page script's Math.round (Python rounds 14.5 to 14)
    if n is None:
        return int(_m.floor(v + 0.5))
    f = 10 ** n
    return _m.floor(v * f + 0.5) / f


DEFAULT = 10  # same default district as the page script


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


SITEMAP_GROUPS = [  # (file part, test on the path) — first match wins
    ("bajar-bhav", lambda p: p.startswith("bajar-bhav/")),
    ("samachar", lambda p: p.startswith("news/") or p.startswith("khedut-samachar/")),
    ("kheti", lambda p: p.split("/")[0] in ("crop-advice", "pashupalan", "pak-havaman", "kesar-keri", "bagayat", "vavetar-calendar", "borewell")),
    ("panchang", lambda p: p.startswith("panchang/")),
    ("jilla", lambda p: p.count("/") == 1 and p.rstrip("/") in DISTRICT_SLUGS),
    ("taluka", lambda p: p.count("/") == 2 and p.split("/")[0] in DISTRICT_SLUGS),
]
DISTRICT_SLUGS = set()


def split_sitemap():
    """sitemap.xml (one list) -> sitemap.xml as an index of sitemap-<group>.xml, so Search Console shows each group."""
    import xml.etree.ElementTree as ET
    path = os.path.join(ROOT, "sitemap.xml")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    root = ET.parse(path).getroot()
    seen, groups = set(), {}
    for u in root.findall("s:url", ns):
        loc = u.findtext("s:loc", default="", namespaces=ns).strip()
        if not loc or loc in seen:
            continue
        seen.add(loc)
        rel = loc.replace(SITE, "", 1)
        g = next((name for name, test in SITEMAP_GROUPS if test(rel)), "mukhya")
        groups.setdefault(g, []).append((loc, u.findtext("s:lastmod", default="", namespaces=ns), u.findtext("s:changefreq", default="", namespaces=ns)))
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for old in os.listdir(ROOT):
        if old.startswith("sitemap-") and old.endswith(".xml"):
            os.remove(os.path.join(ROOT, old))
    idx = []
    for g in sorted(groups):
        rows = groups[g]
        open(os.path.join(ROOT, f"sitemap-{g}.xml"), "w", encoding="utf-8").write(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{html.escape(l)}</loc>" + (f"<lastmod>{m}</lastmod>" if m else "") + (f"<changefreq>{c}</changefreq>" if c else "") + "</url>\n"
                      for l, m, c in rows) + "</urlset>\n")
        last = max((m for _, m, _ in rows if m), default="") or now
        idx.append(f"  <sitemap><loc>{SITE}sitemap-{g}.xml</loc><lastmod>{last}</lastmod></sitemap>\n")
    open(path, "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                            + "".join(idx) + "</sitemapindex>\n")
    print("sitemap groups:", {g: len(v) for g, v in groups.items()})


RETIRE = {"bajar-bhav": "bajar-bhav/", "crop-advice": "crop-advice/", "khedut-samachar": "khedut-samachar/", "pak-havaman": "pak-havaman/"}
GONE = ["khedut-samachar/2026-12-28-ikhedut-deadline", "khedut-samachar/2026-12-28-cold-wave-crop", "khedut-samachar/2026-12-28-groundnut-msp"]


def moved_page(to):
    u = SITE + to
    return ('<!doctype html><html lang="gu"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
            f'<link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0;url=/{to}"><title>ગુજરાત હવામાન</title></head>'
            f'<body><p>આ પાનું હવે નથી. <a href="/{to}">અહીં જુઓ</a>.</p><script>location.replace("/{to}")</script></body></html>')


def retire_stale(t0):
    """A page that this build did not write again (a yard or crop that stopped reporting, a removed story) becomes a
    redirect to its section, so old links and Google never meet a 404 or an old price."""
    n = 0
    for sec, to in RETIRE.items():
        base = os.path.join(ROOT, sec)
        top = os.path.join(base, "index.html")
        if not os.path.exists(top) or os.path.getmtime(top) < t0:
            continue  # this section was not built this time (data missing?): leave its pages alone
        for dp, _, fs in os.walk(base):
            if dp == base or "index.html" not in fs:
                continue
            f = os.path.join(dp, "index.html")
            if os.path.getmtime(f) < t0:
                txt = open(f, encoding="utf-8").read(400)
                if 'http-equiv="refresh"' not in txt:
                    open(f, "w", encoding="utf-8").write(moved_page(to)); n += 1
    for g in GONE:
        f = os.path.join(ROOT, g, "index.html")
        if not os.path.exists(f):
            os.makedirs(os.path.dirname(f), exist_ok=True)
            open(f, "w", encoding="utf-8").write(moved_page(g.split("/")[0] + "/")); n += 1
    print("retired pages:", n)


def main():
    T0 = time.time() - 5
    src = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()

    # The page script (about 220 KB) is the same on the home page and all district pages: serve it once as
    # /js/app-<hash>.js, so a phone downloads it once and not again on every district page. The name changes
    # with the content, so a new build is never served from an old copy.
    js_done = {}

    def ext_js(page):
        m = re.search(r"<script>(\n\{\n// ---- Districts.*?)</script>", page, re.S)
        if not m:
            return page
        code = m.group(1)
        name = js_done.get(code)
        if not name:
            import hashlib
            name = "app-" + hashlib.sha1(code.encode("utf-8")).hexdigest()[:10] + ".js"
            os.makedirs(os.path.join(ROOT, "js"), exist_ok=True)
            # Keep older copies for 3 days: a phone or the CDN may still hold a page that names the old file,
            # and without it that page shows no live forecast. keep.json records when each name was first made.
            kp = os.path.join(ROOT, "js", "keep.json")
            try:
                keep = json.load(open(kp, encoding="utf-8"))
            except Exception:  # noqa: BLE001
                keep = {}
            now = time.time()
            keep.setdefault(name, now)
            for old in glob.glob(os.path.join(ROOT, "js", "app-*.js")):
                b = os.path.basename(old)
                keep.setdefault(b, now)
                if b != name and b not in js_done.values() and now - keep[b] > 3 * 86400:
                    os.remove(old)
                    keep.pop(b, None)
            keep = {k: v for k, v in keep.items() if os.path.exists(os.path.join(ROOT, "js", k)) or k == name}
            json.dump(keep, open(kp, "w", encoding="utf-8"))
            open(os.path.join(ROOT, "js", name), "w", encoding="utf-8").write(code)
            js_done[code] = name
        return page[:m.start()] + f'<script src="/js/{name}"></script>' + page[m.end():]
    bb = sitebar.bottom('<button id="langBtn" type="button">' + sitebar.ic("english") + 'English</button><button id="installBtn" type="button" hidden>' + sitebar.ic("app") + 'એપ</button>')
    for href, idn in (("/crop-advice/", "cropBtn"), ("/pashupalan/", "pashuBtn"), ("/panchang/", "panchBtn"), ("/government-schemes/", "yojBtn"), ("/news/", "newsBtn"), ("/about/", "aboutBtn")):
        bb = bb.replace(f'<a href="{href}"><img', f'<a id="{idn}" href="{href}"><img', 1)
    src = src.replace("/*SBCSS*/", sitebar.CSS, 1).replace("<!--SBQUICK-->", sitebar.QUICK, 1).replace("<!--SBBOTTOM-->", bb + sitebar.BAR_JS, 1)
    src = src.replace("<!--SITEFOOT-->", sitebar.FOOTER, 1).replace("/*SITEFOOTCSS*/", sitebar.FOOT_CSS, 1)
    src = src.replace("/*MANDIY*/{}", json.dumps(mandi_page.yards_by_district(), ensure_ascii=False), 1)
    from crop_guide import G as CROP_GUIDE  # month-by-month crop stages, shared with /crop-advice/
    src = src.replace("/*@GUIDE*/{}", json.dumps(CROP_GUIDE, ensure_ascii=False, separators=(",", ":")), 1)
    dists = re.findall(r"\['([a-z-]+)','([^']+)','([^']+)',([\d.]+),([\d.]+),\d+,\d+\]", src)
    src = src.replace("/*BUILT*/''", json.dumps(dists[DEFAULT][0]), 1)  # default district the home page is built with
    assert len(dists) >= 33, len(dists)
    DISTRICT_SLUGS.update(d[0] for d in dists)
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
        sm, links = taluka_page.picker(slug, gu)
        p = p.replace("<!--TLKSUM-->", html.escape(sm), 1).replace("<!--TLKLINKS-->", links, 1).replace("/*TLK*/{}", json.dumps(taluka_page.index(), ensure_ascii=False, separators=(",", ":")), 1)
        try:  # today's alerts as plain text (the page's script replaces them with the full cards)
            al = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]["alert"]["items"]
        except Exception:  # noqa: BLE001
            al = []
        acts = "".join(f'<div class="act"><b>{html.escape(x["title_gu"])}</b><p>{html.escape(x["advice_gu"])}</p></div>' for x in al[:4]) \
            or f'<div class="act"><b>{html.escape(gu)}માં આજે હવામાનની કોઈ ખાસ ચિંતા નથી.</b></div>'
        p = p.replace("<!--ACTS-->", acts, 1)
        # the top bulletin as page text (the script redraws it with the tiles and buttons in the same box)
        rows = "".join(f'<li style="--s:#f2c230"><i>•</i><div><b>{html.escape(x["title_gu"])}</b><span>{html.escape(x["advice_gu"])}</span></div></li>' for x in al[:4])
        bs = (f'<div class="bh"><b>📢 {html.escape(gu)}નું આજનું બુલેટિન</b></div><div class="bg"></div>'
              + (f'<p class="fl">👨‍🌾 આજે શું કરવું</p><ul class="ar">{rows}</ul>' if rows else f'<p class="fl">✅ {html.escape(gu)}માં આજે હવામાનની કોઈ ખાસ ચિંતા નથી.</p>')
              + '<div class="say" style="min-height:108px"></div>')
        p = p.replace("<!--BULSTATIC-->", bs, 1)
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
    # GitHub Pages serves /404.html for any missing address: a Gujarati page with the main links, not GitHub's
    nf = news.page("પાનું મળ્યું નથી | ગુજરાત હવામાન", "આ સરનામે કોઈ પાનું નથી.", news.SITE + "404.html",
                   '<meta name="robots" content="noindex">',
                   '<h1>😕 આ પાનું મળ્યું નથી</h1><p>સરનામું બદલાયું હોય કે ખોટું લખાયું હોય. નીચેથી જે જોઈએ તે પસંદ કરો.</p>'
                   '<div class="btns"><a class="btn home" href="/">આજનું હવામાન</a> <a class="btn home" href="/aavtikal-nu-havaman/">આવતીકાલનું હવામાન</a> '
                   '<a class="btn home" href="/bajar-bhav/">બજારભાવ</a> <a class="btn home" href="/khedut-subsidy/">ખેડૂત સબસિડી</a></div>'
                   '<h2>જિલ્લાનું હવામાન</h2><ul class="dl">' + "".join(f'<li><a href="/{d[0]}/">{d[2]}</a></li>' for d in dists) + '</ul>')
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(nf)
    crop_page.build(arts, dists)
    pashu_page.build(arts, dists)
    try:
        panchang.build()
    except Exception as ex:  # keep the old panchang.json rather than fail the whole build
        print('panchang:', ex)
    panchang_page.build(dists)
    tomorrow_page.build(dists)
    trust_pages.build()
    mandi_urls = mandi_page.build(dists) + tools_pages.build() + subsidy_page.build() + calendar_page.build(dists) + bagayat_page.build(dists) + borewell_page.build(dists) + khedut_news.build(dists) + kesar_page.build(dists) + pak_havaman.build(dists)
    monsoon_page.build()
    try:
        vartaro_page.build()
    except Exception as ex:  # a folk-signs page must never stop the forecast build
        print('vartaro:', ex)
    print("taluka pages:", taluka_page.build(dists))
    news.redirect("yojana", "government-schemes")
    def latest_box(items, head):
        """Small article cards under the bulletin: newest overall on the home page,
        this district's newest on a district page."""
        if not items:
            return ""
        cards = "".join(f'<a class="latest" href="/news/{x["id"]}/"><img src="{html.escape(news.thumb(x.get("image", "")))}" width="480" height="270" alt="" loading="lazy" decoding="async">'
                        f'<span><b>{html.escape(x["title"])}</b></span></a>' for x in items)
        return (f'<div class="pdonly"><h3 style="margin:0 0 4px">📰 {head}</h3>' + cards +
                '<p style="margin:8px 0 18px"><a href="/news/">બધા લેખ →</a></p></div>')

    WD = ["સોમ", "મંગળ", "બુધ", "ગુરુ", "શુક્ર", "શનિ", "રવિ"]
    MONS = ["જાન્યુ", "ફેબ્રુ", "માર્ચ", "એપ્રિ", "મે", "જૂન", "જુલા", "ઑગ", "સપ્ટે", "ઑક્ટો", "નવે", "ડિસે"]
    # districts by region (compact chips; the current district is highlighted by the page script)
    from common import REGIONS as REG
    gn = {s_: g_ for s_, _, g_, *_ in dists}
    assert sorted(x for _, r in REG for x in r) == sorted(gn), "every district in exactly one region"
    dist_links = ('<h3 style="margin:0">📍 જિલ્લાવાર હવામાન</h3><div class="dreg">'
                  + "".join(f'<div><h4>{rg}</h4><ul class="dlinks">' + "".join(f'<li><a href="/{x}/">{html.escape(gn[x])}</a></li>' for x in sorted(r, key=lambda z: gn[z])) + '</ul></div>'
                            for rg, r in REG)
                  + '</div><p style="margin:0 0 6px;font-size:14px"><a href="/about/">ℹ️ આ વેબસાઇટ વિશે</a> · <a href="/about/#privacy">ગોપનીયતા</a></p>')
    src = src.replace("<!--DISTLINKS-->", dist_links, 1)
    # cross-link buttons: two rows of four through the page, and the remaining tiles near the end
    LK = {"bhav": ("/bajar-bhav/", "bhav", "બજારભાવ", "આજના યાર્ડ ભાવ", "Market prices", "Today's yard rates", "#e8f3ea", ""),
          "monsoon": ("/chomasu-2027/", "monsoon", "ચોમાસું 2027", "અલ નીનો અને સંકેત", "Monsoon 2027", "El Niño signals", "#e3eefb", ""),
          "samachar": ("/khedut-samachar/", "samachar", "ખેડૂત સમાચાર", "આજના સમાચાર", "Farm news", "Today's news", "#e9eef8", ""),
          "vartaro": ("/desi-vartaro/", "vartaro", "દેશી વરતારો", "કાતરા કેલ્ક્યુલેટર", "Desi vartaro", "Folk rain signs", "#fdeee4", "નવું"),
          "crop": ("/crop-advice/", "crop", "પાક સલાહ", "3 દિવસની સલાહ", "Crop advice", "3-day advice", "#fff4d6", ""),
          "sowing": ("/vavetar-calendar/", "sowing", "વાવેતર કેલેન્ડર", "શું, ક્યારે વાવવું", "Sowing calendar", "What to sow when", "#e6f4e6", ""),
          "subsidy": ("/khedut-subsidy/", "subsidy", "ખેડૂત સબસિડી", "આઇ-ખેડૂત સહાય", "Farmer subsidy", "iKhedut schemes", "#fff1d9", ""),
          "pashu": ("/pashupalan/", "pashu", "પશુપાલન", "ગાય-ભેંસ સંભાળ", "Livestock", "Cattle care", "#eef3e2", ""),
          "kesar": ("/kesar-keri/", "kesar", "કેસર કેરી", "તાલાલા ભાવ", "Kesar mango", "Talala prices", "#fff0de", ""),
          "panchang": ("/panchang/", "panchang", "પંચાંગ", "તિથિ, ચોઘડિયું", "Panchang", "Tithi, choghadiya", "#fbe7ef", ""),
          "borewell": ("/borewell/", "borewell", "બોરવેલ", "ભૂગર્ભ જળ", "Borewell", "Groundwater", "#e2f2f6", ""),
          "helpline": ("/helpline/", "helpline", "હેલ્પલાઇન", "જરૂરી નંબર", "Helpline", "Useful numbers", "#fde8e6", ""),
          "articles": ("/news/", "articles", "હવામાન લેખ", "ખેતી માર્ગદર્શન", "Weather articles", "Farm guides", "#e0eaf8", ""),
          "yojana": ("/government-schemes/", "yojana", "સરકારી યોજના", "જાહેરાતો", "Govt schemes", "Announcements", "#d9e8f6", "")}
    row = lambda ks: "".join(f'<a href="{u}" style="--c:{c}">' + (f'<span class="nw">{n}</span>' if n else "") + f'{sitebar.ic(i, 34)}<b>{g}</b></a>'
                             for u, i, g, gs, en, es, c, n in (LK[k] for k in ks))
    src = src.replace("<!--XROW1-->", row(["bhav", "monsoon", "samachar", "vartaro"]), 1)
    src = src.replace("<!--XROW2-->", row(["crop", "sowing", "subsidy", "pashu"]), 1)
    xl = "".join(f'<a href="{u}" style="--c:{c}" data-gu="{g}" data-gs="{gs}" data-en="{en}" data-es="{es}">'
                 + (f'<span class="nw">{n}</span>' if n else "") + f'{sitebar.ic(i, 44)}<b>{g}</b><small>{gs}</small></a>'
                 for u, i, g, gs, en, es, c, n in (LK[k] for k in ["kesar", "panchang", "borewell", "helpline", "articles", "yojana"]))
    src = src.replace("<!--XLINKS-->", xl, 1)
    # small 'monsoon 2027' box between the tile groups, from the monsoon page's own file
    try:
        M = json.load(open(os.path.join(ROOT, "content", "monsoon2027.json"), encoding="utf-8"))
        GM = ["જાન્યુ.", "ફેબ્રુ.", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટે.", "ઑક્ટો.", "નવે.", "ડિસે."]
        dd = lambda iso: f"{int(iso[8:10])} {GM[int(iso[5:7]) - 1]}"
        sm = M.get("summary") or []
        pick = [x for i, x in enumerate(sm) if i != 1][:3]
        pr = next((r for r in (M.get("probs") or {}).get("rows", []) if "જુલાઈ" in r["season"]), None)
        prl = (f'<p class="pb">📊 <b>{html.escape(pr["season"])}</b>: લા નીના {pr["la"]}% · ન્યૂટ્રલ {pr["n"]}% · અલ નીનો {pr["el"]}% '
               f'<small style="display:inline;color:#4d6782">({html.escape(M["probs"]["source"])})</small></p>') if pr else ""
        mt = (f'<a class="mt2" href="/chomasu-2027/"><span>'
              f'<b>{html.escape(M["meter"]["label"])}</b><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in pick)}</ul>{prl}'
              f'<span class="go">ચોમાસું 2027: પૂરી માહિતી →</span></span></a>')
        msub = (f'છેલ્લું વિશ્લેષણ: {dd(M["analysis_date"])}' + (f' · આગળનું અપડેટ: {dd(M["next_big_update"])}' if M.get("next_big_update") else "")
                + " · સ્ત્રોત: NOAA, IMD")
    except Exception:  # noqa: BLE001
        mt, msub = "", "ચોમાસાની આગાહી"
    src = src.replace("<!--MONTEASER-->", mt, 1).replace("<!--MONSUB-->", msub, 1)


    def qa(slug, gu, en):
        """Short questions and direct answers (Gujarati, with English words), as people search them."""
        try:
            dd = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]["daily"]
        except Exception:  # noqa: BLE001
            return ""
        if len(dd) < 2:
            return ""
        t, tm = dd[0], dd[1]
        rp = lambda x: x.get("rain_chance_pct") or 0
        rain_ans = lambda x: ("હા, વરસાદની શક્યતા " if rp(x) >= 50 else "થોડી શક્યતા છે: " if rp(x) >= 20 else "ના, વરસાદની શક્યતા નથી (") + f'{rp(x)}%' + (")" if rp(x) < 20 else " છે")
        sky = lambda x: (x.get("sky_gu") or "").strip()
        wet = [x for x in dd[:7] if rp(x) >= 40]
        days = lambda x: f'{WD[datetime.fromisoformat(x["date"]).weekday()]} {datetime.fromisoformat(x["date"]).day} {MONS[datetime.fromisoformat(x["date"]).month-1]}'
        Q = [(f"આજે {gu}માં વરસાદ પડશે?", rain_ans(t) + "."),
             (f"આજે {gu}માં તાપમાન કેટલું રહેશે?",
              f'સવારે આશરે {round(t["min_c"])}° અને બપોરે {round(t["max_c"])}° સુધી' + (f"; {sky(t)}." if sky(t) else ".")),
             (f"આવતીકાલે {gu}નું હવામાન કેવું રહેશે?",
              (f"{sky(tm)}; " if sky(tm) else "") + f'તાપમાન {round(tm["min_c"])}° થી {round(tm["max_c"])}°, વરસાદની શક્યતા {rp(tm)}%.'),
             (f"આ અઠવાડિયે {gu}માં વરસાદ આવશે?",
              ("હા, " + ", ".join(days(x) + f" ({rp(x)}%)" for x in wet) + " વરસાદની શક્યતા છે.") if wet else "ના, આગામી 7 દિવસમાં વરસાદની મોટી શક્યતા નથી.")]
        try:
            kx = [d[0] for d in dists].index(slug)
            xx, _ = ext_of(kx)
        except ValueError:
            xx = None
        if xx and xx.get("time") and len(xx["time"]) >= 15:
            pr = xx.get("precipitation_probability_max") or [0] * 16
            wet15 = [i for i in range(7, 15) if (pr[i] or 0) >= 40]
            lo, hi = round(min(xx["temperature_2m_min"][:15])), round(max(xx["temperature_2m_max"][:15]))
            Q.append((f"આગામી 15 દિવસ {gu}નું હવામાન કેવું રહેશે?",
                      f"આગામી 15 દિવસમાં તાપમાન આશરે {lo}° થી {hi}° વચ્ચે રહેવાનો અંદાજ છે. "
                      + (("બીજા અઠવાડિયે " + ", ".join(f"{datetime.fromisoformat(xx['time'][i]).day} {MONS[datetime.fromisoformat(xx['time'][i]).month-1]}" for i in wet15[:3]) + " આસપાસ વરસાદની શક્યતા દેખાય છે.") if wet15 else "બીજા અઠવાડિયે વરસાદના ખાસ સંકેત નથી.")
                      + " 7 દિવસ પછીનો અંદાજ ઓછો ચોક્કસ હોય છે."))
        faq = {"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": re.sub(r"<[^>]+>", "", q).strip(),
                               "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in Q]}
        return (ld(faq) + '<div class="qa"><h2 style="font-size:22px;margin:0">' + html.escape(gu) + ' હવામાન: પ્રશ્ન અને જવાબ</h2>'
                + "".join(f"<details><summary><h3 style=\"display:inline;font-size:inherit;margin:0\">{q}</h3></summary><p>{html.escape(a)}</p></details>" for q, a in Q)
                + f'<p class="en" lang="en">{html.escape(en)} weather today (Havaman): {round(t["min_c"])}°C to {round(t["max_c"])}°C, '
                  f'rain chance {rp(t)}%. 7-day forecast and farmer advice in Gujarati, updated every 3 hours.</p></div>')

    # Neighbouring districts, from shared borders on the district map.
    geo = json.load(open(os.path.join(ROOT, "geo", "gujarat-districts.json"), encoding="utf-8"))
    cells = {}
    for gd in geo["districts"]:
        for ring in gd["rings"]:
            for lo, la in ring:
                cells.setdefault((int(lo / 0.04), int(la / 0.04)), set()).add(gd["slug"])
    NEAR = {}
    for (cx, cy), here in cells.items():
        around = set().union(*(cells.get((cx + a, cy + b), set()) for a in (-1, 0, 1) for b in (-1, 0, 1)))
        for a in here:
            NEAR.setdefault(a, set()).update(around - {a})
    GU = {d[0]: d[2] for d in dists}
    # Crops grown in each district and their season, taken from the page template.
    crop_names = dict(re.findall(r"\['([a-z]+)','([^']+)','[^']+',\[", src))
    crop_mon = {k: [int(x) for x in m.split(",")] for k, m in re.findall(r"\['([a-z]+)','[^']+','[^']+',\[([\d,]+)\]\]", src)}
    dcrops = dict(re.findall(r"'([a-z-]+)':'([a-z ]+)'", src[src.index("const DCROPS"):src.index("let CROPMORE")]))

    def near(slug, gu):
        ns = sorted(NEAR.get(slug, set()) & set(GU), key=lambda x: GU[x])
        links = "".join(f'<a href="/{n}/">{html.escape(GU[n])}</a>' for n in ns)
        return (f'<div class="near"><h2 style="font-size:20px;margin:0 0 4px">આસપાસના જિલ્લાનું હવામાન</h2>{links}'
                f'<p style="margin:10px 0 0"><a href="/crop-advice/{slug}/" style="border-color:var(--band);font-weight:700">🌾 {html.escape(gu)}ના પાક માટે હવામાન સલાહ →</a></p></div>')

    try:
        SUMMARY = json.load(open(os.path.join(ROOT, "data", "summary.json"), encoding="utf-8"))
    except Exception:  # noqa: BLE001
        SUMMARY = {"data": []}

    def ext_of(k):
        x = (SUMMARY["data"][k] if k < len(SUMMARY["data"]) else {}) or {}
        return x.get("ext"), x.get("yday")

    def sky_of(c, m):   # same rule as the page: dry days take their words from the day's average cloud cover
        return c if c is None or c >= 45 or m is None else 0 if m < 15 else 1 if m < 40 else 2 if m < 70 else 3

    WSKY = lambda c: ("આકાશ સાફ" if (c or 0) <= 1 else "થોડાં વાદળ" if c == 2 else "વાદળછાયું" if c == 3 else
                      "ધુમ્મસ" if c in (45, 48) else "વાવાઝોડું" if (c or 0) >= 95 else "વરસાદ")

    def ext_html(k):
        """15 days as plain text for Google (the script redraws them); days 8-15 marked as a rough guide."""
        x, _ = ext_of(k)
        if not x or not x.get("time"):
            return ""
        out = []
        out.append('<div class="sep">આગળના 8 દિવસ: ફક્ત અંદાજ (ઓછી ચોકસાઈ)</div>')
        for i, tm in list(enumerate(x["time"][:15]))[7:]:
            d = datetime.fromisoformat(tm)
            en = (SUMMARY["data"][k] or {}).get("ens") or {}
            pr = en["p"][en["time"].index(tm)] if tm in (en.get("time") or []) else (x.get("precipitation_probability_max") or [None] * 16)[i]
            out.append(f'<div class="r far st"><b>{WD[d.weekday()]} {d.day} {MONS[d.month-1]}</b>'
                       f'<span class="num"><b>{round(x["temperature_2m_max"][i])}°</b> / {round(x["temperature_2m_min"][i])}°'
                       f'<small>{WSKY(sky_of(x["weather_code"][i], (x.get("cloud_cover_mean") or [None] * 16)[i]))}</small></span>'
                       f'<span class="rn num">વરસાદ {"—" if pr is None else str(pr) + "%"}</span></div>')
        return "".join(out)

    DIR8 = ["ઉત્તર", "ઈશાન", "પૂર્વ", "અગ્નિ", "દક્ષિણ", "નૈઋત્ય", "પશ્ચિમ", "વાયવ્ય"]
    WSKY2 = lambda c: ("આકાશ સાફ" if (c or 0) <= 1 else "આંશિક વાદળછાયું" if c == 2 else "વાદળછાયું" if c == 3 else
                       "ધુમ્મસ" if c in (45, 48) else "ઝરમર" if 51 <= (c or 0) <= 57 else "વાવાઝોડું અને વરસાદ" if (c or 0) >= 95 else "વરસાદ")

    def now_html(slug, gu, k):
        """Right now + the day in four parts + one practical line: the facts search answers quote for 'X weather today'."""
        try:
            cur = SUMMARY["data"][k].get("current") or {}
            hh = json.load(open(os.path.join(ROOT, "data", "d", slug + ".json"), encoding="utf-8"))["hourly"]
            dd = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]
            t0 = dd["daily"][0]
        except Exception:  # noqa: BLE001
            return ""
        out = []
        if cur.get("temperature_2m") is not None:
            _t = cur.get("time", "")
            hm_ = (f"{int(_t[11:13]) % 12 or 12}:{_t[14:16]} {'AM' if int(_t[11:13]) < 12 else 'PM'}" if len(_t) >= 16 else "")
            d8 = DIR8[round((cur.get("wind_direction_10m") or 0) / 45) % 8]
            out.append(f'<p><b>હમણાં ({hm_}):</b> {round(cur["temperature_2m"])}°, અનુભવાતું {round(cur.get("apparent_temperature", cur["temperature_2m"]))}°, '
                       f'{WSKY2(cur.get("weather_code"))}, ભેજ {cur.get("relative_humidity_2m", "—")}%, પવન {round(cur.get("wind_speed_10m") or 0)} km/h ({d8} દિશાથી).</p>')
        parts = [("સવાર", 6, 11), ("બપોર", 12, 16), ("સાંજ", 17, 20), ("રાત", 21, 23)]
        rows = []
        tm = hh["time"]
        today = tm[0][:10] if tm else ""
        for day_i in (0, 1):
            for name, a, b in parts:
                if len(rows) >= 4:
                    break
                idx = [i for i, x in enumerate(tm) if x[:10] > today or (x[:10] == today)] if False else None
                idx = [i for i, x in enumerate(tm) if int(x[11:13]) in range(a, b + 1) and
                       ((day_i == 0 and x[:10] == today) or (day_i == 1 and x[:10] > today and x[:10] == min(y[:10] for y in tm if y[:10] > today)))]
                if not idx:
                    continue
                temps = [hh["temperature_2m"][i] for i in idx if hh["temperature_2m"][i] is not None]
                codes = [hh["weather_code"][i] for i in idx if hh["weather_code"][i] is not None]
                rain = max([hh["precipitation_probability"][i] or 0 for i in idx] or [0])
                if not temps:
                    continue
                code = max(set(codes), key=codes.count) if codes else 0
                lab = ("" if day_i == 0 else "કાલે ") + name
                rows.append(f'<tr><td>{lab} <small>({rng12(tm[idx[0]], tm[idx[-1]])})</small></td><td>{WSKY2(code)}</td>'
                            f'<td class="num">{(str(round(min(temps))) + "°") if round(min(temps)) == round(max(temps)) else (str(round(min(temps))) + "°–" + str(round(max(temps))) + "°")}</td><td class="num">☂ {rain}%</td></tr>')
        if rows:
            out.append('<table class="dparts"><tr><th>સમય</th><th>આકાશ</th><th>તાપમાન</th><th>વરસાદ</th></tr>' + "".join(rows) + "</table>")
        lo, hi = round(t0["min_c"]), round(t0["max_c"])
        rp, w = t0.get("rain_chance_pct") or 0, t0.get("wind_max_kmh") or 0
        aqi = (dd.get("air") or {}).get("us_aqi")
        tip = ("છત્રી કે રેઇનકોટ સાથે રાખો." if rp >= 50 else "બહાર નીકળતા પહેલાં આકાશ જોઈ લો; છત્રી સાથે રાખવી સારી." if rp >= 25 else "")
        if hi >= 38:
            tip += " બપોરે 12 થી 4 તડકો ટાળો, પાણી પીતા રહો અને ટોપી પહેરો."
        elif hi >= 33:
            tip += " બપોરે હળવાં સુતરાઉ કપડાં અને પૂરતું પાણી."
        if lo <= 12:
            tip += " વહેલી સવાર અને રાત્રે ગરમ કપડાં, સ્વેટર કે શાલ જરૂરી."
        elif lo <= 18:
            tip += " વહેલી સવાર અને રાત્રે હળવું જેકેટ કે શાલ રાખો."
        if w >= 35:
            tip += " પવન જોરદાર રહેશે; બાઇક પર ધ્યાન રાખો."
        if aqi is not None and aqi > 150:
            tip += " હવા પ્રદૂષિત છે; સવારે ચાલવા કે કસરત બહાર કરવાનું ટાળો."
        elif any((hh["visibility"][i] or 99999) < 1500 for i in range(min(12, len(tm)))):
            tip += " વહેલી સવારે ઝાંખપ/ધુમ્મસ; વાહન ધીમે ચલાવો."
        tip = tip.strip() or "આજે હવામાન બહારનાં કામ માટે સામાન્ય અને અનુકૂળ છે."
        out.append(f'<p><b>બહાર જતાં પહેલાં:</b> {tip}</p>')
        return f'<h2>{html.escape(gu)}નું આજનું હવામાન</h2>{"".join(out)}'

    def tmrw_html(slug, gu, k):
        """Tomorrow near the top: what people search as 'આવતીકાલનું હવામાન'. The page script redraws it
        with the same numbers (plus spray time and confidence) once the forecast loads."""
        try:
            dd = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]["daily"]
            d0, d1 = dd[0], dd[1]
        except Exception:  # noqa: BLE001
            return ""
        _, yd = ext_of(k)
        dt = datetime.fromisoformat(d1["date"])
        rp = d1.get("rain_chance_pct") or 0
        sky = (d1.get("sky_gu") or "").strip()
        lo, hi, w = round(d1["min_c"]), round(d1["max_c"]), round(d1.get("wind_max_kmh") or 0)
        dm, dx = round(d1["min_c"] - d0["min_c"]), round(d1["max_c"] - d0["max_c"])
        chg = (f"આવતીકાલે સવારે ઠંડી આજ કરતાં {-dm}° વધુ રહેશે." if dm <= -2 else f"આવતીકાલે સવારે ઠંડી આજ કરતાં {dm}° ઓછી રહેશે." if dm >= 2
               else f"બપોરે ગરમી આજ કરતાં {dx}° વધુ રહેશે." if dx >= 2 else f"બપોરે તાપમાન આજ કરતાં {-dx}° ઓછું રહેશે." if dx <= -2
               else "તાપમાન લગભગ આજ જેવું જ રહેશે.")
        chg += (" વરસાદની શક્યતા વધારે છે." if rp >= 60 else " વરસાદ પડી શકે." if rp >= 30 else " છૂટોછવાયો હળવો વરસાદ શક્ય." if rp >= 15 else " દિવસ સૂકો રહેશે.")
        if w >= 30:
            chg += " પવન જોરદાર રહેશે."
        tile = lambda l, v: f"<div><small>{l}</small><b>{v}</b></div>"
        y = ""
        if yd and yd.get("max") is not None and yd.get("min") is not None:
            y = (f'<p class="tmy">🕘 ગઈકાલે {gu}માં: {round(yd["min"])}° થી {round(yd["max"])}°'
                 + (f', વરસાદ {round(yd["rain"], 1)} મિમી' if (yd.get("rain") or 0) >= 0.5 else ", વરસાદ નહીં") + " <small>(મોડેલ અંદાજ)</small></p>")
        return (f'<h2>આવતીકાલનું {html.escape(gu)}નું હવામાન <small>({WD[dt.weekday()]} {dt.day} {MONS[dt.month-1]})</small></h2>'
                f'<div class="tmg">{tile("લઘુતમ / મહત્તમ", f"{lo}° / {hi}°")}{tile("વરસાદ", f"{rp}%" if rp >= 15 else "નહીં")}'
                f'{tile("પવન (મહત્તમ)", f"{w} km/h")}{tile("આકાશ", html.escape(sky or "—"))}</div>'
                f'<p>{html.escape(chg)}</p>{y}<p class="tml"><a href="/aavtikal-nu-havaman/">📋 બધા જિલ્લાનું આવતીકાલનું હવામાન →</a></p>')

    GMON = ["જાન્યુ.", "ફેબ્રુ.", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટે.", "ઑક્ટો.", "નવે.", "ડિસે."]

    def today_desc(slug, gu, en):
        """Search-result description with today's and tomorrow's numbers, rebuilt with every data update."""
        try:
            dd = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]
            t, d0, d1 = dd["today"], dd["daily"][0], dd["daily"][1]
            lo, hi = round(t["min_c"]), round(t["max_c"])
        except Exception:  # noqa: BLE001
            return ""
        wc = d0.get("weather_code") or 0
        sky_gu, sky_en = ((("આકાશ સાફ", "clear sky") if wc <= 1 else ("થોડાં વાદળ", "partly cloudy") if wc == 2 else
                          ("વાદળછાયું", "cloudy") if wc == 3 else ("ધુમ્મસ", "fog") if wc in (45, 48) else
                          ("વાવાઝોડું અને વરસાદ", "thunderstorm") if wc >= 95 else ("વરસાદ", "rain")))
        rp = t.get("rain_chance_pct") or 0
        rain_gu, rain_en = (("વરસાદ નહીં", "no rain") if rp < 15 else (f"વરસાદ {rp}%", f"{rp}% chance of rain"))
        r1 = d1.get("rain_chance_pct") or 0
        w = round(t.get("wind_max_kmh") or 0)
        y, m, d = t["date"].split("-")
        return (f"{gu}નું હવામાન આજે ({int(d)} {GMON[int(m) - 1]}): {lo}° થી {hi}°, {sky_gu}, {rain_gu}, પવન {w} km/h. "
                f"આવતીકાલે: {round(d1['min_c'])}° થી {round(d1['max_c'])}°, {'વરસાદ નહીં' if r1 < 15 else f'વરસાદ {r1}%'}. "
                f"{en} weather today {hi}°/{lo}°, {rain_en}. 15 દિવસની આગાહી અને ખેડૂત સલાહ.")

    def today_title(slug, gu, en):
        """Title with today's answer: Google shows it, and people click a result that already answers them."""
        try:
            t = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]["today"]
            rp = t.get("rain_chance_pct") or 0
            return (f"{gu}નું હવામાન આજે અને આવતીકાલે ({en} Weather Today): {round(t['max_c'])}°/{round(t['min_c'])}°, "
                    + ("વરસાદ નહીં" if rp < 15 else f"વરસાદ {rp}%"))
        except Exception:  # noqa: BLE001
            return ""

    def summary(slug, gu, hq):
        """3–4 sentences about this district only, written from its own forecast."""
        try:
            dd = json.load(open(os.path.join(ROOT, "api", "v1", slug + ".json"), encoding="utf-8"))["district"]
        except Exception:  # noqa: BLE001
            return ""
        t, days, air = dd["today"], dd["daily"], dd.get("air") or {}
        if len(days) < 2:
            return ""
        d0, d1 = days[0], days[1]
        rp, mm = t.get("rain_chance_pct") or 0, t.get("rain_mm") or 0
        sky = (d0.get("sky_gu") or "").strip()
        place = f"{gu} ({hq})" if hq else gu
        wcd = d0.get("weather_code")
        skyp = ("આકાશ સાફ રહેશે" if wcd in (0, 1) else "આકાશ થોડું વાદળછાયું રહેશે" if wcd == 2 else "વાદળછાયું વાતાવરણ રહેશે" if wcd == 3
                else f"{sky}ની શક્યતા છે" if sky else "હવામાન સામાન્ય રહેશે")
        a = f"આજે {place}માં " + skyp + \
            (f", અને વરસાદની {rp}% શક્યતા છે" + (f" (આશરે {round(mm)} મિમી)" if mm >= 1 else "") if rp >= 30 else
             f", અને વરસાદની થોડી ({rp}%) શક્યતા છે" if rp >= 15 else ", અને વરસાદની શક્યતા નથી") + "."
        w = t.get("wind_max_kmh") or 0
        b = f"તાપમાન સવારે આશરે {round(t['min_c'])}° અને બપોરે {round(t['max_c'])}° સુધી રહેશે, " + \
            ("પવન ધીમો રહેશે" if w < 15 else f"પવન {round(w)} km/h સુધી રહેશે" if w < 30 else f"પવન જોરદાર, {round(w)} km/h સુધી રહેશે") + \
            (f" અને હવાની ગુણવત્તા {air['category_gu']} (AQI {air['us_aqi']}) છે." if air.get("us_aqi") is not None and air.get("category_gu") else ".")
        if (d0.get("humidity_max_pct") or 0) >= 90:
            b += " વહેલી સવારે ઝાકળ કે ભેજ રહી શકે."
        m = int(t["date"][5:7])
        crops = [re.sub(r" \(.*\)", "", crop_names[c]) for c in dcrops.get(slug, "").split() if c in crop_names and m in crop_mon.get(c, [])][:3]
        cr = (", ".join(crops[:-1]) + " અને " + crops[-1]) if len(crops) > 1 else (crops[0] if crops else "")
        items = (dd.get("alert") or {}).get("items") or []
        if items:
            c = "ખેડૂતો માટે ધ્યાન રાખવા જેવું: " + "; ".join(x["title_gu"] for x in items[:2]) + "." + (f" {cr}ના ખેડૂતો નીચેની સલાહ જુએ." if cr else "")
        elif rp >= 40:
            c = "ખેડૂતો કાપેલો પાક ઢાંકી રાખે અને દવાનો છંટકાવ મુલતવી રાખે."
        else:
            c = "ખેડૂતો માટે આજે કોઈ ખાસ ચેતવણી નથી" + (f"; {cr}માં" if cr else ";") + " દવાના છંટકાવ અને ખેતીકામ માટે દિવસ અનુકૂળ છે."
        dt = (d1["min_c"] - d0["min_c"])
        e = "આવતીકાલે " + ("ઠંડી થોડી વધશે" if dt <= -2 else "ઠંડી થોડી ઘટશે" if dt >= 2 else "હવામાન લગભગ આવું જ રહેશે") + \
            (f", અને વરસાદની {d1.get('rain_chance_pct')}% શક્યતા છે." if (d1.get("rain_chance_pct") or 0) >= 30 else ".")
        return f'<p class="dsum" id="dsum">{html.escape(" ".join([a, b, c, e]))}</p>'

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
    home = hero(src, DEFAULT).replace("<!--WEEK-->", week(dists[DEFAULT][0]), 1).replace("<!--EXT-->", ext_html(DEFAULT), 1).replace("<!--DNOW-->", now_html(dists[DEFAULT][0], dists[DEFAULT][2], DEFAULT), 1).replace("<!--TMRW-->", tmrw_html(dists[DEFAULT][0], dists[DEFAULT][2], DEFAULT), 1).replace("<!--JSONLD-->", ld(website), 1).replace("<!--LATEST-->", latest_box(arts[:1], "તાજા હવામાન સમાચાર"), 1).replace("<!--QA-->", "", 1).replace("<!--NEAR-->", "", 1).replace("<!--SUM-->", "", 1)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(ext_js(home))

    hq = json.load(open(os.path.join(ROOT, "scripts", "hq.json"), encoding="utf-8"))
    for k, (slug, en, gu, lat, lon) in enumerate(dists):
        h = hq.get(slug)
        name = f"{gu} ({h['gu']})" if h else gu
        title = today_title(slug, gu, en) or f"{gu}નું હવામાન આજે અને આવતીકાલે ({en} Weather Today): 15 દિવસ અને વરસાદની આગાહી"
        hq_gu = f" ({h['gu']})" if h else ""
        hq_en = f" ({h['en']})" if h else ""
        desc = today_desc(slug, gu, en) or (f"{gu} જિલ્લા{hq_gu}નું આજનું અને 7 દિવસનું હવામાન: વરસાદ, તાપમાન, પવન, ધુમ્મસ, "
                f"દવાના છંટકાવનો સમય અને ગુજરાતીમાં બોલતી ચેતવણી. દર 3 કલાકે અપડેટ. {en}{hq_en} weather today and 7-day forecast (havaman): rain, temperature, farmer advice.")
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
        src_d = re.sub(r"<!--HB-->.*?<!--/HB-->", "", src, flags=re.S)  # the Gujarat bulletin is on the home page only
        p = src_d.replace('<meta charset="utf-8">',
                        f'<meta charset="utf-8">\n<base href="/">\n<meta name="gh-district" content="{slug}">', 1)
        p = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)}</title>", p, count=1)
        p = re.sub(r'<meta name="description" content="[^"]*">',
                   f'<meta name="description" content="{html.escape(desc)}">', p, count=1)
        p = p.replace('<link rel="canonical" href="https://gujarathavaman.in/">', f'<link rel="canonical" href="{url}">', 1)
        p = p.replace('<meta property="og:url" content="https://gujarathavaman.in/">', f'<meta property="og:url" content="{url}">', 1)
        if os.path.exists(os.path.join(ROOT, "icons", "share", slug + ".png")):
            p = p.replace('content="https://gujarathavaman.in/icons/share-1200x630.png"', f'content="{SITE}icons/share/{slug}.png"', 1)
        p = re.sub(r'<meta property="og:title" content="[^"]*">',
                   f'<meta property="og:title" content="{html.escape(name)} હવામાન આજે | ગુજરાત હવામાન">', p, count=1)
        p = re.sub(r'<meta property="og:description" content="[^"]*">',
                   f'<meta property="og:description" content="{html.escape(desc)}">', p, count=1)
        p = p.replace("<!--JSONLD-->", ld(page) + "\n" + ld(crumbs), 1)
        p = hero(p, k).replace("<!--WEEK-->", week(slug), 1).replace("<!--QA-->", qa(slug, gu, en), 1).replace("<!--NEAR-->", near(slug, gu), 1).replace("<!--SUM-->", summary(slug, gu, (h or {}).get("gu", "")), 1).replace("<!--DNOW-->", now_html(slug, gu, k), 1).replace("<!--TMRW-->", tmrw_html(slug, gu, k), 1).replace("<!--EXT-->", ext_html(k), 1)
        mine = [x for x in arts if any(d[0] == slug for d in x.get("districts", []))][:3]
        p = p.replace("<!--LATEST-->", latest_box(mine, f"{gu}ના તાજા લેખ") if mine else latest_box(arts[:1], "તાજા હવામાન સમાચાર"), 1)
        os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
        open(os.path.join(ROOT, slug, "index.html"), "w", encoding="utf-8").write(ext_js(p))

    day = updated.date().isoformat()
    urls = [SITE] + [f"{SITE}{s}/" for s, *_ in dists]
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc><lastmod>{mod}</lastmod><changefreq>hourly</changefreq></url>\n" for u in urls)
        + "".join(f"  <url><loc>{SITE}news/{a['id']}/</loc><lastmod>{a['published_at']}</lastmod></url>\n" for a in arts)
        + f"  <url><loc>{SITE}crop-advice/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n"
        + "".join(f"  <url><loc>{SITE}crop-advice/{d[0]}/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n" for d in dists)
        + f"  <url><loc>{SITE}pashupalan/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n"
        + f"  <url><loc>{SITE}strot-ane-paddhati/</loc><changefreq>monthly</changefreq></url>\n"
        + f"  <url><loc>{SITE}asvikaran/</loc><changefreq>monthly</changefreq></url>\n"
        + f"  <url><loc>{SITE}sudhara-ane-fariyad/</loc><changefreq>monthly</changefreq></url>\n"
        + "".join(f"  <url><loc>{SITE}{u}/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n" for u in mandi_urls)
        + f"  <url><loc>{SITE}chomasu-2027/</loc><lastmod>{mod[:10]}</lastmod><changefreq>weekly</changefreq></url>\n"
        + f"  <url><loc>{SITE}desi-vartaro/</loc><lastmod>{mod[:10]}</lastmod><changefreq>weekly</changefreq></url>\n"
        + f"  <url><loc>{SITE}aavtikal-nu-havaman/</loc><lastmod>{mod}</lastmod><changefreq>hourly</changefreq></url>\n"
        + f"  <url><loc>{SITE}panchang/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n"
        + "".join(f"  <url><loc>{SITE}panchang/{d[0]}/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n" for d in dists)
        + "".join(f"  <url><loc>{SITE}pashupalan/{t}/</loc><lastmod>{pashu_page.changed_on(f'pashupalan/{t}/') or mod[:10]}</lastmod><changefreq>monthly</changefreq></url>\n" for t in [x["slug"] for x in pashu_page.TOPICS])
        + "".join(f"  <url><loc>{SITE}pashupalan/{d[0]}/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n" for d in dists)
        + "".join(f"  <url><loc>{u}</loc><lastmod>{m or mod}</lastmod><changefreq>daily</changefreq></url>\n" for u, m in taluka_page.urls())
        + f"  <url><loc>{SITE}government-schemes/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n"
        + "".join(f"  <url><loc>{SITE}news/tag/{t}/</loc><lastmod>{mod}</lastmod></url>\n" for t in sorted({t[0] for x in arts for t in x.get('topics', [])}))
        + f"  <url><loc>{SITE}news/</loc><lastmod>{mod}</lastmod><changefreq>daily</changefreq></url>\n"
        + f"  <url><loc>{SITE}about/</loc><lastmod>2026-12-11</lastmod><changefreq>monthly</changefreq></url>\n</urlset>\n")
    retire_stale(T0)
    split_sitemap()
    # GPTBot (OpenAI model training) is kept out at the publisher's choice; OAI-SearchBot (ChatGPT Search),
    # Googlebot and Bingbot stay allowed through the * rule.
    open(os.path.join(ROOT, "robots.txt"), "w").write(
        "User-agent: GPTBot\nDisallow: /\n\n"
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\nSitemap: {SITE}news-sitemap.xml\n")
    print(f"home + {len(dists)} district pages, data {'yes' if data else 'no'}, updated {mod} ({day})")


if __name__ == "__main__":
    main()
