"""Natural Earth 110m Länder (Public Domain) -> groups.json für ISS Teil 2 (Partner, Russland, Indien/Mexiko, Deutschland)."""
import json, os
g = json.load(open(os.path.expanduser("~/mw/geo/ne/geojson/ne_110m_admin_0_countries.geojson")))
ESA = "AUT BEL CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LUX NLD NOR POL PRT ROU ESP SWE CHE GBR SVN".split()
GR = dict(usa=["USA"], eur=ESA, jpn=["JPN"], can=["CAN"], rus=["RUS"], ind=["IND"], mex=["MEX"], deu=["DEU"])
out = {k: [] for k in GR}
for f in g["features"]:
    a = f["properties"]["ADM0_A3"]; geom = f["geometry"]
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for k, v in GR.items():
        if a in v:
            for p in polys: out[k].append([[round(x, 1), round(y, 1)] for x, y in p[0]])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "groups.json"), "w"), separators=(",", ":"))
print({k: len(v) for k, v in out.items()})
