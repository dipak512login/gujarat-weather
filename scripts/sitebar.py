"""The one small site header used on every page: logo and name (link to the home page)
on the left, a menu on the right. template.html carries its own copy of the same markup,
because its menu items are updated by the page's script (district links, English)."""

CSS = (
    ".sitebar{position:sticky;top:0;z-index:60;background:#163f27;color:#fff;box-shadow:0 1px 6px rgba(0,0,0,.25)}"
    ".sb{max-width:1240px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:6px max(4vw,12px);min-height:54px;box-sizing:border-box}"
    ".sb-home{display:inline-flex!important;align-items:center;gap:9px;color:#fff!important;text-decoration:none;font-weight:700;font-size:19px!important;line-height:1.2}"
    ".sb-home img{width:32px!important;height:32px!important;border-radius:8px}"
    ".sb-menu{position:relative}"
    ".sb-menu>summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;gap:6px;min-height:42px;padding:0 15px;border-radius:999px;background:#ffffff22;color:#fff;font-weight:700;font-size:16px;line-height:1}"
    ".sb-menu>summary::-webkit-details-marker{display:none}.sb-menu[open]>summary{background:#fff;color:#163f27}"
    ".sb-list{position:absolute;right:0;top:calc(100% + 8px);background:#fff;border-radius:14px;box-shadow:0 10px 28px rgba(0,0,0,.28);"
    "min-width:230px;padding:6px;display:flex;flex-direction:column;z-index:61}"
    ".sb-list a,.sb-list button{display:flex!important;align-items:center;gap:8px;text-align:left;padding:11px 12px!important;border-radius:10px;color:#14201a!important;"
    "text-decoration:none;font:inherit;font-size:17px!important;font-weight:600;background:none!important;border:0;cursor:pointer;min-height:44px;width:100%;box-sizing:border-box}"
    ".sb-list a:hover,.sb-list button:hover{background:#eef4ef!important}.sb-list [hidden]{display:none!important}"
    ".sb-list img{width:22px!important;height:22px!important;border-radius:0}"
    ".sb-list hr{border:0;border-top:1px solid #e3e9e5;margin:4px 6px}"
    ".sb-back{max-width:1240px;margin:0 auto;padding:0 max(4vw,12px) 6px;box-sizing:border-box}.sb-back[hidden]{display:none}"
    ".sb-back a{display:inline-flex!important;align-items:center;gap:6px;min-height:34px;padding:0 14px;border-radius:999px;background:#e9b61b;color:#16231b!important;"
    "text-decoration:none;font-weight:700;font-size:15px!important;line-height:1}"
)

ITEMS = ('<a href="/crop-advice/">🌾 પાક સલાહ</a>'
         '<a href="/pashupalan/"><img src="/icons/buffalo-96.png" alt="" width="22" height="22">પશુપાલન</a>'
         '<a href="/panchang/">📅 આજનું પંચાંગ</a><a href="/aavtikal-nu-havaman/">📋 આવતીકાલનું હવામાન</a><a href="/chomasu-2027/">🌧️ ચોમાસું 2027</a>'
         '<a href="/government-schemes/">🏛️ સરકારી યોજનાઓ</a>'
         '<a href="/news/">📰 હવામાન લેખ</a><hr>'
         '<a href="/about/">ℹ️ વિશે</a>')

CLOSE_JS = ("<script>document.addEventListener('click',e=>{document.querySelectorAll('details.sb-menu[open]').forEach(d=>{if(!d.contains(e.target))d.open=false})});"
            "document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('details.sb-menu[open]').forEach(d=>{d.open=false;d.querySelector('summary').focus()})})</script>")


# "← પાછા જાઓ" row under the header on every page except the home page and the 34 district pages.
# It goes back in history when the visitor came from this site, otherwise one level up (/crop-advice/rajkot/ -> /crop-advice/).
DISTRICT_SLUGS = "vav-tharad,banaskantha,kutch,patan,mehsana,gandhinagar,sabarkantha,aravalli,morbi,surendranagar,ahmedabad,kheda,mahisagar,panchmahal,dahod,devbhoomi-dwarka,jamnagar,rajkot,botad,anand,vadodara,chhota-udaipur,porbandar,junagadh,amreli,bhavnagar,bharuch,narmada,gir-somnath,surat,tapi,navsari,dang,valsad"
BACK = ('<div class="sb-back" id="sbBack" hidden><a href="/" id="sbBackA">← પાછા જાઓ</a></div>'
        "<script>(function(){var p=location.pathname,m=p.match(/^\\/([a-z-]+)\\/$/),b=document.getElementById('sbBack');"
        "if(p==='/'||p==='/index.html'||(m&&('," + DISTRICT_SLUGS + ",').indexOf(','+m[1]+',')>=0))return;"
        "var up=p.replace(/[^\\/]+\\/?$/,'')||'/',a=document.getElementById('sbBackA');a.href=up;b.hidden=false;"
        "a.addEventListener('click',function(e){try{if(document.referrer&&new URL(document.referrer).origin===location.origin&&history.length>1){e.preventDefault();history.back()}}catch(x){}})})()</script>")


def html():
    return ('<header class="sitebar"><div class="sb"><a class="sb-home" href="/"><img src="/icons/icon-192.png" alt="" width="32" height="32">ગુજરાત હવામાન</a>'
            f'<details class="sb-menu"><summary aria-label="મેનુ">☰ મેનુ</summary><nav class="sb-list" aria-label="મેનુ">{ITEMS}</nav></details></div>{BACK}</header>'
            + CLOSE_JS)
