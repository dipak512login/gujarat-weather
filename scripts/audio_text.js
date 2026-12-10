// Builds the short Gujarati spoken alert for every district from data/summary.json.
// It reuses the page's own rules (the //@rules{ ... //@rules} blocks in index.html),
// so the audio always says the same thing as the dashboard.
// Output: data/audio/text.json  {day, date, items:{slug:{text, level}}}
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const blocks = [...html.matchAll(/\/\/@rules\{([\s\S]*?)\/\/@rules\}/g)].map(m => m[1]).join('\n');
const S = JSON.parse(fs.readFileSync(path.join(root, 'data', 'summary.json'), 'utf8'));
const { D, A, advs, lvl, g } = new Function('S', blocks + '\nreturn {D,A,advs,lvl,g};')(S);

// After 6 pm IST the day is mostly over, so speak about tomorrow.
const ist = new Date(Date.now() + 5.5 * 3600e3);
const today = ist.toISOString().slice(0, 10);
let day = Math.max(0, S.data[0].daily.time.indexOf(today));
if (ist.getUTCHours() >= 18) day += 1;
day = Math.min(day, S.data[0].daily.time.length - 1);
const when = S.data[0].daily.time[day] === today ? 'આજે' : 'આવતીકાલે';

const LV = ['સારું', 'ધ્યાન રાખો', 'સાવધાન', 'ગંભીર'];
const say = s => s.replace(/\//g, ' અને ').replace(/\s+/g, ' ').trim();
const r10 = v => Math.round(v / 10) * 10;

const items = {};
D.forEach((d, k) => {
  const al = advs(k, day).sort((a, b) => A[b].l - A[a].l).slice(0, 3);
  const lv = lvl(k, day);
  const parts = [`${d.gu} જિલ્લો.`, `${when} હવામાન: ${LV[lv]}.`];
  for (const a of al) {
    let title = A[a].gu[0];
    const tn = g(k, 'temperature_2m_min', day), tx = g(k, 'temperature_2m_max', day);
    const rp = g(k, 'precipitation_probability_max', day) || 0;
    if ((a === 'cold' || a === 'frost') && tn != null) title += `, ઓછામાં ઓછું ${Math.round(tn)} ડિગ્રી`;
    if (a === 'heat' && tx != null) title += `, ${Math.round(tx)} ડિગ્રી સુધી`;
    if (a === 'rain' || a === 'shower') title += `, લગભગ ${r10(rp)} ટકા શક્યતા`;
    parts.push(`${say(title)}. ${say(A[a].gu[1])}`);
  }
  if (!al.length) parts.push('કોઈ ખાસ ચેતવણી નથી.');
  parts.push('આ મોડેલનું અનુમાન છે. સત્તાવાર ચેતવણી માટે હવામાન વિભાગની સૂચના જુઓ.');
  items[d.slug] = { text: parts.join(' '), level: lv };
});

fs.mkdirSync(path.join(root, 'data', 'audio'), { recursive: true });
fs.writeFileSync(path.join(root, 'data', 'audio', 'text.json'),
  JSON.stringify({ day, date: S.data[0].daily.time[day], when, items }, null, 1));
console.log(`day ${day} (${when}), ${Object.keys(items).length} districts`);
console.log(items[D[17].slug].text);
