"""One-off probe: save IMD satellite pages/scripts and test likely image URLs (to learn the archive naming)."""
import os, re, sys, urllib.request
OUT = sys.argv[1] if len(sys.argv) > 1 else "mapdata"
UA = {"User-Agent": "Mozilla/5.0 (gujarat-weather-dashboard)"}
os.makedirs(f"{OUT}/probe", exist_ok=True)
report = []


def get(url, n=600000):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        return r.status, r.headers.get("Content-Type"), r.read(n)


pages = ["https://satellite.imd.gov.in/", "https://satellite.imd.gov.in/ImageArchive/index.html",
         "https://mausam.imd.gov.in/imd_latest/contents/satellite.php", "https://satellite.imd.gov.in/archive/"]
seen = set()
for i, u in enumerate(pages):
    try:
        st, ct, body = get(u)
        txt = body.decode("utf-8", "replace")
        open(f"{OUT}/probe/page{i}.txt", "w").write(u + "\n" + txt[:200000])
        report.append(f"{u} {st} {ct} {len(body)}")
        for js in re.findall(r'src=["\']([^"\']+\.js)["\']', txt):
            full = urllib.request.urljoin(u, js)
            if full in seen or "jquery" in full.lower() or "bootstrap" in full.lower():
                continue
            seen.add(full)
            try:
                st2, ct2, b2 = get(full)
                open(f"{OUT}/probe/js{len(seen)}.txt", "w").write(full + "\n" + b2.decode("utf-8", "replace")[:150000])
                report.append(f"  js {full} {st2} {len(b2)}")
            except Exception as exc:
                report.append(f"  js {full} ERR {exc}")
    except Exception as exc:
        report.append(f"{u} ERR {exc}")
for u in ["https://mausam.imd.gov.in/Satellite/3Dasiasec_ir1.jpg", "https://satellite.imd.gov.in/imgr/3Dasiasec_ir1.jpg",
          "https://satellite.imd.gov.in/img/3Dasiasec_ir1.jpg", "https://mausam.imd.gov.in/Satellite/3Rasiasec_ir1.jpg",
          "https://satellite.imd.gov.in/imgr/globe_ir1.jpg", "https://satellite.imd.gov.in/img/globe_ir1.jpg",
          "https://mausam.imd.gov.in/Satellite/3Dasiasec_ir1BT.jpg", "https://satellite.imd.gov.in/imgr/3Dasiasec_ir1_temp.jpg"]:
    try:
        st, ct, body = get(u, 3000000)
        report.append(f"IMG {u} {st} {ct} {len(body)}")
    except Exception as exc:
        report.append(f"IMG {u} ERR {exc}")
open(f"{OUT}/probe/report.txt", "w").write("\n".join(report))
print("\n".join(report))
