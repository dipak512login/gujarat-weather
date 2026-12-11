"""Farmer-related government announcements, from Akashvani (All India Radio) Gujarati news,
the government's public broadcaster. Only the headline, date and link are kept: no rewriting.
PIB and the Gujarat government sites refuse or cannot be reached from GitHub's servers, so they
are not read. Output: data/gov.json (newest first, last 45 days, at most 20 items).
"""
import html
import json
import re
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

from common import save, now_iso

H = {"User-Agent": "gujarathavaman.in news reader (contact: gujarathavaman.in@gmail.com)"}
SEARCH = ["ખેડૂત", "કૃષિ", "કિસાન", "ટેકાના ભાવ", "ખાતર", "પાક નુકસાન"]
KEEP = re.compile(r"ખેડૂત|કૃષિ|કિસાન|ખાતર(?!ી)|પાક|ટેકાના ભાવ|MSP|ખરીદી|સિંચાઈ|પિયત|બિયારણ|ખેડૂ|આઈ-ખેડૂત|i-?khedut|પશુપાલ|સહાય|ખેતી|બાગાયત|મગફળી|કપાસ|ઘઉં|જીરુ|ડાંગર|શેરડી|સુગર|દૂધ|સહકારી")
DROP = re.compile(r"દિવાળી|ક્રિકેટ|ચૂંટણી|સ્વદેશી અપનાવવા")


def read(q):
    u = "https://newsonair.gov.in/gu/?s=" + urllib.parse.quote(q) + "&feed=rss2"
    b = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60).read().decode("utf-8", "replace")
    for it in re.findall(r"<item>(.*?)</item>", b, re.S):
        t = re.search(r"<title>(.*?)</title>", it, re.S)
        l = re.search(r"<link>(.*?)</link>", it, re.S)
        d = re.search(r"<pubDate>(.*?)</pubDate>", it)
        if t and l and d:
            yield html.unescape(re.sub(r"<!\[CDATA\[|\]\]>", "", t.group(1))).strip(), l.group(1).strip(), parsedate_to_datetime(d.group(1).strip())


def main():
    cutoff = datetime.now(timezone.utc) - timedelta(days=45)
    seen, items, errors = set(), [], []
    for q in SEARCH:
        try:
            for title, link, when in read(q):
                key = re.sub(r"\s+|આજે|સાંજે|આવતીકાલે", "", title)[:28]   # near-duplicate headlines
                if link in seen or key in seen or when < cutoff or not KEEP.search(title) or DROP.search(title):
                    continue
                seen.update((link, key))
                items.append({"title": title, "link": link, "date": when.astimezone(timezone(timedelta(hours=5, minutes=30))).isoformat(timespec="minutes")})
        except Exception as e:  # noqa: BLE001
            errors.append(f"{q}: {str(e)[:80]}")
    items.sort(key=lambda x: x["date"], reverse=True)
    out = {"checked_at": now_iso(), "source": "આકાશવાણી સમાચાર (All India Radio Gujarati, newsonair.gov.in)", "items": items[:20], "errors": errors}
    if not items and errors:
        try:  # keep the last good list rather than an empty box when the feed is down
            old = json.load(open("data/gov.json", encoding="utf-8"))
            old.update({"checked_at": out["checked_at"], "errors": errors})
            out = old
        except Exception:  # noqa: BLE001
            pass
    save("data/gov.json", out)
    # Longer archive for the /government-schemes/ page: last 180 days, at most 200 headlines
    try:
        arch = json.load(open("data/gov-archive.json", encoding="utf-8")).get("items", [])
    except Exception:  # noqa: BLE001
        arch = []
    known = {x["link"] for x in arch}
    arch = [x for x in out["items"] if x["link"] not in known] + arch
    old = (datetime.now(timezone.utc) - timedelta(days=180)).isoformat()
    arch = sorted([x for x in arch if x["date"] >= old[:10]], key=lambda x: x["date"], reverse=True)[:200]
    save("data/gov-archive.json", {"updated_at": out["checked_at"], "items": arch})
    print(f"gov: {len(out['items'])} items, errors {len(errors)}")


if __name__ == "__main__":
    main()
