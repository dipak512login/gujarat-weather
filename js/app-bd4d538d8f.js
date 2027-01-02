
{
// ---- Districts: same order as scripts/common.py --------------------------------------
//@rules{
const D=[
['vav-tharad','Vav-Tharad','વાવ-થરાદ',24.39,71.63,3,0],['banaskantha','Banaskantha','બનાસકાંઠા',24.17,72.43,4,0],
['kutch','Kutch','કચ્છ',23.24,69.67,1,1],['patan','Patan','પાટણ',23.85,72.13,3,1],['mehsana','Mehsana','મહેસાણા',23.60,72.38,4,1],['gandhinagar','Gandhinagar','ગાંધીનગર',23.22,72.65,5,1],['sabarkantha','Sabarkantha','સાબરકાંઠા',23.60,72.97,6,1],['aravalli','Aravalli','અરવલ્લી',23.46,73.30,7,1],
['morbi','Morbi','મોરબી',22.82,70.84,2,2],['surendranagar','Surendranagar','સુરેન્દ્રનગર',22.73,71.64,3,2],['ahmedabad','Ahmedabad','અમદાવાદ',23.02,72.57,4,2],['kheda','Kheda','ખેડા',22.69,72.86,5,2],['mahisagar','Mahisagar','મહીસાગર',23.13,73.61,6,2],['panchmahal','Panchmahal','પંચમહાલ',22.78,73.61,7,2],['dahod','Dahod','દાહોદ',22.84,74.26,8,2],
['devbhoomi-dwarka','Devbhoomi Dwarka','દેવભૂમિ દ્વારકા',22.20,69.65,0,3],['jamnagar','Jamnagar','જામનગર',22.47,70.06,1,3],['rajkot','Rajkot','રાજકોટ',22.30,70.80,2,3],['botad','Botad','બોટાદ',22.17,71.67,3,3],['anand','Anand','આણંદ',22.56,72.95,5,3],['vadodara','Vadodara','વડોદરા',22.31,73.18,6,3],['chhota-udaipur','Chhota Udaipur','છોટા ઉદેપુર',22.31,74.01,7,3],
['porbandar','Porbandar','પોરબંદર',21.64,69.61,0,4],['junagadh','Junagadh','જૂનાગઢ',21.52,70.46,1,4],['amreli','Amreli','અમરેલી',21.60,71.22,2,4],['bhavnagar','Bhavnagar','ભાવનગર',21.76,72.15,3,4],['bharuch','Bharuch','ભરૂચ',21.70,72.98,5,4],['narmada','Narmada','નર્મદા',21.87,73.50,6,4],
['gir-somnath','Gir Somnath','ગીર સોમનાથ',20.91,70.37,1,5],['surat','Surat','સુરત',21.17,72.83,5,5],['tapi','Tapi','તાપી',21.11,73.39,6,5],
['navsari','Navsari','નવસારી',20.95,72.93,5,6],['dang','Dang','ડાંગ',20.76,73.69,6,6],['valsad','Valsad','વલસાડ',20.61,72.93,5,7]
].map(a=>({slug:a[0],en:a[1],gu:a[2],lat:a[3],lon:a[4],c:a[5],r:a[6]}));
//@rules}

// ---- Words ------------------------------------------------------------------------------
const T={gu:{
 cyPick:'સિસ્ટમ પસંદ કરો',cyIndia:'ભારત પ્રાથમિકતા',cyNowW:'હાલનો પવન',cyGust:'પવનના આંચકા',cyMove:'ગતિ અને દિશા',cyPeak:'આગાહીમાં મહત્તમ પવન',cyPress:'કેન્દ્રનું દબાણ',cySrc:'સ્રોત',
 cyWhere:'ક્યાં જઈ રહ્યું છે',cyImpact:'અસર: પવન, વરસાદ, વિસ્તાર',cyFcT:'માર્ગ અને આગાહી',cyCols:['સમય','સ્થાન','પવન km/h','પવનના આંચકા','શ્રેણી (અંદાજ)','વરસાદ mm*'],cyNoFc:'આ સિસ્ટમની આગાહીનો માર્ગ ઉપલબ્ધ નથી.',
 cyImgRain:'અત્યાર સુધીનો વરસાદ',cyImgRainF:'માર્ગ અને વરસાદનો નકશો',cyImgCloud:'માર્ગ, તારીખો અને પવનના વિસ્તાર',cyOff:'સત્તાવાર ચેતવણી',cyNote:'* વરસાદ: તે દિવસે તે સ્થળનો Open-Meteo મોડેલ અંદાજ, માત્ર સૂચક. શ્રેણી પવનની ઝડપ પરથી અંદાજિત છે; સત્તાવાર વર્ગીકરણ ચેતવણી કેન્દ્રનું માન્ય ગણવું.',cyFc:'આગાહી',wwSevere:'ગંભીર + અતિ ગંભીર',wwNone:'આ પસંદગી માટે હાલ કોઈ ચેતવણી નથી.',
 imdT:'IMD સત્તાવાર: આજનું અવલોકન',imdS:'હવામાન વિભાગ (IMD)ની ગુજરાત માટેની ચેતવણી, અને સ્ટેશનો પર ખરેખર માપેલું તાપમાન-વરસાદ: ટૂંકો સાર.',
 imdCols:['સ્ટેશન','મહત્તમ (ગઈકાલે)','સામાન્યથી ફેર','લઘુતમ (આજે)','સામાન્યથી ફેર','ભેજ 08:30','ભેજ 17:30','વરસાદ','મોડેલ મહત્તમ','ફેર','મોડેલ લઘુતમ','ફેર'],
 imdNote:'લાલ = સામાન્યથી ગરમ, વાદળી = સામાન્યથી ઠંડું. "ફેર" = મોડેલ − IMD માપ (લીલો: 1.5° સુધી, પીળો: 3° સુધી, નારંગી: વધુ). સરખામણી ફક્ત જ્યાં સ્ટેશન જિલ્લા મથકે છે.',imdErr:'IMDનો આજનો અહેવાલ અહીં થોડી વારમાં આવશે. સીધું જોવા:',
 conf:['ભરોસો ઊંચો','ભરોસો મધ્યમ','ભરોસો ઓછો'],confT:'આગાહીનો ભરોસો',confH:'ECMWFના 51 રન અને પાંચ મોડેલ (ECMWF, AI, ICON, GFS, UKMO) કેટલાં સહમત છે',
 
 whyT:'આગાહીના આંકડા પરથી',whyW:'કારણ',mapNote:'જિલ્લાની સીમાઓ અંદાજિત છે (જાહેર ડેટા પરથી); સત્તાવાર નકશો નથી. જિલ્લા પર ટૅપ કરો.',
 dtT:'જિલ્લાવાર હવામાન: કયા જિલ્લામાં શું?',dtS:'પવન, ધુમ્મસ, વરસાદ, તાપમાન અને વધુ: દરેક ખાનાનો રંગ તેનું સ્તર બતાવે છે. મથાળા પર ટૅપ કરી ક્રમ બદલો.',
 dc:{name:'જિલ્લો',ic:'',tmin:'લઘુ °C',tmax:'મહ °C',feel:'🤒 મહત્તમ અનુભવાતું °C',rainp:'☔ વરસાદ %',rainmm:'🌧️ વરસાદ mm',wind:'💨 મહત્તમ પવન km/h',gust:'🌬️ મહત્તમ આંચકા km/h',dir:'🧭 દિશા',rh:'💧 ભેજ %',fog:'🌫️ ધુમ્મસ',vis:'👁️ દૃશ્યતા',uv:'🔆 UV',aqi:'😷 AQI',alert:'👨‍🌾 ખેડૂત ચેતવણી',conf:'✔️ ભરોસો'},
 buT:'ગુજરાતનું હવામાન બુલેટિન',buS:'આગાહીના આંકડા પરથી આપોઆપ લખાયેલું છે.',copy:'📋 ચેનલ માટે કૉપી કરો',copied:'કૉપી થયું',
 bu1:'આજનું હવામાન',bu2:'શહેરો',bu3:'ખેડૂતો માટે',
 brand:'ગુજરાત હવામાન',live:'લાઇવ',old:'જૂનો ડેટા',load:'લોડ થાય છે…',upd:'છેલ્લું અપડેટ',all:'સામાન્ય',farm:'ખેડૂત',other:'English',
 feels:'અનુભવાતું',hl:(h,l)=>`આજે મહત્તમ ${h}° · લઘુતમ ${l}°`,
 st:{hum:'ભેજ',wind:'પવન',rain:'આજે વરસાદ શક્યતા',uv:'UV',aqi:'હવાની ગુણવત્તા',vis:'દૃશ્યતા'},
 actT:d=>`${d}માં આજે શું ધ્યાન રાખવું`,actS:'આગામી 24 કલાકની આગાહી પરથી સરળ સલાહ.',
 hrT:d=>`${d}નું કલાકવાર હવામાન: આગામી 24 કલાક`,hrS:'તાપમાન (રેખા) અને વરસાદની શક્યતા (સ્તંભ).',temp:'તાપમાન',rainp:'વરસાદ શક્યતા',
 wkT:d=>`${d}નું 15 દિવસનું હવામાન`,wkT7:d=>`${d}નું આગામી 7 દિવસનું હવામાન`,exT:d=>`${d}નું 15 દિવસનું હવામાન`,exS:'પહેલા 7 દિવસ ભરોસાપાત્ર; પછીના દિવસો ફક્ત અંદાજ, ઓછી ચોકસાઈ.',exF:'આગળના 8 દિવસ: ફક્ત અંદાજ (ઓછી ચોકસાઈ)',wkS15:'પહેલા 7 દિવસ વિગતવાર; પછીના 8 દિવસ ફક્ત અંદાજ.',wkS:'દિવસનું મહત્તમ અને લઘુતમ તાપમાન, વરસાદ અને UV.',today:'આજે',
 fmT:d=>`${d}ના ખેડૂતો માટે હવામાન સલાહ`,fmS:'દવાના છંટકાવનો સમય, જમીનનો ભેજ અને પિયતની જરૂર.',fmOpen:'ખેડૂત વિભાગ ખોલો',fmTeaser:'દવાના છંટકાવનો સમય, જમીનનો ભેજ અને પિયતની સલાહ જોવા ખેડૂત મોડ ચાલુ કરો.',
 spT:'દવાના છંટકાવનો સમય (આગામી 24 કલાક)',sp:['યોગ્ય','સાવધાની','ન છાંટો'],spBest:(a,b)=>`આજે શ્રેષ્ઠ સમય: ${a} થી ${b} પહેલાં`,spLater:(a,b)=>`આજે હવે નહીં — કાલે ${a} થી ${b} પહેલાં`,spNone:'આગામી 24 કલાકમાં દવા છાંટવા માટે સારો સમય નથી.',
 soilT:'જમીન',sm:'જમીનનો ભેજ',stp:'જમીનનું તાપમાન',dep:['0–1 સેમી','3–9 સેમી','9–27 સેમી'],tdep:['સપાટી','6 સેમી','18 સેમી'],
 smB:['સૂકી — પિયતની જરૂર','પૂરતો ભેજ','ભીની — પિયત ન કરો'],gB:['ઠંડી — અંકુરણ ધીમું','વાવણી માટે યોગ્ય','ગરમ'],avg24:'24 કલાકની સરેરાશ',
 cwT:'પિયત: પાકને કેટલું પાણી જોઈએ',cwTxt:(e,r,e7)=>`આજે પાક જમીનમાંથી આશરે ${e} મિમી પાણી ગુમાવશે. આગામી 7 દિવસમાં વરસાદ આશરે ${r} મિમી, જ્યારે પાકને આશરે ${e7} મિમી પાણી જોઈએ.`,cwV:['વરસાદ પૂરતો છે: પિયતની જરૂર નથી.','વરસાદ થોડો ઓછો છે: જરૂર પ્રમાણે હળવું પિયત આપો.','વરસાદ પૂરતો નથી: જમીનનો ભેજ જોઈને પિયતનું આયોજન કરો.'],
 stT:'આખું ગુજરાત',stS:'નકશા પર જિલ્લો ટૅપ કરો: તે જિલ્લાની ચેતવણી દેખાશે.',grpT:'સલાહ પ્રમાણે જિલ્લા',tbl:'બધા જિલ્લાની વિગત (કોષ્ટક)',
 m:{alert:'બધી ચેતવણી',tmin:'ઠંડી',tmax:'ગરમી',rain:'વરસાદ',fog:'ધુમ્મસ/ઝાકળ',wind:'પવન',aqi:'હવાની ગુણવત્તા',uv:'UV'},
 lv:['કોઈ ચેતવણી નહીં','ધ્યાન રાખો','તૈયાર રહો','પગલાં લો'],lvS:['સામાન્ય','ધ્યાન રાખો','તૈયાર રહો','પગલાં લો'],fog:['ઓછું','મધ્યમ','ઊંચું'],
 cols:['જિલ્લો','લઘુ °C','મહ °C','ભેજ %','પવન km/h','વરસાદ %','UV','AQI','ધુમ્મસ'],
 alT:'સત્તાવાર ચેતવણીઓ',alS:'IMD ની પોતાની CAP ફીડ અને NDMA ની SACHET સિસ્ટમમાંથી ગુજરાત માટેની ચાલુ ચેતવણીઓ.',
 alAll:'બધી',sev:{Extreme:'અતિ ગંભીર',Severe:'ગંભીર',Moderate:'મધ્યમ',Minor:'હળવી',Unknown:'અજ્ઞાત'},
 alNone:'હાલ ગુજરાત માટે કોઈ સત્તાવાર ચેતવણી નથી.',alErr:'સત્તાવાર ચેતવણીઓ હમણાં લાવી શકાઈ નથી. સીધું જુઓ:',alChecked:'છેલ્લે તપાસ્યું',
 f:{urg:'તાકીદ',area:'વિસ્તાર',from:'શરૂ',to:'પૂરું',by:'જારી કરનાર'},startsIn:'શરૂ થશે',endsIn:'પૂરું થશે',src:'મૂળ ચેતવણી',
 cyT:'ચક્રવાત, હરિકેન અને ટાયફૂન ટ્રેકર',cyS:'દુનિયાભરના ચાલુ ચક્રવાત, હરિકેન અને ટાયફૂન, GDACS પ્રમાણે. ભારત નજીકના વાવાઝોડા પહેલાં. ભારત માટે સત્તાવાર ચેતવણી IMD આપે છે.',
 nio:'અરબી સમુદ્ર / બંગાળની ખાડી',world:'આખી દુનિયા',cyNone:'હાલ ઉત્તર હિંદ મહાસાગરમાં (અરબી સમુદ્ર કે બંગાળની ખાડીમાં) કોઈ ચાલુ ચક્રવાત નથી.',cyNoneW:'હાલ દુનિયામાં કોઈ ચાલુ ચક્રવાત નથી.',cyErr:'ચક્રવાતની માહિતી હમણાં લાવી શકાઈ નથી.',
 maxw:'મહત્તમ પવન',pos:'સ્થાન',mapLoad:'નકશો લોડ થાય છે…',cyLeg:['ઘન રેખા: અત્યાર સુધીનો માર્ગ','તૂટક રેખા: અંદાજિત માર્ગ','રાખોડી: અનિશ્ચિતતાનો શંકુ','પીળો/નારંગી/લાલ: 60/90/120 km/h પવનનો વિસ્તાર'],
 hrs:'કલાક',now:'હમણાં',
 wc:{0:'સાફ આકાશ',1:'મોટે ભાગે સાફ',2:'આંશિક વાદળછાયું',3:'વાદળછાયું',45:'ધુમ્મસ',48:'ધુમ્મસ',51:'ઝરમર',53:'ઝરમર',55:'ઝરમર',61:'હળવો વરસાદ',63:'વરસાદ',65:'ભારે વરસાદ',80:'વરસાદનાં ઝાપટાં',81:'વરસાદનાં ઝાપટાં',82:'ભારે ઝાપટાં',95:'ગાજવીજ સાથે વરસાદ',96:'ગાજવીજ, કરા',99:'ગાજવીજ, કરા'},
 dir:['ઉત્તર','ઈશાન','પૂર્વ','અગ્નિ','દક્ષિણ','નૈઋત્ય','પશ્ચિમ','વાયવ્ય'],
 aqiC:['સારી','મધ્યમ','સંવેદનશીલ લોકો માટે નુકસાનકારક','નુકસાનકારક','ખૂબ નુકસાનકારક','જોખમી'],uvC:['ઓછું','મધ્યમ','વધુ','ખૂબ વધુ','અતિશય']
},en:{
 cyPick:'Choose a system',cyIndia:'India priority',cyNowW:'Wind now',cyGust:'Gusts',cyMove:'Movement',cyPeak:'Peak forecast wind',cyPress:'Central pressure',cySrc:'Source',
 cyWhere:'Where it is going',cyImpact:'Impact: wind, rain, areas',cyFcT:'Track and forecast',cyCols:['Time','Position','Wind km/h','Gusts','Category (approx.)','Rain mm*'],cyNoFc:'No forecast track is available for this system.',
 cyImgRain:'Rain so far',cyImgRainF:'Track and rain map',cyImgCloud:'Track, dates and wind areas',cyOff:'Official warnings',cyNote:'* Rain: Open-Meteo model estimate at that spot on that day, indicative only. Category is estimated from wind speed; the warning centre\'s own classification is authoritative.',cyFc:'forecast',wwSevere:'Severe + Extreme',wwNone:'No warnings for this selection right now.',
 imdT:'IMD official: observed today',imdS:'What the India Meteorological Department, Met Centre Ahmedabad, actually measured at its stations: a short summary.',
 imdCols:['Station','Max (yesterday)','vs normal','Min (today)','vs normal','RH 08:30','RH 17:30','Rain','Model max','Diff','Model min','Diff'],
 imdNote:'Red = warmer than normal, blue = colder. "Diff" = model minus IMD measurement (green: within 1.5°, yellow: within 3°, orange: more). Compared only where the station is the district headquarters.',imdErr:'IMD\'s report for today will appear here shortly. To see it directly:',
 conf:['High confidence','Medium confidence','Low confidence'],confT:'Forecast confidence',confH:'How closely ECMWF\'s 51 runs and five models (ECMWF, AI, ICON, GFS, UKMO) agree',
 
 whyT:'From the forecast numbers',whyW:'Why',mapNote:'District boundaries are approximate (public data), not an official map. Tap a district.',
 dtT:'Districts compared',dtS:'Wind, fog, rain, temperature and more: each cell\'s colour shows its level. Tap a heading to sort.',
 dc:{name:'District',ic:'',tmin:'Min °C',tmax:'Max °C',feel:'🤒 Max feels-like °C',rainp:'☔ Rain %',rainmm:'🌧️ Rain mm',wind:'💨 Max wind km/h',gust:'🌬️ Max gusts km/h',dir:'🧭 Direction',rh:'💧 RH %',fog:'🌫️ Fog',vis:'👁️ Visibility',uv:'🔆 UV',aqi:'😷 AQI',alert:'👨‍🌾 Farm alert',conf:'✔️ Confidence'},
 buT:'Gujarat weather bulletin',buS:'Written automatically from the forecast numbers.',copy:'Copy text',copied:'Copied',
 bu1:'Today\'s weather',bu2:'Cities',bu3:'For farmers',
 brand:'Gujarat Weather',live:'Live',old:'Old data',load:'Loading…',upd:'Last updated',all:'Everyday',farm:'Farmer',other:'ગુજરાતી',
 feels:'Feels like',hl:(h,l)=>`Today high ${h}° · low ${l}°`,
 st:{hum:'Humidity',wind:'Wind',rain:'Rain chance today',uv:'UV',aqi:'Air quality',vis:'Visibility'},
 actT:d=>`What to watch today in ${d}`,actS:'Plain advice from the next 24 hours of forecast.',
 hrT:d=>`${d} hourly weather: next 24 hours`,hrS:'Temperature (line) and chance of rain (bars).',temp:'Temperature',rainp:'Rain chance',
 wkT:d=>`${d} weather: next 15 days`,wkT7:d=>`${d} weather: 7-day forecast`,exT:d=>`${d} weather: next 15 days`,exS:'First 7 days are reliable; later days are a rough guide only.',exF:'Next 8 days: rough guide only',wkS15:'First 7 days in detail; the next 8 days are a rough guide.',wkS:'Daily high and low, rain and UV.',today:'Today',
 fmT:d=>`Weather advice for farmers in ${d}`,fmS:'Spraying window, soil moisture, crop water need and advice.',fmOpen:'Open farmer view',fmTeaser:'Switch to Farmer mode for the spraying window, soil moisture and temperature, evaporation and crop advice.',
 spT:'Spraying window (next 24 hours)',sp:['Safe to spray','Caution','Do not spray'],spBest:(a,b)=>`Best time today: ${a}, finish before ${b}`,spLater:(a,b)=>`Not today any more — tomorrow ${a}, finish before ${b}`,spNone:'No good spraying window in the next 24 hours.',
 soilT:'Soil',sm:'Soil moisture',stp:'Soil temperature',dep:['0–1 cm','3–9 cm','9–27 cm'],tdep:['Surface','6 cm','18 cm'],
 smB:['Dry — irrigation needed','Adequate moisture','Wet — do not irrigate'],gB:['Cool — slow germination','Good for sowing','Warm'],avg24:'24-hour average',
 cwT:'Irrigation: how much water crops need',cwTxt:(e,r,e7)=>`Crops will lose about ${e} mm of water from the soil today. About ${r} mm of rain is expected in the next 7 days, against about ${e7} mm the crop needs.`,cwV:['Rain is enough: no irrigation needed.','Rain is a little short: give light irrigation as needed.','Rain is not enough: check soil moisture and plan irrigation.'],
 stT:'All of Gujarat',stS:'Tap a district on the map to see its alert.',grpT:'Districts by advice',tbl:'All districts (table)',
 m:{alert:'All warnings',tmin:'Cold',tmax:'Heat',rain:'Rain',fog:'Fog/dew',wind:'Wind',aqi:'Air quality',uv:'UV'},
 lv:['No warning','Be aware','Be prepared','Take action'],lvS:['Normal','Be aware','Be prepared','Take action'],fog:['Low','Medium','High'],
 cols:['District','Min °C','Max °C','RH %','Wind km/h','Rain %','UV','AQI','Fog'],
 alT:'Official alerts',alS:'Active warnings for Gujarat from IMD\'s own CAP feed and NDMA\'s SACHET system.',
 alAll:'All',sev:{Extreme:'Extreme',Severe:'Severe',Moderate:'Moderate',Minor:'Minor',Unknown:'Unknown'},
 alNone:'No active official alerts for Gujarat right now.',alErr:'Official alerts could not be fetched just now. Check directly:',alChecked:'Last checked',
 f:{urg:'Urgency',area:'Area',from:'From',to:'Until',by:'Issued by'},startsIn:'starts in',endsIn:'ends in',src:'Original alert',
 cyT:'Cyclone, hurricane and typhoon tracker',cyS:'Active tropical cyclones, hurricanes and typhoons worldwide, from GDACS. Storms near India come first. For India, IMD issues the official warnings.',
 nio:'Arabian Sea / Bay of Bengal',world:'Whole world',cyNone:'No active cyclone in the North Indian Ocean (Arabian Sea or Bay of Bengal) right now.',cyNoneW:'No active tropical cyclone anywhere right now.',cyErr:'Cyclone data could not be fetched just now.',
 maxw:'Max wind',pos:'Position',mapLoad:'Loading map…',cyLeg:['Solid line: track so far','Dashed line: forecast track','Grey: cone of uncertainty','Yellow/orange/red: 60/90/120 km/h wind areas'],
 hrs:'hours',now:'Now',
 wc:{0:'Clear sky',1:'Mainly clear',2:'Partly cloudy',3:'Overcast',45:'Fog',48:'Fog',51:'Drizzle',53:'Drizzle',55:'Drizzle',61:'Light rain',63:'Rain',65:'Heavy rain',80:'Showers',81:'Showers',82:'Heavy showers',95:'Thunderstorm',96:'Thunderstorm, hail',99:'Thunderstorm, hail'},
 dir:['N','NE','E','SE','S','SW','W','NW'],
 aqiC:['Good','Moderate','Unhealthy for sensitive groups','Unhealthy','Very unhealthy','Hazardous'],uvC:['Low','Moderate','High','Very high','Extreme']
}};

// Plain-language cards. Severity 0 green, 1 yellow, 2 orange, 3 red (IMD colours).
const C={
 fog:{gu:['ધુમ્મસ',(a,b,v)=>`${PL()} ${rngT(a,b)} ધુમ્મસ રહી શકે. રસ્તા પર ${v}થી દૂરનું જોવું મુશ્કેલ બનશે, એટલે વાહન ધીમે ચલાવો અને લો-બીમ લાઇટ ચાલુ રાખો.`],en:['Fog',(a,b,v)=>`Fog is likely ${PL()} ${rngT(a,b)}. You may not see further than ${v} on the road, so drive slowly with low-beam lights on.`]},
 cold:{gu:['ઠંડી રાત',v=>`આગામી 24 કલાકમાં ${PL()} તાપમાન ${v} ડિગ્રી સુધી નીચે જશે. વૃદ્ધો અને બાળકોને ગરમ કપડાં પહેરાવો, અને પશુઓને રાત્રે બંધ જગ્યામાં રાખો.`],en:['Cold night',v=>`The temperature ${PL()} will fall to ${v}° in the next 24 hours. Keep elderly people and children warm, and keep livestock indoors at night.`]},
 heat:{gu:['ગરમી',v=>`${PL()} તાપમાન ${v} ડિગ્રી સુધી જશે. બપોરે તડકામાં જવાનું ટાળો, અને પાણી પીતા રહો.`],en:['Heat',v=>`It will get as hot as ${v}° ${PL()}. Avoid the midday sun and keep drinking water.`]},
 uv:{gu:['તેજ તડકો (UV)',(v,a,b)=>`${PL()} ${rngT(a,b)} તડકો ખૂબ તેજ રહેશે (UV ${v}). ટોપી પહેરો અને બને ત્યાં સુધી છાંયડામાં રહો.`],en:['Strong sun (UV)',(v,a,b)=>`The sun will be very strong ${PL()} ${rngT(a,b)} (UV ${v}). Wear a hat and stay in the shade where you can.`]},
 aqi:{gu:['હવાની ગુણવત્તા',(v,c)=>`આગામી 24 કલાકમાં ${PL()} હવાની ગુણવત્તા "${c}" સ્તરે પહોંચી શકે (AQI ${v} સુધી). દમ કે હૃદયના દર્દીઓ, બાળકો અને વૃદ્ધો બહાર લાંબો સમય કસરત ન કરે.`],en:['Air quality',(v,c)=>`In the next 24 hours, air quality ${PL()} may reach "${c}" (AQI up to ${v}). People with asthma or heart disease, children and the elderly should avoid long outdoor exercise.`]},
 rain:{gu:['વરસાદ',(p,a,mm)=>`${PL()} ${atT(a)} આસપાસ વરસાદ આવવાની ${p} ટકા શક્યતા છે${mm?`, અને આશરે ${mm} મિમી વરસાદ પડી શકે`:''}. બહાર જાઓ તો છત્રી સાથે રાખો.`],en:['Rain',(p,a,mm)=>`There is a ${p}% chance of rain ${PL()} around ${atT(a)}${mm?`, about ${mm} mm`:''}. Carry an umbrella if you go out.`]},
 wind:{gu:['જોરદાર પવન',v=>`${PL()} પવનના આંચકા ${v} કિમી પ્રતિ કલાક સુધી પહોંચી શકે. છૂટી વસ્તુઓ, પતરાં અને શેડ બાંધી રાખો.`],en:['Strong wind',v=>`Gusts ${PL()} may reach ${v} km/h. Tie down loose objects, metal sheets and sheds.`]},
 calm:{gu:['હવામાન સામાન્ય',()=>`આગામી 24 કલાકમાં ${PL()} હવામાનની કોઈ ખાસ ચિંતા નથી.`],en:['Weather is calm',()=>`No particular weather worries ${PL()} in the next 24 hours.`]},
 irr:{gu:['પિયત',()=>`${PL()} જમીનનો ઉપરનો ભાગ સૂકો છે, અને આગામી બે દિવસ વરસાદ નથી. પાકની જરૂર પ્રમાણે પિયતનું આયોજન કરો.`],en:['Irrigation',()=>`The topsoil ${PL()} is dry and no rain is expected for two days. Plan irrigation as your crop needs.`]},
 dis:{gu:['પાકમાં રોગનું જોખમ',()=>'ધુમ્મસ કે વધુ ભેજને કારણે પાન લાંબો સમય ભીનાં રહેશે, એટલે જીરુંમાં ચરમી અને ઘઉંમાં ગેરુ જેવો રોગ આવી શકે. ખેતર તપાસો, અને દવા છાંટતા પહેલાં ગ્રામસેવક કે કૃષિ વિજ્ઞાન કેન્દ્રની સલાહ લો.'],en:['Crop disease risk',()=>'Fog or high humidity will keep leaves wet for hours, so blight in cumin and rust in wheat can spread. Check your fields, and ask your gram sevak or Krishi Vigyan Kendra before spraying.']},
 frost:{gu:['હિમનું જોખમ',v=>`${PL()} તાપમાન ${v} ડિગ્રી સુધી જઈ શકે, એટલે પાક પર હિમ જામી શકે. સાંજે હળવું પિયત આપો અને ધરુવાડિયું ઢાંકી દો.`],en:['Frost risk',v=>`The temperature ${PL()} may fall to ${v}°, so frost can form on crops. Give light irrigation in the evening and cover nurseries.`]}
};
// ---- Plain-language time and place for full-sentence alerts ----------------------------------
const PL=(k=sel,lg=L)=>lg==='gu'?D[k].gu+'માં':'in '+D[k].en;
const hrOf=t=>+String(t).slice(11,13),h12=h=>h%12||12;
const POD=h=>h<4?'મોડી રાત્રે':h<12?'સવારે':h<16?'બપોરે':h<20?'સાંજે':'રાત્રે';
const enH=h=>`${h12(h)} ${h<12?'AM':'PM'}`;
/* 12-hour clock: "2026-12-24T15:00" -> 3:00 PM; ranges like 3–4 PM or 11 AM–1 PM */
const c12=t=>{const h=+t.slice(11,13),m=t.slice(14,16);return{h:h%12||12,m,ap:h<12?'AM':'PM'}};
const tm12=t=>{const x=c12(t);return `${x.h}:${x.m} ${x.ap}`};
const rng12=(a,b)=>{const x=c12(a),y=c12(b);return x.h===y.h&&x.ap===y.ap?`${x.h} ${x.ap}`:x.ap===y.ap?`${x.h}–${y.h} ${y.ap}`:`${x.h} ${x.ap}–${y.h} ${y.ap}`};
const atT=(t,lg=L)=>{const h=hrOf(t);return lg==='gu'?`${POD(h)} ${h12(h)} વાગ્યે`:enH(h)};
// a = first hour, b = last hour of the spell (the spell ends one hour after b)
const rngT=(a,b,lg=L)=>{const x=hrOf(a),y=(hrOf(b)+1)%24;if(a===b)return lg==='gu'?`${POD(x)} ${h12(x)} વાગ્યાની આસપાસ`:`around ${enH(x)}`;
 return lg==='gu'?`${POD(x)} ${h12(x)} વાગ્યાથી ${POD(y)!==POD(x)?POD(y)+' ':''}${h12(y)} વાગ્યા સુધી`:`from ${enH(x)} to ${enH(y)}`};

// Day-level crop advice for the state view (same rules as before).
//@rules{
const A={
 frost:{l:3,gu:['હિમનું જોખમ','સાંજે હળવું પિયત, ધરુવાડિયું ઢાંકો.'],en:['Frost risk','Light evening irrigation; cover nurseries.']},
 cold:{l:1,gu:['ઠંડી રાત','પશુઓને રાત્રે હૂંફાળી જગ્યામાં રાખો.'],en:['Cold night','Keep livestock sheltered at night.']},
 disease:{l:2,gu:['ધુમ્મસ/ભેજ: રોગનું જોખમ','જીરું અને ઘઉં તપાસો; દવા પહેલાં સલાહ લો.'],en:['Fog/humidity: disease risk','Check cumin and wheat; ask before spraying.']},
 damp:{l:1,gu:['ભેજવાળું હવામાન','રોગનાં ચિહ્નો પર નજર રાખો.'],en:['Damp weather','Watch for early disease signs.']},
 wind:{l:1,gu:['પવન','દવા છાંટવાનું ટાળો.'],en:['Wind','Avoid spraying.']},
 storm:{l:2,gu:['જોરદાર પવન','દવા ન છાંટો; શેડ બાંધો.'],en:['Strong wind','Do not spray; secure sheds.']},
 rain:{l:2,gu:['વરસાદની શક્યતા','પિયત/કાપણી મુલતવી; પાક ઢાંકો.'],en:['Rain likely','Delay irrigation and harvest; cover produce.']},
 shower:{l:1,gu:['હળવા વરસાદની શક્યતા','પિયત એક દિવસ રોકો.'],en:['Chance of showers','Hold irrigation for a day.']},
 dry:{l:1,gu:['વધુ બાષ્પીભવન','પિયતનું આયોજન કરો.'],en:['High evaporation','Plan irrigation.']},
 heat:{l:2,gu:['ગરમી','બપોરે ખેતીકામ ટાળો.'],en:['Heat','Avoid midday field work.']},
 good:{l:0,gu:['ખેતીકામ માટે અનુકૂળ','દવા છાંટવા અને ખેતીકામ માટે સારો દિવસ.'],en:['Good for field work','A good day for spraying and field work.']}
};
//@rules}
const IC={frost:'🧊',cold:'❄️',disease:'🌫️',damp:'💧',wind:'💨',storm:'🌬️',rain:'☔',shower:'🌦️',dry:'☀️',heat:'🌡️',good:'✅'};const emo=a=>`<i class="emo" aria-hidden="true">${IC[a]||''}</i>`;

// ---- State ------------------------------------------------------------------------------
const store={get:k=>{try{return localStorage.getItem(k)}catch(e){return null}},set:(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}};
const PG=(document.querySelector('meta[name=gh-page]')||{}).content||'',PD=(document.querySelector('meta[name=gh-district]')||{}).content,TITLE0=document.title;
let L=store.get('gw-lang')||'gu',MODE=store.get('gw-mode')||'all',sel=Math.max(0,D.findIndex(d=>d.slug===store.get('gw-d')));if(sel<0||!store.get('gw-d'))sel=10;{const q=PD||new URLSearchParams(location.search).get('d'),i=D.findIndex(d=>d.slug===q);if(i>=0){sel=i;store.set('gw-d',q)}}
let S=null,H={},AL=null,CY=null,day=0,met='alert',alF='all',cyB='nio',map=null,mapLayer=null,leafletReq=null;
const $=id=>document.getElementById(id);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const t=k=>T[L][k];const nm=i=>L==='gu'?D[i].gu:D[i].en;const loc=()=>L==='gu'?'gu-IN':'en-IN';
const r0=v=>v==null?'—':Math.round(v);const r1=v=>v==null?'—':(Math.round(v*10)/10);
const max=a=>a.reduce((m,v)=>v!=null&&(m==null||v>m)?v:m,null),min=a=>a.reduce((m,v)=>v!=null&&(m==null||v<m)?v:m,null),sum=a=>a.reduce((s,v)=>s+(v||0),0);

function parseLocal(s){const [d,tm='00:00']=s.split('T');const [y,m,dd]=d.split('-').map(Number);const [h,mi]=tm.split(':').map(Number);return new Date(y,m-1,dd,h,mi)}
const hm=s=>parseLocal(s).toLocaleTimeString(loc(),{hour:'numeric'});
const dlab=(s,o)=>parseLocal(s).toLocaleDateString(loc(),o||{weekday:'short',day:'numeric',month:'short'});
function icon(code,isDay){if([95,96,99].includes(code))return'i-storm';if(code>=51&&code<=82)return'i-rain';if(code===45||code===48)return'i-fog';if(code===3)return'i-cloud';if(code===1||code===2)return isDay===0?'i-moon':'i-part';return isDay===0?'i-moon':'i-sun'}
const wtxt=c=>T[L].wc[c]??T[L].wc[Math.floor(c/10)*10]??'';
const dirTxt=d=>d==null?'':T[L].dir[Math.round(d/45)%8];
const aqiLv=v=>v==null?null:v<=50?0:v<=100?1:v<=150?2:v<=200?3:v<=300?4:5;
const aqiSev=v=>[0,1,2,3,3,3][aqiLv(v)];
const uvLv=v=>v==null?0:v<3?0:v<6?1:v<8?2:v<11?3:4;
const sevCol=['#2e9e5b','#f2c230','#f08a24','#d63a2a'];

// ---- Rules ------------------------------------------------------------------------------
// Spraying, hour by hour: 2 = do not spray, 1 = caution, 0 = safe.
/* current hour in India time as "YYYY-MM-DDTHH:00", the same form as the hourly data */
function istH(){try{const p={};new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Kolkata',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).forEach(x=>p[x.type]=x.value);return `${p.year}-${p.month}-${p.day}T${p.hour}:00`}catch(e){return ''}}
/* first hourly index that has not yet passed */
/* the hourly data from the current hour on (the file starts at the hour it was made, which may be a few hours ago) */
const hView=h=>{if(!h||!h.time)return h;const s0=hStart(h);if(!s0)return h;const o={};for(const k in h)o[k]=Array.isArray(h[k])?h[k].slice(s0):h[k];return o};
const hStart=h=>{const n=istH();let i=0;while(i<h.time.length-1&&h.time[i]<n)i++;return i};
function bestWindow(h){const w=sprayWins(h).filter(x=>x.b>x.a),td=istH().slice(0,10),L=a=>a.reduce((b,x)=>!b||x.b-x.a>b.b-b.a?x:b,null);return L(w.filter(x=>h.time[x.a].slice(0,10)===td))||L(w)}
function sprayWins(h){const s0=hStart(h),ws=[];let cur=null;for(let i=s0;i<Math.min(s0+24,h.time.length);i++){if(sprayAt(h,i)===0){if(!cur)cur={a:i,b:i};else cur.b=i}else if(cur){ws.push(cur);cur=null}}if(cur)ws.push(cur);return ws}
//@rules{
// Spraying, hour by hour: 2 = do not spray, 1 = caution, 0 = safe.
function sprayAt(h,i){const w=h.wind_speed_10m[i],g=h.wind_gusts_10m[i],p=h.precipitation_probability[i]||0,pr=h.precipitation[i]||0,tt=h.temperature_2m[i],rh=h.relative_humidity_2m[i];
 if(p>=40||pr>0.2||w>15||g>25)return 2;if(h.is_day[i]===0||w<2||w>12||tt>32||rh<35)return 1;return 0}
/* ONE spray rule for the farm card, the district card, the crop page and the tomorrow box: a day suits spraying when
   it has at least 2 safe hours in a row between 6 AM and 7 PM (for today, from the current hour). Without hourly data
   (other districts on the map, the public feed) a daily rule stands in. */
function sprayRun(h,d,fromT){let run=0,best=0,st=null,bs=null;for(let j=0;j<h.time.length;j++){const t=h.time[j];if(t.slice(0,10)!==d)continue;const hr=+t.slice(11,13);
 if(hr<6||hr>18||(fromT&&t<fromT)){run=0;continue}if(sprayAt(h,j)===0){if(!run)st=j;run++;if(run>best){best=run;bs=st}}else run=0}return best>=2?{a:bs,b:bs+best-1,n:best}:null}
function hOf(k){try{return typeof H!=='undefined'&&H[D[k].slug]||null}catch(e){return null}}
function nowT(){const n=new Date(Date.now()+330*6e4);return n.toISOString().slice(0,13)+':00'}
function sprayDay(k,i){const h=hOf(k),d=S.data[k].daily.time[i];if(h&&h.time&&h.time.some(t=>t.slice(0,10)===d))return !!sprayRun(h,d,i===0?nowT():null);
 /* other districts: the same hourly rule, worked out at build time into data/spray.json ('0' = safe hour, 6 AM to 6 PM) */
 const sp=(typeof SPRAY!=='undefined'&&SPRAY&&SPRAY.d&&SPRAY.d[D[k].slug]||{})[d];if(sp){const h0=i===0?+nowT().slice(11,13):0;let run=0,best=0;for(let x=0;x<sp.length;x++){if(6+x<h0){run=0;continue}if(sp[x]==='0'){run++;if(run>best)best=run}else run=0}return best>=2}
 return (g(k,'wind_speed_10m_max',i)||0)<12&&rainD(k,i).p<20&&fogL(k,i)===0}
const g=(k,f,i)=>{const v=S.data[k].daily[f];return v&&v[i]!=null?v[i]:null};
/* ONE rain rule for every card, table, bulletin and voice line:
   - mm: the day's rain amount; under 0.5 mm counts as 0 (a trace the models do not agree on)
   - p:  the day's highest rain chance (%)
   - wet: rain expected = chance 40% or more, or 2.5 mm or more
   rainN(k,a,n) adds up days a..a+n-1 from the same daily values, so every "next 3 / 7 days" figure matches the day cards. */
/* ensemble day by date: p = % of ECMWF's 51 runs with 1 mm or more; lo/hi = likely amount range on rainy runs */
const ensAt=(k,t)=>{const e=S&&S.data[k].ens;if(!e||!e.time)return null;const j=e.time.indexOf(t);return j<0||e.p[j]==null?null:{p:e.p[j],lo:e.lo[j],hi:e.hi[j],n:e.n}};
const rainD=(k,i)=>{const en=ensAt(k,S.data[k].daily.time[i]),p=en?en.p:Math.round(g(k,'precipitation_probability_max',i)||0),raw=g(k,'precipitation_sum',i)||0,mm=raw<0.5?0:Math.round(raw*10)/10;return{p,mm,wet:p>=40||mm>=2.5}};
const rainN=(k,a,n)=>{let p=0,mm=0;for(let i=a;i<a+n&&S.data[k].daily.time[i]!=null;i++){const r=rainD(k,i);p=Math.max(p,r.p);mm+=r.mm}return{p,mm:Math.round(mm*10)/10}};
/* daily sky in words: Open-Meteo's daily code is the cloudiest moment of the day, so for dry days the words come from the day's
   average cloud cover instead (fog, drizzle, rain and storm codes stay as they are) */
const skyOf=(c,m)=>c==null||c>=45||m==null?c:m<15?0:m<40?1:m<70?2:3;
const dCode=(k,i)=>{const d=S.data[k].daily;return skyOf(d.weather_code[i],d.cloud_cover_mean&&d.cloud_cover_mean[i])};
function fogL(k,i){const c=g(k,'weather_code',i),rh=g(k,'relative_humidity_2m_max',i),w=g(k,'wind_speed_10m_max',i);if(c===45||c===48||(rh>=97&&w<8))return 2;if(rh>=90&&w<14)return 1;return 0}
function advs(k,i){const tn=g(k,'temperature_2m_min',i),tx=g(k,'temperature_2m_max',i),w=g(k,'wind_speed_10m_max',i),rp=rainD(k,i).p,et=g(k,'et0_fao_evapotranspiration',i),f=fogL(k,i),n=S.data[k].daily.time.length;
 let wet=0;for(let j=Math.max(0,i-1);j<=Math.min(n-1,i+1);j++)if(fogL(k,j)>=1||g(k,'relative_humidity_2m_max',j)>=90)wet++;
 const r=[];if(tn!=null&&tn<=4)r.push('frost');else if(tn!=null&&tn<=10)r.push('cold');
 if(wet>=2&&f>=1)r.push('disease');else if(f>=1||wet>=2)r.push('damp');
 if(w>=30)r.push('storm');else if(w>=20)r.push('wind');if(rp>=60)r.push('rain');else if(rp>=40)r.push('shower');
 if(et>=4.5&&rp<30)r.push('dry');if(tx!=null&&tx>=40)r.push('heat');if(!r.length&&sprayDay(k,i))r.push('good');return r}
/* Official warnings (SACHET district alerts, IMD bulletin) raise the level everywhere the level is used:
   map, week cards, district table, card header. offW lives in the page; feeds that reuse these rules skip it. */
function offL(k,i){try{return typeof offW==='function'?offW(k,i):null}catch(e){return null}}
const lvl=(k,i)=>{const o=offL(k,i);return Math.max(0,...advs(k,i).map(a=>A[a].l),o?o.l:0)};
//@rules}
// Short reason for the farm-alert cell: strongest reason first, a second one if there is one.
const ADW={gu:{frost:'ઠાર',cold:'ઠંડી',disease:'ભેજ: રોગનું જોખમ',damp:'ઝાકળ/ભેજ',storm:'જોરદાર પવન',wind:'પવન: છંટકાવ ટાળો',rain:'વરસાદ',shower:'ઝાપટાંની શક્યતા',dry:'સૂકું: પિયત જુઓ',heat:'ગરમી',good:'✓ ખેતીકામ માટે સારો દિવસ'},en:{frost:'Frost',cold:'Cold',disease:'Damp: disease risk',damp:'Dew/damp',storm:'Strong wind',wind:'Wind: avoid spraying',rain:'Rain',shower:'Showers possible',dry:'Dry: check irrigation',heat:'Heat',good:'✓ Good day for field work'}};
function advWhy(k,i,all){const r=advs(k,i).slice().sort((a,b)=>A[b].l-A[a].l),w=r.map(a=>ADW[L][a]||a),o=offL(k,i);if(o)w.unshift(offTxt(o));if(!w.length)return T[L].lvS[0];return all?w.join(', '):w.slice(0,2).join(', ')}

// Action cards for the selected district, from the next 24 hours.
function actions(){const h=hView(H[D[sel].slug]);if(!h)return[];const n=Math.min(24,h.time.length),R=[...Array(n).keys()],out=[],c=L;
 const card=(key,sev,...args)=>out.push({sev,title:C[key][c][0],text:C[key][c][1](...args),key});
 const fogH=R.filter(i=>h.visibility[i]!=null&&h.visibility[i]<1000||h.weather_code[i]===45||h.weather_code[i]===48);
 if(fogH.length){const v=min(fogH.map(i=>h.visibility[i]));card('fog',v!=null&&v<200?3:2,h.time[fogH[0]],h.time[fogH[fogH.length-1]],v==null?'—':v>=1000?(v/1000).toFixed(1)+' km':Math.round(v/10)*10+' m')}
 const tmin=min(R.map(i=>h.temperature_2m[i])),tmax=max(R.map(i=>h.temperature_2m[i]));
 if(MODE==='farm'&&tmin!=null&&tmin<=4)card('frost',3,r0(tmin));else if(tmin!=null&&tmin<=10)card('cold',tmin<=6?2:1,r0(tmin));
 if(tmax!=null&&tmax>=40)card('heat',tmax>=45?3:2,r0(tmax));
 const aq=max(R.map(i=>h.us_aqi[i]));if(aq!=null&&aq>100)card('aqi',aqiSev(aq),aq,T[L].aqiC[aqiLv(aq)]);
 const pp=R.map(i=>h.precipitation_probability[i]||0),pm=max(pp);if(pm>=30){const i=pp.indexOf(pm);card('rain',pm>=60?2:1,pm,h.time[i],r1(sum(R.map(j=>h.precipitation[j])))||0)}
 const gu=max(R.map(i=>h.wind_gusts_10m[i]));if(gu!=null&&gu>=40)card('wind',gu>=60?3:2,r0(gu));
 const uvs=R.map(i=>h.uv_index[i]),uvm=max(uvs);if(uvm!=null&&uvm>=6){const hi=R.filter(i=>uvs[i]>=6);card('uv',uvm>=8?2:1,r0(uvm),h.time[hi[0]],h.time[hi[hi.length-1]])}
 if(MODE==='farm'){
  const fd=fogH.length>0||max(R.map(i=>h.relative_humidity_2m[i]))>=92;if(fd)card('dis',2)}
 if(!out.length)card('calm',0);return out.sort((a,b)=>b.sev-a.sev)}
function avg(a,n){const v=a.slice(0,n).filter(x=>x!=null);return v.length?v.reduce((s,x)=>s+x,0)/v.length:null}

// ---- Render -----------------------------------------------------------------------------
/* the box under the temperature: next rain, cold/heat change, sunrise-sunset, and tonight's dew/fog/frost (only when likely).
   Fog, bad air and very strong sun get a line only when they matter. */
const rainAt=(k,i)=>{const d=S.data[k].daily;if(i<d.time.length)return Object.assign({t:d.time[i]},rainD(k,i));const x=S.data[k].ext;if(!x||x.time[i]==null)return null;
 const en=ensAt(k,x.time[i]),p=en?en.p:Math.round(x.precipitation_probability_max?.[i]||0),raw=x.precipitation_sum?.[i]||0,mm=raw<0.5?0:Math.round(raw*10)/10;return{t:x.time[i],p,mm,wet:p>=40||mm>=2.5}};
function todayLines(k,c,uv,vis,a){const gu=L==='gu',d=S.data[k].daily,R=Math.round,out=[],i0=Math.max(0,d.time.indexOf(ymd(istNow()))),dm=t=>{const z=parseLocal(t);return gu?`${z.getDate()} ${['જાન્યુ','ફેબ્રુ','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઑગસ્ટ','સપ્ટે','ઑક્ટો','નવે','ડિસે'][z.getMonth()]}`:z.toLocaleDateString('en-IN',{day:'numeric',month:'short'})};
 // 1 next rain (same rain rule as every card)
 {let n=0,hit=null;for(let i=i0;i<i0+10;i++){const r=rainAt(k,i);if(!r)break;n=i-i0+1;if(r.p>=25||r.mm>=1){hit=Object.assign({i:i-i0},r);break}}
  const P=gu?D[k].gu+'માં':'In '+D[k].en;
  if(!hit){const ags=[0,1,2,3,4,5,6].map(x=>agree(k,i0+x)).filter(Boolean),all=ags.length&&ags.every(a=>a.y===0);out.push([gu?`🌧️ ${P} આગામી ${n} દિવસ વરસાદની શક્યતા નથી.${all?' બધાં મોડેલ આ બાબતે સહમત છે.':''}`:`🌧️ ${P}, no rain is expected in the next ${n} days.${all?' All models agree.':''}`])}
  else{const en=ensAt(k,hit.t),ag=hit.i<7?agree(k,i0+hit.i):null,
    when=hit.i===0?(gu?'આજે':'today'):hit.i===1?(gu?'કાલે':'tomorrow'):(gu?dm(hit.t)+'ના રોજ':'on '+dm(hit.t)),
    sure=hit.p>=80&&(!ag||ag.y>=ag.n-1)?0:hit.p>=55||(ag&&ag.y>=Math.ceil(ag.n*0.6))?1:hit.p>=30||(ag&&ag.y>=2)?2:3,
    word=gu?['વરસાદ લગભગ નક્કી છે','વરસાદની શક્યતા વધારે છે','વરસાદ થઈ શકે, પણ હજુ નક્કી નથી','વરસાદની થોડી શક્યતા છે'][sure]:['rain is almost certain','rain is likely','rain is possible but not certain yet','there is a small chance of rain'][sure],
    cnt=en?(gu?` ECMWFના ${en.n} રનમાંથી ${Math.round(en.p*en.n/100)}માં વરસાદ છે`:` ${Math.round(en.p*en.n/100)} of ECMWF's ${en.n} runs show rain`):'',
    mod=ag?(gu?`${cnt?', અને':''} ${ag.n}માંથી ${ag.y} મોડેલ વરસાદ બતાવે છે`:`${cnt?';':''} ${ag.y} of ${ag.n} models show rain`):'',
    amt=hit.i<=1?(hit.mm>=0.5?(gu?` વરસાદ આશરે ${r1(hit.mm)} મિમી જેટલો પડી શકે.`:` About ${r1(hit.mm)} mm could fall.`):'')
      :(en&&en.lo!=null&&en.hi!=null&&en.hi>=1?(gu?` વરસાદ પડે તો આશરે ${R(en.lo)}–${R(Math.max(en.hi,en.lo+1))} મિમી.`:` If it rains, about ${R(en.lo)}–${R(Math.max(en.hi,en.lo+1))} mm.`):''),
    far=hit.i>=7?(gu?' આ લાંબા ગાળાનો અંદાજ છે.':' This is a long-range estimate.'):'',
    tip=sure===2?(gu?' આજે મોટો નિર્ણય ન લો, કાલે ફરી જુઓ.':' Avoid big decisions today; check again tomorrow.'):'';
   out.push([gu?`🌧️ ${P} ${when} ${word}.${cnt||mod?cnt+mod+'.':''}${amt}${far}${tip}`:`🌧️ ${P}, ${when} ${word}.${cnt||mod?cnt+mod+'.':''}${amt}${far}${tip}`,sure===0&&hit.i<=1?2:0])}}
 // 2 cold or heat change, in full sentences; names the day from which it changes
 {const m=istNow().getMonth()+1,hot=m>=3&&m<=6,f=hot?'temperature_2m_max':'temperature_2m_min',v0=g(k,f,i0),v1=g(k,f,i0+1);
  if(v0!=null&&v1!=null){const df=R(v1-v0),wk=j=>{const t=d.time[j];return t?(gu?dlab(t,{weekday:'long'}):dlab(t,{weekday:'long'})):''};
   let ch=null;for(let j=i0+2;j<Math.min(d.time.length,i0+7);j++){const v=g(k,f,j);if(v==null)continue;if(v-v1<=-1.5){ch=[j,-1,v];break}if(v-v1>=1.5){ch=[j,1,v];break}}
   let a1,a2,a3;
   if(hot){a1=gu?(df>=2?`કાલે બપોરે ગરમી આજ કરતાં ${df} ડિગ્રી વધુ રહેશે.`:df<=-2?`કાલે બપોરે ગરમી આજ કરતાં ${-df} ડિગ્રી ઓછી રહેશે.`:'કાલે બપોરે ગરમી આજ જેવી જ રહેશે.'):(df>=2?`Tomorrow afternoon will be ${df}° hotter than today.`:df<=-2?`Tomorrow afternoon will be ${-df}° cooler than today.`:'Tomorrow afternoon will be as hot as today.');
    a2=gu?`બપોરે તાપમાન આશરે ${R(v1)} ડિગ્રી જેટલું રહેશે.`:`About ${R(v1)}° in the afternoon.`;
    a3=!ch?(gu?'આ અઠવાડિયે ગરમી લગભગ આવી જ રહેશે.':'The heat stays about the same this week.'):ch[1]>0?(gu?`${wk(ch[0])}થી ગરમી વધશે અને બપોરે તાપમાન ${R(ch[2])} ડિગ્રી સુધી જઈ શકે.`:`From ${wk(ch[0])} it gets hotter, up to ${R(ch[2])}°.`):(gu?`${wk(ch[0])}થી ગરમી થોડી ઘટશે.`:`From ${wk(ch[0])} the heat eases a little.`)}
   else{a1=gu?(df<=-2?`આજે રાત ગઈકાલ કરતાં ${-df} ડિગ્રી વધુ ઠંડી રહેશે.`:df>=2?`આજે રાત ગઈકાલ કરતાં ${df} ડિગ્રી ઓછી ઠંડી રહેશે.`:'આજે રાત ગઈકાલ જેવી જ રહેશે.'):(df<=-2?`Tonight will be ${-df}° colder than last night.`:df>=2?`Tonight will be ${df}° milder than last night.`:'Tonight will be like last night.');
    a2=gu?`રાત્રે તાપમાન આશરે ${R(v1)} ડિગ્રી જેટલું રહેશે.`:`About ${R(v1)}° at night.`;
    a3=!ch?(gu?'આ અઠવાડિયે ઠંડી લગભગ આવી જ રહેશે.':'The cold stays about the same this week.'):ch[1]<0?(gu?`${wk(ch[0])}થી ઠંડી વધશે અને રાત્રે તાપમાન ${R(ch[2])} ડિગ્રી સુધી જઈ શકે.`:`From ${wk(ch[0])} it gets colder, down to ${R(ch[2])}° at night.`):(gu?`${wk(ch[0])}થી ઠંડી થોડી ઘટશે.`:`From ${wk(ch[0])} the cold eases a little.`)}
   out.push([`${hot?'🌡️':'🥶'} ${a1} ${a2} ${a3}`])}}
 // 3 sunrise and sunset (tomorrow's once today's sunset has passed)
 {const now=istNow(),key=ymd(now)+'T'+String(now.getHours()).padStart(2,'0')+':'+String(now.getMinutes()).padStart(2,'0'),j=d.sunset&&d.sunset[i0]&&key>d.sunset[i0]&&d.sunrise[i0+1]?i0+1:i0,
   tm=t=>{const z=parseLocal(t),h=z.getHours(),mi=String(z.getMinutes()).padStart(2,'0');return `${h%12||12}:${mi}`};
  if(d.sunrise&&d.sunrise[j])out.push([gu?`🌅 ${j>i0?'કાલે':'આજે'} સૂર્યોદય સવારે ${tm(d.sunrise[j])} વાગ્યે અને સૂર્યાસ્ત સાંજે ${tm(d.sunset[j])} વાગ્યે થશે.`:`🌅 ${j>i0?'Tomorrow':'Today'} the sun rises at ${tm(d.sunrise[j])} am and sets at ${tm(d.sunset[j])} pm.`])}
 // 4 tonight: dew, fog or frost (from the hourly forecast, 6 pm to 9 am)
 {const h=H[D[k].slug];let fog=false,dew=false,frost=false;
  if(h&&h.time){const nw=istNow(),t0=ymd(nw),nx=new Date(nw.getTime()+864e5),t1=ymd(nx),from=nw.getHours()>=9?t0+'T18:00':t0+'T00:00',to=nw.getHours()>=9?t1+'T09:00':t0+'T09:00';
   h.time.forEach((t,j)=>{if(t<from||t>to)return;const v=h.visibility?.[j],wc=h.weather_code[j];if((v!=null&&v<1000)||wc===45||wc===48)fog=true;
    if(h.relative_humidity_2m[j]>=95&&h.temperature_2m[j]-h.dew_point_2m[j]<=1.5)dew=true;if(h.temperature_2m[j]<=4)frost=true})}
  else{const l=fogL(k,1);fog=l===2;dew=l===1}
  const when=istNow().getHours()>=9?(gu?'આજે રાત્રે':'Tonight'):(gu?'આજે સવાર સુધી':'Until this morning');
  if(frost)out.push([gu?`❄️ ${when} હિમ (ઠાર) પડી શકે છે. પાક અને પશુઓનું રક્ષણ કરો.`:`❄️ ${when}: frost possible — protect crops and animals.`,3]);
  if(fog)out.push([gu?`🌫️ ${when} ગાઢ ધુમ્મસ થવાની શક્યતા છે. વાહન ધીમે ચલાવો.`:`🌫️ ${when}: dense fog likely — drive slowly.`,2]);
  else if(dew)out.push([gu?`💧 ${when} ઝાકળ પડશે, એટલે સવારે પાક ભીનો રહેશે.`:`💧 ${when}: dew — crops will be wet in the morning.`])}
 // our own record: shown once 30 days of 'said vs happened' exist
 {const v=S.data[k].verify;if(v&&v.days>=30)out.push([gu?`✅ છેલ્લા ${v.days} દિવસમાં "કાલે વરસાદ થશે કે નહીં"ની અમારી આગાહી ${v.rain_ok} દિવસ સાચી પડી${v.tmax_err!=null?`, અને મહત્તમ તાપમાનમાં સરેરાશ ${r1(v.tmax_err)} ડિગ્રીનો ફેર રહ્યો`:''}. (ECMWFના પછીના વિશ્લેષણ સાથે સરખાવીને.)`:`✅ In the last ${v.days} days our "rain tomorrow or not" forecast was right on ${v.rain_ok} days${v.tmax_err!=null?`; maximum temperature was off by ${r1(v.tmax_err)}° on average`:''}. (Checked against ECMWF's later analysis.)`])}
 // only when they matter
 if(vis!=null&&vis<1000&&!out.some(x=>x[0].includes('🌫️')))out.push([gu?`🌫️ હમણાં દૃશ્યતા ફક્ત ${vis<1000?R(vis)+' મીટર':''} — વાહન ધીમે ચલાવો.`:`🌫️ Visibility only ${R(vis)} m now — drive slowly.`,2]);
 if(a&&a.us_aqi>=150)out.push([gu?`😷 હવા પ્રદૂષિત (AQI ${a.us_aqi}) — બાળકો, વૃદ્ધો અને દમના દર્દીઓ બહાર ઓછું રહે.`:`😷 Polluted air (AQI ${a.us_aqi}) — children, elderly and asthma patients should limit time outdoors.`,2]);
 if(uv>=8)out.push([gu?'☀️ બપોરે 12 થી 3 તડકો ખૂબ તેજ — માથું ઢાંકો, પાણી પીતા રહો.':'☀️ Very strong sun 12–3 pm — cover your head, drink water.',2]);
 return out}
/* The district bulletin at the top: one written bulletin in full sentences (the same text is read aloud and sent on
   WhatsApp), then today's farm advice cards, each with its reason. Every line appears only when it applies. */
const gTxt=s=>String(s||'').replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\uFE0F]\s*/gu,'').replace(/(\d)\s*ડિસે(?=[\s.,;]|$)/g,'$1 ડિસેમ્બર').replace(/\s*કિમી/g,' કિલોમીટર').replace(/(\d+)\s*ડિગ્રી(?! સેલ્સિયસ)/g,'$1 ડિગ્રી સેલ્સિયસ').replace(/\s*\([\d.]+\s*MJ\/m²\)/g,'').replace(/(\d+(?:\.\d+)?)\s*°(?:\s*C)?/g,'$1 ડિગ્રી સેલ્સિયસ').replace(/\s*km\/h/g,' કિલોમીટર પ્રતિ કલાક')
 .replace(/(\d+(?:\.\d+)?)\s*%/g,'$1 ટકા').replace(/(\d)\s*મિમી/g,'$1 મિલીમીટર').replace(/ડિગ્રી સેલ્સિયસ\s*ડિગ્રી(?: સેલ્સિયસ)?/g,'ડિગ્રી સેલ્સિયસ');
function bulText(k,lg=L){if(!S)return null;const gu=lg==='gu',d=S.data[k].daily,R=Math.round,now=istNow(),hr=now.getHours(),i0=Math.max(0,d.time.indexOf(ymd(now))),G=(f,j)=>g(k,f,j);
 const WD=gu?['રવિવાર','સોમવાર','મંગળવાર','બુધવાર','ગુરુવાર','શુક્રવાર','શનિવાર']:['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
 const MF=gu?['જાન્યુઆરી','ફેબ્રુઆરી','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઓગસ્ટ','સપ્ટેમ્બર','ઓક્ટોબર','નવેમ્બર','ડિસેમ્બર']:['January','February','March','April','May','June','July','August','September','October','November','December'];
 const DIR=gu?['ઉત્તર','ઉત્તર-પૂર્વ','પૂર્વ','દક્ષિણ-પૂર્વ','દક્ષિણ','દક્ષિણ-પશ્ચિમ','પશ્ચિમ','ઉત્તર-પશ્ચિમ']:['north','north-east','east','south-east','south','south-west','west','north-west'];
 const day=j=>{const z=parseLocal(d.time[j]||(S.data[k].ext||{time:[]}).time[j]);return z?{w:WD[z.getDay()],dt:z.getDate()+' '+MF[z.getMonth()]}:{w:'',dt:''}};
 const dname=j=>j===i0?(gu?'આજે':'today'):j===i0+1?(gu?'આવતીકાલે':'tomorrow'):gu?`${day(j).w}, ${day(j).dt}ના રોજ`:`on ${day(j).w}, ${day(j).dt}`;
 const clock=z=>{const h=z.getHours(),m=String(z.getMinutes()).padStart(2,'0'),h12=h%12||12;return gu?`${h<12?(h<5?'રાત્રે':'સવારે'):h<16?'બપોરે':h<20?'સાંજે':'રાત્રે'} ${h12}:${m}`:`${h12}:${m} ${h<12?'am':'pm'}`};
 const deg=v=>gu?`${R(v)} ડિગ્રી સેલ્સિયસ`:`${R(v)} °C`,kmh=v=>gu?`${R(v)} કિલોમીટર પ્રતિ કલાક`:`${R(v)} km/h`,N=gu?nm(k):D[k].en;
 const fz=S.fetched_at?new Date(new Date(S.fetched_at).getTime()+(330+new Date().getTimezoneOffset())*6e4):null;
 const head=gu?`${N}નું હવામાન બુલેટિન: ${WD[now.getDay()]}, ${now.getDate()} ${MF[now.getMonth()]} ${now.getFullYear()}`:`${N} weather bulletin: ${WD[now.getDay()]}, ${now.getDate()} ${MF[now.getMonth()]} ${now.getFullYear()}`;
 const asof=fz?(gu?`આગાહીના આંકડા ${fz.getDate()===now.getDate()?'આજે':fz.getDate()+' '+MF[fz.getMonth()]} ${clock(fz)}ના`:`Forecast data from ${clock(fz)}${fz.getDate()===now.getDate()?' today':''}`):'';
 const P=[],m=now.getMonth()+1,hot=m>=3&&m<=6;
 /* now */
 {const c=S.data[k].current,ct=c&&c.time?parseLocal(c.time):null,fresh=ct&&Math.abs(now-ct)<3*36e5,tx=G('temperature_2m_max',i0);let t='';
  if(fresh&&c.temperature_2m!=null){const a=c.apparent_temperature;t=gu?`${N}માં હમણાં તાપમાન ${deg(c.temperature_2m)} છે`:`It is ${deg(c.temperature_2m)} in ${N} now`;
   if(a!=null&&c.temperature_2m-a>=3)t+=gu?`, પરંતુ પવનને કારણે ${deg(a)} જેટલી ઠંડી લાગે છે.`:`, but the wind makes it feel like ${deg(a)}.`;
   else if(a!=null&&a-c.temperature_2m>=3)t+=gu?`, પરંતુ ભેજને કારણે ${deg(a)} જેટલી ગરમી લાગે છે.`:`, but humidity makes it feel like ${deg(a)}.`;else t+='.'}
  if(tx!=null)t+=(t?' ':'')+(hr<15?(gu?`આજે બપોરે મહત્તમ તાપમાન ${deg(tx)} સુધી પહોંચશે.`:`The afternoon maximum will reach ${deg(tx)}.`):(gu?`આજે દિવસનું મહત્તમ તાપમાન ${deg(tx)} રહ્યું.`:`Today's maximum was ${deg(tx)}.`));
  if(t)P.push(['',t])}
 /* IMD, in its own words */
 {const iw=imdbFor(k,gu).filter(x=>x.today).map(x=>x.text.replace(/IMD:\s*/,'').trim()).filter(Boolean);
  if(iw.length)P.push([gu?'સરકારી ચેતવણી':'Official warning',(gu?'ભારતીય હવામાન વિભાગ (IMD) મુજબ ':'According to the India Meteorological Department (IMD): ')+iw.map(x=>{x=gu?gTxt(x):x.replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\uFE0F]\s*/gu,'');return /[.।]$/.test(x)?x:x+'.'}).join(' ')])}
 /* cold or heat */
 if(!hot){const t1=G('temperature_2m_min',i0+1),t0=G('temperature_2m_min',i0);
  if(t1!=null){const df=t0!=null?t1-t0:0;let t=gu?`આજે રાત્રે લઘુતમ તાપમાન ${deg(t1)} રહેશે`:`Tonight's minimum will be ${deg(t1)}`;
   t+=Math.abs(df)<2?(gu?', એટલે ઠંડી ગઈ રાત જેટલી જ રહેશે.':', about the same as last night.'):df<0?(gu?`, એટલે ઠંડી ગઈ રાત કરતાં ${R(-df)} ડિગ્રી વધુ રહેશે.`:`, ${R(-df)} degrees colder than last night.`):(gu?`, એટલે ઠંડી ગઈ રાત કરતાં ${R(df)} ડિગ્રી ઓછી રહેશે.`:`, ${R(df)} degrees milder than last night.`);
   P.push([gu?'ઠંડી':'Cold',t]);
   {const x=S.data[k].ext;if(x&&x.time){const j0=Math.max(0,x.time.indexOf(d.time[i0]));const cw=coldWhen(x.time.slice(j0),(x.temperature_2m_min||[]).slice(j0),gu,false);if(cw)P.push([gu?'ઠંડી ક્યાં સુધી રહેશે':'How long the cold lasts',cw])}}}}
 else{const tx=G('temperature_2m_max',i0),t1=G('temperature_2m_max',i0+1);if(tx!=null){let t=gu?`આજે બપોરે મહત્તમ તાપમાન ${deg(tx)} રહેશે`:`Today's maximum is ${deg(tx)}`;
   t+=t1!=null&&Math.abs(t1-tx)>=2?(gu?`, અને આવતીકાલે ${deg(t1)}, એટલે ગરમી ${t1>tx?'વધશે':'ઘટશે'}.`:`; tomorrow ${deg(t1)}, so it gets ${t1>tx?'hotter':'cooler'}.`):(gu?', અને આવતીકાલે પણ ગરમી આટલી જ રહેશે.':', much the same tomorrow.');
   if(tx>=40)t+=gu?' બપોરે 12થી 4 વાગ્યા સુધી તડકામાં કામ ટાળો અને પાણી પીતા રહો.':' Avoid work in the sun from 12 to 4 pm and keep drinking water.';P.push([gu?'ગરમી':'Heat',t])}}
 /* wind and spraying, by the site's one spray rule */
 {const w=G('wind_speed_10m_max',i0),gs=G('wind_gusts_10m_max',i0),wd=G('wind_direction_10m_dominant',i0);
  if(w!=null){const dr=wd!=null?DIR[Math.round(wd/45)%8]:'';let t=w<10?(gu?`આજે પવન હળવો રહેશે (${kmh(w)} સુધી).`:`Winds stay light today (up to ${kmh(w)}).`)
    :(gu?`આજે ${dr?dr+' દિશામાંથી ':''}${kmh(w)}ની ઝડપે પવન ફૂંકાશે`:`Winds ${dr?'from the '+dr+' ':''}reach ${kmh(w)} today`)+(gs!=null&&gs>=w+10?(gu?`, અને પવનના ઝાપટાં ${kmh(gs)} સુધી પહોંચી શકે છે.`:`, with gusts up to ${kmh(gs)}.`):'.');
   const ok=sprayDay(k,i0);
   if(!ok){t+=gu?(w>=15?' આટલા પવનમાં છાંટેલી દવા પાક પર ટકતી નથી, એટલે આજે દવાનો છંટકાવ ન કરો.':' આજે દવાના છંટકાવ માટે યોગ્ય સમય નથી.'):(w>=15?' Spray drifts off the crop in this wind, so do not spray today.':' There is no good spraying window today.');
    for(let j=i0+1;j<Math.min(d.time.length,i0+5);j++)if(sprayDay(k,j)){const wj=G('wind_speed_10m_max',j);t+=gu?` ${dname(j)} પવન ઘટીને આશરે ${kmh(wj)} થશે, અને છંટકાવ માટે સમય મળશે.`:` ${dname(j)[0].toUpperCase()+dname(j).slice(1)} winds ease to about ${kmh(wj)} and spraying should be possible.`;break}}
   else{const hh=H[D[k].slug];let bw=null;try{bw=hh&&hh.time?bestWindow(hh):null}catch(e){}if(bw){const a=parseLocal(hh.time[bw.a]),b=parseLocal(hh.time[Math.min(hh.time.length-1,bw.b+1)]),tdy=hh.time[bw.a].slice(0,10)===ymd(now);const ca=clock(a).replace(':00',''),cb=clock(b).replace(':00',''),pa=ca.split(' ')[0],pb=cb.split(' ')[0];t+=gu?` દવાના છંટકાવ માટે ${tdy?'આજે':'આવતીકાલે'} ${ca} થી ${pa===pb?cb.split(' ')[1]:cb} વાગ્યા સુધીનો સમય યોગ્ય છે.`:` The best time to spray is ${tdy?'today':'tomorrow'} from ${clock(a)} to ${clock(b)}.`}else t+=gu?' આજે દવાના છંટકાવ માટે યોગ્ય સમય મળશે.':' There is a good spraying window today.'}
   P.push([gu?'પવન':'Wind',t])}}
 /* rain, and dry air for irrigation */
 {let n=0,hit=null;for(let j=i0;j<i0+10;j++){const r=rainAt(k,j);if(!r)break;n=j-i0+1;if(r.p>=25||r.mm>=1){hit=Object.assign({j},r);break}}
  let t=!hit?(gu?`આગામી ${n} દિવસમાં વરસાદની કોઈ શક્યતા નથી.`:`No rain is expected in the next ${n} days.`)
   :(gu?`${dname(hit.j)} વરસાદની ${hit.p} ટકા શક્યતા છે${hit.mm>=1?`, અને આશરે ${R(hit.mm)} મિલીમીટર વરસાદ પડી શકે છે`:''}.`:`${dname(hit.j)[0].toUpperCase()+dname(hit.j).slice(1)} there is a ${hit.p}% chance of rain${hit.mm>=1?`, about ${R(hit.mm)} mm`:''}.`);
  const rl=G('relative_humidity_2m_min',i0),et=G('et0_fao_evapotranspiration',i0);
  if(rl!=null&&et!=null&&rl<=30&&et>=4&&!(hit&&hit.j<=i0+1))t+=gu?` હવા ખૂબ સૂકી છે અને બપોરે ભેજ ઘટીને ${R(rl)} ટકા સુધી જશે. આ કારણે પાક આજે આશરે ${R(et)} મિલીમીટર જેટલું પાણી ગુમાવશે, એટલે પિયતનું ધ્યાન રાખો.`:` The air is very dry, with humidity falling to ${R(rl)}% this afternoon, so crops lose about ${R(et)} mm of water today. Keep an eye on irrigation.`;
  P.push([gu?(t.includes('પિયત')?'વરસાદ અને પિયત':'વરસાદ'):'Rain',t])}
 /* tonight, air, sun */
 {const h=H[D[k].slug];let fog=false,dew=false,frost=false;
  if(h&&h.time){const t0=ymd(now),t1=ymd(new Date(now.getTime()+864e5)),from=hr>=6?t0+'T18:00':t0+'T00:00',to=hr>=6?t1+'T09:00':t0+'T09:00';
   h.time.forEach((t,j)=>{if(t<from||t>to)return;const v=h.visibility?.[j],wc=h.weather_code[j];if((v!=null&&v<1000)||wc===45||wc===48)fog=true;
    if(h.relative_humidity_2m[j]>=95&&h.temperature_2m[j]-h.dew_point_2m[j]<=1.5)dew=true;if(h.temperature_2m[j]<=4)frost=true})}
  else{const l=fogL(k,1);fog=l===2;dew=l===1}
  const wh=hr>=6?(gu?'આજે રાત્રે':'Tonight'):(gu?'આજે સવાર સુધી':'Until this morning');
  let t=frost?(gu?`${wh} હિમ (ઠાર) પડવાની શક્યતા છે; પાક અને પશુઓનું રક્ષણ કરો.`:`${wh} frost is possible; protect crops and animals.`):fog?(gu?`${wh} ગાઢ ધુમ્મસની શક્યતા છે; વાહન ધીમે ચલાવો.`:`${wh} dense fog is likely; drive slowly.`)
   :dew?(gu?`${wh} ઝાકળ પડશે, એટલે વહેલી સવારે પાક ભીનો રહેશે.`:`${wh} dew will fall, so crops stay wet early in the morning.`):(gu?`${wh} ધુમ્મસ કે ઝાકળની શક્યતા નથી.`:`${wh} no fog or dew is expected.`);
  const a=S.data[k].aqi&&S.data[k].aqi.us_aqi;if(a!=null)t+=' '+(a<=50?(gu?`હવાની ગુણવત્તા સારી છે (AQI ${a}).`:`Air quality is good (AQI ${a}).`):a<=100?(gu?`હવાની ગુણવત્તા સામાન્ય છે (AQI ${a}).`:`Air quality is moderate (AQI ${a}).`)
   :a<=150?(gu?`હવા બાળકો, વૃદ્ધો અને દમના દર્દીઓ માટે અનુકૂળ નથી (AQI ${a}).`:`The air is unhealthy for children, the elderly and asthma patients (AQI ${a}).`):(gu?`હવા પ્રદૂષિત છે (AQI ${a}); બાળકો, વૃદ્ધો અને દમના દર્દીઓ બહાર ઓછું રહે.`:`The air is polluted (AQI ${a}); children, the elderly and asthma patients should stay in.`));
  const key=ymd(now)+'T'+String(hr).padStart(2,'0')+':'+String(now.getMinutes()).padStart(2,'0'),j=d.sunset&&d.sunset[i0]&&key>d.sunset[i0]&&d.sunrise[i0+1]?i0+1:i0;
  if(d.sunrise&&d.sunrise[j])t+=' '+(gu?`${j>i0?'આવતીકાલે':'આજે'} સૂર્યોદય ${clock(parseLocal(d.sunrise[j]))} વાગ્યે અને સૂર્યાસ્ત ${clock(parseLocal(d.sunset[j]))} વાગ્યે થશે.`:`${j>i0?'Tomorrow':'Today'} sunrise is at ${clock(parseLocal(d.sunrise[j]))} and sunset at ${clock(parseLocal(d.sunset[j]))}.`);
  P.push([gu?'રાત અને હવા':'Night and air',t])}
 /* farm care the paragraphs above do not cover: crop disease, frost, livestock in cold or heat, storm */
 {let al=[];try{al=fullAlerts(k,0,lg)||[]}catch(e){}const ks=al.map(x=>x.key),ex=[];
  const dz=al.find(x=>x.key==='disease'||x.key==='damp');if(dz)ex.push(gu?gTxt(dz.text):dz.text);
  const fr=al.find(x=>x.key==='frost');if(fr)ex.push(gu?gTxt(fr.text):fr.text);
  else if(ks.includes('cold'))ex.push(gu?'રાત્રે પશુઓને બંધ અને હૂંફાળી જગ્યાએ રાખો, અને બાળકો તથા વૃદ્ધોને ગરમ કપડાં પહેરાવો.':'Keep livestock in a closed, warm place at night, and keep children and elderly people warmly dressed.');
  if(ks.includes('heat'))ex.push(gu?'ગરમીમાં પશુઓને છાંયડામાં રાખો અને તેમને પૂરતું પાણી આપો.':'Keep livestock in the shade and give them plenty of water.');
  const sm=al.find(x=>x.key==='storm');if(sm)ex.push(gu?gTxt(sm.text):sm.text);
  if(ex.length)P.push([gu?'ખેડૂતો ધ્યાન રાખે':'For farmers',ex.join(' ')])}
 return {head,asof,P}}
function bulPlain(k,lg='gu'){const b=bulText(k,lg);if(!b)return '';return b.head+'. '+b.P.map(x=>(x[0]?x[0]+': ':'')+x[1]).join(' ')}
function renderBul(){const box=$('tbox');if(!box||!S)return;const k=sel,gu=L==='gu',b=bulText(k);if(!b)return;
 const COL=['#7cc290','#f2c230','#f08a24','#e0533d'],cl=s=>gu?gTxt(s):s;
 box.className='bul';
 box.innerHTML=`<div class="bh"><b>📢 ${esc(b.head)}</b><small>${esc(b.asof)}</small></div><div class="btx">${b.P.map(x=>`<p>${x[0]?`<b>${esc(x[0])}:</b> `:''}${esc(x[1])}</p>`).join('')}</div>${sayBar(k,true)}<a class="wchl" href="https://whatsapp.com/channel/0029VbF2trIIHphKmWQ7HA3q" rel="noopener" target="_blank">📲 રોજ સવારે હવામાન બુલેટિન WhatsApp પર મેળવો: <b>ચેનલ ફોલો કરો</b></a>`}
function renderHeader(){
 document.documentElement.lang=L;document.title=PD&&L==='gu'&&D[sel].slug===PD?TITLE0:PD?(L==='gu'?`${D[sel].gu} હવામાન આજે | ગુજરાત હવામાન`:`${D[sel].en} weather today | Gujarat Havaman`):t('brand');$('installBtn').innerHTML='<img class="gwi" src="/icons/m/app.webp" alt="" width="30" height="30">'+(L==='gu'?'એપ':'App');$('brand').textContent=t('brand');$('menuT').textContent=L==='gu'?'બધું':'All';{const y=$('yojBtn'),n=$('newsBtn'),a=$('aboutBtn');if(y)y.innerHTML='<img class="gwi" src="/icons/m/yojana.webp" alt="" width="30" height="30">'+(L==='gu'?'સરકારી યોજના':'Govt schemes');if(n)n.innerHTML='<img class="gwi" src="/icons/m/articles.webp" alt="" width="30" height="30">'+(L==='gu'?'હવામાન લેખ':'Weather articles');if(a)a.innerHTML='<img class="gwi" src="/icons/m/about.webp" alt="" width="30" height="30">'+(L==='gu'?'વિશે':'About')}$('langBtn').innerHTML='<img class="gwi" src="/icons/m/english.webp" alt="" width="30" height="30">'+t('other');
 $('mAll').textContent=t('all');$('mFarm').textContent=t('farm');$('mAll').setAttribute('aria-pressed',MODE==='all');$('mFarm').setAttribute('aria-pressed',MODE==='farm');
 $('dSel').innerHTML=D.map((d,k)=>[k,nm(k)]).sort((a,b)=>a[1].localeCompare(b[1],L)).map(a=>`<option value="${a[0]}"${a[0]===sel?' selected':''}>${esc(a[1])}</option>`).join('');
 const st=$('status');
 if(!S){st.textContent=t('load');st.className='tag';return}
 const at=new Date(S.fetched_at),age=(Date.now()-at)/36e5;
 st.textContent=t('upd')+': '+at.toLocaleString(loc(),{timeZone:'Asia/Kolkata',day:'numeric',month:'short',hour:'numeric',minute:'2-digit'})+(age>=1?(L==='gu'?` · ${Math.floor(age)} કલાક પહેલાં`:` · ${Math.floor(age)} h ago`):'');st.className='tag'+(age>3?' stale':'');st.title=age>3?t('old'):'';
 const d=S.data[sel],c=nowC(sel).c,a=d.aqi||{};
 $('place').textContent=nm(sel);{const dn=$('defNote'),def=!PD&&!store.get('gw-d');dn.hidden=!def;if(def)dn.textContent=L==='gu'?`${nm(sel)}નું હવામાન બતાવાય છે — ઉપરથી તમારો જિલ્લો પસંદ કરો`:`Showing ${nm(sel)} — pick your district above`;}
{const off=!PD||D[sel].slug!==PD;const e=$('dsum');if(e)e.hidden=off;if(PD)document.querySelectorAll('#today .qa,#today .near,.pdonly').forEach(x=>x.hidden=off)}$('nowT').textContent=r0(c.temperature_2m)+'°';
 $('nowIcon').innerHTML=`<use href="#${icon(c.weather_code,c.is_day)}"/>`;
 $('nowTxt').textContent=wtxt(c.weather_code)+' · '+t('feels')+' '+r0(c.apparent_temperature)+'°';
 $('nowHL').textContent=t('hl')(r0(g(sel,'temperature_2m_max',0)),r0(g(sel,'temperature_2m_min',0)));
 const uvMax=g(sel,'uv_index_max',0),night=c.is_day===0,uv=night?0:(c.uv_now??uvMax),vis=c.visibility,s=T[L].st;
 const items=[[s.hum,r0(c.relative_humidity_2m)+'%','',null],[s.wind,r0(c.wind_speed_10m)+' km/h',dirTxt(c.wind_direction_10m),c.wind_gusts_10m>=40?2:null],
  [s.rain,rainD(sel,0).p+'%',r1(rainD(sel,0).mm)+' mm',null]];
 renderBul();
 $('stats').innerHTML=items.map(x=>`<div class="st${x[3]!=null?' sev'+x[3]:''}"><span>${esc(x[0])}</span><b class="num">${esc(x[1])}</b>${x[2]?`<small>${esc(x[2])}</small>`:''}</div>`).join('');
}
function renderActions(){if(!$('acts'))return;
 const a0=actions(),a=a0.filter(x=>x.key!=='calm');$('acts').innerHTML=!a.length&&a0.length?'':a.length?a.map(x=>`<div class="act sev${x.sev}"><span class="aico" aria-hidden="true">${(a=>a.startsWith('T:')?THERMO(TCOL[a.slice(2)],38):a)(AICO[x.key]||'ℹ️')}</span><span class="k">${esc(T[L].lv[x.sev])}</span><b>${esc(x.title)}</b><p>${esc(x.text)}</p></div>`).join(''):`<div class="empty">${esc(t('load'))}</div>`}

function drawHours(){const s=$('hrSvg'),h=hView(H[D[sel].slug]);if(!h){s.innerHTML='';return}
 const W=s.clientWidth,Ht=s.clientHeight,n=Math.min(24,h.time.length),pl=34,pr=34,pt=18,pb=26,iw=W-pl-pr,ih=Ht-pt-pb;
 const temps=h.temperature_2m.slice(0,n),lo=Math.floor(min(temps)-1),hi=Math.ceil(max(temps)+1),x=i=>pl+iw*(i+.5)/n,y=v=>pt+ih*(1-(v-lo)/(hi-lo||1)),bw=Math.max(3,iw/n*.6);
 const step=W<520?6:3;let o='';
 for(let k=0;k<=2;k++){const v=lo+(hi-lo)*k/2;o+=`<line x1="${pl}" x2="${W-pr}" y1="${y(v)}" y2="${y(v)}" stroke="currentColor" opacity=".12"/><text x="${pl-6}" y="${y(v)+4}" text-anchor="end" font-size="12" fill="currentColor" opacity=".6">${Math.round(v)}°</text>`}
 for(let i=0;i<n;i++){const p=h.precipitation_probability[i]||0;if(p>0)o+=`<rect x="${x(i)-bw/2}" y="${pt+ih*(1-p/100)}" width="${bw}" height="${ih*p/100}" fill="#2f7fd1" opacity=".35" rx="2"><title>${esc(hm(h.time[i]))}: ${p}%</title></rect>`}
 o+=`<text x="${W-pr+6}" y="${pt+8}" font-size="12" fill="#2f7fd1">100%</text>`;
 o+=`<path d="${temps.map((v,i)=>(i?'L':'M')+x(i).toFixed(1)+','+y(v).toFixed(1)).join('')}" fill="none" stroke="#e07a1f" stroke-width="3" stroke-linejoin="round"/>`;
 for(let i=0;i<n;i+=step){o+=`<circle cx="${x(i)}" cy="${y(temps[i])}" r="3.5" fill="#e07a1f"/><text x="${x(i)}" y="${y(temps[i])-9}" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">${Math.round(temps[i])}°</text><text x="${x(i)}" y="${Ht-6}" text-anchor="middle" font-size="12" fill="currentColor" opacity=".7">${esc(i===0?t('now'):hm(h.time[i]))}</text>`}
 for(let i=0;i<n;i++)o+=`<rect x="${x(i)-iw/n/2}" y="${pt}" width="${iw/n}" height="${ih}" fill="transparent"><title>${esc(hm(h.time[i]))} · ${r0(temps[i])}° · ${h.precipitation_probability[i]||0}%</title></rect>`;
 s.innerHTML=o}

// ---- "હમણાં" box, day in four parts, outing tip, tomorrow card (any district, refreshed live) --------------
const DIR8G=['ઉત્તર','ઈશાન','પૂર્વ','અગ્નિ','દક્ષિણ','નૈઋત્ય','પશ્ચિમ','વાયવ્ય'];
const skyG=c=>c==null?'':c<=1?'આકાશ સાફ':c===2?'આંશિક વાદળછાયું':c===3?'વાદળછાયું':(c===45||c===48)?'ધુમ્મસ':(c>=51&&c<=57)?'ઝરમર':c>=95?'વાવાઝોડું અને વરસાદ':'વરસાદ';
/* Tomorrow block: what people search as "આવતીકાલનું હવામાન". Same numbers as the 7-day cards. */
function tmrwHTML(k,d,y,gu){const R=Math.round,g=L==='gu',r1=rainD(k,1).p,lo=R(d.temperature_2m_min[1]),hi=R(d.temperature_2m_max[1]),w=R(d.wind_speed_10m_max[1]||0),dm=R(d.temperature_2m_min[1]-d.temperature_2m_min[0]),dx=R(d.temperature_2m_max[1]-d.temperature_2m_max[0]),h=H[D[k].slug];
 const tile=(l,v)=>`<div><small>${esc(l)}</small><b>${v}</b></div>`;
 const chg=g?(dm<=-2?`આવતીકાલે સવારે ઠંડી આજ કરતાં ${-dm}° વધુ રહેશે.`:dm>=2?`આવતીકાલે સવારે ઠંડી આજ કરતાં ${dm}° ઓછી રહેશે.`:dx>=2?`બપોરે ગરમી આજ કરતાં ${dx}° વધુ રહેશે.`:dx<=-2?`બપોરે તાપમાન આજ કરતાં ${-dx}° ઓછું રહેશે.`:'તાપમાન લગભગ આજ જેવું જ રહેશે.'):(dm<=-2?`Mornings ${-dm}° colder than today.`:dm>=2?`Mornings ${dm}° warmer than today.`:'Temperatures about the same as today.');
 const rn=g?(r1>=60?' વરસાદની શક્યતા વધારે છે.':r1>=30?' વરસાદ પડી શકે.':r1>=15?' છૂટોછવાયો હળવો વરસાદ શક્ય.':' દિવસ સૂકો રહેશે.'):(r1>=30?' Rain is possible.':' A dry day.');
 const wn=w>=30?(g?' પવન જોરદાર રહેશે.':' Strong wind.'):'';
 let farm='';if(h){const td=d.time[1],run=[];let cur=null;for(let i=0;i<h.time.length;i++){if(h.time[i].slice(0,10)!==td)continue;const hr=+h.time[i].slice(11,13);if(hr<6||hr>18)continue;if(sprayAt(h,i)===0){if(!cur)cur={a:hr,b:hr};else cur.b=hr}else if(cur){run.push(cur);cur=null}}if(cur)run.push(cur);
  const best=run.filter(x=>x.b>x.a).reduce((b,x)=>!b||x.b-x.a>b.b-b.a?x:b,null),t12=x=>`${x%12||12} ${x<12?'AM':'PM'}`;
  farm=best?(g?`🌱 ખેતી: આવતીકાલે દવાના છંટકાવ માટે ${t12(best.a)} થી ${t12(best.b+1)} પહેલાં સારો સમય.`:`🌱 Farm: good spraying time tomorrow ${t12(best.a)} to ${t12(best.b+1)}.`):(g?'🌱 ખેતી: આવતીકાલે છંટકાવ માટે સારો સમય નથી (પવન/વરસાદ).':'🌱 Farm: no good spraying window tomorrow.')}
 const c=conf(k,1),cl=c==null?'':`<p class="tmc">${esc(T[L].conf[c])} · ${g?'5 મોડેલ અને 51 શક્યતાઓ પરથી':'from 5 models and 51 ensemble runs'}</p>`;
 return `<h2>${g?`આવતીકાલનું ${esc(gu)}નું હવામાન`:`${esc(D[k].en)} weather tomorrow`} <small>(${esc(dlab(d.time[1],{weekday:'short',day:'numeric',month:'short'}))})</small></h2>
 <div class="tmg">${tile(g?'લઘુતમ / મહત્તમ':'Min / max',`${lo}° / ${hi}°`)}${tile(g?'વરસાદ':'Rain',r1>=15?r1+'%':(g?'નહીં':'none'))}${tile(g?'પવન (મહત્તમ)':'Wind (max)',w+' km/h')}${tile(g?'આકાશ':'Sky',esc(skyG(dCode(k,1))))}</div>
 <p>${esc(chg+rn+wn)}</p>${farm?`<p class="tmf">${esc(farm)}</p>`:''}${cl}
 ${y&&y.max!=null?`<p class="tmy">🕘 ગઈકાલે ${esc(gu)}માં: ${R(y.min)}° થી ${R(y.max)}°${(y.rain||0)>=.5?', વરસાદ '+(Math.round(y.rain*10)/10)+' મિમી':', વરસાદ નહીં'} <small>(${g?'મોડેલ અંદાજ':'model estimate'})</small></p>`:''}
 <p class="tml"><a href="/aavtikal-nu-havaman/">${g?'📋 બધા જિલ્લાનું આવતીકાલનું હવામાન →':'📋 Tomorrow in all districts →'}</a></p>
 <p class="tml">📈 ${(MANDIY[D[k].slug]||[]).length?(MANDIY[D[k].slug]).map(y=>`<a href="/bajar-bhav/${y[0]}/">${esc(y[1])} યાર્ડના ભાવ</a>`).join(' · '):`<a href="/bajar-bhav/">${g?'આજના બજાર ભાવ →':'Market prices →'}</a>`}</p>`}
function renderNow(){const box=$('dnow'),tb=$('tmrw');if(!box||!S)return;const k=sel,x=S.data[k],c=x.current||{},h=H[D[k].slug],d=x.daily,gu=D[k].gu,R=Math.round;
 let o=`<h2>${esc(gu)}નું આજનું હવામાન</h2>`;
 const N0=nowC(k),cc=N0.c,ctm=N0.tm,est=N0.est?' આસપાસ, આગાહી મુજબ':'';
 if(cc.temperature_2m!=null)o+=`<p><b>હમણાં (${esc(ctm?tm12('0000-00-00T'+ctm):'')}${est}):</b> ${R(cc.temperature_2m)}°, અનુભવાતું ${R(cc.apparent_temperature??cc.temperature_2m)}°, ${skyG(cc.weather_code)}, ભેજ ${cc.relative_humidity_2m??'—'}%, પવન ${R(cc.wind_speed_10m||0)} km/h (${DIR8G[R((cc.wind_direction_10m||0)/45)%8]} દિશાથી).</p>`;
 if(h&&h.time){const now=istNow(),hh=now.getHours(),today=ymd(now),P=[['સવાર',6,11],['બપોર',12,16],['સાંજ',17,20],['રાત',21,23]],rows=[];
  const days=[...new Set(h.time.map(t=>t.slice(0,10)))];
  for(const dy of days.slice(0,2)){for(const [nm_,a,b] of P){if(rows.length>=4)break;if(dy===today&&b<hh)continue;
   const ix=h.time.map((t,i)=>[t,i]).filter(([t])=>t.slice(0,10)===dy&&+t.slice(11,13)>=Math.max(a,dy===today?hh:0)&&+t.slice(11,13)<=b).map(z=>z[1]);if(!ix.length)continue;
   const T=ix.map(i=>h.temperature_2m[i]).filter(v=>v!=null),C=ix.map(i=>h.weather_code[i]),rp=Math.max(0,...ix.map(i=>h.precipitation_probability[i]||0));
   const mc=C.sort((p,q)=>C.filter(v=>v===q).length-C.filter(v=>v===p).length)[0];
   rows.push(`<tr><td>${dy===today?'':'કાલે '}${nm_} <small>(${rng12(h.time[ix[0]],h.time[ix[ix.length-1]])})</small></td><td>${skyG(mc)}</td><td class="num">${R(Math.min(...T))===R(Math.max(...T))?R(Math.min(...T))+'°':R(Math.min(...T))+'°–'+R(Math.max(...T))+'°'}</td><td class="num">☂ ${rp}%</td></tr>`)}}
  if(rows.length)o+=`<table class="dparts"><tr><th>સમય</th><th>આકાશ</th><th>તાપમાન</th><th>વરસાદ</th></tr>${rows.join('')}</table>`}
 const lo=R(d.temperature_2m_min[0]),hi=R(d.temperature_2m_max[0]),rp=d.precipitation_probability_max[0]||0,w=d.wind_speed_10m_max[0]||0,aq=x.aqi&&x.aqi.us_aqi;
 let tip=rp>=50?'છત્રી કે રેઇનકોટ સાથે રાખો.':rp>=25?'બહાર નીકળતા પહેલાં આકાશ જોઈ લો; છત્રી સાથે રાખવી સારી.':'';
 if(hi>=38)tip+=' બપોરે 12 થી 4 તડકો ટાળો, પાણી પીતા રહો અને ટોપી પહેરો.';else if(hi>=33)tip+=' બપોરે હળવાં સુતરાઉ કપડાં અને પૂરતું પાણી.';
 if(lo<=12)tip+=' વહેલી સવાર અને રાત્રે ગરમ કપડાં, સ્વેટર કે શાલ જરૂરી.';else if(lo<=18)tip+=' વહેલી સવાર અને રાત્રે હળવું જેકેટ કે શાલ રાખો.';
 if(w>=35)tip+=' પવન જોરદાર રહેશે; બાઇક પર ધ્યાન રાખો.';
 if(aq>150)tip+=' હવા પ્રદૂષિત છે; સવારે ચાલવા કે કસરત બહાર કરવાનું ટાળો.';else if(h&&h.visibility&&h.visibility.slice(0,12).some(v=>v!=null&&v<1500))tip+=' વહેલી સવારે ઝાંખપ/ધુમ્મસ; વાહન ધીમે ચલાવો.';
 o+=`<p><b>બહાર જતાં પહેલાં:</b> ${esc(tip.trim()||'આજે હવામાન બહારનાં કામ માટે સામાન્ય અને અનુકૂળ છે.')}</p>`;
 box.innerHTML=o;box.hidden=false;
 if(tb&&d.time.length>1){const r1=d.precipitation_probability_max[1]||0,y=x.yday;
  tb.innerHTML=tmrwHTML(k,d,y,gu);tb.hidden=false}}
function renderHours(){try{renderNow()}catch(e){}$('hrTitle').textContent=t('hrT')(nm(sel));$('hrSub').textContent=t('hrS');
 $('hrLeg').innerHTML=`<span><i style="background:#e07a1f"></i>${esc(t('temp'))}</span><span><i style="background:#2f7fd1;opacity:.5"></i>${esc(t('rainp'))}</span>`;
 const h=hView(H[D[sel].slug]);drawHours();if(!h){$('hours').innerHTML=`<div class="empty">${esc(t('load'))}</div>`;return}
 /* the "now" cell shows the same reading as the top card (nowC), so the two never differ */
 const cN=S?nowC(sel).c:null,v0=(f,i)=>i===0&&cN&&cN[f]!=null?cN[f]:h[f][i];
 $('hours').innerHTML=h.time.slice(0,24).map((tm,i)=>`<div class="hr"><span class="mut">${esc(i===0?t('now'):hm(tm))}</span><svg><use href="#${icon(v0('weather_code',i),v0('is_day',i))}"/></svg><b class="num">${r0(v0('temperature_2m',i))}°</b><span class="r num">${r0(h.precipitation_probability[i]||0)}%</span><br><span class="mut num" style="font-size:12px">${r0(v0('wind_speed_10m',i))} km/h</span></div>`).join('')}
function renderExt(){const box=$('ext');if(!box||!S)return;const x=S.data[sel].ext;$('exTitle').hidden=$('exSub').hidden=true;
 const ok=x&&x.time&&x.time.length>=15;$('wkTitle').textContent=t(ok?'wkT':'wkT7')(nm(sel));
 /* days 8-15 now sit at the end of the one slider (renderWeek); this list stays only as page text until the script runs */
 box.innerHTML='';box.hidden=true;return;
 if(!ok){box.hidden=true;return}box.hidden=false;
 const n=Math.min(15,x.time.length);let h=`<div class="sep">${esc(t('exF'))}</div>`;for(let i=7;i<n;i++){
  const p=x.precipitation_probability_max?x.precipitation_probability_max[i]:null;
  h+=`<div class="r${i>=7?' far':''}"><b>${esc(i===0?t('today'):dlab(x.time[i],{weekday:'short'}))} <span class="mut" style="font-weight:400;font-size:13px">${esc(dlab(x.time[i],{day:'numeric',month:'short'}))}</span></b><svg><use href="#${icon(skyOf(x.weather_code[i],x.cloud_cover_mean&&x.cloud_cover_mean[i]),1)}"/></svg><span class="num"><b>${r0(x.temperature_2m_max[i])}°</b> / ${r0(x.temperature_2m_min[i])}°</span><span class="rn num">☂ ${p==null?'—':p+'%'}</span></div>`}
 box.innerHTML=h}
function renderWeek(){$('wkTitle').textContent=t('wkT')(nm(sel));$('wkSub').textContent=t('wkS');if(!S)return;const gu=L==='gu';
 const tone=c=>({'i-sun':'sn','i-part':'pt','i-moon':'pt','i-cloud':'cl','i-rain':'rn','i-storm':'st','i-fog':'fg'})[c]||'pt';
 const d=S.data[sel].daily,x=S.data[sel].ext,cards=[];
 d.time.forEach((tm,i)=>{const ic=icon(dCode(sel,i),1),r=rainD(sel,i),c=conf(sel,i);
  const xd=[[gu?'પવનની દિશા':'Wind from',d.wind_direction_10m_dominant?(gu?DIRF.gu[Math.round(d.wind_direction_10m_dominant[i]/45)%8].split(' ')[0]:DIRF.en[Math.round(d.wind_direction_10m_dominant[i]/45)%8]):'—'],
   [gu?'UV (બપોરે)':'UV (midday)',r0(d.uv_index_max[i])],['ET₀',r1(d.et0_fao_evapotranspiration[i])+' mm'],[gu?'વરસાદ':'Rain',r1(r.mm)+' mm']];
  cards.push(`<div class="wk2 ${tone(ic)}"><h3>${esc(i===0?t('today'):dlab(tm,{weekday:'short'}))} <small>${esc(dlab(tm,{day:'numeric',month:'short'}))}</small></h3><svg aria-hidden="true"><use href="#${ic}"/></svg>`+
   `<div class="tp"><b class="num">${r0(d.temperature_2m_max[i])}°</b><span class="num">${r0(d.temperature_2m_min[i])}°</span></div><div class="sk">${esc(wtxt(dCode(sel,i)))}</div>`+
   `<div class="rr num${r.p<15?' no':''}">☂ ${r.p<15?(gu?'વરસાદ નહીં':'no rain'):r.p+'%'}</div><div class="wn num">💨 ${r0(d.wind_speed_10m_max[i])} km/h</div>`+
   `<button type="button" class="mo" aria-expanded="false">${gu?'વધુ ▾':'More ▾'}</button><div class="xd" hidden>${xd.map(([a,b])=>`<span><i style="font-style:normal">${esc(a)}</i><b class="num">${esc(String(b))}</b></span>`).join('')}${c==null?'':`<span><i style="font-style:normal">${gu?'ભરોસો':'Confidence'}</i><b style="color:${confCol[c]}">${esc(T[L].conf[c])}</b></span>`}</div></div>`)});
 if(x&&x.time&&x.time.length>=15){for(let i=7;i<Math.min(15,x.time.length);i++){const ic=icon(skyOf(x.weather_code[i],x.cloud_cover_mean&&x.cloud_cover_mean[i]),1),p=x.precipitation_probability_max?x.precipitation_probability_max[i]:null;
  cards.push(`<div class="wk2 far ${tone(ic)}"><span class="ft">${gu?'અંદાજ':'rough'}</span><h3>${esc(dlab(x.time[i],{weekday:'short'}))} <small>${esc(dlab(x.time[i],{day:'numeric',month:'short'}))}</small></h3><svg aria-hidden="true"><use href="#${ic}"/></svg>`+
   `<div class="tp"><b class="num">${r0(x.temperature_2m_max[i])}°</b><span class="num">${r0(x.temperature_2m_min[i])}°</span></div><div class="sk">${esc(wtxt(skyOf(x.weather_code[i],x.cloud_cover_mean&&x.cloud_cover_mean[i])))}</div>`+
   `<div class="rr num${p!=null&&p<15?' no':''}">☂ ${p==null?'—':p<15?(gu?'વરસાદ નહીં':'no rain'):p+'%'}</div></div>`)}}
 $('week').innerHTML=cards.join('');$('wkSub').textContent=gu?'← આંગળીથી ખસેડો → · પહેલા 7 દિવસ વિગતવાર, પછીના 8 દિવસ અંદાજ (ઝાંખી કિનારી). પીળું = તડકો, વાદળી = વરસાદ.':'← swipe → · first 7 days in detail, next 8 a rough guide (dashed). Yellow = sunny, blue = rain.'}

// ---- Crop-wise advice (પાક મુજબ સલાહ): weather-based risk for the next 3 days -------------------
// Plain rules from well-known crop-weather links (humidity/dew → fungal disease, cold → frost, etc.).
// No pesticide names or doses; the official IMD agromet bulletin is linked for the real advice.
const CROPS=[ // [key, Gujarati, English, months in season]
 ['jiru','જીરું','Cumin',[11,12,1,2,3]],['ghau','ઘઉં','Wheat',[11,12,1,2,3]],['rayado','રાયડો','Mustard',[11,12,1,2]],
 ['chana','ચણા','Gram',[11,12,1,2,3]],['batata','બટાટા','Potato',[11,12,1,2]],['keri','આંબો (કેરી)','Mango',[12,1,2,3,4,5]],
 ['kapas','કપાસ','Cotton',[6,7,8,9,10,11,12,1]],['magfali','મગફળી','Groundnut',[3,4,5,6,7,8,9,10]],['erando','એરંડા','Castor',[8,9,10,11,12,1]],
 ['dangar','ડાંગર','Paddy',[6,7,8,9,10]],['bajri','બાજરી','Pearl millet',[3,4,5,6,7,8,9]],['tal','તલ','Sesame',[2,3,4,5,8,9]],
 ['variyali','વરિયાળી','Fennel',[10,11,12,1,2,3]],['dhana','ધાણા','Coriander',[11,12,1,2,3]],['dungli','ડુંગળી','Onion',[11,12,1,2,3,4]],
 ['sherdi','શેરડી','Sugarcane',[1,2,3,4,5,6,7,8,9,10,11,12]],['kel','કેળ','Banana',[1,2,3,4,5,6,7,8,9,10,11,12]],
 ['tamaku','તમાકુ','Tobacco',[9,10,11,12,1,2,3]],['tuver','તુવેર','Pigeon pea',[6,7,8,9,10,11,12,1]],['makai','મકાઈ','Maize',[6,7,8,9,10,11,12,1,2]]];
// Main crops of each district, most important first (rough guide; other crops stay one tap away).
const DCROPS={'vav-tharad':'jiru rayado erando bajri variyali ghau magfali kapas','banaskantha':'batata rayado erando jiru variyali ghau bajri magfali kapas',
 'kutch':'jiru erando keri magfali kapas bajri tal rayado ghau','patan':'jiru erando rayado variyali kapas bajri ghau chana','mehsana':'variyali jiru rayado erando ghau kapas bajri batata',
 'gandhinagar':'ghau batata bajri kapas erando dangar','sabarkantha':'batata ghau magfali kapas makai chana tuver','aravalli':'batata ghau magfali makai kapas chana tuver',
 'morbi':'kapas magfali jiru ghau chana tal dhana erando','surendranagar':'kapas jiru ghau chana erando tal bajri','ahmedabad':'ghau chana dangar kapas jiru erando bajri',
 'kheda':'dangar tamaku ghau batata bajri kel tuver','mahisagar':'makai ghau dangar chana tuver kapas','panchmahal':'makai dangar ghau chana tuver kapas','dahod':'makai ghau chana dangar tuver',
 'devbhoomi-dwarka':'magfali kapas jiru ghau chana dhana tal','jamnagar':'magfali kapas jiru dhana ghau chana tal','rajkot':'kapas magfali jiru dhana ghau chana dungli tal',
 'botad':'kapas ghau chana jiru tal','anand':'tamaku dangar kel ghau bajri batata tuver','vadodara':'kapas tuver kel dangar ghau makai','chhota-udaipur':'kapas makai tuver dangar chana ghau',
 'porbandar':'magfali chana ghau jiru dhana kapas','junagadh':'magfali chana keri dhana ghau kapas jiru tal dungli','amreli':'kapas magfali keri chana ghau jiru tal dungli',
 'bhavnagar':'dungli kapas magfali ghau chana bajri jiru tal','bharuch':'kapas tuver kel sherdi ghau chana dangar','narmada':'kel kapas tuver sherdi makai dangar',
 'gir-somnath':'magfali keri sherdi chana ghau kapas tal dhana','surat':'sherdi dangar kel keri tuver chana ghau','tapi':'sherdi dangar kel tuver kapas makai chana',
 'navsari':'keri sherdi dangar kel chana','dang':'dangar makai tuver chana','valsad':'keri dangar sherdi kel chana'};
let CROPMORE=false;
const GD={"jiru":[{"m":[11],"s":"વાવણી અને ઉગાવો","do":["વાવણી પછી તરત હળવું પિયત આપો, અને ઉગાવા માટે 8 થી 10 દિવસે બીજું હળવું પિયત આપો.","ખેતરમાં ક્યાંય પાણી ભરાય નહીં તે જુઓ; જીરું ભરાયેલું પાણી સહન નથી કરતું."],"watch":["ઉગાવો એકસરખો છે કે નહીં.","છોડ અચાનક સુકાય તો સુકારાના રોગની શક્યતા."]},{"m":[12],"s":"વૃદ્ધિ (આશરે 25 થી 50 દિવસ)","do":["નીંદણ અને આંતરખેડ કરો; શરૂઆતના 40 દિવસ ખેતર ચોખ્ખું રાખવું સૌથી અગત્યનું.","જમીનનો ભેજ જોઈને જ હળવું પિયત આપો. ઝાકળ કે વાદળવાળા દિવસોમાં પિયત ન આપો."],"watch":["છોડની ટોચ પર મોલો (એફિડ).","સુકારાવાળા છોડ."]},{"m":[1],"s":"ફૂલ અને દાણા બેસવા","do":["ફૂલ વખતે પિયત ખૂબ જરૂરી હોય તો જ, હળવું અને સવારે આપો.","ખેતર રોજ તપાસો; રોગ દેખાય તો તરત KVK કે ખેતીવાડી અધિકારીની સલાહ લો."],"watch":["ચરમી (કાળિયો): ટોચ નમી જવી, ડાળી અને દાણા પર કાળા-બદામી ડાઘ.","ભૂકી છારો: પાન પર સફેદ ભૂકી.","મોલો."]},{"m":[2],"s":"દાણા ભરાવા અને પાકવું","do":["દાણા ભરાઈ જાય પછી પિયત બંધ કરો.","છોડ પીળા પડવા લાગે એટલે કાપણીની તૈયારી રાખો: તાડપત્રી, ખળું, મજૂર."],"watch":["ચરમી.","માવઠાની આગાહી: આવે તો કાપણી વહેલી કરવાનું વિચારો."]},{"m":[3],"s":"કાપણી","h":true,"do":["સવારના સમયે કાપણી કરો, જેથી દાણા ઓછા ખરે.","પાક બરાબર સૂકવીને ઝૂડો, અને ઢાંકેલી, કોરી જગ્યાએ સંગ્રહ કરો."],"watch":["માવઠું: કાપેલો પાક ખુલ્લામાં ન રાખો."]}],"ghau":[{"m":[11],"s":"વાવણી","do":["પિયત ઘઉંની સમયસર વાવણી 15 થી 25 નવેમ્બર ગણાય છે; મોડું થાય તો મોડી વાવણીની જાત પસંદ કરો.","વાવણી પછી તરત પિયત આપો."],"watch":["ઉધઈ: ઉગેલા છોડ સુકાય તો મૂળ તપાસો."]},{"m":[12],"s":"મુકુટ મૂળ અને ફૂટ","do":["વાવણી પછી 20 થી 25 દિવસે મુકુટ મૂળ (CRI) અવસ્થાએ પિયત ચૂકશો નહીં; ઘઉંમાં આ સૌથી અગત્યનું પિયત છે.","નીંદણ દૂર કરો.","પૂર્તિ ખાતર ભલામણ પ્રમાણે, પિયત સાથે આપો (માત્રા માટે KVK સલાહ)."],"watch":["ઉધઈ.","પાન પર પીળી કે બદામી ગેરુની ટપકીઓ."]},{"m":[1],"s":"ગાંઠ બંધાવી અને ઉંબી નીકળવી","do":["ગાંઠ બંધાય અને ઉંબી નીકળે ત્યારે પિયત આપો.","જોરદાર પવનની આગાહી હોય ત્યારે પિયત ટાળો, નહીં તો પાક ઢળી પડે."],"watch":["ગેરુ (રસ્ટ).","મોલો."]},{"m":[2],"s":"દાણા ભરાવા","do":["દૂધિયા અને કણક અવસ્થાએ પિયત આપો.","ગરમી 33 ડિગ્રીથી ઉપર જાય તો હળવું પિયત દાણા ભરાવામાં મદદ કરે છે."],"watch":["અચાનક ગરમી.","પવન સાથે માવઠું: પાક ઢળવાનું જોખમ."]},{"m":[3],"s":"પાકવું અને કાપણી","h":true,"do":["દાણા કઠણ થાય અને છોડ સોનેરી થાય ત્યારે કાપણી કરો.","દાણા સારી રીતે સૂકવીને જ ભરો; ભેજવાળા દાણામાં સંગ્રહ વખતે જીવાત પડે છે."],"watch":["માવઠું અને આગ: ઊભા સૂકા પાક પાસે બીડી-દીવાસળીથી સાવધ રહો."]}],"rayado":[{"m":[11],"s":"ઉગાવો અને પારવણી","do":["15 થી 20 દિવસે વધારાના છોડ કાઢી (પારવણી) યોગ્ય અંતર રાખો.","નીંદણ કરો."],"watch":["કુમળા છોડ પર ચિત્રીત ચૂસિયાં (પેઇન્ટેડ બગ)."]},{"m":[12],"s":"વૃદ્ધિ અને ફૂલ","do":["ફૂલ બેસે તે પહેલાં પિયત આપો.","ખેતરના શેઢાના છોડની ટોચ અઠવાડિયામાં બે વાર તપાસો."],"watch":["મોલો: ઠંડા, વાદળછાયા દિવસોમાં ઝડપથી વધે છે.","સફેદ ગેરુ."]},{"m":[1],"s":"શીંગ બેસવી અને ભરાવી","do":["શીંગ ભરાતી વખતે પિયત આપો.","મોલો વધે તો KVK ની સલાહ પ્રમાણે જ પગલાં લો; મધમાખી માટે ફૂલ વખતે સાવચેતી રાખો."],"watch":["મોલો.","હિમ (ઠાર)."]},{"m":[2],"s":"પાકવું અને કાપણી","h":true,"do":["આશરે 75% શીંગ પીળી થાય ત્યારે કાપણી કરો.","સવારે કાપો, જેથી શીંગ ફાટીને દાણા ખરે નહીં; પૂળા સૂકવીને ઝૂડો."],"watch":["માવઠું."]}],"chana":[{"m":[11],"s":"વાવણી અને ઉગાવો","do":["બિનપિયત ચણામાં જમીનનો ભેજ હોય ત્યારે જ વાવણી કરો.","પિયત ચણામાં વાવણી પછી હળવું પિયત."],"watch":["છોડ પીળા પડી સુકાય તો સુકારાનો રોગ."]},{"m":[12],"s":"વૃદ્ધિ અને ડાળીઓ","do":["30 થી 40 દિવસે ડૂંખ ચૂંટી લો; તેનાથી ડાળીઓ અને ફૂલ વધે છે.","નીંદણ કરો.","ખેતરમાં પક્ષીઓ બેસી શકે તેવી 'T' આકારની ડાળીઓ ખોસો; પક્ષીઓ ઈયળ ખાઈ જાય છે."],"watch":["લીલી ઈયળ (પોપટા કોરી ખાનાર ઈયળ) ની શરૂઆત.","સુકારો."]},{"m":[1],"s":"ફૂલ અને પોપટા","do":["પિયત ચણામાં ફૂલ પહેલાં અને પોપટા ભરાતી વખતે પિયત આપો; ફૂલ વખતે ભારે પિયત ન આપો.","ફેરોમોન ટ્રેપથી ઈયળની સંખ્યા પર નજર રાખો."],"watch":["લીલી ઈયળ: પોપટામાં કાણાં.","હિમ."]},{"m":[2,3],"s":"પાકવું અને કાપણી","h":true,"do":["પાન પીળાં પડી ખરે અને પોપટા સુકાય ત્યારે કાપણી.","સારી રીતે સૂકવીને સંગ્રહ કરો."],"watch":["માવઠું."]}],"batata":[{"m":[11],"s":"વાવેતર અને ઉગાવો","do":["વાવેતર પછી હળવું પિયત આપો; ઢાળિયામાં પાણી બહુ ઊંચું ન ચઢાવો.","નીંદણ કરો."],"watch":["ઉગાવામાં ખાલા."]},{"m":[12],"s":"માટી ચઢાવવી અને વૃદ્ધિ","do":["25 થી 30 દિવસે છોડ પર માટી ચઢાવો; કંદ લીલા થતા નથી.","8 થી 10 દિવસે નિયમિત હળવું પિયત."],"watch":["પાછોતરો સુકારો: પાન પર પાણીપોચા, કાળા ડાઘ. ઠંડા, ભેજ અને ઝાકળવાળા દિવસોમાં ઝડપથી ફેલાય.","મોલો."]},{"m":[1],"s":"કંદ વિકાસ","do":["પિયત નિયમિત રાખો; ઠાર પડવાની શક્યતા હોય તે સાંજે હળવું પિયત આપો.","પાછોતરા સુકારાના ડાઘ દેખાય તો તરત નિષ્ણાતની સલાહ લો."],"watch":["પાછોતરો સુકારો.","હિમ."]},{"m":[2],"s":"પરિપક્વતા અને ખોદાણ","h":true,"do":["ખોદાણના 10 થી 15 દિવસ પહેલાં પિયત બંધ કરો, અને વેલા કાપી નાખો; છાલ કઠણ બને છે.","ખોદેલા બટાટા છાંયે સૂકવો, કપાયેલા અને લીલા કંદ અલગ કરો."],"watch":["ખોદેલા બટાટા પર સીધો તડકો કે વરસાદ."]}],"keri":[{"m":[12],"s":"મોર પહેલાંનો સમય","do":["મોર આવે ત્યાં સુધી પિયત બંધ રાખો; ઝાડને થોડો તાણ મળે તો મોર સારો આવે છે.","સૂકી અને રોગવાળી ડાળીઓ કાપીને બગીચો ચોખ્ખો રાખો."],"watch":["ડાળી અને થડ પર મધિયો (હોપર)."]},{"m":[1,2],"s":"મોર (ફૂલ)","do":["મોર વખતે પિયત ન આપો.","બગીચામાં મધમાખી અને પરાગનયન કરતા કીટકો આવે તે સારું છે; કોઈ પણ છંટકાવ પહેલાં નિષ્ણાતની સલાહ લો."],"watch":["મધિયો: મોર પર ચીકણો પદાર્થ અને કાળી ફૂગ.","ભૂકી છારો: મોર પર સફેદ ભૂકી, ખાસ કરીને ઝાકળ અને વાદળવાળા દિવસોમાં."]},{"m":[3],"s":"નાની કેરી બેસવી","do":["કેરી વટાણા જેવડી થાય પછી 15 થી 20 દિવસે હળવું પિયત શરૂ કરો; ખરણ ઘટે છે.","ખામણામાં સૂકું ઘાસ પાથરી ભેજ જાળવો."],"watch":["નાની કેરીનું વધુ ખરણ.","ગરમ, સૂકો પવન."]},{"m":[4,5],"s":"ફળ વિકાસ અને ઉતારો","h":true,"do":["નિયમિત પિયત આપો; ઉતારાના 15 દિવસ પહેલાં બંધ કરો.","ખરેલી કેરી રોજ વીણીને નાશ કરો; ફળમાખી ઓછી થાય છે.","ઉતારો સવારે, ડીંટા સાથે કરો અને કેરી છાંયે રાખો."],"watch":["ફળમાખી.","વાવાઝોડું અને ભારે પવન: આગાહી હોય તો તૈયાર કેરી પહેલાં ઉતારી લો."]}],"kapas":[{"m":[6,7],"s":"વાવણી અને ઉગાવો","do":["પૂરતો વરસાદ થઈ જમીનમાં ભેજ થાય પછી જ વાવણી કરો.","ઉગાવો ન થયો હોય ત્યાં ખાલા પૂરો.","ખેતરમાંથી વધારાના પાણીનો નિકાલ રાખો."],"watch":["કુમળા છોડ પર ચૂસિયાં જીવાત."]},{"m":[8],"s":"વૃદ્ધિ","do":["નીંદણ અને આંતરખેડ કરો.","પૂર્તિ ખાતર ભલામણ પ્રમાણે (માત્રા માટે KVK સલાહ)."],"watch":["સફેદ માખી, મોલો, થ્રિપ્સ અને લીલાં તડતડિયાં: પાનની નીચેની બાજુ તપાસો."]},{"m":[9],"s":"ફૂલ અને જીંડવા","do":["ગુલાબી ઈયળ માટે ફેરોમોન ટ્રેપ મૂકો.","ગુલાબના ફૂલ જેવા બંધ ફૂલ (રોઝેટ) તોડીને નાશ કરો.","વરસાદ ખેંચાય તો પિયત આપો."],"watch":["ગુલાબી ઈયળ: જીંડવામાં કાણાં, અંદર ગુલાબી ઈયળ.","ચૂસિયાં જીવાત."]},{"m":[10,11],"s":"વીણી","h":true,"do":["સવારનો ભેજ ઊડી જાય પછી વીણી કરો; ભીનો કપાસ અલગ રાખો.","કચરો અને પાન ભેળવ્યા વગર ચોખ્ખો કપાસ વીણો; ભાવ સારો મળે છે."],"watch":["માવઠું: વીણેલો કપાસ ઢાંકી રાખો.","ગુલાબી ઈયળ."]},{"m":[12,1],"s":"છેલ્લી વીણી અને સાંઠી","do":["છેલ્લી વીણી પછી ખેતર ખાલી કરો; પાક લાંબો ન રાખો.","સાંઠી ખેતરમાં ન રાખો; ગુલાબી ઈયળ તેમાં આવતા વર્ષ સુધી જીવે છે.","છેલ્લી વીણી પછી ખેતરમાં ઘેટાં-બકરાં ચરાવી શકાય."],"watch":["બચેલાં જીંડવાં: ગુલાબી ઈયળનું ઘર."]}],"magfali":[{"m":[3],"s":"ઉનાળુ મગફળી: ઉગાવો અને વૃદ્ધિ","do":["8 થી 10 દિવસે પિયત આપો.","નીંદણ કરો."],"watch":["થ્રિપ્સ અને મોલો."]},{"m":[4],"s":"ઉનાળુ મગફળી: સૂયા અને ડોડવા","do":["સૂયા બેસવા અને ડોડવા ભરાતી વખતે પિયત ચૂકશો નહીં.","સૂયા બેસે પછી આંતરખેડ ન કરો."],"watch":["ભારે ગરમી."]},{"m":[5],"s":"ઉનાળુ મગફળી: કાઢણી","h":true,"do":["ડોડવાની અંદરની છાલ કાળી પડે ત્યારે કાઢો.","કાઢેલા છોડ ડોડવા ઉપર રહે તેમ સૂકવો."],"watch":["પ્રી-મોન્સૂન વરસાદ અને વાવાઝોડું."]},{"m":[6,7],"s":"વાવણી અને ઉગાવો","do":["પૂરતો વરસાદ થાય પછી વાવણી; બીજ માવજત KVK ભલામણ પ્રમાણે.","ખાલા પૂરો અને નીંદણ કરો."],"watch":["સફેદ ઘૈણ (મુંડા): પહેલા સારા વરસાદ પછી સાંજે ભમરા ઊડે છે.","થડનો સડો."]},{"m":[8],"s":"ફૂલ અને સૂયા બેસવા","do":["સૂયા બેસવાની શરૂઆત પહેલાં નીંદણ-આંતરખેડ પૂરી કરો; પછી જમીન ન છંછેડો.","વરસાદ ખેંચાય તો પિયત આપો."],"watch":["ટીક્કા (પાનનાં ટપકાં) અને ગેરુ.","પાનકોરિયું."]},{"m":[9],"s":"ડોડવા ભરાવા","do":["આ સમયે પાણીની ખેંચ ઉત્પાદન ઘટાડે છે; વરસાદ ન હોય તો પિયત જરૂરી.","ભારે વરસાદ પછી પાણીનો નિકાલ કરો."],"watch":["ટીક્કા, ગેરુ.","સફેદ ઘૈણ."]},{"m":[10],"s":"કાઢણી","h":true,"do":["ડોડવાની અંદરની છાલ કાળી પડે અને પાન પીળાં પડે ત્યારે કાઢો.","છોડ ઊંધા રાખી ડોડવા તડકામાં સૂકવો; ભીની મગફળીમાં ફૂગ (એફ્લાટોક્સિન) થાય છે."],"watch":["માવઠું: કાઢેલી મગફળી ઢાંકી રાખો."]}],"erando":[{"m":[8],"s":"વાવણી અને ઉગાવો","do":["ખાલા પૂરો અને નીંદણ કરો.","પાણીનો નિકાલ રાખો."],"watch":["ઘોડિયા ઈયળ: પાન ખાઈ જાળી જેવાં કરે."]},{"m":[9,10],"s":"વૃદ્ધિ","do":["આંતરખેડ અને નીંદણ.","વરસાદ પછી સૂકો ગાળો હોય તો પિયત."],"watch":["ઘોડિયા ઈયળ અને લશ્કરી ઈયળ.","સુકારો."]},{"m":[11,12],"s":"માળ (ગુચ્છા) બેસવા","do":["માળ બેસતી વખતે નિયમિત પિયત આપો.","માળ તપાસતા રહો."],"watch":["માળ કોરી ખાનાર ઈયળ.","ભેજવાળા હવામાનમાં માળમાં ભૂખરો સડો."]},{"m":[1],"s":"વીણી","h":true,"do":["માળ પાકે તેમ તબક્કાવાર વીણી કરો.","વીણેલા માળ સૂકવીને ઝૂડો."],"watch":["હિમ."]}],"dangar":[{"m":[6,7],"s":"ધરુ અને રોપણી","do":["21 થી 25 દિવસનું તંદુરસ્ત ધરુ રોપો.","રોપણી વખતે ક્યારી સમતળ રાખો."],"watch":["ધરુવાડિયામાં રોગ."]},{"m":[8],"s":"ફૂટ","do":["ક્યારીમાં છીછરું પાણી જાળવો.","નીંદણ કરો; પૂર્તિ ખાતર ભલામણ પ્રમાણે."],"watch":["ગાભમારાની ઈયળ: વચ્ચેનો પીલો સુકાય.","પાન વાળનારી ઈયળ."]},{"m":[9],"s":"કંટી નીકળવી અને દાણા ભરાવા","do":["આ સમયે ક્યારીમાં પાણી ઓછું ન થવા દો.","થડ પાસે નીચે નમીને તપાસો."],"watch":["કરમોડી (બ્લાસ્ટ): પાન અને કંટીના ડાંડા પર આંખ આકારના ડાઘ.","બદામી ચૂસિયાં: થડ પાસે; પાક ગોળ કૂંડાળામાં સુકાય."]},{"m":[10],"s":"પાકવું અને કાપણી","h":true,"do":["કાપણીના આશરે 10 દિવસ પહેલાં ક્યારીમાંથી પાણી કાઢી નાખો.","આશરે 80% દાણા સોનેરી થાય ત્યારે કાપો; સૂકવીને ઝૂડો."],"watch":["માવઠું અને પવન: પાક ઢળે."]}],"bajri":[{"m":[3],"s":"ઉનાળુ બાજરી: વૃદ્ધિ","do":["પારવણી અને નીંદણ કરો.","7 થી 10 દિવસે પિયત."],"watch":["ભારે ગરમી."]},{"m":[4],"s":"ઉનાળુ બાજરી: ડૂંડા અને દાણા","do":["ફૂલ અને દાણા ભરાતી વખતે પિયત ન ચૂકો.","પક્ષીઓથી રક્ષણ."],"watch":["ગરમી અને સૂકો પવન."]},{"m":[5],"s":"ઉનાળુ બાજરી: કાપણી","h":true,"do":["દાણા કઠણ થાય ત્યારે ડૂંડા કાપો અને સૂકવો."],"watch":["પ્રી-મોન્સૂન વરસાદ."]},{"m":[6,7],"s":"વાવણી અને પારવણી","do":["વરસાદ થાય એટલે વાવણી; 15 થી 20 દિવસે પારવણી.","નીંદણ કરો."],"watch":["કુતુલ (ડાઉની મિલ્ડ્યુ): પાન પીળાં અને ડૂંડા પાન જેવા."]},{"m":[8],"s":"વૃદ્ધિ અને ડૂંડા","do":["આંતરખેડ કરો.","કુતુલવાળા છોડ ઉખાડીને નાશ કરો."],"watch":["કુતુલ.","અરગટ: ડૂંડામાંથી ચીકણું પ્રવાહી."]},{"m":[9],"s":"કાપણી","h":true,"do":["દાણા કઠણ થાય ત્યારે ડૂંડા કાપો; સૂકવીને સંગ્રહ."],"watch":["વરસાદમાં ભીના ડૂંડામાં ફૂગ."]}],"tal":[{"m":[2],"s":"ઉનાળુ તલ: વાવણી","do":["વાવણી પછી હળવું પિયત.","15 થી 20 દિવસે પારવણી."],"watch":["ઉગાવો."]},{"m":[3,4],"s":"ઉનાળુ તલ: ફૂલ અને બૈઢા","do":["ફૂલ અને બૈઢા ભરાતી વખતે પિયત આપો.","નીંદણ કરો."],"watch":["પાન વાળનારી અને બૈઢા કોરી ખાનાર ઈયળ.","ફૂલ પાન જેવાં થઈ જાય (ફાયલોડી)."]},{"m":[5],"s":"ઉનાળુ તલ: કાપણી","h":true,"do":["પાન અને બૈઢા પીળાં પડે ત્યારે કાપણી.","પૂળા ઊભા રાખી સૂકવો અને ઉપરથી ઝાટકો; દાણા ખરે નહીં તેમ."],"watch":["વરસાદ: પાકતા તલને મોટું નુકસાન."]},{"m":[8],"s":"ચોમાસુ તલ: વૃદ્ધિ","do":["પાણીનો નિકાલ રાખો; તલ ભરાયેલું પાણી સહન નથી કરતા.","નીંદણ કરો."],"watch":["પાન વાળનારી ઈયળ.","થડ અને મૂળનો સડો."]},{"m":[9],"s":"ચોમાસુ તલ: પાકવું અને કાપણી","h":true,"do":["બૈઢા પીળાં થાય ત્યારે કાપીને પૂળા ઊભા સૂકવો."],"watch":["સતત વરસાદ."]}],"variyali":[{"m":[10,11],"s":"રોપણી અને ઉગાવો","do":["ધરુ રોપ્યા પછી કે વાવણી પછી હળવું પિયત.","નીંદણ કરો."],"watch":["ઉગાવામાં ખાલા."]},{"m":[12],"s":"વૃદ્ધિ","do":["આંતરખેડ અને જરૂર પ્રમાણે પિયત.","ઝાકળવાળા દિવસોમાં પિયત ન આપો."],"watch":["મોલો.","સુકારો."]},{"m":[1],"s":"ફૂલ અને ચક્કર","do":["ભેજવાળા હવામાનમાં પિયત ટાળો.","ખેતર નિયમિત તપાસો."],"watch":["ચરમી (કાળિયો).","મોલો."]},{"m":[2,3],"s":"વીણી","h":true,"do":["ચક્કર લીલાશ પડતાં પીળાં થાય ત્યારે તબક્કાવાર વીણી કરો.","વીણેલી વરિયાળી છાંયે સૂકવો; લીલો રંગ જળવાય તો ભાવ સારો મળે."],"watch":["માવઠું."]}],"dhana":[{"m":[11],"s":"વાવણી અને ઉગાવો","do":["વાવણી પછી હળવું પિયત.","બીજ ફાડીને (બે ફાડા) વાવો તો ઉગાવો સારો થાય."],"watch":["ઉગાવો."]},{"m":[12],"s":"વૃદ્ધિ","do":["નીંદણ કરો અને જરૂર પ્રમાણે પિયત.","ઝાકળવાળા દિવસોમાં પિયત ટાળો."],"watch":["મોલો.","સુકારો."]},{"m":[1],"s":"ફૂલ અને દાણા","do":["દાણા બેસતી વખતે પિયત આપો.","ખેતર નિયમિત તપાસો."],"watch":["ભૂકી છારો: પાન અને ડાળી પર સફેદ ભૂકી.","મોલો."]},{"m":[2,3],"s":"કાપણી","h":true,"do":["દાણા લીલામાંથી આછા બદામી થાય ત્યારે કાપણી.","છાંયે સૂકવો; રંગ અને સુગંધ જળવાય છે."],"watch":["માવઠું."]}],"dungli":[{"m":[11,12],"s":"ધરુ અને ફેરરોપણી","do":["6 થી 7 અઠવાડિયાનું ધરુ રોપો.","રોપણી પછી તરત પિયત, અને પછી હળવાં પિયત."],"watch":["ધરુનો કોહવારો."]},{"m":[1,2],"s":"વૃદ્ધિ અને કાંદો બંધાવો","do":["8 થી 10 દિવસે નિયમિત હળવું પિયત; કાંદો બંધાતી વખતે પાણીની ખેંચ ન પડવા દો.","નીંદણ કરો."],"watch":["થ્રિપ્સ (તડતડિયાં): પાન પર સફેદ લિસોટા, ગરમ-સૂકા દિવસોમાં વધે.","જાંબલી ધાબાં: ભેજવાળા દિવસોમાં."]},{"m":[3,4],"s":"પરિપક્વતા અને કાઢણી","h":true,"do":["આશરે અડધાં પાન ઢળી પડે ત્યારે પિયત બંધ કરો.","કાઢેલી ડુંગળી પાન સાથે 3 થી 4 દિવસ ખેતરમાં સૂકવો, પછી છાંયે.","સંગ્રહ હવા-ઉજાસવાળી જગ્યાએ, પાતળા થરમાં."],"watch":["માવઠું: કાઢેલી ડુંગળી ખુલ્લામાં ન રાખો."]}],"sherdi":[{"m":[10,11,1,2],"s":"રોપણી / કાપણીનો સમય","do":["રોપણી માટે તંદુરસ્ત પાકમાંથી બે-ત્રણ આંખવાળા ટુકડા વાપરો.","કાપણી જમીનની નજીકથી કરો; લામ (રેટૂન) પાક સારો આવે છે."],"watch":["ઉગાવામાં ખાલા: પૂરો."]},{"m":[3,4,5],"s":"ઉનાળાની વૃદ્ધિ","do":["8 થી 10 દિવસે પિયત; શક્ય હોય તો ટપક પદ્ધતિ.","ચાસમાં સૂકાં પાતરાં પાથરો; ભેજ જળવાય અને નીંદણ ઘટે."],"watch":["ડૂંખ કોરી ખાનાર ઈયળ: વચ્ચેની ડૂંખ સુકાય."]},{"m":[6,7,8,9],"s":"ચોમાસાની ઝડપી વૃદ્ધિ","do":["માટી ચઢાવો અને ઊંચી શેરડી બાંધો; પવનમાં ઢળે નહીં.","ભારે વરસાદ પછી પાણીનો નિકાલ કરો."],"watch":["સફેદ માખી અને પાયરીલા.","ઢળી પડવું."]},{"m":[12],"s":"પાકવું","do":["કાપણીના આશરે 15 દિવસ પહેલાં પિયત બંધ કરો; ખાંડનું પ્રમાણ વધે છે."],"watch":["કાપણીમાં મોડું."]}],"kel":[{"m":[11,12,1,2],"s":"શિયાળો","do":["ઠંડી રાત્રે લૂમ ઢાંકો (કોથળી કે સૂકાં પાન).","પીલા નિયમિત કાઢો; એક જ પીલો રાખો.","પિયત બપોર પછી આપો."],"watch":["ઠંડીથી પાન પીળાં અને લૂમનો વિકાસ ધીમો."]},{"m":[3,4,5],"s":"ઉનાળો","do":["પિયત વધુ વાર; ટપક પદ્ધતિ ઉત્તમ.","લૂમવાળા છોડને વાંસ કે દોરડાથી ટેકો આપો; ઉનાળામાં પવન વધુ હોય છે."],"watch":["ગરમ પવનથી પાન ફાટવાં."]},{"m":[6,7,8,9,10],"s":"ચોમાસું","do":["ખેતરમાંથી પાણીનો નિકાલ રાખો.","રોગવાળાં જૂનાં પાન કાપીને ખેતર બહાર નાશ કરો."],"watch":["પાનનાં ટપકાં (સિગાટોકા).","વાવાઝોડું: લૂમવાળા છોડને ટેકો."]}],"tamaku":[{"m":[9,10],"s":"ધરુ અને રોપણી","do":["તંદુરસ્ત ધરુ રોપો; રોપણી પછી હળવું પિયત.","ખાલા પૂરો."],"watch":["ધરુવાડિયામાં કોહવારો.","લશ્કરી ઈયળ."]},{"m":[11,12],"s":"વૃદ્ધિ, ટોચ કાપવી","do":["ફૂલ આવે ત્યારે ટોચ કાપો અને પીલા નિયમિત દૂર કરો.","નીંદણ અને આંતરખેડ."],"watch":["લશ્કરી ઈયળ.","હિમ."]},{"m":[1,2,3],"s":"પાકવું અને કાપણી","h":true,"do":["પાન પાકે ત્યારે કાપણી કરી બરાબર સૂકવો."],"watch":["માવઠું: સુકાતી તમાકુ ઢાંકો."]}],"tuver":[{"m":[6,7],"s":"વાવણી","do":["પાણી ન ભરાય તેવી જમીનમાં, શક્ય હોય તો ગાદી-ક્યારા પર વાવો.","ખાલા પૂરો."],"watch":["ઉગાવો."]},{"m":[8,9],"s":"વૃદ્ધિ","do":["નીંદણ અને આંતરખેડ.","ભારે વરસાદ પછી પાણીનો નિકાલ."],"watch":["સુકારો: છોડ લીલા ને લીલા સુકાય.","વંધ્યત્વ (સ્ટરિલિટી મોઝેક)."]},{"m":[10,11,12],"s":"ફૂલ અને શીંગ","do":["ફૂલ પહેલાં જમીન સૂકી હોય તો પિયત.","પક્ષીઓ બેસી શકે તેવા ટેકા અને ફેરોમોન ટ્રેપ મૂકો."],"watch":["શીંગ કોરી ખાનાર લીલી ઈયળ.","શીંગ માખી."]},{"m":[1],"s":"કાપણી","h":true,"do":["આશરે 80% શીંગ બદામી થાય ત્યારે કાપણી; સૂકવીને ઝૂડો."],"watch":["હિમ."]}],"makai":[{"m":[6,7],"s":"વાવણી અને ઉગાવો","do":["વરસાદ થાય એટલે વાવણી; પાણીનો નિકાલ રાખો.","ખાલા પૂરો."],"watch":["લશ્કરી ઈયળ (ફોલ આર્મીવર્મ): ભૂંગળીમાં ભૂકા જેવી હગાર."]},{"m":[8],"s":"વૃદ્ધિ","do":["નીંદણ અને માટી ચઢાવવી.","ભૂંગળી રોજ તપાસો."],"watch":["લશ્કરી ઈયળ.","ગાભમારાની ઈયળ."]},{"m":[9],"s":"ફૂલ અને ડોડા","do":["નર-માદા ફૂલ વખતે પાણીની ખેંચ ઉત્પાદન ઘટાડે છે; વરસાદ ન હોય તો પિયત આપો."],"watch":["ડોડામાં ઈયળ."]},{"m":[10],"s":"કાપણી","h":true,"do":["ડોડાનાં પાન સુકાય અને દાણા કઠણ થાય ત્યારે કાપો; દાણા સારી રીતે સૂકવો."],"watch":["માવઠું."]},{"m":[11,12],"s":"શિયાળુ મકાઈ: વાવણી અને વૃદ્ધિ","do":["વાવણી પછી પિયત; નીંદણ.","ઠંડી રાત્રે ઠારની શક્યતા હોય તો સાંજે હળવું પિયત."],"watch":["લશ્કરી ઈયળ."]},{"m":[1,2],"s":"શિયાળુ મકાઈ: ડોડા અને કાપણી","h":true,"do":["ફૂલ અને દાણા ભરાતી વખતે પિયત.","દાણા કઠણ થાય ત્યારે કાપણી."],"watch":["હિમ."]}]};
let CROP=store.get('gw-crop')||'';
function cropRisk(key,k){const D3=[0,1,2].filter(i=>S.data[k].daily.time[i]!=null);
 const rh=Math.max(...D3.map(i=>g(k,'relative_humidity_2m_max',i)||0)),wetDays=D3.filter(i=>fogL(k,i)>=1||(g(k,'relative_humidity_2m_max',i)||0)>=90).length,
  rp=rainN(k,0,3).p,mm=rainN(k,0,3).mm,
  tn=Math.min(...D3.map(i=>g(k,'temperature_2m_min',i))),tx=Math.max(...D3.map(i=>g(k,'temperature_2m_max',i))),wn=Math.max(...D3.map(i=>g(k,'wind_speed_10m_max',i)||0)),
  m=new Date().getMonth()+1,lines=[];let lv=0;const add=(l,t)=>{lv=Math.max(lv,l);lines.push(t)};
 const frost=()=>{if(tn<=4)add(2,`તાપમાન ${Math.round(tn)}° સુધી જઈ શકે: હિમથી પાકને નુકસાનનું જોખમ. સાંજે હળવું પિયત હિમથી રક્ષણ આપે છે.`)};
 const rainNoIrr=()=>{if(rp>=40)add(1,`વરસાદની શક્યતા ${Math.round(rp)}%: પિયત અને કાપણી મુલતવી રાખો.`)};
 const humid=(l2,txt)=>{if(wetDays>=2)add(l2,txt);else if(wetDays===1)add(1,txt)};
 switch(key){
  case 'jiru':humid(2,'ઝાકળ અને ભેજ વધુ રહેશે: જીરુંમાં ચરમી (કાળિયો) અને ભૂકી છારા રોગ ઝડપથી ફેલાઈ શકે. ભેજવાળા દિવસોમાં પિયત ટાળો.');rainNoIrr();frost();break;
  case 'ghau':frost();if((m===2||m===3)&&tx>=33)add(2,`મહત્તમ તાપમાન ${Math.round(tx)}°: દાણા ભરાવાના સમયે ગરમીથી ઉત્પાદન ઘટી શકે. જરૂર પ્રમાણે હળવું પિયત આપો.`);
   if(wetDays>=2&&tn>=8&&tn<=20)add(1,'ઠંડું અને ભેજવાળું હવામાન: ગેરુ (રસ્ટ) રોગ પર નજર રાખો.');rainNoIrr();break;
  case 'rayado':if(wetDays>=1&&tn>=8&&tn<=20)add(wetDays>=2?2:1,'વાદળછાયું અને ભેજવાળું હવામાન: મોલો (એફિડ) અને સફેદ ગેરુ વધી શકે. છોડની ટોચ તપાસો.');frost();rainNoIrr();break;
  case 'chana':if(wetDays>=2)add(1,'ભેજવાળું, વાદળછાયું હવામાન: પોપટા કોરી ખાનાર ઇયળ (લીલી ઇયળ) સક્રિય થઈ શકે. છોડ તપાસો.');frost();rainNoIrr();break;
  case 'batata':if(wetDays>=2&&tn>=8&&tn<=20)add(2,'ઠંડું, ભેજ અને ઝાકળ: બટાટામાં પાછોતરો સુકારો (લેટ બ્લાઇટ) ઝડપથી ફેલાઈ શકે. પાન પર ડાઘ તપાસો.');frost();rainNoIrr();break;
  case 'keri':if([12,1,2,3].includes(m))humid(2,'મોર (ફૂલ)ના સમયે ભેજ અને ઝાકળ: ભૂકી છારો અને મધિયાનો ઉપદ્રવ વધી શકે.');if(wn>=30)add(1,`પવન ${Math.round(wn)} કિમી/કલાક: મોર અને નાની કેરી ખરી શકે.`);
   if([4,5].includes(m)&&tx>=40)add(1,`તાપમાન ${Math.round(tx)}°: ગરમીથી ફળ ખરી શકે; જરૂર પ્રમાણે પિયત આપો.`);break;
  case 'kapas':if(wetDays>=2&&rp>=40)add(1,'સતત ભેજ અને વરસાદ: ચૂસિયાં જીવાત અને જીંડવાનો સડો વધી શકે.');if(mm>=50)add(2,`3 દિવસમાં આશરે ${Math.round(mm)} મિમી વરસાદ: ખેતરમાં પાણી ભરાય નહીં તે માટે નિકાલ રાખો.`);
   if(rp<20&&tx>=36)add(1,'ગરમ અને સૂકું હવામાન: જમીનનો ભેજ જોઈને પિયત આપો.');break;
  case 'magfali':if(rh>=85&&tn>=20&&tx<=33&&wetDays>=2)add(1,'ભેજ અને ગરમ હવામાન: ટીક્કા (પાનનાં ટપકાં) રોગ પર નજર રાખો.');if(mm>=50)add(2,`આશરે ${Math.round(mm)} મિમી વરસાદ: પાણીનો નિકાલ રાખો.`);
   if(rp<20&&tx>=35)add(1,'સૂકું હવામાન: સૂયા બેસવા અને ડોડવા બંધાવાના સમયે પિયત જરૂરી.');rainNoIrr();break;
  case 'erando':if(wetDays>=2&&rp>=40)add(2,'સતત વરસાદ અને ભેજ: માળ (ગુચ્છા)માં ભૂખરો સડો (ગ્રે રોટ) થઈ શકે.');frost();break;
  case 'dangar':if(rh>=90&&tn>=20&&tn<=25)add(1,'ભેજવાળી રાત અને મધ્યમ તાપમાન: કરમોડી (બ્લાસ્ટ) રોગ પર નજર રાખો.');if(mm>=50)add(1,`આશરે ${Math.round(mm)} મિમી વરસાદ: ક્યારીમાં પાણીનું સ્તર જાળવો.`);break;
  case 'bajri':if(wetDays>=2&&rp>=40)add(1,'ભેજ અને વરસાદ: કુતુલ (ડાઉની મિલ્ડ્યુ) રોગ પર નજર રાખો.');if(rp<20&&tx>=38)add(1,'ગરમ અને સૂકું હવામાન: પિયતનું આયોજન કરો.');break;
  case 'variyali':humid(2,'ઝાકળ અને ભેજ વધુ રહેશે: વરિયાળીમાં ચરમી અને સુકારો ફેલાઈ શકે. ભેજવાળા દિવસોમાં પિયત ટાળો.');rainNoIrr();frost();break;
  case 'dhana':humid(2,'ભેજ અને ઝાકળ: ધાણામાં ભૂકી છારો રોગ વધી શકે. છોડ તપાસતા રહો.');rainNoIrr();frost();break;
  case 'dungli':if(wetDays>=2)add(1,'ભેજવાળું અને વાદળછાયું હવામાન: ડુંગળીમાં જાંબલી ધાબાંનો રોગ વધી શકે.');if(rp<20&&tx>=30)add(1,'ગરમ અને સૂકું હવામાન: થ્રિપ્સ (તડતડિયાં) વધી શકે. પાન તપાસો.');
   if([3,4].includes(m)&&rp>=40)add(2,`વરસાદની શક્યતા ${Math.round(rp)}%: કાઢેલી ડુંગળી ખુલ્લામાં ન રાખો, ઢાંકી દો.`);else rainNoIrr();frost();break;
  case 'sherdi':if(mm>=50)add(1,`આશરે ${Math.round(mm)} મિમી વરસાદ: ખેતરમાં પાણી ભરાય નહીં તે જુઓ.`);if(wn>=35)add(1,`પવન ${Math.round(wn)} કિમી/કલાક: ઊંચી શેરડી ઢળી શકે.`);
   if(rp<20&&tx>=36)add(1,'ગરમ અને સૂકું હવામાન: પિયતનો ગાળો ઘટાડો.');break;
  case 'kel':if(wn>=30)add(2,`પવન ${Math.round(wn)} કિમી/કલાક: કેળના થડ તૂટી કે ઢળી શકે; લૂમવાળા છોડને ટેકો આપો.`);if(tn<=8)add(1,`તાપમાન ${Math.round(tn)}° સુધી: ઠંડીથી પાન પીળાં પડી શકે અને લૂમનો વિકાસ ધીમો થાય.`);
   if(mm>=50)add(1,`આશરે ${Math.round(mm)} મિમી વરસાદ: પાણીનો નિકાલ રાખો.`);if(rp<20&&tx>=38)add(1,'ભારે ગરમી: પિયત નિયમિત રાખો.');break;
  case 'tamaku':frost();if(wetDays>=2&&tn<=20)add(1,'ભેજ અને ઠંડી: ધરુ અને પાનમાં રોગ પર નજર રાખો.');rainNoIrr();break;
  case 'tuver':if([11,12,1].includes(m)&&wetDays>=2)add(1,'ફૂલ-શીંગના સમયે ભેજવાળું હવામાન: શીંગ કોરી ખાનાર ઇયળ વધી શકે. છોડ તપાસો.');if(mm>=50)add(1,`આશરે ${Math.round(mm)} મિમી વરસાદ: ખેતરમાં પાણી ભરાય તો સુકારાનું જોખમ.`);frost();break;
  case 'makai':if(mm>=50)add(1,`આશરે ${Math.round(mm)} મિમી વરસાદ: પાણીનો નિકાલ રાખો.`);if(wn>=35)add(1,`પવન ${Math.round(wn)} કિમી/કલાક: છોડ ઢળી શકે.`);
   if(rp<20&&tx>=36)add(1,'ગરમ અને સૂકું હવામાન: ડોડા બેસવાના સમયે પિયત જરૂરી.');frost();break;
  case 'tal':if(rp>=40)add(2,`વરસાદની શક્યતા ${Math.round(rp)}%: પાકતા તલમાં નુકસાન થઈ શકે; કાપણી કરેલો પાક ઢાંકી રાખો.`);if(wetDays>=2)add(1,'ભેજવાળું હવામાન: પાનનાં ટપકાં અને સડા પર નજર રાખો.');break}
 if(!lines.length)lines.push('આગામી 3 દિવસ હવામાનથી આ પાકને ખાસ જોખમ દેખાતું નથી.');
 return{lv,lines}}
function cropPanel(){const gu=L==='gu',m=new Date().getMonth()+1,season=CROPS.filter(c=>c[3].includes(m)),dk=(DCROPS[D[sel].slug]||'').split(' ');
 const main=dk.map(k=>season.find(c=>c[0]===k)).filter(Boolean),mine=main.length?main:season,rest=season.filter(c=>!mine.includes(c));
 if(!season.some(c=>c[0]===CROP)||(!CROPMORE&&!mine.some(c=>c[0]===CROP)))CROP=mine[0][0];
 const more=CROPMORE||!mine.some(c=>c[0]===CROP),list=more?mine.concat(rest):mine;
 const c=CROPS.find(x=>x[0]===CROP),r=cropRisk(CROP,sel);
 const LVN=gu?['જોખમ ઓછું','જોખમ મધ્યમ','જોખમ વધુ']:['Low risk','Medium risk','High risk'],col=['var(--s0)','var(--s1)','var(--s2)'];
 const st=(GD[CROP]||[]).find(x=>x.m.includes(m));
 const mk=dk.includes('keri')&&[12,1,2,3,4,5].includes(m)?cropRisk('keri',sel):null,mal=mk&&mk.lv>=1?`<p style="margin:6px 0 10px;padding:8px 10px;border-radius:10px;background:${mk.lv>1?'#f6c3b0':'#f8e3a6'};font-size:15px">🥭 <b>${gu?'આંબાવાડિયા એલર્ટ':'Mango orchard alert'}:</b> ${esc(mk.lines[0])} <a href="/bagayat/#keri">${gu?'બાગાયત ›':'Horticulture ›'}</a></p>`:'';
 return `<div class="pnl" style="grid-column:1/-1"><h3>🌾 ${gu?'પાક મુજબ સલાહ':'Advice by crop'} <span class="mut" style="font-weight:500;font-size:14px">· ${gu?'આગામી 3 દિવસ':'next 3 days'} · ${esc(nm(sel))}</span></h3>${mal}
 <div class="chips" style="margin:8px 0 12px">${list.map(x=>`<button type="button" class="chip${x[0]===CROP?' on':''}" data-crop="${x[0]}" aria-pressed="${x[0]===CROP}">${esc(gu?x[1]:x[2])}</button>`).join('')}${rest.length&&main.length?`<button type="button" class="chip" data-crop="${more?'-less':'-more'}">${more?(gu?'− ઓછા પાક':'− Fewer'):(gu?'+ બીજા પાક':'+ Other crops')}</button>`:''}</div>
 <div class="cp1" style="--rc:${['#2e9e5b','#e0a800','#d4553a'][r.lv]}">
  <div class="cp1h"><div><b>${esc(gu?c[1]:c[2])}</b>${st?`<small>🌱 ${esc(st.s)}</small>`:''}</div><span class="rl">${LVN[r.lv]}</span></div>
  <p><b>🌦️ ${gu?'હવામાન':'Weather'}:</b> ${r.lines.map(x=>esc(x)).join(' ')}</p>
  ${st?`<p class="cp1t">✅ ${gu?'અત્યારે શું કરવું':'What to do now'}</p><ul>${st.do.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>
  <p class="cp1t">🔍 ${gu?'ખેતરમાં શું તપાસવું':'What to check'}</p><ul>${st.watch.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:''}
 </div>
 <a class="cpa" href="/crop-advice/${D[sel].slug}/">🌾 ${gu?'બધા પાકની સલાહ એક સાથે જુઓ →':'See advice for all crops →'}</a>
 <p class="mut" style="margin:0;font-size:14px">⚠️ ${gu?'આ ફક્ત હવામાન આધારિત જાણકારી છે. કોઈ પણ દવા, ખાતર કે પગલું લેતાં પહેલાં કૃષિ વૈજ્ઞાનિક, નજીકના કૃષિ વિજ્ઞાન કેન્દ્ર (KVK) કે IMD ની કૃષિ-હવામાન સલાહ જરૂર લો.':'This is weather-based information only. Before using any pesticide, fertiliser or other measure, consult an agricultural scientist, your nearest Krishi Vigyan Kendra (KVK) or IMD agromet advice.'}</p></div>`}


//@pashu{
// ---- Animal husbandry (પશુપાલન): weather -> livestock comfort and care -------------------------------
// Heat: Temperature-Humidity Index (THI) used for dairy animals: under 72 no stress, 72-79 mild,
// 80-89 moderate, 90+ severe. Buffaloes feel heat earlier than cows. Cold: same limits as the site's
// cold warnings (10°, 4°, 2°). Prevention and comfort only: no medicines or doses.
const PLV=['અનુકૂળ','ઓછું જોખમ','મધ્યમ જોખમ','વધુ જોખમ'],PCOL=['#2a7440','#f5cf3a','#f39233','#e0483c'];
function thiOf(t,rh){return (1.8*t+32)-(0.55-0.0055*rh)*(1.8*t-26)}
function pashuDay(k,i){const G=f=>g(k,f,i),tx=G('temperature_2m_max'),tn=G('temperature_2m_min'),rl=G('relative_humidity_2m_min')??40,rh=G('relative_humidity_2m_max')??70,
  rp=rainD(k,i).p,mm=rainD(k,i).mm,w=G('wind_speed_10m_max')||0;
 const thi=Math.round(thiOf(tx,rl)),heat=Math.round(tx)<30?0:thi>=90?3:thi>=80?2:thi>=72?1:0,cool=Math.round(tn)<16,cold=tn<=2?3:tn<=4?2:tn<=10?1:0,
  thunder=(G('weather_code')||0)>=95&&rp>=30,damp=rp>=60||mm>=10?2:rp>=40||mm>=2.5?1:0,muggy=rh>=90&&tn>=20,dew=rh>=90&&tn<18,wind=w>=40?2:w>=30?1:0;
 const lv=Math.max(heat,cold,damp,wind,muggy?1:0),todo=[],avoid=[];
 if(!heat&&cool&&!cold){todo.push('દિવસે પશુઓને તડકામાં ખુલ્લામાં રાખી શકાય; રાત્રે વાછરડાં અને દૂધાળ પશુઓને ઠંડા પવનથી બચાવવા કોઢમાં પડદા રાખો.','પીવા માટે ચોખ્ખું પાણી પૂરતું રાખો.')}
 if(heat>=1){todo.push('બપોરે 12 થી 4 પશુઓને છાંયડામાં રાખો, અને ચોખ્ખું, ઠંડું પાણી પૂરતું રાખો.');avoid.push('બપોરના તાપમાં ચરાવવા કે કામે લઈ જવાનું ટાળો.')}
 if(heat>=2){todo.push('ગાય-ભેંસને દિવસમાં બે વાર નવડાવો કે શરીર પર પાણી છાંટો; ભેંસને ગરમી ગાય કરતાં વહેલી લાગે છે.','દાણ અને લીલો ચારો સવારે વહેલા અને સાંજે આપો.');avoid.push('બંધ, હવા વગરના વાડામાં ન બાંધો, અને બપોરે ભારે દાણ ન આપો.')}
 if(heat>=3)todo.push('કોઢનાં પતરાં પર ઘાસ કે ભીના કોથળા પાથરો; પંખો કે ફુવારો હોય તો વાપરો.');
 if(cold>=1){todo.push('વાછરડાં, ગાભણ અને નબળાં પશુઓને રાત્રે બંધ, પવન ન લાગે તેવી જગ્યાએ રાખો.','નીચે સૂકું ઘાસ કે પરાળ પાથરો.');avoid.push('ભીની કે ઠંડી જમીન પર સૂવા ન દો.')}
 if(cold>=2){todo.push('કોઢની ખુલ્લી બાજુ રાત્રે કંતાન કે તાડપત્રીના પડદા રાખો; ઉપરથી થોડી હવા આવવા દો.');avoid.push('વહેલી સવારે નવડાવવાનું અને બહુ ઠંડું પાણી પીવડાવવાનું ટાળો; તડકો આવે પછી પાણી આપો.')}
 if(cold>=3)todo.push('નવજાત વાછરડાંને રાત્રે કોથળો કે ધાબળો ઓઢાડો.');
 if(dew&&!cold)todo.push('વહેલી સવારે ઝાકળથી પથારી ભીની થાય છે; સવારે સૂકું ઘાસ બદલો.');
 if(damp>=1){todo.push('સૂકો ચારો ઢાંકીને જમીનથી ઊંચો, કોરી જગ્યાએ રાખો.');avoid.push('ભીનો કે ફૂગ લાગેલો ચારો ન ખવડાવો.')}
 if(damp>=2)todo.push('વાડામાં પાણી ન ભરાય તે માટે નિકાલ કરો; દોહન પછી આંચળ સાફ અને કોરાં રાખો.');
 if(muggy)todo.push('ગરમ અને ભેજવાળું હવામાન: ઇતરડી અને માખી વધે છે; પશુઓ અને વાડો રોજ તપાસો.');
 if(thunder){todo.push('વીજળી સાથે વરસાદની શક્યતા: પશુઓને કોઢમાં રાખો.');avoid.push('વીજળી વખતે પશુઓને ઝાડ નીચે કે વીજળીના થાંભલા પાસે ન બાંધો.')}
 if(wind>=1){todo.push('કોઢનાં પતરાં અને છાપરું બરાબર બાંધી રાખો.');avoid.push('ઝાડ કે નબળી દીવાલ પાસે પશુઓ બાંધવાનું ટાળો.')}
 if(!todo.length)todo.push('રોજની જેમ ચોખ્ખું પાણી, સમયસર ચારો અને સાફ કોઢ રાખો.');
 const main=[[heat,'ગરમીનો તણાવ','🌡️'],[cold,'ઠંડીનું જોખમ (ખાસ કરીને વાછરડાં માટે)','❄️'],[damp,'ભેજ અને વરસાદથી ચારો બગડવાનું જોખમ','💧'],[wind,'જોરદાર પવન','💨']].sort((a,b)=>b[0]-a[0])[0];
 return{thi,heat,cold,cool,thunder,damp,wind,muggy,lv,todo:todo.slice(0,5),avoid:avoid.slice(0,3),what:main[0]?main[1]:'',ico:main[0]?main[2]:'✅',tx,tn}}
const PDAY=['દિવસે હવામાન અનુકૂળ','બપોરે થોડી ગરમી','બપોરે ગરમીનો તણાવ','ભારે ગરમી'];
function pashuTag(p){const a=[PDAY[p.heat]];
 if(p.cold)a.push(['','રાત્રે ઠંડી','રાત્રે ભારે ઠંડી','કડકડતી ઠંડી'][p.cold]);else if(p.cool)a.push('રાત્રે ઠંડીની સાવચેતી');
 if(p.thunder)a.push('વીજળીની સાવચેતી');if(p.damp)a.push('ભેજ: ચારો સાચવો');if(p.wind)a.push('જોરદાર પવન');return a.join(' · ')}
// Effect of today's weather on milk (yield, fat-SNF, keeping quality). Plain words, no numbers.
function pashuMilk(p){let m=p.heat>=3?'ભારે ગરમીમાં પશુ ઓછું ખાય છે, એટલે દૂધ અને ફેટ-SNF સ્પષ્ટ ઘટી શકે છે. દાણ અને ચારો સવાર-સાંજ આપો, પાણી વધારે રાખો.'
 :p.heat==2?'ગરમીમાં પશુ ઓછું ખાય છે, એટલે દૂધ અને SNF ઘટી શકે છે. દાણ સવાર-સાંજ આપો અને પાણી પૂરતું રાખો.'
 :p.heat==1?'બપોરની ગરમીથી દૂધમાં થોડો ઘટાડો થઈ શકે; પાણી અને છાંયડો પૂરતો રાખો.'
 :p.cold>=2?'ઠંડીમાં પશુની શક્તિ શરીર ગરમ રાખવામાં વપરાય છે, એટલે દૂધ થોડું ઘટી શકે. સૂકો ચારો અને ખોરાક પૂરતો આપો.'
 :p.cold==1?'રાતની ઠંડીથી દૂધ પર ખાસ અસર નહીં પડે, પણ ખોરાક પૂરતો રાખો.'
 :'હવામાન દૂધ ઉત્પાદન માટે અનુકૂળ છે; દૂધ પર ખાસ અસર નહીં પડે.';
 if(p.damp||p.muggy)m+=' ભેજમાં આઉનો સોજો અને દૂધ ખાટું થવાનું જોખમ વધે છે; દોહન સાફ રાખો અને દૂધ તરત મંડળીએ પહોંચાડો.';return m}
function pashuMilkShort(p){return p.heat>=2?'દૂધ ઘટી શકે':p.heat==1?'દૂધમાં થોડો ઘટાડો શક્ય':p.cold>=2?'દૂધ થોડું ઘટી શકે':p.damp||p.muggy?'દૂધ ખાટું થવાનું જોખમ':'દૂધ પર ખાસ અસર નહીં'}
function pashuShort(p){return p.cold?['','રાત્રે ઠંડી','ભારે ઠંડી','કડકડતી ઠંડી'][p.cold]:p.heat?['','થોડી ગરમી','ગરમી','ભારે ગરમી'][p.heat]:p.damp?'ભેજ':p.wind?'પવન':p.cool?'રાત્રે ઠંડક':'અનુકૂળ'}
function pashuHead(k,i,spk){const p=pashuDay(k,i),W=i?'આવતીકાલે':'આજે',dg=spk?' ડિગ્રી':'°',tx=Math.round(p.tx),tn=Math.round(p.tn);
 let t=`${W} ${D[k].gu}માં દિવસનું તાપમાન આશરે ${tx}${dg} અને રાત્રે ${tn}${dg} રહેશે. `;
 t+=['દિવસે પશુઓને ગરમીની કોઈ તકલીફ નહીં પડે','બપોરે પશુઓને થોડી ગરમી લાગશે','બપોરે ગરમી પશુઓ પર અસર કરશે, દૂધ ઘટી શકે છે','ભારે ગરમીથી પશુઓ માટે જોખમી દિવસ છે'][p.heat];
 t+=p.cold?(p.heat?', અને ':', પરંતુ ')+['','રાત્રે ઠંડી રહેશે; વાછરડાંને ખાસ સાચવો','રાત્રે ભારે ઠંડી પડશે; વાછરડાં અને નબળાં પશુઓને જોખમ છે','રાત્રે કડકડતી ઠંડી પડશે; નાનાં વાછરડાંને વધુ જોખમ છે'][p.cold]+'. ':p.cool?(p.heat?', અને રાત્રે ઠંડક રહેશે. ':', પરંતુ રાત્રે ઠંડી લાગવાની શક્યતા છે. '):'. ';
 if(p.damp)t+=p.damp>1?'વરસાદની સારી શક્યતા છે, એટલે ચારો ભીનો ન થાય તે જુઓ. ':'વરસાદની થોડી શક્યતા છે. ';
 if(p.thunder)t+='વીજળી થઈ શકે છે. ';if(p.wind)t+='પવન જોરદાર રહેશે. ';
 return t+p.todo[0]}
function pashuSay(k,i){const p=pashuDay(k,i);return `${D[k].gu} જિલ્લામાં પશુપાલકો માટે ${i?'આવતીકાલની':'આજની'} સલાહ. ${pashuHead(k,i,1)} `+
 'દૂધ પર અસર: '+pashuMilk(p)+' '+(p.todo.length>1?'શું કરવું: '+p.todo.slice(1).join(' ')+' ':'')+(p.avoid.length?'શું ટાળવું: '+p.avoid.join(' ')+' ':'')+
 'પશુ બીમાર લાગે તો તરત એક નવ છ બે, એટલે કે 1962 પર મફત ફોન કરો, કે નજીકના પશુ ચિકિત્સકની સલાહ લો.'}
// Speak any Gujarati text with the phone's own voice.
const SPK='<svg class="spk" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M3 9.5h4l5.5-4.5v14L7 14.5H3z" fill="currentColor"/><path class="w1" d="M16 9a4.2 4.2 0 0 1 0 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path class="w2" d="M18.8 6.2a8 8 0 0 1 0 11.6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';
const BUFI=n=>`<img src="/icons/buffalo-96.png" alt="" width="${n}" height="${n}" style="vertical-align:-${Math.round(n/4)}px;margin-right:2px">`;
let pTok=0;const pVoice=()=>'speechSynthesis' in window&&speechSynthesis.getVoices().find(v=>/^gu/i.test(v.lang));
function pSpeak(text,btn,lab){if(!('speechSynthesis' in window))return;const me=++pTok;if(btn&&btn.dataset.on==='1'){speechSynthesis.cancel();btn.dataset.on='';btn.innerHTML=lab;return}
 document.querySelectorAll('[data-on="1"]').forEach(b=>{b.dataset.on='';if(b.dataset.lab)b.innerHTML=b.dataset.lab});speechSynthesis.cancel();
 const v=pVoice();if(!v){if(btn){btn.textContent='આ ફોનમાં ગુજરાતી અવાજ નથી: Settings → Text-to-speech → Google → ગુજરાતી ડાઉનલોડ કરો'}return}
 const u=new SpeechSynthesisUtterance(text);u.voice=v;u.lang=v.lang;u.rate=.9;if(btn){btn.dataset.on='1';btn.dataset.lab=lab;btn.innerHTML=SPK+' રોકો'}
 u.onend=u.onerror=()=>{if(me===pTok&&btn){btn.dataset.on='';btn.innerHTML=lab}};speechSynthesis.speak(u)}
//@pashu}
function pashuPanel(){const gu=L==='gu',k=sel,n=Math.min(3,S.data[k].daily.time.length),i0=sayDay(),p=pashuDay(k,i0);
 const days=[...Array(n).keys()].map(i=>{const q=pashuDay(k,i);return `<div style="flex:1;min-width:90px;border-radius:12px;padding:8px 10px;background:${PCOL[q.lv]};color:${ink(PCOL[q.lv])}"><b style="font-size:14px">${i===0?'આજે':i===1?'આવતીકાલે':esc(dlab(S.data[0].daily.time[i]))}</b><div style="font-size:20px">${q.ico}</div><div style="font-size:14px">${esc(pashuShort(q))}</div></div>`}).join('');
 const li=a=>a.map(x=>`<li>${esc(x)}</li>`).join('');
 return `<div class="pnl" style="margin-top:16px"><h3 style="margin:0 0 8px">${BUFI(28)} ${gu?'તમારા પશુ માટે સલાહ':'Advice for your animals'} <span class="mut" style="font-weight:500;font-size:15px">· ${esc(nm(k))}</span></h3>
 <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px">${days}</div>
 <p style="margin:0 0 4px;font-weight:700;font-size:17px">${p.lv?'🟡':'🟢'} ${esc(pashuTag(p))}</p>
 <p class="dsum" style="margin:0 0 8px">${esc(pashuHead(k,i0))}</p>
 <p style="margin:0 0 8px;font-size:16px;background:#fff8e6;border-radius:10px;padding:8px 12px">🥛 <b>દૂધ પર અસર:</b> ${esc(pashuMilk(p))}</p>
 <button type="button" class="play spk-a" data-psay="1" style="margin:4px 0 8px;display:inline-flex;align-items:center;gap:6px">${SPK} ${gu?'પશુપાલન સલાહ સાંભળો':'Listen (Gujarati)'}</button>
 ${p.todo.length>1?`<h4 style="margin:8px 0 2px;font-size:16px">✅ ${gu?'શું કરવું':'Do'}</h4><ul style="margin:0 0 6px;padding-left:20px;font-size:16px">${li(p.todo.slice(1))}</ul>`:''}
 ${p.avoid.length?`<h4 style="margin:8px 0 2px;font-size:16px">⛔ ${gu?'શું ટાળવું':'Avoid'}</h4><ul style="margin:0 0 6px;padding-left:20px;font-size:16px">${li(p.avoid)}</ul>`:''}
 <p style="margin:10px 0 8px"><a href="/pashupalan/${D[k].slug}/" style="display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border-radius:999px;background:#e3efc9;color:#174d2a;font-weight:700;font-size:15px;text-decoration:none;border:1px solid #b9d39a;box-shadow:0 2px 0 #b9d39a">${BUFI(22)} ${gu?'પશુપાલનની પૂરી માહિતી':'Full livestock guide'} ›</a></p>
 <p class="mut" style="margin:0;font-size:14px">🩺 ${gu?'આ ફક્ત હવામાન આધારિત સંભાળની સલાહ છે. પશુ બીમાર લાગે તો 1962 (મફત પશુ હેલ્પલાઇન) પર ફોન કરો કે પશુ ચિકિત્સકની સલાહ લો.':'Weather-based care only. For a sick animal call 1962 (free animal helpline) or a vet.'}</p></div>`}

//@panch{
// ---- Panchang helpers: data/panchang.json is computed daily by scripts/panchang.py -----------------
const CHG=['ઉદ્વેગ','ચલ','લાભ','અમૃત','કાળ','શુભ','રોગ'],CHQ={'ઉદ્વેગ':0,'ચલ':1,'લાભ':2,'અમૃત':2,'કાળ':0,'શુભ':2,'રોગ':0};
const CHD=[0,3,6,2,5,1,4],CHN=[5,1,4,0,3,6,2];// start index by JS weekday (0=Sun): day [ઉદ્વેગ..] and night
const RAHU=[7,1,6,4,5,3,2];// Rahu kaal: which eighth of the day, by JS weekday
const istNow=()=>new Date(Date.now()+(330+new Date().getTimezoneOffset())*6e4);
/* ONE "now" for the top block and the today box: the model's current values, or this hour's forecast when those are more than 75 minutes old */
function nowC(k){const x=S.data[k],c=x.current||{},h=H[D[k].slug];let cc=Object.assign({},c),tm=(c.time||'').slice(11,16),est=false;
 const nw=istNow(),cur=c.time?new Date(c.time+':00'):null,age=cur?(nw-cur)/6e4:1e9;
 if(h&&h.time){const key=ymd(nw)+'T'+String(nw.getHours()).padStart(2,'0')+':00',i=h.time.indexOf(key);
  if(i>=0){if(age>75){['temperature_2m','apparent_temperature','weather_code','relative_humidity_2m','wind_speed_10m','wind_direction_10m','wind_gusts_10m','visibility','is_day'].forEach(f=>{if(h[f]&&h[f][i]!=null)cc[f]=h[f][i]});tm=key.slice(11,16);est=true}
   if(h.uv_index)cc.uv_now=h.uv_index[i];if(h.is_day&&cc.is_day==null)cc.is_day=h.is_day[i]}}
 return{c:cc,tm,est}}
const ymd=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
function pToday(P){if(!P||!P.days)return null;const t=ymd(istNow());return P.days.find(x=>x.date===t)||null}
const pT=s=>{const [d,t]=s.split('T'),[h,m]=t.split(':').map(Number);return{d,h,m,min:h*60+m}};
function gTime(s,base){const x=pT(s),h=x.h,p=h<4?'રાત્રે':h<12?'સવારે':h<16?'બપોરે':h<19?'સાંજે':'રાત્રે',h12=((h+11)%12)+1;
 return `${base&&x.d>base?'આવતીકાલે ':''}${p} ${h12}:${String(x.m).padStart(2,'0')}`}
function pLine(x){return `${x.month}${x.adhik?' (અધિક)':''} ${x.paksha} ${x.tithi}`}
/* today's special marks from data/panchang.json: festival or big tithi, Panchak, Kamurta, Holashtak.
   Each: [icon, short text for the home card, full sentence for the panchang page] */
const GM=['જાન્યુ','ફેબ્રુ','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઑગસ્ટ','સપ્ટે','ઑક્ટો','નવે','ડિસે'],pd2=s=>{const [y,m,d]=s.slice(0,10).split('-').map(Number);return d+' '+GM[m-1]};
function pMarks(P,x){const out=[],now=istNow(),nowS=ymd(now)+'T'+String(now.getHours()).padStart(2,'0')+':'+String(now.getMinutes()).padStart(2,'0'),t=x.date;
 if(x.special&&x.special.length)out.push(['🎉',x.special.join(', '),`આજે ${x.special.join(', ')}.`]);
 const pk=(P.panchak||[]).find(p=>p[1]&&p[1]>nowS&&p[0]<=t+'T23:59');
 if(pk){if(pk[0]<=nowS)out.push(['⚠️','પંચક ચાલુ',`પંચક ચાલુ છે, ${pd2(pk[1])} ${gTime(pk[1])} સુધી. પરંપરા મુજબ આ સમયમાં કેટલાંક કામ (જેમ કે લાકડું ભેગું કરવું, ખાટલો ભરવો, દક્ષિણ દિશાની યાત્રા) ટાળવામાં આવે છે.`]);
  else out.push(['⚠️','આજે પંચક શરૂ',`આજે ${gTime(pk[0])}થી પંચક શરૂ થાય છે, ${pd2(pk[1])} ${gTime(pk[1])} સુધી.`])}
 const km=(P.kamurta||[]).find(k=>k[0]<=t&&(!k[1]||t<k[1]));
 if(km)out.push(['🚫','કમુરતાં',`કમુરતાં ચાલુ છે (સૂર્ય ${km[2]} રાશિમાં): ${pd2(km[0])} થી ${km[1]?pd2(km[1]):''}${km[2]==='ધન'?' (ઉત્તરાયણ)':''} સુધી. પરંપરા મુજબ આ સમયમાં લગ્ન, ગૃહપ્રવેશ જેવાં શુભ કાર્યો ટાળવામાં આવે છે.`]);
 const ho=(P.holashtak||[]).find(h=>h[0]<=t&&t<=h[1]);
 if(ho)out.push(['🔥','હોળાષ્ટક',`હોળાષ્ટક ચાલુ છે: ${pd2(ho[0])} થી હોળી (${pd2(ho[1])}) સુધી. પરંપરા મુજબ આ આઠ દિવસમાં શુભ કાર્યો ટાળવામાં આવે છે.`]);
 return out}
/* coming up: next Panchak, Kamurta and Holashtak that have not started yet */
function pNext(P,x){const t=x.date,o=[],pk=(P.panchak||[]).find(p=>p[0].slice(0,10)>t),km=(P.kamurta||[]).find(k=>k[0]>t),ho=(P.holashtak||[]).find(h=>h[0]>t);
 if(pk)o.push(`⚠️ આગામી પંચક: ${pd2(pk[0])} ${gTime(pk[0])} થી ${pd2(pk[1])} ${gTime(pk[1])} સુધી`);
 if(km)o.push(`🚫 આગામી કમુરતાં: ${pd2(km[0])} થી ${km[1]?pd2(km[1]):''} સુધી`);
 if(ho)o.push(`🔥 હોળાષ્ટક: ${pd2(ho[0])} થી હોળી (${pd2(ho[1])}) સુધી`);
 return o}
function chogs(sr,ss,nsr,wd){const seg=(a,b,st,stp)=>{const L=(b-a)/8;return [...Array(8).keys()].map(i=>{const n=CHG[(st+stp*i+70)%7];return{n,a:a+L*i,b:a+L*(i+1),q:CHQ[n]}})};
 return{day:seg(sr,ss,CHD[wd],1),night:seg(ss,nsr,CHN[wd],-2)}}
function rahu(sr,ss,wd){const L=(ss-sr)/8;return[sr+L*RAHU[wd],sr+L*(RAHU[wd]+1)]}
// Before sunrise the running night is the previous day's night (previous weekday).
function nightList(T,wd,nm){return nm<T.sr?chogs(T.sr-1440,T.ss-1440,T.sr,(wd+6)%7).night:chogs(T.sr,T.ss,T.nsr,wd).night}
function curChog(T,wd,nm){return[...chogs(T.sr,T.ss,T.nsr,wd).day,...nightList(T,wd,nm)].find(z=>nm>=z.a&&nm<z.b)}
const mm2=m=>{m=((Math.round(m)%1440)+1440)%1440;const h=Math.floor(m/60),mi=m%60,h12=((h+11)%12)+1;return `${h12}:${String(mi).padStart(2,'0')}`};
const isoMin=s=>pT(s).min;
//@panch}

// ---- Irrigation need (પિયત): evaporation (ET0) + coming rain + soil moisture + frost/wind ---------------
const IRL=['પિયત રોકો','પિયતની જરૂર ઓછી','પિયતની જરૂર મધ્યમ','પિયતની જરૂર વધુ'],IRC=['#3f7fd0','#2a7440','#f5cf3a','#f39233'];
function irr(k,i){const G=f=>g(k,f,i),G1=f=>g(k,f,i+1),et=G('et0_fao_evapotranspiration')||0,tx=G('temperature_2m_max'),tn=G('temperature_2m_min'),w=G('wind_gusts_10m_max')||0;
 const r0=rainD(k,i).mm,r1=S.data[k].daily.time[i+1]!=null?rainD(k,i+1).mm:0,p0=rainD(k,i).p,p1=S.data[k].daily.time[i+1]!=null?rainD(k,i+1).p:0;
 const h=i===0&&typeof H!=='undefined'&&H[D[k].slug],sm=h&&h.soil_moisture_3_to_9cm?h.soil_moisture_3_to_9cm.slice(0,24).reduce((a,b)=>a+(b||0),0)/24:null;
 const p30=(S.data[k].past30||{}).rain_mm||0;let lv,why;
 if((r0>=5&&p0>=50)||(r1>=8&&p1>=60)){lv=0;why=r0>=5?'આજે વરસાદની શક્યતા છે, એટલે પિયત ન કરો.':'આવતીકાલે વરસાદની શક્યતા છે; પિયત એક દિવસ રાહ જોઈ શકે.'}
 else if((sm!=null&&sm>0.32)||et<3||(p30>=60&&et<4.5)){lv=1;why=sm!=null&&sm>0.32?'જમીનમાં હજી ભેજ છે, અને પાણી ધીમું ઊડશે. પિયત ઉતાવળે ન કરો.':'આજે ખેતરમાંથી પાણી ધીમું ઊડશે; જમીનનો ભેજ લાંબો ટકશે.'}
 else if(et<5&&!(sm!=null&&sm<0.12)){lv=2;why='આજે ખેતરમાંથી પાણી સામાન્ય ઝડપે ઊડશે. પાકના સમયપત્રક પ્રમાણે પિયત કરો.'}
 else{lv=3;why=et>=7?'આજે ગરમી અને પવનથી ખેતરમાંથી પાણી ખૂબ ઝડપથી ઊડશે. પિયત મોડું ન કરો.':'આજે ખેતરમાંથી પાણી ઝડપથી ઊડશે, જમીન જલદી સુકાશે. પિયત સમયસર કરો.'}
 const tips=[];
 if(tn<=4&&lv)tips.push('હિમની શક્યતા: સાંજે હળવું પિયત આપવાથી પાક હિમથી બચે છે.');
 if(lv&&tx>=35)tips.push('પિયત સવારે વહેલા કે સાંજે કરો; બપોરે પાણી વધુ ઊડી જાય છે.');
 if(lv&&w>=30)tips.push('પવનના આંચકા વધુ છે: સ્પ્રિંકલર ટાળો, ધોરિયા કે ટપકથી પાણી આપો.');
 return{lv,why,tips,lab:IRL[lv]}}
function irrPanel(extra){const gu=L==='gu',k=sel,i0=sayDay(),n=Math.min(3,S.data[k].daily.time.length),p=irr(k,i0);
 const days=[...Array(n).keys()].map(i=>{const q=irr(k,i);return `<div style="flex:1;min-width:90px;border-radius:12px;padding:8px 10px;background:${IRC[q.lv]};color:${ink(IRC[q.lv])}"><b style="font-size:14px">${i===0?'આજે':i===1?'આવતીકાલે':esc(dlab(S.data[0].daily.time[i]))}</b><div style="font-size:20px">💧</div><div style="font-size:14px">${esc(q.lab.replace('પિયતની જરૂર ',''))}</div></div>`}).join('');
 return `<div class="pnl" style="margin-top:16px"><h3 style="margin:0 0 8px">💧 ${gu?'આજે પિયતની જરૂર':'Irrigation today'}</h3>
 <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px">${days}</div>
 <p style="margin:0 0 4px;font-weight:700;font-size:18px">💧 ${esc(p.lab)}</p><p style="margin:0 0 6px;font-size:16px">${esc(p.why)}</p>
 ${p.tips.length?`<ul style="margin:0 0 6px;padding-left:20px;font-size:16px">${p.tips.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:''}
 ${extra||''}
 <p class="mut" style="margin:0;font-size:14px">${gu?'આ સામાન્ય માર્ગદર્શન છે: પાકની અવસ્થા અને ખેતરની જમીન જોઈને પિયતનો નિર્ણય કરો.':'General guide: decide by crop stage and your field soil.'}</p></div>`}
function renderFarm(){try{renderPstrip();markDist();renderGov();renderKS()}catch(e){}{const cb=$('cropBtn');if(cb){cb.href='/crop-advice/'+D[sel].slug+'/';cb.innerHTML='<img class="gwi" src="/icons/m/crop.webp" alt="" width="30" height="30">'+(L==='gu'?'પાક સલાહ':'Crop advice')}const pb=$('pashuBtn');if(pb){pb.href='/pashupalan/'+D[sel].slug+'/';pb.innerHTML='<img class="gwi" src="/icons/m/pashu.webp" alt="" width="30" height="30">'+(L==='gu'?'પશુપાલન':'Livestock')}for(const nb of [$('panchBtn'),$('panchTop')]){if(nb){nb.href='/panchang/'+D[sel].slug+'/';if(nb.id==='panchBtn')nb.innerHTML='<img class="gwi" src="/icons/m/panchang.webp" alt="" width="30" height="30">'+(L==='gu'?'પંચાંગ':'Panchang');else nb.textContent=L==='gu'?'📅 આજનું પંચાંગ':'📅 Panchang'}}}{const ab=$('appTop');if(ab)ab.textContent=L==='gu'?'📲 એપ ઇન્સ્ટોલ':'📲 Install app'}$('fmTitle').textContent=t('fmT')(nm(sel));const b=$('farmBody');
 if(MODE!=='farm'){b.innerHTML=`<div class="teaser"><p style="margin:0;max-width:62ch">${esc(t('fmTeaser'))}</p><button type="button" class="chip" data-mode="farm" style="background:var(--band);color:#fff;border-color:var(--band)">${esc(t('fmOpen'))}</button></div>`;return}
 const h=H[D[sel].slug];if(!h||!S){b.innerHTML=`<div class="empty">${esc(t('load'))}</div>`;return}
 const s0=hStart(h),n=Math.max(0,Math.min(24,h.time.length-s0)),sp=[...Array(n).keys()].map(i=>sprayAt(h,s0+i)),w=bestWindow(h),today=istH().slice(0,10),wEnd=w&&hm(h.time[Math.min(h.time.length-1,w.b+1)]),wTxt=!w?t('spNone'):h.time[w.a].slice(0,10)===today?t('spBest')(hm(h.time[w.a]),wEnd):t('spLater')(hm(h.time[w.a]),wEnd);
 const spSev=[0,1,3];
 const spray=`<div class="pnl"><h3>${esc(t('spT'))}</h3><div class="big">${esc(wTxt)}</div>
  <div class="spray">${sp.map((s,i)=>`<i class="sev${spSev[s]}" title="${esc(hm(h.time[s0+i])+' · '+T[L].sp[s]+' · '+r0(h.wind_speed_10m[s0+i])+' km/h')}"></i>`).join('')}</div>
  <div class="sprayT">${[0,3,6,9,12,15,18,21].map(i=>`<span>${i<n?esc(hm(h.time[i])):''}</span>`).join('')}</div>
  <div class="legend">${T[L].sp.map((s,i)=>`<span><i style="background:${sevCol[spSev[i]]}"></i>${esc(s)}</span>`).join('')}</div>
  <p class="mut" style="font-size:14px;margin:8px 0 0">${L==='gu'?'હમણાં પવન':'Wind now'}: ${r0(h.wind_speed_10m[s0])} km/h ${esc(dirTxt(h.wind_direction_10m[s0]))} · ${L==='gu'?'પવનના આંચકા':'Gusts'} ${r0(h.wind_gusts_10m[s0])} km/h · ${L==='gu'?'ઝાકળ બિંદુ':'Dew point'} ${r0(h.dew_point_2m[s0])}°</p></div>`;
 const smKeys=['soil_moisture_0_to_1cm','soil_moisture_3_to_9cm','soil_moisture_9_to_27cm'],stKeys=['soil_temperature_0cm','soil_temperature_6cm','soil_temperature_18cm'];
 const smv=smKeys.map(k=>avg(h[k],24)),stv=stKeys.map(k=>avg(h[k],24));
 const smLv=v=>v==null?1:v<0.12?0:v>0.35?2:1,smSev=[2,0,1];const gl=v=>v==null?1:v<15?0:v>25?2:1,gSev=[1,0,1];
 const m=smLv(smv[1]),gg=gl(stv[1]);
 const soil=`<div class="pnl"><h3>${esc(t('soilT'))} <span class="mut" style="font-size:13px;font-weight:400">${esc(t('avg24'))}</span></h3>
  <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:6px"><span class="badge sev${smSev[m]}">${esc(T[L].smB[m])}</span><span class="badge sev${gSev[gg]}">${esc(T[L].gB[gg])}</span></div>
  <b style="font-size:15px">${esc(t('sm'))}</b>${smv.map((v,i)=>`<div class="row"><span>${esc(T[L].dep[i])}</span><div class="meter sev${smSev[smLv(v)]}"><i style="width:${Math.min(100,(v||0)/0.45*100)}%"></i></div><span class="num">${v==null?'—':Math.round(v*100)+'%'}</span></div>`).join('')}
  <b style="font-size:15px">${esc(t('stp'))}</b>${stv.map((v,i)=>`<div class="row"><span>${esc(T[L].tdep[i])}</span><div class="meter sev${gSev[gl(v)]}"><i style="width:${Math.min(100,Math.max(0,(v||0)/45*100))}%"></i></div><span class="num">${r1(v)}°C</span></div>`).join('')}</div>`;
 const d=S.data[sel].daily,p=S.data[sel].past30||{};const et7=sum(d.et0_fao_evapotranspiration),rain7=rainN(sel,0,7).mm,gdd7=sum(d.temperature_2m_max.map((x,i)=>Math.max(0,(x+d.temperature_2m_min[i])/2-10)));
 const bal=rain7-et7,wv=bal>=0?0:bal>-10?1:2;
 const water=`<div class="pnl sev${[0,1,2][wv]}" style="border-left:6px solid var(--s)"><h3>${esc(t('cwT'))}</h3><p style="margin:0 0 6px;font-size:16px">${esc(t('cwTxt')(r1(d.et0_fao_evapotranspiration[0]),r0(rain7),r0(et7)))}</p><p class="big" style="font-size:17px">${esc(T[L].cwV[wv])}</p></div>`;
 const extra=`<div style="display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 8px"><span class="badge sev${smSev[m]}">${esc(T[L].smB[m])}</span><span class="badge sev${gSev[gg]}">${esc(T[L].gB[gg])}</span></div><p style="margin:0 0 8px;font-size:15px">${esc(t('cwTxt')(r1(d.et0_fao_evapotranspiration[0]),r0(rain7),r0(et7)))} <b>${esc(T[L].cwV[wv])}</b></p>`;
 b.innerHTML=`<div class="farm" data-nosnippet>${cropPanel()}${irrPanel(extra)}${pashuPanel()}${spray}</div>`}

function mix(a,b,p){p=Math.max(0,Math.min(1,p));const hx=x=>[1,3,5].map(j=>parseInt(x.slice(j,j+2),16));const A1=hx(a),B1=hx(b);return'#'+A1.map((v,j)=>Math.round(v+(B1[j]-v)*p).toString(16).padStart(2,'0')).join('')}
function ink(hex){const L=[1,3,5].map(j=>{const c=parseInt(hex.slice(j,j+2),16)/255;return c<=.03928?c/12.92:((c+.055)/1.055)**2.4}),Y=.2126*L[0]+.7152*L[1]+.0722*L[2];return (Y+.05)/.0635>1.05/(Y+.05)?'#14201a':'#ffffff'}
const aqiCol=['#4fbf6a','#f2d23a','#f39a32','#e04a3a','#8f3f97','#7e0023'];
// Map colours follow IMD's warning colours for every view: green = no warning, yellow = be aware,
// orange = be prepared, red = take action. Thresholds follow IMD's own criteria where IMD has them
// (cold wave, heat wave, heavy rain, fog, strong wind); air quality and UV use their usual bands.
const HZ={
 tmin:(k,i)=>{const v=g(k,'temperature_2m_min',i);return v==null?null:Math.max(v<=2?3:v<=4?2:v<=10?1:0,hzOff(k,i,/cold/))},
 tmax:(k,i)=>{const v=g(k,'temperature_2m_max',i);if(v==null)return null;const c=COAST.has(D[k].slug);return Math.max(v>=47?3:v>=45?2:v>=(c?37:40)?1:0,hzOff(k,i,/heat/))},
 rain:(k,i)=>{const mm=rainD(k,i).mm,c=g(k,'weather_code',i);return Math.max(mm>=204.5?3:mm>=115.6?2:mm>=64.5||[95,96,99].includes(c)?1:0,hzOff(k,i,/rain|thunder|hail/))},
 fog:(k,i)=>fogL(k,i),
 wind:(k,i)=>{const v=g(k,'wind_speed_10m_max',i),gs=g(k,'wind_gusts_10m_max',i);if(v==null&&gs==null)return null;/* sustained wind 30/40/50 km/h, or gusts 40/55/70 km/h: gusts of 30-35 km/h blow almost every winter day in most districts, so 40 is the first level */return Math.max(v==null?0:v>=50?3:v>=40?2:v>=30?1:0,gs==null?0:gs>=70?3:gs>=55?2:gs>=40?1:0)},
 aqi:(k,i)=>{const v=i===0?(S.data[k].aqi||{}).us_aqi:null;return v==null?null:v>200?3:v>150?2:v>100?1:0},
 uv:(k,i)=>{const v=g(k,'uv_index_max',i);return v==null?null:v>=11?3:v>=8?2:v>=6?1:0}};
// Dew alone (fog view level 1) is farm information, not a weather warning, so it does not colour the all-warnings view.
const hzOff=(k,i,re)=>{const o=offL(k,i);return o?Math.max(0,...o.items.filter(x=>!re||re.test(x.ty)).map(x=>x.l)):0};
const hzAll=(k,i)=>Math.max(0,...['tmin','tmax','rain','wind'].map(m=>HZ[m](k,i)??0),fogL(k,i)>=2?2:0,hzOff(k,i));
// Pictures for people who cannot read: one per map view, one per warning.
// Thermometer drawn by us (emoji cannot be coloured): blue for cold, red for heat.
const TCOL={cold:'#1f6fd1',hot:'#e03a2f'};
const THERMO=(c,sz,xy)=>`<svg class="thm"${xy?` x="${xy[0]}" y="${xy[1]}"`:''} width="${sz}" height="${sz}" viewBox="0 0 24 24" aria-hidden="true" style="vertical-align:-3px"><path d="M9.6 3.6a2.4 2.4 0 0 1 4.8 0v9a5 5 0 1 1-4.8 0z" fill="#fff" stroke="#2b2b2b" stroke-width="1.5"/><rect x="11" y="${c===TCOL.hot?5.5:11}" width="2" height="${c===TCOL.hot?11:6}" rx="1" fill="${c}"/><circle cx="12" cy="17" r="3.1" fill="${c}"/></svg>`;
const micoH=m=>m==='tmin'?THERMO(TCOL.cold,18):m==='tmax'?THERMO(TCOL.hot,18):MICO[m];
const MICO={alert:'⚠️',tmin:'🌡️',tmax:'🌡️',rain:'🌧️',fog:'🌫️',wind:'💨',aqi:'😷',uv:'🔆'};
const AICO={fog:'🌫️',cold:'T:cold',heat:'T:hot',uv:'🔆',aqi:'😷',rain:'🌧️',wind:'💨',calm:'✅',irr:'💧',dis:'🍂',frost:'🧊'};
// Icon for one district on the map (only when it has a warning in that view).
function mapIco(m,k,i,lv){if(!lv)return'';if(m==='fog')return lv>=2?'🌫️':'💧';if(m==='tmin')return'T:cold';if(m==='tmax')return'T:hot';if(m==='rain')return[95,96,99].includes(g(k,'weather_code',i))?'⛈️':'🌧️';
 if(m!=='alert')return MICO[m];const c=[['tmin',HZ.tmin(k,i)],['tmax',HZ.tmax(k,i)],['rain',HZ.rain(k,i)],['wind',HZ.wind(k,i)],['fog',fogL(k,i)>=2?2:0]].sort((a,b)=>(b[1]??0)-(a[1]??0))[0];return mapIco(c[0],k,i,c[1])}

const MAPC=['#2a7440','#f5cf3a','#f39233','#e0483c'];
const legIMD=()=>(L==='gu'?['કોઈ ચેતવણી નહીં','પીળો: ધ્યાન રાખો','નારંગી: તૈયાર રહો','લાલ: પગલાં લો']:['No warning','Yellow: be aware','Orange: be prepared','Red: take action']).map((s,j)=>[MAPC[j],s]);
/* colours of the map-type buttons: light tint, and the dark colour used when chosen */
const MSHORT={alert:'ચેતવણી',tmin:'ઠંડી',tmax:'ગરમી',rain:'વરસાદ',fog:'ધુમ્મસ',wind:'પવન',aqi:'હવા',uv:'તડકો (UV)'},MSHORT_EN={alert:'Alerts',tmin:'Cold',tmax:'Heat',rain:'Rain',fog:'Fog',wind:'Wind',aqi:'Air',uv:'UV'};
const MCOL={alert:['#fff1c2','#9a6200'],tmin:['#dcebff','#1f5fa8'],tmax:['#ffe1d6','#b5401c'],rain:['#d6ecff','#0f66a3'],fog:['#e9edf0','#4d5b66'],wind:['#d6f2ec','#11695e'],aqi:['#eee2ff','#673d9c'],uv:['#fff4c2','#856900']};
const MET={
 alert:{v:(k,i)=>hzAll(k,i),lv:(k,i)=>hzAll(k,i),txt:v=>T[L].lvS[v]},
 tmin:{v:(k,i)=>g(k,'temperature_2m_min',i),lv:HZ.tmin,txt:v=>Math.round(v)+'°'},
 tmax:{v:(k,i)=>g(k,'temperature_2m_max',i),lv:HZ.tmax,txt:v=>Math.round(v)+'°'},
 rain:{v:(k,i)=>[rainD(k,i).p,rainD(k,i).mm],lv:HZ.rain,txt:v=>v[1]>=1?Math.round(v[1])+(L==='gu'?' મિમી':' mm'):Math.round(v[0])+'%'},
 fog:{v:(k,i)=>fogL(k,i),lv:HZ.fog,txt:v=>(L==='gu'?['','ઝાકળ','ધુમ્મસ']:['','Dew','Fog'])[v]},
 wind:{v:(k,i)=>g(k,'wind_speed_10m_max',i),lv:HZ.wind,txt:v=>Math.round(v)},
 aqi:{v:(k,i)=>i===0?(S.data[k].aqi||{}).us_aqi??null:null,lv:HZ.aqi,txt:v=>v,today:1},
 uv:{v:(k,i)=>g(k,'uv_index_max',i),lv:HZ.uv,txt:v=>Math.round(v)}
};
const MNOTE={gu:{alert:'ઠંડી, ગરમી, વરસાદ, ગાઢ ધુમ્મસ અને પવનમાંથી સૌથી ઊંચી ચેતવણીનો રંગ. ઝાકળ જોવા "ધુમ્મસ/ઝાકળ" પસંદ કરો.',tmin:'આંકડો: લઘુતમ તાપમાન. પીળો 10° કે ઓછું, નારંગી 4° કે ઓછું (શીત લહેર), લાલ 2° કે ઓછું.',tmax:'આંકડો: મહત્તમ તાપમાન. પીળો 40° કે વધુ (દરિયાકાંઠે 37°), નારંગી 45° (હીટવેવ), લાલ 47°.',
  rain:'આંકડો: વરસાદની શક્યતા (%) કે અંદાજિત મિમી. પીળો 64.5 મિમી કે ગાજવીજ, નારંગી 115.6 મિમી, લાલ 204.5 મિમી (IMD ધોરણ).',fog:'પીળો: ઝાકળ કે હળવું ધુમ્મસ, નારંગી: ગાઢ ધુમ્મસ.',wind:'આંકડો: પવન કિમી/કલાક. પીળો 30, નારંગી 40, લાલ 50 કે વધુ.',aqi:'આંકડો: AQI. પીળો 101 થી, નારંગી 151 થી, લાલ 200 થી વધુ.',uv:'આંકડો: UV. પીળો 6 થી, નારંગી 8 થી, લાલ 11 થી.'},
 en:{alert:'Colour of the highest warning among cold, heat, rain, dense fog and wind. Choose "Fog/dew" to see dew.',tmin:'Number: minimum temperature. Yellow 10° or less, orange 4° or less (cold wave), red 2° or less.',tmax:'Number: maximum temperature. Yellow 40°+ (37° on the coast), orange 45° (heat wave), red 47°.',
  rain:'Number: chance of rain (%) or expected mm. Yellow 64.5 mm or thunderstorm, orange 115.6 mm, red 204.5 mm (IMD scale).',fog:'Yellow: dew or light fog; orange: dense fog.',wind:'Number: wind km/h. Yellow 30, orange 40, red 50 or more.',aqi:'Number: AQI. Yellow from 101, orange from 151, red above 200.',uv:'Number: UV. Yellow from 6, orange from 8, red from 11.'}};
function renderState(){try{setTimeout(mapWhy,0)}catch(e){}$('stTitle').textContent=t('stT');$('stSub').textContent=t('stS');if(!S)return;
 const times=S.data[0].daily.time;if(MET[met].today)day=0;
 $('dayCtl').innerHTML=times.map((d,i)=>`<button class="chip" type="button" data-day="${i}" aria-pressed="${i===day}"${MET[met].today&&i>0?' disabled':''}><small>${esc(i===0?t('today'):dlab(d,{weekday:'short'}))}</small><b>${parseLocal(d).getDate()}</b></button>`).join('');$('dayCtl').style.gridTemplateColumns=`repeat(${times.length},minmax(0,1fr))`;
 $('metCtl').innerHTML=Object.keys(MET).map(m=>`<button class="chip" type="button" data-met="${m}" style="--c:${(MCOL[m]||MCOL.alert)[0]};--d:${(MCOL[m]||MCOL.alert)[1]}" aria-pressed="${m===met}" title="${esc(T[L].m[m])}">${micoH(m)}<span>${esc((L==='gu'?MSHORT:MSHORT_EN)[m]||T[L].m[m])}</span></button>`).join('');
 drawGuj();renderWhy();
 $('mapLeg').innerHTML=legIMD().map(a=>`<span><i style="background:${a[0]}"></i>${esc(a[1])}</span>`).join('');}


// ---- IMD official: observed stations, bulletins, links --------------------------------------
let IMD=null;
let IMDB=null;
var SPRAY=null;
const MANDIY={"bharuch": [["ankleshwar", "અંકલેશ્વર"], ["bharuch", "ભરૂચ"]], "kutch": [["anjar", "અંજાર"], ["bhuj", "ભૂજ"], ["mandvi", "માંડવી"], ["rapar", "રાપર"]], "ahmedabad": [["ahmedabad", "અમદાવાદ"], ["dhandhuka", "ધંધુકા"], ["dholka", "ધોળકા"], ["mandal", "માંડલ"], ["viramgam", "વિરમગામ"]], "amreli": [["amreli", "અમરેલી"], ["damnagar", "દામનગર"], ["dhari", "ધારી"], ["bagasara", "બગસરા"], ["babra", "બાબરા"], ["rajula", "રાજુલા"], ["savarkundla", "સાવરકુંડલા"]], "banaskantha": [["amirgadh", "અમીરગઢ"], ["deesa", "ડીસા"], ["deesa-bhildi", "ડીસા (ભીલડી)"], ["deesa-veg", "ડીસા (શાકભાજી)"], ["thara", "થરા"], ["thara-shihori", "થરા (શિહોરી)"], ["dhanera", "ધાનેરા"], ["palanpur", "પાલનપુર"], ["vadgam", "વડગામ"], ["hadad", "હડાદ"]], "anand": [["anand-main", "આણંદ (મુખ્ય યાર્ડ)"], ["anand", "આણંદ (શાકમાર્કેટ)"], ["umreth", "ઉમરેઠ"], ["khambhat", "ખંભાત (અનાજ બજાર)"], ["khambhat-veg", "ખંભાત (શાકભાજી)"], ["tarapur", "તારાપુર"]], "gir-somnath": [["una", "ઉના"], ["veraval", "વેરાવળ"]], "rajkot": [["upleta", "ઉપલેટા"], ["gondal", "ગોંડલ"], ["gondal-veg", "ગોંડલ (શાકભાજી)"], ["jasdan", "જસદણ"], ["jetpur", "જેતપુર"], ["dhoraji", "ધોરાજી"], ["rajkot", "રાજકોટ"], ["rajkot-veg", "રાજકોટ (શાકભાજી)"], ["vinchhiya", "વીંછિયા"]], "mehsana": [["unjha", "ઊંઝા"], ["unava", "ઊનાવા"], ["kadi", "કડી"], ["mehsana", "મહેસાણા"], ["mehsana-veg", "મહેસાણા (શાકભાજી)"], ["vijapur", "વિજાપુર"], ["vijapur-kukarvada", "વિજાપુર (કુકરવાડા)"], ["vijapur-gozariya", "વિજાપુર (ગોઝારિયા)"], ["vijapur-veg", "વિજાપુર (શાકભાજી)"], ["visnagar", "વિસનગર"]], "surat": [["kadod", "કડોદ (બારડોલી)"], ["mahuva-anaval", "મહુવા (અનાવલ)"], ["surat", "સુરત"]], "kheda": [["kapadvanj", "કપડવંજ"], ["nadiad", "નડિયાદ"], ["matar", "માતર"]], "chhota-udaipur": [["kalediya", "કલેડિયા"], ["nasvadi", "નસવાડી"], ["bodeli", "બોડેલી"], ["modasar", "મોડાસર"]], "gandhinagar": [["kalol", "કલોલ"], ["kalol-veg", "કલોલ (શાકભાજી)"], ["dehgam", "દહેગામ"], ["dehgam-rekhiyal", "દહેગામ (રખિયાલ)"], ["mansa", "માણસા"], ["mansa-veg", "માણસા (શાકભાજી)"]], "jamnagar": [["kalavad", "કાલાવડ"], ["jamjodhpur", "જામજોધપુર"], ["jamnagar", "જામનગર"], ["dhrol", "ધ્રોલ"]], "navsari": [["khergam", "ખેરગામ (ચીખલી)"], ["navsari", "નવસારી"], ["bilimora", "બીલીમોરા"]], "panchmahal": [["godhra", "ગોધરા"], ["goghamba", "ઘોઘંબા"], ["goghamba-simaliya", "ઘોઘંબા (સિમલિયા)"], ["morwa-hadaf", "મોરવા હડફ"]], "surendranagar": [["chotila", "ચોટીલા"], ["dasada-patdi", "દસાડા (પાટડી)"], ["lakhtar", "લખતર"], ["limbdi", "લીંબડી"], ["wadhwan", "વઢવાણ"]], "junagadh": [["junagadh", "જૂનાગઢ"], ["bhesan", "ભેસાણ"], ["manavadar", "માણાવદર"], ["visavadar", "વિસાવદર"]], "dahod": [["jhalod", "ઝાલોદ"], ["dahod", "દાહોદ"], ["dahod-veg", "દાહોદ (શાકભાજી)"], ["limkheda", "લીમખેડા"], ["sanjeli", "સંજેલી (ઝાલોદ)"]], "sabarkantha": [["talod", "તલોદ"], ["vadali", "વડાલી"], ["himatnagar", "હિંમતનગર"], ["himatnagar-veg", "હિંમતનગર (શાકભાજી)"]], "bhavnagar": [["talaja", "તળાજા"], ["palitana", "પાલીતાણા"], ["bhavnagar", "ભાવનગર"], ["mahuva", "મહુવા"]], "vav-tharad": [["tharad", "થરાદ"], ["bhabhar", "ભાભર"], ["rah", "રાહ"], ["lakhani", "લાખણી"], ["vav", "વાવ"]], "aravalli": [["dhansura", "ધનસુરા"], ["bayad", "બાયડ"], ["bhiloda", "ભિલોડા"], ["meghraj", "મેઘરજ"], ["meghraj-rellavada", "મેઘરજ (રેલ્લાવાડા)"], ["modasa", "મોડાસા"], ["modasa-tintoi", "મોડાસા (ટીંટોઈ)"]], "patan": [["patan", "પાટણ"], ["radhanpur", "રાધનપુર"], ["varahi", "વારાહી"], ["sami", "સમી"], ["sidhpur", "સિદ્ધપુર"], ["harij", "હારીજ"]], "vadodara": [["padra", "પાદરા"], ["vadodara", "વડોદરા (સયાજીપુરા)"], ["waghodia", "વાઘોડિયા"]], "valsad": [["pardi", "પારડી"], ["pardi-ugvada", "પારડી (ઉગવાડા)"], ["pardi-motavaghchhipa", "પારડી (મોટા વાઘછીપા)"], ["pardi-rohina", "પારડી (રોહિણા)"], ["valsad", "વલસાડ"], ["vapi", "વાપી"]], "porbandar": [["porbandar", "પોરબંદર"]], "botad": [["botad", "બોટાદ"], ["botad-bhabarkot", "બોટાદ (ભાભરકોટ)"], ["botad-haddad", "બોટાદ (હડદડ)"]], "devbhoomi-dwarka": [["bhanvad", "ભાણવડ"]], "morbi": [["morbi", "મોરબી"], ["wankaner", "વાંકાનેર"], ["halvad", "હળવદ"]], "narmada": [["rajpipla", "રાજપીપળા"]], "tapi": [["vyara", "વ્યારા"], ["songadh", "સોનગઢ"]]};

/* ---- one warning truth: official alerts by district and day ----
   SACHET (NDMA/IMD CAP alerts) names districts: those are used as given.
   IMD's bulletin names only areas (Saurashtra & Kutch / Gujarat Region): on a date with no SACHET alert of the same
   kind, every district of that area gets the IMD level, labelled "છૂટાછવાયા સ્થળે" where IMD says isolated. */
const OFFTY=[[/cold\s*wave/i,'cold wave','શીતલહેર'],[/cold\s*day/i,'cold day','ઠંડો દિવસ'],[/heat\s*wave/i,'heat wave','લૂ (હીટવેવ)'],[/fog/i,'fog','ધુમ્મસ'],[/(very|extremely)\s*heavy/i,'very heavy rain','અતિ ભારે વરસાદ'],[/heavy\s*rain|rainfall/i,'heavy rain','ભારે વરસાદ'],[/hail/i,'hail','કરા'],[/thunder|lightning/i,'thunderstorm','ગાજવીજ'],[/wind|squall|cyclone/i,'strong wind','તેજ પવન']];
const DNAME={kachchh:'kutch',kachh:'kutch',kutch:'kutch',panchmahals:'panchmahal',panchmahal:'panchmahal',dangs:'dang',thedangs:'dang',dang:'dang',chhotaudepur:'chhota-udaipur',chhotaudaipur:'chhota-udaipur',arvalli:'aravalli',aravalli:'aravalli',mahesana:'mehsana',mehsana:'mehsana',devbhumidwarka:'devbhoomi-dwarka',devbhoomidwarka:'devbhoomi-dwarka',dwarka:'devbhoomi-dwarka',girsomnath:'gir-somnath',vavtharad:'vav-tharad'};
let OFFC={key:null,list:[]};
function offList(){const key=(AL&&AL.checked_at||'')+'|'+(IMDB&&IMDB.checked_at||'')+'|'+(S?S.data[0].daily.time[0]:'');if(OFFC.key===key)return OFFC.list;const list=[],slug=new Set(D.map(d=>d.slug));
 const ymdIST=iso=>{const d=new Date(iso);if(isNaN(d))return null;return new Date(d.getTime()+330*6e4).toISOString().slice(0,10)},days=S?S.data[0].daily.time:[];
 (AL&&AL.ok&&AL.alerts||[]).forEach(a=>{const ty=OFFTY.find(r=>r[0].test(a.event||a.headline||''));const l={Extreme:3,Severe:2,Moderate:1}[a.severity];if(!l)return;
  const ss=new Set(String(a.area||'').replace(/districts?\s+of\s+gujarat/i,'').split(/,|\band\b/).map(x=>x.toLowerCase().replace(/[^a-z]/g,'')).map(x=>DNAME[x]||x).filter(x=>slug.has(x)));if(!ss.size)return;
  const d0=ymdIST(a.onset||a.sent||new Date().toISOString())||days[0],d1=ymdIST(a.expires||'')||d0,ds=new Set(days.filter(d=>d>=d0&&d<=d1));if(!ds.size)return;
  list.push({src:'SACHET',ty:ty?ty[1]:(a.event||''),gu:ty?ty[2]:(a.event||''),en:ty?ty[1]:(a.event||''),l,slugs:ss,dates:ds,q:/isolated/i.test(a.headline||'')})});
 const I=imdbInfo();if(I)I.gr.forEach(w=>{if(w.fish||!w.m)return;const ty=OFFTY.find(r=>r[0].test(w.m[2]));if(!ty)return;const l=/very heavy/.test(w.m[2])?2:1;
  const ds=new Set(w.dates.filter(d=>!list.some(x=>x.src==='SACHET'&&x.ty===ty[1]&&x.dates.has(d))));if(!ds.size)return;
  list.push({src:'IMD',ty:ty[1],gu:ty[2],en:ty[1],l,slugs:new Set(D.filter((_,k)=>w.has(k)).map(d=>d.slug)),dates:ds,q:!!w.q[0]})});
 OFFC={key,list};return list}
function offW(k,i){if(!S)return null;const d=S.data[0].daily.time[i],s=D[k].slug,m=offList().filter(x=>x.slugs.has(s)&&x.dates.has(d));if(!m.length)return null;
 return {l:Math.max(...m.map(x=>x.l)),items:m,src:[...new Set(m.map(x=>x.src))].join('/')}}
function offTxt(o,lg=L){const gu=lg==='gu';return (gu?`${o.src} ચેતવણી: `:`${o.src} warning: `)+o.items.map(x=>(gu?x.gu:x.en)+(x.q?(gu?' (છૂટાછવાયા સ્થળે)':' (isolated places)'):'')).filter((v,j,a)=>a.indexOf(v)===j).join(', ')}
/* IMD all-India bulletin, Gujarat part (fetched from the gujarat-mandi-bhav repo by the workflow).
   IMD's named warnings are shown as they are, even when the models disagree; nothing is added that IMD did not say. */
const SKD=new Set(['kutch','jamnagar','devbhoomi-dwarka','porbandar','junagadh','gir-somnath','amreli','bhavnagar','botad','rajkot','morbi','surendranagar']),
 /* IMD Ahmedabad's fishermen bulletins: "North Gujarat coast" = ports Jakhau, Mandvi, Mundra, New Kandla (Kutch), Navlakhi (Morbi),
    Salaya, Okha (Devbhumi Dwarka), Bedi, Sikka (Jamnagar), Porbandar. "South Gujarat coast" = Muldwarka, Veraval (Gir Somnath),
    Diu, Jafrabad, Pipavav (Amreli), Port Victor, Bhavnagar, Alang (Bhavnagar), Bharuch, Dahej (Bharuch), Magdalla (Surat), Daman. */
 NCOAST=new Set(['kutch','morbi','devbhoomi-dwarka','jamnagar','porbandar']),SCOAST=new Set(['gir-somnath','amreli','bhavnagar','bharuch','surat','navsari','valsad']),
 IMDW=[[/cold\s*wave/i,'શીતલહેર','cold wave','🥶'],[/cold\s*day/i,'ઠંડો દિવસ','cold day','🥶'],[/heat\s*wave/i,'લૂ (હીટવેવ)','heat wave','🥵'],[/dense\s*fog/i,'ગાઢ ધુમ્મસ','dense fog','🌫️'],[/\bfog/i,'ધુમ્મસ','fog','🌫️'],[/(very|extremely)\s*heavy/i,'અતિ ભારે વરસાદ','very heavy rain','⛈️'],[/heavy\s*rain/i,'ભારે વરસાદ','heavy rain','🌧️'],[/hail/i,'કરા','hail','🧊'],[/thunder|lightning/i,'ગાજવીજ','thunderstorm','⛈️'],[/squall|strong\s*wind|gusty/i,'તેજ પવન','strong wind','💨'],[/fisher/i,'માછીમારો માટે ચેતવણી','fishermen warning','🎣']],
 SYSG=[[/fresh\s*western/i,'નવો પશ્ચિમી વિક્ષોભ','a fresh western disturbance'],[/western\s*disturbance/i,'પશ્ચિમી વિક્ષોભ','a western disturbance'],[/cyclonic\s*circulation/i,'ચક્રવાતી પરિભ્રમણ','a cyclonic circulation'],[/anticyclone/i,'પ્રતિચક્રવાત','an anticyclone'],[/depression/i,'ડિપ્રેશન','a depression'],[/low\s*pressure/i,'લો પ્રેશર','a low-pressure area'],[/trough/i,'ટ્રફ (નીચા દબાણની પટ્ટી)','a trough']];
function imdbPart(tx){const t=String(tx||'').trim();if(!t)return null;const m=IMDW.find(r=>r[0].test(t)),fish=!!m&&m[2]==='fishermen warning';
 const q=/isolated|pockets/i.test(t)?['છૂટાછવાયા સ્થળે','in isolated places']:/scattered|some places/i.test(t)?['કેટલાક સ્થળે','in some places']:/many places|most places|widespread/i.test(t)?['ઘણાં સ્થળે','in many places']:['',''];
 const sk=/saurashtra|kutch|kachchh/i.test(t),gr=/gujarat\s*region/i.test(t),coast=fish||/coast/i.test(t),north=/north\s*gujarat/i.test(t);
 const south=/south\s*gujarat/i.test(t),area=coast?(north?['જખૌથી પોરબંદર સુધીના દરિયાકિનારે (કચ્છ અને ઉત્તર-પશ્ચિમ સૌરાષ્ટ્ર)','off the Kutch and north-west Saurashtra coast (Jakhau to Porbandar)']:south?['મૂળ દ્વારકાથી દમણ સુધીના દરિયાકિનારે (દક્ષિણ સૌરાષ્ટ્ર અને દક્ષિણ ગુજરાત)','off the south Saurashtra and south Gujarat coast (Muldwarka to Daman)']:['ગુજરાતના દરિયાકિનારે','off the Gujarat coast']):sk&&!gr?['સૌરાષ્ટ્ર-કચ્છમાં','in Saurashtra & Kutch']:gr&&!sk?['ગુજરાત રીજનમાં','in Gujarat Region']:['ગુજરાતમાં','in Gujarat'];
 const has=k=>{const s=D[k].slug;return coast?(north?NCOAST.has(s):south?SCOAST.has(s):COAST.has(s)):sk&&!gr?SKD.has(s):gr&&!sk?!SKD.has(s):true};
 return {key:(m?m[2]:t)+'|'+area[1]+'|'+q[1],m,fish,q,area,has,raw:t,north,sub:coast?'coast':sk&&!gr?'sk':gr&&!sk?'gr':'all'}}
function imdbInfo(){const b=IMDB;if(!b||!b.ok||!b.issue_date)return null;const td=ymd(istNow()),age=Math.round((new Date(td+'T12:00:00')-new Date(b.issue_date+'T12:00:00'))/864e5);if(age<0||age>1)return null;
 const ws=[];(b.warnings||[]).forEach(w=>{if(!w||!w.date||w.date<td||!w.warning)return;String(w.warning).split(/;\s*/).forEach(x=>{const p=imdbPart(x);if(p)ws.push(Object.assign({date:w.date},p))})});
 const gr=[];ws.forEach(w=>{const o=gr.find(x=>x.key===w.key);if(o){if(!o.dates.includes(w.date))o.dates.push(w.date)}else gr.push(Object.assign({dates:[w.date]},w))});
 return {b,age,old:false,gr,td,today:(b.warnings||[]).find(w=>w&&w.date===td)}}
function imdbDates(ds,gu){const MS=gu?['જાન્યુ','ફેબ્રુ','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઑગસ્ટ','સપ્ટે','ઑક્ટો','નવે','ડિસે']:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],P=s=>{const z=new Date(s+'T12:00:00');return [z.getDate(),z.getMonth(),z.getTime()]};
 const a=ds.slice().sort().map(P),runs=[];a.forEach(x=>{const r=runs[runs.length-1];if(r&&x[2]-r[r.length-1][2]<=864e5*1.1)r.push(x);else runs.push([x])});
 return runs.map(r=>{const f=r[0],l=r[r.length-1];return r.length===1?`${f[0]} ${MS[f[1]]}`:f[1]===l[1]?`${f[0]}–${l[0]} ${MS[f[1]]}`:`${f[0]} ${MS[f[1]]}–${l[0]} ${MS[l[1]]}`}).join(', ')}
function imdbLine(w,gu){const td=ymd(istNow()),d=w.dates.length===1&&w.dates[0]===td?(gu?'આજે':'today'):imdbDates(w.dates,gu);
 if(!w.m)return gu?`📢 IMD ચેતવણી (${d}): ${w.raw}`:`📢 IMD warning (${d}): ${w.raw}`;
 if(w.fish)return gu?`${w.m[3]} IMD: ${d} માછીમારોને ${w.area[0]} દરિયામાં ન જવાની સલાહ.`:`${w.m[3]} IMD: fishermen advised not to go to sea ${w.area[1]} on ${d}.`;
 return gu?`${w.m[3]} IMD: ${d} ${w.area[0]}${w.q[0]?' '+w.q[0]:''} ${w.m[1]}ની શક્યતા.`:`${w.m[3]} IMD: ${w.m[2]} likely ${w.q[1]?w.q[1]+' ':''}${w.area[1]} on ${d}.`}
function imdbWhen(I,gu){const b=I.b,tm=b.issue_time_ist||'',h=+tm.slice(0,2),t12=tm?`${h%12||12}:${tm.slice(3,5)} ${h<12?'AM':'PM'}`:'';return imdbDates([b.issue_date],gu)+(t12?' '+t12:'')}
function imdbSrc(I,gu){return (I.old?(gu?'⚠️ જૂનું બુલેટિન · ':'⚠️ Old bulletin · '):'')+(gu?'સ્ત્રોત: IMD બુલેટિન, ':'Source: IMD bulletin, ')+imdbWhen(I,gu)}
function imdbSys(I,gu){const b=I.b;if(gu&&b.why_gu)return '🧭 '+b.why_gu;const seen=new Set(),ns=[];
 (b.systems||[]).forEach(s=>{const m=SYSG.find(r=>r[0].test(s.name||''));const n=gu?(s.name_gu||(m&&m[1])):(m?m[2]:s.name);if(!n||seen.has(n))return;seen.add(n);
  const dm=/fresh/i.test(s.name||'')&&/(\d{1,2})\s*(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)/i.exec(s.detail||'');
  const wh=gu&&s.where_gu&&!/\d/.test(s.where_gu)?` (${s.where_gu})`:'';
  ns.push(n+wh+(dm&&!wh?(gu?` (${dm[1]} ${['જાન્યુ','ફેબ્રુ','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઑગસ્ટ','સપ્ટે','ઑક્ટો','નવે','ડિસે'][['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'].indexOf(dm[2].toLowerCase())]} આસપાસ)`:` (around ${dm[1]} ${dm[2]})`):''))});
 ns.splice(3);return ns.length?(gu?`🧭 IMD મુજબ હાલની હવામાન પ્રણાલીઓ: ${ns.join(', ')}.`:`🧭 Weather systems named by IMD: ${ns.join(', ')}.`):''}
/* lines for one district (top box and district card) */
function imdbFor(k,gu=L==='gu'){const I=imdbInfo();if(!I)return [];return I.gr.filter(w=>w.has(k)).map(w=>({text:imdbLine(w,gu),src:imdbSrc(I,gu),dates:w.dates,today:w.dates.includes(I.td)}))}
/* paragraph for the state bulletin */
function imdbBul(gu=L==='gu'){const I=imdbInfo();if(!I)return '';const ls=I.gr.map(w=>imdbLine(w,gu).replace(/^\S+ IMD: /,''));
 const head=gu?`📢 IMD (${imdbWhen(I,true)}ના બુલેટિન મુજબ${I.old?', જૂનું બુલેટિન':''}): `:`📢 IMD (bulletin of ${imdbWhen(I,false)}${I.old?', old':''}): `;
 const body=ls.length?ls.join(' '):(gu?'આગામી દિવસો માટે IMDએ ગુજરાત માટે કોઈ ચેતવણી આપી નથી.':'IMD has named no warning for Gujarat for the coming days.');
 const tp=gu&&I.b.temperature_gu?' '+I.b.temperature_gu:'',sy=imdbSys(I,gu);return head+body+tp+(sy?' '+sy.replace(/^🧭 /,''):'')}
// IMD station -> district HQ whose forecast it can be compared with (only where the station is the HQ town)
const ST2D={AHMEDABAD:'ahmedabad',RAJKOT:'rajkot',VADODARA:'vadodara',BARODA:'vadodara',SURAT:'surat',BHAVNAGAR:'bhavnagar',AMRELI:'amreli',PORBANDAR:'porbandar',BHUJ:'kutch',GANDHINAGAR:'gandhinagar',VALSAD:'valsad',DANG:'dang',VERAVAL:'gir-somnath',JAMNAGAR:'jamnagar',JUNAGADH:'junagadh',JUNAGARH:'junagadh',NAVSARI:'navsari',ANAND:'anand',HIMMATNAGAR:'sabarkantha',PALANPUR:'banaskantha',PATAN:'patan',MEHSANA:'mehsana',GODHRA:'panchmahal',DAHOD:'dahod',BHARUCH:'bharuch',SURENDRANAGAR:'surendranagar',MORBI:'morbi',BOTAD:'botad'};
const IMDL={
 warn:['https://mausam.imd.gov.in/responsive/districtWiseWarningGIS.php','જિલ્લાવાર ચેતવણી (નકશો)','District-wise warnings (map)'],
 now:['https://mausam.imd.gov.in/ahmedabad/','IMD અમદાવાદ કેન્દ્ર','IMD Met Centre Ahmedabad'],
 india:['https://mausam.imd.gov.in/responsive/all_india_forcast_bulletin.php','અખિલ ભારત હવામાન બુલેટિન','All-India weather bulletin'],
 cyc:['https://mausam.imd.gov.in/responsive/cycloneinformation.php','IMD ચક્રવાત માહિતી','IMD cyclone information'],
 agroD:['https://mausam.imd.gov.in/responsive/agromet_adv_ser_district_current_lo.php','જિલ્લાવાર કૃષિ સલાહ (ગુજરાતી)','District agromet bulletins (Gujarati)'],
 kalp:['https://webgis.imd.gov.in/agro/','KALP: ગામ પ્રમાણે પાક સલાહ','KALP: crop advice by village'],
 sank:['https://mausamsankalp.imd.gov.in/','SANKALP: 30 વર્ષનો વરસાદ ઇતિહાસ','SANKALP: 30-year rainfall history'],
 meg:['https://play.google.com/store/search?q=Meghdoot%20IMD&c=apps','મેઘદૂત એપ (ખેડૂતો માટે)','Meghdoot app for farmers']
};
const linkCard=(k,sub)=>`<a class="doc" href="${esc(IMDL[k][0])}" target="_blank" rel="noopener"><b>${esc(IMDL[k][L==='gu'?1:2])}</b>${sub?`<span>${esc(sub)}</span>`:''}</a>`;
const depCol=v=>v==null?null:v>=5?'#c8402f':v>=3?'#e0703a':v>=1.5?'#f3c26b':v<=-5?'#1f4f9a':v<=-3?'#3b74c4':v<=-1.5?'#9cc0ec':'#eef2ee';
const STG={AHMEDABAD:'અમદાવાદ',AMRELI:'અમરેલી',BARODA:'વડોદરા',VADODARA:'વડોદરા',BHAVNAGAR:'ભાવનગર',BHUJ:'ભુજ',DAMAN:'દમણ',DANG:'ડાંગ',DEESA:'ડીસા',DIU:'દીવ',DWARKA:'દ્વારકા',GANDHINAGAR:'ગાંધીનગર',JUNAGARH:'જૂનાગઢ',JUNAGADH:'જૂનાગઢ',KANDLA:'કંડલા',NALIYA:'નલિયા',OKHA:'ઓખા',PORBANDAR:'પોરબંદર',RAJKOT:'રાજકોટ',SURAT:'સુરત','SURAT KVK':'સુરત (KVK)',SURENDRANAGAR:'સુરેન્દ્રનગર',VALSAD:'વલસાડ',VERAVAL:'વેરાવળ',KESHOD:'કેશોદ',MAHUVA:'મહુવા',IDAR:'ઇડર',JAMNAGAR:'જામનગર',BHARUCH:'ભરૂચ',NAVSARI:'નવસારી',ANAND:'આણંદ'};
const stN=s=>L==='gu'?(STG[(s.station||'').toUpperCase()]||s.station):s.station;
// IMD observed: a short summary instead of a full station table.
/* IMD bulletin lines for the IMD box (all Gujarat), shown above the station report */
function imdbBox(gu){const I=imdbInfo();if(!I)return '';const dl=w=>{if(w.sub==='all')return '';if(w.sub==='coast'&&!w.north&&!/south\s*gujarat/i.test(w.raw))return '';const n=D.map((x,k)=>w.has(k)?(gu?x.gu:x.en):null).filter(Boolean);return gu?` જિલ્લા: ${n.join(', ')}.`:` Districts: ${n.join(', ')}.`},ls=I.gr.map(w=>imdbLine(w,gu)+dl(w)),sy=imdbSys(I,gu);
 const items=[`<li class="ibh"><b>📢 ${esc(gu?'IMD બુલેટિન (આગાહી અને ચેતવણી)':'IMD bulletin (forecast and warnings)')}</b> <small class="isrc">${esc(imdbSrc(I,gu))}</small></li>`,
  ...(ls.length?ls:[gu?'✅ આગામી દિવસો માટે IMDએ ગુજરાત માટે કોઈ ચેતવણી આપી નથી.':'✅ IMD has named no warning for Gujarat for the coming days.']).map(x=>`<li class="ibw">${esc(x)}</li>`),
  ...(gu&&I.b.temperature_gu?[`<li>🌡️ ${esc(I.b.temperature_gu)}</li>`]:[]),...(sy?[`<li>${esc(sy)}</li>`]:[])];
 return items.join('')}
/* one line on what NDMA SACHET has for Gujarat right now, so the source named on the page is always visible */
function sachetLi(gu){if(!AL||!AL.ok)return '';const n=(AL.alerts||[]).length,tm=new Date(AL.checked_at).toLocaleString(gu?'gu-IN':'en-IN',{timeZone:'Asia/Kolkata',hour:'numeric',minute:'2-digit'});
 const a=`<a href="https://sachet.ndma.gov.in/" target="_blank" rel="noopener">sachet.ndma.gov.in</a>`;
 return `<li>🚨 ${gu?`NDMA SACHET: ${n?`ગુજરાત માટે ${n} ચાલુ ચેતવણી (નીચે “સત્તાવાર ચેતવણીઓ” જુઓ)`:'હાલ ગુજરાતના કોઈ જિલ્લા માટે ચાલુ ચેતવણી નથી'}. ચકાસ્યું: ${tm} · `:`NDMA SACHET: ${n?`${n} active alert(s) for Gujarat (see “Official alerts” below)`:'no active alert for any Gujarat district right now'}. Checked: ${tm} · `}${a}</li>`}
function renderIMD(){const gu=L==='gu';$('imdTitle').textContent=t('imdT');$('imdSub').textContent=t('imdS');const box=$('imdSum');
 const ib=imdbBox(gu)+sachetLi(gu);if(!IMD){box.innerHTML=ib+`<li>${esc(t('load'))}</li>`;return}
 let o=IMD.observed||{};const lo=IMD.last_ok;if(!(o.ok&&(o.stations||[]).length)&&lo&&lo.ok&&(lo.stations||[]).length)o=lo;
 const tIST=new Date(Date.now()+19800000).toISOString().slice(0,10),old=!!(o.date&&o.date<tIST);const src=`<a href="${esc(o.url||IMDL.now[0])}" target="_blank" rel="noopener">mausam.imd.gov.in</a>`;
 $('imdDate').textContent=(o.date?(old?(gu?'⚠️ જૂનો અહેવાલ · ':'⚠️ Old report · '):'')+(gu?'IMDના અહેવાલની તારીખ: ':'IMD report date: ')+dlab(o.date,{day:'numeric',month:'long'})+' · ':'')+t('alChecked')+': '+new Date(IMD.checked_at).toLocaleString(loc(),{timeZone:'Asia/Kolkata',day:'numeric',month:'short',hour:'numeric',minute:'2-digit'});
 if(!o.ok||!(o.stations||[]).length){box.innerHTML=ib||`<li>${esc(t('imdErr'))}</li>`;$('imdDate').textContent=ib?'':$('imdDate').textContent;$('imdNote').innerHTML=(gu?'સ્ત્રોત: ':'Source: ')+src;return}
 const st=o.stations,hot=st.filter(s=>s.max!=null).sort((a,b)=>b.max-a.max)[0],cold=st.filter(s=>s.min!=null).sort((a,b)=>a.min-b.min)[0],
  wet=st.filter(s=>s.rain&&/\d/.test(s.rain)&&parseFloat(s.rain)>0),
  dep=v=>v==null?'':gu?` (સામાન્ય કરતાં ${Math.abs(v)}° ${v>0?'વધુ':'ઓછું'})`:` (${Math.abs(v)}° ${v>0?'above':'below'} normal)`,
  warm=st.filter(s=>(s.max_dep??0)>=3||(s.min_dep??0)>=3),cool=st.filter(s=>(s.max_dep??0)<=-3||(s.min_dep??0)<=-3),
  ls=a=>a.map(stN).join(', ');
 // IMD sometimes lists only a few stations with some values "NA": say only what it gives
 const one=st.length===1,hasRain=st.some(s=>/\d/.test(s.rain||'')),depN=st.filter(s=>s.max_dep!=null||s.min_dep!=null).length;
 const dR=o.date?dlab(o.date,{day:'numeric',month:'long'}):'',dY=o.date?dlab(new Date(new Date(o.date+'T12:00:00').getTime()-864e5).toISOString().slice(0,10),{day:'numeric',month:'long'}):'',yW=old?(gu?dY+'ના રોજ':'on '+dY):(gu?'ગઈકાલે':'yesterday'),mW=old?(gu?dR+' સવારે':'on the morning of '+dR):(gu?'આજે સવારે':'this morning');
 const L00='';
 const L0=one?(gu?`ℹ️ IMDએ ${old?'તે દિવસે':'આજે'} ફક્ત ${stN(st[0])} સ્ટેશનના આંકડા આપ્યા છે.`:`ℹ️ IMD has published figures for ${stN(st[0])} only ${old?'that day':'today'}.`):'';
 const L1=hot?(gu?`🌡️ ${one?`${yW} ${stN(hot)}માં મહત્તમ તાપમાન`:`${yW} સૌથી વધુ ગરમી ${stN(hot)}માં`}: ${hot.max}°${dep(hot.max_dep)}.`:`🌡️ ${one?`High ${yW} in ${stN(hot)}`:`Hottest ${yW}: ${stN(hot)}`}, ${hot.max}°${dep(hot.max_dep)}.`):'';
 const L2=cold?(gu?`❄️ ${one?`${mW} ${stN(cold)}માં લઘુતમ તાપમાન`:`${mW} સૌથી વધુ ઠંડી ${stN(cold)}માં`}: ${cold.min}°${dep(cold.min_dep)}.`:`❄️ ${one?`Low ${mW} in ${stN(cold)}`:`Coldest ${mW}: ${stN(cold)}`}, ${cold.min}°${dep(cold.min_dep)}.`):'';
 const L3=!hasRain?'':wet.length?(gu?`☔ વરસાદ નોંધાયો: ${wet.map(s=>stN(s)+' '+s.rain+' મિમી').join(', ')}.`:`☔ Rain recorded: ${wet.map(s=>stN(s)+' '+s.rain+' mm').join(', ')}.`)
  :(gu?'☔ છેલ્લા 24 કલાકમાં કોઈ સ્ટેશન પર વરસાદ નોંધાયો નથી.':'☔ No rain at any station in the last 24 hours.');
 const L4=depN<3?'':warm.length||cool.length?(gu?`📊 ${warm.length?`સામાન્ય કરતાં ઘણું ગરમ (3° કે વધુ): ${ls(warm)}.`:''}${warm.length&&cool.length?' ':''}${cool.length?`સામાન્ય કરતાં ઘણું ઠંડું: ${ls(cool)}.`:''}`
   :`📊 ${warm.length?`Much warmer than normal (3°+): ${ls(warm)}.`:''}${warm.length&&cool.length?' ':''}${cool.length?`Much colder than normal: ${ls(cool)}.`:''}`)
  :(gu?'📊 બધાં સ્ટેશન પર તાપમાન લગભગ સામાન્ય છે.':'📊 Temperatures are close to normal at all stations.');
 const mine=st.find(s=>ST2D[(s.station||'').toUpperCase()]===D[sel].slug);
 const L5=mine?(gu?`📍 ${stN(mine)}: ${yW} મહત્તમ ${mine.max??'—'}°, ${mW} લઘુતમ ${mine.min??'—'}°${mine.rh0830!=null?`, સવારે ભેજ ${mine.rh0830}%`:''}.`:`📍 ${stN(mine)}: yesterday's high ${mine.max??'—'}°, this morning's low ${mine.min??'—'}°${mine.rh0830!=null?`, morning humidity ${mine.rh0830}%`:''}.`):'';
 const H=`<li class="ibh"><b>📍 ${esc(gu?'IMD સ્ટેશનના માપેલા આંકડા':'IMD station measurements')}</b> <small class="isrc">${esc((old?(gu?'⚠️ જૂનો અહેવાલ: ':'⚠️ Old report: '):'')+dR+(gu?', સવારે 8:30':', 08:30'))}</small></li>`;
 box.innerHTML=ib+H+[L00,L0,L1,L2,L3,L4,one?'':L5].filter(Boolean).map(x=>`<li>${esc(x)}</li>`).join('');
 $('imdNote').innerHTML=(gu?`IMD ના ${st.length} સ્ટેશનનું સવારે 8:30 નું માપ. સ્ત્રોત: `:(st.length===1?`Measured at 1 IMD station at 08:30. Source: `:`Measured at ${st.length} IMD stations at 08:30. Source: `))+src}

// ---- Forecast confidence: ECMWF standard model vs ECMWF AI model ---------------------------
/* how many models say rain (1 mm+) on day i: ECMWF, ECMWF AI, ICON, GFS, UKMO */
function agree(k,i){const c=S&&S.data[k].cmp;if(!c)return null;let n=0,y=0;['ifs','ai','icon','gfs','ukmo'].forEach(m=>{const v=c[m]&&c[m].rain&&c[m].rain[i];if(v!=null){n++;if(v>=1)y++}});return n>=3?{n,y}:null}
/* forecast confidence 0 high / 1 medium / 2 low: ensemble spread, model agreement on rain, and ECMWF vs AI temperatures */
function conf(k,i){const c=S&&S.data[k].cmp;if(!S)return null;let lv=-1;const up=v=>{lv=Math.max(lv,v)};
 const en=ensAt(k,S.data[k].daily.time[i]);if(en){up(en.p<=15||en.p>=80?0:en.p>=30&&en.p<=70?2:1)}
 const a=agree(k,i);if(a){const mi=Math.min(a.y,a.n-a.y);up(mi===0?0:mi===1?1:2)}
 // temperature: with 4+ models the single highest and lowest are left out, so one outlier (e.g. the coarser AI grid on the coast) does not decide
 if(c){const sp=f=>{const v=['ifs','ai','icon','gfs','ukmo'].map(m=>c[m]&&c[m][f]&&c[m][f][i]).filter(x=>x!=null).sort((x,y)=>x-y);if(v.length<2)return null;const w=v.length>=4?v.slice(1,-1):v;return w[w.length-1]-w[0]};
  const a1=sp('tmax'),a2=sp('tmin');if(a1!=null||a2!=null){const dt=Math.max(a1??0,a2??0);up(dt<=2?0:dt<=3.5?1:2)}}
 return lv<0?null:lv}
const confCol=['#2e9e5b','#f2c230','#f08a24'];
/* the reason behind a confidence chip, in one short line (shown when the chip is tapped) */
function confWhy(k,i){const gu=L==='gu',c=S.data[k].cmp,out=[],en=ensAt(k,S.data[k].daily.time[i]),a=agree(k,i);
 if(en){const x=Math.round(en.p*en.n/100);out.push(gu?(x*2<=en.n?`ECMWFના ${en.n}માંથી ${en.n-x} રનમાં વરસાદ નથી`:`ECMWFના ${en.n}માંથી ${x} રનમાં વરસાદ છે`):(x*2<=en.n?`${en.n-x} of ECMWF's ${en.n} runs show no rain`:`${x} of ECMWF's ${en.n} runs show rain`))}
 if(a){const dry=a.n-a.y;out.push(gu?(a.y>=dry?`${a.n}માંથી ${a.y} મોડેલ વરસાદ બતાવે છે`:`${a.n}માંથી ${dry} મોડેલ વરસાદ નથી બતાવતાં`):(a.y>=dry?`${a.y} of ${a.n} models show rain`:`${dry} of ${a.n} models show no rain`))}
 if(c){const sp=f=>{const v=['ifs','ai','icon','gfs','ukmo'].map(m=>c[m]&&c[m][f]&&c[m][f][i]).filter(x=>x!=null).sort((x,y)=>x-y);if(v.length<2)return null;const w=v.length>=4?v.slice(1,-1):v;return w[w.length-1]-w[0]};
  const dt=Math.max(sp('tmax')??0,sp('tmin')??0);out.push(gu?`તાપમાનમાં મોડેલો વચ્ચે આશરે ${r1(dt)}° ફરક`:`models differ by about ${r1(dt)}° on temperature`)}
 return out.join(' · ')}

// ---- Gujarat district map (real boundaries) ------------------------------------------------
let GEO=null;
// label nudges (degrees lon, lat) where small districts crowd each other
const NUDGE={aravalli:[0.05,0.1],mahisagar:[0.02,-0.06],sabarkantha:[-0.02,0.08],'chhota-udaipur':[-0.14,-0.06],navsari:[-0.1,0],tapi:[0.08,0],gandhinagar:[0,0.02],porbandar:[-0.05,0],'devbhoomi-dwarka':[-0.12,0.12],jamnagar:[0.06,0.04],morbi:[-0.12,0.02],surendranagar:[0.1,0],panchmahal:[-0.06,0],mehsana:[-0.04,0.02]};
const COAST=new Set(['kutch','devbhoomi-dwarka','jamnagar','porbandar','junagadh','gir-somnath','amreli','bhavnagar','morbi','bharuch','surat','navsari','valsad','anand','ahmedabad']);
function drawGuj(){const box=$('map');if(!GEO||!S){box.innerHTML=`<div class="empty">${esc(t('load'))}</div>`;return}
 const W=box.clientWidth||600,H=box.clientHeight||480,k0=Math.cos(22.6*Math.PI/180),x0=68.1,x1=74.55,y0=20.05,y1=24.75;
 const sc=Math.min(W/((x1-x0)*k0),H/(y1-y0)),ox=(W-(x1-x0)*k0*sc)/2,oy=(H-(y1-y0)*sc)/2;
 const P=(lo,la)=>[ox+(lo-x0)*k0*sc,oy+(y1-la)*sc];const M=MET[met],small=W<560,gu=L==='gu';
 let halo='',paths='',top='',labels='',topL='';
 GEO.districts.forEach(g=>{const k=D.findIndex(d=>d.slug===g.slug);if(k<0)return;const v=M.v(k,day),lv=v==null?null:M.lv(k,day),bg=lv==null?'#c9cfcb':MAPC[lv];
  const d=g.rings.map(r=>'M'+r.map(([lo,la])=>P(lo,la).map(n=>n.toFixed(1)).join(',')).join('L')+'Z').join('');
  halo+=`<path d="${d}"/>`;
  const el=`<path d="${d}" fill="${bg}" data-k="${k}" class="${k===sel?'on':''}"><title>${esc(nm(k))}: ${v==null?'—':esc(M.txt(v))} · ${esc(T[L].lv[lv??0])}</title></path>`;
  if(k===sel){const sd=mix(bg,'#000000',.45);top=[6,5,4,3,2,1].map(dy=>`<path d="${d}" class="side" fill="${sd}" transform="translate(0,${dy})"/>`).join('')+el+`<path d="${d}" class="selin"/>`}else paths+=el;
  const nd=NUDGE[g.slug]||[0,0],[lx,ly]=P(g.label[0]+nd[0],g.label[1]+nd[1]),tiny=g.area<0.26,fc=ink(bg),st=fc==='#ffffff'?'rgba(0,0,0,.6)':'rgba(255,255,255,.85)';
  const nameSize=small?9:11,valSize=small?11:14;
  const wd=met==='wind'?(S.data[k].daily.wind_direction_10m_dominant||[])[day]??null:null;
  const val=v==null?'—':M.txt(v),numV=met!=='alert'&&val!=='',T_=(y,fs,fw,tx)=>`<text x="${lx.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="middle" font-size="${fs}" font-weight="${fw}" fill="${fc}" stroke="${st}" stroke-width="3" paint-order="stroke" stroke-linejoin="round">${esc(tx)}</text>`;
  const lb=!small?T_(ly-2,nameSize,600,nm(k))+(numV||lv>0?T_(ly+valSize,valSize,700,numV?val:T[L].lvS[lv]):'')
   :!numV?T_(ly+3,8.5,600,nm(k))
   :tiny?T_(ly-2,8,600,nm(k))+T_(ly+8,10,700,val)
   :T_(ly-2,8,600,nm(k))+T_(ly+9,11,700,val);const arw=wd==null?'':(()=>{const ay=small?(tiny?ly+4:ly+6):ly+valSize-4,ax=lx+(small?(tiny?15:17):22);return `<g transform="translate(${ax.toFixed(1)},${ay.toFixed(1)}) rotate(${(wd+180)%360})"><path d="M0,-7 L4.5,4 L0,1.5 L-4.5,4Z" fill="${fc}" stroke="${st}" stroke-width="1.2"/></g>`})();
  const ic=mapIco(met,k,day,lv),isz=small?13:17,iy=ly-(small?(tiny?13:14):18),ico=!ic?'':ic.startsWith('T:')?THERMO(TCOL[ic.slice(2)],isz,[(lx-isz/2).toFixed(1),(iy-isz+2).toFixed(1)]):`<text x="${lx.toFixed(1)}" y="${iy.toFixed(1)}" text-anchor="middle" font-size="${small?12:16}" class="mico">${ic}</text>`;
  if(k===sel)topL=lb+arw+ico;else labels+=lb+arw+ico});
 const sea=(lo,la,tx,fs)=>{const [x,y]=P(lo,la);return`<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="middle" font-size="${fs}" font-style="italic" class="sea">${esc(tx)}</text>`};
 const [nx,ny]=[W-(small?22:30),small?24:30];
 box.innerHTML=`<svg viewBox="0 0 ${W} ${H}"><defs><filter id="gsh" x="-5%" y="-5%" width="110%" height="110%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0b3a5a" flood-opacity=".25"/></filter></defs>
 <g class="halo" filter="url(#gsh)">${halo}</g><g class="dist">${paths}</g>
 ${sea(69.35,20.75,gu?'અરબી સમુદ્ર':'Arabian Sea',small?11:14)}${sea(69.75,22.62,gu?'કચ્છનો અખાત':'Gulf of Kutch',small?8.5:11)}${sea(72.55,21.35,gu?'ખંભાતનો અખાત':'Gulf of Khambhat',small?8.5:11)}
 <g class="nar" transform="translate(${nx},${ny})"><path d="M0,-13 L6,6 L0,2 L-6,6Z"/><text y="19" text-anchor="middle" font-size="10" font-weight="700">${gu?'ઉ':'N'}</text></g>${labels}<g class="pop">${top}${topL}</g></svg>`;
 $('mapNote').textContent=(met==='wind'?windLine()+' ':'')+(MNOTE[L][met]||'')+' '+t('mapNote');
 windAnim(['wind','rain','fog','tmax'].includes(met)?{mode:met,W,H,P,lv:GEO.districts.map(g=>{const k=D.findIndex(d=>d.slug===g.slug);return k<0?0:met==='rain'?Math.min(1,(rainD(k,day).p>=40?.35:0)+rainD(k,day).mm/40):met==='fog'?[0,.45,1][fogL(k,day)]:met==='tmax'?(HZ.tmax(k,day)>=1?.5+.15*HZ.tmax(k,day):0):1}),paths:GEO.districts.map(g=>g.rings.map(r=>'M'+r.map(([lo,la])=>P(lo,la).map(n=>n.toFixed(1)).join(',')).join('L')+'Z').join('')),pts:GEO.districts.map(g=>{const k=D.findIndex(d=>d.slug===g.slug);return k<0?null:{k,xy:P(g.label[0],g.label[1])}}).filter(Boolean)}:null)}

// ---- Wind: plain-language direction and the moving wind streaks ----------------------------------
const g2=(k,f)=>g(k,f,day)||0;
const DIRF={gu:['ઉત્તર','ઈશાન (ઉત્તર-પૂર્વ)','પૂર્વ','અગ્નિ (દક્ષિણ-પૂર્વ)','દક્ષિણ','નૈઋત્ય (દક્ષિણ-પશ્ચિમ)','પશ્ચિમ','વાયવ્ય (ઉત્તર-પશ્ચિમ)'],en:['north','north-east','east','south-east','south','south-west','west','north-west']};
const dirFull=d=>d==null?'':DIRF[L][Math.round(d/45)%8];
function windLine(){let u=0,v=0,n=0;D.forEach((_,k)=>{const d=g(k,'wind_direction_10m_dominant',day),s=g(k,'wind_speed_10m_max',day);if(d==null||s==null)return;u+=Math.sin(d*Math.PI/180);v+=Math.cos(d*Math.PI/180);n++});
 if(!n)return'';const d=(Math.atan2(u,v)*180/Math.PI+360)%360,agree=Math.hypot(u,v)/n;
 return L==='gu'?(agree>.6?`મોટા ભાગના ગુજરાતમાં પવન ${dirFull(d)} દિશાથી ફૂંકાશે.`:'ગુજરાતમાં જુદા જુદા ભાગમાં પવનની દિશા અલગ રહેશે.')+' તીર પવન જે તરફ જાય છે તે બતાવે છે.'
  :(agree>.6?`Across most of Gujarat the wind will blow from the ${dirFull(d)}.`:'Wind direction varies across Gujarat.')+' Arrows point where the wind is going.'}
let WANIM=null;
function windAnim(o){if(WANIM){cancelAnimationFrame(WANIM.raf);WANIM.obs&&WANIM.obs.disconnect();WANIM.cv&&WANIM.cv.remove();WANIM=null}
 $('map').querySelectorAll('canvas.wcv').forEach(c=>c.remove());
 if(!o)return;const box=$('map'),still=matchMedia('(prefers-reduced-motion: reduce)').matches;if(still)return;
 const dpr=Math.min(2,devicePixelRatio||1),cv=document.createElement('canvas');cv.className='wcv';cv.width=o.W*dpr;cv.height=o.H*dpr;box.appendChild(cv);
 const cx=cv.getContext('2d');cx.scale(dpr,dpr);
 // land mask, to draw streaks white over land and blue-grey over the sea
 const mk=document.createElement('canvas');mk.width=o.W;mk.height=o.H;const mx=mk.getContext('2d');o.paths.forEach((d,j)=>{mx.fillStyle=`rgba(0,0,0,${o.mode==='wind'?1:Math.max(0,Math.min(1,o.lv[j]||0))})`;mx.fill(new Path2D(d))});const land=mx.getImageData(0,0,o.W,o.H).data;
 if(o.mode!=='wind'&&!o.lv.some(v=>v>0)){cv.remove();return}
 const inten=(x,y)=>x>=0&&y>=0&&x<o.W&&y<o.H?land[((y|0)*o.W+(x|0))*4+3]/255:0;
 if(o.mode!=='wind'){fxAnim(o,cv,cx,mk,inten);return}
 const isL=(x,y)=>x>=0&&y>=0&&x<o.W&&y<o.H&&land[((y|0)*o.W+(x|0))*4+3]>0;
 // wind at district centres -> smooth field on a coarse grid (inverse-distance weighting)
 const src=o.pts.map(p=>{const d=g(p.k,'wind_direction_10m_dominant',day),s=g(p.k,'wind_speed_10m_max',day)||0,r=(d??0)*Math.PI/180;return{x:p.xy[0],y:p.xy[1],u:-Math.sin(r)*s,v:Math.cos(r)*s}});
 const GS=16,gw=Math.ceil(o.W/GS)+1,gh=Math.ceil(o.H/GS)+1,FU=new Float32Array(gw*gh),FV=new Float32Array(gw*gh);
 for(let j=0;j<gh;j++)for(let i=0;i<gw;i++){let su=0,sv=0,sw=0;for(const p of src){const d2=(i*GS-p.x)**2+(j*GS-p.y)**2+400,w=1/(d2*d2);su+=p.u*w;sv+=p.v*w;sw+=w}FU[j*gw+i]=su/sw;FV[j*gw+i]=sv/sw}
 const at=(x,y)=>{const i=Math.max(0,Math.min(gw-2,x/GS)),j=Math.max(0,Math.min(gh-2,y/GS)),i0=i|0,j0=j|0,a=i-i0,b=j-j0,q=(F)=>F[j0*gw+i0]*(1-a)*(1-b)+F[j0*gw+i0+1]*a*(1-b)+F[(j0+1)*gw+i0]*(1-a)*b+F[(j0+1)*gw+i0+1]*a*b;return[q(FU),q(FV)]};
 const N=o.W<560?200:380,SP=0.05,P=[];const spawn=p=>{p.x=Math.random()*o.W;p.y=Math.random()*o.H;p.age=Math.random()*80|0;return p};for(let n=0;n<N;n++)P.push(spawn({}));
 let on=true;const st={raf:0,cv,obs:null};
 const step=()=>{if(!on){st.raf=requestAnimationFrame(step);return}
  cx.globalCompositeOperation='destination-out';cx.fillStyle='rgba(0,0,0,.06)';cx.fillRect(0,0,o.W,o.H);cx.globalCompositeOperation='source-over';cx.lineWidth=1.1;cx.lineCap='round';
  const Lp=new Path2D(),Sp=new Path2D();
  for(const p of P){const [u,v]=at(p.x,p.y),nx=p.x+u*SP,ny=p.y+v*SP;(isL(p.x,p.y)?Lp:Sp).moveTo(p.x,p.y);(isL(p.x,p.y)?Lp:Sp).lineTo(nx,ny);p.x=nx;p.y=ny;
   if(++p.age>90||nx<0||ny<0||nx>o.W||ny>o.H||Math.abs(u)+Math.abs(v)<.5)spawn(p),p.age=0}
  cx.strokeStyle='rgba(255,255,255,.9)';cx.stroke(Lp);cx.strokeStyle='rgba(70,110,140,.4)';cx.stroke(Sp);st.raf=requestAnimationFrame(step)};
 if('IntersectionObserver' in window){st.obs=new IntersectionObserver(es=>{on=es[0].isIntersecting});st.obs.observe(box)}
 document.addEventListener('visibilitychange',()=>{on=!document.hidden&&on},{passive:true});
 WANIM=st;st.raf=requestAnimationFrame(step)}
// Rain drops, drifting mist and heat glow, drawn only over the districts that have them.
function fxAnim(o,cv,cx,mk,inten){let on=true;const st={raf:0,cv,obs:null};WANIM=st;
 if('IntersectionObserver' in window){st.obs=new IntersectionObserver(es=>{on=es[0].isIntersecting});st.obs.observe($('map'))}
 const W=o.W,H=o.H,pick=()=>{for(let n=0;n<40;n++){const x=Math.random()*W,y=Math.random()*H,v=inten(x,y);if(v>0&&Math.random()<v)return[x,y,v]}return null};
 if(o.mode==='rain'){const N=W<560?220:420,R=[];for(let n=0;n<N;n++){const p=pick();if(p)R.push({x:p[0],y:p[1]-Math.random()*40,l:6+p[2]*8,v:2.2+Math.random()*1.6,a:Math.random()*30|0})}
  const step=()=>{if(on){cx.clearRect(0,0,W,H);cx.strokeStyle='rgba(225,240,255,.85)';cx.lineWidth=1.2;cx.lineCap='round';cx.beginPath();
   for(const d of R){cx.moveTo(d.x,d.y);cx.lineTo(d.x-d.l*.18,d.y+d.l);d.y+=d.v;d.x-=d.v*.18;if(++d.a>28||inten(d.x,d.y)<=0){const p=pick();if(p){d.x=p[0];d.y=p[1]-10;d.a=0}}}cx.stroke()}
   st.raf=requestAnimationFrame(step)};st.raf=requestAnimationFrame(step);return}
 if(o.mode==='fog'){const N=W<560?28:50,B=[];for(let n=0;n<N;n++){const p=pick();if(p)B.push({x:p[0],y:p[1],r:(W<560?18:28)+Math.random()*22,v:.12+Math.random()*.18,ph:Math.random()*6})}
  const lay=document.createElement('canvas');lay.width=W;lay.height=H;const lx=lay.getContext('2d');let t=0;
  const step=()=>{if(on){t+=.016;lx.clearRect(0,0,W,H);for(const b of B){b.x+=b.v;if(b.x-b.r>W)b.x=-b.r;const a=.38+.12*Math.sin(t+b.ph),gr=lx.createRadialGradient(b.x,b.y,0,b.x,b.y,b.r);gr.addColorStop(0,`rgba(255,255,255,${a})`);gr.addColorStop(1,'rgba(255,255,255,0)');lx.fillStyle=gr;lx.beginPath();lx.arc(b.x,b.y,b.r,0,7);lx.fill()}
   lx.globalCompositeOperation='destination-in';lx.drawImage(mk,0,0);lx.globalCompositeOperation='source-over';cx.clearRect(0,0,W,H);cx.drawImage(lay,0,0)}
   st.raf=requestAnimationFrame(step)};st.raf=requestAnimationFrame(step);return}
 if(o.mode==='tmax'){let t=0;const step=()=>{if(on){t+=.03;cx.clearRect(0,0,W,H);cx.globalAlpha=.18+.14*Math.sin(t);cx.fillStyle='#ffd27a';cx.fillRect(0,0,W,H);cx.globalCompositeOperation='destination-in';cx.globalAlpha=1;cx.drawImage(mk,0,0);cx.globalCompositeOperation='source-over'}
  st.raf=requestAnimationFrame(step)};st.raf=requestAnimationFrame(step)}}

// ---- Why: the numbers behind each alert --------------------------------------------------
function why(k,i,key){const gu=L==='gu',f=Math.round,tn=g(k,'temperature_2m_min',i),tx=g(k,'temperature_2m_max',i),rh=g(k,'relative_humidity_2m_max',i),rl=g(k,'relative_humidity_2m_min',i),dp=g(k,'dew_point_2m_mean',i),w=g(k,'wind_speed_10m_max',i),gs=g(k,'wind_gusts_10m_max',i),wd=g(k,'wind_direction_10m_dominant',i),p=rainD(k,i).p,mm=rainD(k,i).mm,et=g(k,'et0_fao_evapotranspiration',i),sw=g(k,'shortwave_radiation_sum',i),code=dCode(k,i);
 const coast=COAST.has(D[k].slug),seaWind=wd!=null&&wd>=170&&wd<=330,northWind=wd!=null&&(wd>=300||wd<=60),clear=code!=null&&code<=1,spread=tn!=null&&dp!=null?Math.max(0,tn-dp):null,dir=dirTxt(wd);
 const sea=coast&&seaWind?(gu?` ${dir} દિશાનો પવન દરિયા પરથી ભેજવાળી હવા લાવે છે.`:` Winds from the ${dir} bring moist air in from the sea.`):'';
 const clr=clear?(gu?' રાત્રે આકાશ સાફ હોવાથી જમીનની ગરમી ઝડપથી ઊડી જાય છે.':' Clear night skies let the ground lose heat quickly.'):'';
 switch(key){
 case'disease':case'damp':{const fogT=gu?`રાત્રે ભેજ ${f(rh)}% સુધી પહોંચે છે અને તાપમાન ${f(tn)}° સુધી ઘટે છે${spread!=null?`, જે ઝાકળ બિંદુ (${f(dp)}°) થી માત્ર ${r1(spread)}° વધુ છે`:''}; એટલે હવામાંનો ભેજ ઠરીને ધુમ્મસ/ઝાકળ બને છે. પવન હળવો (${f(w)} km/h) હોવાથી હવા ભળતી નથી.${clr}${sea}`
   :`Overnight humidity reaches ${f(rh)}% and the air cools to ${f(tn)}°${spread!=null?`, only ${r1(spread)}° above the dew point (${f(dp)}°)`:''}, so moisture condenses into fog or dew. Winds are light (${f(w)} km/h), so the air does not mix.${clr}${sea}`;
  return fogT+(key==='disease'?(gu?' આવા વાતાવરણમાં પાન લાંબો સમય ભીનાં રહે છે; ત્યારે જીરુંમાં ચરમી અને ઘઉંમાં ગેરુ જેવા ફૂગજન્ય રોગ ફેલાય છે.':' Leaves stay wet for hours in these conditions, which is when fungal diseases such as cumin blight and wheat rust spread.'):'')}
 case'cold':case'frost':return gu?`લઘુતમ તાપમાન ${f(tn)}° સુધી ઘટે છે.${clr}${northWind?` ${dir} દિશાનો પવન ઉત્તર ભારત તરફથી ઠંડી, સૂકી હવા લાવે છે.`:''}${key==='frost'?' 4° કે ઓછા તાપમાને છોડ પર હિમ જામી શકે.':''}`
   :`The minimum falls to ${f(tn)}°.${clr}${northWind?` Winds from the ${dir} bring cool, dry air down from north India.`:''}${key==='frost'?' At 4° or below, frost can form on plants.':''}`;
 case'wind':case'storm':return gu?`પવન ${f(w)} km/h સુધી અને પવનના આંચકા ${f(gs)} km/h સુધી, ${dir} દિશામાંથી.${coast?' ખુલ્લા દરિયાકાંઠે પવનને કોઈ અવરોધ નથી.':''} 15 km/h થી વધુ પવનમાં દવાનાં ટીપાં ઊડીને બીજે જાય છે.`
   :`Winds up to ${f(w)} km/h with gusts of ${f(gs)} km/h, from the ${dir}.${coast?' The open coast leaves nothing to slow the wind.':''} Above about 15 km/h, spray droplets drift away from the crop.`;
 case'rain':case'shower':return gu?`મોડેલ ${f(p)}% શક્યતા અને આશરે ${r1(mm)} મિમી વરસાદ બતાવે છે; ભેજ ${f(rh)}% સુધી.${sea} આ વરસાદ પાછળની મોટી હવામાન પ્રણાલી (જેમ કે પશ્ચિમી વિક્ષેપ કે હળવું દબાણ) IMD ના બુલેટિનમાં જુઓ.`
   :`Forecast models give a ${f(p)}% chance, about ${r1(mm)} mm; humidity up to ${f(rh)}%.${sea} The larger weather system behind it (for example a western disturbance or a low-pressure area) is described in IMD's bulletin.`;
 case'dry':return gu?`ઓછો ભેજ (${f(rl)}%), તેજ તડકો (${r1(sw)} MJ/m²) અને ${f(w)} km/h પવનથી પાક આજે ${r1(et)} મિમી પાણી ગુમાવશે.`:`Low humidity (${f(rl)}%), strong sun (${r1(sw)} MJ/m²) and ${f(w)} km/h wind mean crops lose ${r1(et)} mm of water today.`;
 case'heat':return gu?`મહત્તમ તાપમાન ${f(tx)}°; તેજ તડકો (${r1(sw)} MJ/m²).`:`Maximum ${f(tx)}° under strong sun (${r1(sw)} MJ/m²).`;
 case'good':return gu?`પવન હળવો (${f(w)} km/h), વરસાદની શક્યતા ${f(p)}%, ધુમ્મસ નથી: છાંટેલી દવા પાક પર જ રહે છે.`:`Light wind (${f(w)} km/h), ${f(p)}% rain chance and no fog: spray stays on the crop.`}
 return''}
function renderWhy(){try{renderBul()}catch(e){console.error(e)}}
/* Why a district has its colour in the all-warnings map view: the same rule as the colour itself (hzAll):
   official warnings first, then cold, heat, rain, wind and dense fog. Farm advice (spraying, irrigation) is listed apart. */
function hzWhy(k,i,lg=L){const gu=lg==='gu',f=Math.round,out=[],o=offL(k,i);if(o&&hzOff(k,i)>0)out.push(offTxt(o,lg));
 const tn=g(k,'temperature_2m_min',i),tx=g(k,'temperature_2m_max',i),w=g(k,'wind_speed_10m_max',i),mm=rainD(k,i).mm;
 if((HZ.tmin(k,i)??0)>0&&!(o&&hzOff(k,i,/cold/)>0))out.push(gu?`ઠંડી: લઘુતમ ${f(tn)} ડિગ્રી સેલ્સિયસ`:`Cold: minimum ${f(tn)} °C`);
 if((HZ.tmax(k,i)??0)>0&&!(o&&hzOff(k,i,/heat/)>0))out.push(gu?`ગરમી: મહત્તમ ${f(tx)} ડિગ્રી સેલ્સિયસ`:`Heat: maximum ${f(tx)} °C`);
 if((HZ.rain(k,i)??0)>0&&!(o&&hzOff(k,i,/rain|thunder|hail/)>0))out.push(gu?`ભારે વરસાદ: આશરે ${f(mm)} મિલીમીટર`:`Heavy rain: about ${f(mm)} mm`);
 if((HZ.wind(k,i)??0)>0){const gs=g(k,'wind_gusts_10m_max',i);out.push(gu?`તેજ પવન: ${f(w)} કિલોમીટર પ્રતિ કલાક${gs!=null?`, ઝાટકા ${f(gs)} કિલોમીટર પ્રતિ કલાક સુધી`:''}`:`Strong wind: ${f(w)} km/h${gs!=null?`, gusts up to ${f(gs)} km/h`:''}`)}
 if(fogL(k,i)>=2)out.push(gu?'ગાઢ ધુમ્મસ':'Dense fog');
 return out}
function mapPick(k){const el=$('mapPick');if(!el||!S)return;const gu=L==='gu',lv=hzAll(k,day),why=hzWhy(k,day),farm=(fullAlerts(k,day)||[]).filter(x=>x.key!=='good').map(x=>x.title).slice(0,3);
 el.hidden=false;el.className='mpick sev'+lv;el.innerHTML=`<div style="flex:1 1 220px"><b>📍 ${esc(nm(k))}: ${lv?'⚠️':'✅'} ${esc(T[L].lv[lv])}</b>${why.length?`<div style="font-size:15px;margin-top:3px">${esc(gu?'કારણ: ':'Why: ')}${esc(why.join(' · '))}</div>`:''}${farm.length?`<div style="font-size:14px;color:var(--mut);margin-top:3px">${esc(gu?'ખેતી સલાહ: ':'Farm advice: ')}${esc(farm.join(', '))}</div>`:''}</div>
 <button type="button" id="mpUp">${gu?'આખું બુલેટિન વાંચો ↑':'Read the bulletin ↑'}</button>`;$('mpUp').onclick=()=>$('top').scrollIntoView({behavior:'smooth'})}
/* under the map: one plain sentence per kind of warning for the chosen day, the districts it covers, and its source.
   Official (IMD / SACHET) warnings first; then the forecast model's own cold, heat, rain, wind and fog levels. */
const WSEN={'cold wave':['શીતલહેરની શક્યતા છે','a cold wave is likely'],'cold day':['દિવસે પણ ભારે ઠંડી (ઠંડો દિવસ) રહેશે','a cold day is likely'],
 'heat wave':['લૂ (હીટવેવ)ની શક્યતા છે','a heat wave is likely'],'fog':['ગાઢ ધુમ્મસની શક્યતા છે','dense fog is likely'],
 'very heavy rain':['અતિ ભારે વરસાદની શક્યતા છે','very heavy rain is likely'],'heavy rain':['ભારે વરસાદની શક્યતા છે','heavy rain is likely'],
 'hail':['કરા પડવાની શક્યતા છે','hail is possible'],'thunderstorm':['ગાજવીજ સાથે વરસાદની શક્યતા છે','thunderstorms are likely'],'strong wind':['ઝડપી પવન ફૂંકાશે','strong winds will blow'],
 m_tmin:['ઠંડી વધુ રહેશે','it will be very cold'],m_tmax:['ગરમી વધુ રહેશે','it will be very hot'],m_rain:['ભારે વરસાદની શક્યતા છે','heavy rain is possible'],
 m_wind:['ઝડપી પવન ફૂંકાશે','strong winds will blow'],m_fog:['ગાઢ ધુમ્મસની શક્યતા છે','dense fog is likely']};
function mapWhy(){const el=$('mapWhy');if(!el||!S)return;const gu=L==='gu';if(met!=='alert'){el.hidden=true;return}
 const dt=S.data[0].daily.time[day],z=dt?parseLocal(dt):null,WD=gu?['રવિવાર','સોમવાર','મંગળવાર','બુધવાર','ગુરુવાર','શુક્રવાર','શનિવાર']:['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],
  MF=gu?['જાન્યુઆરી','ફેબ્રુઆરી','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઓગસ્ટ','સપ્ટેમ્બર','ઓક્ટોબર','નવેમ્બર','ડિસેમ્બર']:['January','February','March','April','May','June','July','August','September','October','November','December'];
 const when=day===0?(gu?'આજે':'Today'):day===1?(gu?'આવતીકાલે':'Tomorrow'):z?(gu?`${WD[z.getDay()]}, ${z.getDate()} ${MF[z.getMonth()]}ના રોજ`:`On ${WD[z.getDay()]}, ${z.getDate()} ${MF[z.getMonth()]}`):'';
 const G={},add=(key,src,lv,k,q)=>{const x=G[key+'|'+src]=G[key+'|'+src]||{key,src,lv:0,ks:new Set(),q:false};x.lv=Math.max(x.lv,lv);x.ks.add(k);x.q=x.q||q};
 D.forEach((_,k)=>{const o=offL(k,day);if(o)o.items.forEach(x=>{if(WSEN[x.ty])add(x.ty,x.src,x.l,k,!!x.q)});
  const has=re=>o&&o.items.some(x=>re.test(x.ty));
  [['tmin',/cold/],['tmax',/heat/],['rain',/rain|thunder|hail/],['wind',/wind/]].forEach(([m,re])=>{const v=HZ[m](k,day)??0;if(v>0&&!has(re))add('m_'+m,'model',v,k,false)});
  if(fogL(k,day)>=2&&!has(/fog/))add('m_fog','model',2,k,false)});
 const list=ks=>{const n=[...ks].map(k=>nm(k));return n.length===1?n[0]:gu?n.slice(0,-1).join(', ')+' અને '+n[n.length-1]:n.slice(0,-1).join(', ')+' and '+n[n.length-1]};
 const rows=Object.values(G).sort((a,b)=>(a.src==='model')-(b.src==='model')||b.lv-a.lv||b.ks.size-a.ks.size);
 el.hidden=false;el.innerHTML=rows.length?rows.map(x=>{const w=WSEN[x.key],src=x.src==='model'?(gu?'આગાહી મોડેલ (ECMWF)':'forecast model (ECMWF)'):x.src==='SACHET'?'NDMA SACHET':'IMD';
  return `<p class="mwl sev${x.lv}"><b>${gu?'ચેતવણી':'Warning'}:</b> ${esc(gu?`${when} ${list(x.ks)} જિલ્લામાં ${x.q?'છૂટાછવાયા સ્થળે ':''}${w[0]}.`:`${when} ${w[1]} in ${list(x.ks)}${x.q?' (isolated places)':''}.`)}<br><small>${esc(gu?'સ્રોત: ':'Source: ')}${esc(src)}</small></p>`}).join('')
  :`<p class="mwl sev0">✅ ${esc(gu?`${when} કોઈ જિલ્લામાં હવામાનની ચેતવણી નથી.`:`${when} there is no weather warning in any district.`)}</p>`}

// ---- District colour table ----------------------------------------------------------------
let sortK='name',sortDir=1;
const visCol=v=>v==null?null:v<200?'#d63a2a':v<1000?'#f08a24':v<4000?'#f2d23a':'#cfe8d6';
const DT=[
 {k:'name',v:k=>nm(k),txt:k=>nm(k)},
 {k:'ic',v:k=>dCode(k,day),ic:1},
 {k:'tmin',v:k=>g(k,'temperature_2m_min',day),col:v=>mix('#2b5ea7','#f3d27a',(v-6)/16),f:r1},
 {k:'tmax',v:k=>g(k,'temperature_2m_max',day),col:v=>mix('#f6e7b0','#c8402f',(v-24)/16),f:r1},
 {k:'feel',v:k=>g(k,'apparent_temperature_max',day),col:v=>mix('#f6e7b0','#c8402f',(v-24)/16),f:r1},
 {k:'rainp',v:k=>rainD(k,day).p,col:v=>mix('#f2f6fb','#1f5fa8',v/100),f:r0},
 {k:'rainmm',v:k=>rainD(k,day).mm,col:v=>mix('#f2f6fb','#163f7a',Math.min(1,v/50)),f:r1},
 {k:'wind',v:k=>g(k,'wind_speed_10m_max',day),col:v=>mix('#eef3e6','#4a3d8f',v/40),f:r0},
 {k:'gust',v:k=>g(k,'wind_gusts_10m_max',day),col:v=>mix('#eef3e6','#4a3d8f',v/60),f:r0},
 {k:'dir',v:k=>g(k,'wind_direction_10m_dominant',day),txt:k=>dirTxt(g(k,'wind_direction_10m_dominant',day))},
 {k:'rh',v:k=>g(k,'relative_humidity_2m_max',day),col:v=>mix('#f1f7f5','#17675d',(v-40)/60),f:r0},
 {k:'fog',v:k=>fogL(k,day),col:v=>['#eef2f4','#9fb2bf','#4b6070'][v],txt:k=>T[L].fog[fogL(k,day)]},
 {k:'vis',v:k=>day===0?(S.data[k].current||{}).visibility??null:null,col:visCol,txt:k=>{const v=day===0?(S.data[k].current||{}).visibility:null;return v==null?'—':v>=1000?r1(v/1000)+' km':r0(v)+' m'}},
 {k:'uv',v:k=>g(k,'uv_index_max',day),col:v=>['#7cc47f','#f2d23a','#f39a32','#e04a3a','#8f3f97'][uvLv(Math.round(v))],f:r0},
 {k:'aqi',v:k=>day===0?(S.data[k].aqi||{}).us_aqi??null:null,col:v=>aqiCol[aqiLv(v)],f:v=>v},
 {k:'alert',v:k=>lvl(k,day),col:v=>sevCol[v],txt:k=>advWhy(k,day),tip:k=>advWhy(k,day,1)},
 {k:'conf',v:k=>conf(k,day),col:v=>confCol[v],txt:k=>{const c=conf(k,day);return c==null?'—':T[L].conf[c].split(' ')[L==='gu'?1:0]}}
];
let dMet='temp',dAll=false;
function renderDcl(){}
document.addEventListener('click',e=>{if(!e.target.closest('#dtMore'))return;dAll=!dAll;renderTable();if(!dAll)$('dtable').scrollIntoView({block:'start'})});
function renderTable(){$('dtTitle').textContent=t('dtT');$('dtSub').textContent=t('dtS');if(!S)return;const times=S.data[0].daily.time;
 $('dtDay').innerHTML=times.map((d,i)=>`<button class="chip" type="button" data-day="${i}" aria-pressed="${i===day}">${esc(i===0?t('today'):dlab(d))}</button>`).join('');try{renderDcl()}catch(e){}
 const dc=T[L].dc;$('dt').querySelector('thead').innerHTML='<tr>'+DT.map(c=>`<th data-sort="${c.k}"${sortK===c.k?` aria-sort="${sortDir>0?'ascending':'descending'}"`:''}>${(c.k==='tmin'?THERMO(TCOL.cold,16)+' ':c.k==='tmax'?THERMO(TCOL.hot,16)+' ':'')+esc(dc[c.k])}</th>`).join('')+'</tr>';
 const col=DT.find(c=>c.k===sortK)||DT[0];const rows=D.map((_,k)=>k).sort((a,b)=>{const x=col.v(a),y=col.v(b);if(x==null)return 1;if(y==null)return-1;return(typeof x==='string'?x.localeCompare(y,L):x-y)*sortDir});
 let show=dAll?rows:rows.slice(0,5);if(!dAll&&!show.includes(sel))show=show.concat([sel]);
 $('dtMore').textContent=dAll?(L==='gu'?'ઓછા જિલ્લા બતાવો ▴':'Show fewer ▴'):(L==='gu'?`બધા ${D.length} જિલ્લા જોવા અહીં ક્લિક કરો ▾`:`See all ${D.length} districts ▾`);
 $('dt').querySelector('tbody').innerHTML=show.map(k=>`<tr data-k="${k}"${k===sel?' class="on"':''}>`+DT.map(c=>{if(c.ic){const code=c.v(k);return `<td class="ic" title="${esc(wtxt(code))}"><svg><use href="#${icon(code,1)}"/></svg></td>`}
  const v=c.v(k),bg=c.col&&v!=null?c.col(v):null,tx=c.txt?c.txt(k):(v==null?'—':c.f(v));return `<td${bg?` style="background:${bg};color:${ink(bg)}"`:''}${c.tip?` title="${esc(c.tip(k))}"`:''}>${esc(tx)}</td>`}).join('')+'</tr>').join('');
 $('dtLeg').innerHTML=`<span><i style="background:#2b5ea7"></i>${L==='gu'?'ઠંડું':'Cold'}</span><span><i style="background:#c8402f"></i>${L==='gu'?'ગરમ':'Hot'}</span><span><i style="background:#1f5fa8"></i>${L==='gu'?'વરસાદ':'Rain'}</span><span><i style="background:#4a3d8f"></i>${L==='gu'?'પવન':'Wind'}</span><span><i style="background:#4b6070"></i>${L==='gu'?'ધુમ્મસ':'Fog'}</span>`+(day>0?`<span>${L==='gu'?'દૃશ્યતા અને AQI ફક્ત આજ માટે.':'Visibility and AQI are for today only.'}</span>`:'')}

// ---- Written bulletin (template text from the numbers; an editor should check it) ----------
const CITIES=[10,29,20,17,25,16,5,23];
function listN(ks){const n=ks.map(nm);if(n.length<=1)return n.join('');return n.slice(0,-1).join(', ')+(L==='gu'?' અને ':' and ')+n[n.length-1]}
/* "How long will the cold last?": turning points (1.5 °C or more) in the night minimum over the 16-day forecast,
   told as at most three plain phases. Only in the cold months (November to February). */
function coldWhen(T,a,gu,st){const n=Math.min(T.length,a.length)-1;if(n<3||a.slice(0,n+1).some(v=>v==null))return'';const mo=istNow().getMonth()+1;if(mo>2&&mo<11)return'';
 const th=1.5,R=Math.round,MF=gu?['જાન્યુઆરી','ફેબ્રુઆરી','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઓગસ્ટ','સપ્ટેમ્બર','ઓક્ટોબર','નવેમ્બર','ડિસેમ્બર']:['January','February','March','April','May','June','July','August','September','October','November','December'];
 const D=j=>{const z=parseLocal(T[j]);return z?`${z.getDate()} ${MF[z.getMonth()]}`:''},dg=v=>gu?`${R(v)} ડિગ્રી સેલ્સિયસ`:`${R(v)} °C`,lab=gu?(st?'રાજ્યનું સરેરાશ લઘુતમ તાપમાન':'રાત્રિનું લઘુતમ તાપમાન'):(st?'state average minimum':'night minimum');
 const raw=a;a=a.map((v,i)=>{const w=raw.slice(Math.max(0,i-1),Math.min(n,i+1)+1);return w.reduce((s,y)=>s+y,0)/w.length});a[0]=raw[0];/* 3-day smoothing, today as it is */
 const pv=[0];let dir=0,ex=0;for(let i=1;i<=n;i++){if(dir===0){if(a[i]-a[0]>=th){dir=1;ex=i}else if(a[0]-a[i]>=th){dir=-1;ex=i}}
  else if(dir===1){if(a[i]>=a[ex])ex=i;else if(a[ex]-a[i]>=th){pv.push(ex);dir=-1;ex=i}}else{if(a[i]<=a[ex])ex=i;else if(a[i]-a[ex]>=th){pv.push(ex);dir=1;ex=i}}}
 if(dir!==0)pv.push(ex);
 for(let i=1;i<pv.length-1;)if(pv[i+1]-pv[i]<2&&pv[i+1]!==n){pv.splice(i,2)}else i++;
 if(pv.length<2){const lo=Math.min(...a.slice(0,n+1)),hi=Math.max(...a.slice(0,n+1));return gu?`આગાહી મુજબ ${D(n)} સુધી ઠંડી લગભગ આવી જ રહેશે; ${lab} ${R(lo)} થી ${dg(hi)} વચ્ચે રહેશે.`:`The cold stays much the same until ${D(n)}; the ${lab} stays between ${R(lo)} and ${dg(hi)}.`}
 const out=[];for(let s=0;s<Math.min(3,pv.length-1);s++){const p=pv[s],q=pv[s+1],up=a[q]>a[p],end=q===n;
  if(s===0)out.push(gu?(up?`આગાહી મુજબ ${D(q)} સુધી ઠંડી ધીમે ધીમે ઘટશે (${lab} ${R(a[p])} થી વધીને ${dg(a[q])} થશે).`:`આગાહી મુજબ ${D(q)} સુધી ઠંડી વધશે (${lab} ${R(a[p])} થી ઘટીને ${dg(a[q])} થશે).`)
   :(up?`The cold eases until ${D(q)} (${lab} rising from ${R(a[p])} to ${dg(a[q])}).`:`It gets colder until ${D(q)} (${lab} falling from ${R(a[p])} to ${dg(a[q])}).`));
  else out.push(gu?(up?(end?`${D(p+1)}થી ઠંડી ફરી ઘટશે.`:`${D(p+1).split(' ')[1]===D(q).split(' ')[1]?D(p+1).split(' ')[0]:D(p+1)} થી ${D(q)} દરમિયાન ઠંડી ફરી થોડી ઘટશે.`):`${D(p+1)}થી ઠંડી ફરી વધશે${end?'':`, અને ${D(q)}ની આસપાસ સૌથી વધુ ઠંડી (${dg(a[q])}) પડશે`}.`)
   :(up?`From ${D(p+1)} it eases again${end?'':` until ${D(q)}`}.`:`From ${D(p+1)} it turns colder again${end?'':`, coldest around ${D(q)} (${dg(a[q])})`}.`))}
 if(pv[pv.length-1]>7||n>7)out.push(gu?'એક અઠવાડિયાથી આગળની આગાહીમાં ફેરફાર થઈ શકે છે.':'Forecasts beyond a week can change.');
 return out.join(' ')}
function bulletin(){const capL=(ks,n=6)=>ks.length<=n?listN(ks):(L==='gu'?`${ks.slice(0,n).map(nm).join(', ')} સહિત ${ks.length} જિલ્લા`:`${ks.length} districts (including ${ks.slice(0,n).map(nm).join(', ')})`);const idx=D.map((_,k)=>k),gu=L==='gu',f=x=>Math.round(x);
 const by=(fld,dir,i=0)=>idx.reduce((b,k)=>g(k,fld,i)!=null&&(b==null||(dir<0?g(k,fld,i)<g(b,fld,i):g(k,fld,i)>g(b,fld,i)))?k:b,null);
 const hot=by('temperature_2m_max',1),cold=by('temperature_2m_min',-1),hotL=by('temperature_2m_max',-1),coldH=by('temperature_2m_min',1);
 const rainK=idx.filter(k=>(rainD(k,0).p)>=40),fogK=idx.filter(k=>fogL(k,0)>=1||fogL(k,1)>=1),windK=by('wind_speed_10m_max',1);
 const aqK=idx.filter(k=>((S.data[k].aqi||{}).us_aqi||0)>100);
 const avgMin=i=>idx.reduce((s,k)=>s+(g(k,'temperature_2m_min',i)||0),0)/idx.length,dN=Math.min(3,S.data[0].daily.time.length-1),dm=avgMin(dN)-avgMin(0);
 const rainLater=idx.filter(k=>[1,2,3].some(i=>(rainD(k,i).p)>=40));
 const rainLoc=idx.filter(k=>!rainK.includes(k)&&(rainD(k,0).p>=15||rainD(k,0).mm>=0.5));
 const date=dlab(S.data[0].daily.time[0],{weekday:'long',day:'numeric',month:'long'}),dayN=dlab(S.data[0].daily.time[dN],{weekday:'long'});
 const mx=k=>f(g(k,'temperature_2m_max',0)),mn=k=>f(g(k,'temperature_2m_min',0));
 const o=[];
 o.push(gu?`${date}. ${rainK.length?`${capL(rainK)}માં વરસાદની શક્યતા છે; બાકીના ગુજરાતમાં હવામાન સૂકું રહેશે.`:(rainLoc.length?`મોટા ભાગના ગુજરાતમાં હવામાન સૂકું રહેશે, પણ ${capL(rainLoc)}માં છૂટાછવાયા હળવા વરસાદની થોડી શક્યતા છે.`:'આખા ગુજરાતમાં હવામાન સૂકું રહેવાની ધારણા છે.')}${rainK.length&&rainLoc.length?` ${capL(rainLoc)}માં પણ હળવા વરસાદની થોડી શક્યતા છે.`:''} દિવસનું મહત્તમ તાપમાન ${mx(hotL)} થી ${mx(hot)} ડિગ્રી સેલ્સિયસ વચ્ચે રહેશે, અને સૌથી વધુ ગરમી ${nm(hot)}માં રહેશે. રાત્રિનું લઘુતમ તાપમાન ${mn(cold)} થી ${mn(coldH)} ડિગ્રી સેલ્સિયસ વચ્ચે રહેશે, અને સૌથી વધુ ઠંડી ${nm(cold)}માં (${mn(cold)} ડિગ્રી સેલ્સિયસ) પડશે.`
  :`${date}. ${rainK.length?`Rain is possible in ${capL(rainK)}; the rest of Gujarat stays dry.`:(rainLoc.length?`Mostly dry across Gujarat, but a little light rain is possible in ${capL(rainLoc)}.`:'Dry weather is expected across Gujarat.')}${rainK.length&&rainLoc.length?` A little light rain is also possible in ${capL(rainLoc)}.`:''} Daytime temperatures will range from ${mx(hotL)}° to ${mx(hot)}°, highest in ${nm(hot)}. Nights: ${mn(cold)}° to ${mn(coldH)}°, coldest in ${nm(cold)} (${mn(cold)}°).`);
 {const ib=imdbBul(gu);if(ib)o.push(ib)}
 o.push(fogK.length?(gu?`ધુમ્મસ: ${capL(fogK)}માં વહેલી સવારે ધુમ્મસ કે ઝાકળની શક્યતા છે, એટલે વાહનચાલકોએ સાવચેતી રાખવી.`:`Fog: mist or fog is possible in the early morning in ${capL(fogK)}. Drivers should take care.`):(gu?'ધુમ્મસ: ક્યાંય ખાસ ધુમ્મસની શક્યતા નથી.':'No significant fog is expected.'));
 o.push(gu?(()=>{const sw=idx.filter(k=>(HZ.wind(k,0)??0)>0),gk=by('wind_gusts_10m_max',1);return sw.length?`પવન: ${capL(sw)}માં ઝડપી પવન ફૂંકાશે. સૌથી ઝડપી પવન ${nm(gk)}માં રહેશે, જ્યાં ઝાટકા ${f(g(gk,'wind_gusts_10m_max',0))} કિલોમીટર પ્રતિ કલાક સુધી પહોંચી શકે છે.`:`પવન: મોટા ભાગના વિસ્તારમાં પવન હળવો રહેશે. સૌથી વધુ પવન ${nm(windK)}માં રહેશે: ઝડપ ${f(g(windK,'wind_speed_10m_max',0))} કિલોમીટર પ્રતિ કલાક સુધી, અને ઝાટકા ${f(g(windK,'wind_gusts_10m_max',0))} કિલોમીટર પ્રતિ કલાક સુધી.`})():`Wind: mostly light; strongest in ${nm(windK)} (up to ${f(g(windK,'wind_speed_10m_max',0))} km/h, gusts ${f(g(windK,'wind_gusts_10m_max',0))} km/h).`);
 o.push(aqK.length?(gu?`હવાની ગુણવત્તા: ${capL(aqK)}માં હવાની ગુણવત્તાનો આંક (AQI) 100થી વધુ છે. દમ અને હૃદયના દર્દીઓ, બાળકો અને વૃદ્ધોએ બહાર લાંબો સમય કસરત ન કરવી.`:`Air quality: AQI is above 100 in ${capL(aqK)}; people with asthma or heart disease, children and the elderly should limit long outdoor exercise.`):(gu?'હવાની ગુણવત્તા: મોટા ભાગના જિલ્લામાં હવા સંતોષકારક છે.':'Air quality is mostly satisfactory.'));
 const trend=Math.abs(dm)<1.5?(gu?'લગભગ સ્થિર રહેશે':'about steady'):dm>0?(gu?'થોડું વધશે, એટલે ઠંડી થોડી ઘટશે':'rising'):(gu?'ઘટશે, એટલે ઠંડી વધશે':'falling');
 {const X=S.data.map(z=>z.ext).filter(Boolean),T=(X[0]||{}).time||[];const av=T.map((_,i)=>{const v=X.map(x=>(x.temperature_2m_min||[])[i]).filter(v=>v!=null);return v.length===X.length&&v.length?v.reduce((s,y)=>s+y,0)/v.length:null});const cw=X.length===idx.length?coldWhen(T,av,gu,true):'';if(cw)o.push((gu?'ઠંડી ક્યાં સુધી? ':'How long will the cold last? ')+cw)}
 o.push(gu?`આગામી દિવસો: ${rainLater.length?`${capL(rainLater)}માં વરસાદની શક્યતા છે.`:'આગામી ત્રણ દિવસમાં વરસાદની કોઈ ખાસ શક્યતા નથી.'}`
  :`Coming days: night temperatures ${trend} (state average minimum ${f(avgMin(0))}° today, ${f(avgMin(dN))}° by ${dayN}). ${rainLater.length?`Rain possible in ${capL(rainLater)}.`:'No significant rain expected.'}`);
 // Cities: a short summary first, then one compact line per city with anything special about it.
 const CI=CITIES.map(k=>({k,a:(S.data[k].aqi||{}).us_aqi,cd:dCode(k,0),rp:f(rainD(k,0).p),uv:f(g(k,'uv_index_max',0)||0),fg:Math.max(fogL(k,0),fogL(k,1))}));
 const clr=CI.filter(x=>x.cd<=1),wet=CI.filter(x=>x.rp>=40),cl=CI.reduce((a,b)=>mn(b.k)<mn(a.k)?b:a),ht=CI.reduce((a,b)=>mx(b.k)>mx(a.k)?b:a),L2=xs=>listN(xs.map(x=>x.k)),one=(x,fn)=>CI.filter(y=>fn(y.k)===fn(x.k)).length===1;
 const cs=gu?[(clr.length===CI.length?'આજે બધાં મોટાં શહેરોમાં આકાશ ચોખ્ખું રહેશે.':clr.length?`આજે ${L2(clr)}માં આકાશ ચોખ્ખું રહેશે, જ્યારે બાકીનાં શહેરોમાં થોડાં વાદળ રહેશે.`:'આજે મોટાં શહેરોમાં વાદળછાયું વાતાવરણ રહેશે.')+(wet.length?` ${L2(wet)}માં વરસાદની શક્યતા છે.`:' ક્યાંય વરસાદની શક્યતા નથી.'),
   `શહેરોમાં સવારનું તાપમાન ${mn(cl.k)} થી ${Math.max(...CI.map(x=>mn(x.k)))} ડિગ્રી સેલ્સિયસ, અને બપોરનું તાપમાન ${Math.min(...CI.map(x=>mx(x.k)))} થી ${mx(ht.k)} ડિગ્રી સેલ્સિયસ વચ્ચે રહેશે.${one(cl,mn)?` સૌથી ઠંડી સવાર ${nm(cl.k)}માં રહેશે.`:''}${one(ht,mx)?` સૌથી ગરમ બપોર ${nm(ht.k)}માં રહેશે.`:''}`]
  :[(clr.length===CI.length?'Clear skies in all the big cities today':clr.length?`Clear skies in ${L2(clr)}; some cloud elsewhere`:'Cloudy in the big cities today')+(wet.length?`; rain is possible in ${L2(wet)}.`:', and no rain expected anywhere.'),
   `Mornings ${mn(cl.k)}° to ${Math.max(...CI.map(x=>mn(x.k)))}°, afternoons ${Math.min(...CI.map(x=>mx(x.k)))}° to ${mx(ht.k)}°.${one(cl,mn)?` Coldest morning in ${nm(cl.k)}.`:''}${one(ht,mx)?` Warmest afternoon in ${nm(ht.k)}.`:''}`];
 const c=CI.map(x=>{const k=x.k,ex=[];
  if(gu){if(x.cd>=2&&x.cd<=3&&clr.length)ex.push(x.cd===2?'થોડાં વાદળ રહેશે':'આકાશ વાદળછાયું રહેશે');if(x.rp>=20)ex.push(`વરસાદની ${x.rp} ટકા શક્યતા છે`);if(x.fg>=2)ex.push('સવારે ધુમ્મસ રહેશે');else if(x.fg===1)ex.push('સવારે ઝાકળ પડશે');if(x.uv>=8)ex.push(`તડકો તેજ રહેશે (UV આંક ${x.uv})`);if(x.a!=null&&x.a>100)ex.push(`હવાની ગુણવત્તા ${T.gu.aqiC[aqiLv(x.a)]} છે (AQI ${x.a})`);
   const jn=a=>a.length>1?a.slice(0,-1).join(', ')+' અને '+a[a.length-1]:a[0];return `${nm(k)}માં સવારે ${mn(k)} અને બપોરે ${mx(k)} ડિગ્રી સેલ્સિયસ તાપમાન રહેશે${ex.length?'; '+jn(ex):''}.`}
  if(x.cd>=2&&x.cd<=3&&clr.length)ex.push(x.cd===2?'some cloud':'cloudy');if(x.rp>=20)ex.push(`${x.rp}% chance of rain`);if(x.fg>=2)ex.push('morning fog');else if(x.fg===1)ex.push('morning dew');if(x.uv>=8)ex.push(`strong sun (UV ${x.uv})`);if(x.a!=null&&x.a>100)ex.push(`air ${T.en.aqiC[aqiLv(x.a)]} (AQI ${x.a})`);
  return `${nm(k)}: ${mn(k)}° morning, ${mx(k)}° afternoon${ex.length?'; '+ex.join(', '):''}.`});
 const has=key=>idx.filter(k=>advs(k,0).includes(key));
 const windF=[...has('wind'),...has('storm')],dis=[...has('disease'),...has('damp')],cld=[...has('cold'),...has('frost')],good=has('good');
 const et=idx.reduce((s,k)=>s+(g(k,'et0_fao_evapotranspiration',0)||0),0)/idx.length,r30=idx.reduce((s,k)=>s+((S.data[k].past30||{}).rain_mm||0),0)/idx.length;
 const fm=[],hrI=istNow().getHours(),spG=hrI<10?' દવા સવારે ઝાકળ સુકાય પછી છાંટવી.':hrI<17?' આજે છાંટવી હોય તો સાંજે છાંટવી, નહીં તો કાલે સવારે ઝાકળ સુકાય પછી.':' આજે હવે છંટકાવ ન કરવો; કાલે સવારે ઝાકળ સુકાય પછી છાંટવી.',spE=hrI<10?' Spray after the morning dew dries.':hrI<17?' If spraying today, do it in the evening; otherwise tomorrow morning after the dew dries.':' Not today any more — spray tomorrow morning after the dew dries.';
 fm.push(gu?(windF.length?`દવાનો છંટકાવ: ${capL(windF)}માં પવનને કારણે આજે છંટકાવ ટાળવો. ${good.length} જિલ્લામાં આજનો દિવસ ખેતીકામ માટે અનુકૂળ છે.`:`દવાનો છંટકાવ: મોટા ભાગના જિલ્લામાં પવન હળવો છે, અને ${good.length} જિલ્લામાં આજનો દિવસ ખેતીકામ માટે અનુકૂળ છે.${spG}`)
  :(windF.length?`Spraying: avoid spraying in ${capL(windF)} because of wind; ${good.length} districts have a good day for field work.`:`Spraying: winds are light in most districts; ${good.length} districts have a good day for field work.${spE}`));
 if(dis.length)fm.push(gu?`રોગ પર નજર: ${capL(dis)}માં ધુમ્મસ અને ભેજને કારણે જીરામાં ચરમી (કાળિયો) અને ઘઉંમાં ગેરુ રોગનું જોખમ છે. દવા છાંટતાં પહેલાં કૃષિ વિજ્ઞાન કેન્દ્રની સલાહ લેવી.`:`Disease watch: fog or humidity in ${capL(dis)} raises the risk of blight in cumin and rust in wheat. Ask your Krishi Vigyan Kendra before spraying.`);
 if(cld.length)fm.push(gu?`ઠંડી: ${capL(cld)}માં રાત્રે તાપમાન 10 ડિગ્રી સેલ્સિયસ કે તેથી ઓછું રહેશે, એટલે પશુઓ અને ધરુવાડિયાનું ઠંડીથી રક્ષણ કરવું.`:`Cold: nights at or below 10°C in ${capL(cld)}; protect livestock and nurseries.`);
 fm.push(gu?`પાણી: જમીન અને પાકમાંથી રોજ સરેરાશ ${r1(et)} મિલીમીટર પાણી ઊડી જાય છે. ${rainLater.length||rainK.length?'કેટલાક જિલ્લામાં વરસાદની શક્યતા હોવાથી પિયત આપતાં પહેલાં આગાહી જોવી.':'વરસાદની શક્યતા ન હોવાથી પાકની અવસ્થા પ્રમાણે પિયતનું આયોજન કરવું.'} ${r30<0.5?'છેલ્લા 30 દિવસમાં વરસાદ પડ્યો નથી.':`છેલ્લા 30 દિવસમાં સરેરાશ ${r1(r30)} મિલીમીટર વરસાદ પડ્યો છે.`}`
  :`Water: evaporation averages ${r1(et)} mm/day. ${rainLater.length||rainK.length?'Rain is possible in some districts, so check the forecast before irrigating.':'With no rain expected, plan irrigation by crop stage.'} Average rain in the last 30 days: ${r1(r30)} mm.`);
 fm.push(gu?'આ સામાન્ય માર્ગદર્શન છે; તેને IMDની કૃષિ-હવામાન સલાહ અને સ્થાનિક ખેતીવાડી અધિકારીની સલાહ સાથે સરખાવી લેવું.':'This is general guidance; check it against IMD agromet advisories and your local agriculture officer.');
 if(gu){const cl=x=>gTxt(x).replace(/(\d{1,2}):(\d\d)\s*(AM|PM)/g,(m,h,mi,ap)=>{h=+h;const w=ap==='AM'?(h<5||h===12?'રાત્રે':'સવારે'):(h===12||h<4?'બપોરે':h<8?'સાંજે':'રાત્રે');return `${w} ${h}:${mi} વાગ્યા`}).replace(/(\d) ડિસેમ્બર ([^\s,.]*?(?:રાત્રે|સવારે|બપોરે|સાંજે))/g,'$1 ડિસેમ્બરે $2').replace(/ન જવાની સલાહ\./g,'ન જવાની સલાહ આપવામાં આવી છે.').replace(/(\d) (ડિસેમ્બર|જાન્યુઆરી|ફેબ્રુઆરી|માર્ચ|એપ્રિલ|મે|જૂન|જુલાઈ|ઓગસ્ટ|સપ્ટેમ્બર|ઓક્ટોબર|નવેમ્બર) (માછીમારોને)/g,'$1 $2ના રોજ $3').replace(/(\d)\s*[–-]\s*(\d+) ડિગ્રી સેલ્સિયસ/g,'$1 થી $2 ડિગ્રી સેલ્સિયસ').replace(/\s*મિમી/g,' મિલીમીટર');[o,c,cs,fm].forEach(a=>a.forEach((x,i)=>a[i]=cl(x)))}
 return {o,c,cs,fm}}
function renderBulletin(){if(!$('bul'))return;$('buTitle').textContent=t('buT');$('buSub').textContent=t('buS');$('buCopy').textContent=t('copy');if(!S)return;
 const b=bulletin(),fold=!!PD;$('bul').innerHTML=(fold?`<details class="bfold"><summary>📢 ${L==='gu'?'આખા ગુજરાતનું આજનું બુલેટિન જુઓ':'Show today\'s bulletin for all Gujarat'}</summary>`:'')+`<div class="bcard" style="--c:var(--band)"><h3>🌤️ ${esc(t('bu1'))}</h3>${b.o.map(p=>`<p>${esc(p)}</p>`).join('')}</div>
 ${MODE==='farm'?'':`<div class="bcard" style="--c:#2f7fd1"><h3>🏙️ ${esc(t('bu2'))}</h3>${b.cs.map(p=>`<p>${esc(p)}</p>`).join('')}<ul>${b.c.map(p=>`<li>${esc(p)}</li>`).join('')}</ul></div>`}
 <div class="bcard" style="--c:var(--mus)"><h3>🌾 ${esc(t('bu3'))}</h3><ul>${b.fm.map(p=>`<li>${esc(p)}</li>`).join('')}</ul></div>`+(fold?'</details>':'')}
const WCH='https://whatsapp.com/channel/0029VbF2trIIHphKmWQ7HA3q';
function bulletinShort(){const b=bulletin(),o=b.o,pick=[o[0],...o.filter(x=>/^\s*(📢\s*)?(IMD|ઠંડી ક્યાં સુધી|How long)/.test(x))].filter(Boolean);
 return '📢 *'+t('buT')+'*\n\n'+pick.map(x=>x.replace(/\s*IMD મુજબ હાલની હવામાન પ્રણાલીઓ:[^\n]*/,'').replace(/^(ઠંડી ક્યાં સુધી\?)/,'*$1*').replace(/^(IMD \([^)]*\):)/,'*$1*')).join('\n\n')+'\n\n👉 *પૂરી આગાહી જોવા માટે નીચેની લિંક પર ક્લિક કરો:*\n'+SITE+'\n\n📲 રોજનું બુલેટિન WhatsApp પર: '+WCH}
function bulletinText(){const b=bulletin();return [t('buT')+' — '+t('brand'),'',t('bu1'),...b.o,'',t('bu2'),...b.cs,...b.c.map(x=>'• '+x),'',t('bu3'),...b.fm.map(x=>'• '+x),'','Data: Open-Meteo, CAMS'].join('\n')}

function capSev(s){return{Extreme:3,Severe:2,Moderate:1,Minor:0}[s]??1}
function until(iso){if(!iso)return'';const d=new Date(iso);if(isNaN(d))return'';const ms=d-Date.now(),hh=Math.round(Math.abs(ms)/36e5);return hh<48?`${hh} ${t('hrs')}`:d.toLocaleString(loc(),{timeZone:'Asia/Kolkata',day:'numeric',month:'short',hour:'numeric'})}
// The official-warnings section appears only while IMD/NDMA have an active warning for Gujarat.
function renderAlerts(){{const sec=$('alertsSec'),hide=!(AL&&AL.ok&&AL.alerts&&AL.alerts.length);if(sec.hidden!==hide){sec.hidden=hide;renderNav()}if(hide)return}$('alTitle').textContent=t('alT');$('alSub').textContent=t('alS');const box=$('alerts');
 const links=`<a href="https://sachet.ndma.gov.in/" target="_blank" rel="noopener">sachet.ndma.gov.in</a> · <a href="https://mausam.imd.gov.in/" target="_blank" rel="noopener">mausam.imd.gov.in</a>`;
 if(!AL){$('alCtl').innerHTML='';box.innerHTML=`<div class="empty">${esc(t('load'))}</div>`;return}
 const checked=`<span class="mut" style="font-size:14px">${esc(t('alChecked'))}: ${esc(new Date(AL.checked_at).toLocaleString(loc(),{timeZone:'Asia/Kolkata',day:'numeric',month:'short',hour:'numeric',minute:'2-digit'}))}</span>`;
 if(!AL.ok){$('alCtl').innerHTML='';box.innerHTML=`<div class="empty">${esc(t('alErr'))} ${links}<br>${checked}</div>`;return}
 const sevs=['all','Extreme','Severe','Moderate','Minor'];
 $('alCtl').innerHTML=sevs.map(s=>{const c=s==='all'?AL.alerts.length:AL.alerts.filter(a=>a.severity===s).length;return `<button class="chip" type="button" data-alf="${s}" aria-pressed="${alF===s}">${esc(s==='all'?t('alAll'):T[L].sev[s])} (${c})</button>`}).join('');
 const list=AL.alerts.filter(a=>alF==='all'||a.severity===alF).sort((a,b)=>capSev(b.severity)-capSev(a.severity));
 if(!list.length){box.innerHTML=`<div class="empty">${esc(t('alNone'))} ${links}<br>${checked}</div>`;return}
 box.innerHTML=list.map(a=>{const s=capSev(a.severity),on=a.onset&&new Date(a.onset)>Date.now();const safe=/^https?:\/\//.test(a.link||'')?a.link:null;
  return `<article class="al sev${s}"><header><h3>${esc(a.headline||a.event)}</h3><span>${a.src?`<span class="offi" style="margin-right:6px">${esc(a.src)}</span>`:''}<span class="badge sev${s}">${esc(T[L].sev[a.severity]||a.severity||'')}</span></span></header>
  <dl><div><dt>${esc(t('f').area)}</dt><dd>${esc(a.area||'—')}</dd></div><div><dt>${esc(t('f').urg)}</dt><dd>${esc(a.urgency||'—')}</dd></div>
  <div><dt>${esc(on?t('f').from:t('f').to)}</dt><dd>${esc(on?t('startsIn')+' '+until(a.onset):a.expires?t('endsIn')+' '+until(a.expires):'—')}</dd></div><div><dt>${esc(t('f').by)}</dt><dd>${esc(a.sender||'—')}</dd></div></dl>
  ${a.description?`<p>${esc(a.description)}</p>`:''}${a.instruction?`<p><b>${esc(a.instruction)}</b></p>`:''}${safe?`<p><a href="${esc(safe)}" target="_blank" rel="noopener">${esc(t('src'))}</a></p>`:''}</article>`}).join('')+`<div>${checked}</div>`}

const BAS={'North Indian Ocean':'ઉત્તર હિંદ મહાસાગર (અરબી સમુદ્ર / બંગાળની ખાડી)','West Pacific':'પશ્ચિમ પ્રશાંત મહાસાગર','East/Central Pacific':'પૂર્વ/મધ્ય પ્રશાંત મહાસાગર','Atlantic':'એટલાન્ટિક મહાસાગર','South-West Indian Ocean':'દક્ષિણ-પશ્ચિમ હિંદ મહાસાગર','Australia / South Pacific':'ઓસ્ટ્રેલિયા / દક્ષિણ પ્રશાંત','Other':'અન્ય'};
const basinName=b=>L==='gu'?(BAS[b]||b):b;
// Official warning centre per basin
const OFF={'North Indian Ocean':['IMD RSMC New Delhi','https://rsmcnewdelhi.imd.gov.in/'],'Atlantic':['US National Hurricane Center','https://www.nhc.noaa.gov/'],'East/Central Pacific':['US National Hurricane Center / CPHC','https://www.nhc.noaa.gov/'],'West Pacific':['JMA (RSMC Tokyo) / JTWC','https://www.jma.go.jp/bosai/map.html#contents=typhoon&lang=en'],'South-West Indian Ocean':['Météo-France La Réunion','https://meteofrance.re/fr/cyclone'],'Australia / South Pacific':['Bureau of Meteorology / Fiji Met','https://www.bom.gov.au/cyclone/'],'Other':['GDACS','https://www.gdacs.org/']};
const KIND={'North Indian Ocean':['ચક્રવાત','Cyclone'],'South-West Indian Ocean':['ચક્રવાત','Cyclone'],'Australia / South Pacific':['ચક્રવાત','Cyclone'],'Atlantic':['હરિકેન','Hurricane'],'East/Central Pacific':['હરિકેન','Hurricane'],'West Pacific':['ટાયફૂન','Typhoon'],'Other':['ચક્રવાત','Tropical cyclone']};
// Approximate category from wind (km/h). IMD scale for the North Indian Ocean, Saffir-Simpson elsewhere.
function category(w,basin){if(w==null)return'';const gu=L==='gu';
 if(basin==='North Indian Ocean'){const c=[[221,'સુપર ચક્રવાતી તોફાન','Super Cyclonic Storm'],[166,'અત્યંત તીવ્ર ચક્રવાતી તોફાન','Extremely Severe Cyclonic Storm'],[118,'અતિ તીવ્ર ચક્રવાતી તોફાન','Very Severe Cyclonic Storm'],[89,'તીવ્ર ચક્રવાતી તોફાન','Severe Cyclonic Storm'],[62,'ચક્રવાતી તોફાન','Cyclonic Storm'],[50,'ડીપ ડિપ્રેશન','Deep Depression'],[0,'ડિપ્રેશન','Depression']].find(x=>w>=x[0]);return gu?c[1]:c[2]}
 const c=[[252,'કેટેગરી 5','Category 5'],[209,'કેટેગરી 4','Category 4'],[178,'કેટેગરી 3','Category 3'],[154,'કેટેગરી 2','Category 2'],[119,'કેટેગરી 1','Category 1'],[63,'ઉષ્ણકટિબંધીય તોફાન','Tropical Storm'],[0,'ઉષ્ણકટિબંધીય ડિપ્રેશન','Tropical Depression']].find(x=>w>=x[0]);return gu?c[1]:c[2]}
const windCol=w=>w==null?'#ccc':w>=178?'#7b1fa2':w>=119?'#d63a2a':w>=89?'#f08a24':w>=62?'#f2c230':'#7cc47f';
function hav(a,b){const R=6371,r=x=>x*Math.PI/180,dl=r(b.lat-a.lat),dn=r(b.lon-a.lon);const h=Math.sin(dl/2)**2+Math.cos(r(a.lat))*Math.cos(r(b.lat))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(h))}
function bearing(a,b){const r=x=>x*Math.PI/180,y=Math.sin(r(b.lon-a.lon))*Math.cos(r(b.lat)),x=Math.cos(r(a.lat))*Math.sin(r(b.lat))-Math.sin(r(a.lat))*Math.cos(r(b.lat))*Math.cos(r(b.lon-a.lon));return(Math.atan2(y,x)*180/Math.PI+360)%360}
const ll=(la,lo)=>la==null?'—':`${Math.abs(la).toFixed(1)}°${la>=0?'N':'S'} ${Math.abs(lo).toFixed(1)}°${lo>=0?'E':'W'}`;
const utcT=s=>{if(!s)return'—';const d=new Date(s.replace('Z',':00Z'));return isNaN(d)?s:d.toLocaleString(loc(),{timeZone:'Asia/Kolkata',weekday:'short',day:'numeric',month:'short',hour:'numeric',timeZone:'Asia/Kolkata'})+' IST'};
const fmtPop=n=>n>=1e6?(n/1e6).toFixed(1)+(L==='gu'?' મિલિયન':' million'):n>=1e3?Math.round(n/1e3)+(L==='gu'?' હજાર':' thousand'):String(n);
let cySel=null;
function storms(){if(!CY||!CY.ok)return[];const pri=s=>s.basin==='North Indian Ocean'?0:1;return CY.storms.filter(s=>(cyB==='all'||s.basin==='North Indian Ocean')&&!(s.to&&Date.now()-new Date(/Z|[+-]\d\d:?\d\d$/.test(s.to)?s.to:s.to+'Z')>12*36e5)).sort((a,b)=>pri(a)-pri(b)||(b.max_wind_kmh||0)-(a.max_wind_kmh||0))}
function stormInfo(s){const tr=s.track||[],obs=tr.filter(p=>!p.fc),fc=tr.filter(p=>p.fc),cur=obs[obs.length-1]||{lat:s.lat,lon:s.lon,wind:null};
 let mv=null;if(obs.length>=2){const a=obs[obs.length-2],b=cur,hrs=(new Date(b.t.replace('Z',':00Z'))-new Date(a.t.replace('Z',':00Z')))/36e5;if(hrs>0){const d=hav(a,b);mv={dir:bearing(a,b),kmh:d/hrs}}}
 const peak=fc.reduce((m,p)=>p.wind!=null&&(!m||p.wind>m.wind)?p:m,null),end=fc[fc.length-1];
 const pop39=Math.max(0,...tr.map(p=>p.pop39||0)),pop74=Math.max(0,...tr.map(p=>p.pop74||0));
 const lands=[...new Set([...tr.map(p=>p.country).filter(Boolean),...(s.affected||[])])];const rainMax=Math.max(0,...fc.map(p=>p.rain_mm||0));
 return{tr,obs,fc,cur,mv,peak,end,pop39,pop74,lands,rainMax}}

function markDist(){document.querySelectorAll('#allD .dlinks a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='/'+D[sel].slug+'/'))}
function renderCyclones(){
 /* shown only while a storm is active in the Arabian Sea or Bay of Bengal; otherwise the section stays hidden */
 {const sec=$('cyclones'),live=!!(CY&&CY.ok&&CY.storms.some(s=>s.basin==='North Indian Ocean'&&!(s.to&&Date.now()-new Date(/Z|[+-]\d\d:?\d\d$/.test(s.to)?s.to:s.to+'Z')>12*36e5)));
  const was=sec.hidden;sec.hidden=!live;if(!live)return;if(was){const a=$('allD');if(a)a.before(sec);try{renderNav()}catch(e){}}}
 $('cyTitle').textContent=t('cyT');$('cySub').textContent=t('cyS');
 $('cyCtl').innerHTML=[['all',t('world')],['nio',t('nio')]].map(([k,l])=>`<button class="chip" type="button" data-cyb="${k}" aria-pressed="${cyB===k}">${esc(l)}</button>`).join('');
 $('cyLeg').innerHTML=t('cyLeg').map((s,i)=>`<span><i style="background:${['#c0392b','#c0392b','#9aa5ae','#f2c230'][i]}${i===1?';opacity:.5':''}"></i>${esc(s)}</span>`).join('');
 const box=$('cyBul');if(!CY){box.innerHTML=`<div class="empty">${esc(t('load'))}</div>`;return}
 if(!CY.ok){box.innerHTML=`<div class="empty">${esc(t('cyErr'))} <a href="https://www.gdacs.org/" target="_blank" rel="noopener">gdacs.org</a></div>`;return}
 const list=storms();if(!list.length){box.innerHTML=`<div class="empty">${esc(cyB==='nio'?t('cyNone'):t('cyNoneW'))}</div><p class="srcl"><a href="https://rsmcnewdelhi.imd.gov.in/" target="_blank" rel="noopener">IMD RSMC New Delhi</a> · <a href="https://www.gdacs.org/" target="_blank" rel="noopener">GDACS</a></p>`;drawMap();return}
 if(!list.some(s=>String(s.id)===String(cySel)))cySel=list[0].id;const s=list.find(x=>String(x.id)===String(cySel)),I=stormInfo(s),gu=L==='gu';
 const kind=(KIND[s.basin]||KIND.Other)[gu?0:1],off=OFF[s.basin]||OFF.Other,alertSev={Green:0,Orange:2,Red:3}[s.alert]??1;
 const nio=s.basin==='North Indian Ocean';
 const sel=list.length>1?`<label for="cySel" class="mut" style="font-size:14px">${esc(t('cyPick'))} (${list.length})</label><select id="cySel">${list.map(x=>`<option value="${esc(x.id)}"${String(x.id)===String(cySel)?' selected':''}>${esc(x.name)} · ${esc(basinName(x.basin))}${x.basin==='North Indian Ocean'?' ★':''}</option>`).join('')}</select>`:'';
 const kv=[[t('cyNowW'),I.cur.wind!=null?I.cur.wind+' km/h':'—'],[t('cyGust'),I.cur.gust!=null?I.cur.gust+' km/h':'—'],[t('pos'),ll(I.cur.lat,I.cur.lon)],[t('cyMove'),I.mv?`${dirTxt(I.mv.dir)} ${Math.round(I.mv.kmh)} km/h`:'—'],[t('cyPeak'),I.peak?`${I.peak.wind} km/h`:'—'],[t('cyPress'),I.cur.pressure?I.cur.pressure+' hPa':'—']];
 const where=I.end?(gu?`આગાહી મુજબ ${kind} ${dirTxt(bearing(I.cur,I.end))} તરફ આગળ વધશે અને ${utcT(I.end.t)} સુધીમાં ${ll(I.end.lat,I.end.lon)} પાસે પહોંચશે${I.peak?`; સૌથી વધુ પવન ${I.peak.wind} km/h (${utcT(I.peak.t)}) ની ધારણા`:''}. અંતે: ${category(I.end.wind,s.basin)}.`
  :`The ${kind.toLowerCase()} is forecast to head ${dirTxt(bearing(I.cur,I.end))}, reaching ${ll(I.end.lat,I.end.lon)} by ${utcT(I.end.t)}${I.peak?`; peak winds of ${I.peak.wind} km/h expected around ${utcT(I.peak.t)}`:''}. By then: ${category(I.end.wind,s.basin)}.`):t('cyNoFc');
 const impact=gu?`${I.lands.length?`અસરગ્રસ્ત/નજીકના દેશો: ${I.lands.join(', ')}. `:'હાલની આગાહીમાં માર્ગ જમીનથી દૂર છે. '}${I.pop39?`આશરે ${fmtPop(I.pop39)} લોકો 63 km/h થી વધુ પવનના વિસ્તારમાં${I.pop74?`, ${fmtPop(I.pop74)} લોકો 119 km/h થી વધુ પવનમાં`:''}.`:'તોફાની પવનના વિસ્તારમાં વસ્તી નથી (GDACS અંદાજ).'} ${I.rainMax?`માર્ગ પર મોડેલ વરસાદ: દિવસના ${Math.round(I.rainMax)} મિમી સુધી.`:''}`
  :`${I.lands.length?`Countries affected or nearby: ${I.lands.join(', ')}. `:'The current forecast track stays away from land. '}${I.pop39?`About ${fmtPop(I.pop39)} people in areas of winds above 63 km/h${I.pop74?`, ${fmtPop(I.pop74)} above 119 km/h`:''}.`:'No population in storm-force winds (GDACS estimate).'} ${I.rainMax?`Model rain along the path: up to ${Math.round(I.rainMax)} mm a day.`:''}`;
 const rows=I.tr.filter((p,i)=>p.fc||i>=I.obs.length-3).map(p=>`<tr class="${p.fc?'':'obs'}"><td>${esc(utcT(p.t))}${p.now?' ●':''}</td><td>${esc(ll(p.lat,p.lon))}</td><td class="w" style="background:${windCol(p.wind)};color:${ink(windCol(p.wind))}">${p.wind??'—'}</td><td>${p.gust??'—'}</td><td style="text-align:left">${esc(category(p.wind,s.basin))}</td><td>${p.rain_mm!=null?Math.round(p.rain_mm):'—'}</td></tr>`).join('');
 const im=s.images||{},imgs=[['rainaccumulationmap',t('cyImgRain')],['rainmap',t('cyImgRainF')],['overviewmap',t('cyImgCloud')]].filter(([k])=>/^data\/img\/[\w.-]+$/.test(im[k]||'')).map(([k,c])=>`<figure><a href="${esc(im[k])}" target="_blank" rel="noopener"><img loading="lazy" src="${esc(im[k])}?${esc(String(CY.checked_at||'').slice(0,13))}" alt="${esc(c)}" onerror="this.closest('figure').remove()"></a><figcaption>${esc(c)} (GDACS)</figcaption></figure>`).join('');
 box.innerHTML=`<div class="cb sev${alertSev}">${sel}<h3>${esc(kind)} ${esc(s.name)}${nio?`<span class="prio">${esc(t('cyIndia'))}</span>`:''}</h3>
 <p class="mut" style="margin:2px 0">${esc(basinName(s.basin))} · ${esc(category(I.cur.wind,s.basin))} · GDACS ${esc(s.alert||'')} · ${esc(t('cySrc'))}: ${esc(s.source_agency||'—')}</p>
 <div class="kv">${kv.map(x=>`<div><span>${esc(x[0])}</span><b class="num" style="font-size:18px">${esc(x[1])}</b></div>`).join('')}</div>
 <h3 style="font-size:16px">${esc(t('cyWhere'))}</h3><p>${esc(where)}</p>
 <h3 style="font-size:16px">${esc(t('cyImpact'))}</h3><p>${esc(impact)}</p>
 <h3 style="font-size:16px">${esc(t('cyFcT'))}</h3><div class="scroll"><table class="ft"><thead><tr>${t('cyCols').map(x=>`<th>${esc(x)}</th>`).join('')}</tr></thead><tbody>${rows}</tbody></table></div>
 
 <p class="srcl">${esc(t('cyOff'))}: <a href="${esc(off[1])}" target="_blank" rel="noopener">${esc(off[0])}</a>${/^https:\/\//.test(s.report||'')?` · <a href="${esc(s.report)}" target="_blank" rel="noopener">GDACS report</a>`:''}. ${esc(t('cyNote'))}</p></div>`;
 drawMap()}

// Leaflet loads only when a map section comes into view (saves data on slow phones).
function needLeaflet(){if(window.L&&window.L.map)return Promise.resolve();if(leafletReq)return leafletReq;
 leafletReq=new Promise((res,rej)=>{const c=document.createElement('link');c.rel='stylesheet';c.href='https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css';document.head.appendChild(c);
  const s=document.createElement('script');s.src='https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js';s.onload=res;s.onerror=rej;document.body.appendChild(s)});return leafletReq}
// Background map: Natural Earth (public domain). Country borders use Natural Earth's "India point of view" edition,
// which shows all of Jammu & Kashmir and Ladakh (incl. PoK, Gilgit-Baltistan, Aksai Chin) and Arunachal Pradesh in India.
// Indian state lines are drawn only between two Indian states. Replace with Survey of India data when available.
let LANDREQ=null,BREQ=null,SREQ=null;const land=()=>LANDREQ||(LANDREQ=J('geo/world-land.json')),borders=()=>BREQ||(BREQ=J('geo/world-borders-ind.json')),states=()=>SREQ||(SREQ=J('geo/india-states.json'));
function baseMap(el,center,z){const Lf=window.L,m=Lf.map(el,{worldCopyJump:false,scrollWheelZoom:false,preferCanvas:true,maxZoom:7,minZoom:1}).setView(center,z);
 el.style.background='light-dark(#cfe3ef,#12263a)';m.attributionControl.setPrefix(false);m.attributionControl.addAttribution(L==='gu'?'સીમાઓ: Natural Earth (ભારતના દૃષ્ટિકોણ પ્રમાણે), સત્તાવાર Survey of India નકશો નથી':'Borders: Natural Earth, India\'s point of view; not an official Survey of India map');
 land().then(g=>{const fill=matchMedia('(prefers-color-scheme: dark)').matches&&document.documentElement.dataset.theme!=='light'?'#2b3b33':'#f4f1e6';
  Lf.geoJSON(g,{interactive:false,style:f=>({stroke:f.properties.lod==='southasia',color:'#8a9a8f',weight:.8,fillColor:fill,fillOpacity:1})}).addTo(m).bringToBack();
  // country borders drawn from India's point of view, then Indian state boundaries
  const lines=(arr,st)=>Lf.geoJSON({type:'Feature',geometry:{type:'MultiLineString',coordinates:arr}},{interactive:false,style:st}).addTo(m);
  borders().then(b=>{lines(b.lines,{color:'#6f7f75',weight:1,opacity:.9});const sl=lines([],{});
   states().then(x=>{sl.remove();const layer=lines(x.lines,{color:'#8d9c92',weight:.8,dashArray:'3 3',opacity:.9});const vis=()=>{const z=m.getZoom()>=4;if(z&&!m.hasLayer(layer))layer.addTo(m);if(!z&&m.hasLayer(layer))layer.remove()};m.on('zoomend',vis);vis()})}).catch(()=>{})}).catch(()=>{});
 return m}
function drawMap(){const el=$('cyMap');if(!el.dataset.go)return;if(!(window.L&&window.L.map)){el.textContent=t('mapLoad');needLeaflet().then(drawMap).catch(()=>{el.textContent=''});return}
 const Lf=window.L;if(!map){el.textContent='';map=baseMap(el,[15,72],2)}
 if(mapLayer)mapLayer.remove();mapLayer=Lf.featureGroup().addTo(map);
 Lf.circleMarker([D[sel].lat,D[sel].lon],{radius:6,color:'#1b5632',fillColor:'#e9b61b',fillOpacity:1,weight:2}).bindTooltip(nm(sel)).addTo(mapLayer);
 const list=storms(),pc={Poly_Green:'#f2c230',Poly_Orange:'#f08a24',Poly_Red:'#d63a2a'};let focus=null;
 list.forEach(s=>{const on=String(s.id)===String(cySel),gj=s.geometry;
  if(gj)Lf.geoJSON(gj,{filter:f=>f.geometry.type!=='Point'&&(on||!String(f.properties.Class||'').startsWith('Poly_')),style:f=>{const c=f.properties.Class||'';if(c==='Poly_Cones')return{color:'#7f8c95',weight:1,fillColor:'#9aa5ae',fillOpacity:.18,dashArray:'4 4'};if(c.startsWith('Poly_'))return{color:pc[c]||'#999',weight:1,fillColor:pc[c]||'#999',fillOpacity:.22};return{color:'#c0392b',weight:on?3:2,dashArray:f.properties.forecast?'6 6':null,opacity:on?(f.properties.forecast?.75:1):.5}}}).addTo(mapLayer);
  (s.track||[]).forEach(p=>{Lf.circleMarker([p.lat,p.lon],{radius:on?5:3,weight:1,color:'#fff',fillColor:windCol(p.wind),fillOpacity:p.fc?.75:1}).bindTooltip(`${esc(s.name)} · ${esc(utcT(p.t))} · ${p.wind??'—'} km/h${p.fc?' ('+esc(t('cyFc'))+')':''}`).addTo(mapLayer)});
  if(s.lat!=null){const m=Lf.circleMarker([s.lat,s.lon],{radius:on?10:7,color:'#fff',weight:2,fillColor:'#c0392b',fillOpacity:1}).bindTooltip(s.name,{permanent:on,direction:'right'}).addTo(mapLayer);m.on('click',()=>{cySel=s.id;renderCyclones()})}
  if(on)focus=s});
 if(focus&&(focus.track||[]).length){map.fitBounds(focus.track.map(p=>[p.lat,p.lon]),{padding:[40,40],maxZoom:5})}else if(cyB==='nio')map.fitBounds([[-5,45],[30,98]]);else map.setView([15,72],2)}

// ---- World severe weather warnings ---------------------------------------------------------
function renderFoot(){const gu=L==='gu';$('footIn').innerHTML=`<p style="margin:0 0 10px"><a href="/about/">${gu?'આ વેબસાઇટ વિશે · ગોપનીયતા':'About this website · Privacy'}</a></p>`+(gu
 ?`<p class="mut" style="margin:0 0 10px;font-size:14px">ડેટા: <a href="https://open-meteo.com/" target="_blank" rel="noopener">Open-Meteo.com</a> (CC BY 4.0) — મોડેલ: ECMWF IFS (મુખ્ય), ECMWF AI (AIFS), DWD ICON, NOAA GFS, UK Met Office અને ECMWFના 51 રનનું ensemble; IMD, NDMA SACHET, GDACS. નકશા: Natural Earth; સરહદો ભારતના દૃષ્ટિકોણ પ્રમાણે (સત્તાવાર Survey of India નકશો નથી). આ સત્તાવાર IMD સેવા નથી; પાક સલાહ સામાન્ય માર્ગદર્શન છે, દવા કે ડોઝની ભલામણ નથી.</p>
<details><summary>નિયમો: ચેતવણી કેવી રીતે નક્કી થાય છે</summary><ul><li>દવાનો છંટકાવ: વરસાદ શક્યતા 40%+, પવન 15 km/h+ કે પવનના આંચકા 25 km/h+ = ન છાંટો. પવન 2 થી ઓછો કે 12 થી વધુ, 32°C+, ભેજ 35% થી ઓછો કે રાત = સાવધાની.</li><li>જમીનનો ભેજ (3–9 સેમી): 12% થી ઓછો સૂકી, 35% થી વધુ ભીની (જમીનના પ્રકાર પ્રમાણે ફેર પડે). જમીનનું તાપમાન (6 સેમી) 15–25°C = રવી વાવણી માટે યોગ્ય.</li><li>પિયત: આગામી 7 દિવસનો વરસાદ અને પાકનું બાષ્પીભવન (ET₀) સરખાવીને.</li><li>ધુમ્મસ: દૃશ્યતા 1 કિમીથી ઓછી કે હવામાન કોડ 45/48.</li><li>વરસાદની શક્યતા (%) = ECMWFના 51 રનમાંથી કેટલામાં દિવસનો વરસાદ 1 મિમી કે વધુ છે. ભરોસો = આ રન અને પાંચ મોડેલ કેટલાં સહમત છે.</li><li>જિલ્લાનું સ્થાન = જિલ્લા મથક.</li></ul></details>`
 :`<p class="mut" style="margin:0 0 10px;font-size:14px">Data: <a href="https://open-meteo.com/" target="_blank" rel="noopener">Open-Meteo.com</a> (CC BY 4.0) — models: ECMWF IFS (main), ECMWF AIFS, DWD ICON, NOAA GFS, UK Met Office and the ECMWF 51-run ensemble; IMD, NDMA SACHET, GDACS. Maps: Natural Earth; borders shown from India's point of view (not an official Survey of India map). This is not an official IMD service; crop advice is general guidance, not a pesticide or dose recommendation.</p>
<details><summary>Rules: how the alerts are decided</summary><ul><li>Pesticide spraying: rain chance 40%+, wind 15 km/h+ or gusts 25 km/h+ = do not spray. Wind under 2 or over 12, 32°C+, humidity under 35% or night = caution.</li><li>Soil moisture (3–9 cm): under 12% dry, over 35% wet (varies with soil type). Soil temperature (6 cm) 15–25°C = good for rabi sowing.</li><li>Irrigation: next 7 days' rain compared with crop evaporation (ET₀).</li><li>Fog: visibility under 1 km or weather code 45/48.</li><li>Each district = its headquarters town.</li></ul></details>`)}

// Government announcements for farmers: headlines from Akashvani Gujarati, linked, not rewritten.
let GOV=null,SCH=null;
/* ખેડૂત સમાચાર: the newest stories for this district (statewide ones always), from data/khedut_teaser.json */
let KS=null;
function renderKS(){const box=$('ksBox'),sec=$('ksSec');if(!box||!sec)return;const k=D[sel]&&D[sel].slug,it=((KS&&KS.items)||[]).filter(x=>x.d.includes('gujarat')||x.d.includes(k)).slice(0,3);
 if(!it.length){sec.hidden=true;return}sec.hidden=false;const gu=L==='gu',tI=new Date(Date.now()+19800000).toISOString().slice(0,10),T=Date.parse(tI+'T00:00:00Z');
 const M=['જાન્યુ.','ફેબ્રુ.','માર્ચ','એપ્રિલ','મે','જૂન','જુલાઈ','ઓગસ્ટ','સપ્ટે.','ઓક્ટો.','નવે.','ડિસે.'],ds=d=>(+d.slice(8,10))+' '+M[+d.slice(5,7)-1];
 const CC={market:['#e6f3ea','#1b5632'],policy:['#eaf1fc','#1d3e72'],scheme:['#fff4d6','#6b4a00'],'weather-crop':['#e3f2fb','#0d4a6e'],trade:['#f3e9f8','#5a2a72'],'agri-business':['#fdeee3','#7a3b0c']};
 const dl=d=>{if(!d)return '';const n=Math.round((Date.parse(d+'T00:00:00Z')-T)/864e5);const [bg,fg,x]=n<0?['#d5d9d6','#3d4a42','મુદત પૂરી']:n===0?['#c62828','#fff','આજે છેલ્લો દિવસ']:n===1?['#c62828','#fff','આવતીકાલે છેલ્લો દિવસ']:n<=3?['#f5b700','#2b1d00',n+' દિવસ બાકી']:['#eef1ef','#2c3a31',n<=7?n+' દિવસ બાકી':''];
  return `<span style="background:${bg};color:${fg};font-weight:700;border-radius:999px;padding:2px 9px;font-size:12px">⏰ ${esc('છેલ્લી તારીખ '+ds(d)+(x?' · '+x:''))}</span>`};
 const old=KS.date&&(KS.date<tI||KS.status==='stale'),tag=old?`<span style="background:#fdeceb;color:#8a1c12;font-weight:700;border-radius:999px;padding:2px 10px;font-size:13px">${esc('જૂના સમાચાર · '+ds(KS.date))}</span>`:KS.status==='sample'?`<span style="background:#fff4d6;color:#6b4a00;font-weight:700;border-radius:999px;padding:2px 10px;font-size:13px">નમૂના આવૃત્તિ</span>`:'';
 const card=x=>{const c=CC[x.c]||['#eef1ef','#16231b'];return `<a href="/khedut-samachar/${esc(x.id)}/" style="display:block;background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;text-decoration:none;color:inherit"><div style="display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:13px;color:var(--mut)"><span style="background:${c[0]};color:${c[1]};font-weight:700;border-radius:999px;padding:2px 9px;font-size:12px">${esc(x.cl)}</span><span>📍 ${esc(x.pl)}</span>${dl(x.dl)}</div><div style="font-weight:700;font-size:17px;margin:6px 0 2px;line-height:1.4">${esc(x.t)}</div><div style="font-size:15px;color:var(--mut);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden">${esc(x.s)}</div></a>`};
 box.innerHTML=`<h3 style="margin:0 0 8px;display:flex;flex-wrap:wrap;gap:8px;align-items:center">📰 ${gu?'ખેડૂત સમાચાર':'Farmer news (Gujarati)'} ${tag}</h3><div style="display:grid;gap:8px">${it.map(card).join('')}</div><a href="/khedut-samachar/" style="display:inline-flex;margin-top:10px;padding:10px 16px;border-radius:999px;background:var(--band);color:#fff;font-weight:700;text-decoration:none">${gu?'બધા ખેડૂત સમાચાર ›':'All farmer news ›'}</a>`}
function renderGov(){const box=$('govBox'),sec=$('govSec');const k=D[sel]&&D[sel].slug,it=(SCH&&SCH.items||[]).filter(x=>!x.districts.length||x.districts.includes(k));
 if(!it.length){box.hidden=sec.hidden=true;return}box.hidden=sec.hidden=false;const gu=L==='gu';
 const ST={apply:['#fdeceb','#c62828','#fff','#5a1a14'],ongoing:['#fff8e1','#e9b61b','#3a2a00','#4a3500'],group:['#eef6e4','#2a7440','#fff','#1d4a20'],always:['#eaf1fc','#3f6fb5','#fff','#1d3e72'],coming:['#f6f7f6','#eef1ef','#3d4a42','#16231b']};
 const card=x=>{const c=ST[x.status]||ST.always,own=x.districts.length?`<div style="font-size:13px;margin-top:4px">📍 ${esc(D[sel].gu)} ${gu?'માટે':''}</div>`:'';
  return `<div style="background:${c[0]};border-radius:12px;padding:10px 12px"><span style="background:${c[1]};color:${c[2]};font-size:12px;font-weight:700;padding:2px 9px;border-radius:999px">${esc(x.badge||'')}</span><div style="font-weight:700;font-size:17px;margin:6px 0 2px;color:${c[3]}">${esc(x.title)}</div><div style="font-size:15px;color:${c[3]}">${esc(x.body)}</div>${own}${x.link?`<a href="${esc(x.link)}" target="_blank" rel="noopener" style="font-size:14px;font-weight:700;color:${c[3]}">${esc(x.link_text||x.link)} ↗</a>`:''}</div>`};
 const mine=it.filter(x=>x.districts.length),rest=it.filter(x=>!x.districts.length),show=[...mine,...rest].slice(0,4);
 box.innerHTML=`<h3 style="margin:0 0 8px">📌 ${gu?'હાલ ચાલુ યોજનાઓ અને અરજીઓ':'Open schemes and applications'}</h3><div style="display:grid;gap:8px">${show.map(card).join('')}</div><a href="/government-schemes/" style="display:inline-flex;margin-top:10px;padding:8px 14px;border-radius:999px;background:#d9e8f6;color:#1d3e72;font-weight:700;text-decoration:none">🏛️ ${gu?'બધી યોજનાઓ અને જાહેરાતો ›':'All schemes ›'}</a><p class="mut" style="font-size:13px;margin:8px 0 0">${gu?'અરજી પહેલાં સત્તાવાર પોર્ટલ પર ખાતરી કરો.':'Confirm on the official portal before applying.'}</p>`}
// Section strip: jump to any section; the current one lights up.
const SECS=[['today','📍 આજે','📍 Today'],['state','🗺️ નકશો','🗺️ Map'],['next','📅 આગાહી','📅 Forecast'],['farmer','👨‍🌾 ખેડૂત','👨‍🌾 Farmers'],['ksSec','📰 સમાચાર','📰 News'],['dtable','📊 જિલ્લા સરખામણી','📊 Districts'],['xlinks','🧭 વધુ','🧭 More'],['alertsSec','⚠️ ચેતવણી','⚠️ Alerts'],['cyclones','🌀 ચક્રવાત','🌀 Cyclones']];
const LINKS=[['/crop-advice/','🌾 પાક સલાહ','🌾 Crop advice'],['/pashupalan/',BUFI(20)+'પશુપાલન',BUFI(20)+'Livestock'],['/panchang/','📅 પંચાંગ','📅 Panchang'],['/news/','📰 લેખ','📰 Articles'],['/government-schemes/','🏛️ યોજનાઓ','🏛️ Schemes']];
function renderNav(){const gu=L==='gu',nav=$('secnav');if(!gu){$('xlT').textContent='🌧️ How will monsoon 2027 be?'}document.querySelectorAll('.xl a').forEach(a=>{a.querySelector('b').textContent=gu?a.dataset.gu:a.dataset.en;a.querySelector('small').textContent=gu?a.dataset.gs:a.dataset.es});{const f=$('dtFold');if(f)f.textContent=gu?'📊 બધા આંકડા એક સાથે (મોટું કોષ્ટક)':'📊 All numbers at once (full table)'}$('totopT').textContent=gu?'ઉપર જાઓ':'Back to top';
 nav.innerHTML=SECS.filter(([id])=>{const e=$(id);return e&&!e.hidden&&e.offsetParent!==null}).map(([id,g,e])=>`<a href="#${id}" data-sec="${id}">${gu?g:e}</a>`).join('')+LINKS.map(([h,g,e])=>`<a href="${h}">${gu?g:e}</a>`).join('');
 navSpy()}
let navObs=null;
function navSpy(){if(!('IntersectionObserver' in window))return;if(navObs)navObs.disconnect();
 navObs=new IntersectionObserver(es=>{es.forEach(en=>{if(!en.isIntersecting)return;const a=document.querySelector(`.secnav a[data-sec="${en.target.id}"]`);if(!a)return;
  document.querySelectorAll('.secnav a.on').forEach(x=>x.classList.remove('on'));a.classList.add('on');const n=a.parentNode;n.scrollTo({left:a.offsetLeft-n.clientWidth/2+a.clientWidth/2,behavior:'smooth'})})},{rootMargin:'-45% 0px -50% 0px'});
 SECS.forEach(([id])=>{const e=$(id);if(e)navObs.observe(e)})}
/* back-to-top: only while scrolling back up (never sits over what you are reading on the way down) */
{let lastY=scrollY;addEventListener('scroll',()=>{const y=scrollY,b=$('totop');b.hidden=y<700||y>lastY+2?true:y<lastY-2?false:b.hidden;lastY=y},{passive:true})}
const TLK={"ahmedabad":[["ahmedabad-city","અમદાવાદ શહેર","Ahmedabad City"],["bavla","બાવળા","Bavla"],["daskroi","દસ્ક્રોઈ","Daskroi"],["detroj-rampura","દેત્રોજ-રામપુરા","Detroj-Rampura"],["dhandhuka","ધંધુકા","Dhandhuka"],["dholera","ધોલેરા","Dholera"],["dholka","ધોળકા","Dholka"],["mandal","માંડલ","Mandal"],["sanand","સાણંદ","Sanand"],["viramgam","વિરમગામ","Viramgam"]],"amreli":[["amreli","અમરેલી","Amreli"],["babra","બાબરા","Babra"],["bagasara","બગસરા","Bagasara"],["dhari","ધારી","Dhari"],["jafrabad","જાફરાબાદ","Jafrabad"],["khambha","ખાંભા","Khambha"],["kunkavav-vadia","કુંકાવાવ વડિયા","Kunkavav Vadia"],["lathi","લાઠી","Lathi"],["lilia","લીલીયા","Lilia"],["rajula","રાજુલા","Rajula"],["savarkundla","સાવરકુંડલા","Savarkundla"]],"anand":[["anand","આણંદ","Anand"],["anklav","આંકલાવ","Anklav"],["borsad","બોરસદ","Borsad"],["khambhat","ખંભાત","Khambhat"],["petlad","પેટલાદ","Petlad"],["sojitra","સોજિત્રા","Sojitra"],["tarapur","તારાપુર","Tarapur"],["umreth","ઉમરેઠ","Umreth"]],"aravalli":[["modasa","મોડાસા","Modasa"],["bayad","બાયડ","Bayad"],["bhiloda","ભિલોડા","Bhiloda"],["dhansura","ધનસુરા","Dhansura"],["malpur","માલપુર","Malpur"],["meghraj","મેઘરજ","Meghraj"],["shamlaji","શામળાજી","Shamlaji"],["sathamba","સાઠંબા","Sathamba"]],"banaskantha":[["palanpur","પાલનપુર","Palanpur"],["amirgadh","અમીરગઢ","Amirgadh"],["dhanera","ધાનેરા","Dhanera"],["deesa","ડીસા","Deesa"],["danta","દાંતા","Danta"],["dantiwada","દાંતીવાડા","Dantiwada"],["vadgam","વડગામ","Vadgam"],["kankrej","કાંકરેજ","Kankrej"],["hadad","હડાદ","Hadad"],["ogad","ઓગડ","Ogad"]],"bharuch":[["bharuch","ભરૂચ","Bharuch"],["amod","આમોદ","Amod"],["ankleshwar","અંકલેશ્વર","Ankleshwar"],["hansot","હાંસોટ","Hansot"],["jambusar","જંબુસર","Jambusar"],["jhagadia","ઝઘડિયા","Jhagadia"],["netrang","નેત્રંગ","Netrang"],["vagra","વાગરા","Vagra"],["valia","વાલિયા","Valia"]],"bhavnagar":[["bhavnagar","ભાવનગર","Bhavnagar"],["gariadhar","ગારિયાધાર","Gariadhar"],["ghogha","ઘોઘા","Ghogha"],["jesar","જેસર","Jesar"],["mahuva","મહુવા","Mahuva"],["palitana","પાલીતાણા","Palitana"],["sihor","સિહોર","Sihor"],["talaja","તળાજા","Talaja"],["umrala","ઉમરાળા","Umrala"],["vallabhipur","વલ્લભીપુર","Vallabhipur"]],"botad":[["botad","બોટાદ","Botad"],["barwala","બરવાળા","Barwala"],["gadhada","ગઢડા","Gadhada"],["ranpur","રાણપુર","Ranpur"]],"chhota-udaipur":[["chhota-udaipur","છોટા ઉદેપુર","Chhota Udaipur"],["bodeli","બોડેલી","Bodeli"],["jetpur-pavi","જેતપુર પાવી","Jetpur Pavi"],["kavant","કવાંટ","Kavant"],["nasvadi","નસવાડી","Nasvadi"],["sankheda","સંખેડા","Sankheda"],["kadwal","કદવાલ","Kadwal"]],"dahod":[["dahod","દાહોદ","Dahod"],["devgadh-baria","દેવગઢ બારિયા","Devgadh Baria"],["dhanpur","ધાનપુર","Dhanpur"],["fatepura","ફતેપુરા","Fatepura"],["garbada","ગરબાડા","Garbada"],["limkheda","લીમખેડા","Limkheda"],["sanjeli","સંજેલી","Sanjeli"],["jhalod","ઝાલોદ","Jhalod"],["singvad","સિંગવડ","Singvad"],["sukhsar","સુખસર","Sukhsar"],["govind-guru-limdi","ગોવિંદ ગુરુ લીમડી","Govind Guru Limdi"]],"dang":[["ahwa","આહવા","Ahwa"],["subir","સુબિર","Subir"],["waghai","વઘઈ","Waghai"]],"devbhoomi-dwarka":[["khambhalia","ખંભાળિયા","Khambhalia"],["bhanvad","ભાણવડ","Bhanvad"],["kalyanpur","કલ્યાણપુર","Kalyanpur"],["okhamandal","ઓખામંડળ (દ્વારકા)","Okhamandal (Dwarka)"]],"gandhinagar":[["gandhinagar","ગાંધીનગર","Gandhinagar"],["dehgam","દહેગામ","Dehgam"],["kalol","કલોલ","Kalol"],["mansa","માણસા","Mansa"]],"gir-somnath":[["veraval","વેરાવળ","Veraval"],["gir-gadhada","ગીર ગઢડા","Gir Gadhada"],["kodinar","કોડીનાર","Kodinar"],["sutrapada","સુત્રાપાડા","Sutrapada"],["talala","તાલાલા","Talala"],["una","ઉના","Una"]],"jamnagar":[["jamnagar","જામનગર","Jamnagar"],["dhrol","ધ્રોલ","Dhrol"],["jamjodhpur","જામજોધપુર","Jamjodhpur"],["jodiya","જોડિયા","Jodiya"],["kalavad","કાલાવડ","Kalavad"],["lalpur","લાલપુર","Lalpur"]],"junagadh":[["junagadh-city","જૂનાગઢ શહેર","Junagadh City"],["junagadh-rural","જૂનાગઢ ગ્રામ્ય","Junagadh Rural"],["bhesan","ભેસાણ","Bhesan"],["keshod","કેશોદ","Keshod"],["malia-hatina","માળિયા હાટીના","Malia Hatina"],["manavadar","માણાવદર","Manavadar"],["mangrol","માંગરોળ","Mangrol"],["mendarda","મેંદરડા","Mendarda"],["vanthali","વંથલી","Vanthali"],["visavadar","વિસાવદર","Visavadar"]],"kheda":[["nadiad","નડિયાદ","Nadiad"],["kheda","ખેડા","Kheda"],["galteshwar","ગળતેશ્વર","Galteshwar"],["kapadvanj","કપડવંજ","Kapadvanj"],["kathlal","કઠલાલ","Kathlal"],["mahudha","મહુધા","Mahudha"],["matar","માતર","Matar"],["mehmedabad","મહેમદાવાદ","Mehmedabad"],["thasra","ઠાસરા","Thasra"],["vaso","વસો","Vaso"],["fagvel","ફાગવેલ","Fagvel"]],"kutch":[["bhuj","ભુજ","Bhuj"],["abdasa","અબડાસા","Abdasa"],["anjar","અંજાર","Anjar"],["bhachau","ભચાઉ","Bhachau"],["gandhidham","ગાંધીધામ","Gandhidham"],["lakhpat","લખપત","Lakhpat"],["mandvi","માંડવી","Mandvi"],["mundra","મુંદ્રા","Mundra"],["nakhatrana","નખત્રાણા","Nakhatrana"],["rapar","રાપર","Rapar"]],"mahisagar":[["lunawada","લુણાવાડા","Lunawada"],["balasinor","બાલાસિનોર","Balasinor"],["kadana","કડાણા","Kadana"],["khanpur","ખાનપુર","Khanpur"],["santrampur","સંતરામપુર","Santrampur"],["virpur","વીરપુર","Virpur"],["kothamba","કોઠંબા","Kothamba"],["godhar","ગોધર","Godhar"]],"mehsana":[["mehsana","મહેસાણા","Mehsana"],["becharaji","બેચરાજી","Becharaji"],["jotana","જોટાણા","Jotana"],["kadi","કડી","Kadi"],["kheralu","ખેરાલુ","Kheralu"],["satlasana","સતલાસણા","Satlasana"],["unjha","ઊંઝા","Unjha"],["vadnagar","વડનગર","Vadnagar"],["vijapur","વિજાપુર","Vijapur"],["visnagar","વિસનગર","Visnagar"]],"morbi":[["morbi","મોરબી","Morbi"],["halvad","હળવદ","Halvad"],["maliya","માળિયા (મિયાણા)","Maliya"],["tankara","ટંકારા","Tankara"],["wankaner","વાંકાનેર","Wankaner"]],"narmada":[["nandod","નાંદોદ (રાજપીપળા)","Nandod (Rajpipla)"],["dediapada","ડેડિયાપાડા","Dediapada"],["garudeshwar","ગરુડેશ્વર","Garudeshwar"],["sagbara","સાગબારા","Sagbara"],["tilakwada","તિલકવાડા","Tilakwada"],["chikda","ચીકદા","Chikda"]],"navsari":[["navsari","નવસારી","Navsari"],["vansda","વાંસદા","Vansda"],["chikhli","ચીખલી","Chikhli"],["gandevi","ગણદેવી","Gandevi"],["jalalpore","જલાલપોર","Jalalpore"],["khergam","ખેરગામ","Khergam"]],"panchmahal":[["godhra","ગોધરા","Godhra"],["ghoghamba","ઘોઘંબા","Ghoghamba"],["halol","હાલોલ","Halol"],["jambughoda","જાંબુઘોડા","Jambughoda"],["kalol","કાલોલ","Kalol"],["morwa-hadaf","મોરવા હડફ","Morwa Hadaf"],["shehera","શહેરા","Shehera"]],"patan":[["patan","પાટણ","Patan"],["chanasma","ચાણસ્મા","Chanasma"],["harij","હારીજ","Harij"],["radhanpur","રાધનપુર","Radhanpur"],["sami","સમી","Sami"],["shankheshwar","શંખેશ્વર","Shankheshwar"],["santalpur","સાંતલપુર","Santalpur"],["sarasvati","સરસ્વતી","Sarasvati"],["sidhpur","સિદ્ધપુર","Sidhpur"]],"porbandar":[["porbandar","પોરબંદર","Porbandar"],["kutiyana","કુતિયાણા","Kutiyana"],["ranavav","રાણાવાવ","Ranavav"]],"rajkot":[["rajkot","રાજકોટ","Rajkot"],["dhoraji","ધોરાજી","Dhoraji"],["gondal","ગોંડલ","Gondal"],["jamkandorna","જામકંડોરણા","Jamkandorna"],["jasdan","જસદણ","Jasdan"],["jetpur","જેતપુર","Jetpur"],["kotda-sangani","કોટડા સાંગાણી","Kotda Sangani"],["lodhika","લોધિકા","Lodhika"],["paddhari","પડધરી","Paddhari"],["upleta","ઉપલેટા","Upleta"],["vinchhiya","વીંછિયા","Vinchhiya"]],"sabarkantha":[["himatnagar","હિંમતનગર","Himatnagar"],["idar","ઈડર","Idar"],["khedbrahma","ખેડબ્રહ્મા","Khedbrahma"],["poshina","પોશીના","Poshina"],["prantij","પ્રાંતિજ","Prantij"],["talod","તલોદ","Talod"],["vadali","વડાલી","Vadali"],["vijaynagar","વિજયનગર","Vijaynagar"]],"surat":[["surat-city","સુરત શહેર","Surat City"],["bardoli","બારડોલી","Bardoli"],["choryasi","ચોર્યાસી","Choryasi"],["kamrej","કામરેજ","Kamrej"],["mahuva","મહુવા","Mahuva"],["mandvi","માંડવી","Mandvi"],["mangrol","માંગરોળ","Mangrol"],["olpad","ઓલપાડ","Olpad"],["palsana","પલસાણા","Palsana"],["umarpada","ઉમરપાડા","Umarpada"],["areth","અરેઠ","Areth"],["ambika","અંબિકા","Ambika"]],"surendranagar":[["wadhwan","વઢવાણ","Wadhwan"],["chotila","ચોટીલા","Chotila"],["chuda","ચુડા","Chuda"],["dasada","દસાડા (પાટડી)","Dasada (Patdi)"],["dhrangadhra","ધ્રાંગધ્રા","Dhrangadhra"],["lakhtar","લખતર","Lakhtar"],["limbdi","લીંબડી","Limbdi"],["muli","મૂળી","Muli"],["sayla","સાયલા","Sayla"],["thangadh","થાનગઢ","Thangadh"]],"tapi":[["vyara","વ્યારા","Vyara"],["nizar","નિઝર","Nizar"],["songadh","સોનગઢ","Songadh"],["uchhal","ઉચ્છલ","Uchhal"],["valod","વાલોડ","Valod"],["kukarmunda","કુકરમુંડા","Kukarmunda"],["dolvan","ડોલવણ","Dolvan"],["ukai","ઉકાઈ","Ukai"]],"vadodara":[["vadodara","વડોદરા","Vadodara"],["dabhoi","ડભોઈ","Dabhoi"],["desar","ડેસર","Desar"],["karjan","કરજણ","Karjan"],["padra","પાદરા","Padra"],["savli","સાવલી","Savli"],["sinor","શિનોર","Sinor"],["waghodia","વાઘોડિયા","Waghodia"]],"valsad":[["valsad","વલસાડ","Valsad"],["dharampur","ધરમપુર","Dharampur"],["kaprada","કપરાડા","Kaprada"],["pardi","પારડી","Pardi"],["umbergaon","ઉમરગામ","Umbergaon"],["vapi","વાપી","Vapi"],["nana-pondha","નાના પોંઢા","Nana Pondha"]],"vav-tharad":[["tharad","થરાદ","Tharad"],["bhabhar","ભાભર","Bhabhar"],["deodar","દિયોદર","Deodar"],["dharnidhar","ધરણીધર","Dharnidhar"],["rah","રાહ","Rah"],["lakhani","લાખણી","Lakhani"],["suigam","સુઈગામ","Suigam"],["vav","વાવ","Vav"]]};
function renderTlk(){const e=$('tlkd');if(!e)return;const d=D[sel],T=TLK[d.slug]||[];if(!T.length){e.hidden=true;return}e.hidden=false;
 const sm=$('tlks'),g=$('tlkg'),key=d.slug+L;if(g.dataset.k===key)return;g.dataset.k=key;e.open=false;
 sm.textContent=(L==='en'?'📍 Taluka weather':'📍 તાલુકાનું હવામાન')+' ('+T.length+')';
 g.innerHTML=T.map(x=>`<a href="/${d.slug}/${x[0]}/">${esc(L==='en'?x[2]:x[1])}</a>`).join('')}
function renderAll(){try{renderTlk()}catch(e){}renderHeader();renderGov();renderActions();renderIMD();renderHours();renderWeek();renderExt();renderFarm();renderState();renderTable();renderBulletin();renderAlerts();renderCyclones();renderFoot();renderNav()}


// ---- Full-sentence alerts for one district and day (map box, voice, WhatsApp) ---------------
// Times come from the hourly forecast when it is loaded for that district (next 48 hours).
function fullAlerts(k,i,lg=L){const gu=lg==='gu',P=PL(k,lg),f=Math.round,dt=S.data[0].daily.time,
 W=gu?(i===0?'આજે':i===1?'આવતીકાલે':dlab(dt[i])+'ના રોજ'):(i===0?'Today':i===1?'Tomorrow':'On '+dlab(dt[i])),
 tn=g(k,'temperature_2m_min',i),tx=g(k,'temperature_2m_max',i),w=g(k,'wind_speed_10m_max',i),gs=g(k,'wind_gusts_10m_max',i),
 rp=rainD(k,i).p,mm=rainD(k,i).mm,rh=g(k,'relative_humidity_2m_max',i),et=g(k,'et0_fao_evapotranspiration',i);
 const h=H[D[k].slug],idx=h?h.time.map((t,j)=>t.startsWith(dt[i])?j:-1).filter(j=>j>=0):[];
 const spell=c=>{const ok=idx.filter(j=>c(j));if(!ok.length)return null;let b=[ok[0],ok[0]],cur=[ok[0],ok[0]];
  for(const j of ok.slice(1)){if(j===cur[1]+1)cur[1]=j;else{if(cur[1]-cur[0]>b[1]-b[0])b=cur;cur=[j,j]}}if(cur[1]-cur[0]>b[1]-b[0])b=cur;return rngT(h.time[b[0]],h.time[b[1]],lg)};
 const fogR=h&&spell(j=>h.visibility[j]!=null&&h.visibility[j]<1000||h.weather_code[j]===45||h.weather_code[j]===48),
  dewR=h&&spell(j=>h.relative_humidity_2m[j]>=95&&h.temperature_2m[j]-h.dew_point_2m[j]<=1.5),
  sprR=h&&spell(j=>h.time[j]>=istH()&&sprayAt(h,j)===0);
 const isFog=fogR||(!idx.length&&fogL(k,i)===2),isDew=!isFog&&(dewR||fogL(k,i)>=1);
 const rain7=rainN(k,i,dt.length-i).mm;
 const T1={
  fog:gu?`${W} ${P} ધુમ્મસ આવવાની શક્યતા છે.${fogR?` ${fogR} ધુમ્મસ રહી શકે, અને રસ્તા પર દૂરનું જોવું મુશ્કેલ બનશે.`:' રસ્તા પર દૂરનું જોવું મુશ્કેલ બની શકે.'} વાહન ધીમે ચલાવો અને લાઇટ ચાલુ રાખો.`
   :`${W} fog is likely ${P}.${fogR?` It may last ${fogR}, making it hard to see far on the roads.`:' It may be hard to see far on the roads.'} Drive slowly with your lights on.`,
  dew:gu?`${W} ${dewR||'વહેલી સવારે'} ${P} ઝાકળ પડવાની શક્યતા છે.`:`${W} dew is likely ${P} ${dewR||'early in the morning'}.`,
  hum:gu?`${W} ${P} હવામાં ભેજ વધારે રહેશે.`:`${W} the air ${P} will be very humid.`};
 const wetT=isFog?T1.fog:isDew?T1.dew:T1.hum,wetN=isFog?(gu?'ધુમ્મસ':'Fog'):isDew?(gu?'ઝાકળ':'Dew'):(gu?'ભેજ':'Humidity');
 const M={
  disease:[isFog?'🌫️':'💧',gu?`${wetN} અને ભેજ: પાકમાં રોગનું જોખમ`:`${wetN} and damp: crop disease risk`,
   wetT+(gu?` ભેજ ${f(rh)} ટકા સુધી રહેવાથી પાન લાંબો સમય ભીનાં રહેશે, એટલે જીરુંમાં ચરમી અને ઘઉંમાં ગેરુ જેવો રોગ આવી શકે. ખેતરમાં પાન તપાસો, અને દવા છાંટતા પહેલાં ગ્રામસેવક કે કૃષિ વિજ્ઞાન કેન્દ્રની સલાહ લો.`
    :` With humidity up to ${f(rh)}%, leaves will stay wet for hours, so blight in cumin and rust in wheat can spread. Check the leaves, and ask your gram sevak or Krishi Vigyan Kendra before spraying.`)],
  damp:[isFog?'🌫️':'💧',gu?`${wetN}: ભેજવાળું હવામાન`:`${wetN}: damp weather`,wetT+(gu?` ભેજ ${f(rh)} ટકા સુધી રહેશે. પાકમાં રોગનાં શરૂઆતનાં ચિહ્નો પર નજર રાખો.`:` Humidity will reach ${f(rh)}%. Watch crops for early signs of disease.`)],
  cold:['❄️',gu?'ઠંડી':'Cold',gu?`${W} વહેલી સવારે ${P} ઠંડી રહેશે, અને તાપમાન ${f(tn)} ડિગ્રી સુધી નીચે જઈ શકે. પશુઓને રાત્રે બંધ અને હૂંફાળી જગ્યામાં રાખો, અને બાળકો તથા વૃદ્ધોને ગરમ કપડાં પહેરાવો.`
   :`${W} it will be cold ${P} early in the morning, down to ${f(tn)}°. Keep livestock in a closed, warm place at night, and keep children and elderly people warmly dressed.`],
  frost:['🧊',gu?'હિમનું જોખમ':'Frost risk',gu?`${W} વહેલી સવારે ${P} હિમ પડવાનું જોખમ છે. તાપમાન ${f(tn)} ડિગ્રી સુધી જઈ શકે, જેથી પાક પર બરફ જામી શકે. આગલી સાંજે હળવું પિયત આપો અને ધરુવાડિયું ઢાંકી દો.`
   :`${W} there is a risk of frost ${P} early in the morning. It may fall to ${f(tn)}°, so ice can form on crops. Give light irrigation the evening before and cover nurseries.`],
  rain:['☔',gu?'વરસાદ':'Rain',(()=>{const r=h&&spell(j=>(h.precipitation_probability[j]||0)>=40);return gu?`${W} ${P} વરસાદ આવવાની શક્યતા ${f(rp)} ટકા છે.${r?` ${r} દરમિયાન`:''} આશરે ${r1(mm)} મિમી વરસાદ પડી શકે. પિયત અને કાપણી મુલતવી રાખો, અને ખળામાં પડેલો પાક ઢાંકી દો.`
   :`${W} there is a ${f(rp)}% chance of rain ${P}${r?`, mostly ${r}`:''}, about ${r1(mm)} mm. Put off irrigation and harvesting, and cover any produce left in the open.`})()],
  shower:['🌦️',gu?'હળવો વરસાદ':'Light showers',(()=>{const r=h&&spell(j=>(h.precipitation_probability[j]||0)>=30);return gu?`${W} ${P} હળવા વરસાદની શક્યતા ${f(rp)} ટકા છે.${r?` ${r} દરમિયાન થોડાં ઝાપટાં પડી શકે.`:''} પિયત એક દિવસ રોકી રાખો.`
   :`${W} there is a ${f(rp)}% chance of light showers ${P}${r?`, mostly ${r}`:''}. Hold irrigation for a day.`})()],
  wind:['💨',gu?'પવન: દવા ન છાંટો':'Wind: avoid spraying',(()=>{const r=h&&spell(j=>h.wind_speed_10m[j]>=15);return gu?`${W} ${P} પવન વધારે રહેશે.${r?` ${r} દરમિયાન`:''} પવન ${f(w)} કિમી પ્રતિ કલાક સુધી ફૂંકાશે. આ સમયે દવા છાંટશો તો દવા ઊડીને બગડશે${sprR?`, એટલે દવાનો છંટકાવ ${sprR} કરો.`:'.'}`
   :`${W} it will be windy ${P}, up to ${f(w)} km/h${r?` ${r}`:''}. Spray will drift and be wasted${sprR?`, so spray ${sprR} instead.`:'.'}`})()],
  storm:['🌬️',gu?'જોરદાર પવન':'Strong wind',gu?`${W} ${P} જોરદાર પવનની શક્યતા છે. પવનના આંચકા ${f(gs)} કિમી પ્રતિ કલાક સુધી પહોંચી શકે. દવા ન છાંટો, અને શેડ તથા છાપરાં બાંધી રાખો.${COAST.has(D[k].slug)?' માછીમારો દરિયામાં જતાં પહેલાં સત્તાવાર ચેતવણી તપાસે.':''}`
   :`${W} strong wind is likely ${P}, with gusts up to ${f(gs)} km/h. Do not spray, and tie down sheds and roofs.${COAST.has(D[k].slug)?' Fishermen should check official warnings before going to sea.':''}`],
  heat:['🌡️',gu?'ગરમી':'Heat',(()=>{const r=h&&spell(j=>h.temperature_2m[j]>=38);return gu?`${W} ${P} ભારે ગરમી રહેશે.${r?` ${r} દરમિયાન`:''} તાપમાન ${f(tx)} ડિગ્રી સુધી જશે. આ સમયે ખેતરમાં કામ ટાળો, પૂરતું પાણી પીઓ, અને પશુઓને છાંયડામાં રાખો.`
   :`${W} it will be very hot ${P}, up to ${f(tx)}°${r?` ${r}`:''}. Avoid field work then, drink plenty of water, and keep livestock in the shade.`})()],
  dry:['☀️',gu?'સૂકી હવા: પિયત':'Dry air: irrigation',gu?`${W} હવા સૂકી અને તડકો તેજ રહેશે, એટલે પાક જમીનમાંથી આશરે ${r1(et)} મિમી પાણી ગુમાવશે.${rain7<2?' આ અઠવાડિયે વરસાદની શક્યતા નથી.':''} જમીનનો ભેજ જોઈને પિયતનું આયોજન કરો.`
   :`${W} the air will be dry and the sun strong, so crops will lose about ${r1(et)} mm of water.${rain7<2?' No rain is expected this week.':''} Check soil moisture and plan irrigation.`],
  good:['✅',gu?'ખેતીકામ માટે સારો દિવસ':'Good day for field work',gu?`${W} ${P} હવામાન સારું રહેશે. પવન હળવો છે અને વરસાદની શક્યતા નથી. દવાનો છંટકાવ અને ખેતીકામ માટે સારો દિવસ છે${sprR?`, ખાસ કરીને ${sprR}`:''}.`
   :`${W} the weather ${P} will be good: light wind and no rain. A good day for spraying and field work${sprR?`, especially ${sprR}`:''}.`]
 };
 const al=advs(k,i).sort((a,b)=>A[b].l-A[a].l);
 return al.map(a=>({key:a,l:A[a].l,icon:M[a][0],title:M[a][1],text:M[a][2]}))}
function ensureH(k){const s=D[k].slug;if(H[s])return Promise.resolve();return J('data/d/'+s+'.json').then(j=>{H[s]=j.hourly}).catch(()=>{})}

// Visitor counting (GoatCounter: no cookies, no personal data). Counts button taps as events.
const gcEv=n=>{try{window.goatcounter&&goatcounter.count&&goatcounter.count({path:n,title:n,event:true})}catch(e){}};
if(matchMedia('(display-mode: standalone)').matches)addEventListener('load',()=>setTimeout(()=>gcEv('app-open'),1500));
// ---- Gujarati voice alert: the phone's own text-to-speech (most listeners use Android) ----------
let playing=-1,sayTok=0,noVoice=false,SND=store.get('gw-snd')!=='0';
const hasTTS='speechSynthesis' in window;
const guVoice=()=>hasTTS&&speechSynthesis.getVoices().find(v=>/^gu/i.test(v.lang));
// After 6 pm the day is mostly over, so speak about tomorrow.
const sayDay=()=>0;  /* the bulletin is today's, read as written */
const SITE='https://gujarathavaman.in/';
function sayText(k){const al=(fullAlerts(k,Math.max(0,S.data[k].daily.time.indexOf(ymd(istNow()))),'gu')||[]).filter(x=>x.key!=='good').slice(0,4);
 return bulPlain(k,'gu')+' '+'આ આગાહી કમ્પ્યુટર મોડેલની છે; સત્તાવાર ચેતવણી માટે હવામાન વિભાગની સૂચના જુઓ. વધુ માહિતી: ગુજરાત હવામાન ડોટ ઇન.'}
function sayTextOld(k){const i=sayDay(),f=Math.round,dt=S.data[0].daily.time,n=dt.length,G=(v,j)=>g(k,v,j);
 const sky=j=>{const c=dCode(k,j),w=T.gu.wc[c];return c<=1?'આકાશ ચોખ્ખું રહેશે':c===2?'આકાશ થોડું વાદળછાયું રહેશે':c===3?'આકાશ વાદળછાયું રહેશે':w?w+' થઈ શકે છે':'આકાશ મોટે ભાગે ચોખ્ખું રહેશે'};
 const rainS=j=>{const rp=rainD(k,j).p,mm=rainD(k,j).mm;return rp<20?'વરસાદની શક્યતા નથી':rp<40?`વરસાદની થોડી, ${rp} ટકા શક્યતા છે`:`વરસાદની ${rp} ટકા શક્યતા છે${mm>=1?`, અને આશરે ${f(mm)} મિલીમીટર વરસાદ પડી શકે`:''}`};
 const W=i?'આવતીકાલે':'આજે',tn=G('temperature_2m_min',i),tx=G('temperature_2m_max',i),w=G('wind_speed_10m_max',i),rh=G('relative_humidity_2m_max',i);
 const px=pToday(P),pd=px&&(i?P.days[P.days.indexOf(px)+1]:px);
 let t=`${D[k].gu} જિલ્લાનું ${i?'આવતીકાલનું':'આજનું'} હવામાન.${pd?` ${W} ${pd.vaar}, ${pLine(pd)} છે.`:''} ${W} ${sky(i)}. સવારે તાપમાન આશરે ${f(tn)} ડિગ્રી રહેશે, અને બપોરે ${f(tx)} ડિગ્રી સુધી જશે. ${rainS(i)}. પવન ${w<10?'ધીમો રહેશે':w<20?`મધ્યમ, આશરે ${f(w)} કિલોમીટર પ્રતિ કલાક રહેશે`:`વધારે, ${f(w)} કિલોમીટર પ્રતિ કલાક સુધી રહેશે`}.${rh>=90?' વહેલી સવારે હવામાં ભેજ ઘણો રહેશે.':''} `;
 const al=fullAlerts(k,i,'gu').filter(x=>x.key!=='good').slice(0,3);
 t+=al.length?'ધ્યાન રાખવા જેવી વાત. '+al.map(x=>x.text).join(' ')+' ':`${W} હવામાનની કોઈ ચેતવણી નથી.${advs(k,i).includes('good')?' દવાના છંટકાવ અને ખેતીકામ માટે દિવસ સારો છે.':''} `;
 const nx=[i+1,i+2].filter(j=>j<n);
 if(nx.length){const a=nx.map(j=>G('temperature_2m_min',j)),b=nx.map(j=>G('temperature_2m_max',j)),d=a[a.length-1]-tn,wet=nx.filter(j=>rainD(k,j).p>=40);
  t+=`આગામી બે દિવસ: સવારનું તાપમાન ${f(Math.min(...a))} થી ${f(Math.max(...a))} ડિગ્રી, અને બપોરનું ${f(Math.min(...b))} થી ${f(Math.max(...b))} ડિગ્રી રહેશે.${d<=-2?' ઠંડી થોડી વધશે.':d>=2?' ઠંડી થોડી ઘટશે.':''} ${wet.length?wet.map(j=>j===i+1?(i?'પરમ દિવસે':'આવતીકાલે'):dlab(dt[j])+'ના રોજ').join(' અને ')+' વરસાદની શક્યતા છે.':'વરસાદની શક્યતા નથી.'} `}
 {const q=irr(k,i);t+=`પિયત: ${q.lab}. ${q.why} `}
 {const p=pashuDay(k,i);t+=`પશુપાલકો માટે: ${pashuTag(p).split(' · ').join(', ')}. ${pashuMilk(p)} `}
 return t+'આ આગાહી કમ્પ્યુટર મોડેલની છે; સત્તાવાર ચેતવણી માટે હવામાન વિભાગની સૂચના જુઓ. વધુ માહિતી: ગુજરાત હવામાન ડોટ ઇન.'}
const WA='<svg viewBox="0 0 32 32" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7a10.7 10.7 0 0 1-5.5-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-2.6-1.6 9.7 9.7 0 0 1-1.8-2.2c-.2-.3 0-.5.1-.7l.5-.6.3-.5a.6.6 0 0 0 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.8.8a3.2 3.2 0 0 0 2.1-1.5 2.6 2.6 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.4z"/></svg>';
function sayBar(k,top){if(!S)return'';const gu=L==='gu',on=playing===k,i=sayDay(),when=i?(gu?'આવતીકાલનું':"tomorrow's"):(gu?'આજનું':"today's");
 const lab=on?(gu?'રોકો':'Stop'):(gu?`${when} હવામાન બુલેટિન સાંભળો`:`Listen to ${when} weather bulletin (Gujarati)`);
 return `<div class="say">${hasTTS?`<button type="button" class="play ${on?'on':'spk-a'}" data-say="${k}" style="display:inline-flex;align-items:center;gap:6px">${SPK} ${esc(lab)}</button>`:''}<button type="button" class="wa" data-share="${k}" aria-label="WhatsApp">${WA}WhatsApp</button><button type="button" class="pic" data-card="${k}">📷 ${gu?'ચિત્ર મોકલો':'Share picture'}</button>${hasTTS&&!top?`<button type="button" class="auto" data-auto aria-pressed="${SND}" title="${esc(gu?'નકશા પર જિલ્લો દબાવતાં ચેતવણી બોલે':'Speak the alert when a district is tapped on the map')}">${SND?'🔊 '+(gu?'નકશો દબાવતાં બોલે: ચાલુ':'Speak on map tap: on'):'🔇 '+(gu?'નકશો દબાવતાં બોલે: બંધ':'Speak on map tap: off')}</button>`:''}</div>`+
  (noVoice?`<p class="novoice">${esc(gu?'આ ફોનમાં ગુજરાતી અવાજ નથી. ફોનના Settings માં "Text-to-speech" શોધો → Speech Services by Google → Install voice data → ગુજરાતી ડાઉનલોડ કરો.':'This phone has no Gujarati voice. In Settings search "Text-to-speech" → Speech Services by Google → Install voice data → download Gujarati.')}</p>`:'')}
function stopSay(){sayTok++;if(hasTTS)speechSynthesis.cancel();playing=-1}
async function playD(k){if(playing===k){stopSay();renderWhy();return}stopSay();if(!hasTTS)return;gcEv('listen-'+D[k].slug);const tok=++sayTok;await Promise.race([ensureH(k),new Promise(r=>setTimeout(r,1500))]);if(tok!==sayTok)return;const v=guVoice();
 const fail=()=>{if(tok!==sayTok)return;sayTok++;gcEv('no-gujarati-voice');speechSynthesis.cancel();playing=-1;noVoice=true;renderWhy()};
 if(!v){fail();return}
 noVoice=false;playing=k;renderWhy();let started=false;const u=new SpeechSynthesisUtterance(sayText(k));u.voice=v;u.lang=v.lang;u.rate=.9;
 u.onstart=()=>{started=true};u.onend=()=>{if(tok===sayTok){playing=-1;renderWhy()}};u.onerror=()=>{if(!started)fail()};
 speechSynthesis.speak(u);setTimeout(()=>{if(!started)fail()},3000)}
// ---- Picture card for WhatsApp: made on the phone with canvas, nothing stored on the server -------
function wrapLines(ctx,text,maxW){const words=text.split(' '),out=[];let line='';
 for(const w of words){const t=line?line+' '+w:w;if(ctx.measureText(t).width>maxW&&line){out.push(line);line=w}else line=t}if(line)out.push(line);return out}
async function makeCard(k){const W=1080,Hh=1350,c=document.createElement('canvas');c.width=W;c.height=Hh;const x=c.getContext('2d');
 try{await document.fonts.load('700 60px "Hind Vadodara"');await document.fonts.load('500 40px "Hind Vadodara"')}catch(e){}
 const F=(w,sz)=>`${w} ${sz}px "Hind Vadodara","Noto Sans Gujarati",sans-serif`,i=sayDay(),d=S.data[k],cur=d.current||{};
 x.fillStyle='#1b5632';x.fillRect(0,0,W,Hh);x.fillStyle='#f3f6f3';x.fillRect(0,330,W,Hh-330-120);
 x.fillStyle='#fff';x.font=F(700,84);x.fillText(D[k].gu+' હવામાન',60,130);
 x.font=F(500,40);x.fillStyle='#cfe3d5';const dt=S.data[0].daily.time[i];x.fillText(`${i?'આવતીકાલે':'આજે'}, ${new Date(dt+'T12:00:00').toLocaleDateString('gu-IN',{weekday:'long',day:'numeric',month:'long'})}`,60,195);
 x.font=F(700,96);x.fillStyle='#e9b61b';x.fillText(`${Math.round(g(k,'temperature_2m_min',i))}° / ${Math.round(g(k,'temperature_2m_max',i))}°`,60,300);
 x.font=F(500,34);x.fillStyle='#e6f1e9';x.fillText(`લઘુતમ / મહત્તમ · વરસાદ ${Math.round(rainD(k,i).p)}%`,520,292);
 let y=410;const al=fullAlerts(k,i,'gu').slice(0,3);
 if(!al.length){x.font=F(700,52);x.fillStyle='#16231b';x.fillText('✅ ખાસ ચેતવણી નથી',60,y+20)}
 for(const a of al){x.font=F(700,50);x.fillStyle='#16231b';x.fillText(`${a.icon} ${a.title}`,60,y);y+=64;
  x.font=F(500,36);x.fillStyle='#33443a';const ls=wrapLines(x,a.text,W-120).slice(0,4);ls.forEach(l=>{x.fillText(l,60,y);y+=50});y+=34;if(y>Hh-200)break}
 // Next three days, as small boxes
 const nd=[i+1,i+2,i+3].filter(j=>S.data[k].daily.time[j]);y=Math.max(y,560);
 x.font=F(700,40);x.fillStyle='#1b5632';x.fillText('આગામી દિવસો',60,y);y+=24;
 nd.forEach((j,n)=>{const bx=60+n*330,by=y;x.fillStyle='#fff';x.strokeStyle='#dfe6e0';x.lineWidth=3;x.beginPath();x.roundRect?x.roundRect(bx,by,300,190,24):x.rect(bx,by,300,190);x.fill();x.stroke();
  x.fillStyle='#16231b';x.font=F(700,36);x.fillText(new Date(S.data[0].daily.time[j]+'T12:00:00').toLocaleDateString('gu-IN',{weekday:'short',day:'numeric'}),bx+24,by+56);
  x.font=F(700,46);x.fillText(`${Math.round(g(k,'temperature_2m_min',j))}° / ${Math.round(g(k,'temperature_2m_max',j))}°`,bx+24,by+118);
  x.font=F(500,30);x.fillStyle='#33443a';x.fillText(`વરસાદ ${Math.round(rainD(k,j).p)}%`,bx+24,by+165)});
 y+=230;
 // Crop to the content (at least square), then the footer
 const outH=Math.max(1080,y+120),o=document.createElement('canvas');o.width=W;o.height=outH;const ox=o.getContext('2d');
 ox.drawImage(c,0,0,W,outH-120,0,0,W,outH-120);
 ox.fillStyle='#1b5632';ox.fillRect(0,outH-120,W,120);ox.font=F(700,48);ox.fillStyle='#e9b61b';ox.fillText('gujarathavaman.in',60,outH-48);
 ox.font=F(500,26);ox.fillStyle='#cfe3d5';ox.textAlign='right';ox.fillText('મોડેલની આગાહી · સત્તાવાર ચેતવણી માટે IMD',W-50,outH-50);
 return new Promise(r=>o.toBlob(r,'image/png'))}
async function shareCard(k){gcEv('card-'+D[k].slug);await Promise.race([ensureH(k),new Promise(r=>setTimeout(r,1500))]);
 const blob=await makeCard(k),name=`${D[k].slug}-havaman.png`,f=new File([blob],name,{type:'image/png'}),url=SITE+D[k].slug+'/';
 try{if(navigator.canShare&&navigator.canShare({files:[f]})){await navigator.share({files:[f],text:`${D[k].gu} હવામાન: ${url}`});return}}catch(e){if(e&&e.name==='AbortError')return}
 const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000)}

// WhatsApp opens directly with a short written alert and the district's own page link.
async function shareD(k){gcEv('whatsapp-'+D[k].slug);await Promise.race([ensureH(k),new Promise(r=>setTimeout(r,1500))]);const url=SITE+D[k].slug+'/?listen=1',b=bulText(k,'gu');
 const al=(fullAlerts(k,Math.max(0,S.data[k].daily.time.indexOf(ymd(istNow()))),'gu')||[]).slice(0,4);
 const half=b.P.slice(0,Math.min(3,Math.ceil(b.P.length/2)));
 const tx=`📢 *${b.head}*\n\n`+half.map(x=>(x[0]?`*${x[0]}:* `:'')+x[1]).join('\n\n')
  +`\n\n👉 *પૂરી આગાહી જોવા માટે નીચેની લિંક પર ક્લિક કરો:*\n${SITE+D[k].slug}/\n\n📲 રોજનું બુલેટિન WhatsApp પર: ${WCH}`;
 location.href='https://wa.me/?text='+encodeURIComponent(tx)}
if(hasTTS){speechSynthesis.getVoices();speechSynthesis.addEventListener?.('voiceschanged',()=>renderWhy())}

// ---- Data -------------------------------------------------------------------------------
const J=p=>fetch(p+'?'+Math.floor(Date.now()/6e5),{cache:'no-store'}).then(r=>r.ok?r.json():Promise.reject(r.status));
function loadDistrict(){const s=D[sel].slug;if(H[s])return;J('data/d/'+s+'.json').then(j=>{H[s]=j.hourly;if(D[sel].slug===s){try{renderHeader()}catch(e){}renderActions();renderHours();renderFarm();/* the district's own hourly spray rule can change its verdict: redraw every count that uses it */try{renderState();renderTable();renderBulletin()}catch(e){}}}).catch(()=>{})}
renderAll();
J('data/summary.json').then(j=>{if(Array.isArray(j.data)&&j.data.length===D.length){S=j;renderAll()}document.documentElement.classList.remove('swap')}).catch(()=>{document.documentElement.classList.remove('swap');$('status').textContent='—'});
let P=null;
function renderPstrip(){const a=$('pstrip'),x=pToday(P);if(!a||!x)return;a.href='/panchang/'+D[sel].slug+'/';let ch='';
 if(S){const d=S.data[sel].daily,now=istNow(),nm=now.getHours()*60+now.getMinutes(),sr=isoMin(d.sunrise[0]),ss=isoMin(d.sunset[0]),nsr=d.sunrise[1]?isoMin(d.sunrise[1])+1440:sr+1440;
  const cur=curChog({sr,ss,nsr},now.getDay(),nm);if(cur)ch=` · ચોઘડિયું: <b>${cur.n}</b> (${mm2(cur.b)} સુધી)`}
 const mk=pMarks(P,x).map(m=>m[0]+' '+m[1]).join(' · ');a.innerHTML=`<span>📅 <b>${esc(x.vaar)}</b> · ${esc(pLine(x))} · નક્ષત્ર: ${esc(x.nak)}${ch}${mk?`<br><b style="color:#ffe08a">${esc(mk)}</b>`:''}</span><span style="margin-left:auto;font-weight:700;color:#ffe08a">પંચાંગ →</span>`;a.hidden=false}
J('data/panchang.json').then(j=>{P=j;renderPstrip()}).catch(()=>{});
setInterval(()=>{try{renderPstrip()}catch(e){}},60000);
loadDistrict();
J('data/alerts.json').then(j=>{AL=j;renderAlerts();try{renderIMD()}catch(e){}if(S)try{renderAll()}catch(e){}}).catch(()=>{AL={ok:false,checked_at:new Date().toISOString()};renderAlerts()});
J('data/schemes.json').then(j=>{SCH=j;renderGov()}).catch(()=>{});
J('data/khedut_teaser.json').then(j=>{KS=j;renderKS()}).catch(()=>{});
J('data/spray.json').then(j=>{SPRAY=j;if(S)try{renderAll()}catch(e){}}).catch(()=>{});
J('data/imd_bulletin.json').then(j=>{IMDB=j;try{renderIMD()}catch(e){}if(S)renderAll()}).catch(()=>{});
J('data/imd.json').then(j=>{IMD=j;renderIMD();renderFarm()}).catch(()=>{IMD={checked_at:new Date().toISOString(),observed:{ok:false},documents:{}};renderIMD()});
J('geo/gujarat-districts.json').then(j=>{GEO=j;drawGuj()}).catch(()=>{});
new ResizeObserver(()=>drawGuj()).observe($('map'));
J('data/cyclones.json').then(j=>{CY=j;renderCyclones()}).catch(()=>{CY={ok:false,storms:[]};renderCyclones()});
new IntersectionObserver((es,o)=>{if(es.some(e=>e.isIntersecting)){$('cyMap').dataset.go='1';drawMap();o.disconnect()}},{rootMargin:'300px'}).observe($('cyMap'));

const ro=new ResizeObserver(drawHours);ro.observe($('hrFig'));

function pick(k){sel=k;CROPMORE=false;store.set('gw-d',D[k].slug);loadDistrict();renderAll()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-card],[data-crop],[data-say],[data-share],[data-auto],[data-mode],[data-day],[data-met],[data-alf],[data-cyb],[data-storm],[data-sort],.tile,.gmap path[data-k],tbody tr');if(!b)return;
 if(b.dataset.card!=null){shareCard(+b.dataset.card);return}
 if(b.dataset.psay){stopSay();gcEv('listen-pashu-'+D[sel].slug);pSpeak(pashuSay(sel,sayDay()),b,SPK+' '+(L==='gu'?'પશુપાલન સલાહ સાંભળો':'Listen (Gujarati)'));return}if(b.dataset.crop){const v=b.dataset.crop;if(v==='-more'||v==='-less'){CROPMORE=v==='-more';renderFarm();return}CROP=v;store.set('gw-crop',CROP);gcEv('crop-'+CROP);renderFarm();return}
 if(b.dataset.say!=null){playD(+b.dataset.say);return}
 if(b.dataset.share!=null){shareD(+b.dataset.share);return}
 if(b.dataset.auto!=null){SND=!SND;store.set('gw-snd',SND?'1':'0');if(!SND)stopSay();renderWhy();return}
 if(b.dataset.mode){MODE=b.dataset.mode;store.set('gw-mode',MODE);renderAll();if(b.closest('#farmer'))$('farmer').scrollIntoView({behavior:'smooth'});return}
 if(b.dataset.day!=null){day=+b.dataset.day;renderState();renderTable();return}
 if(b.dataset.sort){const k=b.dataset.sort;if(sortK===k)sortDir=-sortDir;else{sortK=k;sortDir=k==='name'?1:-1}renderTable();return}
 if(b.dataset.met){met=b.dataset.met;renderState();return}
 if(b.dataset.alf){alF=b.dataset.alf;renderAlerts();return}
 if(b.dataset.cyb){cyB=b.dataset.cyb;renderCyclones();return}
 if(b.dataset.storm){const s=storms().find(x=>String(x.id)===b.dataset.storm);if(s&&map&&s.lat!=null)map.setView([s.lat,s.lon],5);return}
 if(b.dataset.k!=null){const inMap=!!b.closest('#map');pick(+b.dataset.k);if(inMap)mapPick(+b.dataset.k);else $('top').scrollIntoView({behavior:'smooth'})}});
$('dSel').addEventListener('change',e=>{const k=+e.target.value;if(PD&&D[k].slug!==PD){store.set('gw-d',D[k].slug);location.href='/'+D[k].slug+'/';return}pick(k)});
document.addEventListener('change',e=>{if(e.target.id==='cySel'){cySel=e.target.value;renderCyclones()}});
// Share today's bulletin on WhatsApp: the opening of the bulletin plus the link (WhatsApp links have a length limit).
if($('buWa')){$('buWa').innerHTML=WA+(L==='gu'?' આ બુલેટિન WhatsApp પર મોકલો':' Share this bulletin on WhatsApp');$('buWa').style.cssText+=';font-size:16px;padding:10px 16px';
$('buWa').addEventListener('click',()=>{gcEv('whatsapp-bulletin');location.href='https://wa.me/?text='+encodeURIComponent(bulletinShort())});
$('buCopy').addEventListener('click',async()=>{gcEv('copy-bulletin');const tx=bulletinShort();try{await navigator.clipboard.writeText(tx);$('buCopy').textContent=t('copied')}catch(e){const r=document.createRange();r.selectNodeContents($('bul'));const sl=getSelection();sl.removeAllRanges();sl.addRange(r)}setTimeout(()=>{$('buCopy').textContent=t('copy')},2500)});}
// Installable app: Android shows the install prompt; we offer it from a header button.
let instEv=null;addEventListener('beforeinstallprompt',e=>{e.preventDefault();instEv=e;$('installBtn').hidden=false});
document.addEventListener('click',e=>{const b=e.target.closest('.wk2 .mo');if(!b)return;const w=b.nextElementSibling;w.hidden=!w.hidden;b.setAttribute('aria-expanded',String(!w.hidden));b.textContent=(L==='gu'?(w.hidden?'વધુ ▾':'ઓછું ▴'):(w.hidden?'More ▾':'Less ▴'))});
document.addEventListener('click',e=>{const b=e.target.closest('.cfb');if(!b)return;const w=b.nextElementSibling;if(w){w.hidden=!w.hidden;b.setAttribute('aria-expanded',String(!w.hidden))}});
addEventListener('appinstalled',()=>{instEv=null;$('installBtn').hidden=true;$('appTop').hidden=true;$('appHelp').hidden=true});
/* install button beside the panchang button: hidden once the site is opened as an app */
{const inApp=matchMedia('(display-mode: standalone)').matches||navigator.standalone===true,ab=$('appTop'),hp=$('appHelp');
 if(inApp)ab.hidden=true;
 ab.addEventListener('click',async()=>{gcEv('install-top');
  if(instEv){instEv.prompt();const ch=await instEv.userChoice.catch(()=>({}));if(ch&&ch.outcome==='accepted'){gcEv('install-accepted');ab.hidden=true}instEv=null;return}
  const ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),gu=L==='gu';
  hp.innerHTML=ios?(gu?'📲 <b>iPhone પર:</b> Safari માં નીચે <b>શેર ⬆️</b> બટન દબાવો → <b>Add to Home Screen</b> (હોમ સ્ક્રીન પર ઉમેરો) → <b>Add</b>. પછી હોમ સ્ક્રીન પરથી સીધું ખોલો.':'📲 <b>On iPhone:</b> in Safari tap <b>Share ⬆️</b> → <b>Add to Home Screen</b> → <b>Add</b>.')
   :(gu?'📲 બ્રાઉઝરના મેનુ <b>⋮</b> માં <b>Install app</b> કે <b>Add to Home screen</b> (હોમ સ્ક્રીન પર ઉમેરો) દબાવો.':'📲 Open the browser menu <b>⋮</b> and tap <b>Install app</b> or <b>Add to Home screen</b>.');
  hp.hidden=!hp.hidden})}
$('installBtn').addEventListener('click',async()=>{if(!instEv)return;gcEv('install-click');instEv.prompt();const ch=await instEv.userChoice.catch(()=>({}));if(ch&&ch.outcome==='accepted')gcEv('install-accepted');instEv=null;$('installBtn').hidden=true});
if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('/sw.js').catch(()=>{});
$('langBtn').addEventListener('click',()=>{L=L==='gu'?'en':'gu';store.set('gw-lang',L);$('sbMenu').open=false;renderAll()});
document.addEventListener('click',e=>{const m=$('sbMenu');if(m&&m.open&&!m.contains(e.target))m.open=false});document.addEventListener('keydown',e=>{const m=$('sbMenu');if(e.key==='Escape'&&m&&m.open){m.open=false;m.querySelector('summary').focus()}});
}
