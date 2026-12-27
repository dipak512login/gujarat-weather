// Public data feed for other websites and apps (free, non-commercial, with credit):
//   api/v1/districts.json   all 34 districts: now, today, AQI, alert level and alerts
//   api/v1/<slug>.json      one district with the 7-day forecast
// Built after every forecast update from data/summary.json, using the page's own
// alert rules (the //@rules blocks in template.html), so the feed matches the site.
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'template.html'), 'utf8');
const blocks = [...html.matchAll(/\/\/@rules\{([\s\S]*?)\/\/@rules\}/g)].map(m => m[1]).join('\n');
const S = JSON.parse(fs.readFileSync(path.join(root, 'data', 'summary.json'), 'utf8'));
const SPRAY = { d: {} };
const { D, A, advs, lvl, rainD, dCode, sprayAt } = new Function('S', 'SPRAY', blocks + '\nreturn {D,A,advs,lvl,rainD,dCode,sprayAt};')(S, SPRAY);
// The hour-by-hour spray rule for every district (6 AM to 6 PM), so the map, the table and every page agree
// with the district page without loading all 34 hourly files: data/spray.json
for (const d of D) {
  try {
    const h = JSON.parse(fs.readFileSync(path.join(root, 'data', 'd', d.slug + '.json'), 'utf8')).hourly, o = {};
    h.time.forEach((t, j) => { const hr = +t.slice(11, 13); if (hr < 6 || hr > 18) return; const day = t.slice(0, 10); o[day] = o[day] || '.'.repeat(13); const v = sprayAt(h, j); o[day] = o[day].slice(0, hr - 6) + v + o[day].slice(hr - 5); });
    SPRAY.d[d.slug] = o;
  } catch (e) { /* no hourly file: the daily rule stands in */ }
}
SPRAY.updated_at = S.fetched_at;
fs.writeFileSync(path.join(root, 'data', 'spray.json'), JSON.stringify(SPRAY));
const wcs = [...html.matchAll(/wc:\{([^}]*)\}/g)].slice(0, 2).map(m => Object.fromEntries([...m[1].matchAll(/(\d+):'([^']*)'/g)].map(x => [+x[1], x[2]])));
const [WCgu, WCen] = wcs;
const HQ = JSON.parse(fs.readFileSync(path.join(root, 'scripts', 'hq.json'), 'utf8'));

const SITE = 'https://gujarathavaman.in/';
const LV = { gu: ['સારું', 'ધ્યાન રાખો', 'સાવધાન', 'ગંભીર'], en: ['All clear', 'Be aware', 'Caution', 'Serious'] };
const AQ = { gu: ['સારી', 'મધ્યમ', 'સંવેદનશીલ લોકો માટે નુકસાનકારક', 'નુકસાનકારક', 'ખૂબ નુકસાનકારક', 'જોખમી'],
  en: ['Good', 'Moderate', 'Unhealthy for sensitive groups', 'Unhealthy', 'Very unhealthy', 'Hazardous'] };
const aqiCat = v => v == null ? null : v <= 50 ? 0 : v <= 100 ? 1 : v <= 150 ? 2 : v <= 200 ? 3 : v <= 300 ? 4 : 5;
const r1 = v => v == null ? null : Math.round(v * 10) / 10;
const META = {
  source: 'gujarathavaman.in',
  attribution: 'Data: gujarathavaman.in · Forecast: Open-Meteo.com (CC BY 4.0, mainly ECMWF IFS; rain chance from the ECMWF 51-run ensemble) · Air quality: CAMS via Open-Meteo',
  terms: 'Free for non-commercial use with the attribution above. See ' + SITE + 'about/#data',
  contact: 'gujarathavaman.in@gmail.com',
  updated_at: S.fetched_at,
  note: 'Model forecast, not an official IMD warning. Each district uses its headquarters town.'
};

function alerts(k, i) {
  return advs(k, i).filter(a => a !== 'good').sort((a, b) => A[b].l - A[a].l)
    .map(a => ({ key: a, level: A[a].l, title_gu: A[a].gu[0], advice_gu: A[a].gu[1], title_en: A[a].en[0], advice_en: A[a].en[1] }));
}
function district(k, full) {
  const d = D[k], x = S.data[k], dl = x.daily, c = x.current || {}, q = x.aqi || {}, h = HQ[d.slug] || {};
  const lv = lvl(k, 0), ac = aqiCat(q.us_aqi);
  const o = {
    slug: d.slug, name_gu: d.gu, name_en: d.en, hq_gu: h.gu || d.gu, hq_en: h.en || d.en, lat: d.lat, lon: d.lon,
    page: `${SITE}${d.slug}/`,
    now: { time: c.time, temp_c: r1(c.temperature_2m), feels_like_c: r1(c.apparent_temperature), humidity_pct: c.relative_humidity_2m,
      wind_kmh: r1(c.wind_speed_10m), gust_kmh: r1(c.wind_gusts_10m), visibility_m: c.visibility, weather_code: c.weather_code,
      sky_gu: WCgu[c.weather_code] || null, sky_en: WCen[c.weather_code] || null },
    today: { date: dl.time[0], min_c: r1(dl.temperature_2m_min[0]), max_c: r1(dl.temperature_2m_max[0]), rain_chance_pct: rainD(k, 0).p,
      rain_mm: rainD(k, 0).mm, wind_max_kmh: r1(dl.wind_speed_10m_max[0]), uv_max: r1(dl.uv_index_max[0]) },
    air: { time: q.time, us_aqi: q.us_aqi ?? null, pm2_5: q.pm2_5 ?? null, pm10: q.pm10 ?? null, category_gu: ac == null ? null : AQ.gu[ac], category_en: ac == null ? null : AQ.en[ac] },
    alert: { level: lv, level_gu: LV.gu[lv], level_en: LV.en[lv], items: alerts(k, 0) }
  };
  if (full) o.daily = dl.time.map((t, i) => ({ date: t, min_c: r1(dl.temperature_2m_min[i]), max_c: r1(dl.temperature_2m_max[i]),
    rain_chance_pct: rainD(k, i).p, rain_mm: rainD(k, i).mm, wind_max_kmh: r1(dl.wind_speed_10m_max[i]),
    gust_max_kmh: r1(dl.wind_gusts_10m_max[i]), humidity_max_pct: dl.relative_humidity_2m_max[i], weather_code: dCode(k, i),
    sky_gu: WCgu[dCode(k, i)] || null, sky_en: WCen[dCode(k, i)] || null,
    level: lvl(k, i), level_gu: LV.gu[lvl(k, i)], alerts: alerts(k, i).map(a => a.key) }));
  return o;
}

const dir = path.join(root, 'api', 'v1');
fs.mkdirSync(dir, { recursive: true });
const all = D.map((_, k) => district(k, false));
fs.writeFileSync(path.join(dir, 'districts.json'), JSON.stringify({ ...META, districts: all }));
D.forEach((d, k) => fs.writeFileSync(path.join(dir, d.slug + '.json'), JSON.stringify({ ...META, district: district(k, true) })));
console.log(`api: ${all.length} districts, updated ${S.fetched_at}`);
