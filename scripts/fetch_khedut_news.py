"""ખેડૂત સમાચાર: read the edition Muse writes in dipak512login/gujarat-mandi-bhav (data/news/latest.json, schema 2).

Output:
  data/khedut_news.json          the last good edition, with fetch status (ok, checked_at, error)
  data/khedut_news_archive.json  every article seen in the last 120 days, so article pages keep working
                                 after the edition moves on (a newer "updated" replaces the older copy)
Nothing here edits the articles: they are shown exactly as written. A failed or invalid read keeps the last
good edition and records the failure, so the page can say so honestly.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

URL = "https://raw.githubusercontent.com/dipak512login/gujarat-mandi-bhav/main/data/news/latest.json"
UA = {"User-Agent": "gujarathavaman.in (+https://gujarathavaman.in/about/)"}
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "data", "khedut_news.json")
ARC = os.path.join(ROOT, "data", "khedut_news_archive.json")
IST = timezone(timedelta(hours=5, minutes=30))
CATS = {"market", "policy", "scheme", "weather-crop", "trade", "agri-business"}
NEED = ("id", "published", "category", "title_gu", "summary_gu", "body_gu_md", "farmer_box_gu_md", "sources")
KEEP_DAYS = 120


def load(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return default


def check(ed):
    """Return (articles that pass, problems). An article missing a required field, with a bad id or date,
    or with no source is left out, never repaired."""
    if not isinstance(ed, dict) or ed.get("schema") != 2 or not isinstance(ed.get("articles"), list):
        return [], ["not schema 2"]
    good, bad = [], []
    for a in ed["articles"]:
        if a.get("withdrawn") and re.fullmatch(r"[a-z0-9-]{6,90}", str(a.get("id", ""))):
            good.append({"id": a["id"], "withdrawn": True, "published": a.get("published") or ed.get("published_at") or "2000-01-01"})
            continue
        miss = [k for k in NEED if not a.get(k)]
        if miss:
            bad.append(f"{a.get('id')}: missing {','.join(miss)}")
            continue
        if not re.fullmatch(r"[a-z0-9-]{6,90}", a["id"]):
            bad.append(f"{a['id']}: bad id")
            continue
        try:
            datetime.fromisoformat(a["published"])
            if a.get("updated"):
                datetime.fromisoformat(a["updated"])
            if a.get("deadline"):
                datetime.strptime(a["deadline"], "%Y-%m-%d")
        except ValueError:
            bad.append(f"{a['id']}: bad date")
            continue
        if not any(isinstance(s, dict) and s.get("name") and str(s.get("url", "")).startswith("http") for s in a["sources"]):
            bad.append(f"{a['id']}: no linked source")
            continue
        if a["category"] not in CATS:
            bad.append(f"{a['id']}: unknown category {a['category']}")
            continue
        a.setdefault("districts", ["gujarat"])
        a.setdefault("crops", [])
        good.append(a)
    return good, bad


def main():
    now = datetime.now(IST)
    prev = load(OUT, {})
    try:
        req = urllib.request.Request(URL, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            ed = json.loads(r.read().decode("utf-8"))
        arts, bad = check(ed)
        if not [a for a in arts if not a.get("withdrawn")] and not [a for a in arts if a.get("withdrawn")]:
            raise ValueError("no usable article: " + "; ".join(bad)[:300])
        ed["articles"] = arts
        out = {"ok": True, "checked_at": now.isoformat(timespec="seconds"), "skipped": bad, "edition": ed}
    except Exception as exc:  # noqa: BLE001
        out = dict(prev) if prev.get("edition") else {"edition": None}
        out.update({"ok": False, "checked_at": now.isoformat(timespec="seconds"), "error": f"{type(exc).__name__}: {exc}"[:400]})
        print("khedut news: read failed,", out["error"])
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    arc = load(ARC, {"articles": {}})
    if out.get("ok") and (out["edition"].get("status") or "") != "sample":
        # a real edition has arrived: the sample stories are not news, so they leave the list and their pages go
        arc["articles"] = {k: v for k, v in arc["articles"].items() if v.get("edition_status") != "sample"}
    for a in (out.get("edition") or {}).get("articles") or []:
        old = arc["articles"].get(a["id"])
        if a.get("withdrawn"):  # taken down by the editor: its page goes on the next build
            arc["articles"].pop(a["id"], None)
            arc.setdefault("withdrawn", [])
            if a["id"] not in arc["withdrawn"]:
                arc["withdrawn"].append(a["id"])
            continue
        if a["id"] in arc.get("withdrawn", []):
            arc["withdrawn"].remove(a["id"])
        if not old or (a.get("updated") or a["published"]) >= (old.get("updated") or old["published"]):
            arc["articles"][a["id"]] = dict(a, edition_status=out["edition"].get("status"))
    cut = (now - timedelta(days=KEEP_DAYS)).isoformat()
    arc["articles"] = {k: v for k, v in arc["articles"].items() if v["published"] >= cut}
    json.dump(arc, open(ARC, "w", encoding="utf-8"), ensure_ascii=False)
    print("khedut news:", "ok" if out["ok"] else "kept last good", len((out.get("edition") or {}).get("articles") or []), "articles,",
          len(arc["articles"]), "in archive")
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
