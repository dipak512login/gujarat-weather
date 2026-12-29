# NOT USED since 29 Dec 2026: prices come from scripts/fetch_agmarknet.py (data.gov.in, own key). Kept as a fallback.
"""APMC prices for 15 Gujarat yards from dipak512login/gujarat-mandi-bhav (data/latest.json, Agmarknet based).

Writes
  data/mandi.json       the latest good copy, checked: every yard has a real report date (not in the future),
                        every crop row has min <= modal <= max (per 20 kg); rows that fail are dropped, yards with
                        no prices are dropped.
  data/mandi_hist.json  modal price per yard, crop and REPORT date (not fetch date), last 60 days, for the
                        "change since last report" and weekly trend lines. Never invented: a day appears only
                        when a yard reported that day.
On any failure the previous files stay as they are.
"""
import datetime as dt
import json
import re

from common import get, now_iso, save

URL = "https://raw.githubusercontent.com/dipak512login/gujarat-mandi-bhav/main/data/latest.json"
OUT, HIST = "data/mandi.json", "data/mandi_hist.json"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SLUG = re.compile(r"^[a-z0-9-]{2,40}$")


def today_ist():
    return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date().isoformat()


def clean(j):
    if not isinstance(j, dict) or not isinstance(j.get("markets"), list):
        raise ValueError("no markets list")
    td, out = today_ist(), []
    for m in j["markets"]:
        d = str(m.get("date") or "")
        if m.get("status") in ("no-prices-yet", "pending") or not DATE.match(d) or d > td:
            continue
        if not SLUG.match(str(m.get("id") or "")):
            continue
        crops = []
        for c in m.get("crops") or []:
            try:
                lo, mo, hi = float(c["min_20kg"]), float(c["modal_20kg"]), float(c["max_20kg"])
            except Exception:  # noqa: BLE001
                continue
            if not (0 < lo <= mo <= hi < 100000) or not SLUG.match(str(c.get("id") or "")):
                continue
            crops.append({"id": c["id"], "gu": str(c.get("crop_gu") or c["id"])[:40],
                          "variety": str(c.get("variety") or "")[:40], "lo": round(lo), "mo": round(mo), "hi": round(hi)})
        if not crops:
            continue
        out.append({"id": m["id"], "gu": str(m.get("apmc_gu") or m["id"])[:40], "en": str(m.get("apmc_en") or m["id"].replace("-", " ").title())[:40],
                    "district": str(m.get("district_id") or ""), "region": str(m.get("region_id") or ""), "region_gu": str(m.get("region_gu") or "")[:30],
                    "district_gu": str(m.get("district_gu") or "")[:30],
                    "date": d, "status": str(m.get("status") or ""), "source": str(m.get("source") or "agmarknet")[:30],
                    "crops": crops})
    if len(out) < 5:
        raise ValueError(f"only {len(out)} usable yards")
    return {"ok": True, "via": "github.com/dipak512login/gujarat-mandi-bhav", "updated_at_ist": str(j.get("updated_at_ist") or "")[:16],
            "unit": "₹ per 20 kg", "markets": out}


def add_history(hist, data):
    for m in data["markets"]:
        y = hist.setdefault(m["id"], {})
        for c in m["crops"]:
            y.setdefault(c["id"], {})[m["date"]] = c["mo"]
    cut = (dt.date.fromisoformat(today_ist()) - dt.timedelta(days=60)).isoformat()
    for y in hist.values():
        for c in list(y):
            y[c] = {d: v for d, v in sorted(y[c].items()) if d >= cut}
            if not y[c]:
                del y[c]
    return hist


def main():
    try:
        hist = json.load(open(HIST, encoding="utf-8"))
    except Exception:  # noqa: BLE001
        hist = {}
    try:
        data = clean(get(URL, tries=3, timeout=30))
    except Exception as exc:  # noqa: BLE001
        print("could not use the mandi feed:", type(exc).__name__, str(exc)[:200])
        return
    data["checked_at"] = now_iso()
    save(OUT, data)
    save(HIST, add_history(hist, data))


if __name__ == "__main__":
    main()
