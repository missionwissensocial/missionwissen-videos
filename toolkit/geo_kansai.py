"""Karte Japan + Bucht von Osaka (Natural Earth 10m, Public Domain) -> geo.json. Plattkarte, CX=cos(35°)."""
import json, os, math
NE = os.path.expanduser("~/mw/geo/ne/geojson"); K = 60.0; CX = math.cos(math.radians(35))
LON0, LAT0 = 128.5, 46.0
X = lambda lon: (lon - LON0) * K * CX; Y = lambda lat: (LAT0 - lat) * K
BB = (127.5, 147.5, 29.5, 46.5)
BAY = (134.4, 136.2, 33.8, 35.1)
def rings(g): return [g["coordinates"][0]] + [] if g["type"] == "Polygon" else [p[0] for p in g["coordinates"]]
land = json.load(open(f"{NE}/ne_10m_land.geojson"))
out = []
for f in land["features"]:
    for r in rings(f["geometry"]):
        if not any(BB[0] <= lo <= BB[1] and BB[2] <= la <= BB[3] for lo, la in r): continue
        pts = []; last = None
        for lo, la in r:
            inbay = BAY[0] <= lo <= BAY[1] and BAY[2] <= la <= BAY[3]
            tol = 0.002 if inbay else 0.04
            if last is None or abs(lo - last[0]) + abs(la - last[1]) > tol:
                pts.append((lo, la)); last = (lo, la)
        if len(pts) > 3: out.append(pts)
d = "".join("M" + "L".join(f"{X(lo):.1f} {Y(la):.1f}" for lo, la in r) + "Z" for r in out)
isl = dict(x=X(135.232), y=Y(34.432), L=4.0 / (111.32 * CX) * K * CX, W=1.25 / 111.32 * K)
osaka = dict(x=X(135.50), y=Y(34.69)); tokyo = dict(x=X(139.69), y=Y(35.69))
json.dump(dict(land=d, isl=isl, osaka=osaka, tokyo=tokyo, K=K), open("geo.json", "w"))
print(len(out), os.path.getsize("geo.json"), isl, osaka)
