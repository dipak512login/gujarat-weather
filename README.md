# ગુજરાત હવામાન — Gujarat Weather

An internal prototype for a newsroom weather page: every Gujarat district, in Gujarati and English, with an Everyday view for audiences and a Farmer view.

## What's on the page

- **Today:** current conditions, feels-like temperature, UV, air quality (US AQI), visibility, and plain-language action cards (fog, cold, heat, UV, air quality, rain, wind; in Farmer mode also spraying, irrigation, crop disease, frost).
- **Next 24 hours** and **7-day** forecast per district.
- **Farmer view:** hour-by-hour spraying window, soil moisture and soil temperature with status badges, evapotranspiration (ET₀), solar energy, growing degree days, 30-day rainfall, crop advice.
- **All of Gujarat:** district map with real boundaries (`geo/gujarat-districts.json`, simplified from the public udit-001/india-maps-data set — not an official Survey of India map), each district named and coloured, with a plain explanation of *why* each alert applies (humidity, dew point, wind, sky, sea air). Previously a colour tile map by alert, temperature, rain, fog, AQI, UV or wind, plus districts grouped by advice.
- **Official alerts:** live CAP alerts for Gujarat from NDMA's SACHET system. Never mock data: if the feed can't be read, the page says so.
- **Cyclone, hurricane and typhoon tracker:** every active system worldwide (India first) from GDACS, with a bulletin per storm: wind, movement, forecast track table, impact (countries, people exposed), model rain along the path, GDACS rain and cloud maps, and the official warning centre.
- **World warnings:** official severe-weather warnings for the USA (NWS), Europe (MeteoAlarm) and Africa (national met services via WMO SWIC), on a map and grouped list.
- **District colour table** and an auto-written **weather bulletin** (state overview, cities, farmers) with a Copy button.

## Official IMD section

- **Observed today:** IMD Met Centre Ahmedabad's 08:30 IST station report (`data/imd.json`, `scripts/fetch_imd.py`), set beside the model forecast.
- **Bulletins:** latest Gujarat PDFs from Met Centre Ahmedabad with issue dates; files IMD has not updated are marked old.
- **Alerts:** IMD's own CAP feed alongside NDMA SACHET.
- **Farmers:** links to IMD agromet bulletins, KALP, SANKALP and the Meghdoot app.

## Forecast model

Main model: **ECMWF IFS 9 km** via Open-Meteo (gaps such as UV filled by Open-Meteo's best match). Confidence badges compare it with **ECMWF's AI model (AIFS)**: high when temperatures agree within 1.5° and rain within ~2 mm.

## Data (refreshed by GitHub Actions, `.github/workflows/update-forecast.yml`)

| File | Source | Script | How often |
|---|---|---|---|
| `data/summary.json` | Open-Meteo forecast + air quality | `scripts/fetch_weather.py` | every 3 hours |
| `data/d/<district>.json` | Open-Meteo hourly, next 48 h | `scripts/fetch_weather.py` | every 3 hours |
| `data/alerts.json` | NDMA SACHET CAP feed | `scripts/fetch_alerts.py` | hourly |
| `data/cyclones.json` | GDACS tropical cyclone API (+ Open-Meteo rain along track) | `scripts/fetch_cyclones.py` | hourly |
| `data/world_alerts.json` | NWS, MeteoAlarm, African CAP feeds | `scripts/fetch_world.py` | hourly |

Run all now: **Actions → Update forecast → Run workflow**.

## Website

**Settings → Pages → Deploy from a branch → `main` / `(root)`.** The page is built from `template.html` (plain HTML/JS, no build step; the map library loads only when the cyclone section is opened).

## Open-Meteo API key (for commercial use)

The free tier is non-commercial only. With a commercial plan, add **Settings → Secrets and variables → Actions → `OPENMETEO_API_KEY`**; the scripts then use the commercial endpoints.

## Before public use

Have an agriculture expert review the advice rules (listed at the bottom of the page), check them against IMD agromet advisories, and get editorial approval. Credits: Open-Meteo (CC BY 4.0), CAMS, NDMA SACHET, GDACS, Natural Earth.

## Maps and India's boundaries

The cyclone and world-warning maps draw their own background from Natural Earth (public domain): land (`geo/world-land.json`), country borders from Natural Earth's **India point of view** edition (`geo/world-borders-ind.json`: all of Jammu & Kashmir and Ladakh, including PoK, Gilgit-Baltistan and Aksai Chin, and Arunachal Pradesh shown in India) and Indian state lines (`geo/india-states.json`, drawn only between two Indian states). No third-party map tiles are used. This is **not** an official Survey of India map; India's rules require political maps of India to match Survey of India's external boundary, so replace these files with Survey of India's Administrative Boundary Database when you get it.

## Gujarati voice alerts

For people who can't read, each district has a Listen button that speaks a short alert in Gujarati with the phone's own text-to-speech voice (most listeners use Android, which has a Gujarati voice from Google). Tapping a district on the map also speaks, unless switched off. The WhatsApp button opens WhatsApp directly with a short written alert and a link to that district's page. Links like `/jamnagar/` open that district.

## App and district pages

- **Installable app:** `manifest.webmanifest`, `sw.js` and `icons/` let Android Chrome install the site as an app. The service worker always fetches fresh data first and shows the last saved copy when offline.
- **Pages:** edit `template.html`, never `index.html`. `scripts/make_pages.py` builds `index.html` and one page per district (`/jamnagar/` and so on) from it after every forecast update. Each page carries its own title and description, today's numbers written into the HTML, and structured data (JSON-LD); it also writes `sitemap.xml` (with update times) and `robots.txt`.
- **About and privacy:** `about/index.html` (static).
- **Share image:** `icons/share-1200x630.png`, used for Google and WhatsApp link previews.

## Articles (daily bulletin and weekly farmer outlook)

- **Drafts:** from 6 am IST, `scripts/article_draft.js` writes `content/articles/<date>-daily.md` (and `<date>-weekly.md` on Mondays) from the forecast and IMD readings, with `published: false`. `scripts/article_image.py` draws the map picture in `news/img/`.
- **Approval:** an editor opens **app.pagescms.org** (signed in with GitHub), reads the draft under "લેખ (Articles)", fixes anything, switches **Publish** on and saves. The editor's fields are set in `.pages.yml`.
- **Publishing:** saving triggers `.github/workflows/build-pages.yml`, which runs `scripts/make_pages.py` → `scripts/news.py`. That builds `/news/<id>/` with NewsArticle structured data, the `/news/` list, `news-sitemap.xml` (last 2 days) and the "latest article" link on the home page. The publish time is written into the article file the first time it is built.

## Public data feed

`scripts/make_api.js` writes `api/v1/districts.json` (all districts: now, today, air quality, alert level and alerts) and `api/v1/<slug>.json` (one district with 7 days) after every forecast update. Free for non-commercial use with the credit "Data: gujarathavaman.in · Open-Meteo.com" (the About page explains). District headquarters names (Bhuj, Palanpur, Godhra…) are in `scripts/hq.json` and appear in district page titles.

## Government announcements for farmers

`scripts/fetch_gov.py` reads Akashvani (All India Radio) Gujarati news search feeds every 3 hours and keeps farmer-related headlines (date, link; never rewritten) in `data/gov.json`. They appear in the farmer section and, when recent, at the end of the daily (last 24 h) and weekly (last 7 days) article drafts. PIB refuses automated readers from GitHub and the Gujarat government sites cannot be reached from GitHub's servers, so they are not used.

## Page focus (search)

Gujarat pages (home and districts) show only Gujarat and nearby seas. World warnings (USA, Europe, Africa) live on `/world/` (same template, `gh-page=world`, `noindex`), with a small link card on the Gujarat pages. Headings, today's alerts, the 7-day list, latest news and links to all 34 districts, About and Privacy are written into the HTML by `make_pages.py`. Times are shown in India time for every visitor.
