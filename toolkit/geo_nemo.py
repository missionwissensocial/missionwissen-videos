"""Azimutal-abstandstreue Karte um Point Nemo (Natural Earth 50m, Public Domain) -> geo.json. 1 Einheit = 10 km."""
import json, math, os
NE=os.path.expanduser("~/mw/geo/ne/geojson/ne_50m_land.geojson")
R=6371.0; P0=(-123.393,-48.877)
def proj(lon,lat):
    l0,f0=map(math.radians,P0); l,f=math.radians(lon),math.radians(lat)
    cc=math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l-l0); c=math.acos(max(-1,min(1,cc)))
    if c<1e-9: return 0,0,0
    k=c/math.sin(c)
    x=k*math.cos(f)*math.sin(l-l0); y=k*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l-l0))
    return x*R/10,-y*R/10,c*R
d=[]
for ft in json.load(open(NE))["features"]:
    g=ft["geometry"]; polys=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"]
    for poly in polys:
        ring=poly[0]; seg=[]; 
        for lo,la in ring:
            x,y,c=proj(lo,la)
            if c>9500: 
                if len(seg)>2: d.append(seg)
                seg=[]; continue
            seg.append((x,y))
        if len(seg)>2: d.append(seg)
path="".join("M"+"L".join(f"{x:.1f} {y:.1f}" for x,y in s)+"Z" for s in d)
def pt(lo,la): x,y,c=proj(lo,la); return dict(x=round(x,1),y=round(y,1),km=round(c))
geo=dict(land=path,ducie=pt(-124.786,-24.670),motunui=pt(-109.455,-27.203),maher=pt(-126.37,-72.97),
 nz=pt(172.0,-42.0),sa=pt(-68.0,-36.0),ant=pt(-110.0,-78.0))
print({k:v for k,v in geo.items() if k!="land"}, len(path))
json.dump(geo,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"geo.json"),"w"))
