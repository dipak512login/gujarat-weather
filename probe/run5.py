"""Call e-NAM's trade table exactly as its own page does (same base address, same session cookie, same fields)."""
import http.cookiejar, json, re, urllib.parse, urllib.request
UA = "gujarathavaman.in reachability check (+https://gujarathavaman.in/about/)"
cj = http.cookiejar.CookieJar(); op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
PAGE = "https://enam.gov.in/dashboard/trade-data"
def req(url, data=None):
    h = {"User-Agent": UA, "Referer": PAGE, "Accept": "application/json, text/javascript, */*; q=0.01"}
    body = None
    if data is not None:
        body = urllib.parse.urlencode(data).encode(); h["Content-Type"] = "application/x-www-form-urlencoded; charset=UTF-8"; h["X-Requested-With"] = "XMLHttpRequest"
    try:
        r = op.open(urllib.request.Request(url, data=body, headers=h), timeout=40); return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return getattr(e, "code", "ERR"), (e.read().decode("utf-8", "replace") if hasattr(e, "read") else str(e))
out = []
s, page = req(PAGE)
val = lambda i: (re.search(r'id="%s"[^>]*value="([^"]*)"' % i, page) or re.search(r'value="([^"]*)"[^>]*id="%s"' % i, page) or [None, None])[1]
base, prev = val("base_url"), val("previous_date")
hidden = re.findall(r'<input[^>]+type="hidden"[^>]*>', page)
out.append(f"page HTTP {s}; base_url={base!r}; previous_date={prev!r}; cookies={[c.name for c in cj]}")
out.append("hidden inputs: " + " | ".join(h[:160] for h in hidden[:12]))
base = base or "https://enam.gov.in/web/"
s, t = req(base + "ajax_ctrl/states_name", {"language": "en"})
out.append(f"\nstates_name: HTTP {s}, {len(t)} chars: {t[:400]}")
gs = None
try:
    j = json.loads(t); rows = j.get("data", j) if isinstance(j, dict) else j
    for r in rows:
        if "GUJ" in json.dumps(r, ensure_ascii=False).upper(): gs = r; break
except Exception: pass
out.append(f"Gujarat entry: {gs}")
sname = (gs or {}).get("state_name", "GUJARAT"); sid = (gs or {}).get("state_id", "")
for fields in [{"state_id": sid, "language": "en"}, {"stateName": sname, "language": "en"}]:
    s, t = req(base + "Ajax_ctrl/apmc_list", fields); out.append(f"\napmc_list {fields}: HTTP {s}, {len(t)} chars: {t[:600]}")
for fd in [prev, None]:
    d = fd or ""
    data = {"language": "en", "stateName": sname, "apmcName": "-- Select APMCs --", "commodityName": "-- Select Commodity --", "fromDate": d, "toDate": d}
    s, t = req(base + "Ajax_ctrl/trade_data_list", data)
    out.append(f"\ntrade_data_list {data}: HTTP {s}, {len(t)} chars")
    try:
        j = json.loads(t); rows = j.get("data", j) if isinstance(j, dict) else j
        out.append(f"  JSON keys {list(j)[:6] if isinstance(j, dict) else 'list'}; rows {len(rows)}")
        out.append("  sample: " + json.dumps(rows[:4], ensure_ascii=False)[:1200])
        ap = sorted({r.get("apmc") for r in rows if isinstance(r, dict)}); cm = sorted({r.get("commodity") for r in rows if isinstance(r, dict)})
        out.append(f"  APMCs ({len(ap)}): {', '.join(map(str, ap))[:1000]}")
        out.append(f"  commodities ({len(cm)}): {', '.join(map(str, cm))[:600]}")
        break
    except Exception as e:
        out.append(f"  not JSON ({e}); start: {t[:300]!r}")
open("probe/results5.md", "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out))
