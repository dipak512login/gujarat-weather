"""Turn published articles (content/articles/*.md, edited in Pages CMS) into pages:
  news/<id>/index.html   the article, with NewsArticle structured data
  news/index.html        list of articles, newest first
  news-sitemap.xml       Google News sitemap (articles from the last 2 days)
Returns the newest published article for the home-page link. Called by make_pages.py.
"""
import glob
import html

import sitebar
import json
import os
import re
import urllib.parse
from datetime import datetime, timedelta, timezone

import markdown
import yaml

ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE = "https://gujarathavaman.in/"
IST = timezone(timedelta(hours=5, minutes=30))
MON = ["જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઓગસ્ટ", "સપ્ટેમ્બર", "ઓક્ટોબર", "નવેમ્બર", "ડિસેમ્બર"]
GC = '<script data-goatcounter="https://gujarathavaman.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
ORG = {"@type": "Organization", "name": "ગુજરાત હવામાન", "url": SITE,
       "logo": {"@type": "ImageObject", "url": SITE + "icons/icon-512.png", "width": 512, "height": 512}}

CSS = """.spk{flex:none;vertical-align:-5px;margin-right:2px}.spk-a .spk .w1,.spk-a .spk .w2{animation:spw 2.4s ease-in-out infinite}.spk-a .spk .w2{animation-delay:.3s}[data-on="1"] .spk .w1,[data-on="1"] .spk .w2,.on .spk .w1,.on .spk .w2{animation:spw .9s ease-in-out infinite}[data-on="1"] .spk .w2,.on .spk .w2{animation-delay:.2s}@keyframes spw{0%,100%{opacity:.25}50%{opacity:1}}@media(prefers-reduced-motion:reduce){.spk .w1,.spk .w2{animation:none!important}}:root{--band:#1b5632;--ink:#16231b;--mut:#5b6b61;--bg:#f3f6f3;--card:#fff;--line:#dfe6e0}
*{box-sizing:border-box}body{margin:0;font-family:'Hind Vadodara','Noto Sans Gujarati',system-ui,sans-serif;color:var(--ink);background:var(--bg);font-size:19px;line-height:1.7}
header{background:var(--band);color:#fff}.wrap{max-width:760px;margin:0 auto;padding:18px 20px}
header a{color:#fff;text-decoration:none;font-weight:700;font-size:20px;display:inline-flex;align-items:center;gap:10px}header img{width:36px;height:36px;border-radius:9px}
.hdr{display:flex;align-items:center;justify-content:space-between;gap:10px}header a.back{font-size:16px;background:#e9b61b;color:#16231b;padding:8px 14px;border-radius:999px}
.crumb{font-size:15px;color:var(--mut);margin:6px 0 0}.crumb a{color:var(--mut)}
h1{font-size:30px;line-height:1.3;margin:8px 0 6px}h2{font-size:23px;margin:30px 0 6px}
.meta{color:var(--mut);font-size:15px;margin:0 0 14px}figure{margin:0 0 18px}figure img{width:100%;height:auto;border-radius:14px;display:block}
a{color:var(--band)}ul{padding-left:22px}li{margin:4px 0}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0}.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 18px;border-radius:12px;font-weight:700;text-decoration:none;font-size:17px}
.wa{background:#25d366;color:#08311a}.home{background:var(--band);color:#fff}
.dl{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}.dl a{display:inline-block;padding:4px 10px;border:1px solid var(--line);border-radius:999px;background:#fff;text-decoration:none;font-size:15px}
.btns.top{margin:4px 0 16px}button.btn{border:0;cursor:pointer;font-family:inherit}.btn[hidden]{display:none}.stop{background:#e2e8e3;color:#16231b}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}.tag{display:inline-block;padding:4px 12px;border-radius:999px;background:#e6f1e9;color:var(--band);font-weight:600;font-size:15px;text-decoration:none}.tag.d{background:#fff;border:1px solid var(--line);font-weight:500}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin:12px 0;text-decoration:none;color:inherit}
.card img{width:100%;height:auto;border-radius:10px}.card b{font-size:19px;display:block;margin:8px 0 2px}.card small{color:var(--mut)}"""
SPK = '<svg class="spk" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M3 9.5h4l5.5-4.5v14L7 14.5H3z" fill="currentColor"/><path class="w1" d="M16 9a4.2 4.2 0 0 1 0 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path class="w2" d="M18.8 6.2a8 8 0 0 1 0 11.6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
WA = '<svg viewBox="0 0 32 32" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7a10.7 10.7 0 0 1-5.5-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-2.6-1.6 9.7 9.7 0 0 1-1.8-2.2c-.2-.3 0-.5.1-.7l.5-.6.3-.5a.6.6 0 0 0 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.8.8a3.2 3.2 0 0 0 2.1-1.5 2.6 2.6 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.4z"/></svg>'


TOPICS = [  # (address slug, label, pattern in headline + summary)
    ("thandi", "ઠંડી", r"ઠંડી|પારો ગગડ"),
    ("jhakal", "ઝાકળ", r"ઝાકળ"),
    ("dhummas", "ધુમ્મસ", r"ધુમ્મસ"),
    ("varsad", "વરસાદ", r"વરસાદની શક્યતા(?! નથી)|વરસાદની આગાહી|ઝાપટાં|વરસાદ પડ"),
    ("pavan", "પવન", r"પવન"),
    ("garmi", "ગરમી", r"ગરમી|40 ડિગ્રી"),
    ("him", "હિમ", r"હિમ"),
    ("yojana", "સરકારી યોજના", r"યોજના|સહાય|સબસિડી|જાહેરાત|હપ્તો"),
    ("khedut", "ખેડૂતો માટે", r"ખેડૂત"),
]
SUFFIX = r"(?=માં|માંથી|ના|ની|નો|નું|નાં|થી|ને|[\s,.;:)\-–]|$)"



def thumb(src):
    """Small WebP copy of a 1200 px article picture, for the cards in lists (about 25 KB
    instead of 200 KB). The full PNG stays for the article page and social previews.
    Without Pillow, or for an outside address, the original is used."""
    src = str(src or "")
    if not src.startswith("/news/img/") or not src.endswith(".png"):
        return src
    rel = "news/img/t/" + os.path.basename(src)[:-4] + ".webp"
    out, full = os.path.join(ROOT, rel), os.path.join(ROOT, src.lstrip("/"))
    try:
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(full):
            from PIL import Image
            os.makedirs(os.path.dirname(out), exist_ok=True)
            im = Image.open(full).convert("RGB")
            im.thumbnail((480, 270))
            im.save(out, "WEBP", quality=72, method=4)
        return "/" + rel
    except Exception:
        return src

def tag_article(a, dists):
    head = f"{a['title']} {a.get('description', '')}"
    a["topics"] = [(slug, label) for slug, label, pat in TOPICS if re.search(pat, head)]
    if a.get("kind") == "weekly" and not any(t[0] == "khedut" for t in a["topics"]):
        a["topics"].append(("khedut", "ખેડૂતો માટે"))
    text = f"{a['title']} {a['body']}"
    a["districts"] = [(s, gu) for s, _, gu, *_ in dists if re.search(re.escape(gu) + SUFFIX, text)]


# The phone's own Gujarati voice reads the article (same as the district alerts on the home page).
AUDIO_JS = r"""<script>
(function(){var b=document.getElementById('listen');if(!b)return;
if(!('speechSynthesis' in window)){b.hidden=true;return}
var q=[],on=false,paused=false,lab=b.innerHTML,spk=b.querySelector('svg').outerHTML;
function voice(){return speechSynthesis.getVoices().find(function(v){return /^gu/i.test(v.lang)})}
function textParts(){var out=[document.querySelector('h1').innerText];
 document.querySelectorAll('.art > p, .art > h2, .art > ul > li').forEach(function(e){if(e.closest('.skip'))return;var t=e.innerText.trim();if(t)out.push(t)});
 var parts=[];out.join('. ').replace(/\s+/g,' ').split(/(?<=[.?!।])\s+/).forEach(function(s){
  while(s.length>220){var i=s.lastIndexOf(',',220);if(i<60)i=220;parts.push(s.slice(0,i+1));s=s.slice(i+1)}if(s.trim())parts.push(s)});return parts}
function stop(){speechSynthesis.cancel();q=[];on=false;paused=false;b.innerHTML=lab;b.classList.remove('on');b.classList.add('spk-a');st.hidden=true}
function next(){if(!on)return;var s=q.shift();if(!s){stop();return}var u=new SpeechSynthesisUtterance(s),v=voice();if(v){u.voice=v;u.lang=v.lang}else u.lang='gu-IN';u.rate=.92;u.onend=next;u.onerror=function(e){if(e.error!=='interrupted'&&e.error!=='canceled')stop()};speechSynthesis.speak(u)}
var st=document.getElementById('listenStop');
b.addEventListener('click',function(){
 if(!on){if(!voice()){var n=document.getElementById('novoice');n.hidden=false}
  try{goatcounter.count({path:'listen-article',title:'listen-article',event:true})}catch(e){}
  q=textParts();on=true;b.innerHTML=spk+' થોભો';b.classList.add('on');b.classList.remove('spk-a');st.hidden=false;next();return}
 if(!paused){speechSynthesis.pause();paused=true;b.innerHTML=spk+' ચાલુ રાખો';b.classList.remove('on')}else{speechSynthesis.resume();paused=false;b.innerHTML=spk+' થોભો';b.classList.add('on')}});
st.addEventListener('click',stop);addEventListener('pagehide',stop);speechSynthesis.getVoices();})();
</script>"""


def read(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", raw, re.S)
    if not m:
        return None, raw
    return (yaml.safe_load(m.group(1)) or {}), m.group(2)


def stamp_published(path, meta):
    """First build after an editor switches Publish on: record the publish time in the file."""
    now = datetime.now(IST).isoformat(timespec="seconds")
    raw = open(path, encoding="utf-8").read()
    raw2, n = re.subn(r'^published_at:.*$', f'published_at: "{now}"', raw, count=1, flags=re.M)
    if not n:
        raw2 = raw.replace("\n---", f'\npublished_at: "{now}"\n---', 1)
    open(path, "w", encoding="utf-8").write(raw2)
    meta["published_at"] = now


def when(iso):
    t = datetime.fromisoformat(str(iso)).astimezone(IST)
    h = t.hour % 12 or 12
    pod = "સવારે" if 4 <= t.hour < 12 else "બપોરે" if t.hour < 16 else "સાંજે" if t.hour < 20 else "રાત્રે"
    return f"{t.day} {MON[t.month-1]} {t.year}, {pod} {h}:{t.minute:02d}"


def og(title, desc, img="https://gujarathavaman.in/icons/share-1200x630.png"):
    """Open Graph tags for WhatsApp/Facebook previews."""
    return (f'<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}">'
            f'<meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{img}">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">')


FONTS = '<link rel="preload" href="/fonts/hind-vadodara-gujarati-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/hind-vadodara-gujarati-700-normal.woff2" as="font" type="font/woff2" crossorigin><style>@font-face{font-family:\'Hind Vadodara\';font-style:normal;font-weight:400;font-display:swap;src:url(/fonts/hind-vadodara-gujarati-400-normal.woff2) format(\'woff2\');unicode-range:U+20,U+964-965,U+A81-A83,U+A85-A8B,U+A8D,U+A8F-A91,U+A93-AA8,U+AAA-AB0,U+AB2-AB3,U+AB5-AB9,U+ABC-AC3,U+AC5,U+AC7-AC9,U+ACB-ACD,U+AD0,U+AE6-AEF,U+AF0-AF1,U+200C-200D,U+20B9,U+25CC}@font-face{font-family:\'Hind Vadodara\';font-style:normal;font-weight:400;font-display:swap;src:url(/fonts/hind-vadodara-latin-400-normal.woff2) format(\'woff2\');unicode-range:U+20-7E,U+A0-FF,U+131,U+152-153,U+2C6,U+2DA,U+2DC,U+2013-2014,U+2018-201A,U+201C-201E,U+2022,U+2026,U+2039-203A,U+2044,U+20AC,U+2122,U+2212,U+2215}@font-face{font-family:\'Hind Vadodara\';font-style:normal;font-weight:500;font-display:swap;src:url(/fonts/hind-vadodara-gujarati-500-normal.woff2) format(\'woff2\');unicode-range:U+20,U+964-965,U+A81-A83,U+A85-A8B,U+A8D,U+A8F-A91,U+A93-AA8,U+AAA-AB0,U+AB2-AB3,U+AB5-AB9,U+ABC-AC3,U+AC5,U+AC7-AC9,U+ACB-ACD,U+AD0,U+AE6-AEF,U+AF0-AF1,U+200C-200D,U+20B9,U+25CC}@font-face{font-family:\'Hind Vadodara\';font-style:normal;font-weight:500;font-display:swap;src:url(/fonts/hind-vadodara-latin-500-normal.woff2) format(\'woff2\');unicode-range:U+20-7E,U+A0-FF,U+131,U+152-153,U+2C6,U+2DA,U+2DC,U+2013-2014,U+2018-201A,U+201C-201E,U+2022,U+2026,U+2039-203A,U+2044,U+20AC,U+2122,U+2212,U+2215}@font-face{font-family:\'Hind Vadodara\';font-style:normal;font-weight:600;font-display:swap;src:url(/fonts/hind-vadodara-gujarati-600-normal.woff2) format(\'woff2\');unicode-range:U+20,U+964-965,U+A81-A83,U+A85-A8B,U+A8D,U+A8F-A91,U+A93-AA8,U+AAA-AB0,U+AB2-AB3,U+AB5-AB9,U+ABC-AC3,U+AC5,U+AC7-AC9,U+ACB-ACD,U+AD0,U+AE6-AEF,U+AF0-AF1,U+200C-200D,U+20B9,U+25CC}@font-face{font-family:\'Hind Vadodara\';font-style:normal;font-weight:600;font-display:swap;src:url(/fonts/hind-vadodara-latin-600-normal.woff2) format(\'woff2\');unicode-range:U+20-7E,U+A0-FF,U+131,U+152-153,U+2C6,U+2DA,U+2DC,U+2013-2014,U+2018-201A,U+201C-201E,U+2022,U+2026,U+2039-203A,U+2044,U+20AC,U+2122,U+2212,U+2215}@font-face{font-family:\'Hind Vadodara\';font-style:normal;font-weight:700;font-display:swap;src:url(/fonts/hind-vadodara-gujarati-700-normal.woff2) format(\'woff2\');unicode-range:U+20,U+964-965,U+A81-A83,U+A85-A8B,U+A8D,U+A8F-A91,U+A93-AA8,U+AAA-AB0,U+AB2-AB3,U+AB5-AB9,U+ABC-AC3,U+AC5,U+AC7-AC9,U+ACB-ACD,U+AD0,U+AE6-AEF,U+AF0-AF1,U+200C-200D,U+20B9,U+25CC}@font-face{font-family:\'Hind Vadodara\';font-style:normal;font-weight:700;font-display:swap;src:url(/fonts/hind-vadodara-latin-700-normal.woff2) format(\'woff2\');unicode-range:U+20-7E,U+A0-FF,U+131,U+152-153,U+2C6,U+2DA,U+2DC,U+2013-2014,U+2018-201A,U+201C-201E,U+2022,U+2026,U+2039-203A,U+2044,U+20AC,U+2122,U+2212,U+2215}</style>'  # self-hosted Hind Vadodara (OFL), no Google Fonts request


def page(title, desc, url, head_extra, body):
    return f"""<!DOCTYPE html>
<html lang="gu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}"><meta name="robots" content="max-image-preview:large"><link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#1b5632">
<link rel="icon" href="/icons/favicon-32.png" sizes="32x32"><link rel="icon" href="/icons/favicon-48.png" sizes="48x48"><link rel="icon" href="/icons/favicon-96.png" sizes="96x96"><link rel="icon" href="/icons/favicon-192.png" sizes="192x192"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">
<meta property="og:site_name" content="ગુજરાત હવામાન"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image">
{head_extra}
{FONTS}
<style>{CSS}{sitebar.CSS}{sitebar.FOOT_CSS}</style>{GC}</head><body>
{sitebar.html()}
<main class="wrap">{body}</main>{sitebar.FOOTER}</body></html>
"""


def snap(a, pub, newest):
    """A note on every daily or weekly article: the time its figures are from, and where the live forecast is.
    A newer article is linked; after 6 hours the note says the forecast may have changed (checked in the reader's browser)."""
    if not re.search(r"(daily|weekly)$", a["id"]):
        return ""
    nw = (f'<br>🆕 નવો લેખ: <a href="/news/{newest["id"]}/">{html.escape(newest["title"])}</a>' if newest else "")
    return (f'<div class="snap" data-pub="{pub}" style="background:#fff8e1;border:2px solid #e9b61b;border-radius:12px;padding:10px 14px;margin:12px 0;font-size:16px;line-height:1.5">'
            f'🕗 આ લેખ <b>{when(pub)}</b>ની આગાહી અને IMDના તે સમયના અહેવાલ પર આધારિત છે.'
            f'<span class="snapold" hidden> ત્યાર પછી આગાહી બદલાઈ હોઈ શકે.</span>'
            f' તાજી માહિતી: <a href="/">જિલ્લાવાર આગાહી</a> · <a href="/aavtikal-nu-havaman/">આવતીકાલનું હવામાન</a>{nw}</div>'
            '<script>(function(){var b=document.querySelector(".snap");if(!b)return;var t=Date.parse(b.dataset.pub);'
            'if(t&&Date.now()-t>6*36e5){b.querySelector(".snapold").hidden=false;b.style.borderColor="#e08a1e"}})()</script>')


def build(dists):
    arts = []
    for f in sorted(glob.glob(os.path.join(ROOT, "content", "articles", "*.md"))):
        meta, body = read(f)
        if not meta or meta.get("published") is not True:
            continue
        if not meta.get("published_at"):
            stamp_published(f, meta)
        meta["id"] = os.path.basename(f)[:-3]
        if not str(meta.get("image") or "").strip():  # never show a broken picture
            own = f"/news/img/{meta['id']}.png"
            meta["image"] = own if os.path.exists(os.path.join(ROOT, own.lstrip("/"))) else "/icons/share-1200x630.png"
        meta["body"] = body
        tag_article(meta, dists)
        arts.append(meta)
    arts.sort(key=lambda a: str(a["published_at"]), reverse=True)
    os.makedirs(os.path.join(ROOT, "news"), exist_ok=True)
    keep = {a["id"] for a in arts} | {"img", "tag"}
    for d in glob.glob(os.path.join(ROOT, "news", "*", "")):
        name = os.path.basename(os.path.dirname(d))
        if name not in keep:                      # unpublished or deleted article
            __import__("shutil").rmtree(d)
    links = "".join(f'<li><a href="/{s}/">{html.escape(gu)}</a></li>' for s, _, gu, *_ in dists)

    for ai, a in enumerate(arts):
        url = f"{SITE}news/{a['id']}/"
        img = SITE + str(a.get("image", "/icons/share-1200x630.png")).lstrip("/")
        pub = datetime.fromisoformat(str(a["published_at"])).astimezone(IST).isoformat(timespec="seconds")
        mod = str(a.get("updated_at") or pub)
        editor = str(a.get("editor") or "").strip() or "ગુજરાત હવામાન"
        ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": a["title"][:110], "description": a.get("description", ""),
              "image": [img], "datePublished": pub, "dateModified": mod, "inLanguage": "gu",
              "author": [{"@type": "Person", "name": editor, "url": SITE + "about/"}], "publisher": ORG,
              "mainEntityOfPage": {"@type": "WebPage", "@id": url},
              "keywords": [t[1] for t in a["topics"]] + [d[1] for d in a["districts"]][:20]}
        crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ગુજરાત હવામાન", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "લેખ", "item": SITE + "news/"},
            {"@type": "ListItem", "position": 3, "name": a["title"][:110], "item": url}]}
        share = "https://wa.me/?text=" + __import__("urllib.parse").parse.quote(f"{a['title']}\n{url}")
        head = (f'<meta property="og:type" content="article"><meta property="og:title" content="{html.escape(a["title"])}">'
                f'<meta property="og:description" content="{html.escape(a.get("description", ""))}"><meta property="og:image" content="{img}">'
                f'<meta property="article:published_time" content="{pub}">'
                f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
                f'<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>')
        share_top = "https://wa.me/?text=" + __import__("urllib.parse").parse.quote(f"*{a['title']}*\n\n{a.get('description', '')}\n\n🔊 સાંભળો અને વાંચો: {url}")
        tags = "".join(f'<a class="tag" href="/news/tag/{t}/">#{html.escape(l)}</a>' for t, l in a["topics"])
        dtags = "".join(f'<a class="tag d" href="/{d}/">{html.escape(g)}</a>' for d, g in a["districts"])
        body = (f'<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › <a href="/news/">લેખ</a></p>'
                f'<h1>{html.escape(a["title"])}</h1>'
                f'<p class="meta">પ્રકાશિત: {when(pub)} · સંપાદક: {html.escape(editor)}</p>'
                f'<div class="btns top"><button type="button" class="btn home spk-a" id="listen">{SPK} લેખ સાંભળો</button>'
                f'<button type="button" class="btn stop" id="listenStop" hidden>■ બંધ કરો</button>'
                f'<a class="btn wa" href="{html.escape(share_top)}" onclick="try{{goatcounter.count({{path:\'whatsapp-article\',title:\'whatsapp-article\',event:true}})}}catch(e){{}}">{WA}WhatsApp પર મોકલો</a></div>'
                f'<p class="meta" id="novoice" hidden>આ ફોનમાં ગુજરાતી અવાજ નથી. ફોનના Settings માં “Text-to-speech” શોધો → Speech Services by Google → Install voice data → ગુજરાતી ડાઉનલોડ કરો.</p>'
                + (f'<p class="tags">{tags}</p>' if tags else '') +
                f'<figure><img src="{html.escape(thumb(a.get("image", "")))}" width="480" height="270" decoding="async" alt="{html.escape(a.get("image_alt", a["title"]))}"></figure>'
                + snap(a, pub, arts[0] if ai > 0 else None) +
                f'<div class="art">' + markdown.markdown(a["body"], extensions=["sane_lists"]) + '</div>'
                + (f'<h2>આ લેખમાંના જિલ્લા</h2><p class="tags">{dtags}</p>' if dtags else '') +
                f'<div class="btns"><a class="btn wa" href="{html.escape(share)}">{WA}WhatsApp પર મોકલો</a><a class="btn home" href="/">જિલ્લાવાર આગાહી જુઓ</a></div>'
                f'<h2>તમારા જિલ્લાનું હવામાન</h2><ul class="dl">{links}</ul>' + AUDIO_JS)
        os.makedirs(os.path.join(ROOT, "news", a["id"]), exist_ok=True)
        open(os.path.join(ROOT, "news", a["id"], "index.html"), "w", encoding="utf-8").write(page(a["title"] + " | ગુજરાત હવામાન", a.get("description", ""), url, head, body))

    cards = "".join(f'<a class="card" href="/news/{a["id"]}/"><img src="{html.escape(thumb(a.get("image", "")))}" width="480" height="270" decoding="async" alt="" loading="lazy">'
                    f'<b>{html.escape(a["title"])}</b><small>{when(a["published_at"])}</small></a>' for a in arts) or "<p>હજી કોઈ લેખ પ્રકાશિત થયો નથી.</p>"
    used = [(sl, lb) for sl, lb, _ in TOPICS if any(any(t[0] == sl for t in a["topics"]) for a in arts)]
    chips = ('<p class="tags">' + "".join(f'<a class="tag" href="/news/tag/{sl}/">#{html.escape(lb)}</a>' for sl, lb in used) + '</p>') if used else ""
    open(os.path.join(ROOT, "news", "index.html"), "w", encoding="utf-8").write(page(
        "હવામાન લેખ અને બુલેટિન | ગુજરાત હવામાન", "ગુજરાતનું રોજનું હવામાન બુલેટિન અને ખેડૂતો માટે અઠવાડિયાની આગાહી.", SITE + "news/",
        '<meta property="og:type" content="website"><meta property="og:image" content="https://gujarathavaman.in/icons/share-1200x630.png">',
        '<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › લેખ</p><h1>હવામાન લેખ અને બુલેટિન</h1>' + chips + cards))

    # Topic pages: /news/tag/<topic>/
    import shutil
    shutil.rmtree(os.path.join(ROOT, "news", "tag"), ignore_errors=True)
    for slug, label, _ in TOPICS:
        mine = [a for a in arts if any(t[0] == slug for t in a["topics"])]
        if not mine:
            continue
        cards_t = "".join(f'<a class="card" href="/news/{a["id"]}/"><img src="{html.escape(thumb(a.get("image", "")))}" width="480" height="270" decoding="async" alt="" loading="lazy">'
                          f'<b>{html.escape(a["title"])}</b><small>{when(a["published_at"])}</small></a>' for a in mine)
        os.makedirs(os.path.join(ROOT, "news", "tag", slug), exist_ok=True)
        open(os.path.join(ROOT, "news", "tag", slug, "index.html"), "w", encoding="utf-8").write(page(
            f"{label}: ગુજરાત હવામાનના લેખ | ગુજરાત હવામાન", f"ગુજરાતમાં {label} વિશેના હવામાન લેખ અને આગાહી.", f"{SITE}news/tag/{slug}/",
            '<meta property="og:type" content="website"><meta property="og:image" content="https://gujarathavaman.in/icons/share-1200x630.png">',
            f'<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › <a href="/news/">લેખ</a> › #{html.escape(label)}</p><h1>#{html.escape(label)}</h1>' + cards_t))
    cutoff = datetime.now(IST) - timedelta(days=2)
    recent = [a for a in arts if datetime.fromisoformat(str(a["published_at"])) >= cutoff]
    open(os.path.join(ROOT, "news-sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n'
        + "".join(f'  <url><loc>{SITE}news/{a["id"]}/</loc><news:news><news:publication><news:name>ગુજરાત હવામાન</news:name><news:language>gu</news:language></news:publication>'
                  f'<news:publication_date>{a["published_at"]}</news:publication_date><news:title>{html.escape(a["title"])}</news:title></news:news></url>\n' for a in recent)
        + "</urlset>\n")
    return arts


SCHEME_STYLE = {  # status -> (border, background, badge background, badge text, title colour, text colour)
    "apply": ("#f3c2be", "#fdeceb", "#c62828", "#fff", "#5a1a14", "#6b2a25"),
    "ongoing": ("#f1d58a", "#fff8e1", "#e9b61b", "#3a2a00", "#4a3500", "#5b4a1a"),
    "group": ("#b9d39a", "#eef6e4", "#2a7440", "#fff", "#1d4a20", "#2f5a2f"),
    "always": ("#c9d8f3", "#eaf1fc", "#3f6fb5", "#fff", "#1d3e72", "#2a4a7a"),
    "coming": ("#c9d0cc", "#ffffff", "#eef1ef", "#3d4a42", "#16231b", "#3d4a42"),
}
SCHEME_ORDER = ["apply", "ongoing", "group", "always", "coming"]


def load_schemes():
    """Published, not yet expired entries from content/schemes (edited in Pages CMS), in display order.
    districts: comma-separated district slugs (kutch, jamnagar...); empty means the whole state."""
    import yaml
    today = datetime.now(IST).date().isoformat()
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, "content", "schemes", "*.md"))):
        m = re.match(r"---\n(.*?)\n---\n?(.*)", open(f, encoding="utf-8").read(), re.S)
        if not m:
            continue
        meta = yaml.safe_load(m.group(1)) or {}
        exp = str(meta.get("expires_on") or "").strip()
        if not meta.get("published") or (exp and exp < today):
            continue
        meta["body"] = m.group(2).strip()
        meta["districts"] = [d.strip().lower() for d in re.split(r"[,\s]+", str(meta.get("districts") or "")) if d.strip()]
        meta = {k: (str(v) if k not in ("districts", "published") and v is not None else v) for k, v in meta.items()}
        rows.append(meta)
    rows.sort(key=lambda r: (SCHEME_ORDER.index(r.get("status")) if r.get("status") in SCHEME_ORDER else 9, str(r.get("expires_on") or "9999")))
    return rows


def open_schemes(district=None, names=None):
    """'હાલ ચાલુ યોજનાઓ' box. With district: only that district's items and statewide ones."""
    rows = [r for r in load_schemes() if not district or not r["districts"] or district in r["districts"]]
    if not rows:
        return ""
    chk = max((str(r.get("checked") or "") for r in rows), default="")
    chk = "-".join(reversed(chk.split("-"))) if chk else ""
    cards = ""
    for r in rows:
        bd, bg, bb, bt, tc, xc = SCHEME_STYLE.get(r.get("status"), SCHEME_STYLE["always"])
        dashed = "dashed" if r.get("status") == "coming" else "solid"
        link = (f'<div style="font-size:14px;margin-top:6px"><a href="{html.escape(r["link"])}" target="_blank" rel="noopener" style="color:{xc};font-weight:700">'
                f'{html.escape(r.get("link_text") or r["link"])} ↗</a></div>') if r.get("link") else ""
        where = ""
        if r["districts"] and names and not district:
            where = '<div style="font-size:13px;margin-top:6px;color:' + xc + '">📍 ' + html.escape(", ".join(names.get(d, d) for d in r["districts"])) + "</div>"
        cards += (f'<div style="border:1px {dashed} {bd};background:{bg};border-radius:12px;padding:12px 14px">'
                  f'<span style="background:{bb};color:{bt};font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px">{html.escape(str(r.get("badge") or ""))}</span>'
                  f'<div style="font-size:18px;font-weight:700;margin:8px 0 4px;color:{tc}">{html.escape(str(r.get("title") or ""))}</div>'
                  f'<div style="font-size:16px;line-height:1.55;color:{xc}">{html.escape(r["body"])}</div>{where}{link}</div>')
    more = '' if not district else '<a href="/government-schemes/" style="display:inline-block;margin:0 12px 12px;font-weight:700;color:#1b5632">બધી યોજનાઓ અને જાહેરાતો ›</a>'
    return ('<section style="border:1px solid var(--line);border-radius:16px;overflow:hidden;margin:16px 0 22px">'
            '<div style="background:#1b5632;color:#fff;padding:12px 16px"><div style="font-size:20px;font-weight:700">📌 હાલ ચાલુ યોજનાઓ અને અરજીઓ</div>'
            f'<div style="font-size:13px;opacity:.85">છેલ્લે ચકાસ્યું: {chk} · અરજી પહેલાં સત્તાવાર પોર્ટલ પર ખાતરી કરો</div></div>'
            f'<div style="padding:12px;display:grid;gap:10px">{cards}</div>{more}</section>')


def build_yojana(arts):
    """/government-schemes/ (the old /yojana/ address redirects here): government announcements for farmers. Your own 'special' articles first,
    then Akashvani headlines (date + link, never rewritten)."""
    try:
        items = json.load(open(os.path.join(ROOT, "data", "gov-archive.json"), encoding="utf-8")).get("items", [])
    except Exception:  # noqa: BLE001
        try:
            items = json.load(open(os.path.join(ROOT, "data", "gov.json"), encoding="utf-8")).get("items", [])
        except Exception:  # noqa: BLE001
            items = []
    special = [a for a in arts if a.get("kind") == "special"][:5]
    body = ('<p class="crumb"><a href="/">ગુજરાત હવામાન</a> › સરકારી યોજનાઓ</p>'
            '<h1>ખેડૂતો માટે સરકારી યોજનાઓ અને જાહેરાતો</h1>'
            '<p class="meta">સરકારની યોજનાઓ, સહાય, ટેકાના ભાવ અને ખેડૂતોને લગતી જાહેરાતો. '
            'અરજી, છેલ્લી તારીખ કે સહાયની વિગતો માટે હંમેશાં સત્તાવાર પોર્ટલ કે ખેતીવાડી કચેરીમાં ખાતરી કરો.</p>')
    try:
        tpl = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
        names = {s_: gu for s_, _, gu in re.findall(r"\['([a-z-]+)','([^']+)','([^']+)',[\d.]+,[\d.]+,\d+,\d+\]", tpl)}
    except Exception:  # noqa: BLE001
        names = {}
    body += open_schemes(names=names)
    body += '<a class="card" href="/khedut-subsidy/"><b>💰 ખેડૂત સબસિડી 2026-27: ટ્રેક્ટર, ડ્રોન, સ્માર્ટફોન, ગોડાઉન સહાય અને ખાતર બુકિંગ ›</b></a>'
    json.dump({"items": load_schemes()}, open(os.path.join(ROOT, "data", "schemes.json"), "w", encoding="utf-8"), ensure_ascii=False)
    if special:
        body += "<h2>અમારા ખાસ લેખ</h2>" + "".join(
            f'<a class="card" href="/news/{a["id"]}/"><b>{html.escape(a["title"])}</b><small>{when(a["published_at"])}</small></a>' for a in special)
    body += ('<div class="btns" style="margin-top:24px"><a class="btn home" href="/">હવામાન જુઓ</a></div>')
    os.makedirs(os.path.join(ROOT, "government-schemes"), exist_ok=True)
    open(os.path.join(ROOT, "government-schemes", "index.html"), "w", encoding="utf-8").write(page(
        "ખેડૂતો માટે સરકારી યોજનાઓ, સહાય અને જાહેરાતો | ગુજરાત હવામાન",
        "ખેડૂતો માટે સરકારી યોજનાઓ અને તાજી જાહેરાતો: સહાય પેકેજ, PM કિસાન હપ્તો, ખાતર સબસિડી, ટેકાના ભાવ અને આઈ-ખેડૂત. Government schemes for Gujarat farmers.",
        SITE + "government-schemes/", '<meta property="og:type" content="website"><meta property="og:image" content="https://gujarathavaman.in/icons/share-1200x630.png">', body))


def redirect(old, new):
    """Old address -> new one (GitHub Pages has no server redirects, so a tiny forwarding page)."""
    os.makedirs(os.path.join(ROOT, old), exist_ok=True)
    open(os.path.join(ROOT, old, "index.html"), "w", encoding="utf-8").write(
        f'<!DOCTYPE html><html lang="gu"><head><meta charset="utf-8"><title>ગુજરાત હવામાન</title>'
        f'<link rel="canonical" href="{SITE}{new}/"><meta name="robots" content="noindex">'
        f'<meta http-equiv="refresh" content="0; url=/{new}/"></head>'
        f'<body><p><a href="/{new}/">સરકારી યોજનાઓ અને જાહેરાતો →</a></p></body></html>\n')
