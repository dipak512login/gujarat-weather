"""Turn data/audio/text.json into one short Gujarati MP3 per district.

A file is made again only when its words change, so the repository does not grow
with every forecast run. Voice: Microsoft Edge neural voice (edge-tts), with
Google's gTTS as a fallback. Output: data/audio/<slug>.mp3 and data/audio/index.json.
"""
import asyncio
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone

ROOT = os.path.join(os.path.dirname(__file__), "..")
DIR = os.path.join(ROOT, "data", "audio")
VOICE = "gu-IN-NiranjanNeural"   # male; female voice: gu-IN-DhwaniNeural


def edge(text, out):
    import edge_tts
    asyncio.run(edge_tts.Communicate(text, VOICE, rate="-8%").save(out))


def gtts(text, out):
    from gtts import gTTS
    gTTS(text, lang="gu").save(out)


ENGINES = {"edge": edge, "gtts": gtts}


def shrink(path):
    """Re-encode to 24 kbit/s mono: about 3 KB per second of speech."""
    exe = shutil.which("ffmpeg")
    if not exe:
        try:
            import imageio_ffmpeg
            exe = imageio_ffmpeg.get_ffmpeg_exe()
        except Exception:  # noqa: BLE001
            return
    tmp = path + ".tmp.mp3"
    r = subprocess.run([exe, "-y", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", "22050",
                        "-b:a", "24k", tmp])
    if r.returncode == 0 and os.path.getsize(tmp) > 1000:
        os.replace(tmp, path)
    elif os.path.exists(tmp):
        os.remove(tmp)


def main():
    src = json.load(open(os.path.join(DIR, "text.json"), encoding="utf-8"))
    idx_path = os.path.join(DIR, "index.json")
    old = json.load(open(idx_path, encoding="utf-8")).get("items", {}) if os.path.exists(idx_path) else {}
    items, made, failed, engine = {}, 0, 0, None
    engines = ["edge", "gtts"]
    for slug, it in src["items"].items():
        h = hashlib.sha1((VOICE + it["text"]).encode()).hexdigest()[:10]
        mp3 = os.path.join(DIR, slug + ".mp3")
        if old.get(slug, {}).get("v") == h and os.path.exists(mp3):
            items[slug] = old[slug]
            continue
        ok = False
        for name in list(engines):
            try:
                ENGINES[name](it["text"], mp3)
                ok = os.path.getsize(mp3) > 1000
            except Exception as e:  # noqa: BLE001
                print(f"{slug}: {name} failed: {e}", file=sys.stderr)
            if ok:
                engine = name
                break
            engines.remove(name)       # don't keep trying a voice that is down
        if not ok:
            failed += 1
            if slug in old:            # keep the last good file rather than nothing
                items[slug] = old[slug]
            continue
        shrink(mp3)
        made += 1
        items[slug] = {"v": h, "text": it["text"], "level": it["level"], "kb": round(os.path.getsize(mp3) / 1024)}
    json.dump({"made_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "date": src["date"],
               "when": src["when"], "voice": VOICE, "items": items},
              open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"made {made}, unchanged {len(items) - made}, failed {failed}, engine {engine}")


if __name__ == "__main__":
    main()
