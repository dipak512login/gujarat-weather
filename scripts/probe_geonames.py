"""One-off (test branch): extract Gujarat's populated places from the free GeoNames dump
(download.geonames.org, CC BY 4.0) into data/geonames_gj.json for matching villages."""
import csv, io, json, sys, zipfile
csv.field_size_limit(10**7)
z = zipfile.ZipFile("IN.zip")
rows = []
with z.open("IN.txt") as f:
    for r in csv.reader(io.TextIOWrapper(f, "utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        if r[10] != "09" or r[6] != "P":      # 09 = Gujarat; P = populated place
            continue
        alts = [a for a in r[3].split(",") if a and all(ord(c) < 0x250 or 0xA80 <= ord(c) <= 0xAFF for c in a)][:12]
        rows.append([r[1], r[2], alts, round(float(r[4]), 5), round(float(r[5]), 5), r[7], r[11], int(r[14] or 0)])
adm2 = {}
for line in open("admin2Codes.txt", encoding="utf-8"):
    k, name, ascii_, _ = line.rstrip("\n").split("\t")
    if k.startswith("IN.09."):
        adm2[k.split(".")[2]] = ascii_
json.dump({"source": "GeoNames (CC BY 4.0)", "admin2": adm2, "places": rows}, open("data/geonames_gj.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(rows), "places;", len(adm2), "districts")
