"""Agmarknet names -> our ids and Gujarati names (filled from the real Gujarat rows)."""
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
MARKET = {}
COMM = {}
