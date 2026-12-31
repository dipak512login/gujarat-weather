"""The one small site header used on every page: logo and name (link to the home page)
on the left, a menu on the right. template.html carries its own copy of the same markup,
because its menu items are updated by the page's script (district links, English)."""

CSS = (
    ".sitebar{position:sticky;top:0;z-index:60;background:#163f27;color:#fff;box-shadow:0 1px 6px rgba(0,0,0,.25)}"
    ".sb{max-width:1240px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:8px;padding:6px max(3vw,10px);min-height:54px;box-sizing:border-box}"
    ".sb-home{display:inline-flex!important;align-items:center;gap:8px;color:#fff!important;text-decoration:none;font-weight:700;font-size:18px!important;line-height:1.15;min-width:0}"
    ".sb-home img{width:48px!important;height:48px!important;border-radius:12px;flex:none}"
    ".sb-q{display:flex;gap:6px;flex:none}.sb-q a{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:1px;min-width:50px;padding:4px 6px;border-radius:12px;"
    "background:#ffffff1f;color:#fff!important;text-decoration:none;font-size:11.5px!important;font-weight:700;line-height:1.1;white-space:nowrap}.sb-q a i{font-style:normal;font-size:19px;line-height:1}.sb-q a{text-align:center}"
    "@media(max-width:400px){.sb-home{font-size:15px!important}.sb-home img{width:42px!important;height:42px!important}.sb-q a{min-width:44px;padding:4px 4px;font-size:10.5px!important}}"
    ".sb-back{max-width:1240px;margin:0 auto;padding:0 max(3vw,10px) 6px;box-sizing:border-box}.sb-back[hidden]{display:none}"
    ".sb-back a{display:inline-flex!important;align-items:center;gap:6px;min-height:34px;padding:0 14px;border-radius:999px;background:#e9b61b;color:#16231b!important;"
    "text-decoration:none;font-weight:700;font-size:15px!important;line-height:1}"
    # bottom bar + tile sheet
    "body{padding-bottom:74px!important}"
    ".gwnav{position:fixed;left:0;right:0;bottom:0;z-index:70;background:#fff;box-shadow:0 -3px 12px rgba(0,0,0,.16);padding-bottom:env(safe-area-inset-bottom)}"
    ".gwnav .gwbar{max-width:640px;margin:0 auto;display:flex;justify-content:space-around}"
    ".gwnav a,.gwnav button,.gwnav summary{flex:1;display:flex!important;flex-direction:column;align-items:center;gap:2px;padding:7px 0 8px;background:none;border:0;font:inherit;"
    "font-size:12.5px!important;font-weight:700;color:#4d5d53!important;text-decoration:none;cursor:pointer;list-style:none;min-height:56px;box-sizing:border-box}"
    ".gwnav summary::-webkit-details-marker{display:none}.gwnav i{font-style:normal;font-size:22px;line-height:1.1}.gwnav .on{color:#1b5632!important}"
    ".gwnav details{flex:1;display:flex}.gwnav details>summary{width:100%}"
    ".gwsheet{position:fixed;left:0;right:0;bottom:calc(64px + env(safe-area-inset-bottom));z-index:69;background:#fff;border-radius:22px 22px 0 0;box-shadow:0 -8px 28px rgba(0,0,0,.3);"
    "max-height:calc(100vh - 140px);overflow:auto;padding:8px 12px 12px}.gwsheet .gwin{max-width:640px;margin:0 auto;display:block}.gwsheet .gwin>div{display:block}"
    ".gwsheet:before{content:'';display:block;width:44px;height:5px;border-radius:3px;background:#cfd8d2;margin:2px auto 6px}"
    ".gwsheet h4{margin:8px 2px 6px;font-size:15px;color:#1b5632}.gwsheet .gwgr{display:grid;grid-template-columns:repeat(4,1fr);gap:7px}"
    ".gwsheet .gwgr a,.gwsheet .gwgr button{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:74px;padding:6px 2px;border-radius:14px;"
    "background:#eef4ef!important;border:0;color:#16231b!important;text-decoration:none;font:inherit;font-size:12.5px!important;font-weight:700;line-height:1.15;text-align:center;cursor:pointer}"
    ".gwsheet .gwgr i{font-style:normal;font-size:25px;line-height:1}.gwsheet .gwgr img.gwi{width:34px!important;height:34px!important}.gwnav img.gwi{width:28px!important;height:28px!important}.sb-q img.gwi{width:24px!important;height:24px!important}.gwsheet [hidden],.gwsheet .gwgr [hidden]{display:none!important}"
    ".gwmenu[open]>summary{color:#1b5632!important}.gwmenu[open]:before{content:'';position:fixed;left:0;right:0;top:0;bottom:calc(64px + env(safe-area-inset-bottom));background:rgba(0,0,0,.38);z-index:68}"
    ".gwmenu.only-farm .g-w,.gwmenu.only-farm .g-m,.gwmenu.only-yoj .g-w,.gwmenu.only-yoj .g-f{display:none}"
    ".totop{bottom:84px!important}"
)


def ic(key, size=30):
    return f'<img class="gwi" src="/icons/m/{key}.webp" alt="" width="{size}" height="{size}" decoding="async">'


def _t(href, key, label, extra="", size=30):
    return f'<a href="{href}"{extra}>{ic(key, size)}{label}</a>'


GROUPS = [
    ("g-w", "🌦️ હવામાન", [("/", "today", "આજનું હવામાન"), ("/aavtikal-nu-havaman/", "tomorrow", "આવતીકાલ"), ("/chomasu-2027/", "monsoon", "ચોમાસું 2027"), ("/desi-vartaro/", "vartaro", "દેશી વરતારો"), ("/news/", "articles", "હવામાન લેખ")]),
    ("g-f", "🌾 ખેતી", [("/khedut-samachar/", "samachar", "ખેડૂત સમાચાર"), ("/crop-advice/", "crop", "પાક સલાહ"), ("/vavetar-calendar/", "sowing", "વાવેતર કેલેન્ડર"), ("/pak-havaman/", "today", "પાક અને હવામાન"), ("/bagayat/", "bagayat", "બાગાયત"),
                       ("/pashupalan/", "pashu", "પશુપાલન"), ("/borewell/", "borewell", "બોરવેલ"),
                       ("/panchang/", "panchang", "પંચાંગ"), ("/sadhan/", "sadhan", "સાધનો"), ("/helpline/", "helpline", "હેલ્પલાઇન")]),
    ("g-m", "💰 બજાર અને યોજના", [("/bajar-bhav/", "bhav", "બજારભાવ"), ("/kesar-keri/", "kesar", "કેસર કેરી ભાવ"), ("/khedut-subsidy/", "subsidy", "સબસિડી"), ("/government-schemes/", "yojana", "સરકારી યોજના"), ("/about/", "about", "વિશે")]),
]


def sheet(extra_last=""):
    out = []
    for cls, title, items in GROUPS:
        tiles = "".join(_t(h, i, l) for h, i, l in items)
        if cls == "g-m":
            tiles += extra_last
        out.append(f'<div class="{cls}"><h4>{title}</h4><div class="gwgr">{tiles}</div></div>')
    return "".join(out)


QUICK = ('<nav class="sb-q" aria-label="ઝડપી લિંક">' + _t("/aavtikal-nu-havaman/", "tomorrow", "આવતીકાલ<br>હવામાન", size=24) + _t("/khedut-samachar/", "samachar", "ખેડૂત<br>સમાચાર", size=24)
         + _t("/chomasu-2027/", "monsoon", "ચોમાસું 2027") + "</nav>")


def bottom(extra_last=""):
    return ('<nav class="gwnav" aria-label="મુખ્ય મેનુ"><div class="gwbar">'
            '<a href="/" data-t="w">' + ic("today", 26) + 'હવામાન</a>'
            '<button type="button" data-g="only-farm">' + ic("crop", 26) + 'ખેતી</button>'
            '<a href="/bajar-bhav/" data-t="m">' + ic("bhav", 26) + 'બજારભાવ</a>'
            '<button type="button" data-g="only-yoj">' + ic("subsidy", 26) + 'યોજના</button>'
            '<details class="gwmenu" id="sbMenu"><summary aria-label="બધી સેવાઓ">' + ic("all", 26) + '<span id="menuT">બધું</span></summary>'
            f'<div class="gwsheet"><div class="gwin">{sheet(extra_last)}</div></div></details>'
            '</div></nav>')


DISTRICT_SLUGS = "vav-tharad,banaskantha,kutch,patan,mehsana,gandhinagar,sabarkantha,aravalli,morbi,surendranagar,ahmedabad,kheda,mahisagar,panchmahal,dahod,devbhoomi-dwarka,jamnagar,rajkot,botad,anand,vadodara,chhota-udaipur,porbandar,junagadh,amreli,bhavnagar,bharuch,narmada,gir-somnath,surat,tapi,navsari,dang,valsad"

BAR_JS = ("<script>(function(){var m=document.getElementById('sbMenu');if(!m)return;var p=location.pathname,DS='" + DISTRICT_SLUGS + "';"
          "document.querySelectorAll('.gwnav [data-t]').forEach(function(a){var h=a.getAttribute('href');var dm=p.match(/^\\/([a-z-]+)\\//),isd=dm&&(','+DS+',').indexOf(','+dm[1]+',')>=0;if((h==='/'&&(p==='/'||p==='/index.html'||isd))||(h!=='/'&&p.indexOf(h)===0))a.classList.add('on')});"
          "document.querySelectorAll('.gwnav [data-g]').forEach(function(b){b.addEventListener('click',function(e){e.stopPropagation();var g=b.getAttribute('data-g'),same=m.open&&m.classList.contains(g);"
          "m.classList.remove('only-farm','only-yoj');if(same){m.open=false;return}m.classList.add(g);m.open=true})});"
          "m.querySelector('summary').addEventListener('click',function(ev){if(m.classList.contains('only-farm')||m.classList.contains('only-yoj')){m.classList.remove('only-farm','only-yoj');if(m.open)ev.preventDefault()}});"
          "document.addEventListener('click',function(e){if(m.open&&!m.querySelector('.gwsheet').contains(e.target)&&!m.querySelector('summary').contains(e.target)&&!e.target.closest('[data-g]'))m.open=false});"
          "document.addEventListener('keydown',function(e){if(e.key==='Escape')m.open=false})})()</script>")


CLOSE_JS = ("<script>document.addEventListener('click',e=>{document.querySelectorAll('details.sb-menu[open]').forEach(d=>{if(!d.contains(e.target))d.open=false})});"
            "document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('details.sb-menu[open]').forEach(d=>{d.open=false;d.querySelector('summary').focus()})})</script>")


# "← પાછા જાઓ" row under the header on every page except the home page and the 34 district pages.
# It goes back in history when the visitor came from this site, otherwise one level up (/crop-advice/rajkot/ -> /crop-advice/).
BACK = ('<div class="sb-back" id="sbBack" hidden><a href="/" id="sbBackA">← પાછા જાઓ</a></div>'
        "<script>(function(){var p=location.pathname,m=p.match(/^\\/([a-z-]+)\\/$/),b=document.getElementById('sbBack');"
        "if(p==='/'||p==='/index.html'||(m&&('," + DISTRICT_SLUGS + ",').indexOf(','+m[1]+',')>=0))return;"
        "var up=p.replace(/[^\\/]+\\/?$/,'')||'/',a=document.getElementById('sbBackA');a.href=up;b.hidden=false;"
        "a.addEventListener('click',function(e){try{if(document.referrer&&new URL(document.referrer).origin===location.origin&&history.length>1){e.preventDefault();history.back()}}catch(x){}})})()</script>")


def html():
    return ('<header class="sitebar"><div class="sb"><a class="sb-home" href="/"><img src="/icons/logo-96.png" alt="" width="48" height="48">ગુજરાત હવામાન</a>'
            f'{QUICK}</div>{BACK}</header>' + bottom() + BAR_JS)


# ---- Site footer: who runs the site, how to reach us, main links (same on every page) ----
FOOT_CSS = (
    ".sf{background:#163f27;color:#e8f1ea;margin-top:28px;padding:22px max(4vw,14px) 26px;font-size:16px;line-height:1.55}"
    ".sf .in{max-width:1240px;margin:0 auto}.sf .br{display:flex;gap:12px;align-items:center}.sf .br img{width:64px;height:64px;border-radius:14px}"
    ".sf .br b{font-size:22px;color:#fff}.sf .tg{margin:8px 0 14px;color:#cfe0d4}"
    ".sf .cols{display:block}.sf h3{color:#f2c230;font-size:17px;margin:10px 0 6px}"
    ".sf ul{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:8px}.sf li{margin:0}.sf li a{display:inline-block;padding:6px 12px;border:1px solid #ffffff38;border-radius:999px;background:#ffffff12;font-size:15px}.sf a{color:#fff;text-decoration:none}.sf a:hover{text-decoration:underline}"
    ".sf .bt{border-top:1px solid #ffffff2e;margin-top:14px;padding-top:12px;font-size:14px;color:#cfe0d4}.sf .bt a{color:#f2c230;font-weight:700}"
    ".sf .wch{display:inline-block;margin:0 0 12px;background:#25d366;color:#0b2e17!important;font-weight:800;border-radius:12px;padding:10px 14px;font-size:16px;text-decoration:none}"
    ".sf .fx{display:inline-block;margin-top:8px;background:#e9b61b;color:#16231b!important;font-weight:700;border-radius:999px;padding:7px 14px}"
)
FOOTER = (
    '<footer class="sf" id="siteFoot"><div class="in">'
    '<div class="br"><img src="/icons/logo-192.png" alt="" width="64" height="64"><b>ગુજરાત હવામાન</b></div>'
    '<p class="tg">ગુજરાતના ખેડૂતો માટે મફત હવામાન, પાક સલાહ અને પંચાંગ: સાદી ભાષામાં, દરરોજ. જાહેરાત નહીં.</p>'
    '<a class="wch" href="https://whatsapp.com/channel/0029VbF2trIIHphKmWQ7HA3q" rel="noopener" target="_blank">📲 WhatsApp ચેનલ ફોલો કરો: રોજનું હવામાન બુલેટિન ફોનમાં</a>'
    '<div class="cols"><div><h3>મુખ્ય સેવાઓ</h3><ul>'
    '<li><a href="/">આજનું હવામાન</a></li><li><a href="/aavtikal-nu-havaman/">આવતીકાલનું હવામાન</a></li><li><a href="/bagayat/">બાગાયતી ખેતી</a></li><li><a href="/borewell/">બોરવેલ</a></li><li><a href="/vavetar-calendar/">વાવેતર કેલેન્ડર</a></li><li><a href="/khedut-subsidy/">ખેડૂત સબસિડી</a></li><li><a href="/bajar-bhav/">આજના બજાર ભાવ</a></li><li><a href="/kesar-keri/">કેસર કેરી ભાવ</a></li><li><a href="/sadhan/">ખેડૂત સાધનો</a></li><li><a href="/helpline/">હેલ્પલાઇન</a></li>'
    '<li><a href="/chomasu-2027/">ચોમાસું 2027</a></li><li><a href="/desi-vartaro/">દેશી વરતારો</a></li><li><a href="/crop-advice/">પાક સલાહ</a></li>'
    '<li><a href="/pashupalan/">પશુપાલન</a></li><li><a href="/panchang/">આજનું પંચાંગ</a></li>'
    '<li><a href="/khedut-samachar/">ખેડૂત સમાચાર</a></li><li><a href="/government-schemes/">સરકારી યોજનાઓ</a></li><li><a href="/news/">હવામાન લેખ</a></li></ul></div>'
    '<div><h3>માહિતી</h3><ul>'
    '<li><a href="/about/">અમારા વિશે</a></li><li><a href="/strot-ane-paddhati/">સ્ત્રોત અને પદ્ધતિ</a></li>'
    '<li><a href="/asvikaran/">અસ્વીકરણ</a></li><li><a href="/sudhara-ane-fariyad/">સુધારા અને ફરિયાદ</a></li>'
    '<li><a href="mailto:gujarathavaman.in@gmail.com">સંપર્ક</a></li></ul></div></div>'
    '<a class="fx" href="/sudhara-ane-fariyad/">✍️ ભૂલ જણાય તો જણાવો</a>'
    '<p class="bt">તૈયાર કરનાર: Bhini ‘Farmer’ · ✉️ <a href="mailto:gujarathavaman.in@gmail.com">gujarathavaman.in@gmail.com</a><br>'
    'આ સરકારી વેબસાઇટ નથી. ડેટા: ECMWF અને બીજાં મોડેલ (Open-Meteo), IMD, NDMA SACHET, NOAA. સત્તાવાર ચેતવણી માટે IMD જુઓ.</p>'
    '</div></footer>'
)
