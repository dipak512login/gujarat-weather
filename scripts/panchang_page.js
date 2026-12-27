/* ---- panchang page: hero, tiles, day timeline, upcoming list ---------------------------------------- */
const GUL=[6,5,4,3,2,1,0],YAM=[4,3,2,1,0,6,5];// Gulik and Yamaghant: which eighth of the day, by JS weekday
const DISHA=['પશ્ચિમ','પૂર્વ','ઉત્તર','ઉત્તર','દક્ષિણ','પશ્ચિમ','પૂર્વ'];
const nowISO=()=>{const n=istNow();return ymd(n)+'T'+String(n.getHours()).padStart(2,'0')+':'+String(n.getMinutes()).padStart(2,'0')};
const span8=(sr,ss,k)=>{const L=(ss-sr)/8;return[sr+L*k,sr+L*(k+1)]};
const isoToMin=(s,base)=>{const x=pT(s);return x.min+(x.d>base?1440:x.d<base?-1440:0)};
function curKarana(x){const n=nowISO();return(x.karana||[]).find(k=>k[1]<=n&&n<k[2])||(x.karana||[])[0]}
function heroHTML(x,T,wd,nm,dn,sr,ss){
 const mo=P.moon&&P.moon[slug]?P.moon[slug].find(r=>r[0]===x.date):null,kr=curKarana(x),n=nowISO();
 const chip=(t,c)=>`<span class="hc" style="background:${c}">${t}</span>`;
 const tk=x.kshaya?`<em class="tag">આજે ${esc(x.kshaya)} ક્ષય તિથિ</em>`:x.vriddhi?'<em class="tag">વૃદ્ધિ તિથિ</em>':'';
 return `<p class="dt">${esc(gd(x.date))} ${x.date.slice(0,4)}, <b>${esc(x.vaar)}</b></p>
 <p class="big">${esc(pLine(x))}</p>
 <div class="hcs">${chip('વિક્રમ સંવત '+x.samvat,'#fff')}${chip('શક '+x.shak,'#fff')}${chip((x.rutu==='શિશિર'||x.rutu==='હેમંત'?'❄️ ':x.rutu==='વર્ષા'?'🌧️ ':x.rutu==='ગ્રીષ્મ'?'☀️ ':'🌼 ')+x.rutu+' ઋતુ','#fff')}${chip((x.ayana==='ઉત્તરાયણ'?'⬆️ ':'⬇️ ')+x.ayana,'#fff')}</div>
 <div class="pg">
 <div class="t1"><b>🌙 તિથિ</b><span>${esc(x.tithi)}</span><small>${esc(gTime(x.tithi_end,x.date))} સુધી, પછી ${esc(x.next_tithi)}</small>${tk}</div>
 <div class="t2"><b>✨ નક્ષત્ર</b><span>${esc(x.nak)}</span><small>${esc(gTime(x.nak_end,x.date))} સુધી, પછી ${esc(x.next_nak)}</small></div>
 <div class="t3"><b>🔗 યોગ</b><span>${esc(x.yoga)}</span><small>${esc(gTime(x.yoga_end,x.date))} સુધી</small></div>
 <div class="t4"><b>➗ કરણ</b><span>${esc(kr?kr[0]:'—')}</span><small>${kr?esc(gTime(kr[2],x.date))+' સુધી':''}</small></div>
 <div class="t5 wide"><b>👶 આજે જન્મેલા બાળકની રાશિ</b><span>${esc(x.moon_rashi)} <i class="ak">${esc(x.akshar)}</i></span>
  <small>${x.moon_rashi_end?`${esc(gTime(x.moon_rashi_end,x.date))} પછી ${esc(x.next_moon_rashi)} <i class="ak">${esc(x.next_akshar)}</i>`:'આખો દિવસ આ જ રાશિ'}</small></div>
 <div class="t6"><b>🌅 સૂર્યોદય · 🌇 અસ્ત</b><span>${sr} · ${ss||'—'}</span><small>${esc(dn)}</small></div>
 <div class="t7"><b>🌙 ચંદ્રોદય · અસ્ત</b><span class="sm">${mo&&mo[1]?esc(gTime(mo[1])):'—'}<br>${mo&&mo[2]?esc(gTime(mo[2])):'—'}</span><small>ઉદય · અસ્ત, ${esc(dn)}</small></div>
 <div class="t8 wide"><b>🧭 દિશાશૂળ</b><span>${DISHA[wd]} દિશા</span><small>પરંપરા મુજબ આજે આ દિશામાં લાંબી મુસાફરી ટાળવામાં આવે છે.</small></div>
 </div>`}
/* the day as a bar from sunrise to sunset, with the times people look for, and "now" */
function timelineHTML(x,T,wd,nm){if(!T)return '<p>લોડ થાય છે…</p>';
 const sr=T.sr,ss=T.ss,L=ss-sr,pc=m=>Math.max(0,Math.min(100,(m-sr)/L*100)),mu=L/15;
 const items=[['⛔','રાહુ કાળ',...span8(sr,ss,RAHU[wd]),'#e5484d','ટાળવું'],['⚠️','યમઘંટ કાળ',...span8(sr,ss,YAM[wd]),'#f08a24','ટાળવું'],
  ['🟣','ગુલિક કાળ',...span8(sr,ss,GUL[wd]),'#8e5bd6','પરંપરામાં સામાન્ય']];
 if(wd!==3)items.push(['✅','અભિજિત મુહૂર્ત',sr+mu*7,sr+mu*8,'#2e9e5b','સૌથી શુભ']);
 (x.karana||[]).filter(k=>k[0].startsWith('વિષ્ટિ')).forEach(k=>{const a=isoToMin(k[1],x.date),b=isoToMin(k[2],x.date);if(b>sr&&a<ss)items.push(['🔴','ભદ્રા',a,b,'#b42318','ટાળવું'])});
 items.sort((p,q)=>p[2]-q[2]);
 const bar=items.map(z=>`<i style="left:${pc(z[2])}%;width:${Math.max(1.5,pc(z[3])-pc(z[2]))}%;background:${z[4]}" title="${z[1]}"></i>`).join('');
 const now=nm>=sr&&nm<=ss?`<b class="nw" style="left:${pc(nm)}%"><span>હમણાં</span></b>`:'';
 const ticks=[0,.25,.5,.75,1].map(f=>`<u style="left:${f*100}%">${mm2(sr+L*f)}</u>`).join('');
 const list=items.map(z=>{const on=nm>=z[2]&&nm<z[3];return `<li${on?' class="on"':''}><span class="dot" style="background:${z[4]}"></span><b>${z[0]} ${z[1]}</b><span>${mm2(z[2])} – ${mm2(z[3])}</span><small>${z[5]}${on?' · ચાલુ છે':''}</small></li>`}).join('');
 return `<div class="tl"><div class="tlb">${bar}${now}</div><div class="tlt">${ticks}</div></div><ul class="tll">${list}</ul>
 ${wd===3?'<p class="note">બુધવારે અભિજિત મુહૂર્ત ગણાતું નથી.</p>':''}<p class="note">સૂર્યોદયથી સૂર્યાસ્ત સુધીનો દિવસ. સમય ${esc(D.find(d=>d.slug===slug).gu)}ના સૂર્યોદય-સૂર્યાસ્ત મુજબ. પરંપરાગત માન્યતા.</p>`}
const EVI=n=>/એકાદશી/.test(n)?'🙏':/પૂનમ|પૂર્ણિમા/.test(n)?'🌕':/અમાસ/.test(n)?'🌑':/પ્રદોષ|શિવરાત્રિ/.test(n)?'🔱':/ચતુર્થી/.test(n)?'🐘':/સંક્રાંતિ|ઉત્તરાયણ/.test(n)?'☀️':/પુષ્ય/.test(n)?'⭐':/દુર્ગા|નવરાત્રિ/.test(n)?'🌺':/હોળી|ધુળેટી/.test(n)?'🎨':/દિવાળી|ધનતેરસ|ચૌદસ/.test(n)?'🪔':'🎉';
function festHTML(x){const n=nowISO(),t=x.date,per=[];
 const add=(ic,txt,c)=>per.push(`<span class="pp" style="background:${c}">${ic} ${txt}</span>`);
 const run=(a,b)=>a<=t&&(!b||t<=b.slice(0,10));
 (P.panchak||[]).filter(p=>p[0]<=n&&(!p[1]||n<p[1])).forEach(p=>add('⚠️',`પંચક ${pd2(p[1])} ${gTime(p[1])} સુધી`,'#ffe1c7'));
 const pk=(P.panchak||[]).find(p=>p[0]>n);if(pk)add('⚠️',`આગામી પંચક ${pd2(pk[0])}`,'#fff1e3');
 (P.vinchhudo||[]).filter(p=>p[0]<=n&&(!p[1]||n<p[1])).forEach(p=>add('🦂',`વિંછુડો ${pd2(p[1])} ${gTime(p[1])} સુધી`,'#ffe1c7'));
 (P.kamurta||[]).forEach(k=>{if(run(k[0],k[1]))add('🚫',`કમુરતાં ${pd2(k[1]||k[0])} સુધી`,'#fde4ec');else if(k[0]>t&&k[0]<=addDays(t,60))add('🚫',`કમુરતાં ${pd2(k[0])} થી`,'#fdf0f4')});
 (P.holashtak||[]).forEach(h=>{if(run(h[0],h[1]))add('🔥',`હોળાષ્ટક હોળી (${pd2(h[1])}) સુધી`,'#ffe1c7');else if(h[0]>t&&h[0]<=addDays(t,60))add('🔥',`હોળાષ્ટક ${pd2(h[0])} થી`,'#fff1e3')});
 (P.ast||[]).forEach(a=>{if(run(a[1],a[2]))add('🌑',`${a[0]} અસ્ત ${pd2(a[2])} સુધી`,'#e6eefb');else if(a[1]>t&&a[1]<=addDays(t,60))add('🌑',`${a[0]} અસ્ત ${pd2(a[1])} થી`,'#eef3fc')});
 (P.spans||[]).forEach(s=>{if(run(s[1],s[2]))add('🛕',`${s[0]} ${s[2]?pd2(s[2])+' સુધી':''}`,'#e3f3e7')});
 const fe=(P.events||[]).filter(e=>e.date>t).slice(0,14);
 const W=['રવિ','સોમ','મંગળ','બુધ','ગુરુ','શુક્ર','શનિ'];
 return (per.length?`<div class="pps">${per.join('')}</div>`:'')+`<ul class="evl">${fe.map(e=>{const d=new Date(e.date+'T12:00:00'),[y,m,dd]=e.date.split('-').map(Number);
  return `<li><div class="ed"><b>${dd}</b><small>${GM[m-1]}</small><small>${W[d.getDay()]}</small></div><div class="en">${e.names.map(z=>`<p>${EVI(z)} ${esc(z)}</p>`).join('')}</div></li>`}).join('')}</ul>
 <p class="note">તહેવારની તારીખો આખા ગુજરાત માટે એક જ (અમદાવાદના સૂર્યોદય મુજબ) ગણેલી છે. કેટલાક તહેવાર સ્થાનિક પંચાંગ પ્રમાણે એક દિવસ આગળ-પાછળ હોઈ શકે; મુહૂર્ત માટે તમારા પંચાંગ કે ગોર મહારાજની સલાહ લો.</p>`}
const addDays=(s,n)=>{const d=new Date(s+'T12:00:00');d.setDate(d.getDate()+n);return ymd(d)};
