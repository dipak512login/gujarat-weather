"""One-off probe: can GitHub's servers read the official mandi-price data (Agmarknet via data.gov.in)?
Uses data.gov.in's public sample key, which returns only a few rows; a real key is free."""
import json, os, urllib.parse, urllib.request
H = {"User-Agent": "gujarathavaman.in (contact: gujarathavaman.in@gmail.com)"}
KEY = "579b464db66ec23bdd000001cdd3946e44ce4aad7209ff7b23ac571b"
out = []
def show(u, label):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60)
        b = r.read(300000).decode("utf-8", "replace"); st = r.status
    except Exception as e:
        b, st = "", "ERR " + str(e)[:100]
    out.append(f"\n== {label}\n status {st} len {len(b)}\n {b[:1500]}")
for rid, label in [("9ef84268-d588-465a-a308-a864a43d0070", "current daily price (mandi)"), ("35985678-0d79-46b4-9ed6-6f13308a1d24", "variety-wise daily prices")]:
    q = {"api-key": KEY, "format": "json", "limit": "10", "filters[state.keyword]": "Gujarat"}
    show(f"https://api.data.gov.in/resource/{rid}?" + urllib.parse.urlencode(q), label + " / Gujarat")
show("https://agmarknet.gov.in/", "agmarknet home")
os.makedirs("data/logs", exist_ok=True)
open("data/logs/probe_mandi.txt", "w").write("\n".join(out))
