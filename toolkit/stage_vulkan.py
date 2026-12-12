# ================= Bühne "Supervulkan Campi Flegrei" =================
# Querschnitt (SCHEMATISCH) mit SVG-Kamera + Karten-Ebene (Europa -> Golf von Neapel, Natural Earth 10m).
# Querschnitt-Welt: Oberfläche y=300 (Land x<700, Meer x>700, Meeresboden 340), Wasser-/Dampfzone y≈430–520,
# Magmakammer Zentrum (500,730). Hebung U(t) per JS als Glocke um x=500 (Pozzuoli).
import json, random
CENTER = "display:flex;justify-content:center"
geo = json.load(open("geo.json"))
G = []
G.append('''<defs>
<linearGradient id="skyg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EAF4FB"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>
<linearGradient id="seag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE6F4"/><stop offset="1" stop-color="#8FC9E2"/></linearGradient>
<radialGradient id="magg" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stop-color="#FFD15C"/><stop offset="0.45" stop-color="#FF8A3D"/><stop offset="1" stop-color="#D9412B"/></radialGradient>
<radialGradient id="glowg"><stop offset="0" stop-color="#FF8A3D" stop-opacity="0.55"/><stop offset="1" stop-color="#FF8A3D" stop-opacity="0"/></radialGradient>
<pattern id="rockp" width="26" height="22" patternUnits="userSpaceOnUse"><rect width="26" height="22" fill="#CDBFA6"/><circle cx="6" cy="6" r="2" fill="#B8A88B"/><circle cx="18" cy="15" r="2.6" fill="#B3A285"/></pattern>
<pattern id="rock2p" width="30" height="26" patternUnits="userSpaceOnUse"><rect width="30" height="26" fill="#A99A82"/><path d="M3 9 q6 -5 12 0 M16 20 q6 -5 12 0" stroke="#8F816B" stroke-width="1.4" fill="none"/></pattern>
</defs>''')
G.append('<rect x="-3000" y="-2000" width="8000" height="2300" fill="url(#skyg)"/>')
# tiefe Schicht (fix), obere Schichten per JS
G.append('<path id="deep" d="" fill="url(#rock2p)" stroke="#7E6E58" stroke-width="1.5"/>')
G.append('<path id="hyd" d="" fill="#9CCFE6" stroke="#5FA9CC" stroke-width="1.5"/>')
G.append('<path id="hydst" d="" fill="#F2F4F7" opacity="0"/>')
G.append('<path id="crust" d="" fill="url(#rockp)" stroke="#6B5B44" stroke-width="2"/>')
G.append('<path id="sea" d="" fill="url(#seag)"/>')
G.append('<path id="seal" d="" fill="none" stroke="#4FA3C7" stroke-width="2.5"/>')
G.append('<path id="surf" d="" fill="none" stroke="#5B4C38" stroke-width="3"/>')
# Ringbrüche (Kraterrand eingestürzt)
G.append('<g id="faults" opacity=".55"><path id="fL" d="" stroke="#6B5B44" stroke-width="2.5" stroke-dasharray="10 8" fill="none"/><path id="fR" d="" stroke="#6B5B44" stroke-width="2.5" stroke-dasharray="10 8" fill="none"/></g>')
# Risse
G.append('<g id="cracks">' + "".join(f'<path class="crk" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="" stroke="#2B2D35" stroke-width="3" fill="none" stroke-linejoin="round"/>' for _ in range(6)) + '</g>')
# Magmakammer
G.append('<ellipse id="mglow" cx="500" cy="730" rx="380" ry="150" fill="url(#glowg)"/>')
G.append('<ellipse id="magma" cx="500" cy="730" rx="250" ry="72" fill="url(#magg)" stroke="#A8321F" stroke-width="2.5"/>')
G.append('<text id="maglab" x="500" y="742" text-anchor="middle" font-family="JBM" font-weight="800" font-size="30" fill="#7A1F12" opacity="0">MAGMA</text>')
# Gasblasen + Dampfwolken
random.seed(9)
gas = [(random.uniform(360, 640), random.uniform(0, 1), random.uniform(.8, 1.3)) for _ in range(20)]
G.append('<g id="gas">' + "".join('<circle class="gb" r="8" fill="#D7DAE0" stroke="#8A8F99" stroke-width="1.5" opacity="0"/>' for _ in gas) + '</g>')
steam = [(random.uniform(250, 750), random.uniform(445, 505)) for _ in range(16)]
G.append('<g id="steam">' + "".join('<ellipse class="st" rx="22" ry="12" fill="#fff" stroke="#AEB4BE" stroke-width="1.5" opacity="0"/>' for _ in steam) + '</g>')
# Druckpfeile
G.append('<g id="parr" opacity="0">' + "".join(f'<g class="pa" data-x="{x}"><path d="M0 0 V-44" stroke="#7B3FE4" stroke-width="12" stroke-linecap="round"/><path d="M-20 -36 L0 -64 L20 -36 Z" fill="#7B3FE4"/></g>' for x in (380, 500, 620)) + '</g>')
# Originalniveau (2005) + Maßpfeil
G.append('<line id="orig" x1="380" x2="760" y1="300" y2="300" stroke="#7B3FE4" stroke-width="3" stroke-dasharray="10 8" opacity="0"/>')
G.append('<g id="dim" opacity="0"><line id="dimline" x1="0" y1="0" x2="0" y2="0" stroke="#7B3FE4" stroke-width="4"/><path id="dimhead" d="" fill="#7B3FE4"/></g>')
# Häuser (Stadt) – werden per JS auf die Oberfläche gesetzt
hx = [130, 170, 215, 255, 300, 340, 385, 425, 590, 630, 668]
def house(x, w, h, roof="#C9CED8", cls="hs"):
    return (f'<g class="{cls}" data-x="{x}"><rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" fill="#fff" stroke="#2B2D35" stroke-width="1.8"/>'
            f'<path d="M{-w/2-4} {-h} L0 {-h-w*0.45} L{w/2+4} {-h} Z" fill="{roof}" stroke="#2B2D35" stroke-width="1.8"/>'
            f'<rect x="{-w/4-3}" y="{-h+8}" width="7" height="7" fill="#BFE6F4" stroke="#2B2D35" stroke-width="1"/><rect x="{w/4-4}" y="{-h+8}" width="7" height="7" fill="#BFE6F4" stroke="#2B2D35" stroke-width="1"/></g>')
random.seed(3)
G.append('<g id="town">' + "".join(house(x, random.choice([26, 30, 34]), random.choice([26, 34, 42])) for x in hx) + '</g>')
# Hauptdarsteller: Haus in Pozzuoli + Kai/Pier
main = ('<g id="mainh" data-x="520"><rect x="-34" y="-76" width="68" height="76" fill="#fff" stroke="#2B2D35" stroke-width="2.4"/>'
        '<path d="M-40 -76 L0 -106 L40 -76 Z" fill="#7B3FE4" stroke="#2B2D35" stroke-width="2.4"/>'
        + "".join(f'<rect x="{x}" y="{y}" width="14" height="14" fill="#BFE6F4" stroke="#2B2D35" stroke-width="1.5"/>' for x in (-24, 10) for y in (-66, -40)) +
        '<rect x="-8" y="-20" width="16" height="20" fill="#C2C7D2" stroke="#2B2D35" stroke-width="1.5"/>'
        '<path id="hcrack" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M-6 -76 L2 -62 L-5 -52 L4 -40 L-2 -30" stroke="#E5484D" stroke-width="3" fill="none"/>'
        '<path id="hcrack2" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M34 -50 L26 -44 L30 -36 L22 -28" stroke="#E5484D" stroke-width="3" fill="none"/></g>')
G.append(main)
G.append('<g id="pier"><rect x="0" y="-8" width="110" height="12" fill="#9AA1AE" stroke="#2B2D35" stroke-width="2"/>'
         + "".join(f'<rect x="{x}" y="4" width="6" height="34" fill="#7A7F8C" stroke="#2B2D35" stroke-width="1.2"/>' for x in (20, 60, 100)) +
         '<g id="boat"><path d="M-30 0 L30 0 L22 14 L-22 14 Z" fill="#fff" stroke="#2B2D35" stroke-width="2"/><rect x="-6" y="-18" width="3" height="18" fill="#2B2D35"/><path d="M-3 -18 L16 -4 L-3 -4 Z" fill="#7B3FE4"/></g></g>')
xs = f'<g id="xs">{"".join(G)}</g>'

# ---- Karte ----
C = geo["cald"]; NA = geo["napoli"]; PZ = geo["pozz"]; KO = geo["kost"]; km = geo["km"]
random.seed(5)
dots = []
for _ in range(70):
    import math
    a = random.uniform(0, 2 * math.pi); r = random.uniform(0, 5.2) ** 0.9
    x = C["x"] + r * km * math.cos(a) * 1.0; y = C["y"] + r * km * math.sin(a)
    dots.append((x, y))
ppl = []
for _ in range(46):
    a = random.uniform(0, 2 * math.pi); r = random.uniform(1, 8.5)
    ppl.append((C["x"] + r * km * math.cos(a), C["y"] + r * km * math.sin(a), a))
ash = []
for k in range(34):
    u = k / 33
    bx = NA["x"] + (KO["x"] - NA["x"]) * u + random.uniform(-14, 14) * (0.3 + u)
    by = NA["y"] + (KO["y"] - NA["y"]) * u - 60 * math.sin(math.pi * u) + random.uniform(-12, 12) * (0.3 + u)
    ash.append((bx, by, 10 + 22 * u ** 0.6 * random.uniform(.7, 1.2), u))
mp = (f'<g id="mapg"><rect x="-3000" y="-3000" width="8000" height="8000" fill="#DCEFF7"/>'
      f'<path d="{geo["land"]}" fill="#F7F2E6" stroke="#2B2D35" stroke-width="1.6" vector-effect="non-scaling-stroke"/>'
      f'<g id="ash">' + "".join(f'<circle class="ash" cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#7A7F8C" opacity="0"/>' for x, y, r, u in ash) + '</g>'
      f'<g id="cdots">' + "".join(f'<circle class="cd" cx="{x:.3f}" cy="{y:.3f}" r="1" fill="#8A8F99" opacity="0"/>' for x, y in dots) + '</g>'
      f'<circle id="rzone" cx="{C["x"]:.3f}" cy="{C["y"]:.3f}" r="{8.5*km:.3f}" fill="#E5484D" fill-opacity=".12" stroke="#E5484D" stroke-width="3" stroke-dasharray="9 7" vector-effect="non-scaling-stroke" opacity="0"/>'
      f'<circle id="cring" cx="{C["x"]:.3f}" cy="{C["y"]:.3f}" r="{6*km:.3f}" fill="#7B3FE4" fill-opacity=".10" stroke="#7B3FE4" stroke-width="4" stroke-dasharray="12 8" vector-effect="non-scaling-stroke" opacity="0"/>'
      f'<g id="ppl">' + "".join(f'<circle class="pp" r="1" fill="#7B3FE4" stroke="#fff" stroke-width="1" vector-effect="non-scaling-stroke" opacity="0"/>' for _ in ppl) + '</g>'
      f'<circle id="nap" cx="{NA["x"]:.3f}" cy="{NA["y"]:.3f}" r="1" fill="#2B2D35"/>'
      f'<text id="napl" x="{NA["x"]:.3f}" y="{NA["y"]:.3f}" font-family="JBM" font-weight="800" fill="#2B2D35">NEAPEL</text>'
      f'<text id="pozl" x="{PZ["x"]:.3f}" y="{PZ["y"]:.3f}" font-family="JBM" font-weight="800" fill="#7B3FE4" text-anchor="end">POZZUOLI</text>'
      f'<text id="ital" x="{geo["ita"]["x"]:.2f}" y="{geo["ita"]["y"]:.2f}" font-family="Unbounded" font-weight="600" font-size="20" fill="#2B2D35" opacity=".85">ITALIEN</text>'
      f'<text id="rusl" x="{geo["rus"]["x"]:.2f}" y="{geo["rus"]["y"]:.2f}" font-family="Unbounded" font-weight="600" font-size="20" fill="#2B2D35" opacity="0">RUSSLAND</text>'
      f'<g id="kost" opacity="0"><circle cx="{KO["x"]:.2f}" cy="{KO["y"]:.2f}" r="5" fill="#7B3FE4" stroke="#fff" stroke-width="2"/></g>'
      f'<circle id="vsrc" cx="{C["x"]:.3f}" cy="{C["y"]:.3f}" r="4" fill="#E5484D" stroke="#fff" stroke-width="1.5" vector-effect="non-scaling-stroke" opacity="0"/>'
      '</g>')
world = (f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0"><g id="camg">{xs}</g></svg>'
         f'<svg id="msvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0;opacity:0"><g id="mcam">{mp}</g></svg>')
stage.append(mm(world, 40, 440, 1000, 800, A("v1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
def big(inner, i, o, d=0.0, sub="", top=462, col="#7B3FE4"):
    s_ = f'<div class="mono" style="text-align:center;font-size:28px;font-weight:800;color:#5D616B;margin-top:4px;background:rgba(255,255,255,.88);border-radius:8px;padding:2px 10px">{sub}</div>' if sub else ""
    stage.append(el(f'<div class="col"><div class="num" style="font-size:150px;color:{col};white-space:nowrap;text-align:center;text-shadow:0 0 18px #fff,0 0 8px #fff">{inner}</div>{s_}</div>',
                    40, top, A(i, o, d) + ' data-sfx="none"', 1000, CENTER))
def note(text, i, o, top=1210, right=True, size=19):
    stage.append(el(f'<div class="note mono" style="font-size:{size}px">{text}</div>', 40, top, A(i, o, 0.2) + ' data-sfx="none"', 1000,
                    "display:flex;justify-content:flex-end;padding-right:18px" if right else "display:flex;justify-content:flex-start;padding-left:18px"))

stage.append(el('<div class="chip pu mono" style="font-size:28px;font-weight:800;color:#7B3FE4">🌋 SUPERVULKAN · BEI NEAPEL</div>', 40, 470, A("v1", "v3", -0.6) + ' data-sfx="none"', 1000, CENTER))
cmk("📍 PHLEGRÄISCHE FELDER", "v3@Neapel", "v3@ganze", -0.1)
cmk("🏘️ GANZE STÄDTE IM KRATER", "v3@ganze", "v4", -0.1)
cmk("MAGMA → GASE → DAMPF", "v4@Magma", "v5", -0.1, "#D9412B")
cmk("🫕 WIE EIN TOPFDECKEL", "v5@Topfdeckel", "v6", -0.35)
big(f'{cnt(1.7, "v6@um", 1, 0.0)}&nbsp;M', "v6@Hafenstadt", "v7", -0.15, 'POZZUOLI · 2005 → <span id="yr">2005</span>')
big("+1&nbsp;CM", "v7@Monat", "v8", -0.1, 'PRO MONAT · ZURZEIT')
cmk("GESTEIN REISST → ERDBEBEN", "v8@reißt", "v9", -0.1, "#E5484D")
big("4,7", "v9@stärkste", "v10", -0.1, 'STÄRKSTES BEBEN SEIT 40 JAHREN · 31.7.2026', col="#E5484D")
big("?", "v10", "v11", 0.0)
# Verlauf heben/senken (schematisch)
pts = [(1950, 0), (1969, 0.1), (1972, 1.7), (1982, 1.6), (1984, 3.4), (2005, 2.5), (2026, 4.2)]
X_ = lambda y: 30 + (y - 1950) / 76 * 700; Y_ = lambda h: 210 - h * 40
dpath = "M" + " L".join(f"{X_(y):.0f} {Y_(h):.0f}" for y, h in pts)
body = (P(dpath, 5, PUR) + D(f"M30 210 H740", 1.6, "#8A8F99") +
        "".join(TX(X_(y), 240, lab, 20, "#5D616B", anchor="middle") for y, lab in ((1972, "1972"), (1984, "1984"), (2005, "2005"), (2026, "HEUTE"))) +
        TX(380, 40, "HEBEN &amp; SENKEN · SCHEMATISCH", 22, "#5D616B", anchor="middle") +
        TX(X_(1984) - 8, Y_(3.4) - 16, "▲", 22, PUR, anchor="middle") + TX(X_(1995), Y_(3.0) - 10, "▼", 22, "#1C8FBF", anchor="middle") + TX(X_(2016), Y_(3.4) - 16, "▲", 22, PUR, anchor="middle"))
stage.append(card(sketch(body, 770, 260, 0, 0, "v11", 0.1, 2.2), 135, 470, 810, 300, "", A("v11", "v13", -0.1) + ' data-sfx="none"', "padding:10px 0 0 10px"))
cmk("VORHERSAGE: NICHT MÖGLICH", "v13", "v14", -0.1, "#5D616B")
big("≈&nbsp;40.000&nbsp;J.", "v14@Superausbruch", "v14@unwahrscheinlich", -0.1, 'LETZTER SUPERAUSBRUCH')
cmk("ASCHE BIS NACH RUSSLAND", "v14@Asche", "v14@unwahrscheinlich", -0.1, "#5D616B")
stage.append(el('<div class="chip tq mono" style="font-size:34px;font-weight:800;color:#0E8C7F;background:#fff">✓ UNWAHRSCHEINLICH</div>', 40, 1150, A("v14@unwahrscheinlich", "v15", -0.1), 1000, CENTER))
big(cnt(500000, "v15@Notfallplan", 0, 0.1), "v15@Notfallplan", "end", -0.1, 'MÜSSTEN WEG · NOTFALLPLAN ROTE ZONE')
note("SCHEMATISCH · NICHT MASSSTÄBLICH", "v4", "v11")
note("QUELLE: INGV, MESSSTATION RITE (NOV. 2026)", "v6@Hafenstadt", "v8", 452, False, 17)
note("QUELLE: INGV / ANSA", "v9@stärkste", "v10", 452, False, 17)
note("KAMPANISCHER IGNIMBRIT · ≈ 39.800 J.", "v14@40000", "v15", 452, False, 17)
note("ROTE ZONE VEREINFACHT · QUELLE: PROTEZIONE CIVILE", "v15@Notfallplan", "end", 452, False, 17)

cam = [("v1", -1, 500, 420, 0.80), ("v2@Warum", 0.3, 500, 400, 0.88),
       ("v4", -0.3, 500, 520, 0.78), ("v4@Dampf", 0.3, 500, 470, 0.82), ("v5@Topfdeckel", 0.2, 500, 380, 0.92),
       ("v6", -0.2, 500, 380, 0.92), ("v6@Pozzuoli", 0.3, 600, 150, 1.5), ("v7@dazu", 0.0, 600, 150, 1.5),
       ("v8", -0.2, 600, 150, 1.5), ("v8@Gestein", 0.2, 500, 440, 0.85), ("v9@stärkste", -0.3, 500, 440, 0.85), ("v9@Beben", 0.2, 540, 140, 1.6),
       ("v10", -0.1, 540, 140, 1.6), ("v10@Vulkan", 0.3, 500, 470, 0.74), ("v12", 0.0, 500, 430, 0.8), ("end", 0.0, 500, 430, 0.8)]
mcam = [("v3", -0.6, 250, 340, 2.2), ("v3@Neapel", 0.0, C["x"], C["y"], 3.2), ("v3@riesiger", 0.0, C["x"], C["y"], 70.0), ("v3@Vulkankrater", 0.3, C["x"] + 0.3, C["y"], 150.0),
        ("v4", 0.0, C["x"] + 0.3, C["y"], 165.0), ("v14", -0.8, 330, 290, 1.45), ("v14@Russland", 0.2, 360, 290, 1.5),
        ("v14@unwahrscheinlich", 0.3, 360, 290, 1.5), ("v15@Ausbruch", 0.0, C["x"], C["y"], 3.0), ("v15@Notfallplan", 0.0, C["x"], C["y"], 70.0), ("end", 0, C["x"], C["y"], 70.0)]
PANJS = dict(cam=cam, mcam=mcam, gas=gas, steam=steam, ppl=ppl, km=km)
