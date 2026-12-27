"""Official IMD (India Meteorological Department) information for Gujarat.

Writes data/imd.json:
  observed   today's 08:30 IST report of IMD stations in Gujarat (Met Centre Ahmedabad):
             max/min temperature with departure from normal, humidity, rainfall
  documents  latest official PDFs from Met Centre Ahmedabad (daily bulletin, agromet bulletin,
             extended range) with the issue date read from the PDF when possible
Nothing is invented: anything that can't be read is reported as not available.
"""
import io
import re
import urllib.request
from html.parser import HTMLParser

import json
import datetime as _dt

from common import UA, get, now_iso, save

OBS_URL = "https://mausam.imd.gov.in/imd_latest/contents/Todaysweather_mc.php?id=9"
DOCS = [
    ("daily", "https://mausam.imd.gov.in/ahmedabad/mcdata/daily.pdf"),
    ("daily_report", "https://mausam.imd.gov.in/ahmedabad/mcdata/daily_report.pdf"),
    ("agromet", "https://mausam.imd.gov.in/ahmedabad/mcdata/agromet.pdf"),
    ("extended", "https://mausam.imd.gov.in/ahmedabad/mcdata/extended.pdf"),
]
AWS_URL = "http://aws.imd.gov.in:8091/state/GUJARAT"


class Tables(HTMLParser):
    """Collect every table row as a list of cell texts."""

    def __init__(self):
        super().__init__()
        self.rows, self.row, self.cell, self.in_cell = [], None, [], False

    # IMD pages often leave out </td> and </tr>, so a new cell or row also closes the previous one.
    def _cell_end(self):
        if self.row is not None and self.in_cell:
            self.row.append(re.sub(r"\s+", " ", "".join(self.cell)).strip())
            self.in_cell = False

    def _row_end(self):
        self._cell_end()
        if self.row is not None and any(self.row):
            self.rows.append(self.row)
        self.row = None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self._row_end()
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self._cell_end()
            self.in_cell, self.cell = True, []

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self._cell_end()
        elif tag in ("tr", "table", "tbody"):
            self._row_end()

    def handle_data(self, data):
        if self.in_cell:
            self.cell.append(data)


def num(s):
    m = re.search(r"-?\d+(\.\d+)?", s or "")
    return float(m.group()) if m else None


def observed():
    html = get(OBS_URL, raw=True, timeout=60).decode("utf-8", "replace")
    p = Tables()
    p.feed(html)
    p.close()
    p._row_end()
    stations = []
    for r in p.rows:
        if len(r) < 7 or not re.fullmatch(r"[A-Z][A-Z .()&-]{2,}", r[0] or ""):
            continue
        if r[0] in ("STATION", "STATION NAME"):
            continue
        mx_date = re.search(r"\((\d{1,2}/\d{1,2})\)", r[1])
        stations.append({"station": r[0].title(), "max": num(r[1].split("(")[0]), "max_date": mx_date.group(1) if mx_date else None,
                         "max_dep": num(r[2]), "min": num(r[3]), "min_dep": num(r[4]),
                         "rh0830": num(r[5]), "rh1730": num(r[6]),
                         "rain": (r[7] if len(r) > 7 else "").strip() or None, "cells": len(r)})
        st = stations[-1]
        if st["max"] is not None and st["min"] is not None and st["min"] >= st["max"]:
            st["min"] = st["min_dep"] = None   # impossible pair: the row did not parse as expected
    m = re.search(r"(\d{4}-\d{2}-\d{2})", html) or re.search(r"(\d{2}[-/.]\d{2}[-/.]\d{4})", html)
    return {"ok": bool(stations), "url": OBS_URL, "date": m.group(1) if m else None, "stations": stations,
            "header_sample": [r for r in p.rows if r and "station" in " ".join(r).lower()][:2],
            # what the page looked like, so a failed read can be diagnosed from data/imd.json
            "diag": {"bytes": len(html), "tables": html.lower().count("<table"), "rows": len(p.rows),
                     "first_rows": p.rows[:3], "title": (re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I) or [None, None])[1]}}


def pdf_info(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        body, lm = resp.read(), resp.headers.get("Last-Modified")
    info = {"url": url, "ok": body[:4] == b"%PDF", "last_modified": lm, "bytes": len(body)}
    try:
        from pypdf import PdfReader
        text = PdfReader(io.BytesIO(body)).pages[0].extract_text() or ""
        t = re.sub(r"[ \t]+", " ", text)
        m = (re.search(r"[Ii]ssued\s*on[:\s]*(\d{1,2}[-./]\d{1,2}[-./]\d{2,4})", t)
             or re.search(r"[Dd]ate(?:\s*of\s*issue)?[:\s]*(\d{1,2}[-./]\d{1,2}[-./]\d{2,4})", t)
             or re.search(r"(\d{1,2}[-./]\d{1,2}[-./]20\d{2})", t))
        info["issued"] = m.group(1) if m else None
        b = re.search(r"[Bb]ulletin\s*[Nn]o\.?\s*[:\-]?\s*([\w/.-]+)", t)
        info["bulletin_no"] = b.group(1) if b else None
    except Exception as exc:
        info["text_error"] = type(exc).__name__
    return info


def aws_test():
    try:
        req = urllib.request.Request(AWS_URL, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read(400000)
            return {"ok": True, "status": resp.status, "type": resp.headers.get("Content-Type"), "bytes": len(body),
                    "snippet": re.sub(r"\s+", " ", body[:600].decode("utf-8", "replace"))}
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {str(exc)[:120]}"}


SHARED_OBS = "https://raw.githubusercontent.com/dipak512login/gujarat-mandi-bhav/main/data/imd/observed.json"


def shared_observed():
    """The same IMD Ahmedabad page, as read and kept by the shared repo; turned into this file's station format."""
    try:
        req = urllib.request.Request(SHARED_OBS, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as resp:
            j = json.loads(resp.read().decode("utf-8"))
        sts = []
        for s in j.get("stations") or []:
            r = s.get("rain_mm")
            md = str(s.get("max_date") or "")
            sts.append({"station": s.get("station"), "max": s.get("max"), "max_date": (md[8:10] + "/" + md[5:7]) if len(md) == 10 else md,
                        "max_dep": s.get("max_dep"), "min": s.get("min"), "min_dep": s.get("min_dep"),
                        "rh0830": s.get("rh0830"), "rh1730": s.get("rh1730"),
                        "rain": "NIL" if r == 0 else ("" if r is None else str(r))})
        return {"ok": bool(sts and j.get("report_date")), "url": j.get("source_url") or OBS_URL, "date": j.get("report_date"),
                "stations": sts, "via": "github.com/dipak512login/gujarat-mandi-bhav"}
    except Exception as exc:
        return {"ok": False, "error": type(exc).__name__}


def main():
    out = {"checked_at": now_iso(), "source": "India Meteorological Department, Met Centre Ahmedabad"}
    try:
        out["observed"] = observed()
    except Exception as exc:
        out["observed"] = {"ok": False, "url": OBS_URL, "error": type(exc).__name__}
    # IMD's own table sometimes carries an impossible figure (e.g. 23 Dec: Ahmedabad low 3.6° beside a high of 28.5°):
    # leave out values that cannot be right instead of showing them
    for st in out["observed"].get("stations") or []:
        mx, mn = st.get("max"), st.get("min")
        if mx is not None and not (10 <= mx <= 49):
            st["max"] = st["max_dep"] = None
        if mn is not None and (not (1 <= mn <= 35) or (st.get("max") is not None and st["max"] - mn > 22)):
            st["min"] = st["min_dep"] = None
    # IMD report dated in the future (bad parse or clock): not usable
    o = out["observed"]
    today = (_dt.datetime.utcnow() + _dt.timedelta(hours=5, minutes=30)).date().isoformat()
    if o.get("date") and o["date"] > today:
        out["observed"] = {"ok": False, "url": OBS_URL, "error": "future date " + o["date"]}
        o = out["observed"]
    # keep the last report that was read well, so the site can show it, labelled old
    try:
        prev = json.load(open("data/imd.json", encoding="utf-8"))
    except Exception:
        prev = {}
    good = lambda x: bool(x and x.get("ok") and x.get("stations"))
    # our own read failed: use the reading kept in dipak512login/gujarat-mandi-bhav (data/imd/observed.json), if newer
    sh = shared_observed()
    if good(sh) and not good(o) and sh["date"] <= today:
        o = out["observed"] = sh
        out["last_ok"] = o
    elif good(prev.get("last_ok")):
        out["last_ok"] = prev["last_ok"]
    elif good(prev.get("observed")):
        out["last_ok"] = prev["observed"]
    out["documents"] = {}
    for key, url in DOCS:
        try:
            out["documents"][key] = pdf_info(url)
        except Exception as exc:
            out["documents"][key] = {"url": url, "ok": False, "error": type(exc).__name__}
    save("data/imd.json", out)


if __name__ == "__main__":
    main()
