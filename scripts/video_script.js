// Writes video/script.json: the scenes of the 1-minute daily Gujarati weather video.
// Each scene has what is shown on screen (digits) and what the voice says (numbers as Gujarati
// words, because the speech model reads words, not digits). scripts/video_render.py turns it
// into video/today.mp4. It reuses the site's own alert rules (//@rules blocks in template.html).
// Usage: node scripts/video_script.js [YYYY-MM-DD]
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'template.html'), 'utf8');
const blocks = [...html.matchAll(/\/\/@rules\{([\s\S]*?)\/\/@rules\}/g)].map(m => m[1]).join('\n');
const S = JSON.parse(fs.readFileSync(path.join(root, 'data', 'summary.json'), 'utf8'));
const { D, advs, g, fogL } = new Function('S', blocks + '\nreturn {D,advs,g,fogL};')(S);

const ist = new Date(Date.now() + 5.5 * 3600e3), day = process.argv[2] || ist.toISOString().slice(0, 10);
const dt = S.data[0].daily.time, i = Math.max(0, dt.indexOf(day));
const R = Math.round, nm = k => D[k].gu, ALL = D.map((_, k) => k);
const MON = ['જાન્યુઆરી', 'ફેબ્રુઆરી', 'માર્ચ', 'એપ્રિલ', 'મે', 'જૂન', 'જુલાઈ', 'ઓગસ્ટ', 'સપ્ટેમ્બર', 'ઓક્ટોબર', 'નવેમ્બર', 'ડિસેમ્બર'];
const WD = ['રવિવાર', 'સોમવાર', 'મંગળવાર', 'બુધવાર', 'ગુરુવાર', 'શુક્રવાર', 'શનિવાર'];
// Gujarati number words 0–100 (Gujarati numbers are irregular, so a table is the only safe way).
const NW = ('શૂન્ય એક બે ત્રણ ચાર પાંચ છ સાત આઠ નવ દસ અગિયાર બાર તેર ચૌદ પંદર સોળ સત્તર અઢાર ઓગણીસ વીસ ' +
  'એકવીસ બાવીસ ત્રેવીસ ચોવીસ પચ્ચીસ છવ્વીસ સત્તાવીસ અઠ્ઠાવીસ ઓગણત્રીસ ત્રીસ એકત્રીસ બત્રીસ તેત્રીસ ચોત્રીસ પાંત્રીસ છત્રીસ સાડત્રીસ આડત્રીસ ઓગણચાલીસ ચાલીસ ' +
  'એકતાલીસ બેતાલીસ તેતાલીસ ચુંમાલીસ પિસ્તાલીસ છેતાલીસ સુડતાલીસ અડતાલીસ ઓગણપચાસ પચાસ').split(' ');
const w = n => { n = R(n); return n >= 0 && n < NW.length ? NW[n] : String(n); };
const join = a => a.length <= 1 ? (a[0] || '') : a.slice(0, -1).join(', ') + ' અને ' + a[a.length - 1];
const d0 = new Date(dt[i] + 'T12:00:00Z'), dateG = `${+dt[i].slice(8)} ${MON[+dt[i].slice(5, 7) - 1]}, ${WD[d0.getUTCDay()]}`;
const dateS = `${w(+dt[i].slice(8))} ${MON[+dt[i].slice(5, 7) - 1]}, ${WD[d0.getUTCDay()]}`;
const tn = k => g(k, 'temperature_2m_min', i), tx = k => g(k, 'temperature_2m_max', i);

// Warning level per district, same limits as the site's map (IMD colours).
const COAST = new Set(['kutch', 'devbhoomi-dwarka', 'jamnagar', 'porbandar', 'junagadh', 'gir-somnath', 'amreli', 'bhavnagar', 'morbi', 'bharuch', 'surat', 'navsari', 'valsad', 'anand', 'ahmedabad']);
function level(k) {
  const a = tn(k), b = tx(k), mm = g(k, 'precipitation_sum', i) || 0, ws = g(k, 'wind_speed_10m_max', i) || 0, c = g(k, 'weather_code', i);
  return Math.max(a <= 2 ? 3 : a <= 4 ? 2 : a <= 10 ? 1 : 0, b >= 47 ? 3 : b >= 45 ? 2 : b >= (COAST.has(D[k].slug) ? 37 : 40) ? 1 : 0,
    mm >= 204.5 ? 3 : mm >= 115.6 ? 2 : mm >= 64.5 || [95, 96, 99].includes(c) ? 1 : 0, ws >= 50 ? 3 : ws >= 40 ? 2 : ws >= 30 ? 1 : 0, fogL(k, i) >= 2 ? 2 : 0);
}
const LV = ALL.map(level);
const by = key => ALL.filter(k => advs(k, i).includes(key));
const cold = ALL.filter(k => tn(k) <= 10).sort((a, b) => tn(a) - tn(b)), fog = ALL.filter(k => fogL(k, i) >= 2), dew = ALL.filter(k => fogL(k, i) === 1);
const rain = ALL.filter(k => (g(k, 'precipitation_probability_max', i) || 0) >= 40).sort((a, b) => g(b, 'precipitation_probability_max', i) - g(a, 'precipitation_probability_max', i));
const hot = ALL.filter(k => tx(k) >= 40).sort((a, b) => tx(b) - tx(a)), windy = ALL.filter(k => (g(k, 'wind_speed_10m_max', i) || 0) >= 25);
const few = (ks, n = 3) => ks.length > n ? join(ks.slice(0, n).map(nm)) + ` સહિત ${ks.length} જિલ્લા` : join(ks.map(nm));
const fewS = (ks, n = 3) => ks.length > n ? join(ks.slice(0, n).map(nm)) + ` સહિત ${w(ks.length)} જિલ્લા` : join(ks.map(nm));
const coldK = ALL.reduce((a, k) => tn(k) < tn(a) ? k : a, 0), hotK = ALL.reduce((a, k) => tx(k) > tx(a) ? k : a, 0);

const scenes = [];
// 1. Title
scenes.push({ kind: 'title', title: 'ગુજરાતનું હવામાન', sub: dateG,
  say: `નમસ્કાર. ગુજરાત હવામાનમાં આપનું સ્વાગત છે. આજે ${dateS}. જોઈએ, આજે ગુજરાતમાં હવામાન કેવું રહેશે.` });
// 2. Map: warnings
const warn = [], warnS = [];
if (rain.length) { warn.push(`🌧️ ${few(rain)}માં વરસાદની શક્યતા`); warnS.push(`${fewS(rain)}માં વરસાદની શક્યતા છે`); }
if (fog.length) { warn.push(`🌫️ ${few(fog)}માં વહેલી સવારે ધુમ્મસ`); warnS.push(`${fewS(fog)}માં વહેલી સવારે ધુમ્મસ રહી શકે`); }
if (cold.length) { warn.push(`❄️ ${few(cold)}માં 10° કે ઓછું`); warnS.push(`${fewS(cold)}માં સવારે ઠંડી દસ ડિગ્રી કે તેથી નીચે જશે`); }
if (hot.length) { warn.push(`🔥 ${few(hot)}માં 40° કે વધુ`); warnS.push(`${fewS(hot)}માં તાપમાન ચાલીસ ડિગ્રી કે તેથી વધુ રહેશે`); }
if (windy.length) { warn.push(`💨 ${few(windy)}માં જોરદાર પવન`); warnS.push(`${fewS(windy)}માં પવન વધારે રહેશે`); }
const anyWarn = LV.some(v => v > 0);
scenes.push({ kind: 'map', title: anyWarn ? 'આજે ક્યાં ધ્યાન રાખવું' : 'આજે કોઈ મોટી ચેતવણી નથી', levels: LV,
  labels: ALL.map(k => ({ slug: D[k].slug, text: `${R(tn(k))}°` })),
  lines: warn.length ? warn : ['આખા ગુજરાતમાં હવામાન સામાન્ય'],
  say: (anyWarn ? 'નકશામાં પીળો, નારંગી કે લાલ રંગ ચેતવણી બતાવે છે. ' : 'નકશામાં આખું ગુજરાત લીલું છે: આજે હવામાનની કોઈ મોટી ચેતવણી નથી. ') +
    (warnS.length ? warnS.join('. ') + '.' : '') });
// 3. Temperatures
scenes.push({ kind: 'temps', title: 'તાપમાન',
  lines: [`સૌથી ઠંડી સવાર: ${nm(coldK)} ${R(tn(coldK))}°`, `સૌથી ગરમ બપોર: ${nm(hotK)} ${R(tx(hotK))}°`],
  cities: ['ahmedabad', 'surat', 'vadodara', 'rajkot', 'bhavnagar', 'kutch'].map(s => D.findIndex(d => d.slug === s)).filter(k => k >= 0)
    .map(k => ({ name: nm(k), lo: R(tn(k)), hi: R(tx(k)) })),
  say: `સૌથી ઠંડી સવાર ${nm(coldK)}માં રહેશે, આશરે ${w(tn(coldK))} ડિગ્રી. સૌથી વધુ ગરમી ${nm(hotK)}માં, ${w(tx(hotK))} ડિગ્રી સુધી. ` +
    `અમદાવાદમાં સવારે ${w(tn(D.findIndex(d => d.slug === 'ahmedabad')))} અને બપોરે ${w(tx(D.findIndex(d => d.slug === 'ahmedabad')))} ડિગ્રી રહેશે.` });
// 4. Farmers
const farm = [], farmS = [];
if (dew.length + fog.length) { farm.push('💧 ઝાકળ અને ભેજ: જીરું, વરિયાળીમાં રોગ પર નજર રાખો'); farmS.push(`${fewS(dew.concat(fog))}માં ઝાકળ અને ભેજ રહેશે. જીરું અને વરિયાળીમાં રોગ પર નજર રાખો, અને ભેજવાળા દિવસે પિયત ટાળો`); }
const frost = by('frost');
if (frost.length) { farm.push(`🧊 ${few(frost)}: હિમનું જોખમ, સાંજે હળવું પિયત`); farmS.push(`${fewS(frost)}માં હિમનું જોખમ છે. સાંજે હળવું પિયત આપો`); }
if (rain.length) { farm.push('☔ કાપેલો પાક ઢાંકી રાખો, છંટકાવ મુલતવી'); farmS.push('જ્યાં વરસાદની શક્યતા છે ત્યાં કાપેલો પાક ઢાંકી રાખો અને દવાનો છંટકાવ મુલતવી રાખો'); }
const good = ALL.filter(k => advs(k, i).includes('good'));
if (good.length >= 10) { farm.push(`✅ ${good.length} જિલ્લામાં છંટકાવ અને ખેતીકામ માટે સારો દિવસ`); farmS.push(`${w(good.length)} જિલ્લામાં દવાના છંટકાવ અને ખેતીકામ માટે આજનો દિવસ સારો છે`); }
if (!farm.length) { farm.push('હવામાન સામાન્ય: રોજનું ખેતીકામ કરી શકાય'); farmS.push('હવામાન સામાન્ય છે, રોજનું ખેતીકામ કરી શકાય'); }
scenes.push({ kind: 'list', title: 'ખેડૂતો માટે', lines: farm.slice(0, 3), say: 'હવે ખેડૂતો માટે. ' + farmS.slice(0, 3).join('. ') + '.' });
// 5. Next days
const nx = [i + 1, i + 2, i + 3].filter(j => j < dt.length);
if (nx.length) {
  const avg = j => ALL.reduce((s, k) => s + g(k, 'temperature_2m_min', j), 0) / ALL.length, dlt = avg(nx[nx.length - 1]) - avg(i);
  const wetD = nx.filter(j => ALL.some(k => (g(k, 'precipitation_probability_max', j) || 0) >= 40));
  const trend = dlt <= -1.5 ? 'ઠંડી વધશે' : dlt >= 1.5 ? 'ઠંડી ઘટશે' : 'તાપમાન લગભગ સરખું રહેશે';
  scenes.push({ kind: 'list', title: `આગામી ${nx.length} દિવસ`,
    lines: [trend, wetD.length ? 'કેટલાક જિલ્લામાં વરસાદની શક્યતા' : 'વરસાદની શક્યતા નથી'],
    say: `આગામી ${w(nx.length)} દિવસમાં ${trend}, અને ${wetD.length ? 'કેટલાક જિલ્લામાં વરસાદની શક્યતા છે' : 'વરસાદની શક્યતા નથી'}.` });
}
// 6. Outro
scenes.push({ kind: 'outro', title: 'gujarathavaman.in', sub: 'તમારા જિલ્લાની આગાહી, ખેડૂતો માટે સલાહ, ગુજરાતીમાં સાંભળો',
  say: 'તમારા જિલ્લાની આગાહી અને પાક મુજબ સલાહ માટે જુઓ ગુજરાત હવામાન ડોટ ઇન. આ વીડિયો આગળ મોકલો. આભાર.' });

fs.mkdirSync(path.join(root, 'video'), { recursive: true });
fs.writeFileSync(path.join(root, 'video', 'script.json'), JSON.stringify({ date: dt[i], scenes }, null, 1));
console.log(scenes.map(s => s.say).join('\n'));
