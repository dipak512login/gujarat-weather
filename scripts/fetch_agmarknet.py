"""Gujarat APMC prices straight from the official data.gov.in resource
"Current Daily Price of Various Commodities from Various Markets (Mandi)" (Agmarknet, DMI, Govt of India),
resource 9ef84268-d588-465a-a308-a864a43d0070, with our own key (GitHub secret AGMARKNET_API_KEY).

Runs twice a day (mandi-prices.yml). The resource only holds the latest day, so we merge:
a yard that reports in this fetch gets its new prices; a yard that does not keeps its last report
(with its real date, shown as "છેલ્લો ભાવ"); reports older than KEEP_DAYS are dropped.

Writes
  data/agmarknet_raw.json  the rows exactly as fetched (Gujarat only), for checking
  data/mandi.json          same shape as before, read by scripts/mandi_page.py
  data/mandi_hist.json     modal price per yard, crop and report date, last 60 days
  data/logs/agmarknet.txt  what happened (never the key)
On a failed or nearly empty fetch the previous files stay as they are.
"""
import datetime as dt
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from agm_names import COMM, REGION, market  # noqa: E402

RES = "9ef84268-d588-465a-a308-a864a43d0070"
UA = "gujarathavaman.in mandi prices (non-commercial; gujarathavaman.in@gmail.com)"
OUT, HIST, RAW, LOG = "data/mandi.json", "data/mandi_hist.json", "data/agmarknet_raw.json", "data/logs/agmarknet.txt"
KEEP_DAYS = 10
lines = []


def log(*a):
    s = " ".join(str(x) for x in a)
    lines.append(s)
    print(s)


def key():
    k = os.environ.get("AGMARKNET_API_KEY", "").strip()
    m = re.search(r"api-key=([0-9a-fA-F]{20,})", k)  # the secret may hold the whole Request URL
    return m.group(1) if m else k


def today_ist():
    return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date()


def fetch(k):
    """All Gujarat rows; if the server stops answering part-way, the rows so far (flag in the log)."""
    rows, off, total, t0 = [], 0, None, time.time()
    while True:
        q = urllib.parse.urlencode({"api-key": k, "format": "json", "filters[state.keyword]": "Gujarat", "limit": 100, "offset": off})
        req = urllib.request.Request(f"https://api.data.gov.in/resource/{RES}?{q}", headers={"User-Agent": UA, "Accept": "application/json"})
        d = None
        for t in range(5):
            try:
                with urllib.request.urlopen(req, timeout=45) as r:
                    d = json.load(r)
                break
            except (urllib.error.URLError, TimeoutError, ValueError, OSError) as e:
                code = getattr(e, "code", None)
                if code in (401, 403) or (t == 4 and not rows):
                    raise
                if t == 4:
                    log(f"server stopped answering at offset {off}; using the {len(rows)} rows fetched (partial)")
                    return rows
                wait = 30 * (t + 1)
                log(f"offset {off}: {type(e).__name__} {code or ''}, waiting {wait}s")
                time.sleep(wait)
        total = int(d.get("total") or 0)
        batch = d.get("records") or []
        if off == 0:
            log(f"total {total}, {len(batch)} rows per request")
        rows += batch
        off += len(batch)
        if not batch or off >= total or off > 30000:
            break
        time.sleep(3)  # stay under the key's rate limit
    log(f"fetched {len(rows)} of {total} rows in {round(time.time() - t0)}s")
    return rows


def num(v):
    try:
        return float(str(v).replace(",", ""))
    except ValueError:
        return None


def ddate(s):
    try:
        return dt.datetime.strptime(str(s).strip(), "%d/%m/%Y").date()
    except ValueError:
        return None


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")[:30]


def convert(rows):
    """Rows -> {yard id: yard dict} for this fetch. Unknown yard or crop names are logged and skipped."""
    td, yards, unk_m, unk_c = today_ist(), {}, set(), set()
    for r in rows:
        mk, cm = str(r.get("market") or "").strip(), str(r.get("commodity") or "").strip()
        d = ddate(r.get("arrival_date"))
        if not d or d > td or (td - d).days > KEEP_DAYS:
            continue
        y = market(mk, r.get("district"))
        if not y:
            unk_m.add((mk, r.get("district")))
            continue
        c = COMM.get(cm)
        if not c:
            unk_c.add(cm)
            continue
        lo, mo, hi = num(r.get("min_price")), num(r.get("modal_price")), num(r.get("max_price"))
        if not (lo and mo and hi) or not (0 < lo <= mo <= hi < 2_000_000):
            continue
        yid, ygu, dist = y
        yd = yards.setdefault(yid, {"id": yid, "gu": ygu, "en": mk.replace(" APMC", ""), "district": dist,
                                     "region": REGION[dist], "region_gu": "", "district_gu": "", "date": d.isoformat(),
                                     "status": "reported", "source": "agmarknet", "crops": [], "_dates": {}})
        yd["_dates"][d.isoformat()] = yd["_dates"].get(d.isoformat(), 0) + 1
        cid, cgu = c
        var = str(r.get("variety") or "").strip()
        kv, kc = re.sub(r"[^a-z]", "", var.lower()), re.sub(r"[^a-z]", "", cm.lower())
        if kv in ("", "other", "local", "faq", "average") or kv in kc or kc in kv or kv[:5] == kc[:5]:
            var = ""  # variety that only repeats the crop name
        yd["crops"].append({"id": cid, "gu": cgu, "variety": var[:40], "lo": round(lo / 5), "mo": round(mo / 5), "hi": round(hi / 5),
                            "_d": d.isoformat(), "_q": (lo, mo, hi)})
    for m, dname in sorted(unk_m):
        log("UNKNOWN market:", m, "|", dname)
    for c in sorted(unk_c):
        log("UNKNOWN commodity:", c)
    out = {}
    for yid, yd in yards.items():
        date = max(yd["_dates"])  # one report date per yard: its newest
        crops, seen = [], {}
        for c in yd["crops"]:
            if c["_d"] != date:
                continue
            base = c["id"]
            n = seen.get(base, 0)
            seen[base] = n + 1
            if n:  # a second variety of the same crop in the same yard
                c["id"] = f"{base}-{slug(c['variety']) or n}"
                if c["id"] in seen:
                    continue
                seen[c["id"]] = 1
            crops.append(c)
        yd["date"], yd["crops"] = date, crops
        if crops:
            out[yid] = yd
    return out


def drop_outliers(yards):
    """A modal price far from the other yards' (5x up or down, with 3+ yards) is a typing slip: drop the row."""
    by = {}
    for y in yards.values():
        for c in y["crops"]:
            by.setdefault(c["id"], []).append(c["mo"])
    for y in yards.values():
        keep = []
        for c in y["crops"]:
            v = by[c["id"]]
            med = statistics.median(v) if len(v) >= 3 else None
            if med and not (med / 5 <= c["mo"] <= med * 5):
                log("dropped outlier:", y["id"], c["id"], c["mo"], "median", med)
                continue
            keep.append(c)
        y["crops"] = keep


def main():
    os.makedirs("data/logs", exist_ok=True)
    k = key()
    if not k:
        log("no AGMARKNET_API_KEY secret")
        return finish()
    try:
        rows = fetch(k)
    except Exception as e:  # noqa: BLE001
        log("fetch failed:", type(e).__name__, getattr(e, "code", ""), "(old prices kept)")
        return finish()
    if len(rows) < 20:
        log("too few rows, old prices kept")
        return finish()
    json.dump({"fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "rows": rows},
              open(RAW, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    new = convert(rows)
    try:
        old = {m["id"]: m for m in json.load(open(OUT, encoding="utf-8")).get("markets", [])}
    except Exception:  # noqa: BLE001
        old = {}
    td = today_ist()
    merged = {}
    for yid, m in old.items():  # keep yards that did not report in this fetch, while recent
        try:
            if (td - dt.date.fromisoformat(m["date"])).days <= KEEP_DAYS and m.get("district") in REGION:
                merged[yid] = m
        except Exception:  # noqa: BLE001
            pass
    for yid, m in new.items():
        if yid in merged and merged[yid]["date"] > m["date"]:
            continue
        merged[yid] = m
    drop_outliers(merged)
    ms = []
    for m in merged.values():
        m.pop("_dates", None)
        for c in m["crops"]:
            c.pop("_d", None)
            c.pop("_q", None)
        if m["crops"]:
            ms.append(m)
    ms.sort(key=lambda m: m["gu"])
    if len(ms) < 5:
        log("only", len(ms), "yards, old prices kept")
        return finish()
    data = {"ok": True, "via": "data.gov.in (Agmarknet)", "updated_at_ist": (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d %H:%M"),
            "unit": "₹ per 20 kg", "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "markets": ms}
    json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    try:
        hist = json.load(open(HIST, encoding="utf-8"))
    except Exception:  # noqa: BLE001
        hist = {}
    for m in ms:
        y = hist.setdefault(m["id"], {})
        for c in m["crops"]:
            y.setdefault(c["id"], {})[m["date"]] = c["mo"]
    cut = (td - dt.timedelta(days=60)).isoformat()
    for y in hist.values():
        for c in list(y):
            y[c] = {d: v for d, v in sorted(y[c].items()) if d >= cut}
            if not y[c]:
                del y[c]
    json.dump(hist, open(HIST, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    log(f"saved {len(ms)} yards ({sum(m['date'] == td.isoformat() for m in ms)} with today's report), {sum(len(m['crops']) for m in ms)} prices")
    finish()


def finish():
    open(LOG, "w", encoding="utf-8").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
