"""Groundwater status of each taluka from CGWB's 2024 national compilation (content/groundwater_2024.json).
status(dist, slug) -> dict or None, line(dist, slug) -> short Gujarati HTML for the taluka page.
"""
import html
import json
import os

from talukas_list import TALUKAS

ROOT = os.path.join(os.path.dirname(__file__), "..")
LBL = {"safe": "સલામત", "semi": "અર્ધ-જોખમી", "crit": "જોખમી", "oe": "અતિ-શોષિત", "saline": "ખારું ભૂગર્ભજળ"}
SAY = {"safe": "વર્ષે ભરાતા પાણીના 70% સુધી જ ખેંચાય છે.",
       "semi": "વર્ષે ભરાતા પાણીના 70–90% ખેંચાય છે: નવો બોર વિચારીને, રિચાર્જ સાથે.",
       "crit": "વર્ષે ભરાતા પાણીના 90–100% ખેંચાય છે: રિચાર્જ અને ટપક સિંચાઈ ખૂબ જરૂરી.",
       "oe": "ભરાય તેના કરતાં વધુ પાણી ખેંચાય છે, એટલે તળ નીચે જાય છે: નવો બોર કરાવતાં પહેલાં ખાસ વિચારો અને રિચાર્જ કરો.",
       "saline": "ભૂગર્ભજળ મોટા ભાગે ખારું છે: વાપરતાં પહેલાં ચકાસણી કરાવો."}
COL = {"safe": "#d7ecd9", "semi": "#f8e3a6", "crit": "#f6c3b0", "oe": "#ef9f88", "saline": "#dfe6e1"}
_G = None


def data():
    global _G
    if _G is None:
        try:
            _G = json.load(open(os.path.join(ROOT, "content", "groundwater_2024.json"), encoding="utf-8"))
        except Exception:  # noqa: BLE001
            _G = {}
    return _G


def gname(key):
    d, s = key.split("/")
    return next((gu for sl, _, gu, _ in TALUKAS.get(d, []) if sl == s), s)


def _one(key):
    g = data()
    c = g.get("cat", {}).get(key, {}).get("c", "safe")
    return {"c": c, "f": key in g.get("fluoride", []), "u": g.get("cat", {}).get(key, {}).get("u")}


def status(dist, slug):
    g = data()
    if not g:
        return None
    key = f"{dist}/{slug}"
    if key in g.get("new", {}):
        return {"new": [(p, gname(p), _one(p)) for p in g["new"][key]]}
    return _one(key)


def line(dist, slug):
    st = status(dist, slug)
    if not st:
        return ""
    e = html.escape
    if "new" in st:
        parts = " · ".join(f'{e(n)}: <b>{LBL[s["c"]]}</b>' for _, n, s in st["new"])
        worst = max(st["new"], key=lambda x: ["safe", "saline", "semi", "crit", "oe"].index(x[2]["c"]))[2]
        body = f"2025માં બનેલો નવો તાલુકો. 2024ના મૂલ્યાંકન વખતે તે આ તાલુકાનો ભાગ હતો: {parts}."
        col, fl = COL[worst["c"]], any(s["f"] for _, _, s in st["new"])
    else:
        body = f'<b>{LBL[st["c"]]}</b>: {SAY[st["c"]]}'
        if st.get("u") in ("Ahmedabad City & Daskroi",):
            body += " (અમદાવાદ શહેર અને દસ્ક્રોઈનું સંયુક્ત મૂલ્યાંકન)"
        col, fl = COL[st["c"]], st["f"]
    if fl:
        body += " ⚠️ અમુક જગ્યાએ પાણીમાં ફ્લોરાઇડ વધુ નોંધાયું છે; પીવા માટે ચકાસણી કરાવો."
    return (f'<section class="gw" style="background:{col};border-radius:14px;padding:10px 14px;margin:14px 0;font-size:16px;line-height:1.55">'
            f'<b>💧 ભૂગર્ભજળ (CGWB 2024):</b> {body} <a href="/borewell/" style="font-weight:700">બોરવેલ માર્ગદર્શિકા ›</a></section>')
