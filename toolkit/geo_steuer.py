"""Karte Deutschland/Österreich (Natural Earth 50m, Public Domain) -> geo.json, plus Punkte innerhalb Österreichs."""
import json, os, random
NE = os.path.expanduser("~/mw/geo/ne/geojson")
L0, B0, KX, KY = 4.5, 55.6, 64.0, 98.0
X = lambda lon: (lon - L0) * KX
Y = lambda lat: (B0 - lat) * KY
BOX = (-2, 42, 25, 58)
def rings(g): return [g["coordinates"][0]] if g["type"] == "Polygon" else [p[0] for p in g["coordinates"]]
def inbox(r): return any(BOX[0] < lo < BOX[2] and BOX[1] < la < BOX[3] for lo, la in r)
def d_of(rs): return "".join("M" + "L".join(f"{X(lo):.1f} {Y(la):.1f}" for lo, la in r) + "Z" for r in rs)
cty = json.load(open(f"{NE}/ne_50m_admin_0_countries.geojson"))
other = []; de = []; at = []
for f in cty["features"]:
    n = f["properties"]["NAME"]
    rs = [r for r in rings(f["geometry"]) if inbox(r)]
    if not rs: continue
    if n == "France": rs = [r for r in rs if r[0][0] > -6 and r[0][1] > 41]
    if n == "Germany": de = rs
    elif n == "Austria": at = rs
    else: other.append(d_of(rs))
def inside(pt, ring):
    x, y = pt; c = False
    for i in range(len(ring)):
        x1, y1 = ring[i]; x2, y2 = ring[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
random.seed(4)
ring = max(at, key=len); dots = []
lo0 = min(p[0] for p in ring); lo1 = max(p[0] for p in ring); la0 = min(p[1] for p in ring); la1 = max(p[1] for p in ring)
tries = 0
while len(dots) < 170 and tries < 100000:
    tries += 1
    p = (random.uniform(lo0, lo1), random.uniform(la0, la1))
    if inside(p, ring) and all((X(p[0]) - X(q[0])) ** 2 + (Y(p[1]) - Y(q[1])) ** 2 > 9 ** 2 for q in dots):
        dots.append(p)
dots.sort(key=lambda p: p[0])
json.dump(dict(L0=L0, B0=B0, KX=KX, KY=KY, other=other, de=d_of(de), at=d_of(at),
               atdots=[[round(X(a), 1), round(Y(b), 1)] for a, b in dots]),
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "geo.json"), "w"))
print("ok", len(other), len(de), len(at), len(dots))
