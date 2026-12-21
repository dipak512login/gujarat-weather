"""Tell Bing (and other IndexNow search engines, which ChatGPT search relies on) which pages changed.

  daily   - once a day (the 05:30 IST data run): home, districts, crop advice, livestock, panchang pages,
            whose content changes every day with the forecast.
  changed - after an article/page publish: the pages whose HTML changed in the last commit.
Never fails the build. Key file: /<KEY>.txt at the site root.
"""
import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone

KEY = "270144d5afae6623f5c2a6a6f3dda12e"
HOST = "gujarathavaman.in"
SITE = f"https://{HOST}/"
ROOT = os.path.join(os.path.dirname(__file__), "..")


def page_url(path):
    """'news/foo/index.html' -> https://gujarathavaman.in/news/foo/"""
    p = path[: -len("index.html")] if path.endswith("index.html") else path
    return SITE + p


def real(path):
    """Skip redirect pages (old addresses) - they say noindex."""
    try:
        return 'content="noindex"' not in open(os.path.join(ROOT, path), encoding="utf-8").read(4000)
    except OSError:
        return False


def daily():
    urls = [SITE]
    for d in sorted(os.listdir(ROOT)):
        if os.path.isfile(os.path.join(ROOT, d, "index.html")) and d not in ("news", "about", "assets", "icons") and real(f"{d}/index.html"):
            urls.append(SITE + d + "/")
    from common import DISTRICTS  # taluka pages: /<district>/<taluka>/
    for slug, *_ in DISTRICTS:
        base = os.path.join(ROOT, slug)
        for t in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            if os.path.isfile(os.path.join(base, t, "index.html")) and real(f"{slug}/{t}/index.html"):
                urls.append(f"{SITE}{slug}/{t}/")
    for sec in ("crop-advice", "pashupalan", "panchang"):
        base = os.path.join(ROOT, sec)
        for d in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            if os.path.isfile(os.path.join(base, d, "index.html")) and real(f"{sec}/{d}/index.html"):
                urls.append(f"{SITE}{sec}/{d}/")
    return urls


def changed():
    out = subprocess.run(["git", "diff", "--name-only", "HEAD~1", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.split()
    return [page_url(f) for f in out if f.endswith("index.html") and not f.startswith(("api/", "data/")) and real(f)]


def send(urls):
    urls = sorted(set(urls))[:10000]
    if not urls:
        print("IndexNow: nothing to send")
        return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{SITE}{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        print("IndexNow:", r.status, len(urls), "urls")
    except Exception as e:  # noqa: BLE001
        print("IndexNow failed:", e)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "changed"
    if mode == "daily":
        if datetime.now(timezone.utc).hour != 0 and "--force" not in sys.argv:
            print("IndexNow: daily list is sent only on the 05:30 IST run")
        else:
            send(daily())
    else:
        send(changed())
