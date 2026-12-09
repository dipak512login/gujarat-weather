"""Official disaster and weather alerts for Gujarat, from NDMA's SACHET system (CAP standard).

SACHET publishes alerts from IMD, CWC, INCOIS, state disaster authorities and others
as Common Alerting Protocol (CAP) messages, listed in an all-India RSS feed.

Writes data/alerts.json:
  {"checked_at", "ok", "error"?, "source", "alerts": [ {event, severity, urgency, certainty,
    headline, description, instruction, area, sender, onset, expires, sent, link} ]}
Only alerts that mention Gujarat or a Gujarat district, and have not expired, are kept.
No alert is ever invented: if the feed can't be read, "ok" is false and the list is empty.

LIVE API: WMO-compatible CAP feed, https://sachet.ndma.gov.in/cap_public_website/rss/rss_india.xml
"""
import re
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

from common import get, now_iso, save

FEED = "https://sachet.ndma.gov.in/cap_public_website/rss/rss_india.xml"
NAMES = ["gujarat", "ગુજરાત", "kutch", "kachchh", "ahmedabad", "ahmadabad", "amreli", "anand", "aravalli",
         "banaskantha", "banas kantha", "bharuch", "bhavnagar", "botad", "chhota udaipur", "chhotaudepur",
         "dahod", "dohad", "dang", "devbhoomi", "devbhumi", "dwarka", "gandhinagar", "gir somnath",
         "jamnagar", "junagadh", "kheda", "mahisagar", "mehsana", "mahesana", "morbi", "narmada", "navsari",
         "panchmahal", "panch mahals", "patan", "porbandar", "rajkot", "sabarkantha", "sabar kantha",
         "surat", "surendranagar", "tapi", "vadodara", "valsad", "vav-tharad", "vav tharad", "tharad"]
# Words that also name places outside Gujarat: only count them next to "Gujarat".
AMBIGUOUS = {"patan", "dang", "anand", "narmada", "tapi", "surat"}


def local(tag):
    return tag.rsplit("}", 1)[-1].lower()


def first(el, name):
    for child in el.iter():
        if local(child.tag) == name and (child.text or "").strip():
            return child.text.strip()
    return ""


def is_gujarat(text):
    t = text.lower()
    if "gujarat" in t or "ગુજરાત" in t:
        return True
    return any(n in t for n in NAMES if n not in AMBIGUOUS and n not in ("gujarat", "ગુજરાત"))


def parse_time(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        try:
            return parsedate_to_datetime(s)
        except Exception:
            return None


def parse_cap(xml_bytes):
    root = ET.fromstring(xml_bytes)
    infos = [e for e in root.iter() if local(e.tag) == "info"]
    # prefer an English info block
    info = next((i for i in infos if first(i, "language").lower().startswith("en")), infos[0] if infos else root)
    areas = [first(a, "areadesc") for a in info.iter() if local(a.tag) == "area"]
    return {
        "event": first(info, "event"), "severity": first(info, "severity"), "urgency": first(info, "urgency"),
        "certainty": first(info, "certainty"), "headline": first(info, "headline"),
        "description": first(info, "description"), "instruction": first(info, "instruction"),
        "area": "; ".join(a for a in areas if a), "sender": first(info, "sendername") or first(root, "sender"),
        "onset": first(info, "onset") or first(info, "effective"), "expires": first(info, "expires"),
        "sent": first(root, "sent"), "identifier": first(root, "identifier"),
    }


class Item(dict):
    """A feed item read without a strict XML parser (some feeds contain stray '&')."""


def rss_items(body):
    try:
        rss = ET.fromstring(body)
        items = [e for e in rss.iter() if local(e.tag) == "item"]
        return items if items or local(rss.tag) in ("rss", "rdf", "feed") else None
    except ET.ParseError:
        pass
    text = body.decode("utf-8", "replace")
    blocks = re.findall(r"<item\b.*?</item>", text, flags=re.S | re.I)
    if not blocks:
        return None
    items = []
    for b in blocks:
        el = ET.Element("item")
        for tag in ("title", "link", "description", "pubDate", "author", "guid", "category"):
            m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", b, flags=re.S | re.I)
            if m:
                val = re.sub(r"^<!\[CDATA\[|\]\]>$", "", m.group(1).strip())
                sub = ET.SubElement(el, tag.lower())
                sub.text = val.replace("&amp;", "&")
        items.append(el)
    return items


def main():
    out = {"checked_at": now_iso(), "ok": False, "source": "NDMA SACHET (CAP)", "feed": FEED, "alerts": []}
    try:
        body = get(FEED, raw=True, timeout=45)
    except Exception as exc:
        out["error"] = f"Feed could not be read: {type(exc).__name__}"
        save("data/alerts.json", out)
        return
    items = rss_items(body)
    if items is None:
        snippet = re.sub(r"\s+", " ", body[:6000].decode("utf-8", "replace"))
        out["error"] = "Feed answered but was not RSS"
        out["debug"] = snippet
        save("data/alerts.json", out)
        return
    now = datetime.now(timezone.utc)
    seen = set()
    cap_ok = 0
    for item in items[:250]:
        title, desc, link = first(item, "title"), first(item, "description"), first(item, "link")
        alert = None
        if link:
            try:
                alert = parse_cap(get(link, raw=True, timeout=30, tries=2))
                alert["link"] = link
                cap_ok += 1
            except Exception as exc:
                print("CAP read failed:", link, exc)
            time.sleep(0.15)
        if alert is None:
            alert = {"event": title, "severity": "", "urgency": "", "certainty": "", "headline": title,
                     "description": re.sub(r"<[^>]+>", " ", desc).strip(), "instruction": "", "area": "",
                     "sender": first(item, "author"), "onset": "", "expires": "", "link": link,
                     "sent": first(item, "pubdate"), "identifier": first(item, "guid") or link}
        text = " ".join([title, desc, alert.get("area", ""), alert.get("headline", ""), alert.get("description", "")])
        if not is_gujarat(text):
            continue
        exp = parse_time(alert.get("expires"))
        if exp and exp.tzinfo and exp < now:
            continue
        key = alert.get("identifier") or link or title
        if key in seen:
            continue
        seen.add(key)
        out["alerts"].append(alert)
    out["ok"] = True
    out["feed_items"] = len(items)
    out["cap_read"] = cap_ok
    save("data/alerts.json", out)


if __name__ == "__main__":
    main()
