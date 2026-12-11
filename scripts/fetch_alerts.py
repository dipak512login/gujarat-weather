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
NAMES += ["કચ્છ", "અમદાવાદ", "અમરેલી", "આણંદ", "અરવલ્લી", "બનાસકાંઠા", "ભરૂચ", "ભાવનગર", "બોટાદ",
          "છોટા ઉદેપુર", "દાહોદ", "ડાંગ", "દ્વારકા", "ગાંધીનગર", "ગીર સોમનાથ", "જામનગર", "જૂનાગઢ", "ખેડા",
          "મહીસાગર", "મહેસાણા", "મોરબી", "નર્મદા", "નવસારી", "પંચમહાલ", "પાટણ", "પોરબંદર", "રાજકોટ",
          "સાબરકાંઠા", "સુરત", "સુરેન્દ્રનગર", "તાપી", "વડોદરા", "વલસાડ", "થરાદ"]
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
    lat, lon = centroid(info)
    return {
        "event": first(info, "event"), "severity": first(info, "severity"), "urgency": first(info, "urgency"),
        "certainty": first(info, "certainty"), "headline": first(info, "headline"),
        "description": first(info, "description"), "instruction": first(info, "instruction"),
        "area": "; ".join(a for a in areas if a), "sender": first(info, "sendername") or first(root, "sender"),
        "onset": first(info, "onset") or first(info, "effective"), "expires": first(info, "expires"),
        "sent": first(root, "sent"), "identifier": first(root, "identifier"), "lat": lat, "lon": lon,
    }


def centroid(info):
    """Rough centre of a CAP area: mean of polygon points, or a circle's centre."""
    pts = []
    for el in info.iter():
        name = local(el.tag)
        txt = (el.text or "").strip()
        if not txt:
            continue
        if name == "polygon":
            for pair in txt.split():
                try:
                    a, b = pair.split(",")[:2]
                    pts.append((float(a), float(b)))
                except ValueError:
                    pass
        elif name == "circle":
            try:
                a, b = txt.split()[0].split(",")[:2]
                pts.append((float(a), float(b)))
            except ValueError:
                pass
    if not pts:
        return None, None
    return round(sum(p[0] for p in pts) / len(pts), 2), round(sum(p[1] for p in pts) / len(pts), 2)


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
        return html_items(text)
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


def html_items(text):
    """SACHET sometimes serves the feed as an HTML page: one link per CAP file, then its date."""
    found = re.findall(r'<a href="([^"]*FetchXMLFile\?identifier=[^"]+)">(.*?)</a>.*?<span class="comments">(.*?)</span>',
                       text, flags=re.S | re.I)
    if not found:
        return None
    items = []
    for link, title, date in found:
        el = ET.Element("item")
        for tag, val in (("link", link), ("title", title), ("pubdate", date), ("guid", link)):
            sub = ET.SubElement(el, tag)
            sub.text = re.sub(r"\s+", " ", val.replace("&amp;", "&")).strip()
        items.append(el)
    return items


FEEDS = [  # (source tag, feed URL)
    ("SACHET", FEED),
    ("IMD", "https://cap-sources.s3.amazonaws.com/in-imd-en/rss.xml"),  # IMD's own CAP feed
]


def read_feed(tag, url, out, seen, now):
    """Read one CAP feed; append Gujarat alerts to out["alerts"]. Returns a status dict."""
    st = {"source": tag, "feed": url, "ok": False}
    try:
        body = get(url, raw=True, timeout=45)
    except Exception as exc:
        st["error"] = f"Feed could not be read: {type(exc).__name__}"
        return st
    items = rss_items(body)
    if items is None:
        st["error"] = "Feed answered but was not RSS"
        st["debug"] = re.sub(r"\s+", " ", body[:200].decode("utf-8", "replace"))
        return st
    cap_ok = 0
    for item in items[:300]:
        title, desc, link = first(item, "title"), first(item, "description"), first(item, "link")
        pub = parse_time(first(item, "pubdate") or first(item, "updated") or first(item, "published"))
        if pub and pub.tzinfo and (now - pub).days > 4:
            continue
        if not link:
            for l in item.iter():
                if local(l.tag) == "link" and l.get("href"):
                    link = l.get("href")
                    break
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
        key = (alert.get("headline") or "", alert.get("area") or "", alert.get("expires") or "") if tag != "SACHET" else alert.get("identifier") or link
        if key in seen or (alert.get("identifier") and alert.get("identifier") in seen):
            continue
        seen.add(key)
        if alert.get("identifier"):
            seen.add(alert["identifier"])
        alert["src"] = tag
        out["alerts"].append(alert)
    st.update(ok=True, feed_items=len(items), cap_read=cap_ok)
    return st


def main():
    out = {"checked_at": now_iso(), "ok": False, "source": "NDMA SACHET + IMD (CAP)", "alerts": [], "feeds": []}
    now = datetime.now(timezone.utc)
    seen = set()
    for tag, url in FEEDS:
        out["feeds"].append(read_feed(tag, url, out, seen, now))
    out["ok"] = any(f["ok"] for f in out["feeds"])
    # Weather warnings only: drop forest-fire alerts from the Forest Survey of India (FSI).
    # They cover all of Gujarat, are in English and come almost weekly in the dry season.
    is_fire = lambda x: (x.get("sender") or "").strip().upper() == "FSI" or "forest fire" in f"{x.get('event', '')} {x.get('headline', '')}".lower()
    dropped = [x for x in out["alerts"] if is_fire(x)]
    out["alerts"] = [x for x in out["alerts"] if not is_fire(x)]
    out["dropped_forest_fire"] = len(dropped)
    if not out["ok"]:
        out["error"] = "; ".join(f"{f['source']}: {f.get('error')}" for f in out["feeds"])
    save("data/alerts.json", out)


if __name__ == "__main__":
    main()
