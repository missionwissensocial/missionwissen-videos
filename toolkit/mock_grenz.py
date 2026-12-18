import math, os
exec(open("mock.py").read().split("# ================= Mockup A")[0])
def frame(svg, overlay, cap, name):
    html=page(f'<div class="mm"></div><svg class="a" style="left:40px;top:440px" width="1000" height="800" viewBox="0 0 1000 800">'
              f'<defs><filter id="gl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
              f'<linearGradient id="fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PUR}" stop-opacity=".16"/><stop offset="1" stop-color="{PUR}" stop-opacity="0"/></linearGradient></defs>{svg}</svg>'
              f'<div class="a" style="left:40px;top:1160px;width:1000px;display:flex;justify-content:center">{overlay}</div>'
              f'<div class="a" id="cap"><div id="pill">{cap}</div></div>')
    open(name+".html","w").write(html)
OX,OY,XW,YH=130,620,800,480
def axes(xlab):
    return (f'<line x1="{OX}" y1="{OY}" x2="{OX+XW+30}" y2="{OY}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M{OX+XW+42} {OY} l-18 -10 v20z" fill="{INK}"/>'
            f'<line x1="{OX}" y1="{OY}" x2="{OX}" y2="100" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M{OX} 86 l-10 18 h20z" fill="{INK}"/>'
            f'<text transform="translate({OX-40} {OY-10}) rotate(-90)" font-family="JBM" font-weight="800" font-size="26" fill="{INK}">PERSÖNLICHER NUTZEN →</text>'
            f'<text x="{OX+XW+30}" y="{OY+92}" text-anchor="end" font-family="JBM" font-weight="800" font-size="26" fill="{INK}">{xlab}</text>')
def lab(t,col): return f'<span class="mono lab" style="color:{col};border-color:{col}">{t}</span>'
# ---------- Frame 1: lineare Achse, nur 3 Stufen ----------
U=lambda t: math.log(1+14*t)/math.log(15); P=lambda t:(OX+XW*t, OY-YH*U(t))
pts=" ".join(f"{P(i/300)[0]:.1f},{P(i/300)[1]:.1f}" for i in range(301))
st=""
for (t0,t1,k,col) in [(0,.15,"brot",TQ),(.4,.55,"handy",PUR),(.8,.95,"uhr","#9AA1AE")]:
    x0,y0=P(t0); x1,y1=P(t1)
    st+=f'<rect x="{x0:.1f}" y="{y1:.1f}" width="{x1-x0:.1f}" height="{y0-y1:.1f}" rx="8" fill="{col}" fill-opacity=".25" stroke="{col}" stroke-width="3.5"/>'
    st+=f'<path d="M{x1+16:.1f} {y0:.1f} V{y1+8:.1f}" stroke="{col}" stroke-width="6" stroke-linecap="round"/><path d="M{x1+6:.1f} {y1+14:.1f} l10 -16 l10 16z" fill="{col}"/>'
    st+=f'<g transform="translate({(x0+x1)/2-27:.1f} {y1-70:.1f})">{icon(k,col if col!="#9AA1AE" else "#5D616B",54)}</g>'
svg1=axes("GELD →")+f'<polygon points="{OX},{OY} {pts} {OX+XW},{OY}" fill="url(#fa)"/>{st}<polyline points="{pts}" fill="none" stroke="{PUR}" stroke-width="9" stroke-linecap="round" filter="url(#gl)"/>'
svg1+=''.join(f'<text x="{P(t)[0]:.0f}" y="{OY+40}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="22" fill="#5D616B">+100 €</text>' for t in (.075,.475,.875))
frame(svg1, lab("GLEICHE 100 € · IMMER KLEINERER SPRUNG",PUR), '<span class="on">jeder</span> <span class="on kw">Euro</span> <span>bringt</span> <span>weniger</span>', "f1")
# ---------- Frame 2: Rauszoom, Achse bleibt linear (0 .. 1 Mrd.) ----------
import math
UL=lambda x: math.log(1+x/1000)/math.log(1+1e9/1000)
PL=lambda x:(OX+XW*x/1e9, OY-YH*UL(x))
xs=sorted(set([0]+[10**(e/50) for e in range(0,451)]+[i*1e7 for i in range(101)]))
ptsL=" ".join(f"{PL(x)[0]:.1f},{PL(x)[1]:.1f}" for x in xs)
tk="".join(f'<line x1="{OX+XW*k/4:.1f}" y1="{OY}" x2="{OX+XW*k/4:.1f}" y2="{OY+14}" stroke="{INK}" stroke-width="3"/><text x="{OX+XW*k/4:.1f}" y="{OY+44}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="20" fill="#5D616B">{t}</text>' for k,t in ((0,"0"),(1,"250 MIO."),(2,"500 MIO."),(3,"750 MIO."),(4,"1 MRD. €")))
bx,by=PL(1e9)
svg2=axes("GELD →")+tk+f'<polygon points="{OX},{OY} {ptsL} {OX+XW},{OY}" fill="url(#fa)"/><polyline points="{ptsL}" fill="none" stroke="{PUR}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" filter="url(#gl)"/>'
svg2+=f'<circle cx="{OX+4}" cy="{PL(1e3)[1]:.1f}" r="13" fill="#fff" stroke="{TQ}" stroke-width="5"/><circle cx="{OX+6}" cy="{PL(1e6)[1]:.1f}" r="13" fill="#fff" stroke="{PUR}" stroke-width="5"/>'
svg2+=f'<path d="M{OX+120} {PL(1e3)[1]-40:.1f} L{OX+22} {PL(1e3)[1]-6:.1f}" stroke="{TQ}" stroke-width="3"/><text x="{OX+128}" y="{PL(1e3)[1]-32:.1f}" font-family="JBM" font-weight="800" font-size="22" fill="#0E8C7F">STUDENTIN</text>'
svg2+=f'<path d="M{OX+120} {PL(1e6)[1]+40:.1f} L{OX+24} {PL(1e6)[1]+8:.1f}" stroke="{PUR}" stroke-width="3"/><text x="{OX+128}" y="{PL(1e6)[1]+50:.1f}" font-family="JBM" font-weight="800" font-size="22" fill="{PUR}">MILLIONÄR</text>'
svg2+=f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="15" fill="#fff" stroke="#E5484D" stroke-width="5"/><text x="{bx:.1f}" y="{by+50:.1f}" text-anchor="end" font-family="JBM" font-weight="800" font-size="22" fill="#E5484D">MILLIARDÄR</text>'
frame(svg2, lab("RAUSZOOMEN · DIE KURVE WIRD FAST FLACH",PUR), '<span class="on">ganz</span> <span class="on kw">rechts:</span> <span>der</span> <span>Milliardär</span>', "f2")
# ---------- Frame 3: zwei Lupen, gleiche Höhen-Skala ----------
YS=4200   # gemeinsame Nutzen-Skala (px pro Nutzen-Einheit) für beide Lupen
def zoom(cx,col,x0e,dx,lo,hi,who,plus,res):
    w=390; h=500; X0=cx-w/2; Y0=120
    g=f'<rect x="{X0}" y="{Y0}" width="{w}" height="{h}" rx="20" fill="#fff" stroke="{col}" stroke-width="5"/>'
    bx0=X0+45; byy=Y0+h-80; bw=w-90
    g+=f'<line x1="{bx0}" y1="{byy}" x2="{bx0+bw}" y2="{byy}" stroke="{INK}" stroke-width="3"/>'
    sx0,sx1=bx0+70,bx0+bw-50
    du=UL(x0e+dx)-UL(x0e); hgt=YS*du; ytop=byy-60-hgt
    # lokale Kurve (degressiv): ganze Strecke lo..hi
    pts=" ".join(f"{bx0+bw*(i/60):.1f},{byy-60-YS*(UL(lo+(hi-lo)*i/60)-UL(x0e)):.1f}" for i in range(61))
    g+=f'<clipPath id="c{cx}"><rect x="{X0+4}" y="{Y0+70}" width="{w-8}" height="{h-74}"/></clipPath><g clip-path="url(#c{cx})"><polyline points="{pts}" fill="none" stroke="{PUR}" stroke-width="7" stroke-linecap="round"/></g>'
    xa=bx0+bw*(x0e-lo)/(hi-lo); xb=bx0+bw*(x0e+dx-lo)/(hi-lo)
    g+=f'<rect x="{xa:.1f}" y="{ytop:.1f}" width="{xb-xa:.1f}" height="{max(hgt,3):.1f}" rx="5" fill="{col}" fill-opacity=".28" stroke="{col}" stroke-width="3"/>'
    g+=f'<path d="M{xb+18:.1f} {byy-60:.1f} V{ytop+6:.1f}" stroke="{col}" stroke-width="7" stroke-linecap="round"/><path d="M{xb+7:.1f} {ytop+12:.1f} l11 -17 l11 17z" fill="{col}"/>' if hgt>30 else f'<text x="{xb+10:.1f}" y="{ytop-8:.1f}" font-family="JBM" font-weight="800" font-size="22" fill="{col}">≈ 0</text>'
    for x,t in ((xa,lo_lab(x0e)),(xb,lo_lab(x0e+dx))):
        g+=f'<line x1="{x:.1f}" y1="{byy}" x2="{x:.1f}" y2="{byy+12}" stroke="{INK}" stroke-width="3"/><text x="{x:.1f}" y="{byy+40}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="19" fill="#5D616B">{t}</text>'
    g+=f'<text x="{cx}" y="{Y0-22}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="26" fill="{col}">{who}</text>'
    g+=f'<text x="{cx}" y="{Y0+52}" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="34" fill="{col}">{plus}</text>'
    g+=f'<text x="{cx}" y="{Y0+h+44}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="22" fill="{INK}">{res}</text>'
    return g
def lo_lab(x):
    if x>=1e9: return f"{x/1e9:.1f} MRD.".replace(".0 "," ").replace(".",",",1) if x%1e9 else f"{x/1e9:.0f} MRD."
    return f"{x:,.0f} €".replace(",",".")
svg3=zoom(270,TQ,1000,1000,0,3000,"STUDENTIN","+1.000 €","GROSSER SPRUNG")+zoom(730,"#E5484D",1e9,1e8,0.95e9,1.15e9,"MILLIARDÄR","+100 MIO. €","KAUM HÖHER")
frame(svg3, lab("100.000-MAL MEHR GELD · KLEINERER SPRUNG","#E5484D"), '<span class="on">kaum</span> <span class="on kw">spürbar</span>', "f3")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={"width":1080,"height":1920})
    for n in ("f1","f2","f3"):
        pg.goto("file://"+os.path.abspath(n+".html")); pg.wait_for_timeout(500); pg.screenshot(path=n+".png")
    b.close()
from PIL import Image
ims=[Image.open(f"f{i}.png").crop((0,380,1080,1420)) for i in (1,2,3)]
s=Image.new("RGB",(3240,1040),"#fff"); [s.paste(im,(i*1080,0)) for i,im in enumerate(ims)]; s.save("storyboard_grenznutzen.png"); s.resize((1620,520)).save("sb_small.png")
