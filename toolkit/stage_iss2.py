# ================= Bühne "ISS wird gebaut" (durchgehende SVG-Kamera, Hauptdarsteller: die ISS im Baukasten) =================
# Erde: orthografische Projektion Natural Earth 110m (Public Domain), Länder-Hervorhebung admin_0. Bauablauf SCHEMATISCH.
import json
CENTER = "display:flex;justify-content:center"
ORG = "#E8A33D"; INKD = "#2B2D35"
LAND = json.load(open("land.json")); GROUPS = json.load(open("groups.json"))
G = []
G.append('''<defs>
<radialGradient id="ocean" cx=".38" cy=".32" r=".85"><stop offset="0" stop-color="#EEF8FC"/><stop offset="1" stop-color="#B9DDEC"/></radialGradient>
<pattern id="pgrid" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#4A3AA8"/><path d="M0 0.5H8M0.5 0V8" stroke="#B79BFF" stroke-width="1" opacity=".7"/></pattern>
</defs>''')
W = ['<circle cx="0" cy="0" r="300" fill="url(#ocean)"/>',
     '<path id="land" d="" fill="#D6ECC6" stroke="#6E9A78" stroke-width="1.3" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>']
GCOL = dict(usa="#B79BFF", eur="#B79BFF", jpn="#B79BFF", can="#B79BFF", rus="#B79BFF", ind="#7FE0D4", mex="#7FE0D4", deu="#7B3FE4")
for k, c in GCOL.items():
    W.append(f'<path id="g_{k}" d="" fill="{c}" stroke="#4A3AA8" stroke-width="1.6" vector-effect="non-scaling-stroke" stroke-linejoin="round" opacity="0"/>')
W.append('<circle cx="0" cy="0" r="300" fill="none" stroke="#2B2D35" stroke-width="3" vector-effect="non-scaling-stroke"/>')
W.append('<circle id="orbit" cx="0" cy="0" r="318.8" fill="none" stroke="#7B3FE4" stroke-width="2" stroke-dasharray="5 9" vector-effect="non-scaling-stroke" opacity="0"/>')
G.append(f'<g id="camg"><g id="rotg">{"".join(W)}</g></g>')

# ---- ISS-Bauteile (lokal; Breite ≈ 260 px bei k=1). Reihenfolge = Bauablauf ----
def pnl(x):
    return f'<rect x="{x}" y="-110" width="24" height="104" fill="url(#pgrid)" stroke="{INKD}" stroke-width="2.5"/><rect x="{x}" y="6" width="24" height="104" fill="url(#pgrid)" stroke="{INKD}" stroke-width="2.5"/>'
MOD = "#F2F3F6"
PARTS = [
 f'<rect x="-14" y="30" width="28" height="42" rx="9" fill="{MOD}" stroke="{INKD}" stroke-width="3"/><rect x="-14" y="44" width="28" height="5" fill="#E5484D" opacity=".7"/>',   # 0 Zarya (RU)
 f'<rect x="-13" y="8" width="26" height="22" rx="7" fill="{MOD}" stroke="{INKD}" stroke-width="3"/><rect x="-13" y="16" width="26" height="5" fill="#2E6FD8" opacity=".7"/>',     # 1 Unity (US)
 f'<rect x="-14" y="72" width="28" height="40" rx="9" fill="{MOD}" stroke="{INKD}" stroke-width="3"/>',   # 2 Zvezda
 f'<rect x="-62" y="-6" width="124" height="12" rx="3" fill="#C9CED6" stroke="{INKD}" stroke-width="3"/>',  # 3 Truss Mitte
 f'<rect x="12" y="12" width="40" height="18" rx="7" fill="{MOD}" stroke="{INKD}" stroke-width="3"/>',    # 4 Labor (US)
 f'<rect x="-124" y="-6" width="64" height="12" rx="3" fill="#C9CED6" stroke="{INKD}" stroke-width="3"/>', # 5 Truss links
 f'<rect x="60" y="-6" width="64" height="12" rx="3" fill="#C9CED6" stroke="{INKD}" stroke-width="3"/>',   # 6 Truss rechts
 pnl(-92), pnl(68), pnl(-122), pnl(98),                                                                       # 7–10 Solarflügel
 f'<rect x="-52" y="12" width="40" height="18" rx="7" fill="{MOD}" stroke="{INKD}" stroke-width="3"/>',  # 11 Kibo (JP)
 f'<g id="colmod"><rect x="14" y="34" width="38" height="18" rx="7" fill="{MOD}" stroke="{INKD}" stroke-width="3" id="colrect"/></g>',  # 12 Columbus (EU)
 f'<rect x="-46" y="-34" width="20" height="26" fill="#fff" stroke="{INKD}" stroke-width="2"/><rect x="26" y="-34" width="20" height="26" fill="#fff" stroke="{INKD}" stroke-width="2"/>',  # 13 Radiatoren
]
ghost = ('<g id="ghost" opacity="0" fill="none" stroke="#7B3FE4" stroke-width="2.5" stroke-dasharray="6 6">'
         '<rect x="-124" y="-6" width="248" height="12"/><rect x="-122" y="-110" width="54" height="220"/><rect x="68" y="-110" width="54" height="220"/>'
         '<rect x="-14" y="8" width="28" height="104" rx="9"/><rect x="-52" y="12" width="104" height="40" rx="8"/></g>')
parts = "".join(f'<g class="part" data-k="{i}">{p}</g>' for i, p in enumerate(PARTS))
rocket = ('<g id="rocket" opacity="0"><path d="M0 -70 C8 -56 9 -40 9 -20 V60 H-9 V-20 C-9 -40 -8 -56 0 -70 Z" fill="#fff" stroke="#2B2D35" stroke-width="3"/>'
          '<path d="M-9 40 L-20 64 H-9 Z M9 40 L20 64 H9 Z" fill="#C9CED6" stroke="#2B2D35" stroke-width="2.5"/>'
          '<g class="rflame"><path d="M-7 62 L0 96 L7 62 Z" fill="#E8A33D" stroke="#E5484D" stroke-width="2"/></g></g>')
shuttle = ('<g id="shuttle" opacity="0"><path d="M-12 -40 C-4 -60 4 -60 12 -40 V30 L34 50 V60 H-34 V50 L-12 30 Z" fill="#fff" stroke="#2B2D35" stroke-width="3"/>'
           '<rect x="-7" y="-28" width="14" height="40" fill="#E4E7EC" stroke="#2B2D35" stroke-width="2"/>'
           '<g class="rflame"><path d="M-8 60 L0 92 L8 60 Z" fill="#E8A33D" stroke="#E5484D" stroke-width="2"/></g></g>')
cmpr = ('<g id="cmpr" opacity="0"><path d="M150 -60 C155 -52 156 -44 156 -36 V60 H144 V-36 C144 -44 145 -52 150 -60 Z" fill="#fff" stroke="#2B2D35" stroke-width="2.5"/>'
        '<path d="M144 46 L138 62 H144 Z M156 46 L162 62 H156 Z" fill="#C9CED6" stroke="#2B2D35" stroke-width="2"/></g>')
astros = "".join(f'<g class="astro" opacity="0"><circle cx="0" cy="-10" r="7" fill="#fff" stroke="#2B2D35" stroke-width="2.5"/><rect x="-7" y="-3" width="14" height="16" rx="5" fill="#fff" stroke="#2B2D35" stroke-width="2.5"/><path d="M-7 1 L-14 -6 M7 1 L14 -6" stroke="#2B2D35" stroke-width="3.5" stroke-linecap="round"/></g>' for _ in range(2))
sparks = "".join(f'<path class="spark" d="M0 -9 L2 -2 L9 0 L2 2 L0 9 L-2 2 L-9 0 L-2 -2 Z" fill="#E8A33D" opacity="0"/>' for _ in range(4))
lights = "".join(f'<circle class="win" cx="{x}" cy="{y}" r="3.2" fill="#FFD27A" opacity="0"/>' for x, y in [(-6, 19), (6, 19), (0, 50), (0, 90), (28, 21), (-34, 21)])
iss = f'<g id="iss">{ghost}{parts}{lights}{astros}{sparks}{cmpr}<g id="carry">{rocket}{shuttle}</g></g>'
world = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0">{"".join(G)}<g id="scr">{iss}</g></svg>'

# Forschungs-Karte (3 Kacheln) und Knochen-Karte
tile = lambda inner, lab: f'<div class="col" style="width:230px"><svg width="200" height="170" viewBox="-100 -85 200 170">{inner}</svg><div class="mono" style="font-size:24px;font-weight:800;margin-top:6px">{lab}</div></div>'
water = '<g id="wball"><circle r="46" fill="#9FD8EE" stroke="#2E9CC8" stroke-width="4"/><ellipse cx="-14" cy="-16" rx="12" ry="7" fill="#fff" opacity=".8"/></g>'
flame = '<g id="flm"><circle r="44" fill="#BFD9FF" opacity=".55"/><circle r="30" fill="#7FB2FF" opacity=".8"/><circle r="14" fill="#2E6FD8"/><rect x="-3" y="4" width="6" height="60" fill="#8A909B"/></g>'
body = ('<g id="bodyt"><circle cx="0" cy="-48" r="16" fill="#fff" stroke="#2B2D35" stroke-width="4"/><rect x="-18" y="-28" width="36" height="52" rx="12" fill="#fff" stroke="#2B2D35" stroke-width="4"/>'
        '<path d="M-18 -18 L-44 -40 M18 -18 L44 -40 M-9 24 L-16 64 M9 24 L18 62" stroke="#2B2D35" stroke-width="8" stroke-linecap="round"/></g>')
rcard = f'<div class="gcard" style="padding:18px 16px"><div class="row" style="gap:6px">{tile(water,"WASSER = KUGEL")}{tile(flame,"FLAMME = RUND")}{tile(body,"KÖRPER")}</div></div>'
bone = ('<svg width="560" height="220" viewBox="0 0 560 220"><path d="M90 80 a40 40 0 1 1 30 -50 L440 30 a40 40 0 1 1 30 50 a40 40 0 1 1 -30 50 L120 130 a40 40 0 1 1 -30 -50 Z" fill="#FFF8EC" stroke="#2B2D35" stroke-width="5" transform="translate(0 30)"/>'
        + "".join(f'<circle class="bdot" cx="{130+(k*47)%300}" cy="{80+(k*29)%60}" r="{5+(k%3)}" fill="#C9A86A"/>' for k in range(24)) + '</svg>')
bcard = f'<div class="gcard" style="padding:18px 26px"><div class="mono" style="font-size:24px;font-weight:800;color:#5D616B;text-align:center">KNOCHEN OHNE BELASTUNG</div>{bone}<div class="mono" style="font-size:28px;font-weight:800;color:#7B3FE4;text-align:center">→ OSTEOPOROSE-FORSCHUNG</div></div>'
drop = ('<div class="gcard" style="padding:20px 30px"><svg width="520" height="250" viewBox="-260 -125 520 250">'
        '<g id="cyc"><path d="M-150 -20 A160 100 0 0 1 150 -20" fill="none" stroke="#2E9CC8" stroke-width="10" stroke-linecap="round"/><path d="M150 20 A160 100 0 0 1 -150 20" fill="none" stroke="#2E9CC8" stroke-width="10" stroke-linecap="round"/>'
        '<path d="M136 -44 L158 -12 L124 -14 Z M-136 44 L-158 12 L-124 14 Z" fill="#2E9CC8"/></g>'
        '<path d="M0 -62 C22 -28 34 -8 34 14 a34 34 0 1 1 -68 0 C-34 -8 -22 -28 0 -62 Z" fill="#9FD8EE" stroke="#2E9CC8" stroke-width="5"/>'
        f'<text x="0" y="112" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="64" fill="#7B3FE4">≈ <tspan class="count" data-count="98" data-dec="0" data-cin="c13@Wasser" data-cd="0.2">0</tspan> %</text></svg>'
        '<div class="mono" style="font-size:24px;font-weight:800;color:#5D616B;text-align:center">DES WASSERS WIRD WIEDERVERWERTET</div></div>')
stage.append(mm(world, 40, 440, 1000, 800, A("c1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
def big(inner, i, o, d=0.0, sub="", top=462):
    s_ = f'<div class="mono" style="text-align:center;font-size:26px;font-weight:800;color:#5D616B;margin-top:4px">{sub}</div>' if sub else ""
    stage.append(el(f'<div><div class="num" style="font-size:150px;color:#7B3FE4;white-space:nowrap;text-align:center;text-shadow:0 0 18px #fff,0 0 8px #fff">{inner}</div>{s_}</div>',
                    40, top, A(i, o, d) + ' data-sfx="none"', 1000, CENTER))

stage.append(el('<div class="chip pu mono" style="font-size:28px;font-weight:800;color:#7B3FE4">MEGA-PROJEKTE · TEIL 6</div>', 40, 470, A("c1", "c3", -0.6) + ' data-sfx="none"', 1000, CENTER))
cmk("RAKETE vs. ISS (109 M BREIT)", "c1@Rakete", "c3", -0.1, "#5D616B")
big("1980ER", "c3@1980er-Jahren", "c4", -0.1, "IDEE AUS DEN USA")
cmk("+ EUROPA · JAPAN · KANADA", "c4@Europa", "c5", -0.1)
big('1993', "c5@1993", "c6", -0.1, "+ RUSSLAND")
cmk("IN EINZELTEILEN", "c6@Einzelteilen", "c7", -0.1)
big("1998", "c7@1998", "c8", -0.1, "TEIL 1: RUSSISCHES MODUL")
cmk("TEIL 2: PER SPACE SHUTTLE", "c8@Shuttle", "c8@verbunden", -0.1, "#2E6FD8")
stage.append(el('<div class="stamp mono" style="font-size:56px;color:#19C6B4;border-color:#19C6B4">✓ VERBUNDEN</div>', 40, 1040, A("c8@verbunden", "c9", -0.05), 1000, CENTER))
big(f'ÜBER&nbsp;{cnt(40, "c9@40", 0, 0)}', "c9@40", "c10", -0.1, "FLÜGE MIT BAUTEILEN")
cmk("AUSSENEINSÄTZE", "c10@Außeneinsätzen", "c11", -0.1, ORG)
big("2000", "c11@2000", "c12", -0.1, "SEITDEM IMMER BEWOHNT")
cmk("🔬 FORSCHUNG", "c12@forschen", "c12@Wasser", -0.1)
stage.append(el(rcard, 0, 462, A("c12@Wasser", "c13", -0.1) + ' data-sfx="glass"', 1080, CENTER))
stage.append(el(drop, 0, 462, A("c13@Wasser", "c14", -0.15) + ' data-sfx="glass"', 1080, CENTER))
cmk("💧 TRINKWASSER: INDIEN · MEXIKO", "c14@Indien", "c15", -0.1, "#19C6B4")
stage.append(el(bcard, 0, 462, A("c15@Knochen", "c16", -0.1) + ' data-sfx="glass"', 1080, CENTER))
cmk("LABOR COLUMBUS · GEBAUT IN BREMEN", "c16@Columbus", "end", -0.1)
big("2008", "c16@2008", "end", -0.1, "AN DER ISS", top=462)
stage.append(el('<div class="note mono" style="font-size:20px">BAUABLAUF SCHEMATISCH</div>', 40, 1206, A("c9", "c11", 0.4) + ' data-sfx="none"', 1000, CENTER))

# Kamera: (anker, offset, cx, cy, z, follow)
cam = [("c1", -1, 0, -318.8, 6.0, 1), ("c2", 0.3, 0, -318.8, 6.6, 1),
       ("c3", -0.2, 0, -318.8, 6.6, 1), ("c3", 0.7, 0, 0, 1.25, 0),
       ("c6", -0.2, 0, 0, 1.25, 0), ("c6", 0.6, 0, -318.8, 5.4, 1),
       ("c14", -0.2, 0, -318.8, 5.4, 1), ("c14", 0.6, 0, 0, 1.25, 0),
       ("c16", -0.2, 0, 0, 1.25, 0), ("c16@Deutschland", 0.5, 0, -40, 2.4, 0), ("c16@Columbus", -0.4, 0, -40, 2.4, 0), ("c16@Columbus", 0.5, 0, -318.8, 6.4, 1), ("end", 0, 0, -318.8, 6.4, 1)]
# Globus: (anker, offset, lon0, lat0)
glob = [("c1", -1, 20, 30), ("c3", 0.2, -95, 35), ("c4@Europa", -0.1, 10, 45), ("c4@Japan", -0.1, 138, 36), ("c4@Kanada", -0.1, 265, 55),
        ("c5@Russland", -0.3, 450, 55), ("c6", 0.5, 470, 40), ("c14", 0.3, 438, 22), ("c14@Mexiko", -0.2, 258, 22),
        ("c16", 0.0, 370, 50), ("end", 0, 380, 50)]
PANJS = dict(cam=cam, glob=glob, land=LAND, groups=GROUPS, ant=[i for i, r in enumerate(LAND) if min(p[1] for p in r) < -60])
