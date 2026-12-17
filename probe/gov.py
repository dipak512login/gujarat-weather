"""Reachability test for official farmer-news sources (temporary). Honest user agent, one request per URL."""
import re, time, urllib.request, html
UA = {"User-Agent": "gujarathavaman.in news reader (contact: gujarathavaman.in@gmail.com)"}
FARM = re.compile(r"ખેડૂત|કૃષિ|કિસાન|ખેતી|પશુ|ખાતર|પાક|ટેકાના|સહાય|farmer|agri|kisan|crop|msp|fertili", re.I)
out = []

def get(u):
    t = time.time()
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25)
        b = r.read(800000).decode("utf-8", "replace")
        return r.status, b, r.geturl(), round(time.time() - t, 1)
    except Exception as e:
        return str(e)[:90], "", u, round(time.time() - t, 1)

def titles(b):
    ts = re.findall(r"<title>(.*?)</title>", b, re.S)[1:] or re.findall(r"<h[23][^>]*>\s*<a[^>]*>(.*?)</a>", b, re.S) or re.findall(r'<a[^>]+href="[^"]*(?:press|news|release)[^"]*"[^>]*>(.*?)</a>', b, re.S | re.I)
    return [html.unescape(re.sub(r"<[^>]+>|<!\[CDATA\[|\]\]>", "", x)).strip() for x in ts if x.strip()][:40]

def dates(b):
    return re.findall(r"<pubDate>(.*?)</pubDate>", b)[:3] or re.findall(r"\b(\d{2}[/-]\d{2}[/-]20\d{2})\b", b)[:3]

def probe(label, u):
    st, b, final, sec = get(u)
    ts = titles(b) if b else []
    farm = [x for x in ts if FARM.search(x)]
    gu = len(re.findall(r"[\u0A80-\u0AFF]", b))
    out.append(f"\n### {label}\n- URL: {u}\n- status: {st} ({sec}s) final: {final}\n- bytes: {len(b)}, gujarati chars: {gu}, items found: {len(ts)}, farm-related: {len(farm)}\n- dates: {dates(b)}")
    for x in (farm or ts)[:6]:
        out.append(f"  - {x[:140]}")
    if b and not ts:
        links = sorted(set(re.findall(r'href="([^"]*(?:press|news|release|feed|rss)[^"]*)"', b, re.I)))[:15]
        out.append(f"  links: {links}")

# 1. Gujarat Information Department
for u in ["https://gujaratinformation.gujarat.gov.in/", "https://gujaratinformation.gujarat.gov.in/press-release", "https://gujaratinformation.gujarat.gov.in/feed", "https://www.gujaratinformation.gujarat.gov.in/"]:
    probe("Gujarat Information Dept", u)
# 2. PIB (Gujarati regional releases)
for u in ["https://pib.gov.in/allRel.aspx", "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=14&Regid=3", "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=3", "https://www.pib.gov.in/indexd.aspx?reg=10&lang=14"]:
    probe("PIB", u)
# 3. Akashvani English Gujarat regional and Gujarati regional category
for u in ["https://newsonair.gov.in/gu/category/regional-news/feed/", "https://newsonair.gov.in/gu/category/regional-news/", "https://newsonair.gov.in/feed/"]:
    probe("Akashvani", u)
# 4. District collector sites (S3WaaS), press-release list + feed
D = {"ahmedabad": ["ahmedabad"], "amreli": ["amreli"], "anand": ["anand"], "aravalli": ["aravalli", "arvalli"], "banaskantha": ["banaskantha"],
     "bharuch": ["bharuch"], "bhavnagar": ["bhavnagar"], "botad": ["botad"], "chhota-udaipur": ["chhotaudepur", "chhotaudaipur"], "dahod": ["dahod"],
     "dang": ["dang"], "devbhoomi-dwarka": ["devbhumidwarka", "devbhoomidwarka"], "gandhinagar": ["gandhinagar"], "gir-somnath": ["girsomnath"],
     "jamnagar": ["jamnagar"], "junagadh": ["junagadh"], "kheda": ["kheda"], "kutch": ["kutch", "kachchh"], "mahisagar": ["mahisagar"], "mehsana": ["mehsana"],
     "morbi": ["morbi"], "narmada": ["narmada"], "navsari": ["navsari"], "panchmahal": ["panchmahal", "panchmahals"], "patan": ["patan"], "porbandar": ["porbandar"],
     "rajkot": ["rajkot"], "sabarkantha": ["sabarkantha"], "surat": ["surat"], "surendranagar": ["surendranagar"], "tapi": ["tapi"], "vadodara": ["vadodara"],
     "valsad": ["valsad"], "vav-tharad": ["vavtharad", "vav-tharad"]}
summary = []
for k, hosts in D.items():
    ok = False
    for h in hosts:
        for path in ["/press-release/feed/", "/press-release/"]:
            u = f"https://{h}.nic.in{path}"
            st, b, final, sec = get(u)
            ts = titles(b) if b else []
            if st == 200 and ts:
                farm = [x for x in ts if FARM.search(x)]
                summary.append(f"| {k} | {h}.nic.in{path} | {len(ts)} | {len(farm)} | {dates(b)[:1]} | {(farm or ts)[0][:70]} |")
                ok = True
                break
            last = f"{st}"
        if ok:
            break
    if not ok:
        summary.append(f"| {k} | {hosts} | - | - | - | failed: {last} |")
out.append("\n## District collector sites\n| district | url | items | farm | newest date | example |\n|---|---|---|---|---|---|")
out += summary
open("probe/gov-results.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
