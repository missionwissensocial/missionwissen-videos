"""Karte Nordwest-Atlantik / Neufundland (Natural Earth 50m, Public Domain) -> geo.json. Plattkarte, CX=cos(47°)."""
import json, os, math
NE = os.path.expanduser("~/mw/geo/ne/geojson"); K = 44.0; CX = math.cos(math.radians(47))
LON0, LAT0 = -72.5, 57.0
X = lambda lon: (lon - LON0) * K * CX; Y = lambda lat: (LAT0 - lat) * K
BB = (-80, -30, 35, 65)
def polys(g): return [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
def path(rings, tol=0.03):
    out = []
    for r in rings:
        if not any(BB[0] <= lo <= BB[1] and BB[2] <= la <= BB[3] for lo, la in r): continue
        pts = []; last = None
        for lo, la in r:
            if last is None or abs(lo - last[0]) + abs(la - last[1]) > tol: pts.append((lo, la)); last = (lo, la)
        if len(pts) > 3: out.append(pts)
    return "".join("M" + "L".join(f"{X(lo):.1f} {Y(la):.1f}" for lo, la in r) + "Z" for r in out)
land = json.load(open(f"{NE}/ne_50m_land.geojson"))
lr = [p[0] for f in land["features"] for p in polys(f["geometry"])]
g = dict(land=path(lr), stj=dict(x=X(-52.71), y=Y(47.56)), gb=dict(x=X(-50.5), y=Y(45.0)))
json.dump(g, open("geo.json", "w")); print({k: len(v) if isinstance(v, str) else v for k, v in g.items()})
