"""Natural Earth 110m Land (Public Domain) -> land.json (lon/lat-Ringe, gerundet) für die drehende Erde im ISS-Video."""
import json, os
NE = os.path.expanduser("~/mw/geo/ne/geojson/ne_110m_land.geojson")
g = json.load(open(NE)); rings = []
for f in g["features"]:
    geom = f["geometry"]; polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for poly in polys:
        r = poly[0]
        if len(r) < 4: continue
        rings.append([[round(x, 1), round(y, 1)] for x, y in r])
json.dump(rings, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "land.json"), "w"), separators=(",", ":"))
print(len(rings), sum(len(r) for r in rings))
