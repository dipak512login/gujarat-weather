"""One-off test of the official data.gov.in mandi resource (9ef84268...) with our own key.
Reads the key from the AGMARKNET_API_KEY secret, never prints it, writes only a summary."""
import json, os, sys, time, urllib.parse, urllib.request, collections
KEY = os.environ.get("AGMARKNET_API_KEY", "").strip()
RES = "9ef84268-d588-465a-a308-a864a43d0070"
UA = "gujarathavaman.in mandi test (non-commercial; gujarathavaman.in@gmail.com)"
out = []
def log(*a): out.append(" ".join(str(x) for x in a)); print(*a)
def get(params):
    q = urllib.parse.urlencode({"api-key": KEY, "format": "json", **params})
    req = urllib.request.Request(f"https://api.data.gov.in/resource/{RES}?{q}", headers={"User-Agent": UA})
    for t in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except (TimeoutError, urllib.error.URLError) as e:
            if isinstance(e, urllib.error.HTTPError) and e.code != 429 or t == 2: raise
            log("retry after", type(e).__name__, getattr(e, "code", ""))
            time.sleep(20 * (t + 1))
def probe(label, params, ua=UA):
    q = urllib.parse.urlencode({"api-key": KEY, "format": "json", **params})
    req = urllib.request.Request(f"https://api.data.gov.in/resource/{RES}?{q}", headers={"User-Agent": ua, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: b = r.read(400); log(label, r.status, b[:300].decode("utf8","replace").replace(KEY,"KEY"))
    except urllib.error.HTTPError as e:
        b = e.read(500).decode("utf8","replace").replace(KEY,"KEY"); log(label, "HTTP", e.code, dict(list(e.headers.items())[:8]), b[:400])
    except Exception as e: log(label, "ERR", type(e).__name__, str(e)[:200])
import urllib.error
if KEY:
    log("key length", len(KEY), "looks hex", all(c in "0123456789abcdef" for c in KEY.lower()))
    log("shape: http", KEY.lower().startswith("http"), "| has api-key=", "api-key=" in KEY, "| curl", KEY.lower().startswith("curl"), "| spaces", KEY.count(" "), "| newlines", KEY.count("\n"), "| dots", KEY.count("."), "| &", KEY.count("&"), "| quotes", KEY.count("'")+KEY.count('"'))
    import re
    m = re.search(r"api-key=([0-9a-fA-F]{20,})", KEY)
    if m:
        KEY = m.group(1); log("found a key inside the secret, length", len(KEY))
    time.sleep(30)
if not KEY:
    log("NO KEY: secret AGMARKNET_API_KEY is not set"); 
else:
    recs, total = [], None
    t0=time.time()
    try: d=get({"limit": 100}); log("unfiltered 100 ok in", round(time.time()-t0), "s; total", d.get("total"), "states", sorted({r.get("state") for r in d.get("records",[])}))
    except Exception as e: log("unfiltered ERR", type(e).__name__)
    for flt in ("filters[state.keyword]",):
        try:
            recs, off = [], 0
            while True:
                d = get({flt: "Gujarat", "limit": 100, "offset": off})
                total = d.get("total"); batch = d.get("records", [])
                recs += batch; off += len(batch)
                log("page", off, "of", total, round(time.time()-t0), "s")
                if not batch or off >= int(total or 0) or off > 20000: break
                time.sleep(4)
            log("filter", flt, "total", total, "got", len(recs))
            if recs: break
        except Exception as e:
            log("filter", flt, "ERROR", type(e).__name__, str(e)[:200])
    if recs:
        log("fields", sorted(recs[0].keys()))
        dates = collections.Counter(r.get("arrival_date") for r in recs)
        mk = collections.Counter(r.get("market") for r in recs)
        cm = collections.Counter(r.get("commodity") for r in recs)
        log("dates", dates.most_common(6))
        log("markets", len(mk), mk.most_common(60))
        log("commodities", len(cm), cm.most_common(40))
        for r in recs[:5]: log("sample", {k: r.get(k) for k in ("district","market","commodity","variety","arrival_date","min_price","max_price","modal_price")})
        for name in ("Rajkot", "Gondal", "Unjha", "Amreli"):
            for r in recs:
                if name.lower() in str(r.get("market","")).lower() and "cotton" in str(r.get("commodity","")).lower():
                    log("check", r.get("market"), r.get("commodity"), r.get("arrival_date"), r.get("modal_price")); break
os.makedirs("data/logs", exist_ok=True)
open("data/logs/agmarknet_test.txt", "w").write("\n".join(out) + "\n")
