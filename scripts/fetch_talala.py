"""Talala (Gir) yard Kesar mango auction, as kept by Muse in dipak512login/gujarat-mandi-bhav (data/talala/latest.json).

Expected (schema 1):
  {"schema": 1, "season": 2027, "season_start": "2027-04-18" | null, "season_end": null,
   "date": "2027-04-20", "boxes": 10400, "lo": 450, "hi": 1250, "avg": 640 | null, "unit": "10 kg box",
   "source": {"name": "Talala APMC", "url": "https://..."},
   "days": [{"date": "2027-04-20", "boxes": 10400, "lo": 450, "hi": 1250, "avg": null}, ...]}
Output: data/kesar_talala.json (last good copy kept; ok=false with the error when a read fails).
The file is optional: until Muse publishes it, the page shows the season calendar and last season's figures.
"""
import json
import os
import urllib.request
from datetime import datetime, timedelta, timezone

URL = "https://raw.githubusercontent.com/dipak512login/gujarat-mandi-bhav/main/data/talala/latest.json"
UA = {"User-Agent": "gujarathavaman.in (+https://gujarathavaman.in/about/)"}
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "kesar_talala.json")
IST = timezone(timedelta(hours=5, minutes=30))


def ok_day(d):
    try:
        datetime.strptime(d["date"], "%Y-%m-%d")
        return all(isinstance(d.get(k), (int, float)) and d[k] > 0 for k in ("lo", "hi")) and d["lo"] <= d["hi"]
    except Exception:  # noqa: BLE001
        return False


def main():
    now = datetime.now(IST).isoformat(timespec="seconds")
    try:
        prev = json.load(open(OUT, encoding="utf-8"))
    except Exception:  # noqa: BLE001
        prev = {}
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers=UA), timeout=30) as r:
            j = json.loads(r.read().decode("utf-8"))
        if j.get("schema") != 1 or not ok_day(j) or not (j.get("source") or {}).get("url", "").startswith("http"):
            raise ValueError("not a usable schema-1 file (needs date, lo <= hi and a linked source)")
        j["days"] = [d for d in j.get("days") or [] if ok_day(d)]
        out = {"ok": True, "checked_at": now, "data": j}
    except Exception as exc:  # noqa: BLE001
        out = dict(prev) if prev.get("data") else {"data": None}
        out.update({"ok": False, "checked_at": now, "error": f"{type(exc).__name__}: {exc}"[:300]})
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("talala:", "ok " + out["data"]["date"] if out["ok"] else "none (" + out.get("error", "") + ")")


if __name__ == "__main__":
    main()
