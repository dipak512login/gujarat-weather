// Writes the morning article drafts (Gujarati) from the latest forecast:
//   content/articles/<date>-daily.md    every day, from 6 am IST
//   content/articles/<date>-weekly.md   on Mondays (farmers' week ahead)
// plus news/img/<id>.spec.json, which scripts/article_image.py turns into the map picture.
// Drafts start with published: false; an editor checks them in Pages CMS and switches
// "Publish" on. It reuses the page's own alert rules (//@rules blocks in template.html).
// Usage: node scripts/article_draft.js [--force] [--weekly]
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'template.html'), 'utf8');
const blocks = [...html.matchAll(/\/\/@rules\{([\s\S]*?)\/\/@rules\}/g)].map(m => m[1]).join('\n');
const S = JSON.parse(fs.readFileSync(path.join(root, 'data', 'summary.json'), 'utf8'));
const { D, A, advs, lvl, g, fogL } = new Function('S', blocks + '\nreturn {D,A,advs,lvl,g,fogL};')(S);
let IMD = null; try { IMD = JSON.parse(fs.readFileSync(path.join(root, 'data', 'imd.json'), 'utf8')); } catch (e) {}

const args = process.argv.slice(2), force = args.includes('--force');
const ist = new Date(Date.now() + 5.5 * 3600e3), today = ist.toISOString().slice(0, 10);
const dt = S.data[0].daily.time, i0 = dt.indexOf(today);
if (i0 < 0) { console.log('forecast does not include today yet'); process.exit(0); }
if (!force && ist.getUTCHours() < 6) { console.log('before 6 am IST: no draft yet'); process.exit(0); }

const MON = ['જાન્યુઆરી', 'ફેબ્રુઆરી', 'માર્ચ', 'એપ્રિલ', 'મે', 'જૂન', 'જુલાઈ', 'ઓગસ્ટ', 'સપ્ટેમ્બર', 'ઓક્ટોબર', 'નવેમ્બર', 'ડિસેમ્બર'];
const WD = ['રવિવાર', 'સોમવાર', 'મંગળવાર', 'બુધવાર', 'ગુરુવાર', 'શુક્રવાર', 'શનિવાર'];
const dObj = s => new Date(s + 'T12:00:00Z'), dm = s => `${+s.slice(8, 10)} ${MON[+s.slice(5, 7) - 1]}`, wd = s => WD[dObj(s).getUTCDay()];
const R = Math.round, nm = k => D[k].gu, loc = s => s + 'માં';
const join = a => a.length <= 1 ? (a[0] || '') : a.slice(0, -1).join(', ') + ' અને ' + a[a.length - 1];
const SITE = 'https://gujarathavaman.in/';
const REG = [
  ['કચ્છ', ['kutch']],
  ['ઉત્તર ગુજરાત', ['vav-tharad', 'banaskantha', 'patan', 'mehsana', 'sabarkantha', 'aravalli', 'gandhinagar']],
  ['મધ્ય ગુજરાત', ['ahmedabad', 'kheda', 'anand', 'vadodara', 'panchmahal', 'mahisagar', 'dahod', 'chhota-udaipur']],
  ['સૌરાષ્ટ્ર', ['morbi', 'surendranagar', 'rajkot', 'jamnagar', 'devbhoomi-dwarka', 'porbandar', 'junagadh', 'gir-somnath', 'amreli', 'bhavnagar', 'botad']],
  ['દક્ષિણ ગુજરાત', ['bharuch', 'narmada', 'surat', 'tapi', 'navsari', 'valsad', 'dang']]
].map(([n, s]) => [n, s.map(x => D.findIndex(d => d.slug === x)).filter(k => k >= 0)]);
const ALLK = D.map((_, k) => k);

// Hazard groups for day i, in order of importance. Each: [key, name, districts sorted worst first]
function hazards(i) {
  const by = {}, add = (key, k) => (by[key] = by[key] || []).push(k);
  ALLK.forEach(k => {
    const a = advs(k, i), f = fogL(k, i);
    for (const x of ['storm', 'rain', 'heat', 'frost', 'cold', 'wind', 'shower', 'dry']) if (a.includes(x)) add(x, k);
    if (f === 2) add('fog', k); else if (a.includes('disease') || a.includes('damp')) add('dew', k);
  });
  const sortBy = { cold: k => g(k, 'temperature_2m_min', i), frost: k => g(k, 'temperature_2m_min', i), heat: k => -g(k, 'temperature_2m_max', i),
    rain: k => -(g(k, 'precipitation_probability_max', i) || 0), shower: k => -(g(k, 'precipitation_probability_max', i) || 0),
    wind: k => -g(k, 'wind_speed_10m_max', i), storm: k => -g(k, 'wind_speed_10m_max', i), dry: k => -g(k, 'et0_fao_evapotranspiration', i),
    fog: k => -g(k, 'relative_humidity_2m_max', i), dew: k => -g(k, 'relative_humidity_2m_max', i) };
  const NAME = { storm: 'જોરદાર પવન', rain: 'વરસાદ', heat: 'ભારે ગરમી', frost: 'હિમનું જોખમ', fog: 'ધુમ્મસ', cold: 'ઠંડી', wind: 'પવન', shower: 'હળવો વરસાદ', dew: 'ઝાકળ અને ભેજ', dry: 'સૂકી હવા' };
  return ['storm', 'rain', 'heat', 'frost', 'fog', 'cold', 'wind', 'shower', 'dew', 'dry']
    .filter(x => by[x]).map(x => [x, NAME[x], by[x].sort((a, b) => sortBy[x](a) - sortBy[x](b))]);
}
const minK = (i, ks = ALLK) => ks.reduce((a, k) => g(k, 'temperature_2m_min', i) < g(a, 'temperature_2m_min', i) ? k : a, ks[0]);
const maxK = (i, ks = ALLK) => ks.reduce((a, k) => g(k, 'temperature_2m_max', i) > g(a, 'temperature_2m_max', i) ? k : a, ks[0]);
const listN = (ks, n = 4) => ks.length > n ? join(ks.slice(0, n).map(nm)) + ` સહિત ${ks.length} જિલ્લા` : join(ks.map(nm));

function hazardText(x, ks, i) {
  const L = loc(listN(ks)), c = minK(i, ks), h = maxK(i, ks);
  return {
    fog: `${L} વહેલી સવારે ધુમ્મસ આવવાની શક્યતા છે, અને રસ્તા પર દૂરનું જોવું મુશ્કેલ બની શકે. વાહનચાલકો ધીમે ચલાવે અને લાઇટ ચાલુ રાખે.`,
    dew: `${L} ભેજ વધારે રહેવાથી સવારે ઝાકળ પડી શકે, અને પાન લાંબો સમય ભીનાં રહેશે. જીરુંમાં ચરમી અને ઘઉંમાં ગેરુ જેવા રોગ પર નજર રાખો.`,
    cold: `${L} વહેલી સવારે તાપમાન 10 ડિગ્રી કે તેથી નીચે જઈ શકે; સૌથી વધુ ઠંડી ${loc(nm(c))} રહેશે, જ્યાં તાપમાન ${R(g(c, 'temperature_2m_min', i))}° સુધી જઈ શકે. પશુઓ, બાળકો અને વૃદ્ધોને ઠંડીથી બચાવો.`,
    frost: `${L} તાપમાન 4 ડિગ્રી કે તેથી નીચે જવાથી પાક પર હિમ જામી શકે. સાંજે હળવું પિયત આપો અને ધરુવાડિયું ઢાંકી દો.`,
    rain: `${L} વરસાદની શક્યતા 60 ટકા કે તેથી વધુ છે. પિયત અને કાપણી મુલતવી રાખો, અને ખુલ્લામાં પડેલો પાક ઢાંકી દો.`,
    shower: `${L} હળવા વરસાદની શક્યતા છે (40 થી 60 ટકા). પિયત એક દિવસ રોકી રાખો.`,
    wind: `${L} પવન 20 કિમી પ્રતિ કલાકથી વધુ રહેશે. આ જિલ્લામાં દવાનો છંટકાવ ટાળો, કારણ કે દવા ઊડીને બગડશે.`,
    storm: `${L} પવન 30 કિમી પ્રતિ કલાકથી વધુ રહી શકે. શેડ અને છાપરાં બાંધી રાખો, અને દવા ન છાંટો.`,
    heat: `${L} તાપમાન 40 ડિગ્રી કે તેથી વધુ રહેશે; સૌથી વધુ ગરમી ${loc(nm(h))}, ${R(g(h, 'temperature_2m_max', i))}° સુધી. બપોરે ખેતરમાં કામ ટાળો અને પૂરતું પાણી પીઓ.`,
    dry: `${L} હવા સૂકી અને તડકો તેજ રહેવાથી પાક જમીનમાંથી વધુ પાણી ગુમાવશે. જમીનનો ભેજ જોઈને પિયતનું આયોજન કરો.`
  }[x];
}
const sprayOK = (k, i) => { const a = advs(k, i); return !['rain', 'shower', 'wind', 'storm'].some(x => a.includes(x)) && (g(k, 'wind_speed_10m_max', i) || 0) < 15; };

function imdPara() {
  const o = IMD && IMD.observed;
  if (!o || !o.ok || !(o.stations || []).length) return '';
  const st = o.stations, hot = st.filter(s => s.max != null).sort((a, b) => b.max - a.max)[0], cold = st.filter(s => s.min != null).sort((a, b) => a.min - b.min)[0];
  const wet = st.filter(s => s.rain && /\d/.test(s.rain) && parseFloat(s.rain) > 0);
  const STG = { AHMEDABAD: 'અમદાવાદ', AMRELI: 'અમરેલી', BARODA: 'વડોદરા', VADODARA: 'વડોદરા', BHAVNAGAR: 'ભાવનગર', BHUJ: 'ભુજ', DAMAN: 'દમણ', DANG: 'ડાંગ', DEESA: 'ડીસા', DIU: 'દીવ', DWARKA: 'દ્વારકા', GANDHINAGAR: 'ગાંધીનગર', JUNAGARH: 'જૂનાગઢ', JUNAGADH: 'જૂનાગઢ', KANDLA: 'કંડલા', NALIYA: 'નલિયા', OKHA: 'ઓખા', PORBANDAR: 'પોરબંદર', RAJKOT: 'રાજકોટ', SURAT: 'સુરત', SURENDRANAGAR: 'સુરેન્દ્રનગર', VALSAD: 'વલસાડ', VERAVAL: 'વેરાવળ', KESHOD: 'કેશોદ', MAHUVA: 'મહુવા', IDAR: 'ઇડર', JAMNAGAR: 'જામનગર', BHARUCH: 'ભરૂચ', NAVSARI: 'નવસારી', ANAND: 'આણંદ' };
  const sn = s => STG[(s.station || '').toUpperCase()] || s.station;
  const isToday = o.date === today;
  return `હવામાન વિભાગ (IMD), અમદાવાદ કેન્દ્રના ${/^\d{4}-\d\d-\d\d$/.test(o.date || '') ? dm(o.date) : (o.date || 'તાજા')}ના અહેવાલ પ્રમાણે, ` +
    `${isToday ? 'ગઈકાલે ' : ''}સૌથી વધુ તાપમાન ${loc(sn(hot))} ${hot.max} ડિગ્રી અને ${isToday ? 'આજે સવારે ' : ''}સૌથી ઓછું તાપમાન ${loc(sn(cold))} ${cold.min} ડિગ્રી નોંધાયું હતું. ` +
    (wet.length ? `વરસાદ ${join(wet.map(s => `${sn(s)} (${s.rain} મિમી)`))}માં નોંધાયો હતો.` : 'છેલ્લા 24 કલાકમાં કોઈ પણ સ્ટેશન પર વરસાદ નોંધાયો નથી.');
}
// Government announcements for farmers (headline + link only, from Akashvani Gujarati)
let GOV = []; try { GOV = JSON.parse(fs.readFileSync(path.join(root, 'data', 'gov.json'), 'utf8')).items || []; } catch (e) {}
function govSection(days) {
  const since = Date.now() - days * 86400e3, it = GOV.filter(x => Date.parse(x.date) >= since).slice(0, 6);
  if (!it.length) return '';
  return `\n\n## ખેડૂતો માટે સરકારી જાહેરાતો\n\n` + it.map(x => `- [${x.title}](${x.link}) (આકાશવાણી, ${dm(x.date.slice(0, 10))})`).join('\n') +
    `\n\nઅરજી, છેલ્લી તારીખ કે સહાયની વિગતો માટે હંમેશાં સત્તાવાર પોર્ટલ કે ખેતીવાડી કચેરીમાં ખાતરી કરવી.`;
}
const CLOSE = `\n\nજિલ્લાવાર કલાક પ્રમાણે આગાહી, દવાના છંટકાવનો સમય અને ગુજરાતીમાં બોલતી ચેતવણી માટે [gujarathavaman.in](${SITE}) જુઓ.\n\n*આ લેખ હવામાન મોડેલની આગાહી પરથી તૈયાર કરાયો છે અને સંપાદકે તપાસ્યો છે. ચક્રવાત, ભારે વરસાદ કે અન્ય જોખમમાં હંમેશાં IMD અને સ્થાનિક તંત્રની સત્તાવાર ચેતવણી અનુસરો.*\n`;

// ---- Daily article, written like a news report -------------------------------------------
// Hourly data (next 48 h) tells us WHEN dew or fog comes: this morning, from tonight, or early tomorrow.
const HR = {}; D.forEach(d => { try { HR[d.slug] = JSON.parse(fs.readFileSync(path.join(root, 'data', 'd', d.slug + '.json'), 'utf8')).hourly; } catch (e) {} });
const tomorrow = dt[i0 + 1];
function period(t) { // which part of the article's window an hour belongs to
  const d = t.slice(0, 10), h = +t.slice(11, 13);
  if (d === today && h >= 4 && h <= 10) return 'am';
  if ((d === today && h >= 19) || (d === tomorrow && h <= 3)) return 'night';
  if (d === tomorrow && h >= 4 && h <= 10) return 'early';
  return null;
}
const PER = { am: 'આજે સવારે', night: 'આજે રાતથી જ', early: 'આવતીકાલે વહેલી સવારે' };
function whenWet(k, kind) { // first period with fog / dew, or null
  const h = HR[D[k].slug]; if (!h) return null;
  for (let j = 0; j < h.time.length; j++) {
    const p = period(h.time[j]); if (!p) continue;
    const fog = (h.visibility[j] != null && h.visibility[j] < 1000) || h.weather_code[j] === 45 || h.weather_code[j] === 48;
    const dew = h.relative_humidity_2m[j] >= 92 || h.temperature_2m[j] - h.dew_point_2m[j] <= 2;
    if (kind === 'fog' ? fog : dew) return p;
  }
  return null;
}
const regionOf = k => REG.find(([, ks]) => ks.includes(k))[0];
function regionList(ks) { return join([...new Set(ks.map(regionOf))]); }
// "જામનગર અને મોરબીમાં" / "કચ્છ, સૌરાષ્ટ્ર અને ઉત્તર ગુજરાતના 12 જિલ્લાઓમાં"
function place(ks) {
  if (ks.length <= 4) return loc(join(ks.map(nm)));
  return `${regionList(ks)}ના ${ks.length} જિલ્લાઓમાં`;
}
const deg = v => `${R(v)} ડિગ્રી`;

// Shared phrasing helpers (counts in words, day names, daily summary lines)
const NUM = ['', 'એક', 'બે', 'ત્રણ', 'ચાર', 'પાંચ', 'છ', 'સાત', 'આઠ', 'નવ', 'દસ'];
const cnt = n => n <= 10 ? NUM[n] : String(n), jil = n => n <= 2 ? 'જિલ્લામાં' : 'જિલ્લાઓમાં';
const dayW = j => j === i0 ? 'આજે' : j === i0 + 1 ? 'આવતીકાલે' : wd(dt[j]) + 'ે';
const fromW = j => j === i0 + 1 ? 'આવતીકાલથી' : wd(dt[j]) + 'થી';
const ahead = [1, 2, 3, 4, 5].map(x => i0 + x).filter(j => dt[j]);
const avgMin = j => ALLK.reduce((a, k) => a + g(k, 'temperature_2m_min', j), 0) / ALLK.length;
const dayLine = j => {
  const tn = ALLK.map(k => R(g(k, 'temperature_2m_min', j))), bits = [];
  const hz = hazards(j).filter(([x]) => x !== 'dry');
  if (j > i0 && avgMin(j) - avgMin(j - 1) <= -1.5) bits.push('ઠંડીમાં વધારો');
  else if (j > i0 && avgMin(j) - avgMin(j - 1) >= 1.5) bits.push('ઠંડીમાં રાહત');
  hz.slice(0, 3).forEach(([x, name, ks]) => bits.push(`${ks.length > 3 ? ks.length + ' જિલ્લાઓમાં' : loc(join(ks.map(nm)))} ${{ dew: 'ઝાકળ', fog: 'ધુમ્મસ', cold: 'ઠંડી', frost: 'હિમનું જોખમ', rain: 'વરસાદ', shower: 'હળવો વરસાદ', wind: 'તેજ પવન', storm: 'જોરદાર પવન', heat: 'ભારે ગરમી' }[x] || name}`));
  return `- **${wd(dt[j])}, ${dm(dt[j])}:** લઘુતમ તાપમાન ${Math.min(...tn)} થી ${Math.max(...tn)} ડિગ્રી.${bits.length ? ' ' + bits.join(', ') + '.' : ' હવામાન સામાન્ય.'}`;
};

function daily(i) {
  const day = dt[i];
  // Dew and fog from the hourly forecast; the other hazards from the daily rules.
  const fogK = ALLK.filter(k => whenWet(k, 'fog')), dewK = ALLK.filter(k => !fogK.includes(k) && whenWet(k, 'dew'));
  const by = {}; ALLK.forEach(k => advs(k, i).forEach(a => (by[a] = by[a] || []).push(k)));
  const c = minK(i), h = maxK(i), cv = g(c, 'temperature_2m_min', i), hv = g(h, 'temperature_2m_max', i), winter = cv < 18;
  const rain3 = [0, 1, 2].some(j => dt[i + j] && ALLK.some(k => (g(k, 'precipitation_probability_max', i + j) || 0) >= 40));
  const rainK = ALLK.filter(k => (g(k, 'precipitation_probability_max', i) || 0) >= 40);

  // ---- What's the news? Score the candidate stories over today + the next days ----
  const stories = [];
  // Cold coming (or easing) over the next days
  const coldJ = ahead.find(j => avgMin(i) - avgMin(j) >= 2), warmJ = ahead.find(j => avgMin(j) - avgMin(i) >= 2);
  if (coldJ != null) {
    const low = ahead.reduce((a, j) => g(minK(j), 'temperature_2m_min', j) < g(minK(a), 'temperature_2m_min', a) ? j : a, ahead[0]), lk = minK(low);
    const drop = R(avgMin(i) - Math.min(...ahead.map(avgMin)));
    stories.push({ score: drop * 2, head: coldJ <= i + 3 ? 'આગામી ત્રણ દિવસમાં ઠંડી વધશે' : `${fromW(coldJ)} ઠંડી વધશે`,
      lead: `હવામાનની આગાહી પ્રમાણે ${fromW(coldJ)} રાજ્યમાં ઠંડી વધશે, અને લઘુતમ તાપમાનમાં સરેરાશ ${drop} ડિગ્રી જેટલો ઘટાડો થઈ શકે છે. ${dayW(low)} ${loc(nm(lk))} પારો ${deg(g(lk, 'temperature_2m_min', low))} સુધી ગગડી શકે છે.` });
  } else if (warmJ != null) {
    stories.push({ score: 3, head: `${fromW(warmJ)} ઠંડીમાં રાહત મળશે`, lead: `${fromW(warmJ)} લઘુતમ તાપમાનમાં 2 ડિગ્રી કે વધુનો વધારો થશે, એટલે ઠંડીમાં થોડી રાહત મળશે.` });
  }
  // Rain in the next days
  const rainDays = [i, ...ahead].slice(0, 4).map(j => [j, ALLK.filter(k => (g(k, 'precipitation_probability_max', j) || 0) >= 40)]).filter(([, a]) => a.length);
  if (rainDays.length) {
    const [rj, rk] = rainDays[0], all = [...new Set(rainDays.flatMap(([, a]) => a))], heavy = rk.some(k => (g(k, 'precipitation_probability_max', rj) || 0) >= 60);
    stories.push({ score: all.length * (heavy ? 1.5 : 0.8) + (heavy ? 2 : 0),
      head: all.length === 1 ? `${loc(nm(all[0]))} ${dayW(rj)} ${heavy ? '' : 'હળવા '}વરસાદની શક્યતા` : `ગુજરાતના ${cnt(all.length)} ${jil(all.length)} વરસાદની શક્યતા`,
      lead: rainDays.map(([j, a]) => `${dayW(j)} ${place(a)} ${a.some(k => (g(k, 'precipitation_probability_max', j) || 0) >= 60) ? '' : 'હળવા '}વરસાદની શક્યતા છે.`).join(' ') });
  }
  // Wind picking up
  const windK = ALLK.filter(k => [i, ...ahead].slice(0, 4).some(j => g(k, 'wind_speed_10m_max', j) >= 20));
  if (windK.length) {
    const wj = [i, ...ahead].find(j => windK.some(k => g(k, 'wind_speed_10m_max', j) >= 20)), top = windK.reduce((a, k) => g(k, 'wind_speed_10m_max', wj) > g(a, 'wind_speed_10m_max', wj) ? k : a, windK[0]);
    stories.push({ score: windK.length + (by.storm ? 6 : 0),
      head: windK.length === 1 ? `${loc(nm(windK[0]))} ${dayW(wj)} પવનની ગતિ વધશે` : `રાજ્યના ${cnt(windK.length)} ${jil(windK.length)} પવનની ગતિ વધવાની શક્યતા`,
      lead: `${dayW(wj)} ${place(windK)} પવનની ગતિ વધશે, અને ${loc(nm(top))} પવન ${R(g(top, 'wind_speed_10m_max', wj))} કિમી પ્રતિ કલાક સુધી પહોંચી શકે છે.` });
  }
  if (by.frost) stories.push({ score: 8, head: `${cnt(by.frost.length)} ${jil(by.frost.length)} હિમ પડવાનું જોખમ`, lead: `${place(by.frost)} તાપમાન 4 ડિગ્રી કે તેથી નીચે જવાથી પાક પર હિમ જામવાનું જોખમ છે.` });
  if (by.cold) stories.push({ score: by.cold.length * 0.5 + 1, head: `${cnt(by.cold.length)} ${jil(by.cold.length)} ઠંડીનો ચમકારો`, lead: '' });
  if (by.heat) stories.push({ score: by.heat.length * 0.5 + 2, head: `${cnt(by.heat.length)} ${jil(by.heat.length)} પારો 40 ડિગ્રીને પાર`, lead: '' });
  if (fogK.length) stories.push({ score: fogK.length * 0.4 + 1, head: fogK.length > 2 ? `ગુજરાતમાં આજે ${fogK.length} જિલ્લાઓમાં ધુમ્મસ` : `${loc(join(fogK.map(nm)))} આજે ધુમ્મસ`, lead: '' });
  if (dewK.length) stories.push({ score: dewK.length * 0.15, head: dewK.length > 2 ? `આજે ${dewK.length} જિલ્લાઓમાં ઝાકળ` : `${loc(join(dewK.map(nm)))} આજે ઝાકળ`, lead: '' });
  stories.sort((x, y) => y.score - x.score);
  const title = stories.length > 1 ? `${stories[0].head}, ${stories[1].head}`
    : stories.length ? `${stories[0].head}, જાણો કયા જિલ્લામાં સૌથી ${winter ? 'ઓછું' : 'વધુ'} તાપમાન`
    : `ગુજરાતમાં આજે હવામાન સામાન્ય રહેશે, જાણો કયા જિલ્લામાં સૌથી ${winter ? 'ઓછું' : 'વધુ'} તાપમાન`;

  // ---- Opening paragraph: the two main stories, today's dew/fog, temperatures, rain ----
  const wetSentence = (ks, word, verb) => {
    const groups = ['night', 'am', 'early'].map(p => [p, ks.filter(k => whenWet(k, word === 'ધુમ્મસ' ? 'fog' : 'dew') === p)]).filter(([, a]) => a.length);
    if (!groups.length) return '';
    const short = (a, idx) => {
      if (a.length <= 3) return loc(join(a.map(nm)));
      if (idx > 0 && groups.length === 2) return `બાકીના ${a.length} જિલ્લાઓમાં`;
      const regs = [...new Set(a.map(regionOf))], top = regs.slice().sort((x, y) => a.filter(k => regionOf(k) === y).length - a.filter(k => regionOf(k) === x).length);
      return regs.length <= 2 ? `${join(regs)}ના ${a.length} જિલ્લાઓમાં` : `${join(top.slice(0, 2))} સહિત ${a.length} જિલ્લાઓમાં`;
    };
    const parts = groups.map(([p, a], idx) => `${short(a, idx)} ${PER[p]}`);
    return `${parts.length > 1 ? parts.slice(0, -1).join(', ') + ', જ્યારે ' + parts[parts.length - 1] : parts[0]} ${word} ${verb}.`;
  };
  let lead = stories.slice(0, 2).map(x => x.lead).filter(Boolean);
  if (fogK.length) lead.push(`આજે ${fogK.length > 2 ? fogK.length + ' જિલ્લાઓમાં' : loc(join(fogK.map(nm)))} ધુમ્મસ છવાશે.`, wetSentence(fogK, 'ધુમ્મસ', 'છવાશે'));
  if (dewK.length) lead.push(`${lead.length ? 'આ ઉપરાંત, ' : ''}ગુજરાતમાં આજે ${dewK.length > 2 ? dewK.length + ' જિલ્લાઓમાં' : loc(join(dewK.map(nm)))} ઝાકળ જોવા મળશે.`, wetSentence(dewK, 'ઝાકળ', 'જોવા મળશે'));
  lead.push(`આજે સૌથી ઓછું તાપમાન ${loc(nm(c))} ${deg(cv)} અને સૌથી વધુ તાપમાન ${loc(nm(h))} ${deg(hv)} રહેશે.`);
  const rain5 = [i, ...ahead].some(j => ALLK.some(k => (g(k, 'precipitation_probability_max', j) || 0) >= 40));
  if (!rain5) lead.push('આગામી પાંચ દિવસ સુધી રાજ્યમાં ક્યાંય વરસાદની શક્યતા નથી.');
  else if (!rainK.length && !stories.slice(0, 2).some(x => /વરસાદ/.test(x.head))) lead.push('આજે રાજ્યમાં ક્યાંય વરસાદની શક્યતા નથી.');
  lead = lead.filter(Boolean).join(' ');

  let b = lead;
  // Where dew / fog, region by region
  const wetSection = (ks, kind, word, verb, head, advice) => {
    if (!ks.length) return '';
    const lines = REG.map(([rn, rk]) => {
      const mine = ks.filter(k => rk.includes(k)); if (!mine.length) return '';
      const groups = ['night', 'am', 'early'].map(p => [p, mine.filter(k => whenWet(k, kind) === p)]).filter(([, a]) => a.length);
      const parts = groups.map(([p, a]) => `${loc(join(a.map(nm)))} ${PER[p]}`);
      const where = rn === 'કચ્છ' ? 'કચ્છમાં' : `${rn}માં`;
      return rn === 'કચ્છ' ? `**કચ્છ:** ${PER[groups[0][0]]} ${word} ${verb}.` :
        `**${rn}:** ${parts.length > 1 ? parts.slice(0, -1).join(', ') + ', જ્યારે ' + parts[parts.length - 1] : parts[0]} ${word} ${verb}.`;
    }).filter(Boolean);
    return `\n\n## ${head}\n\n` + lines.join('\n\n') + '\n\n' + advice;
  };
  b += wetSection(fogK, 'fog', 'ધુમ્મસ', 'છવાશે', 'કયા જિલ્લાઓમાં ધુમ્મસ?', 'ધુમ્મસને કારણે રસ્તા પર દૂરનું જોવું મુશ્કેલ બનશે, એટલે વાહનચાલકોએ ધીમે ચલાવવું અને લો-બીમ લાઇટ ચાલુ રાખવી.');
  b += wetSection(dewK, 'dew', 'ઝાકળ', 'જોવા મળશે', 'કયા જિલ્લાઓમાં ઝાકળ?', 'ઝાકળ અને ભેજને કારણે પાકનાં પાન લાંબો સમય ભીનાં રહેશે. આવા વાતાવરણમાં જીરુંમાં ચરમી અને ઘઉંમાં ગેરુ જેવા રોગ ઝડપથી ફેલાઈ શકે છે, એટલે ખેડૂતોએ પાક પર નજર રાખવી.');

  // Other hazards, in plain sentences
  const other = [];
  if (by.frost) other.push(`${place(by.frost)} તાપમાન 4 ડિગ્રી કે તેથી નીચે જવાથી પાક પર હિમ જામી જવાનું જોખમ છે. ખેડૂતોએ સાંજે હળવું પિયત આપવું અને ધરુવાડિયું ઢાંકી દેવું.`);
  if (by.cold) { const cc = minK(i, by.cold); other.push(`${place(by.cold)} ઠંડીનું પ્રમાણ વધુ રહેશે, અને વહેલી સવારે તાપમાન 10 ડિગ્રી કે તેથી નીચે જઈ શકે. સૌથી વધુ ઠંડી ${loc(nm(cc))} પડશે, જ્યાં પારો ${deg(g(cc, 'temperature_2m_min', i))} સુધી ગગડી શકે છે.`); }
  if (by.rain) other.push(`${place(by.rain)} વરસાદ પડવાની પૂરી શક્યતા છે. ખેડૂતોએ પિયત અને કાપણી મુલતવી રાખવી, અને ખુલ્લામાં પડેલો પાક ઢાંકી દેવો.`);
  if (by.shower) other.push(`${place(by.shower)} હળવાં ઝાપટાં પડી શકે છે, એટલે પિયત એક દિવસ રોકી રાખવું.`);
  if (by.storm) other.push(`${place(by.storm)} 30 કિમી પ્રતિ કલાકથી વધુ ઝડપે જોરદાર પવન ફૂંકાઈ શકે છે. શેડ અને છાપરાં બાંધી રાખવાં.`);
  else if (by.wind) other.push(`${place(by.wind)} દિવસ દરમિયાન પવનની ગતિ 20 કિમી પ્રતિ કલાકથી વધુ રહેશે, એટલે ત્યાં દવાનો છંટકાવ ટાળવો.`);
  if (by.heat) other.push(`${place(by.heat)} ભારે ગરમી પડશે, અને પારો 40 ડિગ્રીને પાર જઈ શકે છે. બપોરે તડકામાં કામ ટાળવું અને પૂરતું પાણી પીવું.`);
  if (other.length) b += '\n\n## અન્ય ચેતવણી\n\n' + other.join('\n\n');

  // Temperature by region, as prose
  const rr = (ks, f) => { const a = ks.map(k => R(g(k, f, i))); const lo = Math.min(...a), hi = Math.max(...a); return lo === hi ? `${lo}` : `${lo} થી ${hi}`; };
  b += '\n\n## તાપમાન\n\n' + `રાજ્યમાં લઘુતમ તાપમાન ` + join(REG.map(([rn, ks]) => `${rn}માં ${rr(ks, 'temperature_2m_min')} ડિગ્રી`)) +
    ` રહેશે. દિવસનું મહત્તમ તાપમાન ` + join(REG.map(([rn, ks]) => `${rn}માં ${rr(ks, 'temperature_2m_max')}`)) + ` ડિગ્રી રહેશે.`;

  // ---- Next five days ----
  const outl = [];
  const mins = ahead.map(avgMin), dropAll = avgMin(i) - Math.min(...mins), riseAll = Math.max(...mins) - avgMin(i);
  if (dropAll >= 1.5) { const lowJ = ahead[mins.indexOf(Math.min(...mins))], lk = minK(lowJ);
    outl.push(`આગામી પાંચ દિવસમાં લઘુતમ તાપમાનમાં ધીમે ધીમે ${R(dropAll)} ડિગ્રી જેટલો ઘટાડો થશે, એટલે રાત અને વહેલી સવારની ઠંડી વધશે. ${dayW(lowJ)} ${loc(nm(lk))} તાપમાન ${deg(g(lk, 'temperature_2m_min', lowJ))} સુધી જઈ શકે છે.`); }
  else if (riseAll >= 1.5) outl.push(`આગામી પાંચ દિવસમાં લઘુતમ તાપમાનમાં ${R(riseAll)} ડિગ્રી જેટલો વધારો થશે, એટલે ઠંડીમાં રાહત મળશે.`);
  else outl.push('આગામી પાંચ દિવસમાં તાપમાનમાં ખાસ ફેરફાર થવાની શક્યતા નથી.');
  const rd = ahead.map(j => [j, ALLK.filter(k => (g(k, 'precipitation_probability_max', j) || 0) >= 40)]).filter(([, a]) => a.length);
  outl.push(rd.length ? rd.map(([j, a]) => `${dayW(j)} ${place(a)} ${a.some(k => (g(k, 'precipitation_probability_max', j) || 0) >= 60) ? '' : 'હળવા '}વરસાદની શક્યતા છે.`).join(' ') : 'આ દરમિયાન રાજ્યમાં ક્યાંય વરસાદની શક્યતા નથી.');
  const wd5 = ahead.map(j => [j, ALLK.filter(k => g(k, 'wind_speed_10m_max', j) >= 20)]).filter(([, a]) => a.length);
  if (wd5.length) outl.push(wd5.map(([j, a]) => `${dayW(j)} ${place(a)} પવનની ગતિ 20 કિમી પ્રતિ કલાકથી વધુ રહેશે.`).join(' '));
  const wet5 = ahead.map(j => [j, [...new Set(hazards(j).filter(([x]) => x === 'dew' || x === 'fog').flatMap(([, , ks]) => ks))]]).filter(([, a]) => a.length);
  if (wet5.length) outl.push('ઝાકળ કે ધુમ્મસ ' + join(wet5.map(([j, a]) => `${dayW(j)} ${a.length > 3 ? a.length + ' જિલ્લાઓમાં' : loc(join(a.map(nm)))}`)) + ' જોવા મળી શકે છે.');
  b += '\n\n## આગામી પાંચ દિવસ કેવું રહેશે હવામાન?\n\n' + outl.join(' ') + '\n\n' + ahead.map(dayLine).join('\n');

  // Farmers
  const ok = ALLK.filter(k => sprayOK(k, i)), bad = ALLK.filter(k => !sprayOK(k, i));
  b += '\n\n## ખેડૂતો માટે\n\n' + (bad.length === 0
    ? 'આજે આખા રાજ્યમાં પવન હળવો છે અને વરસાદ નથી, એટલે દવાના છંટકાવ માટે હવામાન અનુકૂળ છે. ઝાકળ સુકાય પછી સવારે છંટકાવ કરવો.'
    : `રાજ્યના ${ok.length} જિલ્લાઓમાં આજે દવાના છંટકાવ માટે હવામાન અનુકૂળ છે, પરંતુ ${place(bad)} પવન કે વરસાદને કારણે છંટકાવ ટાળવો.`) +
    (dewK.length || fogK.length ? ' ઝાકળ કે ધુમ્મસવાળા જિલ્લાઓમાં દવા છાંટતા પહેલાં ગ્રામસેવક કે કૃષિ વિજ્ઞાન કેન્દ્રની સલાહ લેવી.' : '');

  const im = imdPara(); if (im) b += '\n\n## હવામાન વિભાગે શું નોંધ્યું?\n\n' + im;
  b += govSection(1);
  b += CLOSE;

  const lines = [];
  if (fogK.length) lines.push(`ધુમ્મસ: ${fogK.length} જિલ્લા`);
  if (dewK.length) lines.push(`ઝાકળ: ${dewK.length} જિલ્લા`);
  ['frost', 'cold', 'rain', 'storm', 'heat'].forEach(x => by[x] && lines.length < 2 && lines.push(`${{ frost: 'હિમ', cold: 'ઠંડી', rain: 'વરસાદ', storm: 'જોરદાર પવન', heat: 'ગરમી' }[x]}: ${by[x].length} જિલ્લા`));
  if (!lines.length) lines.push('હવામાન સામાન્ય');
  lines.push(`સૌથી ઠંડું: ${nm(c)} ${R(cv)}°`, `સૌથી ગરમ: ${nm(h)} ${R(hv)}°`);
  const lv = ALLK.map(k => fogK.includes(k) ? Math.max(2, lvl(k, i)) : dewK.includes(k) ? Math.max(1, lvl(k, i)) : lvl(k, i));
  return { id: `${day}-daily`, kind: 'daily', title, description: lead.split('. ').slice(0, 2).join('. ').replace(/\.?$/, '.'), body: b,
    image: { levels: lv, head: 'ગુજરાત હવામાન', date: `${wd(day)}, ${dm(day)} ${day.slice(0, 4)}`, lines: lines.slice(0, 4), legend: 'આજની ચેતવણી' } };
}

// ---- Weekly article for farmers (Mondays), same news style ----------------------------------
function weekly(i) {
  const days = dt.slice(i, i + 7), idx = days.map((_, j) => i + j), last = idx[idx.length - 1];
  const span = days[0].slice(5, 7) === days[days.length - 1].slice(5, 7) ? `${+days[0].slice(8, 10)}–${dm(days[days.length - 1])}` : `${dm(days[0])} – ${dm(days[days.length - 1])}`;
  const mins = idx.map(avgMin), drop = mins[0] - Math.min(...mins.slice(1)), rise = Math.max(...mins.slice(1)) - mins[0];
  const lowJ = idx.reduce((a, j) => g(minK(j), 'temperature_2m_min', j) < g(minK(a), 'temperature_2m_min', a) ? j : a, idx[0]), lk = minK(lowJ);
  const coldFrom = idx.find(j => j > i && mins[0] - avgMin(j) >= 2);
  const rd = idx.map(j => [j, ALLK.filter(k => (g(k, 'precipitation_probability_max', j) || 0) >= 40)]).filter(([, a]) => a.length);
  const rainAll = [...new Set(rd.flatMap(([, a]) => a))];
  const wdy = idx.map(j => [j, ALLK.filter(k => g(k, 'wind_speed_10m_max', j) >= 20)]).filter(([, a]) => a.length);
  const windAll = [...new Set(wdy.flatMap(([, a]) => a))];
  const wetDays = idx.map(j => [j, [...new Set(hazards(j).filter(([x]) => x === 'dew' || x === 'fog').flatMap(([, , ks]) => ks))]]).filter(([, a]) => a.length);
  const okDay = (ks, j) => ks.filter(k => sprayOK(k, j)).length * 2 >= ks.length;

  // Headline from the two biggest stories of the week
  const st = [];
  if (drop >= 2) st.push([drop * 2, coldFrom != null ? `${fromW(coldFrom)} ઠંડી વધશે` : 'આ અઠવાડિયે ઠંડી વધશે']);
  else if (rise >= 2) st.push([3, 'આ અઠવાડિયે ઠંડીમાં રાહત']);
  if (rainAll.length) st.push([rainAll.length + 1, rainAll.length === 1 ? `${loc(nm(rainAll[0]))} ${dayW(rd[0][0])} વરસાદની શક્યતા` : `ગુજરાતના ${cnt(rainAll.length)} ${jil(rainAll.length)} વરસાદની શક્યતા`]);
  else st.push([1.5, 'અઠવાડિયા દરમિયાન વરસાદની શક્યતા નથી']);
  if (windAll.length) st.push([windAll.length, `${cnt(windAll.length)} ${jil(windAll.length)} પવનની ગતિ વધશે`]);
  const goodAll = idx.filter(j => okDay(ALLK, j));
  st.push([1, `દવા છાંટવા માટે ${cnt(goodAll.length)} દિવસ અનુકૂળ`]);
  st.sort((x, y) => y[0] - x[0]);
  const title = `ખેડૂતો માટે આ અઠવાડિયું: ${st[0][1]}, ${st[1][1]}`;

  // Opening paragraph
  const lead = [];
  if (drop >= 2) lead.push(`આ અઠવાડિયે ગુજરાતમાં ઠંડી વધશે. ${coldFrom != null ? fromW(coldFrom) + ' ' : ''}લઘુતમ તાપમાનમાં સરેરાશ ${R(drop)} ડિગ્રી જેટલો ઘટાડો થઈ શકે છે, અને ${dayW(lowJ)} ${loc(nm(lk))} પારો ${deg(g(lk, 'temperature_2m_min', lowJ))} સુધી ગગડી શકે છે.`);
  else if (rise >= 2) lead.push(`આ અઠવાડિયે લઘુતમ તાપમાનમાં ${R(rise)} ડિગ્રી જેટલો વધારો થશે, એટલે ઠંડીમાં રાહત મળશે.`);
  else lead.push(`આ અઠવાડિયે તાપમાનમાં ખાસ ફેરફાર થવાની શક્યતા નથી. સૌથી ઓછું તાપમાન ${dayW(lowJ)} ${loc(nm(lk))} ${deg(g(lk, 'temperature_2m_min', lowJ))} રહી શકે છે.`);
  lead.push(rd.length ? rd.map(([j, a]) => `${dayW(j)} ${place(a)} વરસાદની શક્યતા છે.`).join(' ') : 'અઠવાડિયા દરમિયાન રાજ્યમાં ક્યાંય વરસાદની શક્યતા નથી.');
  if (wdy.length) lead.push(wdy.map(([j, a]) => `${dayW(j)} ${place(a)} પવનની ગતિ 20 કિમી પ્રતિ કલાકથી વધુ રહેશે.`).join(' '));
  if (wetDays.length) lead.push(`ઝાકળ કે ધુમ્મસ ${join(wetDays.map(([j, a]) => `${dayW(j)} ${a.length > 3 ? a.length + ' જિલ્લાઓમાં' : loc(join(a.map(nm)))}`))} જોવા મળી શકે છે.`);
  let b = lead.join(' ');

  b += '\n\n## દિવસ પ્રમાણે હવામાન\n\n' + idx.map(dayLine).join('\n');

  // When to spray, per region, as sentences
  b += '\n\n## દવાનો છંટકાવ ક્યારે કરવો?\n\n' + REG.map(([rn, ks]) => {
    const bad = idx.filter(j => !okDay(ks, j)), where = rn === 'કચ્છ' ? 'કચ્છમાં' : `${rn}માં`;
    if (!bad.length) return `**${rn}:** આખું અઠવાડિયું પવન હળવો અને વરસાદ નથી, એટલે ${where} કોઈ પણ દિવસે છંટકાવ કરી શકાય. ઝાકળ સુકાય પછી સવારે છાંટવું.`;
    if (bad.length <= 2) return `**${rn}:** ${join(bad.map(j => wd(dt[j])))} સિવાયના બધા દિવસ છંટકાવ માટે અનુકૂળ છે. ${join(bad.map(j => wd(dt[j])))}ના રોજ પવન કે વરસાદને કારણે છંટકાવ ટાળવો.`;
    const good = idx.filter(j => okDay(ks, j));
    return `**${rn}:** ${good.length ? `છંટકાવ માટે ${join(good.map(j => wd(dt[j])))} વધુ સારા દિવસ છે.` : 'આ અઠવાડિયે પવન કે વરસાદને કારણે છંટકાવ માટે ખાસ સારો દિવસ નથી; દરરોજની આગાહી જોતા રહેવું.'}`;
  }).join('\n\n');

  // Irrigation, as one paragraph
  const reg = REG.map(([rn, ks]) => { const sum = f => ks.reduce((a, k) => a + idx.reduce((s2, j) => s2 + (g(k, f, j) || 0), 0), 0) / ks.length; return [rn, sum('precipitation_sum'), sum('et0_fao_evapotranspiration')]; });
  const dryR = reg.filter(([, r, e]) => r - e < -10), etLo = R(Math.min(...reg.map(x => x[2]))), etHi = R(Math.max(...reg.map(x => x[2])));
  b += '\n\n## પિયત\n\n' + (dryR.length === reg.length
    ? `આ અઠવાડિયે પાકને આશરે ${etLo === etHi ? etLo : etLo + ' થી ' + etHi} મિમી પાણીની જરૂર પડશે, પરંતુ વરસાદ ${rainAll.length ? 'ઘણો ઓછો છે' : 'નથી'}. એટલે બધા વિસ્તારોમાં જમીનનો ભેજ જોઈને પિયતનું આયોજન કરવું.`
    : reg.map(([rn, r, e]) => `${rn}માં વરસાદ આશરે ${R(r)} મિમી અને પાકની જરૂર આશરે ${R(e)} મિમી છે, એટલે ${r - e >= 0 ? 'પિયતની જરૂર નથી' : r - e > -10 ? 'જરૂર પ્રમાણે હળવું પિયત આપવું' : 'પિયતનું આયોજન કરવું'}.`).join(' '));

  if (drop >= 2) b += '\n\n## ઠંડીથી પાક અને પશુઓને બચાવો\n\n' + `${fromW(coldFrom ?? lowJ)} રાત્રે તાપમાન ઘટશે. જ્યાં પારો 10 ડિગ્રીથી નીચે જાય ત્યાં પશુઓને રાત્રે બંધ અને હૂંફાળી જગ્યામાં રાખવાં, અને ધરુવાડિયું ઢાંકી રાખવું. તાપમાન 4 ડિગ્રીની આસપાસ જાય તો સાંજે હળવું પિયત આપવાથી હિમથી રક્ષણ મળે છે.`;
  b += govSection(7);
  b += CLOSE;

  const lv = ALLK.map(k => Math.max(...idx.map(j => lvl(k, j))));
  const lines = [st[0][1], rainAll.length ? `વરસાદ: ${rainAll.length} જિલ્લા` : 'વરસાદ નથી', `સૌથી ઠંડું: ${nm(lk)} ${R(g(lk, 'temperature_2m_min', lowJ))}°`];
  return { id: `${days[0]}-weekly`, kind: 'weekly', title, description: lead.slice(0, 2).join(' '), body: b,
    image: { levels: lv, head: 'ખેડૂતો માટે અઠવાડિયું', date: span, lines, legend: 'અઠવાડિયાની સૌથી ઊંચી ચેતવણી' } };
}

const q = s => JSON.stringify(s);
function write(a) {
  const md = path.join(root, 'content', 'articles', a.id + '.md');
  if (fs.existsSync(md) && !force) { console.log('exists', a.id); return; }
  if (fs.existsSync(md)) { const old = fs.readFileSync(md, 'utf8'); if (/^published:\s*true/m.test(old)) { console.log('already published, not replaced', a.id); return; } }
  fs.mkdirSync(path.dirname(md), { recursive: true });
  fs.mkdirSync(path.join(root, 'news', 'img'), { recursive: true });
  const fm = ['---', `published: false`, `title: ${q(a.title)}`, `description: ${q(a.description)}`, `kind: ${a.kind}`,
    `editor: ${q('Bhini ‘Farmer’')}`, `image: ${q('/news/img/' + a.id + '.png')}`, `image_alt: ${q(a.image.head + ', ' + a.image.date + ': જિલ્લાવાર ચેતવણીનો નકશો')}`,
    `drafted_at: ${q(new Date().toISOString())}`, `published_at: ""`, '---', ''].join('\n');
  fs.writeFileSync(md, fm + a.body);
  fs.writeFileSync(path.join(root, 'news', 'img', a.id + '.spec.json'), JSON.stringify(a.image));
  console.log('draft', a.id, '|', a.title);
}
write(daily(i0));
if (args.includes('--weekly') || dObj(today).getUTCDay() === 1) write(weekly(i0));
