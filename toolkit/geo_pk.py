"""Natural Earth (Public Domain): Amerika-Übersicht (50m) + Panama-Zoom (10m Land + Seen) -> geo.json"""
import json, os
NE = os.path.expanduser("~/mw/geo/ne/geojson")
def rings(g): return [g["coordinates"][0]] if g["type"] == "Polygon" else [p[0] for p in g["coordinates"]]
def simp(r, eps):
    out = [r[0]]
    for p in r[1:]:
        if abs(p[0]-out[-1][0]) + abs(p[1]-out[-1][1]) >= eps: out.append(p)
    return out
def dpath(rs, X, Y): return "".join("M" + "L".join(f"{X(lo):.1f} {Y(la):.1f}" for lo, la in r) + "Z" for r in rs if len(r) > 3)
# Amerika
K1 = 8.0; X1 = lambda lo: (lo + 135) * K1; Y1 = lambda la: (60 - la) * K1
land50 = json.load(open(f"{NE}/ne_50m_land.geojson"))
am = []
for f in land50["features"]:
    for r in rings(f["geometry"]):
        if any(-135 <= lo <= -10 and -60 <= la <= 60 for lo, la in r):
            am.append(simp([[max(-140, min(0, lo)), max(-62, min(62, la))] for lo, la in r], 0.25))
# Panama-Zoom
K2 = 620.0; LO0, LA0 = -80.6, 9.75
X2 = lambda lo: (lo - LO0) * K2; Y2 = lambda la: (LA0 - la) * K2
box = (-81.2, -78.6, 8.3, 10.2)
def inb(r): return any(box[0] <= lo <= box[1] and box[2] <= la <= box[3] for lo, la in r)
land10 = json.load(open(f"{NE}/ne_10m_land.geojson"))
pz = []
for f in land10["features"]:
    for r in rings(f["geometry"]):
        if inb(r): pz.append(simp([[max(-81.6, min(-78.2, lo)), max(7.9, min(10.6, la))] for lo, la in r], 0.004))
lakes = json.load(open(f"{NE}/ne_10m_lakes.geojson"))
lk = []; names = []
for f in lakes["features"]:
    for r in rings(f["geometry"]):
        if inb(r): lk.append(simp(r, 0.002)); names.append(f["properties"].get("name"))
CANAL = [(-79.93, 9.40), (-79.92, 9.31), (-79.915, 9.27), (-79.86, 9.22), (-79.80, 9.16), (-79.71, 9.12), (-79.66, 9.07), (-79.62, 9.03), (-79.595, 9.01), (-79.585, 8.99), (-79.56, 8.95), (-79.53, 8.89)]
LOCKS = dict(gatun=(-79.919, 9.272), pedro=(-79.613, 9.017), mira=(-79.592, 8.997))
out = dict(K1=K1, am=dpath(am, X1, Y1), am_ny=[X1(-74.0), Y1(40.7)], am_sf=[X1(-122.4), Y1(37.8)], am_pa=[X1(-79.7), Y1(9.1)],
           horn=[[X1(lo), Y1(la)] for lo, la in [(-74.0, 40.7), (-70, 30), (-62, 18), (-50, 5), (-35, -8), (-38, -22), (-50, -38), (-62, -52), (-67.3, -56.6), (-76, -52), (-76, -35), (-74, -15), (-82, -3), (-88, 10), (-104, 18), (-116, 28), (-122.4, 37.8)]],
           canalroute=[[X1(lo), Y1(la)] for lo, la in [(-74.0, 40.7), (-73, 30), (-76, 20), (-79.9, 9.4), (-79.5, 8.9), (-88, 12), (-104, 18), (-116, 28), (-122.4, 37.8)]],
           K2=K2, pz=dpath(pz, X2, Y2), lk=dpath(lk, X2, Y2), lknames=names,
           canal=[[round(X2(lo), 1), round(Y2(la), 1)] for lo, la in CANAL], locks={k: [round(X2(lo), 1), round(Y2(la), 1)] for k, (lo, la) in LOCKS.items()},
           colon=[X2(-79.90), Y2(9.36)], panama=[X2(-79.52), Y2(8.98)])
json.dump(out, open("geo.json", "w")); print(len(out["am"]), len(out["pz"]), len(out["lk"]), names)
