"""IMD INSAT satellite loop, fetched once each morning.

IMD publishes ready-made animations on mausam.imd.gov.in (Satellite/Converted/*.gif). We download them,
shrink each frame for phones and save the frames as JPEGs plus sat/sat.json, which the page plays in order.
Source: India Meteorological Department (IMD), INSAT-3D/3DR/3DS. Credit IMD wherever shown.
"""
import io
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

from PIL import Image, ImageSequence

OUT = sys.argv[1] if len(sys.argv) > 1 else "mapdata"
UA = {"User-Agent": "Mozilla/5.0 (gujarat-weather-dashboard)"}
KINDS = {  # key: (IMD animation, latest still image)
    "ir1": ("https://mausam.imd.gov.in/Satellite/Converted/IR1.gif", "https://mausam.imd.gov.in/Satellite/3Dasiasec_ir1.jpg"),
    "ctbt": ("https://mausam.imd.gov.in/Satellite/Converted/CTBT.gif", "https://mausam.imd.gov.in/Satellite/3Dasiasec_ctbt.jpg"),
    "wv": ("https://mausam.imd.gov.in/Satellite/Converted/WV.gif", "https://mausam.imd.gov.in/Satellite/3Dasiasec_wv.jpg"),
}
MAX_W = 900


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
        return r.read()


def main():
    folder = f"{OUT}/sat"
    os.makedirs(folder, exist_ok=True)
    for f in os.listdir(folder):
        os.remove(os.path.join(folder, f))
    out = {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "source": "India Meteorological Department (IMD), INSAT satellite", "kinds": {}}
    for key, (anim, still) in KINDS.items():
        frames = []
        try:
            gif = Image.open(io.BytesIO(get(anim)))
            for k, fr in enumerate(ImageSequence.Iterator(gif)):
                im = fr.convert("RGB")
                if im.width > MAX_W:
                    im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
                name = f"sat/{key}_{k:02d}.jpg"
                im.save(f"{OUT}/{name}", quality=72)
                frames.append({"file": name})
            print(key, "frames", len(frames))
        except Exception as exc:
            print(key, "animation failed:", exc)
        if not frames:
            try:
                im = Image.open(io.BytesIO(get(still))).convert("RGB")
                if im.width > MAX_W:
                    im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
                im.save(f"{folder}/{key}_00.jpg", quality=75)
                frames = [{"file": f"sat/{key}_00.jpg"}]
            except Exception as exc:
                print(key, "still failed:", exc)
        if frames:
            out["kinds"][key] = {"frames": frames, "page": "https://mausam.imd.gov.in/imd_latest/contents/satellite.php"}
    with open(f"{folder}/sat.json", "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main()
