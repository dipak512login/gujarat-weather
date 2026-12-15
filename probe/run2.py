"""Second check: can we read e-NAM's Gujarat price table, and what do the reachable yards' rate pages look like?
One request per page, honest user agent, nothing stored except a short report."""
import datetime, html, json, re, urllib.parse, urllib.request
UA = "gujarathavaman.in reachability check (+https://gujarathavaman.in/about/)"
out = []
def get(url, data=None, ref=None):
    h = {"User-Agent": UA, "Accept": "*/*"}
    if ref: h["Referer"] = ref
    if data is not None:
        h["Content-Type"] = "application/x-www-form-urlencoded; charset=UTF-8"; h["X-Requested-With"] = "XMLHttpRequest"
        data = urllib.parse.urlencode(data).encode()
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h), timeout=30)
        return r.status, r.headers.get("Content-Type", ""), r.read()
    except Exception as e:
        return getattr(e, "code", "ERR"), str(e)[:120], b""
def text(b):
    t = b.decode("utf-8", "replace")
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", t); t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()

today = datetime.date.today(); frm = (today - datetime.timedelta(days=4)).isoformat()
out.append("## e-NAM")
ref = "https://enam.gov.in/web/dashboard/live_price"
for name, url, data in [
    ("trade_data_list (Gujarat, last 4 days)", "https://enam.gov.in/web/Ajax_ctrl/trade_data_list",
     {"language": "en", "stateName": "GUJARAT", "apmcName": "-- Select APMCs --", "commodityName": "-- Select Commodity --", "fromDate": frm, "toDate": today.isoformat()}),
    ("states list", "https://enam.gov.in/web/Ajax_ctrl/states_name", {"language": "en"}),
]:
    s, ct, b = get(url, data, ref)
    out.append(f"- **{name}**: HTTP {s}, {ct}, {len(b)} bytes")
    try:
        j = json.loads(b)
        rows = j.get("data") if isinstance(j, dict) else j
        out.append(f"  - JSON ok, keys: {list(j)[:8] if isinstance(j, dict) else 'list'}; rows: {len(rows) if hasattr(rows,'__len__') else '?'}")
        if rows and isinstance(rows, list):
            out.append("  - sample rows: " + json.dumps(rows[:3], ensure_ascii=False)[:900])
            ap = sorted({r.get("apmc", "") for r in rows if isinstance(r, dict)})
            out.append(f"  - Gujarat APMCs in data ({len(ap)}): " + ", ".join(ap)[:900])
            cm = sorted({r.get("commodity", "") for r in rows if isinstance(r, dict)})
            out.append(f"  - commodities ({len(cm)}): " + ", ".join(cm)[:600])
    except Exception:
        out.append("  - not JSON; start: " + text(b)[:300])
s, ct, b = get(ref)
out.append(f"- live_price page: HTTP {s}; ajax urls found: " + ", ".join(sorted(set(re.findall(r"Ajax_ctrl/[a-zA-Z_]+", b.decode('utf-8','replace')))))[:400])

out.append("\n## Yards")
for name, home in [("Unjha", "https://apmcunjha.com/"), ("Rajkot", "https://www.apmcrajkot.com/"), ("Ahmedabad", "https://www.apmcahmedabad.com/"),
                   ("Surat", "https://www.apmcsurat.com/"), ("Deesa", "https://www.apmcdeesa.com/"), ("Palanpur", "https://www.apmcpalanpur.com/")]:
    s, ct, b = get(home)
    page = b.decode("utf-8", "replace")
    links = []
    for href, label in re.findall(r'(?is)<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', page):
        lab = text(label.encode())[:60]
        if re.search(r"(?i)rate|bhav|price|ભાવ|daily|market|report|આવક", href + " " + lab):
            links.append((urllib.parse.urljoin(home, href), lab))
    uniq = {}
    for u, l in links:
        uniq.setdefault(u, l)
    links = list(uniq.items())[:6]
    out.append(f"### {name} ({home}) HTTP {s}")
    out.append("- rate-like links: " + "; ".join(f"{l} → {u}" for u, l in links)[:700])
    for u, l in links[:3]:
        s2, ct2, b2 = get(u)
        t = text(b2)
        nums = len(re.findall(r"\b\d{3,5}\b", t))
        pdf = re.findall(r'href="([^"]+\.pdf)"', b2.decode("utf-8", "replace"), re.I)[:3]
        img = len(re.findall(r"<img", b2.decode("utf-8", "replace"), re.I))
        out.append(f"  - {u}: HTTP {s2}, {ct2.split(';')[0]}, numbers≈{nums}, tables={b2.count(b'<table')}, pdfs={pdf}, images={img}")
        m = re.search(r"(?i)(date|તારીખ|ભાવ|rate).{0,400}", t)
        out.append("    - text: " + (m.group(0) if m else t[:300])[:400])
open("probe/results2.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
