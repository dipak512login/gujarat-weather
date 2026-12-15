"""Show the trade-data page's own script lines that call the server, and try the NamWebSrv service once."""
import json, re, urllib.request
UA = "gujarathavaman.in reachability check (+https://gujarathavaman.in/about/)"
def get(url, data=None, ctype=None, ref="https://enam.gov.in/dashboard/trade-data"):
    h = {"User-Agent": UA, "Accept": "application/json, text/javascript, */*", "Referer": ref}
    if ctype: h["Content-Type"] = ctype
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h), timeout=30); return r.status, r.headers.get("Content-Type", ""), r.read()
    except Exception as e:
        return getattr(e, "code", "ERR"), str(e)[:150], (e.read() if hasattr(e, "read") else b"")
out = []
s, _, b = get("https://enam.gov.in/dashboard/trade-data"); page = b.decode("utf-8", "replace")
inline = re.findall(r"(?is)<script(?![^>]*src)[^>]*>(.*?)</script>", page)
out.append(f"## trade-data page: {len(inline)} inline scripts")
for i, sc in enumerate(inline):
    for ln in sc.splitlines():
        if re.search(r"(?i)ajax|url|NamWebSrv|post|fetch|\.get\(|base_url|stateName|apmc|commod|fromDate", ln):
            out.append(f"- [{i}] {ln.strip()[:300]}")
s, _, b = get("https://enam.gov.in/assest/js/client.js"); cj = b.decode("utf-8", "replace")
out.append("\n## client.js lines with NamWebSrv")
for m in re.finditer(r".{0,200}NamWebSrv.{0,300}", cj):
    out.append("- " + m.group(0).replace("\n", " ")[:500])
out.append("\n## Try NamWebSrv")
for u in ["https://enam.gov.in/NamWebSrv/rest/MastersUpdate/getStates", "http://enam.gov.in/NamWebSrv/rest/MastersUpdate/getStates"]:
    for d, ct in [(None, None), (b"{}", "application/json"), (b"", "application/x-www-form-urlencoded")]:
        s, ct2, bb = get(u, d, ct)
        out.append(f"- {'POST' if d is not None else 'GET'} {u} [{ct}]: HTTP {s}, {ct2.split(';')[0]}, {len(bb)} bytes: {bb[:300]!r}")
open("probe/results4.md", "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out))
