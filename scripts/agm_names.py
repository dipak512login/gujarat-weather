"""Agmarknet names -> our ids and Gujarati names (filled from the real Gujarat rows)."""
NORTH = ["banaskantha", "vav-tharad", "patan", "mehsana", "sabarkantha", "aravalli", "gandhinagar"]
SAUK = ["kutch", "rajkot", "jamnagar", "devbhoomi-dwarka", "porbandar", "junagadh", "gir-somnath", "amreli", "bhavnagar", "botad", "morbi", "surendranagar"]
CS = ["ahmedabad", "kheda", "anand", "vadodara", "panchmahal", "mahisagar", "dahod", "chhota-udaipur", "surat", "bharuch", "narmada", "tapi", "navsari", "valsad", "dang"]
REGION = {**{d: "north-gujarat" for d in NORTH}, **{d: "saurashtra-kutch" for d in SAUK}, **{d: "central-south-gujarat" for d in CS}}
DIST = {}
MARKET = {}
COMM = {}
