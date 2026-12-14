"""Turn video/script.json into video/today.mp4: a 1-minute vertical (1080x1920) Gujarati video.

Each scene is drawn as an SVG (rsvg-convert -> PNG), given a slow zoom, and joined with short
cross-fades. The voice is Meta's open MMS Gujarati speech model (facebook/mms-tts-guj, licence
CC-BY-NC 4.0: fine for this free, non-commercial site); if it cannot load, espeak-ng is used.
Needs: rsvg-convert, ffmpeg, the Hind Vadodara font; for the MMS voice: torch + transformers.
Usage: python3 scripts/video_render.py [--voice mms|espeak]
"""
import html
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import wave

ROOT = os.path.join(os.path.dirname(__file__), "..")
W, H, FPS = 1080, 1920, 30
GREEN, INK, CREAM = "#1b5632", "#16231b", "#f3f6f3"
MAPC = ["#2a7440", "#f5cf3a", "#f39233", "#e0483c"]
FONT = "Hind Vadodara"
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️‍]+")


def esc(s):
    return html.escape(str(s))


def text(x, y, s, size, weight=600, fill=INK, anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{esc(s)}</text>'


def wrap(s, n):
    """Split text into lines of at most ~n characters, on spaces."""
    out, cur = [], ""
    for word in s.split():
        if cur and len(cur) + 1 + len(word) > n:
            out.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        out.append(cur)
    return out


def thermo(x, y, sz, col, hot):
    k = sz / 24
    return (f'<g transform="translate({x},{y}) scale({k})"><path d="M9.6 3.6a2.4 2.4 0 0 1 4.8 0v9a5 5 0 1 1-4.8 0z" fill="#fff" stroke="#2b2b2b" stroke-width="1.5"/>'
            f'<rect x="11" y="{5.5 if hot else 11}" width="2" height="{11 if hot else 6}" rx="1" fill="{col}"/><circle cx="12" cy="17" r="3.1" fill="{col}"/></g>')


def frame(body, title=None, band=True):
    top = (f'<rect width="{W}" height="230" fill="{GREEN}"/>' + text(60, 150, title, 74, 700, "#ffffff") +
           f'<rect y="230" width="{W}" height="10" fill="#e9b61b"/>') if band and title else ""
    foot = (f'<rect y="{H-120}" width="{W}" height="120" fill="{GREEN}"/>' +
            text(W / 2, H - 45, "gujarathavaman.in", 46, 700, "#e9b61b", "middle"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="{CREAM}"/>{top}{body}{foot}</svg>')


def gujarat_map(levels, labels, box):
    geo = json.load(open(os.path.join(ROOT, "geo", "gujarat-districts.json"), encoding="utf-8"))
    order = {d["slug"]: j for j, d in enumerate(labels)}
    x0, x1, y0, y1 = 68.1, 74.55, 20.05, 24.75
    k0 = math.cos(math.radians(22.6))
    bx, by, bw, bh = box
    sc = min(bw / ((x1 - x0) * k0), bh / (y1 - y0))
    ox, oy = bx + (bw - (x1 - x0) * k0 * sc) / 2, by + (bh - (y1 - y0) * sc) / 2
    P = lambda lo, la: (ox + (lo - x0) * k0 * sc, oy + (y1 - la) * sc)
    out, lab = [], []
    for d in geo["districts"]:
        j = order.get(d["slug"])
        if j is None:
            continue
        p = "".join("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in (P(*pt) for pt in ring)) + "Z" for ring in d["rings"])
        out.append(f'<path d="{p}" fill="{MAPC[levels[j]]}" stroke="#10180f" stroke-width="1.6" stroke-linejoin="round"/>')
        lx, ly = P(*d["label"])
        col = "#ffffff" if levels[j] in (0, 3) else INK
        lab.append(f'<text x="{lx:.0f}" y="{ly+12:.0f}" font-family="{FONT}" font-size="{30 if d["area"] > 0.26 else 24}" font-weight="700" fill="{col}" text-anchor="middle">{esc(labels[j]["text"])}</text>')
    return f'<rect x="{bx-20}" y="{by-20}" width="{bw+40}" height="{bh+40}" rx="30" fill="#ffffff"/>' + "".join(out) + "".join(lab)


def scene_svg(s):
    k = s["kind"]
    if k == "title":
        body = (f'<rect width="{W}" height="{H}" fill="{GREEN}"/>' +
                f'<circle cx="{W/2}" cy="640" r="190" fill="#e9b61b"/>' +
                "".join(f'<line x1="{W/2+230*math.cos(a)}" y1="{640+230*math.sin(a)}" x2="{W/2+300*math.cos(a)}" y2="{640+300*math.sin(a)}" stroke="#e9b61b" stroke-width="22" stroke-linecap="round"/>'
                        for a in [n * math.pi / 6 for n in range(12)]) +
                text(W / 2, 1110, s["title"], 110, 700, "#ffffff", "middle") +
                text(W / 2, 1230, s["sub"], 64, 600, "#e9b61b", "middle") +
                text(W / 2, 1360, "આજે શું ધ્યાન રાખવું?", 56, 500, "#ffffff", "middle"))
        return frame(body, band=False)
    if k == "map":
        body = gujarat_map(s["levels"], s["labels"], (70, 330, W - 140, 900))
        leg = [("કોઈ ચેતવણી નહીં", 0), ("ધ્યાન રાખો", 1), ("તૈયાર રહો", 2), ("પગલાં લો", 3)]
        body += "".join(f'<rect x="{70+(j%2)*470}" y="{1320+(j//2)*70}" width="44" height="44" rx="8" fill="{MAPC[c]}"/>' + text(130 + (j % 2) * 470, 1355 + (j // 2) * 70, t, 40, 600)
                        for j, (t, c) in enumerate(leg))
        y = 1520
        for ln in s["lines"][:3]:
            for part in wrap(EMOJI.sub("", ln).strip(), 30):
                body += text(70, y, part, 48, 600)
                y += 66
        body += text(70, 1285, "આંકડા: સવારનું તાપમાન", 34, 500, "#5b6b60")
        return frame(body, s["title"])
    if k == "temps":
        body, y = "", 360
        for ln in s["lines"]:
            body += text(70, y, ln, 52, 700)
            y += 80
        y += 40
        body += text(560, y, "સવારે", 40, 600, "#1f6fd1", "middle") + text(860, y, "બપોરે", 40, 600, "#e03a2f", "middle")
        y += 30
        for c in s["cities"]:
            body += f'<rect x="50" y="{y}" width="{W-100}" height="130" rx="24" fill="#ffffff"/>'
            body += text(90, y + 85, c["name"], 54, 700)
            body += thermo(470, y + 25, 80, "#1f6fd1", False) + text(620, y + 88, f'{c["lo"]}°', 64, 700, "#1f6fd1", "middle")
            body += thermo(770, y + 25, 80, "#e03a2f", True) + text(920, y + 88, f'{c["hi"]}°', 64, 700, "#e03a2f", "middle")
            y += 155
        return frame(body, s["title"])
    if k == "list":
        items = [wrap(EMOJI.sub("", ln).strip(), 22) for ln in s["lines"]]
        total = sum(70 + 90 * len(p) + 110 for p in items) - 110
        body, y = "", max(420, int(240 + (H - 120 - 240 - total) / 2) + 60)
        for parts in items:
            hgt = 70 + 90 * len(parts)
            body += f'<rect x="50" y="{y-60}" width="{W-100}" height="{hgt}" rx="28" fill="#ffffff"/><rect x="50" y="{y-60}" width="16" height="{hgt}" rx="8" fill="{GREEN}"/>'
            for part in parts:
                body += text(100, y + 14, part, 66, 600)
                y += 90
            y += 110
        return frame(body, s["title"])
    # outro
    body = (f'<rect width="{W}" height="{H}" fill="{GREEN}"/>' + text(W / 2, 760, "વધુ માહિતી માટે", 64, 600, "#ffffff", "middle") +
            f'<rect x="90" y="830" width="{W-180}" height="170" rx="85" fill="#e9b61b"/>' + text(W / 2, 945, s["title"], 82, 700, INK, "middle"))
    y = 1140
    for part in wrap(s["sub"], 28):
        body += text(W / 2, y, part, 50, 500, "#ffffff", "middle")
        y += 72
    body += text(W / 2, 1450, "આ વીડિયો આગળ મોકલો 🙏".replace("🙏", ""), 54, 700, "#e9b61b", "middle")
    return frame(body, band=False)


# ---- voice ---------------------------------------------------------------------------------
_mms = None


def tts(say, out, voice):
    global _mms
    if voice == "mms":
        try:
            if _mms is None:
                import torch  # noqa: F401
                from transformers import AutoTokenizer, VitsModel
                _mms = (AutoTokenizer.from_pretrained("facebook/mms-tts-guj"), VitsModel.from_pretrained("facebook/mms-tts-guj"))
            import numpy as np
            import torch
            tok, model = _mms
            model.config.speaking_rate = 0.95
            wavs = []
            for sent in [x.strip() for x in re.split(r"(?<=[.?!])\s+", say) if x.strip()]:
                with torch.no_grad():
                    a = model(**tok(sent, return_tensors="pt")).waveform[0].numpy()
                wavs += [a, np.zeros(int(model.config.sampling_rate * 0.35), dtype=a.dtype)]
            a = np.concatenate(wavs)
            a = (a / max(1e-6, float(np.abs(a).max())) * 0.9 * 32767).astype("int16")
            with wave.open(out, "wb") as f:
                f.setnchannels(1)
                f.setsampwidth(2)
                f.setframerate(model.config.sampling_rate)
                f.writeframes(a.tobytes())
            return "mms"
        except Exception as e:  # noqa: BLE001
            print("MMS voice unavailable, using espeak-ng:", e, file=sys.stderr)
    subprocess.run(["espeak-ng", "-v", "gu", "-s", "140", "-w", out, say], check=True)
    return "espeak"


def dur(p):
    with wave.open(p) as f:
        return f.getnframes() / f.getframerate()


def main():
    voice = "espeak" if "--voice" in sys.argv and sys.argv[sys.argv.index("--voice") + 1] == "espeak" else "mms"
    sc = json.load(open(os.path.join(ROOT, "video", "script.json"), encoding="utf-8"))
    ff = "ffmpeg"
    tmp = tempfile.mkdtemp()
    clips, used = [], None
    for j, s in enumerate(sc["scenes"]):
        png, wav, mp4 = (os.path.join(tmp, f"s{j}.{e}") for e in ("png", "wav", "mp4"))
        subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), "-o", png], input=scene_svg(s).encode(), check=True)
        used = tts(s["say"], wav, voice)
        d = dur(wav) + 0.8
        n = int(d * FPS)
        # slow zoom-in, voice starts 0.3 s into the scene
        subprocess.run([ff, "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav,
                        "-filter_complex", f"[0:v]scale={W*2}:{H*2},zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},format=yuv420p[v];"
                        f"[1:a]adelay=300|300,apad,aresample=44100[a]",
                        "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
                        "-c:a", "aac", "-b:a", "96k", mp4], check=True)
        clips.append((mp4, d))
    # join with 0.4 s cross-fades
    args, fc, last, off = [], "", "0:v", 0.0
    for c, _ in clips:
        args += ["-i", c]
    for j in range(1, len(clips)):
        off += clips[j - 1][1] - 0.4
        fc += f"[{last}][{j}:v]xfade=transition=fade:duration=0.4:offset={off:.2f}[v{j}];"
        last = f"v{j}"
    fc += "".join(f"[{j}:a]" for j in range(len(clips))) + f"concat=n={len(clips)}:v=0:a=1[a]"
    out = os.path.join(ROOT, "video", "today.mp4")
    subprocess.run([ff, "-y", "-loglevel", "error", *args, "-filter_complex", fc, "-map", f"[{last}]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", out], check=True)
    print(f"video/today.mp4 · voice: {used} · {sum(d for _, d in clips):.0f} s")


if __name__ == "__main__":
    main()
