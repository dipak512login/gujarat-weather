"""One-off probe: which official sources of farmer announcements can be read automatically."""
import re, urllib.request, os
H = {"User-Agent": "Mozilla/5.0 (gujarathavaman.in; contact gujarathavaman.in@gmail.com)"}
out = []
def get(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=25)
        b = r.read(400000).decode("utf-8", "replace")
        return r.status, b
    except Exception as e:
        return "ERR " + str(e)[:80], ""
def show(u, n=5):
    st, b = get(u)
    titles = re.findall(r"<title>(.*?)</title>", b, re.S)[:n]
    out.append(f"\n== {u}\n status {st} len {len(b)}\n " + "\n ".join(t.strip()[:140] for t in titles))
    return b
# PIB: English releases, and look for regional / language variants
show("https://www.pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=3", 8)
show("https://www.pib.gov.in/RssMain.aspx?ModId=6&Lang=2&Regid=3", 3)
for reg in range(1, 40):
    st, b = get(f"https://www.pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid={reg}")
    t = re.findall(r"<title>(.*?)</title>", b, re.S)
    if t: out.append(f"reg {reg}: {t[0].strip()[:80]} | items {len(t)-1} | {t[1].strip()[:80] if len(t)>1 else ''}")
for lang in range(3, 25):
    st, b = get(f"https://www.pib.gov.in/RssMain.aspx?ModId=6&Lang={lang}&Regid=3")
    t = re.findall(r"<title>(.*?)</title>", b, re.S)
    if len(t) > 1: out.append(f"lang {lang}: {t[0].strip()[:60]} | {t[1].strip()[:80]}")
b = show("https://www.pib.gov.in/ViewRss.aspx?reg=3&lang=1", 2)
out.append(" rss links: " + " ".join(sorted(set(re.findall(r"RssMain\.aspx\?[^\"'<> ]+", b)))[:40]))
# All India Radio Gujarati (WordPress feeds)
for u in ["https://newsonair.gov.in/gu/feed/", "https://newsonair.gov.in/gu/tag/agriculture/feed/", "https://newsonair.gov.in/gu/category/regional/feed/"]:
    show(u, 6)
# Gujarat government information department, agriculture department, i-Khedut
for u in ["https://gujaratinformation.gujarat.gov.in/", "https://gujaratinformation.gujarat.gov.in/feed", "https://agri.gujarat.gov.in/", "https://ikhedut.gujarat.gov.in/", "https://ikhedut.gujarat.gov.in/iKhedut_Ver2/"]:
    b = show(u, 2)
    out.append(" links: " + " | ".join(sorted(set(re.findall(r'href="([^"]{5,120})"', b)))[:60]))
os.makedirs("data/logs", exist_ok=True)
open("data/logs/probe_gov.txt", "w").write("\n".join(out))
