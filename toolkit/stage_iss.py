# ================= Bühne "ISS über der Erde" (durchgehende SVG-Kamera, Hauptdarsteller: ISS) =================
# Erde: orthografische Projektion von Natural Earth 110m (Public Domain), dreht sich laufend.
# Abstand ISS–Erde massstabsgetreu (R=300 ≙ 6371 km, Bahn 318,8 ≙ 400 km); Absinken/Anheben SCHEMATISCH übertrieben.
import math, json
CENTER = "display:flex;justify-content:center"
ORG = "#E8A33D"; INKD = "#2B2D35"
LAND = json.load(open("land.json"))
G = []
G.append('''<defs>
<radialGradient id="ocean" cx=".38" cy=".32" r=".85"><stop offset="0" stop-color="#EEF8FC"/><stop offset="1" stop-color="#B9DDEC"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#FFD27A" stop-opacity=".95"/><stop offset=".45" stop-color="#E8A33D" stop-opacity=".6"/><stop offset="1" stop-color="#E5484D" stop-opacity="0"/></radialGradient>
<pattern id="pgrid" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#4A3AA8"/><path d="M0 0.5H8M0.5 0V8" stroke="#B79BFF" stroke-width="1" opacity=".7"/></pattern>
</defs>''')
W = []
W.append('<circle id="atmo" cx="0" cy="0" r="309.5" fill="none" stroke="#8FD0EA" stroke-width="19" opacity="0"/>')
W.append('<circle cx="0" cy="0" r="300" fill="url(#ocean)"/>')
W.append('<path id="land" d="" fill="#D6ECC6" stroke="#6E9A78" stroke-width="1.3" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>')
W.append('<circle cx="0" cy="0" r="300" fill="none" stroke="#2B2D35" stroke-width="3" vector-effect="non-scaling-stroke"/>')
W.append('<circle id="orbit" cx="0" cy="0" r="318.8" fill="none" stroke="#7B3FE4" stroke-width="2" stroke-dasharray="5 9" vector-effect="non-scaling-stroke" opacity="0"/>')
W.append('<path id="trail" d="" fill="none" stroke="#7B3FE4" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke" opacity="0"/>')
W.append('<path id="dtrail" d="" fill="none" stroke="#E8A33D" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke" opacity="0"/>')
G.append(f'<g id="camg"><g id="rotg">{"".join(W)}</g></g>')

# ---- Screen-Ebene: ISS (lokal: Flugrichtung +x, Erde +y), Breite ≈ 260 px bei k=1 ----
def panel_(x, y):
    return f'<rect x="{x}" y="{y}" width="24" height="104" fill="url(#pgrid)" stroke="{INKD}" stroke-width="2.5"/>'
field = ('<g id="field" opacity="0"><rect x="-136" y="-88" width="272" height="176" rx="4" fill="#8CCB7E" stroke="#fff" stroke-width="4"/>'
         '<path d="M0 -88 V88 M-136 -40 H-104 V40 H-136 M136 -40 H104 V40 H136" stroke="#fff" stroke-width="3" fill="none"/><circle r="26" fill="none" stroke="#fff" stroke-width="3"/></g>')
ghost = ('<g id="ghost" opacity="0"><rect x="-120" y="-4" width="240" height="8" fill="#7B3FE4" opacity=".5"/>'
         '<rect x="-14" y="-12" width="28" height="60" rx="8" fill="#7B3FE4" opacity=".35"/></g>')
fallv = ('<g id="fallv" opacity="0"><path d="M0 70 V196" stroke="#7B3FE4" stroke-width="9" stroke-linecap="round"/>'
         '<path d="M-20 178 L0 214 L20 178 Z" fill="#7B3FE4"/></g>')
fwdv = ('<g id="fwdv" opacity="0"><path d="M150 0 H300" stroke="#19C6B4" stroke-width="9" stroke-linecap="round"/>'
        '<path d="M290 -20 L330 0 L290 20 Z" fill="#19C6B4"/></g>')
tang = '<path id="tang" d="M140 0 H900" stroke="#19C6B4" stroke-width="4" stroke-dasharray="14 12" opacity="0"/>'
air = "".join(f'<circle class="air" r="{4 if k%3 else 5.5}" fill="#6FC3E3" opacity="0"/>' for k in range(16))
def capsule(i, col, body):
    return (f'<g id="{i}" opacity="0"><path d="M-16 0 H16 V40 L8 58 H-8 L-16 40 Z" fill="{body}" stroke="{INKD}" stroke-width="3"/>'
            f'<rect x="-16" y="10" width="32" height="6" fill="{col}"/>'
            f'<g class="flame" opacity="0"><path d="M-12 30 L-60 22 L-44 31 L-74 34 L-44 37 L-60 46 L-12 40 Z" fill="{ORG}" stroke="#E5484D" stroke-width="2"/></g></g>')
iss = (f'<g id="iss">{field}<circle id="rglow" r="120" fill="url(#glow)" opacity="0"/>{ghost}{tang}{air}'
       f'<rect x="-14" y="6" width="28" height="64" rx="9" fill="#F2F3F6" stroke="{INKD}" stroke-width="3"/>'
       f'<rect x="-30" y="22" width="60" height="22" rx="8" fill="#E4E7EC" stroke="{INKD}" stroke-width="3"/>'
       f'<rect x="-124" y="-6" width="248" height="12" rx="3" fill="#C9CED6" stroke="{INKD}" stroke-width="3"/>'
       + panel_(-122, -110) + panel_(-122, 6) + panel_(-92, -110) + panel_(-92, 6)
       + panel_(68, -110) + panel_(68, 6) + panel_(98, -110) + panel_(98, 6)
       + f'<rect x="-46" y="-30" width="20" height="24" fill="#fff" stroke="{INKD}" stroke-width="2"/><rect x="26" y="-30" width="20" height="24" fill="#fff" stroke="{INKD}" stroke-width="2"/>'
       + '<g transform="translate(0 70)">' + capsule("supply", "#19C6B4", "#F7F7F9") + capsule("deorb", "#7B3FE4", "#E9E0FB") + '</g>'
       + f'{fallv}{fwdv}</g>')
frags = "".join(f'<rect class="frag" width="{6+k%3*3}" height="{5+k%2*3}" fill="{["#5D616B","#E8A33D","#2B2D35"][k%3]}" opacity="0"/>' for k in range(12))
nemo = ('<g id="nemo" opacity="0"><circle r="34" fill="none" stroke="#E5484D" stroke-width="4" stroke-dasharray="7 6"/>'
        '<circle r="9" fill="#E5484D" stroke="#fff" stroke-width="3"/></g>')
G.append(f'<g id="scr">{nemo}{frags}{iss}</g>')
world = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0">{"".join(G)}</svg>'
stars = ""
astro = ('<div id="astrocard" style="position:absolute;left:560px;top:430px;opacity:0">'
         '<svg width="380" height="300" viewBox="0 0 380 300"><rect x="4" y="4" width="372" height="292" rx="30" fill="#F2F3F6" stroke="#2B2D35" stroke-width="5"/>'
         '<rect x="20" y="20" width="340" height="260" rx="22" fill="#FCFCFD" stroke="#C9CED6" stroke-width="3"/>'
         '<path d="M20 230 H360" stroke="#C9CED6" stroke-width="3"/>'
         '<g id="astro"><circle cx="0" cy="-46" r="22" fill="#fff" stroke="#2B2D35" stroke-width="4"/><rect x="-8" y="-56" width="16" height="12" rx="4" fill="#2B2D35"/>'
         '<rect x="-24" y="-24" width="48" height="62" rx="16" fill="#fff" stroke="#2B2D35" stroke-width="4"/><circle cx="0" cy="-4" r="5" fill="#7B3FE4"/>'
         '<path d="M-22 -14 L-52 -36 M22 -14 L52 -36 M-12 36 L-22 74 M12 36 L26 72" stroke="#2B2D35" stroke-width="9" stroke-linecap="round"/></g>'
         '<g id="apen"><rect x="-6" y="-24" width="12" height="48" rx="4" fill="#7B3FE4"/></g></svg>'
         '<div class="mono" style="position:absolute;left:0;width:380px;top:306px;text-align:center;font-size:26px;font-weight:800;color:#7B3FE4">ALLES FÄLLT MIT → SCHWEBT</div></div>')
stage.append(mm(world + astro, 40, 440, 1000, 800, A("b1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
def big(inner, i, o, d=0.0, sub="", top=462):
    s_ = f'<div class="mono" style="text-align:center;font-size:26px;font-weight:800;color:#5D616B;margin-top:4px">{sub}</div>' if sub else ""
    stage.append(el(f'<div><div class="num" style="font-size:150px;color:#7B3FE4;white-space:nowrap;text-align:center;text-shadow:0 0 18px #fff,0 0 8px #fff">{inner}</div>{s_}</div>',
                    40, top, A(i, o, d) + ' data-sfx="none"', 1000, CENTER))

stage.append(el('<div class="chip pu mono" style="font-size:28px;font-weight:800;color:#7B3FE4">MEGA-PROJEKTE · TEIL 5</div>', 40, 470, A("b1", "b3", -0.6) + ' data-sfx="none"', 1000, CENTER))
cmk("≈ SO GROSS WIE EIN FUSSBALLFELD", "b1@Fußballfeld", "b2", -0.1, "#3E8E41")
big(f'{cnt(400, "b3@400", 0, 0)}&nbsp;KM', "b3@400", "b4", -0.15, "HÖHE ÜBER DER ERDE")
stage.append(el('<div class="note mono" style="font-size:20px">ABSTAND MASSSTABSGETREU</div>', 40, 1206, A("b3@Kilometer", "b4", 0.6) + ' data-sfx="none"', 1000, CENTER))
big(f'≈&nbsp;{cnt(90, "b4@Erdanziehung", 0, 0.1)}&nbsp;%', "b4@Erdanziehung", "b5", -0.1, "ERDANZIEHUNG – SO STARK WIE AM BODEN")
cmk("↓ FÄLLT", "b5@fällt", "b6", -0.1)
big(f'{cnt(28000, "b6@28000", 0, 0)}', "b6@28000", "b7", -0.15, "KILOMETER PRO STUNDE")
bars = ('<div class="gcard" style="width:760px;padding:22px 30px">'
        '<div class="row" style="gap:16px"><div class="mono" style="width:220px;font-size:26px;font-weight:800">✈ FLUGZEUG</div><div style="height:30px;width:16px;border-radius:6px;background:#8A909B"></div><div class="mono" style="font-size:24px;font-weight:700;color:#5D616B">≈ 900 KM/H</div></div>'
        '<div class="row" style="gap:16px;margin-top:12px"><div class="mono" style="width:220px;font-size:26px;font-weight:800;color:#7B3FE4">ISS</div><div id="issbar" style="height:30px;width:470px;border-radius:6px;background:#7B3FE4;transform-origin:left"></div></div>'
        f'<div class="num" style="font-size:96px;color:#7B3FE4;margin-top:8px;letter-spacing:-3px;text-align:center">≈ {cnt(30, "b7@dreißigmal", 0, 0.1)} ×</div></div>')
stage.append(el(bars, 0, 462, A("b7", "b8", 0.0) + ' data-sfx="glass"', 1080, CENTER))
cmk("BODEN KRÜMMT SICH WEG", "b8@krümmt", "b9", -0.1, "#19C6B4")
cmk("✓ KOMMT NIE NÄHER", "b9@nie", "b10", -0.1, "#19C6B4")
big(f'{cnt(90, "b10@90", 0, 0)}&nbsp;MIN', "b10@90", "b11", -0.15, "EINMAL UM DIE ERDE")
cmk("DÜNNE LUFT BREMST", "b12@dünne", "b13", -0.1, "#2E9CC8")
cmk("↓ SINKT STÜCK FÜR STÜCK", "b13@Stück", "b14", -0.1, "#E5484D")
stage.append(el('<div class="note mono" style="font-size:20px">ABSINKEN ÜBERTRIEBEN · SCHEMATISCH</div>', 40, 1206, A("b12@bremst", "b16", 0.4) + ' data-sfx="none"', 1000, CENTER))
cmk("🔥 TRIEBWERK ZÜNDET", "b14@zünden", "b14@Versorgungs-Raumschiffen", -0.1, ORG)
cmk("VERSORGUNGS-RAUMSCHIFF", "b14@Versorgungs-Raumschiffen", "b15", -0.05, "#19C6B4")
cmk("↑ WIEDER HÖHER", "b15@steigt", "b16", -0.1, "#19C6B4")
cmk("⏳ DIE ISS WIRD ALT", "b16@alt", "b17", -0.1, "#5D616B")
big('2030', "b17@2030", "b17@gezielt", -0.1, "NACH HEUTIGEM PLAN")
cmk("GEZIELT NACH UNTEN", "b17@gezielt", "b18", -0.1)
cmk("🔥 DAS MEISTE VERGLÜHT", "b18@verglüht", "b18@Reste", -0.1, ORG)
cmk("📍 ABGELEGENE GEGEND IM SÜDPAZIFIK", "b18@abgelegene", "end", -0.1, "#E5484D")
stage.append(el('<div class="note mono" style="font-size:18px">PLAN: NASA · STAND DEZ. 2026</div>', 40, 1206, A("b17@2030", "end", 0.3) + ' data-sfx="none"', 1000, CENTER))

# Kamera: (anker, offset, cx, cy, z, follow, rotate-with-iss)
cam = [("b1", -1, 0, -318.8, 7.0, 1, 1), ("b2", 0.0, 0, -318.8, 7.6, 1, 1),
       ("b3@Kilometer", -0.3, 0, -318.8, 3.4, 1, 1), ("b3@Kilometer", 0.9, 0, -15, 1.08, 0, 1),
       ("b4", -0.2, 0, -15, 1.08, 0, 1), ("b4", 0.6, 0, -318.8, 3.4, 1, 1),
       ("b6", -0.1, 0, -318.8, 3.4, 1, 1), ("b6", 0.5, 0, -318.8, 2.8, 1, 1),
       ("b8", -0.2, 0, -318.8, 2.8, 1, 1), ("b8", 0.7, 0, -230, 1.75, 0, 1),
       ("b10", -0.2, 0, -230, 1.75, 0, 1), ("b10", 0.6, 0, -15, 1.08, 0, 0),
       ("b12", -0.2, 0, -15, 1.08, 0, 0), ("b12", 0.8, 0, -318.8, 4.4, 1, 1),
       ("b16", -0.2, 0, -318.8, 4.4, 1, 1), ("b16", 0.6, 0, -318.8, 2.4, 1, 1),
       ("b17", -0.2, 0, -318.8, 2.4, 1, 1), ("b17", 0.9, 0, -15, 1.08, 0, 0),
       ("b18@Reste", -0.2, 0, -15, 1.08, 0, 0), ("b18@Reste", 0.8, 0, 120, 1.9, 0, 0), ("end", 0, 0, 120, 1.9, 0, 0)]
ANT = [i for i, r in enumerate(LAND) if min(p[1] for p in r) < -60]
PANJS = dict(cam=cam, land=LAND, ant=ANT)
