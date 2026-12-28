"""Shared settings and helpers for the data fetchers."""
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

# Same order as the D list in template.html: do not reorder one without the other.
# (slug, English name, latitude, longitude) of each district headquarters.
DISTRICTS = [
    ("vav-tharad", "Vav-Tharad", 24.39, 71.63), ("banaskantha", "Banaskantha", 24.17, 72.43),
    ("kutch", "Kutch", 23.24, 69.67), ("patan", "Patan", 23.85, 72.13),
    ("mehsana", "Mehsana", 23.60, 72.38), ("gandhinagar", "Gandhinagar", 23.22, 72.65),
    ("sabarkantha", "Sabarkantha", 23.60, 72.97), ("aravalli", "Aravalli", 23.46, 73.30),
    ("morbi", "Morbi", 22.82, 70.84), ("surendranagar", "Surendranagar", 22.73, 71.64),
    ("ahmedabad", "Ahmedabad", 23.02, 72.57), ("kheda", "Kheda", 22.69, 72.86),
    ("mahisagar", "Mahisagar", 23.13, 73.61), ("panchmahal", "Panchmahal", 22.78, 73.61),
    ("dahod", "Dahod", 22.84, 74.26), ("devbhoomi-dwarka", "Devbhoomi Dwarka", 22.20, 69.65),
    ("jamnagar", "Jamnagar", 22.47, 70.06), ("rajkot", "Rajkot", 22.30, 70.80),
    ("botad", "Botad", 22.17, 71.67), ("anand", "Anand", 22.56, 72.95),
    ("vadodara", "Vadodara", 22.31, 73.18), ("chhota-udaipur", "Chhota Udaipur", 22.31, 74.01),
    ("porbandar", "Porbandar", 21.64, 69.61), ("junagadh", "Junagadh", 21.52, 70.46),
    ("amreli", "Amreli", 21.60, 71.22), ("bhavnagar", "Bhavnagar", 21.76, 72.15),
    ("bharuch", "Bharuch", 21.70, 72.98), ("narmada", "Narmada", 21.87, 73.50),
    ("gir-somnath", "Gir Somnath", 20.91, 70.37), ("surat", "Surat", 21.17, 72.83),
    ("tapi", "Tapi", 21.11, 73.39), ("navsari", "Navsari", 20.95, 72.93),
    ("dang", "Dang", 20.76, 73.69), ("valsad", "Valsad", 20.61, 72.93),
]

# Districts by region, for grouped lists (home page chips, tomorrow page).
REGIONS = [("સૌરાષ્ટ્ર અને કચ્છ", ["kutch", "rajkot", "jamnagar", "devbhoomi-dwarka", "porbandar", "junagadh", "gir-somnath", "amreli", "bhavnagar", "botad", "morbi", "surendranagar"]),
           ("ઉત્તર ગુજરાત", ["banaskantha", "vav-tharad", "patan", "mehsana", "sabarkantha", "aravalli", "gandhinagar"]),
           ("મધ્ય ગુજરાત", ["ahmedabad", "kheda", "anand", "vadodara", "panchmahal", "mahisagar", "dahod", "chhota-udaipur"]),
           ("દક્ષિણ ગુજરાત", ["surat", "bharuch", "narmada", "tapi", "navsari", "valsad", "dang"])]

UA = {"User-Agent": "gujarat-weather-dashboard (github.com/dipak512login/gujarat-weather)"}


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def get(url, tries=3, timeout=60, raw=False):
    """GET a URL with retries. Returns parsed JSON, or bytes when raw=True."""
    for attempt in range(1, tries + 1):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read()
                return body if raw else json.loads(body)
        except Exception as exc:
            print(f"  attempt {attempt} failed for {url[:90]}: {exc}", file=sys.stderr)
            if attempt == tries:
                raise
            time.sleep(8 * attempt)


def save(path, obj):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, path)
    print(f"saved {path} ({os.path.getsize(path)//1024} KB)")
