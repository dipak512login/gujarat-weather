"""Weekly Niño 3.4 from NOAA CPC (wksst9120.for, base 1991-2020), for the monsoon page.

Writes data/enso.json:
  {checked_at, ok, source, weeks: [[YYYY-MM-DD, nino34_anom], ...] from 1 Apr 2026,
   ref: {"1997": [[offset_week, anom], ...], "2015": [...], "2026": [...]}}  # weeks after 1 April of the event year
The file is small and changes once a week (Mondays). Fetched at most once a day; on any failure the last good
copy is kept, so the page never loses its chart.
"""
import datetime as dt
import json
import re

from common import get, now_iso, save

URL = "https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for"
OUT = "data/enso.json"
MON = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}
LINE = re.compile(r"^\s*(\d{2})([A-Z]{3})(\d{4})\s+(.*)$")


def parse(text):
    rows = []
    for ln in text.splitlines():
        m = LINE.match(ln)
        if not m or m.group(2) not in MON:
            continue
        nums = re.findall(r"-?\d+\.\d", m.group(4))
        if len(nums) != 8:
            continue
        d = dt.date(int(m.group(3)), MON[m.group(2)], int(m.group(1)))
        a = float(nums[5])           # Niño 3.4 anomaly
        if -6 < a < 6:
            rows.append((d, a))
    return rows


def main():
    try:
        prev = json.load(open(OUT, encoding="utf-8"))
    except Exception:
        prev = {"ok": False}
    # once a day is plenty for a weekly file
    try:
        last = dt.datetime.fromisoformat(prev.get("checked_at", "2000-01-01T00:00:00+00:00"))
        if prev.get("ok") and (dt.datetime.now(dt.timezone.utc) - last).total_seconds() < 20 * 3600:
            print("fresh enough, skipped")
            return
    except Exception:
        pass
    try:
        rows = parse(get(URL, tries=3, timeout=40, raw=True).decode("ascii", "replace"))
        if len(rows) < 1000:
            raise ValueError(f"only {len(rows)} weeks parsed")
        if rows[-1][0] > dt.date.today() + dt.timedelta(days=7):
            raise ValueError("future week " + rows[-1][0].isoformat())
        ref = {}
        for yr in (1997, 2015, 2026):
            start = dt.date(yr, 4, 1)
            ref[str(yr)] = [[(d - start).days // 7, a] for d, a in rows if start <= d < start + dt.timedelta(days=500)]
        out = {"ok": True, "source": "NOAA CPC weekly OISST v2.1 (wksst9120.for), base 1991-2020", "source_url": URL,
               "weeks": [[d.isoformat(), a] for d, a in rows if d >= dt.date(2026, 4, 1)], "ref": ref,
               "first_week": rows[0][0].isoformat()}
        old = max((r for r in rows if r[0] < dt.date(2026, 4, 1)), key=lambda r: r[1])
        out["prev_record"] = [old[0].isoformat(), old[1]]   # highest week before this event, in the same file
    except Exception as exc:
        print("could not read the weekly file:", type(exc).__name__, str(exc)[:200])
        out = prev
        out["fetch_error"] = f"{type(exc).__name__}: {str(exc)[:160]}"
    out["checked_at"] = now_iso()
    save(OUT, out)


if __name__ == "__main__":
    main()
