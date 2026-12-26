"""IMD all-India bulletin, Gujarat part, as summarised in dipak512login/gujarat-mandi-bhav (data/imd/latest.json).

Writes data/imd_bulletin.json:
  {checked_at, ok, via, source, source_url, issue_date, issue_time_ist, status, warnings:[{date, warning}],
   systems:[{name, name_gu?, where_gu?, detail?}], why_gu?, temperature_gu?, error?}

Checks before use: the issue date must parse and must not be in the future (India time). If the file cannot be
read or fails a check, the last good copy is kept (with ok as it was) and only checked_at/fetch_error change,
so the page can still label it by its own issue date.
"""
import datetime as dt
import json
import re

from common import get, now_iso, save

URL = "https://raw.githubusercontent.com/dipak512login/gujarat-mandi-bhav/main/data/imd/latest.json"
OUT = "data/imd_bulletin.json"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def today_ist():
    return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date().isoformat()


def clean(j):
    if not isinstance(j, dict):
        raise ValueError("not an object")
    issue = str(j.get("issue_date") or "")
    if not DATE.match(issue):
        raise ValueError("bad issue_date")
    if issue > today_ist():
        raise ValueError("issue_date in the future: " + issue)
    g = j.get("gujarat") or {}
    warns = []
    for w in g.get("warnings") or []:
        d = str((w or {}).get("date") or "")
        if not DATE.match(d):
            continue
        text = w.get("warning")
        item = {"date": d, "warning": (str(text).strip()[:400] if text else None)}
        for k in ("type", "area", "text_gu"):  # optional structured fields, if Muse adds them
            if w.get(k):
                item[k] = w[k] if isinstance(w[k], list) else str(w[k])[:300]
        warns.append(item)
    systems = []
    for s in j.get("systems") or []:
        if isinstance(s, dict) and s.get("name"):
            systems.append({k: str(s[k])[:300] for k in ("name", "name_gu", "where_gu", "detail") if s.get(k)})
    out = {
        "ok": True,
        "via": "github.com/dipak512login/gujarat-mandi-bhav",
        "source": str(j.get("source") or "IMD")[:120],
        "source_url": str(j.get("source_url") or "")[:300],
        "issue_date": issue,
        "issue_time_ist": str(j.get("issue_time_ist") or "")[:5],
        "status": str(j.get("status") or ""),
        "warnings": warns,
        "systems": systems[:6],
    }
    for k in ("why_gu", "temperature_gu"):
        v = j.get(k) or g.get(k)
        if v:
            out[k] = str(v)[:400]
    return out


def main():
    try:
        prev = json.load(open(OUT, encoding="utf-8"))
    except Exception:
        prev = {"ok": False}
    try:
        out = clean(get(URL, tries=3, timeout=30))
    except Exception as exc:
        print("could not use the bulletin:", type(exc).__name__, str(exc)[:200])
        out = prev
        out["fetch_error"] = f"{type(exc).__name__}: {str(exc)[:160]}"
    out["checked_at"] = now_iso()
    save(OUT, out)


if __name__ == "__main__":
    main()
