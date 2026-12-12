"""Raz w tygodniu odświeża godziny otwarcia z OpenStreetMap (Nominatim lookup)."""
import json, urllib.request, urllib.parse, time
PATH = "cafes.json"
cafes = json.load(open(PATH, encoding="utf-8"))
ids = {c["osm"]: c for c in cafes if c.get("osm")}
code = {"node": "N", "way": "W", "relation": "R"}
q = ",".join(code[k.split("/")[0]] + k.split("/")[1] for k in ids)
url = "https://nominatim.openstreetmap.org/lookup?" + urllib.parse.urlencode({"osm_ids": q, "format": "json", "extratags": 1})
req = urllib.request.Request(url, headers={"User-Agent": "gdzie-na-kawe-hours-updater/1.0 (GitHub Actions)"})
data = json.load(urllib.request.urlopen(req, timeout=60))
changed = 0
for e in data:
    key = f'{e["osm_type"]}/{e["osm_id"]}'
    h = (e.get("extratags") or {}).get("opening_hours")
    if key in ids and h and ids[key].get("hoursOsm") != h:
        print(f'{ids[key]["name"]}: {ids[key].get("hoursOsm")} -> {h}')
        ids[key]["hoursOsm"] = h; changed += 1
if changed:
    with open(PATH, "w", encoding="utf-8") as f:
        f.write("[\n" + ",\n".join(json.dumps(c, ensure_ascii=False) for c in cafes) + "\n]\n")
print(f"Zmienione: {changed}")
