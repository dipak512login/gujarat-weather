# ગુજરાત હવામાન અને ખેડૂત સલાહ — Gujarat weather and farmer advice

An internal prototype dashboard: fog, temperature, humidity, wind and rain forecasts for every Gujarat district, with simple rabi-season advice for farmers, in Gujarati and English.

## How it works

- `index.html` is the whole dashboard. It reads `data/forecast.json`; if that file is missing it shows labelled sample data.
- `.github/workflows/update-forecast.yml` runs every 3 hours. It calls Open-Meteo through `scripts/fetch_forecast.py` and commits a fresh `data/forecast.json`.
- To run an update now: **Actions → Update forecast → Run workflow**.

## Turn on the website (one time)

**Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main`, folder `/ (root)` → Save.**
The site appears at `https://<your-username>.github.io/gujarat-weather/` within a few minutes.

## Open-Meteo API key (optional, for commercial use)

The free Open-Meteo tier needs no key but is for non-commercial use only. With a commercial plan, add the key as a secret, never in code:
**Settings → Secrets and variables → Actions → New repository secret → Name: `OPENMETEO_API_KEY`.** The update job then uses the commercial endpoint automatically.

## Before any public use

- The farmer-advice rules are listed at the bottom of the page. Have an agriculture expert review them, and check them against IMD agromet advisories.
- Get editorial and technical approval before using this under any organisation's name.
- Weather data: [Open-Meteo.com](https://open-meteo.com/), CC BY 4.0.
