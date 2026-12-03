import json, os, re, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
GF = os.path.abspath("../fonts/gf/ofl")

# ---------- robot ----------
src = open("../robot3/soft.py").read().split("poses=")[0].replace("import os\n", "").replace("os.chdir(os.path.dirname(os.path.abspath(__file__)))\n", "")
ns = {}; exec(src, ns)
def robot_svg(p, **k):
    s = ns["robot"](p, **k)
    e = ns["eyes"](k.get("eye","neutral"), p)
    s = s.replace(e, '<g class="eyes">' + e + '</g>', 1)
    s = s.replace('opacity="0.3" filter="url(#' + p + 'soft)"/>', 'opacity="0.3" class="pulse" filter="url(#' + p + 'soft)"/>', 1)
    return s
POSES = {"neutral": {}, "zeigt": dict(ra="point", tilt=-3), "winkt": dict(eye="happy", la="wave", tilt=3),
         "denkt": dict(eye="think", ra="think"), "staunt": dict(eye="wow")}


# ---------- beats ----------
CH = ["", "", "", "", ""]
HOOK = 'Warum heizt Dänemark meist <span style="color:#7B3FE4">ohne</span> Kessel?'
B = [
 ("p1", 0, HOOK, "Wie wird deine *Wohnung* *warm?*", "staunt"),
 ("p2", 0, HOOK, "Wahrscheinlich mit einem *Heizkessel* im *Haus.*", "zeigt"),
 ("p3", 0, HOOK, "In *Dänemark* kommt die *Wärme* meist von *draußen.* *Warum?*", "denkt"),
 ("p4", 1, "", "*1973* kommt die *Ölkrise.*", None),
 ("p5", 1, "", "*Dänemark* bekommt damals *90* *Prozent* seiner *Energie* aus *Öl.*", None),
 ("p6", 1, "", "Dänemark will *weg* *davon.*", None),
 ("p7", 2, "", "Ab *1979* muss per *Gesetz* jede *Gemeinde* *planen,* wie ihre Häuser warm werden.", None),
 ("p8", 2, "", "Die Antwort heißt oft *Fernwärme.*", None),
 ("p9", 3, "", "Ein *Kraftwerk,* das *Strom* macht, wird *heiß.*", None),
 ("p10", 3, "", "Diese *Abwärme* erwärmt *Wasser.*", None),
 ("p11", 3, "", "Das fließt durch *Rohre* unter der *Straße* in die *Häuser.*", None),
 ("p12", 3, "", "Die Wärme ist *sowieso* *da,* und das Kraftwerk muss *kein* *Öl* verbrennen.", None),
 ("p13", 4, "", "In *Deutschland* entscheidet meist *jedes* *Haus* *selbst.*", None),
 ("p14", 4, "", "Mehr als die *Hälfte* der Wohnungen heizt mit einem *Gaskessel,* so wie Dänemark damals mit *Öl.*", None),
 ("p15", 2, "", "Und wie viele heizen mit *Fernwärme?*", None),
 ("p16", 2, "", "In *Dänemark* fast *zwei* von *drei* *Haushalten.* In *Deutschland* nicht mal *einer* von *sechs.*", None),
]
# word start times from ElevenLabs Scribe transcript (original speed), dashes excluded
WS = json.load(open("ws.json"))
SPEED = 1.3
out = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","vo13.mp3"],capture_output=True,text=True).stdout
AUD = float(out.strip())

flat=[]; owner=[]
for bi,(bid,ch,head,text,pose) in enumerate(B):
    for tk in text.split():
        if tk in ("–","-"): continue
        flat.append(tk); owner.append(bi)
assert len(flat)==len(WS), (len(flat), len(WS))
starts=[x/SPEED for x in WS]
beats=[]
for bi,(bid,ch,head,text,pose) in enumerate(B):
    idx=[k for k,o in enumerate(owner) if o==bi]
    words=[[flat[k], round(starts[k],3)] for k in idx]
    beats.append(dict(id=bid,ch=ch,head=head,s=round(max(0,starts[idx[0]]-0.12),3),pose=pose,words=words))
for i,b in enumerate(beats): b["e"]=beats[i+1]["s"] if i+1<len(beats) else round(AUD,3)
beats[0]["s"]=0.0
END=round(AUD+0.15,3); TOTAL=AUD+3.4
for b in beats:
    inkw=False
    for w in b["words"]:
        raw=w[0]; start=raw.startswith("*"); stop=("*" in raw[1:]) if start else ("*" in raw)
        kw=inkw or start
        if start and stop: inkw=False
        elif start: inkw=True
        elif stop and inkw: inkw=False
        w[0]=raw.replace("*",""); w.append(1 if kw else 0)
for b in beats:
    cid=0; cur=0; cnt=0
    for w in b["words"]:
        L=len(w[0])
        if cnt and (cur+1+L>24 or cnt>=4): cid+=1; cur=0; cnt=0
        cur+=(1 if cnt else 0)+L; cnt+=1; w.append(cid)
S={b["id"]:b["s"] for b in beats}; S["end"]=END
for b in beats:
    for w,t_,k,*_ in b["words"]:
        key=b["id"]+"@"+re.sub(r"[^\wäöüß,-]","",w).strip(",")
        S.setdefault(key,t_)

def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
srt = []; n = 1
for b in beats:
    ws = b["words"]
    for i in range(0, len(ws), 4):
        ch = ws[i:i + 4]; st = ch[0][1]; en = ws[i + 4][1] if i + 4 < len(ws) else b["e"]
        srt.append(f"{n}\n{ts(st)} --> {ts(en)}\n{' '.join(w[0] for w in ch)}\n"); n += 1
os.makedirs("out", exist_ok=True)
open("out/untertitel.srt", "w").write("\n".join(srt))
open("out/skript.txt", "w").write("\n".join(re.sub(r"\*", "", x[3]) for x in B) + "\n")
rows = ["| Zeit | Kapitel | Headline | Sprechtext | Roboter |", "|---|---|---|---|---|"]
for b in beats:
    rows.append(f"| {b['s']:.1f}–{b['e']:.1f} s | {CH[b['ch']]} | {b['head']} | {' '.join(w[0] for w in b['words'])} | {b['pose'] or '–'} |")
open("out/beats.md", "w").write("\n".join(rows) + f"\n\nGesamtlänge: {TOTAL:.1f} s\n")
# ---------- helpers ----------
def ic(d, size=56, col="#0B0B10", sw=3.2):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 48 48" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
I = dict(
 person='<circle cx="24" cy="15" r="7"/><path d="M10 42c0-8 6-13 14-13s14 5 14 13"/>',
 doc='<path d="M12 5h17l9 9v29H12z"/><path d="M29 5v9h9M18 24h14M18 31h14M18 38h9"/>',
 globe='<circle cx="24" cy="24" r="18"/><path d="M6 24h36M24 6c-7 8-7 28 0 36M24 6c7 8 7 28 0 36"/>',
 clock='<circle cx="24" cy="24" r="18"/><path d="M24 13v11l7 5"/>',
 idc='<rect x="5" y="11" width="38" height="26" rx="4"/><circle cx="16" cy="22" r="4"/><path d="M10 32c1-4 11-4 12 0M27 19h11M27 25h11M27 31h7"/>',
 ccard='<rect x="5" y="11" width="38" height="26" rx="4"/><path d="M5 19h38M11 30h8"/>',
 euro='<path d="M34 12a13 13 0 1 0 0 24"/><path d="M8 21h20M8 28h18"/>',
 mail='<rect x="5" y="11" width="38" height="26" rx="3"/><path d="M5 13l19 13 19-13"/>',
)
TQ = "#19C6B4"; PUR = "#7B3FE4"; RED = "#E5484D"
def card(inner, x, y, w, h, cls="", attrs="", extra_style=""):
    return f'<div class="card {cls}" {attrs} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra_style}">{inner}</div>'
def el(inner, x, y, attrs, w=None, style=""):
    ws = f"width:{w}px;" if w else ""
    return f'<div class="el" {attrs} style="left:{x}px;top:{y}px;{ws}{style}">{inner}</div>'
stage = []
A = lambda i, o=None, d=0: f'data-in="{i}"' + (f' data-out="{o}"' if o else '') + (f' data-d="{d}"' if d else '')
def cnt(v, anchor, dec=0, d=0):
    return f'<span class="count" data-count="{v}" data-dec="{dec}" data-cin="{anchor}" data-cd="{d}">0</span>'
INK = "#2B2D35"; INK2 = "#7A7F8C"
def P(d, w=2.2, c=INK, extra=""): return f'<path class="ink" pathLength="1" stroke-dasharray="1" d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def C(cx, cy, r, w=2.2, c=INK): return f'<circle class="ink" pathLength="1" stroke-dasharray="1" cx="{cx}" cy="{cy}" r="{r}" stroke="{c}" stroke-width="{w}" fill="none"/>'
def R(x, y, w_, h, rx=0, w=2.2, c=INK): return f'<rect class="ink" pathLength="1" stroke-dasharray="1" x="{x}" y="{y}" width="{w_}" height="{h}" rx="{rx}" stroke="{c}" stroke-width="{w}" fill="none"/>'
def D(d, w=1.3, c=INK2): return f'<path class="ink" pathLength="1" stroke-dasharray="1" d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
def TX(x, y, s, size=22, col=INK, fam="JBM", wt=700, anchor="start"):
    return f'<text class="mesh" style="opacity:0" x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{wt}" font-size="{size}" fill="{col}">{s}</text>'
_sid = [0]
def mesh(clip_d, w, h):
    _sid[0] += 1; i = f"m{_sid[0]}"
    return (f'<defs><clipPath id="c{i}"><path d="{clip_d}"/></clipPath><pattern id="p{i}" width="16" height="16" patternUnits="userSpaceOnUse">'
            f'<path d="M0 0.5H16M0.5 0V16" stroke="#9AA0AA" stroke-width="1" stroke-dasharray="1.5 3.5"/></pattern></defs>'
            f'<g class="mesh" style="opacity:0" clip-path="url(#c{i})"><rect width="{w}" height="{h}" fill="url(#p{i})"/></g>')
def sketch(body, w, h, x, y, anchor, d=0, dur=1.6, scale=1.0):
    return (f'<svg class="sketch" data-sin="{anchor}" data-sd="{d}" data-sdur="{dur}" width="{w*scale:.0f}" height="{h*scale:.0f}" viewBox="0 0 {w} {h}" '
            f'style="position:absolute;left:{x}px;top:{y}px;overflow:visible">{body}</svg>')
def mk(text, x, y, anchor, d=0.6, col="#7B3FE4"):
    return (f'<div class="el mk" {A(anchor,None,d)} style="left:{x}px;top:{y}px"><span class="mkbox" style="border-color:{col}"></span>'
            f'<span class="mono" style="color:{col}">{text}</span></div>')
def mm(inner, x, y, w, h, attrs):
    return f'<div class="mm el" {attrs} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>'


CENTER = "display:flex;justify-content:center"


CENTER = "display:flex;justify-content:center"

# ================= Bühne: Karte DK/DE -> Kameraflug in dänische Straße (Querschnitt mit Rohren) -> Kraftwerk -> Rohr-Fahrt -> Karte DE -> Vergleich =================
GEO = json.load(open("geo.json")); L0, B0, KX, KY = GEO["L0"], GEO["B0"], GEO["KX"], GEO["KY"]
def WX(lon): return (lon - L0) * KX
def WY(lat): return (B0 - lat) * KY
TQ = "#19C6B4"; PUR = "#7B3FE4"; RED = "#E5484D"; TQD = "#0E8C80"; PURS = "#5B2BB5"; GR = "#3F434C"; INK = "#2B2D35"; ORA = "#F28C28"; HOT = "#E8553D"
FX0, FY0 = 540, 880
HX, HY = WX(10.4), WY(54.05)
DEX, DEY = WX(10.4), WY(51.35)
SX, SY = round(WX(9.4), 1), round(WY(55.75), 1)
ZS = 50.0
def SC(x, y): return [round(SX + x / ZS, 3), round(SY + y / ZS, 3)]
cam = [
 ["p1", -0.2, HX, HY, 1.12], ["p3@Dänemark", -0.1, HX + 6, HY - 10, 1.2],
 ["p3@Warum", 0.1, HX + 8, HY - 14, 1.22],
 ["p4@Ölkrise", 0.0, *SC(-60, 130), 52], ["p6@davon", 0.2, *SC(40, 120), 52],
 ["p7@Gesetz", 0.0, *SC(60, 140), 30], ["p8@Fernwärme", 0.3, *SC(40, 140), 31],
 ["p9@Kraftwerk", -0.1, *SC(-1130, 70), 44], ["p10@Wasser", 0.2, *SC(-1080, 140), 50],
 ["p11@Rohre", -0.2, *SC(-820, 170), 48], ["p11@Häuser", 0.5, *SC(820, 170), 48],
 ["p12@sowieso", 0.0, *SC(120, 120), 30], ["p12@verbrennen", 0.3, *SC(100, 120), 31],
 ["p13@Deutschland", 0.0, DEX, WY(53.0), 0.95], ["p14@Öl", 0.0, DEX + 4, WY(53.0) - 10, 0.97],
 ["p15@Fernwärme", 0.0, DEX, WY(53.0), 1.0], ["end", 0, DEX, WY(53.0), 1.0],
]
hero_kf = {}
def path(d, fill, stroke, cls="ol", extra=""): return f'<path class="{cls}" d="{d}" fill="{fill}" stroke="{stroke}" stroke-linejoin="round" {extra}/>'
other = "".join(path(d, "#FFFFFF", "#9AA0AA") for d in GEO["other"])

# ---- Straßenszene Dänemark (Szenen-px; Boden bei y=260, Querschnitt darunter) ----
HXS = [-650, -250, 150, 550, 950]
def house(k, cx, w=300, h=300, fill="#F6F4F0"):
    x0 = cx - w / 2; y0 = 260 - h
    s = f'<g id="hs{k}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
    s += f'<path d="M{x0-16} {y0} L{cx} {y0-120} L{x0+w+16} {y0} Z" fill="#C9472F" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    for r in range(2):
        for c in range(2):
            s += f'<rect class="win{k}" x="{x0+40+c*150}" y="{y0+40+r*110}" width="70" height="80" rx="4" fill="#DDE2EA" stroke="{INK}" stroke-width="3"/>'
    s += f'<rect x="{cx-28}" y="190" width="56" height="70" fill="#8A8F99" stroke="{INK}" stroke-width="3"/>'
    # Keller (Querschnitt)
    s += f'<rect x="{cx-120}" y="272" width="240" height="138" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>'
    # Ölkessel/Öltank
    s += (f'<g id="oil{k}"><rect x="{cx-56}" y="300" width="112" height="100" rx="16" fill="{GR}" stroke="{INK}" stroke-width="4"/>'
          f'<text x="{cx}" y="362" text-anchor="middle" font-family="JBM" font-weight="800" font-size="34" fill="#F2C230">ÖL</text>'
          f'<path class="fl{k}" d="M{cx+80} 400 q-22 -30 0 -62 q22 32 0 62 Z" fill="{ORA}" stroke="{INK}" stroke-width="3"/></g>')
    s += f'<path id="ox{k}" d="M{cx-70} 292 L{cx+70} 404 M{cx+70} 292 L{cx-70} 404" stroke="{RED}" stroke-width="14" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
    # Wärmetauscher (statt Kessel)
    s += (f'<g id="hx{k}" style="opacity:0"><rect x="{cx-44}" y="316" width="88" height="84" rx="10" fill="#FFFFFF" stroke="{HOT}" stroke-width="5"/>'
          f'<path d="M{cx-26} 340 h52 l-52 18 h52 l-52 18 h52" fill="none" stroke="{HOT}" stroke-width="5" stroke-linejoin="round"/></g>')
    # Abzweig zum Hauptrohr
    s += f'<path d="M{cx} 410 V470" stroke="#C9CCD3" stroke-width="22" stroke-linecap="round"/><path id="br{k}" d="M{cx} 470 V410" stroke="{HOT}" stroke-width="13" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
    return s + '</g>'
KWX = -1250
kw = (f'<g id="kw"><path d="M-1700 260 V40 M-1760 70 H-1640 M-1745 110 H-1655" stroke="{INK}" stroke-width="7" stroke-linecap="round" fill="none"/>'
      f'<path d="M-1700 60 Q-1560 110 -1450 100" stroke="{INK}" stroke-width="3" fill="none"/>'
      f'<rect x="-1400" y="-500" width="70" height="460" fill="#D9DCE3" stroke="{INK}" stroke-width="5"/>'
      f'<rect id="kwb" x="-1460" y="-40" width="420" height="300" fill="#E9EBF0" stroke="{INK}" stroke-width="5"/>'
      f'<text x="-1250" y="60" text-anchor="middle" font-family="JBM" font-weight="800" font-size="46" fill="{INK}">KRAFTWERK</text>'
      f'<g id="bolt" style="opacity:0"><path d="M-1560 -200 L-1610 -90 H-1575 L-1605 10 L-1520 -120 H-1555 L-1520 -200 Z" fill="#F2C230" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
      f'<text x="-1560" y="-230" text-anchor="middle" font-family="JBM" font-weight="800" font-size="40" fill="{INK}">STROM</text></g>'
      f'<g id="heat" style="opacity:0">' + "".join(f'<path class="hw" data-k="{k}" d="M{-1380+k*100} -70 q-22 -30 0 -60 q22 -30 0 -60" stroke="{HOT}" stroke-width="10" fill="none" stroke-linecap="round"/>' for k in range(4)) + '</g>'
      f'<rect x="-1010" y="40" width="140" height="220" rx="18" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>'
      f'<rect id="tankw" x="-1002" y="48" width="124" height="204" rx="12" fill="#7FB8E8"/>'
      f'<rect id="tankr" x="-1002" y="252" width="124" height="0" fill="{HOT}"/>'
      f'<text x="-940" y="22" text-anchor="middle" font-family="JBM" font-weight="800" font-size="34" fill="{INK}">WASSER</text>'
      f'<path d="M-940 260 V470" stroke="#C9CCD3" stroke-width="22" stroke-linecap="round"/><path id="tdown" d="M-940 262 V470" stroke="{HOT}" stroke-width="13" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></g>')
soil = (f'<rect x="-2400" y="262" width="4800" height="2600" fill="#EFE9DF"/>'
        + "".join(f'<circle cx="{-2300+(k*173)%4600}" cy="{300+(k*97)%420}" r="{3+k%4}" fill="#D9CFBF"/>' for k in range(90))
        + f'<rect x="-2400" y="244" width="4800" height="20" fill="#9AA0AA"/><path d="M-2400 262 H2400" stroke="{INK}" stroke-width="4"/>')
pipe = (f'<path d="M-940 470 H1100" stroke="#C9CCD3" stroke-width="30" stroke-linecap="round"/>'
        f'<path id="plan" d="M-940 470 H1100" stroke="{PUR}" stroke-width="8" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="0.012 0.012" stroke-dashoffset="0" style="opacity:0"/>'
        f'<defs><clipPath id="pclip"><rect id="pcr" x="-960" y="430" width="0" height="80"/></clipPath></defs>'
        f'<path d="M-940 470 H1100" stroke="{HOT}" stroke-width="18" stroke-linecap="round" clip-path="url(#pclip)"/>'
        f'<text id="plab" x="300" y="560" text-anchor="middle" font-family="JBM" font-weight="800" font-size="40" fill="{HOT}" style="opacity:0">ROHR UNTER DER STRASSE · HEISSES WASSER</text>')
drop = (f'<g id="drop" style="opacity:0"><circle r="46" fill="{HOT}" opacity="0.25"/><circle r="26" fill="{HOT}" stroke="#FFFFFF" stroke-width="6"/></g>')
scene = (
  '<defs><pattern id="mmp" width="50" height="50" patternUnits="userSpaceOnUse"><rect width="50" height="50" fill="#FCFCFD"/>'
  '<path d="M0 0.5H50M0.5 0V50" stroke="rgba(11,11,16,.09)" stroke-width="1"/>'
  + "".join(f'<path d="M0 {k*10+.5}H50M{k*10+.5} 0V50" stroke="rgba(11,11,16,.035)" stroke-width="1"/>' for k in range(1, 5)) + '</pattern></defs>'
  '<rect x="-2400" y="-1800" width="4800" height="3400" fill="url(#mmp)"/>'
  + soil + pipe + kw + "".join(house(k, x) for k, x in enumerate(HXS)) + drop
)
mapsvg = (f'<svg id="world" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">'
          f'<g id="camg"><g id="mapl">{other}'
          + path(GEO["de"], "#FFFFFF", INK, "ol", 'id="dep"') + path(GEO["dk"], "#FFFFFF", INK, "ol", 'id="dkp"')
          + f'</g><g id="scn" transform="translate({SX},{SY}) scale({1/ZS})" style="opacity:0">{scene}</g></g></svg>')
stage.append(mapsvg); stage.append('<div id="headbg"></div>')

# --- Labels an der Karte ---
def glab(x, y, inner, i, o, d=0, idd="", sfx="none"):
    ii = f' id="{idd}"' if idd else ""
    return (f'<div class="geo" data-x="{x:.1f}" data-y="{y:.1f}"><div class="el"{ii} {A(i, o, d)} data-sfx="{sfx}" style="left:0;top:0;transform-origin:0 0">'
            f'<div style="transform:translate(-50%,-50%)">{inner}</div></div></div>')
def maplab(t, col): return f'<span class="mono lab" style="color:{col};border-color:{col}">{t}</span>'
FLAG_DE = '<span class="flag v"><i style="background:#111"></i><i style="background:#D33A3A"></i><i style="background:#F2C230"></i></span>'
FLAG_DK = ('<span class="flag" style="position:relative;background:#C8102E"><i style="position:absolute;left:30%;top:0;width:13%;height:100%;background:#fff"></i>'
           '<i style="position:absolute;left:0;top:42%;width:100%;height:16%;background:#fff"></i></span>')
def hflame(w=84, col="#FFFFFF"):
    return (f'<svg viewBox="0 0 60 60" width="{w}" height="{w}"><path d="M6 28 L30 8 L54 28 V56 H6 Z" fill="{col}" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>'
            f'<path class="hfl" d="M30 52 q-11 -9 0 -22 q11 13 0 22 Z" fill="{ORA}" stroke="{INK}" stroke-width="2.4"/></svg>')
def hq(w=84):
    return (f'<svg viewBox="0 0 60 60" width="{w}" height="{w}"><path d="M6 28 L30 8 L54 28 V56 H6 Z" fill="#EFE7FD" stroke="{PURS}" stroke-width="3.4" stroke-linejoin="round"/>'
            f'<text x="30" y="50" text-anchor="middle" font-family="Unbounded" font-weight="700" font-size="24" fill="{PUR}">?</text></svg>')
geo = (glab(WX(10.2), WY(50.6), maplab("DEUTSCHLAND", GR), "p1", "p4", -0.6)
       + glab(WX(9.3), WY(56.9), maplab("DÄNEMARK", PURS), "p1", "p4", -0.6)
       + glab(WX(10.6), WY(52.4), f'<div id="hde">{hflame(110)}</div>', "p1", "p4", -0.6)
       + glab(WX(10.0), WY(55.9), f'<div id="hdk">{hq(110)}</div>', "p1", "p4", -0.6)
       + glab(WX(10.2), WY(50.6), maplab("DEUTSCHLAND", GR), "p13", "end", -0.1, "", "none")
       + glab(WX(9.3), WY(56.9), maplab("DÄNEMARK", PURS), "p13", "end", -0.1, "", "none")
       + glab(WX(13.2), WY(56.6), maplab("DÄNEMARK 1973: ÖL", GR), "p14@Dänemark", "p15", -0.1, "", "marker"))
DEH = [(7.2, 51.4), (8.6, 53.3), (13.4, 52.5), (11.5, 48.4), (9.2, 48.8), (12.4, 51.3), (10.0, 50.0), (6.9, 50.9), (10.0, 53.55)]
for k, (lo, la) in enumerate(DEH):
    geo += glab(WX(lo), WY(la), f'<div class="hdeg">{hflame(64)}</div>', "p13@jedes", "p15", -0.2 + k * 0.1, "", "plop")
stage.append(f'<div id="geol">{geo}</div>')

def chip_(txt, i, o, col=PURS, sfx="marker", y=1150, fs=30, d=0):
    return el(f'<div class="chip mono row" style="font-size:{fs}px;font-weight:800;gap:12px;padding:12px 22px;border-color:{col};color:{col};background:rgba(255,255,255,.97);white-space:nowrap">{txt}</div>', 80, y, A(i, o, d) + f' data-sfx="{sfx}"', 920, CENTER)
# p4: 1973 Ölkrise
Y73 = (f'<div class="col" style="gap:2px"><div class="huge num" style="font-size:170px;color:{INK}">1973</div>'
       f'<div class="mono" style="font-size:40px;font-weight:800;color:{RED};white-space:nowrap">ÖLKRISE: ÖL KNAPP UND TEUER</div></div>')
stage.append(el(Y73, 80, 200, A("p4@1973", "p5", -0.15) + ' data-sfx="glass"', 920, CENTER))
# p5: 90 %
P90 = (f'<div class="col" style="gap:2px"><div class="row" style="align-items:baseline"><div class="huge num" style="font-size:190px;color:{GR}">{cnt(90, "p5@90", 0, -0.1)}</div><div class="huge" style="font-size:100px;color:{GR}">%</div></div>'
       f'<div class="mono" style="font-size:34px;font-weight:800;color:{GR};white-space:nowrap">DER ENERGIE IN DÄNEMARK: ÖL</div></div>')
stage.append(el(P90, 80, 190, A("p5@90", "p6@davon", -0.25) + ' data-sfx="none"', 920, CENTER))
stage.append(chip_('✕ WEG VOM ÖL', "p6@weg", "p7", RED, "marker", 260, 46))
# p7: Gesetz 1979
LAW = (f'<div class="col" style="gap:8px"><div class="row" style="gap:20px;align-items:baseline"><div class="mono" style="font-size:40px;font-weight:800;color:{PURS}">GESETZ</div>'
       f'<div class="huge" style="font-size:130px;color:{PURS};letter-spacing:-3px">1979</div></div>'
       f'<div class="mono" style="font-size:32px;font-weight:800;color:{INK};white-space:nowrap">JEDE GEMEINDE PLANT DIE WÄRME</div></div>')
stage.append(card(LAW, 130, 170, 820, 300, "active", A("p7@1979", "p8", -0.15) + ' data-sfx="glass"'))
stage.append(el(f'<div class="stamp mono" style="font-size:60px;padding:14px 34px;color:{HOT};border-color:{HOT}">FERNWÄRME</div>', 80, 270, A("p8@Fernwärme", "p9", -0.1), 920, CENTER))
stage.append(chip_('ABWÄRME → HEISSES WASSER', "p10@Abwärme", "p11", HOT, "marker", 260, 42))
stage.append(chip_('✓ KEIN ÖL NÖTIG – DIE WÄRME IST SOWIESO DA', "p12@sowieso", "p13", TQD, "success", 260, 32))
# p14: Gas
GAS = (f'<div class="col" style="gap:2px"><div class="row" style="align-items:baseline;gap:6px"><div class="huge num" style="font-size:170px;color:{ORA}">{cnt(56, "p14@Hälfte", 0, -0.1)}</div><div class="huge" style="font-size:90px;color:{ORA}">%</div></div>'
       f'<div class="mono" style="font-size:32px;font-weight:800;color:{INK};white-space:nowrap">DER WOHNUNGEN: EIGENE GASHEIZUNG</div></div>')
stage.append(el(GAS, 80, 180, A("p14@Hälfte", "p15", -0.25) + ' data-sfx="none"', 920, CENTER))
stage.append(chip_('WIE VIELE HEIZEN MIT FERNWÄRME?', "p15", "p16", PURS, "marker", 260, 40))
# p16: Auflösung
def hic(col, w=46, stroke=INK):
    return (f'<svg viewBox="0 0 48 48" width="{w}" height="{w}"><path d="M6 22 L24 7 L42 22 V43 H6 Z" fill="{col}" stroke="{stroke}" stroke-width="3.2" stroke-linejoin="round"/>'
            f'<rect x="19" y="29" width="10" height="14" fill="#fff" stroke="{stroke}" stroke-width="2.4"/></svg>')
def rowN(rid, n, col, sz):
    return f'<div class="row" id="{rid}" style="gap:6px">' + "".join(f'<span class="rN" data-k="{k}" style="position:relative;display:inline-block;width:{sz}px;height:{sz}px">{hic("#E6E7EB", sz, "#9AA0AA")}<span class="fillc" style="position:absolute;left:0;top:0;height:{sz}px;overflow:hidden;width:0">{hic(col, sz)}</span></span>' for k in range(n)) + '</div>'
FIN_ = (f'<div class="col" style="gap:26px">'
        f'<div class="col" style="gap:6px"><div class="row" style="gap:14px">{FLAG_DK}<div class="mono" style="font-size:30px;font-weight:800;color:{PURS}">DÄNEMARK</div></div>'
        f'<div class="huge" style="font-size:84px;color:{PURS};letter-spacing:-2px;white-space:nowrap">FAST 2 VON 3</div>{rowN("rdk", 3, HOT, 120)}</div>'
        f'<div class="col" style="gap:6px"><div class="row" style="gap:14px">{FLAG_DE}<div class="mono" style="font-size:30px;font-weight:800;color:{GR}">DEUTSCHLAND</div></div>'
        f'<div class="huge" style="font-size:62px;color:{GR};letter-spacing:-1px;white-space:nowrap">NICHT MAL 1 VON 6</div>{rowN("rde", 6, HOT, 120)}</div>'
        f'<div class="mono" style="font-size:22px;font-weight:800;color:#5D616B">HEIZEN MIT FERNWÄRME</div></div>')
stage.append(card(FIN_, 60, 150, 960, 760, "active", A("p16", "end", -0.1) + ' data-sfx="glass"'))
# dezente Hinweise
stage.append(el('<div class="note mono">SZENE SCHEMATISCH</div>', 40, 1252, A("p4", "p5", 0.2) + ' data-sfx="none"'))
stage.append(el('<div class="note mono">ENERGIE 1973: ≈ 90 % ÖL (BOLIUS / ENERGISTYRELSEN)</div>', 40, 1252, A("p5", "p7", 0.2) + ' data-sfx="none"'))
stage.append(el('<div class="note mono">VARMEFORSYNINGSLOVEN 1979 · SZENE SCHEMATISCH</div>', 40, 1252, A("p7", "p9", 0.2) + ' data-sfx="none"'))
stage.append(el('<div class="note mono">SCHEMATISCH · KRAFT-WÄRME-KOPPLUNG</div>', 40, 1252, A("p9", "p13", 0.2) + ' data-sfx="none"'))
stage.append(el('<div class="note mono">QUELLE: BDEW, BEHEIZUNGSSTRUKTUR WOHNUNGSBESTAND 2025</div>', 40, 1252, A("p14", "p15", 0.2) + ' data-sfx="none"'))
stage.append(el('<div class="note mono">QUELLEN: ENERGISTYRELSEN (≈ 64 % DER HAUSHALTE) · BDEW 2025 (15,5 % DER WOHNUNGEN)</div>', 40, 1252, A("p16", "end", 0.2) + ' data-sfx="none"'))
CAMJS = json.dumps(cam)

SCENE_JS = r''' // ---- Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+o;
  const K=PAN.cam.map(k=>[TS(k[0],k[1]),k[2],k[3],k[4]]);
  const sm=u=>u*u*(3-2*u);
  let C=K[0]; if(t>=K[K.length-1][0]) C=K[K.length-1]; else if(t>K[0][0]) for(let i=0;i<K.length-1;i++){ const a=K[i],q=K[i+1]; if(t>=a[0]&&t<q[0]){ const u=sm((t-a[0])/Math.max(1e-6,q[0]-a[0]));
     const z=Math.exp(Math.log(a[3])+(Math.log(q[3])-Math.log(a[3]))*u);
     const w=(1/z-1/a[3])/((1/q[3]-1/a[3])||1e-9); const v=(Math.abs(q[3]-a[3])<1e-6)?u:cl(w,0,1);
     C=[t,a[1]+(q[1]-a[1])*v,a[2]+(q[2]-a[2])*v,z]; break; } }
  const fx=C[1], fy=C[2], z=C[3];
  const FX0=PAN.FX0, FY0=PAN.FY0;
  document.getElementById('camg').setAttribute('transform',`translate(${FX0},${FY0}) scale(${z}) translate(${-fx},${-fy})`);
  const pj=(x,y)=>[FX0+(x-fx)*z, FY0+(y-fy)*z];
  document.querySelectorAll('.ol').forEach(e=>e.setAttribute('stroke-width',(1.8/z).toFixed(4)));
  const sA=pr(z,7,12); const ML=document.getElementById('mapl');
  ML.style.opacity=(1-pr(z,20,8)); ML.style.display=z>30?'none':'';
  const SCN=document.getElementById('scn'); SCN.style.opacity=sA; SCN.style.display=sA<0.005?'none':'';
  const pulse=0.5+0.5*Math.sin(t*2*Math.PI/1.2);
  // Länderflächen
  const dkOn=pr(t,TS('p3@Dänemark',-0.2),0.4);
  document.getElementById('dkp').setAttribute('fill',`rgba(123,63,228,${(0.05+0.18*dkOn*(0.75+0.25*pulse)).toFixed(3)})`);
  const deOn=pr(t,-0.2,0.3)*(1-pr(t,TS('p3@Dänemark',-0.2),0.4))+pr(t,TS('p13',-0.2),0.4)*(1-pr(t,TS('p16',0),0.3));
  document.getElementById('dep').setAttribute('fill',`rgba(242,140,40,${(0.04+0.14*deOn).toFixed(3)})`);
  // Hook-Häuser
  const hd=document.getElementById('hde'); hd.style.transform=`scale(${(1+0.1*pr(t,TS('p2@Heizkessel',-0.1),0.2)*pulse).toFixed(3)})`;
  document.querySelectorAll('.hfl').forEach((f,i)=>{ const s=1+0.12*Math.sin(t*13+i); f.setAttribute('transform',`translate(30 52) scale(1 ${s.toFixed(3)}) translate(-30 -52)`); });
  document.getElementById('hdk').style.transform=`translateY(${(-8*pulse*dkOn).toFixed(1)}px) scale(${(1+0.12*dkOn*pulse).toFixed(3)})`;
  // Szene: Öl-Flammen flackern, Kreuze
  for(let k=0;k<5;k++){
    const fl=document.querySelector('.fl'+k); const s=1+0.15*Math.sin(t*14+k*1.7); const cx=PAN.HXS[k]+80;
    fl.setAttribute('transform',`translate(${cx} 400) scale(1 ${s.toFixed(3)}) translate(${-cx} -400)`);
    document.getElementById('ox'+k).setAttribute('stroke-dashoffset',(1-ease(pr(t,TS('p6@weg',-0.2)+k*0.12,0.22))).toFixed(3));
  }
  // Plan-Linie
  const pl=document.getElementById('plan'); const po=pr(t,TS('p7@planen',-0.5),0.3)*(1-pr(t,TS('p11@Rohre',-0.2),0.3));
  pl.style.opacity=po; pl.setAttribute('stroke-dashoffset',(-0.1*t).toFixed(3));
  pl.setAttribute('stroke-dasharray',`${(0.012).toFixed(3)} 0.012`);
  const plc=ease(pr(t,TS('p7@planen',-0.5),1.2)); pl.setAttribute('d',`M-940 470 H${(-940+2040*plc).toFixed(1)}`);
  // Kraftwerk: Strom + Hitze
  document.getElementById('bolt').style.opacity=pr(t,TS('p9@Strom',-0.15),0.15)*(0.75+0.25*Math.sin(t*20));
  const hot=pr(t,TS('p9@heiß',-0.2),0.35);
  document.getElementById('heat').style.opacity=hot*(1-pr(t,TS('p13',0),0.3));
  document.querySelectorAll('.hw').forEach(w=>{ const k=+w.dataset.k; const ph=((t*0.9+k*0.25)%1); w.setAttribute('transform',`translate(0 ${(-60*ph).toFixed(1)})`); w.setAttribute('opacity',(Math.sin(Math.PI*ph)).toFixed(2)); });
  document.getElementById('kwb').setAttribute('fill',`rgb(${Math.round(233+13*hot)},${Math.round(235-34*hot)},${Math.round(240-56*hot)})`);
  // Tank: Wasser wird heiß
  const tf=ease(pr(t,TS('p10@erwärmt',-0.1),0.9)); const tr=document.getElementById('tankr'); tr.setAttribute('height',(204*tf).toFixed(1)); tr.setAttribute('y',(252-204*tf).toFixed(1));
  document.getElementById('tdown').setAttribute('stroke-dashoffset',(1-ease(pr(t,TS('p11',-0.3),0.35))).toFixed(3));
  // Rohr füllt sich, Tropfen (Hauptdarsteller) fährt mit
  const t0=TS('p11@Rohre',-0.25), t1=TS('p11@Häuser',0.35); const u=sm(pr(t,t0,t1-t0)); const front=-960+2080*u;
  document.getElementById('pcr').setAttribute('width',(front+960).toFixed(1));
  const dr=document.getElementById('drop'); const dvis=pr(t,TS('p11',-0.3),0.2)*(1-pr(t,t1+0.1,0.3));
  let dx=-940, dy=262+208*ease(pr(t,TS('p11',-0.3),0.35)); if(t>t0){ dx=Math.min(1080,front); dy=470; }
  dr.style.opacity=dvis; dr.setAttribute('transform',`translate(${dx.toFixed(1)},${(dy+4*Math.sin(t*12)).toFixed(1)}) scale(${(1+0.08*pulse).toFixed(3)})`);
  document.getElementById('plab').style.opacity=pr(t,TS('p11@Rohre',0),0.25)*(1-pr(t,TS('p12',0),0.3));
  PAN.HXS.forEach((cx,k)=>{ const tk=t0+(t1-t0)*0; const reach=front>=cx-10?1:0; const tr_=t>=t0?reach:0;
    const r=pr(front,cx-10,120)*(t>=t0?1:0);
    document.getElementById('br'+k).setAttribute('stroke-dashoffset',(1-r).toFixed(3));
    document.getElementById('oil'+k).style.opacity=1-r; document.getElementById('ox'+k).style.opacity=1-r;
    document.getElementById('hx'+k).style.opacity=r;
    document.querySelectorAll('.win'+k).forEach(w=>w.setAttribute('fill',r>0?`rgb(${Math.round(221+34*r)},${Math.round(226-16*r)},${Math.round(234-110*r)})`:'#DDE2EA'));
  });
  // Auflösung: Häuserreihen füllen sich
  for(const [rid,v,a,sz] of [['rdk',3*0.64,'p16@Dänemark',120],['rde',6*0.155,'p16@Deutschland',120]]){
    const f=v*ease(pr(t,TS(a,-0.1),0.9));
    document.querySelectorAll('#'+rid+' .rN').forEach(r=>{ const k=+r.dataset.k; const w=cl(f-k,0,1); r.querySelector('.fillc').style.width=(sz*w).toFixed(1)+'px'; });
  }
  // Labels an der Karte
  document.getElementById('geol').style.opacity=(1-pr(z,3.2,2.5))*(1-pr(t,END,0.3));
  for(const gg of document.querySelectorAll('.geo')){ const [sx,sy]=pj(+gg.dataset.x,+gg.dataset.y); gg.style.left=sx+'px'; gg.style.top=sy+'px'; }
  document.getElementById('world').style.opacity=1-pr(t,END,0.35);
  const RB=document.getElementById('robot'); RB.style.left=(t>=END?40:740)+'px'; RB.style.top=(t>=END?790:820)+'px';
  document.getElementById('headbg').style.opacity=1-pr(t,TS('p4',-0.15),0.3);
 }
'''
# ---- End card (identisch zum Template) ----
logo = open("../brand/out/missionwissen-logo-transparent-dunkel.svg").read()
logo = re.sub(r'width="[\d.]+" height="[\d.]+"', 'width="820" height="253"', logo, count=1)
endcard = f'<div class="el" {A("end",None,0.1)} style="left:130px;top:470px">{logo}</div>' + f'<div class="el" {A("end",None,0.5)} style="left:0;width:1080px;top:790px;display:flex;justify-content:center"><div class="row" style="gap:28px"><div class="follow">+&nbsp;Folgen</div><div class="follow">🔖&nbsp;Speichern</div></div></div>' + f'<div class="el" {A("end",None,0.7)} style="left:0;width:1080px;top:935px;text-align:center"><div class="mono small grey">JEDEN TAG EIN BISSCHEN SCHLAUER</div></div>'
robots = "".join(f'<div class="pose" data-pose="{n}">{robot_svg("r"+n[:2]+"-", **k)}</div>' for n, k in POSES.items())
mono = '<svg width="72" height="72" viewBox="0 0 80 80" fill="none"><g stroke="#0B0B10" stroke-width="6" stroke-linecap="round"><path d="M20 32 V24 a10 10 0 0 1 20 0 V32 M40 24 a10 10 0 0 1 20 0 V32"/><path d="M20 48 V56 a10 10 0 0 0 20 0 V48 M40 56 a10 10 0 0 0 20 0 V48"/></g><circle cx="40" cy="40" r="3.2" fill="#7B3FE4"/></svg>'

html = f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>
@font-face{{font-family:Unbounded;src:url("file://{GF}/unbounded/Unbounded[wght].ttf");font-weight:200 900}}
@font-face{{font-family:Inter;src:url("file://{GF}/inter/Inter[opsz,wght].ttf");font-weight:100 900}}
@font-face{{font-family:JBM;src:url("file://{GF}/jetbrainsmono/JetBrainsMono[wght].ttf");font-weight:100 800}}
*{{box-sizing:border-box}}
body{{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;color:#0B0B10}}
#v{{position:relative;width:1080px;height:1920px;overflow:hidden;
background:linear-gradient(rgba(11,11,16,.04) 1px,transparent 1px) 0 0/48px 48px,linear-gradient(90deg,rgba(11,11,16,.04) 1px,transparent 1px) 0 0/48px 48px,linear-gradient(#FFFFFF 40%,#F4F4F6)}}
.mono{{font-family:JBM,monospace;font-weight:500;letter-spacing:.02em}}
.small{{font-size:24px}} .grey{{color:#8A8F99}}
#chap{{position:absolute;left:80px;top:136px;font-size:26px;color:#8A8F99}}
#prog{{position:absolute;left:420px;top:146px;display:flex;gap:10px}}
#prog div{{width:56px;height:6px;border-radius:3px;background:#DDE0E6}}
#prog div.on{{background:#0B0B10}}
#wm{{position:absolute;left:924px;top:112px;opacity:.35}}
#head{{position:absolute;left:80px;top:230px;width:920px;font-family:Unbounded;font-weight:600;font-size:66px;line-height:1.12;letter-spacing:-1.5px}}
.card{{position:absolute;background:rgba(255,255,255,.72);backdrop-filter:blur(16px);border:1px solid rgba(26,31,51,.10);border-radius:22px;
box-shadow:0 8px 18px rgba(26,31,51,.10),0 1.5px 2.5px rgba(26,31,51,.12),inset 0 1.5px 0 rgba(255,255,255,.95);padding:32px}}
.card.active{{border:2px solid #7B3FE4;box-shadow:0 0 24px rgba(123,63,228,.25),0 8px 18px rgba(26,31,51,.10)}}
.card.activeTQ{{border:2px solid #19C6B4;box-shadow:0 0 24px rgba(25,198,180,.3),0 8px 18px rgba(26,31,51,.10)}}
.el{{position:absolute}}
.row{{display:flex;align-items:center}} .col{{display:flex;flex-direction:column;align-items:center}}
.rowtitle{{font-family:Unbounded;font-weight:600;font-size:40px;margin-bottom:8px}}
.rline{{display:flex;justify-content:space-between;padding:18px 24px;border-radius:12px}}
.chip{{font-size:24px;border:2px solid #0B0B10;border-radius:10px;padding:12px 18px;background:rgba(255,255,255,.75)}}
.chip.tq{{border-color:#19C6B4;background:rgba(25,198,180,.12)}} .chip.pu{{border-color:#7B3FE4;background:rgba(123,63,228,.10)}}
.bignum{{font-family:Unbounded;font-weight:600;font-size:110px;letter-spacing:-3px;line-height:1.05}}
.huge{{font-family:Unbounded;font-weight:600;font-size:200px;letter-spacing:-6px;line-height:1}}
.stamp{{font-size:30px;font-weight:700;color:#E5484D;border:3px solid #E5484D;border-radius:12px;padding:12px 22px;transform:rotate(-6deg);background:rgba(255,255,255,.85)}}
.qbig{{position:absolute;font-family:Unbounded;font-weight:600;font-size:220px;color:#7B3FE4}}
.okc{{width:84px;height:84px;flex:none;border-radius:50%;background:#19C6B4;color:#fff;font-size:48px;font-weight:700;display:flex;align-items:center;justify-content:center;box-shadow:0 0 24px rgba(25,198,180,.45)}}
.cbox{{width:64px;height:64px;flex:none;border-radius:12px;border:3px solid #8A8F99;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:700;color:#fff}}
.cbox.on{{background:#8A8F99}} .cbox.tq{{background:#19C6B4;border-color:#19C6B4;box-shadow:0 0 20px rgba(25,198,180,.45)}}
.mm{{border-radius:22px;border:1px solid rgba(26,31,51,.10);box-shadow:0 8px 18px rgba(26,31,51,.08),inset 0 1.5px 0 rgba(255,255,255,.95);overflow:hidden;
background:linear-gradient(rgba(11,11,16,.09) 1px,transparent 1px) 0 0/50px 50px,linear-gradient(90deg,rgba(11,11,16,.09) 1px,transparent 1px) 0 0/50px 50px,
linear-gradient(rgba(11,11,16,.035) 1px,transparent 1px) 0 0/10px 10px,linear-gradient(90deg,rgba(11,11,16,.035) 1px,transparent 1px) 0 0/10px 10px,#FCFCFD}}
.mk{{display:flex;align-items:center;gap:12px;font-size:22px;white-space:nowrap}} .mkbox{{width:20px;height:20px;border:2.4px solid;display:inline-block}}
.follow{{font-family:Unbounded;font-weight:600;font-size:48px;color:#fff;background:#7B3FE4;border-radius:999px;padding:24px 56px;box-shadow:0 0 30px rgba(123,63,228,.4),0 8px 18px rgba(26,31,51,.15)}}
#robot{{position:absolute;z-index:5;left:40px;top:790px;width:357px;height:500px}}
#robot .pose{{position:absolute;inset:0}} #robot svg{{width:357px;height:500px}}
.eyes{{transform-box:fill-box;transform-origin:center}}
.dot{{width:20px;height:20px;border-radius:50%;background:#7B3FE4;border:3px solid #fff;box-shadow:0 0 12px rgba(123,63,228,.55),0 2px 4px rgba(26,31,51,.25)}}
.pin{{width:22px;height:22px;flex:none;border-radius:50%;border:4px solid #fff;box-shadow:0 0 0 2px rgba(26,31,51,.15),0 2px 6px rgba(26,31,51,.3)}}
.ipin{{width:52px;height:52px;flex:none;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 8px rgba(26,31,51,.25)}}
.lab{{font-size:22px;font-weight:700;background:rgba(255,255,255,.92);border:2px solid;border-radius:8px;padding:4px 10px}}
#tip{{width:0;height:0}} .tipdot{{position:absolute;left:-12px;top:-12px;width:24px;height:24px;border-radius:50%;background:#7B3FE4;border:4px solid #fff;box-shadow:0 0 18px rgba(123,63,228,.8)}}
.tipring{{position:absolute;left:-26px;top:-26px;width:52px;height:52px;border-radius:50%;border:3px solid #7B3FE4}}
#cap{{position:absolute;left:0;width:1080px;top:1300px;display:flex;justify-content:center}}
#pill{{background:rgba(11,11,16,.88);border-radius:16px;padding:14px 24px;font-weight:700;font-size:50px;color:#fff;max-width:920px;text-align:center;line-height:1.2}}
#pill span{{opacity:.45}} #pill span.on{{opacity:1}} #pill span.kw{{color:#B79BFF}} #pill span.kw2{{color:#19C6B4}}
.xx{{position:absolute;left:62px;top:-18px;font-size:66px;color:#E5484D;font-weight:800}}
.spr{{position:absolute;width:5px;height:104px;background:#2B2D35;border-radius:3px;transform:rotate(22deg);transform-origin:bottom}}
.spr2{{position:absolute;left:-60px;top:-3px;width:120px;height:5px;background:#2B2D35;border-radius:3px}}
.spr2::after{{content:"";position:absolute;right:-14px;top:-5px;border-left:16px solid #2B2D35;border-top:7px solid transparent;border-bottom:7px solid transparent}}
.hbar{{position:relative;width:790px;height:30px;border-radius:15px;background:#F0F1F4;overflow:hidden}}
.gbar2{{height:100%;border-radius:15px;transform-origin:left}}
.hlab{{position:absolute;right:14px;top:3px;font-size:18px;font-weight:700;color:#5D616B}}
.star{{position:absolute;border-radius:50%;background:#fff;opacity:0}}
.fdot{{position:absolute;left:-9px;top:-9px;width:18px;height:18px;border-radius:50%;background:#B79BFF;border:3px solid #fff;box-shadow:0 1px 4px rgba(26,31,51,.3)}}
.f1,.f2{{transform-box:fill-box;transform-origin:50% 100%}}
#tod::before{{content:"";display:inline-block;width:12px;height:12px;border-radius:50%;background:#7B3FE4;margin-right:10px;vertical-align:1px}}
.card{{background:rgba(255,255,255,.95)}}
.geo{{width:0;height:0}}
#chap,#prog{{display:none}}
#persp{{position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:1150px;perspective-origin:540px 640px;overflow:hidden;background:linear-gradient(#ECEEF8,#FFFFFF 55%)}}
#plane{{position:absolute;transform-style:preserve-3d;transform-origin:50% 50%;
background:linear-gradient(rgba(11,11,16,.09) 1px,transparent 1px) 0 0/50px 50px,linear-gradient(90deg,rgba(11,11,16,.09) 1px,transparent 1px) 0 0/50px 50px,
linear-gradient(rgba(11,11,16,.035) 1px,transparent 1px) 0 0/10px 10px,linear-gradient(90deg,rgba(11,11,16,.035) 1px,transparent 1px) 0 0/10px 10px,#FCFCFD}}
.pop{{position:absolute;left:0;top:0;transform-origin:50% 100%;transform-style:preserve-3d}}
.orb{{width:100%;height:100%;border-radius:50%;background:radial-gradient(circle,#FFFFFF 0 22%,#19C6B4 45%,rgba(25,198,180,0) 72%)}}
#headbg{{position:absolute;left:0;top:0;width:1080px;height:560px;background:linear-gradient(rgba(255,255,255,.97) 60%,rgba(255,255,255,0))}}
#head{{top:200px;z-index:3}}
.geo{{position:absolute;width:0;height:0}}
.lab{{font-size:26px;font-weight:800;background:rgba(255,255,255,.94);border:2.5px solid;border-radius:8px;padding:5px 12px;white-space:nowrap}}
.flag{{display:inline-flex;width:54px;height:36px;border-radius:5px;overflow:hidden;box-shadow:0 0 0 2px rgba(26,31,51,.25);vertical-align:middle}} .flag i{{flex:1}}
.flag.v{{flex-direction:column}}
.col .flag{{width:96px;height:64px;margin-bottom:6px}}
.num{{font-size:150px;letter-spacing:-6px;white-space:nowrap;text-shadow:0 0 18px #fff,0 0 8px #fff}} .pc{{font-size:76px;letter-spacing:0;margin-left:6px}}
#y30{{text-shadow:0 0 18px #fff,0 0 8px #fff}}
.hero{{position:absolute;left:0;top:0;transform-origin:50% 100%;z-index:2}}
.grid{{display:grid;grid-template-columns:repeat(10,38px);gap:8px;margin-top:10px}} .grid i{{width:38px;height:38px;border-radius:50%;background:#E6E7EB;display:block}}
#headbg{{height:470px}}
.note{{font-size:16px;color:#8A8F99;background:rgba(255,255,255,.9);border:1.5px solid #C9CCD3;border-radius:8px;padding:5px 9px;white-space:nowrap}}
</style></head><body><div id="v">
<div id="chap" class="mono"></div><div id="prog">{"".join("<div></div>" for _ in CH)}</div><div id="wm">{mono}</div>
<div id="head"></div>
{"".join(stage)}
{endcard}
<div id="robot">{robots}</div>
<div id="cap"><div id="pill"></div></div>
</div>
<script>
const PAN={json.dumps(dict(cam=cam,FX0=FX0,FY0=FY0,hero=hero_kf,HXS=HXS), ensure_ascii=False)};
const BEATS={json.dumps(beats, ensure_ascii=False)};
const S={json.dumps(S, ensure_ascii=False)}; const CH={json.dumps(CH, ensure_ascii=False)}; const END={END:.3f}; const AUD={AUD:.3f};
const cl=(x,a,b)=>Math.max(a,Math.min(b,x)); const ease=p=>1-Math.pow(1-p,3); const pr=(t,t0,d)=>cl((t-t0)/d,0,1);
const els=[...document.querySelectorAll('[data-in]')];
function beatAt(t){{let b=BEATS[0];for(const x of BEATS) if(t>=x.s) b=x; return b;}}
window.render=function(t){{
 const end=t>=END; const b=beatAt(t);
 document.getElementById('chap').textContent=CH[b.ch];
 [...document.querySelectorAll('#prog div')].forEach((d,i)=>d.className=i<=b.ch?'on':'');
 const top=cl(1-pr(t,END,.3),0,1); ['chap','prog','head'].forEach(id=>document.getElementById(id).style.opacity=top);
 let hs=b.s; for(let i=BEATS.indexOf(b);i>0&&BEATS[i-1].head===b.head;i--) hs=BEATS[i-1].s;
 const H=document.getElementById('head'); H.innerHTML=b.head; H.style.fontSize='64px'; if(BEATS.indexOf(b)===0) hs=-1; const hp=ease(pr(t,hs,.3));
 const g=Math.round(181+(11-181)*hp), g2=Math.round(184+(11-184)*hp), g3=Math.round(192+(16-192)*hp); H.style.color=`rgb(${{g}},${{g2}},${{g3}})`;
 // elements
 for(const e of els){{
  const tin=(S[e.dataset.in]??(console.log('missing '+e.dataset.in),0))+(+e.dataset.d||0); const tout=e.dataset.out?S[e.dataset.out]:1e9;
  const pi=ease(pr(t,tin,.35)), po=pr(t,tout,.2);
  e.style.opacity=pi*(1-po); e.style.transform=`translateY(${{16*(1-pi)}}px)`;
 }}
 // counters
 for(const c of document.querySelectorAll('.count')){{const t0=(S[c.dataset.cin]??0)+(+c.dataset.cd||0); const dd=+c.dataset.dec||0; const v=+c.dataset.count*ease(pr(t,t0,0.8)); c.textContent=v.toFixed(dd).replace('.',',');}}
 // sketches
 for(const sk of document.querySelectorAll('.sketch')){{const t0=(S[sk.dataset.sin]??0)+(+sk.dataset.sd||0); const p=ease(pr(t,t0,+sk.dataset.sdur||1.5)); sk.querySelectorAll('.ink').forEach(e=>e.style.strokeDashoffset=1-p); sk.querySelectorAll('.mesh').forEach(e=>e.style.opacity=pr(t,t0+(+sk.dataset.sdur||1.5)*0.6,0.6));}}
/*SCENEJS*/
 // robot
 let pose=b.pose; if(end) pose='winkt';
 const R=document.getElementById('robot');
 let rop=0; if(pose&&!end){{const prevHad=BEATS.indexOf(b)>0&&BEATS[BEATS.indexOf(b)-1].pose; rop=(prevHad||BEATS.indexOf(b)===0)?1:ease(pr(t,b.s,.3)); const nb=BEATS[BEATS.indexOf(b)+1]; if(nb&&!nb.pose) rop*=1-pr(t,nb.s-0.2,.2); if(!nb) rop*=1-pr(t,END-0.2,.2);}}
 if(end){{rop=ease(pr(t,END+0.3,.35));}}
 R.style.opacity=rop; R.style.transform=`translateY(${{6*Math.sin(t*2*Math.PI/2.4)}}px)`+(end?' translate(321px,90px) scale(0.62)':'');
 let prevPose=null; const bi=BEATS.indexOf(b); if(bi>0) prevPose=BEATS[bi-1].pose; const pf=BEATS.indexOf(b)===0?1:pr(t,b.s,.15);
 for(const p of R.querySelectorAll('.pose')){{const n=p.dataset.pose; p.style.opacity=end?(n==='winkt'?1:0):(n===pose?pf:(n===prevPose&&prevPose!==pose?1-pf:0)); if(pose===prevPose&&n===pose) p.style.opacity=1;}}
 const bl=((t+1.5)%3.7); const sy=bl<0.12?0.2:1; R.querySelectorAll('.eyes').forEach(e=>e.style.transform=`scaleY(${{sy}})`);
 R.querySelectorAll('.pulse').forEach(e=>e.setAttribute('opacity',0.3+0.1*Math.sin(t*2*Math.PI/1.8)));
 // captions
 const P=document.getElementById('pill'); const W=b.words; let wi=0; W.forEach((w,i)=>{{if(t>=w[1]) wi=i;}});
 const cid=W[wi][3]; P.innerHTML=W.map((w,i)=>[w,i]).filter(x=>x[0][3]===cid).map(([w,i])=>`<span class="${{i<=wi?'on':''}} ${{w[2]?(b.ch%2?'kw2':'kw'):''}}">${{w[0]}}</span>`).join(' ');
 document.getElementById('cap').style.opacity=t<AUD+0.3?1:1-pr(t,AUD+0.3,.3);
}};
render(0);
</script></body></html>'''
html = html.replace('/*SCENEJS*/', SCENE_JS)
open("video.html", "w").write(html)
json.dump(dict(total=TOTAL, end=END, beats=[(b["id"], b["s"], b["e"]) for b in beats]), open("timing.json", "w"))
print("total", round(TOTAL, 2))
