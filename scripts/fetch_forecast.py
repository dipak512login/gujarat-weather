"""Fetch a 5-day Open-Meteo forecast for every Gujarat district and save it to data/forecast.json.

Run by the GitHub Action in .github/workflows/update-forecast.yml.
If the repository secret OPENMETEO_API_KEY is set, the commercial endpoint is used;
otherwise the free (non-commercial) endpoint is used.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

# Same order as the DISTRICTS list in index.html: do not reorder one without the other.
DISTRICTS = [
    ("Vav-Tharad", 24.39, 71.63), ("Banaskantha", 24.17, 72.43),
    ("Kutch", 23.24, 69.67), ("Patan", 23.85, 72.13), ("Mehsana", 23.60, 72.38),
    ("Gandhinagar", 23.22, 72.65), ("Sabarkantha", 23.60, 72.97), ("Aravalli", 23.46, 73.30),
    ("Morbi", 22.82, 70.84), ("Surendranagar", 22.73, 71.64), ("Ahmedabad", 23.02, 72.57),
    ("Kheda", 22.69, 72.86), ("Mahisagar", 23.13, 73.61), ("Panchmahal", 22.78, 73.61),
    ("Dahod", 22.84, 74.26), ("Devbhoomi Dwarka", 22.20, 69.65), ("Jamnagar", 22.47, 70.06),
    ("Rajkot", 22.30, 70.80), ("Botad", 22.17, 71.67), ("Anand", 22.56, 72.95),
    ("Vadodara", 22.31, 73.18), ("Chhota Udaipur", 22.31, 74.01), ("Porbandar", 21.64, 69.61),
    ("Junagadh", 21.52, 70.46), ("Amreli", 21.60, 71.22), ("Bhavnagar", 21.76, 72.15),
    ("Bharuch", 21.70, 72.98), ("Narmada", 21.87, 73.50), ("Gir Somnath", 20.91, 70.37),
    ("Surat", 21.17, 72.83), ("Tapi", 21.11, 73.39), ("Navsari", 20.95, 72.93),
    ("Dang", 20.76, 73.69), ("Valsad", 20.61, 72.93),
]

DAILY = ",".join([
    "weather_code", "temperature_2m_max", "temperature_2m_min",
    "relative_humidity_2m_max", "relative_humidity_2m_min", "dew_point_2m_mean",
    "wind_speed_10m_max", "wind_gusts_10m_max", "precipitation_probability_max",
    "precipitation_sum", "et0_fao_evapotranspiration",
])
CURRENT = "temperature_2m,relative_humidity_2m,wind_speed_10m,visibility,weather_code"


def build_url():
    key = os.environ.get("OPENMETEO_API_KEY", "").strip()
    host = "https://customer-api.open-meteo.com" if key else "https://api.open-meteo.com"
    params = {
        "latitude": ",".join(str(d[1]) for d in DISTRICTS),
        "longitude": ",".join(str(d[2]) for d in DISTRICTS),
        "daily": DAILY,
        "current": CURRENT,
        "timezone": "Asia/Kolkata",
        "forecast_days": "5",
    }
    if key:
        params["apikey"] = key
    return host + "/v1/forecast?" + urllib.parse.urlencode(params, safe=",")


def fetch(url, tries=3):
    for attempt in range(1, tries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "gujarat-weather-dashboard"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.load(resp)
        except Exception as exc:  # network or JSON error
            print(f"Attempt {attempt} failed: {exc}", file=sys.stderr)
            if attempt == tries:
                raise
            time.sleep(10 * attempt)


def main():
    data = fetch(build_url())
    if isinstance(data, dict):
        data = [data]
    if len(data) != len(DISTRICTS):
        sys.exit(f"Expected {len(DISTRICTS)} locations, got {len(data)}")
    for item in data:
        if not item.get("daily", {}).get("time"):
            sys.exit("Response is missing daily data")
    out = {
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": "Open-Meteo.com (CC BY 4.0)",
        "districts": [d[0] for d in DISTRICTS],
        "data": [{"daily": item["daily"], "current": item.get("current")} for item in data],
    }
    os.makedirs("data", exist_ok=True)
    with open("data/forecast.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Saved forecast for {len(data)} districts")


if __name__ == "__main__":
    main()
