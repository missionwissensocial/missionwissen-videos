"""Europa + Golf von Neapel (Natural Earth 10m, Public Domain) -> geo.json. Plattkarte, CX=cos(45°)."""
import json, os, math
NE = os.path.expanduser("~/mw/geo/ne/geojson"); K = 14.0; CX = math.cos(math.radians(45))
LON0, LAT0 = -12.0, 66.0
X = lambda lon: (lon - LON0) * K * CX; Y = lambda lat: (LAT0 - lat) * K
BB = (-12, 62, 33, 67)
BAY = (13.6, 14.8, 40.4, 41.2)
def rings(g): return [g["coordinates"][0]] if g["type"] == "Polygon" else [p[0] for p in g["coordinates"]]
land = json.load(open(f"{NE}/ne_10m_land.geojson"))
out = []
for f in land["features"]:
    for r in rings(f["geometry"]):
        if not any(BB[0] <= lo <= BB[1] and BB[2] <= la <= BB[3] for lo, la in r): continue
        pts = []; last = None
        for lo, la in r:
            lo=max(BB[0]-3,min(BB[1]+3,lo)); la=max(BB[2]-3,min(BB[3]+3,la))
            inbay = BAY[0] <= lo <= BAY[1] and BAY[2] <= la <= BAY[3]
            tol = 0.0015 if inbay else 0.12
            if last is None or abs(lo - last[0]) + abs(la - last[1]) > tol:
                pts.append((lo, la)); last = (lo, la)
        if len(pts) > 3: out.append(pts)
d = "".join("M" + "L".join(f"{X(lo):.2f} {Y(la):.2f}" for lo, la in r) + "Z" for r in out)
P=lambda lo,la: dict(x=round(X(lo),3), y=round(Y(la),3))
km = K/111.32  # Einheiten pro km (Breite)
json.dump(dict(land=d, K=K, km=km, cald=P(14.14,40.83), pozz=P(14.121,40.823), napoli=P(14.25,40.85),
   kost=P(39.04,51.39), rus=P(38,55.5), ita=P(12.3,43.0)), open("geo.json", "w"))
print(len(out), os.path.getsize("geo.json"), P(14.14,40.83), km)
