"""One-off probe (round 2): public feeds of farmer announcements that GitHub's servers may read.
Identifies itself honestly; sites that refuse us (PIB, Gujarat government sites) are left alone."""
import os
import re
import urllib.parse
import urllib.request

H = {"User-Agent": "gujarathavaman.in news reader (contact: gujarathavaman.in@gmail.com)"}
out = []


def show(u, n=8, t=90):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=t)
        b = r.read(600000).decode("utf-8", "replace")
        st = r.status
    except Exception as e:  # noqa: BLE001
        b, st = "", "ERR " + str(e)[:90]
    items = re.findall(r"<item>(.*?)</item>", b, re.S)[:n]
    rows = []
    for it in items:
        ti = re.search(r"<title>(.*?)</title>", it, re.S)
        d = re.search(r"<pubDate>(.*?)</pubDate>", it)
        l = re.search(r"<link>(.*?)</link>", it, re.S)
        rows.append(f"{(d.group(1) if d else '')[:16]} | {(ti.group(1) if ti else '').strip()[:110]} | {(l.group(1) if l else '').strip()[:90]}")
    out.append(f"\n== {u}\n status {st} len {len(b)} items {len(items)}\n " + "\n ".join(rows))


show("https://newsonair.gov.in/gu/feed/")
show("https://newsonair.gov.in/gu/?s=" + urllib.parse.quote("ખેડૂત") + "&feed=rss2")
q = lambda s, hl="gu", ceid="IN:gu": f"https://news.google.com/rss/search?q={urllib.parse.quote(s)}&hl={hl}&gl=IN&ceid={ceid}"
show(q("site:gujaratinformation.gujarat.gov.in ખેડૂત"))
show(q("site:gujaratinformation.gujarat.gov.in when:7d"))
show(q("site:pib.gov.in farmers when:7d", "en-IN", "IN:en"))
show(q("site:newsonair.gov.in ખેડૂત"))
os.makedirs("data/logs", exist_ok=True)
open("data/logs/probe_gov.txt", "w").write("\n".join(out))
