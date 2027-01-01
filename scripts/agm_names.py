"""Agmarknet (data.gov.in) names -> our yard ids, Gujarati names and district slugs; crop names -> our crop ids.

Yards: an exact entry in MARKET wins. Otherwise the name is read as "<town>(<sub-yard>) APMC": the town is looked
up in the official taluka list (scripts/talukas_list.py), which also gives the district (Agmarknet still files some
yards under their old district, e.g. Bayad under Sabarkantha); "(Veg...)" sub-yards become "<town> (શાકભાજી)".
Unknown towns return None and are logged by the fetcher, so a new yard is added here by hand, never guessed.
Ids of the 16 yards the site already had (from the shared repo) are kept, so page addresses and history continue.
"""
import re

from talukas_list import TALUKAS

NORTH = ["banaskantha", "vav-tharad", "patan", "mehsana", "sabarkantha", "aravalli", "gandhinagar"]
SAUK = ["kutch", "rajkot", "jamnagar", "devbhoomi-dwarka", "porbandar", "junagadh", "gir-somnath", "amreli", "bhavnagar", "botad", "morbi", "surendranagar"]
CS = ["ahmedabad", "kheda", "anand", "vadodara", "panchmahal", "mahisagar", "dahod", "chhota-udaipur", "surat", "bharuch", "narmada", "tapi", "navsari", "valsad", "dang"]
REGION = {**{d: "north-gujarat" for d in NORTH}, **{d: "saurashtra-kutch" for d in SAUK}, **{d: "central-south-gujarat" for d in CS}}

DIST = {  # Agmarknet district spellings -> our district slug
    "ahmadabad": "ahmedabad", "ahmedabad": "ahmedabad", "amreli": "amreli", "anand": "anand", "aravalli": "aravalli", "arvalli": "aravalli",
    "banaskanth": "banaskantha", "banaskantha": "banaskantha", "bharuch": "bharuch", "bhavnagar": "bhavnagar", "botad": "botad",
    "chhota udaipur": "chhota-udaipur", "chhotaudepur": "chhota-udaipur", "chhota udepur": "chhota-udaipur", "dahod": "dahod",
    "dang": "dang", "dangs": "dang", "devbhumi dwarka": "devbhoomi-dwarka", "devbhoomi dwarka": "devbhoomi-dwarka", "gandhinagar": "gandhinagar",
    "gir somnath": "gir-somnath", "gir-somnath": "gir-somnath", "jamnagar": "jamnagar", "junagarh": "junagadh", "junagadh": "junagadh",
    "kachchh": "kutch", "kutch": "kutch", "kheda": "kheda", "mehsana": "mehsana", "mahesana": "mehsana", "mahisagar": "mahisagar",
    "morbi": "morbi", "narmada": "narmada", "navsari": "navsari", "panchmahals": "panchmahal", "panchmahal": "panchmahal", "patan": "patan",
    "porbandar": "porbandar", "rajkot": "rajkot", "sabarkantha": "sabarkantha", "sabarkanth": "sabarkantha", "surat": "surat",
    "surendranagar": "surendranagar", "tapi": "tapi", "vadodara": "vadodara", "vadodara(baroda)": "vadodara", "valsad": "valsad",
    "vav tharad": "vav-tharad", "vav-tharad": "vav-tharad"}


def _k(s):
    return re.sub(r"[^a-z]", "", str(s).lower())


# town spelling (as Agmarknet writes it) -> (id, Gujarati, district); added to the taluka list below
TOWN = {
    "vadhvan": ("wadhwan", "વઢવાણ", "surendranagar"), "vyra": ("vyara", "વ્યારા", "tapi"), "bodeliu": ("bodeli", "બોડેલી", "chhota-udaipur"),
    "siddhpur": ("sidhpur", "સિદ્ધપુર", "patan"), "chikli": ("chikhli", "ચીખલી", "navsari"), "taleja": ("talaja", "તળાજા", "bhavnagar"),
    "morvahafad": ("morwa-hadaf", "મોરવા હડફ", "panchmahal"), "vankaner": ("wankaner", "વાંકાનેર", "morbi"),
    "bilimora": ("bilimora", "બીલીમોરા", "navsari"), "unava": ("unava", "ઊનાવા", "mehsana"), "varahi": ("varahi", "વારાહી", "patan"),
    "damnagar": ("damnagar", "દામનગર", "amreli"), "kalawad": ("kalavad", "કાલાવડ", "jamnagar"), "rajpipla": ("rajpipla", "રાજપીપળા", "narmada"),
    "dasadapatadi": ("dasada-patdi", "દસાડા (પાટડી)", "surendranagar"), "limdi": ("limbdi", "લીંબડી", "surendranagar"),
    "talalagir": ("talalagir", "તાલાલા ગીર", "gir-somnath"), "jamkhambhalia": ("khambhalia", "ખંભાળિયા", "devbhoomi-dwarka"),
    "kalediya": ("kalediya", "કલેડિયા", "chhota-udaipur"), "modasar": ("modasar", "મોડાસર", "chhota-udaipur"),
    "halvad": ("halvad", "હળવદ", "morbi"), "dhrangadhra": ("dhrangadhra", "ધ્રાંગધ્રા", "surendranagar"), "thara": ("thara", "થરા", "banaskantha"),
}
_T = {}
for _d, _ts in TALUKAS.items():
    for _slug, _en, _gu, *_ in _ts:
        for _name in {_en, _en.split(" (")[0], _en.replace(" City", "").replace(" Rural", "")}:
            _T.setdefault(_k(_name), (_slug.replace("-city", "").replace("-rural", ""), _gu.replace(" શહેર", "").replace(" ગ્રામ્ય", ""), _d))
_T.update({k: v for k, v in TOWN.items()})

# yards whose ids and names were already on the site, and names the rule above would read wrongly
MARKET = {
    "Unjha APMC": ("unjha", "ઊંઝા", "mehsana"), "Mehsana(Jornang) APMC": ("mehsana", "મહેસાણા", "mehsana"),
    "Mehsana APMC": ("mehsana", "મહેસાણા", "mehsana"), "Visnagar APMC": ("visnagar", "વિસનગર", "mehsana"),
    "Deesa APMC": ("deesa", "ડીસા", "banaskantha"), "Palanpur APMC": ("palanpur", "પાલનપુર", "banaskantha"),
    "Rajkot APMC": ("rajkot", "રાજકોટ", "rajkot"), "Gondal APMC": ("gondal", "ગોંડલ", "rajkot"), "Amreli APMC": ("amreli", "અમરેલી", "amreli"),
    "Mahuva(Station Road) APMC": ("mahuva", "મહુવા", "bhavnagar"), "Mahuva APMC": ("mahuva", "મહુવા", "bhavnagar"),
    "Bhuj APMC": ("bhuj", "ભૂજ", "kutch"), "Talalagir APMC": ("talalagir", "તાલાલા ગીર", "gir-somnath"),
    "Ahmedabad APMC": ("ahmedabad", "અમદાવાદ", "ahmedabad"), "Vadodara(Sayajipura) APMC": ("vadodara", "વડોદરા (સયાજીપુરા)", "vadodara"),
    "Anand(Veg,Yard,Anand) APMC": ("anand", "આણંદ (શાકમાર્કેટ)", "anand"), "APMC ANAND": ("anand-main", "આણંદ (મુખ્ય યાર્ડ)", "anand"),
    "Surat APMC": ("surat", "સુરત", "surat"), "Navsari APMC": ("navsari", "નવસારી", "navsari"),
    "Mahuva(Anaval) APMC": ("mahuva-anaval", "મહુવા (અનાવલ)", "surat"), "Hadad     APMC": ("hadad", "હડાદ", "banaskantha"),
    "Hadad APMC": ("hadad", "હડાદ", "banaskantha"), "Kadi(Kadi cotton Yard) APMC": ("kadi", "કડી (કપાસ યાર્ડ)", "mehsana"),
    "Jasdan(Vichhiya) APMC": ("vinchhiya", "વીંછિયા", "rajkot"), "Tharad(Rah) APMC": ("rah", "રાહ", "vav-tharad"),
    "Botad(Bhabarkot) APMC": ("botad-bhabarkot", "બોટાદ (ભાભરકોટ)", "botad"), "Botad(Haddad) APMC": ("botad-haddad", "બોટાદ (હડદડ)", "botad"),
    "Bardoli(Kadod) APMC": ("kadod", "કડોદ (બારડોલી)", "surat"), "Chikli(Khorgam) APMC": ("khergam", "ખેરગામ (ચીખલી)", "navsari"),
    "Pardi(Motavagachiya) APMC": ("pardi-motavaghchhipa", "પારડી (મોટા વાઘછીપા)", "valsad"), "Pardi(Rohinee) APMC": ("pardi-rohina", "પારડી (રોહિણા)", "valsad"),
    "Pardi(Ugvada) APMC": ("pardi-ugvada", "પારડી (ઉગવાડા)", "valsad"), "Pardi(Vapi) APMC": ("vapi", "વાપી", "valsad"),
    "Manavdar APMC": ("manavadar", "માણાવદર", "junagadh"), "Thara(Shihori) APMC": ("thara-shihori", "થરા (શિહોરી)", "banaskantha"),
    "Vijapur(Gojjariya) APMC": ("vijapur-gozariya", "વિજાપુર (ગોઝારિયા)", "mehsana"), "Vijapur(Kukarvada) APMC": ("vijapur-kukarvada", "વિજાપુર (કુકરવાડા)", "mehsana"),
    "Zalod(Sanjeli) APMC": ("sanjeli", "સંજેલી (ઝાલોદ)", "dahod"),
    "Deesa(Bhildi) APMC": ("deesa-bhildi", "ડીસા (ભીલડી)", "banaskantha"), "Dehgam(Rekhiyal) APMC": ("dehgam-rekhiyal", "દહેગામ (રખિયાલ)", "gandhinagar"),
    "Gogamba APMC": ("goghamba", "ઘોઘંબા", "panchmahal"), "Gogamba(Similiya) APMC": ("goghamba-simaliya", "ઘોઘંબા (સિમલિયા)", "panchmahal"),
    "Khambhat(Grain Market) APMC": ("khambhat", "ખંભાત (અનાજ બજાર)", "anand"), "Meghraj(Rellavada) APMC": ("meghraj-rellavada", "મેઘરજ (રેલ્લાવાડા)", "aravalli"),
    "Modasa(Tintoi) APMC": ("modasa-tintoi", "મોડાસા (ટીંટોઈ)", "aravalli"), "Vagodiya APMC": ("waghodia", "વાઘોડિયા", "vadodara"),
    "Jetpur(Dist.Rajkot) APMC": ("jetpur", "જેતપુર", "rajkot"), "Kalol APMC": ("kalol", "કલોલ", "gandhinagar"),
}


def market(name, agm_district=""):
    """(id, Gujarati, district) for an Agmarknet market name, or None if the town is not known."""
    name = str(name).strip()
    if name in MARKET:
        return MARKET[name]
    m = re.match(r"^\s*(?:APMC\s+)?(.+?)\s*(?:\((.*)\))?\s*(?:APMC)?\s*$", name, re.I)
    if not m:
        return None
    town, sub = m.group(1).strip(), (m.group(2) or "").strip()
    t = _T.get(_k(town))
    if not t:
        return None
    tid, tgu, dist = t
    if dist == "panchmahal" and _k(town) == "kalol" and DIST.get(str(agm_district).lower()) == "gandhinagar":
        tid, tgu, dist = "kalol", "કલોલ", "gandhinagar"
    if not sub:
        return (tid, tgu, dist)
    if "veg" in sub.lower():
        return (tid + "-veg", tgu + " (શાકભાજી)", dist)
    s = _T.get(_k(sub))
    if s:
        return (tid + "-" + s[0], f"{tgu} ({s[1]})", dist)
    return None


COMM = {  # Agmarknet commodity -> (our crop id, Gujarati). Ids match the earlier pages (addresses and history).
    "Cotton": ("cotton", "કપાસ"), "Groundnut": ("groundnut", "મગફળી"), "Ground Nut Seed": ("groundnut-seed", "મગફળીના દાણા"),
    "Cummin Seed(Jeera)": ("cumin", "જીરું"), "Castor Seed": ("castor", "એરંડા"), "Wheat": ("wheat", "ઘઉં"),
    "Sesamum(Sesame,Gingelly,Til)": ("sesame", "તલ"), "Mustard": ("mustard", "રાઈ"), "Bajra(Pearl Millet/Cumbu)": ("bajra", "બાજરી"),
    "Jowar(Sorghum)": ("jowar", "જુવાર"), "Green Gram(Moong)(Whole)": ("green-gram", "મગ"), "Bengal Gram(Gram)(Whole)": ("bengal-gram", "ચણા"),
    "Red gram/Arhar/Tur(whole)": ("red-gram", "તુવેર"), "Arhar (Tur/Red Gram)(Whole)": ("red-gram", "તુવેર"),
    "Black Gram(Urd Beans)(Whole)": ("black-gram", "અડદ"), "Soanf": ("fennel", "વરિયાળી"), "Ajwan": ("ajwain", "અજમો"),
    "Isabgul(Psyllium)": ("isabgol", "ઈસબગુલ"), "Suva(Dill Seed)": ("dill-seed", "સુવા"), "Guar Seed(Cluster Beans Seed)": ("guar-seed", "ગુવાર"),
    "Rajgir": ("rajgir", "રાજગરો"), "Dry Chillies": ("dry-chilli", "સૂકા મરચા"), "Corriander seed": ("coriander-seed", "ધાણા"),
    "Garlic": ("garlic", "લસણ"), "Methi Seeds": ("fenugreek-seed", "મેથી"), "Soyabean": ("soybean", "સોયાબીન"), "Maize": ("maize", "મકાઈ"),
    "Paddy(Common)": ("paddy", "ડાંગર"), "Paddy(Fine/Superfine/Grade A)": ("paddy-fine", "ડાંગર (ઝીણી)"), "Rice": ("rice", "ચોખા"),
    "Groundnut(Split)": ("groundnut-split", "મગફળી (ફાડા)"), "Moath Dal": ("moth-dal", "મઠની દાળ"), "Beans": ("beans", "બીન્સ (શીંગ)"),
    "Lime": ("lime", "લીંબુ (લાઈમ)"), "Cotton Seed": ("cotton-seed", "કપાસિયા"), "Kulthi(Horse Gram)": ("horse-gram", "કળથી"), "Mataki": ("moth-bean", "મઠ"),
    "Millets": ("millets", "હલકા ધાન્ય"), "Asalia": ("asalia", "અસાળિયો"), "Sanai/Sunhemp": ("sunhemp", "શણ"),
    "Gram Raw(Chholia)": ("green-chickpea", "લીલા ચણા (પોપટા)"),
    "Cowpea(Lobia/Karamani)": ("cowpea-grain", "ચોળી (દાણા)"), "Grapes": ("grapes", "દ્રાક્ષ"), "Kabuli Chana(Chickpeas-White)": ("kabuli-chana", "કાબુલી ચણા"),
    "Rayee": ("rayee", "રાઈ (નાની)"), "Snakeguard": ("snake-gourd", "પડવળ"),
    "Onion": ("onion", "ડુંગળી"), "Onion Green": ("green-onion", "લીલી ડુંગળી"), "Potato": ("potato", "બટાકા"), "Tomato": ("tomato", "ટામેટા"),
    "Green Chilli": ("green-chilli", "લીલા મરચા"), "Bhindi(Ladies Finger)": ("okra", "ભીંડા"), "Brinjal": ("brinjal", "રીંગણ"),
    "Cabbage": ("cabbage", "કોબી"), "Cauliflower": ("cauliflower", "ફુલેવર"), "Guar": ("guar", "ગુવારફળી"), "Cluster beans": ("cluster-bean", "ગુવારફળી"),
    "Pointed gourd(Parval)": ("pointed-gourd", "પરવળ"), "Surat Beans(Papadi)": ("surat-beans", "પાપડી"), "Ginger(Green)": ("green-ginger", "લીલું આદુ"),
    "Lemon": ("lemon", "લીંબુ"), "Drumstick": ("drumstick", "સરગવો"), "Bitter gourd": ("bitter-gourd", "કારેલા"), "Yam(Ratalu)": ("yam", "રતાળુ"),
    "Methi(Leaves)": ("fenugreek-leaves", "મેથીની ભાજી"), "Turmeric(raw)": ("raw-turmeric", "કાચી હળદર"), "Rat Tail Radish(Mogari)": ("rat-tail-radish", "મોગરી"),
    "Bottle gourd": ("bottle-gourd", "દૂધી"), "Capsicum": ("capsicum", "કેપ્સિકમ મરચા"), "Mint(Pudina)": ("mint", "ફુદીનો"),
    "Coriander(Leaves)": ("coriander-leaves", "લીલા ધાણા"), "Peas Wet": ("peas", "વટાણા"), "Cucumbar(Kheera)": ("cucumber", "કાકડી"),
    "Elephant Yam(Suran)/Amorphophallus": ("elephant-yam", "સૂરણ"), "Carrot": ("carrot", "ગાજર"), "Spinach": ("spinach", "પાલક"),
    "Beetroot": ("beetroot", "બીટ"), "Banana - Green": ("green-banana", "કાચા કેળા"), "Pumpkin": ("pumpkin", "કોળું"), "Raddish": ("radish", "મૂળા"),
    "Papaya(Raw)": ("raw-papaya", "કાચા પપૈયા"), "Pegeon Pea(Arhar Fali)": ("pigeon-pea-pods", "તુવેરની શીંગો"), "Cowpea(Veg)": ("cowpea", "ચોળા"),
    "Little gourd(Kundru)": ("little-gourd", "ટીંડોળા"), "French Beans(Frasbean)": ("french-beans", "ફણસી"), "Ridgeguard(Tori)": ("ridge-gourd", "તૂરિયાં"),
    "Indian Beans(Seam)": ("indian-beans", "વાલ"), "Sweet Potato": ("sweet-potato", "શક્કરિયાં"), "Sponge gourd": ("sponge-gourd", "ગલકાં"),
    "Pea Pod/Pea Cod/हरी मटर": ("pea-pod", "લીલા વટાણા"), "Tinda": ("tinda", "ટીંડા"), "Long Melon(Kakri)": ("long-melon", "કાકડી (કાકરી)"),
    "Chikoos(Sapota)": ("sapota", "ચીકુ"), "Papaya": ("papaya", "પપૈયા"), "Banana": ("banana", "કેળા"), "Mango(Raw-Ripe)": ("mango", "કેરી"),
    "Mango": ("mango", "કેરી"), "Apple": ("apple", "સફરજન"), "Seetapal": ("custard-apple", "સીતાફળ"), "Guava": ("guava", "જામફળ"),
    "Ber(Zizyphus/Borehannu)": ("ber", "બોર"), "Karbuja(Musk Melon)": ("muskmelon", "શક્કરટેટી"), "Water Melon": ("watermelon", "તરબૂચ"),
    "Mousambi(Sweet Lime)": ("sweet-lime", "મોસંબી"), "Orange": ("orange", "સંતરા"), "Pineapple": ("pineapple", "અનાનસ"),
    "Pomegranate": ("pomegranate", "દાડમ"), "Tender Coconut": ("tender-coconut", "લીલું નાળિયેર"),
}
