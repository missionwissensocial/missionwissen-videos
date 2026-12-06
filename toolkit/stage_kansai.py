# ================= Bühne "Kansai" (durchgehender Querschnitt mit SVG-Kamera + Karten-Maßstabswechsel) =================
# Hauptdarsteller: die Flughafen-Insel. Querschnitt SCHEMATISCH (Maßstab 10 Einheiten = 1 m, Höhen überhöht).
# Welt: Meeresspiegel y=300, Meeresboden y=480, Schlamm bis y=700, tiefe Schichten bis ~1700.
# Insel lokal (s=0): Oberkante y=123, Unterkante y=480; Breite oben 200..800, unten -40..1040. Senkung s (Einheiten) per JS.
import json
CENTER = "display:flex;justify-content:center"
geo = json.load(open("geo.json"))
SL, SB, MB = 300, 480, 700
G = []
G.append('''<defs>
<linearGradient id="watg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE6F4"/><stop offset="1" stop-color="#8FC9E2"/></linearGradient>
<linearGradient id="mudg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A08D74"/><stop offset="1" stop-color="#8A775F"/></linearGradient>
<pattern id="fillp" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#E6D6B4"/><circle cx="5" cy="6" r="2.2" fill="#C9B58E"/><circle cx="15" cy="15" r="2.8" fill="#BFA982"/><circle cx="17" cy="4" r="1.4" fill="#CDBB96"/></pattern>
<pattern id="stonep" width="30" height="24" patternUnits="userSpaceOnUse"><rect width="30" height="24" fill="#B9AE9C"/><path d="M2 8 q6 -6 12 0 q-6 6 -12 0Z M16 18 q6 -6 12 0 q-6 6 -12 0Z" fill="#A39784" stroke="#8D826F" stroke-width="1"/></pattern>
<clipPath id="fillclip"><rect id="fillrect" x="-400" y="480" width="1800" height="2000"/></clipPath>
<clipPath id="xsclip"><rect x="-3000" y="-3000" width="8000" height="8000"/></clipPath>
</defs>''')
# Wasser (Meer) – Oberfläche als Wellenpfad
G.append(f'<path id="water" d="" fill="url(#watg)" stroke="none"/>')
G.append(f'<path id="wavel" d="" fill="none" stroke="#4FA3C7" stroke-width="2.5"/>')
# tiefe Schichten (Bänder) + Schlamm – Pfade werden per JS gesetzt (Kompression unter der Insel)
for k in range(10):
    col = "#B7A486" if k % 2 == 0 else "#D9CBA6"
    G.append(f'<path class="deep" data-k="{k}" d="" fill="{col}" stroke="#7E6E58" stroke-width="1.2"/>')
G.append('<path id="mud" d="" fill="url(#mudg)" stroke="#5E4F3C" stroke-width="2"/>')
# Wassertropfen im Schlamm (relative Position: x, f = Anteil der Schlammdicke)
import random
random.seed(4)
drops = [(random.uniform(-150, 1150), random.uniform(.12, .9), random.choice([-1, 1])) for _ in range(46)]
G.append('<g id="drops">' + "".join(f'<circle class="drop" r="7" fill="#5FC3EA" stroke="#fff" stroke-width="1.5" opacity="0"/>' for _ in drops) + '</g>')
ddrops = [(random.uniform(-200, 1200), random.uniform(760, 1650)) for _ in range(30)]
G.append('<g id="ddrops">' + "".join(f'<circle class="ddrop" r="11" fill="#5FC3EA" stroke="#fff" stroke-width="1.2" opacity="0"/>' for _ in ddrops) + '</g>')
# Ursprungs-Linien (welt-fest)
G.append(f'<line id="origtop" x1="120" y1="123" x2="880" y2="123" stroke="#7B3FE4" stroke-width="3" stroke-dasharray="10 8" opacity="0"/>')
G.append(f'<line id="sollline" x1="120" y1="260" x2="880" y2="260" stroke="#19C6B4" stroke-width="3" stroke-dasharray="10 8" opacity="0"/>')
# Insel (lokal, wird um s nach unten verschoben)
isl = ('<g id="isl"><g clip-path="url(#fillclip)">'
       '<path d="M200 123 L800 123 L1040 480 L-40 480 Z" fill="url(#fillp)" stroke="#6B5B44" stroke-width="2.5"/>'
       '<path d="M60 270 L940 270 L1040 480 L-40 480 Z" fill="url(#stonep)" opacity=".9"/>'
       '<path id="band" d="M200 123 L800 123 L891.6 260 L108.4 260 Z" fill="#19C6B4" opacity="0"/>'
       '<path d="M200 123 L800 123 L1040 480 L-40 480 Z" fill="none" stroke="#5B4C38" stroke-width="2.5"/></g>'
       '<g id="topstuff">'
       # Mauern links/rechts
       '<rect id="wallR" x="790" y="111" width="14" height="12" fill="#9AA1AE" stroke="#2B2D35" stroke-width="2"/>'
       '<rect id="wallL" x="196" y="111" width="14" height="12" fill="#9AA1AE" stroke="#2B2D35" stroke-width="2"/>'
       # Landebahn
       '<rect x="214" y="119" width="250" height="5" fill="#4A4D57"/>' + "".join(f'<rect x="{224+k*26}" y="120.6" width="12" height="1.6" fill="#fff"/>' for k in range(9)) +
       # Flugzeug
       '<g id="plane" transform="translate(300 112)"><path d="M-34 0 Q-36 -6 -26 -7 L26 -7 Q36 -6 38 -1 Q36 3 26 3 L-30 3 Z" fill="#fff" stroke="#2B2D35" stroke-width="1.6"/>'
       '<path d="M-30 -6 L-38 -18 L-30 -18 L-20 -7 Z" fill="#7B3FE4" stroke="#2B2D35" stroke-width="1.4"/><path d="M-4 -2 L8 10 L14 10 L8 -2 Z" fill="#E6E8EE" stroke="#2B2D35" stroke-width="1.4"/>'
       '<path d="M24 -5 l6 0 l2 3" fill="none" stroke="#2B2D35" stroke-width="1.2"/></g>'
       # Haus (4 Stockwerke) – Höhe 137
       '<g id="house" opacity="0">' + "".join(
           f'<g class="floor" data-k="{k}"><rect x="694" y="{123-34.25*(k+1):.2f}" width="62" height="34.25" fill="#fff" stroke="#2B2D35" stroke-width="2"/>'
           f'<rect x="704" y="{123-34.25*(k+1)+9:.2f}" width="14" height="14" fill="#BFE6F4" stroke="#2B2D35" stroke-width="1.5"/><rect x="732" y="{123-34.25*(k+1)+9:.2f}" width="14" height="14" fill="#BFE6F4" stroke="#2B2D35" stroke-width="1.5"/></g>'
           for k in range(4)) + '</g>'
       # Terminal: Fundamente, Säulen, Körper
       '<g id="footR"><rect x="611" y="123" width="22" height="7" fill="#8D93A0" stroke="#2B2D35" stroke-width="1.5"/></g>'
       '<g id="term">'
       '<rect id="plate" x="611" y="120" width="22" height="0" fill="#5D6B85" stroke="#2B2D35" stroke-width="1.2"/>'
       + "".join(f'<rect class="col" x="{x}" y="96" width="8" height="27" fill="#D5D9E2" stroke="#2B2D35" stroke-width="1.5"/>' for x in (486, 520, 554, 588, 618)) +
       '<rect x="476" y="86" width="160" height="10" fill="#C2C7D2" stroke="#2B2D35" stroke-width="1.8"/>'
       '<path d="M480 86 L480 66 Q518 52 556 62 Q594 52 632 66 L632 86 Z" fill="#EEF0F5" stroke="#2B2D35" stroke-width="1.8"/>'
       '<path d="M490 72 H622" stroke="#7FB2D9" stroke-width="5"/>'
       '</g>'
       '<g id="jack" opacity="0"><rect x="602" y="0" width="40" height="0" fill="#E5484D" stroke="#2B2D35" stroke-width="1.4"/></g>'
       '</g></g>')
G.append(isl)
G.append(f'<path id="ghost" d="M200 123 L800 123 L1040 480 L-40 480 Z" fill="none" stroke="#7B3FE4" stroke-width="2.5" stroke-dasharray="8 7" opacity="0"/>')
G.append('<path id="gband" d="M200 123 L800 123 L891.6 260 L108.4 260 Z" fill="#19C6B4" opacity="0"/>')
# Gewichtspfeile (lokal mit Insel)
G.append('<g id="warr" opacity="0">' + "".join(f'<g transform="translate({x} 0)"><path d="M0 0 V46" stroke="#7B3FE4" stroke-width="12" stroke-linecap="round"/><path d="M-20 38 L0 66 L20 38 Z" fill="#7B3FE4"/></g>' for x in (330, 500, 670)) + '</g>')
# Maß-Pfeil (Senkung)
G.append('<g id="dim" opacity="0"><line id="dimline" x1="860" y1="123" x2="860" y2="260" stroke="#7B3FE4" stroke-width="4"/><path id="dimhead" d="" fill="#7B3FE4"/></g>')
# Schiff (schüttet)
G.append('<g id="ship" opacity="0"><path d="M-90 0 L90 0 L70 30 L-70 30 Z" fill="#5D616B" stroke="#2B2D35" stroke-width="2.5"/><rect x="-60" y="-26" width="70" height="26" fill="#E6D6B4" stroke="#2B2D35" stroke-width="2"/><rect x="30" y="-40" width="34" height="40" fill="#fff" stroke="#2B2D35" stroke-width="2"/><rect x="38" y="-32" width="18" height="10" fill="#BFE6F4"/></g>')
G.append('<g id="grains">' + "".join(f'<circle class="grain" r="{3+k%3}" fill="#C9B58E" stroke="#6B5B44" stroke-width="1" opacity="0"/>' for k in range(30)) + '</g>')
# Sturmwelle
G.append('<path id="bigwave" d="" fill="#BFE6F4" stroke="none" opacity="0"/><path id="bigwavel" d="" fill="none" stroke="#4FA3C7" stroke-width="2.5" opacity="0"/>')
G.append('<g id="spray">' + "".join(f'<circle class="spx" r="{3+k%3}" fill="#BFE6F4" stroke="#4FA3C7" stroke-width="1" opacity="0"/>' for k in range(14)) + '</g>')
xs = f'<g id="xs">{"".join(G)}</g>'

# ---- Karte (eigene Ebene) ----
I = geo["isl"]
mp = (f'<g id="mapg"><rect x="-2000" y="-2000" width="5000" height="5000" fill="#DCEFF7"/>'
      f'<path d="{geo["land"]}" fill="#F7F2E6" stroke="#2B2D35" stroke-width="1.6" vector-effect="non-scaling-stroke"/>'
      f'<g id="misl" transform="translate({I["x"]:.2f} {I["y"]:.2f}) rotate(-30)"><rect x="{-I["L"]*0.75:.3f}" y="{-I["W"]*0.75:.3f}" width="{I["L"]*1.5:.3f}" height="{I["W"]*1.5:.3f}" fill="#7B3FE4" stroke="#fff" stroke-width="1.5" vector-effect="non-scaling-stroke"/></g>'
      f'<circle id="mring" cx="{I["x"]:.2f}" cy="{I["y"]:.2f}" r="1" fill="none" stroke="#7B3FE4" stroke-width="3" vector-effect="non-scaling-stroke" opacity="0"/>'
      f'<circle id="osk" cx="{geo["osaka"]["x"]:.2f}" cy="{geo["osaka"]["y"]:.2f}" r="1" fill="#2B2D35"/>'
      f'<text id="osaka" x="{geo["osaka"]["x"]:.2f}" y="{geo["osaka"]["y"]:.2f}" font-family="JBM" font-weight="800" fill="#2B2D35">OSAKA</text>'
      f'<text id="japan" x="560" y="430" font-family="Unbounded" font-weight="600" font-size="46" fill="#2B2D35" opacity=".85">JAPAN</text>'
      f'<text id="kix" x="{I["x"]:.2f}" y="{I["y"]:.2f}" font-family="JBM" font-weight="800" fill="#7B3FE4" text-anchor="end">KANSAI</text></g>')

world = (f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0"><g id="camg">{xs}</g></svg>'
         f'<svg id="msvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0;opacity:0"><g id="mcam">{mp}</g></svg>')
stage.append(mm(world, 40, 440, 1000, 800, A("k1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
def big(inner, i, o, d=0.0, sub="", top=462, col="#7B3FE4"):
    s_ = f'<div class="mono" style="text-align:center;font-size:28px;font-weight:800;color:#5D616B;margin-top:4px;background:rgba(255,255,255,.88);border-radius:8px;padding:2px 10px">{sub}</div>' if sub else ""
    stage.append(el(f'<div class="col"><div class="num" style="font-size:150px;color:{col};white-space:nowrap;text-align:center;text-shadow:0 0 18px #fff,0 0 8px #fff">{inner}</div>{s_}</div>',
                    40, top, A(i, o, d) + ' data-sfx="none"', 1000, CENTER))
stage.append(el('<div class="chip pu mono" style="font-size:28px;font-weight:800;color:#7B3FE4">MEGA-PROJEKTE · FLUGHAFEN KANSAI</div>', 40, 470, A("k1", "k2", -0.6) + ' data-sfx="none"', 1000, CENTER))
cmk("🇯🇵 FLUGHAFEN KANSAI", "k2@Kansai", "k2@künstlichen", -0.1)
cmk("KÜNSTLICHE INSEL", "k2@künstlichen", "k3", -0.05)
cmk("WEICHER SCHLAMM · VOLLER WASSER", "k3@Schlamm", "k4", -0.1, "#8A6D3B")
cmk("🧽 WIE BEI EINEM SCHWAMM", "k4@Schwamm", "k5", -0.15, "#1C8FBF")
big(f'{cnt(13.7, "k6@vierzehn", 1, -0.2)}&nbsp;M', "k6@knapp", "k7", -0.15, '<span id="yr">1987</span> → 2025 · SEIT BAUBEGINN')
cmk("HAUS MIT 4 STOCKWERKEN", "k7@Haus", "k8", 0.0)
stage.append(el('<div class="chip tq mono" style="font-size:34px;font-weight:800;color:#0E8C7F;background:#fff">✓ EINGEPLANT</div>', 40, 1150, A("k8@eingeplant", "k9", -0.1), 1000, CENTER))
cmk("GANZ UNTEN: GANZ LANGSAM", "k9@langsam", "k10", -0.2, "#1C8FBF")
big("5&nbsp;CM", "k10@fünf", "k11", -0.1, 'PRO JAHR · <span id="yr2">2026</span>')
cmk("SÄULE ANHEBEN → STAHLPLATTE", "k11@heben", "k12", 0.0)
cmk("SCHUTZMAUER WIRD ERHÖHT", "k12@Schutzmauer", "end", -0.1, "#5D616B")
stage.append(el('<div class="note mono" style="font-size:19px">SCHEMATISCH · NICHT MASSSTÄBLICH</div>', 40, 1210, A("k2@aufgeschüttet", "k12@Schutzmauer", 0.3) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-end;padding-right:18px"))
stage.append(el('<div class="note mono" style="font-size:17px">QUELLE: KANSAI AIRPORTS, MESSUNG DEZ. 2025 (1. INSEL)</div>', 40, 452, A("k6@knapp", "k11", 0.4) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-start;padding-left:18px"))

# Kamera (x, y, zoom) im Querschnitt
cam = [("k1", -1, 330, 380, 0.74), ("k1@tiefer", 0.4, 350, 390, 0.78),
       ("k2@aufgeschüttet", -0.2, 560, 360, 0.74), ("k3@weicher", -0.2, 560, 360, 0.74), ("k3@Schlamm", 0.2, 900, 540, 1.25),
       ("k4", -0.3, 900, 540, 1.25), ("k4@Gewicht", 0.1, 700, 380, 0.95), ("k5@ab", 0.4, 700, 380, 0.95),
       ("k6", 0.0, 600, 330, 0.85), ("k7@Haus", -0.3, 600, 330, 0.85), ("k7@Haus", 0.3, 690, 200, 1.7),
       ("k8@eingeplant", -0.4, 690, 200, 1.7), ("k8@eingeplant", 0.2, 600, 300, 0.85), ("k9@sehr", -0.2, 600, 300, 0.85),
       ("k9@tief", 0.6, 600, 1060, 0.62), ("k10", -0.3, 600, 1060, 0.62), ("k10", 0.8, 600, 330, 0.85),
       ("k11", -0.3, 600, 330, 0.85), ("k11@Terminal", 0.4, 556, 240, 3.0), ("k12", -0.4, 556, 240, 3.0),
       ("k12@Schutzmauer", 0.2, 840, 250, 3.0), ("k12@erhöht", 0.4, 840, 250, 3.0), ("end", 0.0, 560, 370, 0.74)]
mcam = [("k2", -0.5, 440, 470, 0.85), ("k2@Japan", 0.0, 440, 470, 0.85), ("k2@künstlichen", 0.1, I["x"], I["y"], 16.0), ("k2@aufgeschüttet", 0.4, I["x"], I["y"], 48.0)]
PANJS = dict(cam=cam, mcam=mcam, drops=drops, ddrops=ddrops)
