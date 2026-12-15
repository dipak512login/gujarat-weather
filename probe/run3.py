"""Find how e-NAM's trade-details page loads its price table (read its page and script files),
then try those addresses once each for Gujarat. Honest user agent; report only."""
import datetime, json, re, urllib.parse, urllib.request
UA = "gujarathavaman.in reachability check (+https://gujarathavaman.in/about/)"
out = []
def get(url, data=None, ref=None, js=False):
    h = {"User-Agent": UA, "Accept": "application/json, text/plain, */*" if js else "*/*"}
    if ref: h["Referer"] = ref
    body = None
    if data is not None:
        if js: body = json.dumps(data).encode(); h["Content-Type"] = "application/json"
        else: body = urllib.parse.urlencode(data).encode(); h["Content-Type"] = "application/x-www-form-urlencoded; charset=UTF-8"; h["X-Requested-With"] = "XMLHttpRequest"
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, data=body, headers=h), timeout=30)
        return r.status, r.headers.get("Content-Type", ""), r.read()
    except Exception as e:
        b = e.read() if hasattr(e, "read") else b""
        return getattr(e, "code", "ERR"), str(e)[:120], b
pages = ["https://enam.gov.in/dashboard/trade-data", "https://enam.gov.in/web/dashboard/trade-data",
         "https://enam.gov.in/web/dashboard/live_price", "https://www.enam.gov.in/web/dashboard/Agm_Enam_ctrl"]
found = set()
for p in pages:
    s, ct, b = get(p); t = b.decode("utf-8", "replace")
    scripts = [urllib.parse.urljoin(p, x) for x in re.findall(r'<script[^>]+src="([^"]+)"', t)]
    out.append(f"## {p}: HTTP {s}, {len(b)} bytes, {len(scripts)} scripts")
    srcs = [(p, t)]
    for sc in scripts:
        if "enam" in urllib.parse.urlparse(sc).netloc:
            s2, _, b2 = get(sc, ref=p); srcs.append((sc, b2.decode("utf-8", "replace")))
    for where, code in srcs:
        for m in re.finditer(r"""(?:url\s*[:=]\s*|fetch\(\s*|\.(?:get|post)\(\s*)[`'"]([^`'"]{4,160})[`'"]""", code):
            u = m.group(1)
            if re.search(r"(?i)trade|price|apmc|state|commod|ajax|api", u):
                found.add((urllib.parse.urljoin(p, u), where.rsplit('/', 1)[-1][:40]))
        for m in re.finditer(r"""[`'"]((?:https?://[^`'"\s]*enam[^`'"\s]*|/[A-Za-z_/\-]*(?:api|Ajax|ajax)[A-Za-z_/\-]*))[`'"]""", code):
            found.add((urllib.parse.urljoin(p, m.group(1)), where.rsplit('/', 1)[-1][:40]))
out.append("\n## Addresses found in page code")
for u, w in sorted(found): out.append(f"- {u}  (in {w})")
today = datetime.date.today(); frm = (today - datetime.timedelta(days=3)).isoformat()
params = {"language": "en", "stateName": "GUJARAT", "apmcName": "-- All APMCs --", "commodityName": "-- All Commodity --", "fromDate": frm, "toDate": today.isoformat()}
out.append("\n## Trying likely price addresses (Gujarat, last 3 days)")
for u, _ in sorted(found):
    if not re.search(r"(?i)trade|price", u): continue
    for mode in ("form", "json", "get"):
        if mode == "get": s, ct, b = get(u + ("&" if "?" in u else "?") + urllib.parse.urlencode(params), ref=pages[0], js=True)
        else: s, ct, b = get(u, params, ref=pages[0], js=(mode == "json"))
        t = b.decode("utf-8", "replace")
        isj = t.lstrip()[:1] in "[{"
        out.append(f"- {mode.upper()} {u}: HTTP {s}, {ct.split(';')[0]}, {len(b)} bytes, json={isj}; start: {t[:260]!r}")
        if isj and len(b) > 200: break
open("probe/results3.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
