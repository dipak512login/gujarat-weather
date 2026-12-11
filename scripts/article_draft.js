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
  return `ભારતીય હવામાન વિભાગ (IMD), અમદાવાદ કેન્દ્રના ${/^\d{4}-\d\d-\d\d$/.test(o.date || '') ? dm(o.date) : (o.date || 'તાજા')}ના અહેવાલ પ્રમાણે, સૌથી વધુ તાપમાન ${loc(sn(hot))} ${hot.max}° અને સૌથી ઓછું તાપમાન ${loc(sn(cold))} ${cold.min}° નોંધાયું. ` +
    (wet.length ? `વરસાદ ${join(wet.map(s => `${sn(s)} (${s.rain} મિમી)`))}માં નોંધાયો.` : 'છેલ્લા 24 કલાકમાં કોઈ સ્ટેશન પર વરસાદ નોંધાયો નથી.');
}
const CLOSE = `\n\nજિલ્લાવાર કલાક પ્રમાણે આગાહી, દવાના છંટકાવનો સમય અને ગુજરાતીમાં બોલતી ચેતવણી માટે [gujarathavaman.in](${SITE}) જુઓ.\n\n*આ લેખ હવામાન મોડેલની આગાહી પરથી તૈયાર કરાયો છે અને સંપાદકે તપાસ્યો છે. ચક્રવાત, ભારે વરસાદ કે અન્ય જોખમમાં હંમેશાં IMD અને સ્થાનિક તંત્રની સત્તાવાર ચેતવણી અનુસરો.*\n`;

function daily(i) {
  const day = dt[i], hz = hazards(i), lv = ALLK.map(k => lvl(k, i));
  const n2 = lv.filter(x => x >= 2).length, n1 = lv.filter(x => x === 1).length, n0 = lv.filter(x => x === 0).length;
  const c = minK(i), h = maxK(i), winter = g(c, 'temperature_2m_min', i) < 16;
  const top = hz.filter(([x]) => x !== 'dry').slice(0, 2).map(([, name, ks]) => ks.length > 3 ? `${ks.length} જિલ્લામાં ${name}` : `${ks.map(nm).join('-')}માં ${name}`);
  const tempBit = winter ? `${loc(nm(c))} લઘુતમ ${R(g(c, 'temperature_2m_min', i))}°` : `${loc(nm(h))} મહત્તમ ${R(g(h, 'temperature_2m_max', i))}°`;
  const head = top.length ? `${top.join(', ')}; ${tempBit}` : `મોટા ભાગના ગુજરાતમાં હવામાન સામાન્ય, ${tempBit}`;
  const title = `ગુજરાત હવામાન, ${dm(day)}: ${head}`;
  const anyRain = ALLK.some(k => (g(k, 'precipitation_probability_max', i) || 0) >= 40);
  const lead = `આજે, ${wd(day)} ${dm(day)}ના રોજ, ગુજરાતના 34 જિલ્લામાંથી ${n2 ? `${n2} જિલ્લામાં “સાવધાન” કે વધુ ગંભીર, ` : ''}${n1} જિલ્લામાં “ધ્યાન રાખો” અને ${n0} જિલ્લામાં “સારું” હવામાન છે. ` +
    `સૌથી ઓછું તાપમાન ${loc(nm(c))} ${R(g(c, 'temperature_2m_min', i))}° અને સૌથી વધુ તાપમાન ${loc(nm(h))} ${R(g(h, 'temperature_2m_max', i))}° રહેવાની શક્યતા છે. ` +
    (anyRain ? '' : 'રાજ્યમાં ક્યાંય વરસાદની શક્યતા નથી.');
  let b = lead.trim();
  if (hz.length) b += '\n\n## મુખ્ય ચેતવણી\n\n' + hz.map(([x, name, ks]) => `**${name}:** ${hazardText(x, ks, i)}`).join('\n\n');
  b += '\n\n## વિસ્તાર પ્રમાણે\n\n' + REG.map(([rn, ks]) => {
    const tn = ks.map(k => R(g(k, 'temperature_2m_min', i))), tx = ks.map(k => R(g(k, 'temperature_2m_max', i)));
    const r = (a) => Math.min(...a) === Math.max(...a) ? `${Math.min(...a)}°` : `${Math.min(...a)}–${Math.max(...a)}°`;
    const hh = hz.map(([x, name, all]) => [name, all.filter(k => ks.includes(k))]).filter(([, a]) => a.length).map(([name, a]) => ks.length === 1 ? name : `${name} (${join(a.map(nm))})`);
    return `- **${rn}:** લઘુતમ ${r(tn)}, મહત્તમ ${r(tx)}.${hh.length ? ' ' + hh.join('; ') + '.' : ' કોઈ ખાસ ચેતવણી નથી.'}`;
  }).join('\n');
  const ok = ALLK.filter(k => sprayOK(k, i)), bad = ALLK.filter(k => !sprayOK(k, i));
  b += '\n\n## ખેડૂતો માટે\n\n' + (ok.length === 34 ? 'આજે બધા જિલ્લામાં પવન હળવો અને વરસાદ નથી, એટલે દવાના છંટકાવ માટે હવામાન અનુકૂળ છે. સવારે ઝાકળ સુકાય પછી છાંટો.'
    : `${ok.length} જિલ્લામાં દવાના છંટકાવ માટે હવામાન અનુકૂળ છે. ${loc(listN(bad, 6))} પવન કે વરસાદને કારણે છંટકાવ ટાળો.`) +
    (hz.find(([x]) => x === 'dew' || x === 'fog') ? ' ભેજ અને ધુમ્મસવાળા જિલ્લામાં પાકમાં રોગનાં શરૂઆતનાં ચિહ્નો તપાસો, અને દવા છાંટતા પહેલાં ગ્રામસેવક કે કૃષિ વિજ્ઞાન કેન્દ્રની સલાહ લો.' : '');
  const im = imdPara(); if (im) b += '\n\n## IMD નું માપ\n\n' + im;
  b += CLOSE;
  const lines = hz.filter(([x]) => x !== 'dry').slice(0, 2).map(([, name, ks]) => ks.length > 2 ? `${name}: ${ks.length} જિલ્લા` : `${name}: ${ks.map(nm).join(', ')}`);
  if (!lines.length) lines.push('ખાસ ચેતવણી નથી');
  lines.push(`સૌથી ઠંડું: ${nm(c)} ${R(g(c, 'temperature_2m_min', i))}°`, `સૌથી ગરમ: ${nm(h)} ${R(g(h, 'temperature_2m_max', i))}°`);
  return { id: `${day}-daily`, kind: 'daily', title, description: lead.trim(), body: b, image: { levels: lv, head: 'ગુજરાત હવામાન', date: `${wd(day)}, ${dm(day)} ${day.slice(0, 4)}`, lines, legend: 'આજની ચેતવણી' } };
}

function weekly(i) {
  const days = dt.slice(i, i + 7), idx = days.map((_, j) => i + j);
  const span = days[0].slice(5, 7) === days[days.length - 1].slice(5, 7) ? `${+days[0].slice(8, 10)}–${dm(days[days.length - 1])}` : `${dm(days[0])} – ${dm(days[days.length - 1])}`;
  const title = `આ અઠવાડિયે ખેડૂતો માટે હવામાન (${span})`;
  const perDay = idx.map(j => { const hz = hazards(j).filter(([x]) => x !== 'dry');
    return `- **${wd(dt[j])} ${dm(dt[j])}:** ` + (hz.length ? hz.slice(0, 3).map(([, name, ks]) => `${name} (${ks.length <= 3 ? join(ks.map(nm)) : ks.length + ' જિલ્લા'})`).join('; ') + '.' : 'મોટા ભાગે સારું હવામાન.'); });
  const rainDays = idx.filter(j => ALLK.some(k => (g(k, 'precipitation_probability_max', j) || 0) >= 40));
  const coldK = idx.map(j => minK(j)), cj = idx.reduce((a, j) => g(minK(j), 'temperature_2m_min', j) < g(minK(a), 'temperature_2m_min', a) ? j : a, idx[0]), ck = minK(cj);
  const lead = `${span} દરમિયાન ` + (rainDays.length ? `${rainDays.length} દિવસ ક્યાંક ને ક્યાંક વરસાદની શક્યતા છે. ` : 'ગુજરાતમાં વરસાદની શક્યતા નથી. ') +
    `અઠવાડિયાનું સૌથી ઓછું તાપમાન ${wd(dt[cj])}ના રોજ ${loc(nm(ck))} ${R(g(ck, 'temperature_2m_min', cj))}° રહેવાની શક્યતા છે.`;
  let b = lead + '\n\n## દિવસ પ્રમાણે\n\n' + perDay.join('\n');
  b += '\n\n## દવાના છંટકાવ માટે સારા દિવસ\n\n' + REG.map(([rn, ks]) => {
    const good = idx.filter(j => ks.filter(k => sprayOK(k, j)).length * 2 >= ks.length).map(j => wd(dt[j]));
    return `- **${rn}:** ${good.length ? join(good) : 'આ અઠવાડિયે પવન કે વરસાદને કારણે ખાસ સારો દિવસ નથી; દરરોજની આગાહી જુઓ'}.`;
  }).join('\n');
  b += '\n\n## પિયત\n\n' + REG.map(([rn, ks]) => {
    const sum = f => ks.reduce((a, k) => a + idx.reduce((s, j) => s + (g(k, f, j) || 0), 0), 0) / ks.length;
    const rain = sum('precipitation_sum'), et = sum('et0_fao_evapotranspiration'), bal = rain - et;
    return `- **${rn}:** વરસાદ આશરે ${R(rain)} મિમી, પાકની પાણીની જરૂર આશરે ${R(et)} મિમી. ` + (bal >= 0 ? 'વરસાદ પૂરતો છે.' : bal > -10 ? 'જરૂર પ્રમાણે હળવું પિયત આપો.' : 'વરસાદ પૂરતો નથી; જમીનનો ભેજ જોઈને પિયતનું આયોજન કરો.');
  }).join('\n');
  b += CLOSE;
  const lv = ALLK.map(k => Math.max(...idx.map(j => lvl(k, j))));
  const lines = [rainDays.length ? `વરસાદની શક્યતા: ${rainDays.length} દિવસ` : 'આ અઠવાડિયે વરસાદ નથી', `સૌથી ઠંડું: ${nm(ck)} ${R(g(ck, 'temperature_2m_min', cj))}°`, `(${wd(dt[cj])})`];
  return { id: `${days[0]}-weekly`, kind: 'weekly', title, description: lead, body: b, image: { levels: lv, head: 'ખેડૂતો માટે અઠવાડિયું', date: span, lines, legend: 'અઠવાડિયાની સૌથી ઊંચી ચેતવણી' } };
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
