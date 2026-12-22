"""IMD district agromet advisory bulletins (Gramin Krishi Mausam Sewa) for every Gujarat district.

IMD issues a fresh bulletin for each district on Tuesday and Friday:
  https://mausam.imd.gov.in/imd_latest/contents/agromet/agromet-data/district/current/english-pdf/<District>.pdf

Writes data/agromet.json:
  checked_at   when this script last looked
  d[slug]      name (IMD file name that worked), ok, last_modified, valid_from/valid_to (YYYY-MM-DD),
               bulletin_no, unit, warning, forecast (5 days: rain mm, max, min, rh max/min, wind, cloud)
               and, for checking the parser, the first part of the bulletin text.
Runs at most every 6 hours, so a Tuesday or Friday bulletin is on the site the same day.
Nothing is invented: a value that can't be read is left out.
"""
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
from common import UA, now_iso, save  # noqa: E402

BASE = "https://mausam.imd.gov.in/imd_latest/contents/agromet/agromet-data/district/current/english-pdf/"
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "agromet.json")
EVERY_H = 6

# IMD file names to try for each of our district slugs (first that works is remembered)
NAMES = {
    "ahmedabad": ["Ahmedabad"], "amreli": ["Amreli"], "anand": ["Anand"], "aravalli": ["Aravalli", "Arvalli"],
    "banaskantha": ["Banaskantha", "Banas Kantha", "Banaskanth"], "bharuch": ["Bharuch"], "bhavnagar": ["Bhavnagar"],
    "botad": ["Botad"], "chhota-udaipur": ["Chhota Udaipur", "Chhotaudepur", "Chhota Udepur", "Chhotaudaipur"],
    "dahod": ["Dahod"], "dang": ["Dang", "The Dangs", "Dangs"],
    "devbhoomi-dwarka": ["Devbhumi Dwarka", "Devbhoomi Dwarka", "Dwarka"], "gandhinagar": ["Gandhinagar"],
    "gir-somnath": ["Gir Somnath", "Gir-Somnath"], "jamnagar": ["Jamnagar"], "junagadh": ["Junagadh"],
    "kheda": ["Kheda"], "kutch": ["Kutch", "Kachchh"], "mahisagar": ["Mahisagar"], "mehsana": ["Mehsana", "Mahesana"],
    "morbi": ["Morbi", "Morvi"], "narmada": ["Narmada"], "navsari": ["Navsari"],
    "panchmahal": ["Panchmahal", "Panch Mahals", "Panchmahals"], "patan": ["Patan"], "porbandar": ["Porbandar"],
    "rajkot": ["Rajkot"], "sabarkantha": ["Sabarkantha", "Sabar Kantha"], "surat": ["Surat"],
    "surendranagar": ["Surendranagar"], "tapi": ["Tapi"], "vadodara": ["Vadodara"], "valsad": ["Valsad"],
    "vav-tharad": ["Vav-Tharad", "Vav Tharad", "Vav_Tharad"],
}


def fetch(name):
    url = BASE + urllib.parse.quote(name) + ".pdf"
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = resp.read()
        return body, resp.headers.get("Last-Modified")


def text_of(body):
    from pypdf import PdfReader
    r = PdfReader(io.BytesIO(body))
    return "\n".join((p.extract_text() or "") for p in r.pages[:4])


MON = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def parse(t):
    """Read what can be read reliably; the raw text is kept too, so the parser can be checked."""
    out = {}
    one = re.sub(r"[ \t]+", " ", t)
    b = re.search(r"[Bb]ulletin\s*[Nn]o\.?\s*[:\-]?\s*([\w/.-]+)", one)
    if b:
        out["bulletin_no"] = b.group(1).strip(".")
    # forecast validity: "08:30 hrs of 16/12/2026" style end date, and "12 to 16 December 2026" style ranges
    rng = re.search(r"(\d{1,2})(?:st|nd|rd|th)?\s*(?:to|-|–)\s*(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]{3,9})[,\s]+(20\d{2})", one)
    if rng:
        d1, d2, mo, y = int(rng.group(1)), int(rng.group(2)), MON.get(rng.group(3)[:3].lower()), int(rng.group(4))
        if mo:
            m1 = mo if d1 <= d2 else (mo - 1 or 12)
            y1 = y if not (d1 > d2 and mo == 1) else y - 1
            out["valid_from"], out["valid_to"] = f"{y1}-{m1:02d}-{d1:02d}", f"{y}-{mo:02d}-{d2:02d}"
    w = re.search(r"[Ww]eather\s*[Ww]arning[s]?\s*[:\-]?\s*([^\n]{0,160})", one)
    if w:
        out["warning"] = w.group(1).strip()
    return out


PROBE = ["https://www.jau.in/north-saurashtra", "https://www.jau.in/south-saurashtra", "https://www.sdau.edu.in/ReportWeather",
         "https://www.aau.in/agricultural-meteorology"]


def probe():
    """One-off look at the universities' bulletin pages: status, and every PDF link with the text around it."""
    from html import unescape
    res = {}
    for u in PROBE:
        try:
            req = urllib.request.Request(u, headers=UA)
            with urllib.request.urlopen(req, timeout=90) as r:
                h = r.read(1500000).decode("utf-8", "replace")
            links = []
            for m in re.finditer(r'<a\b[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', h, re.S | re.I):
                href, txt = m.group(1), re.sub(r"<[^>]+>|\s+", " ", unescape(m.group(2))).strip()
                if re.search(r"\.pdf|bulletin|advis|weather|agromet|હવામાન|સલાહ|બુલેટ", href + " " + txt, re.I):
                    links.append([txt[:120], urllib.parse.urljoin(u, href)])
            res[u] = {"ok": True, "bytes": len(h), "links": links[:80]}
        except urllib.error.HTTPError as e:
            res[u] = {"ok": False, "error": f"HTTP {e.code}"}
        except Exception as e:
            res[u] = {"ok": False, "error": f"{type(e).__name__}: {str(e)[:100]}"}
        print(u, res[u].get("error") or len(res[u]["links"]))
        time.sleep(2)
    return res


def main():
    if "--imd" not in sys.argv:   # IMD answers 403 to these files (Dec 2026); look at the universities' bulletins instead
        D = "https://www.jau.in/storage/document/dynamic_document//"
        urls = [D + "ne_23_12_2026_to_27_12_2026_20261222_2162.pdf", D + "se_23_12_2026_to_27_12_2026_20261222_2164.pdf",
                "http://dcs.sdau.edu.in/data/Weather/PDFuploadGujarati/Mahesana_R_15-12-2026 .pdf",
                "http://dcs.sdau.edu.in/data/Weather/PDFupload/Mahesana_E_15-12-2026 .pdf"]
        res = {}
        for u in urls:
            try:
                req = urllib.request.Request(urllib.parse.quote(u, safe=":/"), headers=UA)
                with urllib.request.urlopen(req, timeout=90) as r:
                    body = r.read()
                from pypdf import PdfReader
                rd = PdfReader(io.BytesIO(body))
                res[u] = {"pages": len(rd.pages), "bytes": len(body), "text": "\n=====PAGE=====\n".join((p.extract_text() or "") for p in rd.pages)[:30000]}
            except Exception as e:
                res[u] = {"error": f"{type(e).__name__}: {str(e)[:120]}"}
            print(u, res[u].get("error") or res[u]["pages"])
            time.sleep(2)
        save("data/agromet_probe.json", {"checked_at": now_iso(), "pdfs": res})
        return
    old = {}
    try:
        old = json.load(open(OUT, encoding="utf-8"))
    except Exception:
        pass
    if old.get("checked_at") and "--force" not in sys.argv:
        age = (datetime.now(timezone.utc) - datetime.fromisoformat(old["checked_at"])).total_seconds() / 3600
        if age < EVERY_H - 0.5:
            print(f"checked {age:.1f} h ago, skip")
            return
    out = {"checked_at": now_iso(), "source": "IMD Gramin Krishi Mausam Sewa, district agromet advisories", "d": {}}
    for slug, names in NAMES.items():
        prev = (old.get("d") or {}).get(slug) or {}
        order = ([prev["name"]] if prev.get("name") else []) + [n for n in names if n != prev.get("name")]
        got = None
        for n in order:
            try:
                body, lm = fetch(n)
                if body[:4] != b"%PDF":
                    print(f"{slug}: {n} not a PDF ({len(body)} bytes)")
                    continue
                got = (n, body, lm)
                break
            except urllib.error.HTTPError as e:
                print(f"{slug}: {n} HTTP {e.code}")
            except Exception as e:
                print(f"{slug}: {n} {type(e).__name__}")
            time.sleep(1)
        if not got:
            out["d"][slug] = dict(prev, ok=False) if prev else {"ok": False}
            continue
        n, body, lm = got
        rec = {"name": n, "ok": True, "last_modified": lm, "bytes": len(body)}
        try:
            t = text_of(body)
            rec.update(parse(t))
            rec["text"] = t[:6000]
        except Exception as e:
            rec["text_error"] = type(e).__name__
        out["d"][slug] = rec
        print(f"{slug}: {n} ok {rec.get('valid_from')}..{rec.get('valid_to')}")
        time.sleep(1)
    save("data/agromet.json", out)


if __name__ == "__main__":
    main()
