# ================= Bühne "Point Nemo" =================
# Drei Ebenen mit eigener SVG-Kamera, per Überblendung gewechselt:
#  W  = Seitenansicht Meer/Himmel in km (Boot "DU", nächstes Land 2.688 km, ISS 400 km, Absturz/Verglühen)
#  M  = Karte, azimutal-abstandstreu um Point Nemo (1 Einheit = 10 km; Ring 2.688 km trifft die 3 nächsten Inseln)
#  T  = Tiefen-Querschnitt in m (Sonde als Hauptdarsteller, 200/1.000/4.000 m, Zugspitze, Trümmer am Boden)
import json, random
CENTER = "display:flex;justify-content:center"
geo = json.load(open("geo.json"))
random.seed(7)

def inv(inner, cls, x=0, y=0):  # Gruppe, die per JS gegen den Zoom skaliert wird (konstante Bildschirmgröße)
    return f'<g class="{cls}" data-x="{x}" data-y="{y}">{inner}</g>'

BOAT = ('<g><path d="M-34 0 L34 0 L24 14 L-24 14 Z" fill="#F2F3F6" stroke="#0B0B10" stroke-width="2.5"/>'
        '<line x1="0" y1="0" x2="0" y2="-62" stroke="#0B0B10" stroke-width="3"/>'
        '<path d="M2 -60 L30 -6 L2 -6 Z" fill="#7B3FE4" stroke="#0B0B10" stroke-width="2"/>'
        '<path d="M-2 -52 L-24 -6 L-2 -6 Z" fill="#fff" stroke="#0B0B10" stroke-width="2"/></g>')
ISS = ('<g>' + ''.join(f'<rect x="{x}" y="-22" width="16" height="18" fill="#3B5BA8" stroke="#0B0B10" stroke-width="1.6"/><rect x="{x}" y="4" width="16" height="18" fill="#3B5BA8" stroke="#0B0B10" stroke-width="1.6"/>' for x in (-46, -26, 10, 30)) +
       '<rect x="-52" y="-2.5" width="104" height="5" fill="#C9CDD6" stroke="#0B0B10" stroke-width="1.6"/>'
       '<rect x="-8" y="-9" width="16" height="18" rx="3" fill="#EEF0F5" stroke="#0B0B10" stroke-width="1.8"/>'
       '<rect x="-4" y="9" width="8" height="10" rx="2" fill="#EEF0F5" stroke="#0B0B10" stroke-width="1.5"/></g>')

# ---------------- Ebene W ----------------
W = ['''<defs>
<linearGradient id="skyg" gradientUnits="userSpaceOnUse" x1="0" y1="-520" x2="0" y2="0"><stop offset="0" stop-color="#0E1430"/><stop offset=".55" stop-color="#2E3F73"/><stop offset=".88" stop-color="#9B7FB8"/><stop offset="1" stop-color="#F4B98C"/></linearGradient>
<linearGradient id="seag" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="120"><stop offset="0" stop-color="#2C6E96"/><stop offset="1" stop-color="#0E2F4C"/></linearGradient>
<radialGradient id="glowg"><stop offset="0" stop-color="#FFF4C2"/><stop offset=".35" stop-color="#FFB347"/><stop offset="1" stop-color="#FF5A1F" stop-opacity="0"/></radialGradient>
</defs>''',
     '<rect x="-60000" y="-3000" width="120000" height="3000" fill="url(#skyg)"/>',
     '<rect x="-60000" y="0" width="120000" height="3000" fill="url(#seag)"/>',
     '<path id="wwave" d="" fill="none" stroke="#9FD4EE" stroke-width="2.5" opacity=".9"/>',
     '<path id="wwave2" d="" fill="none" stroke="#9FD4EE" stroke-width="1.6" opacity=".45"/>',
     '<g id="wstars">' + ''.join(f'<circle cx="{random.uniform(-1400,4200):.0f}" cy="{random.uniform(-900,-180):.0f}" r="1" fill="#fff" class="wst"/>' for _ in range(70)) + '</g>',
     '<line id="landline" x1="0" y1="0" x2="0" y2="0" stroke="#fff" stroke-width="4" vector-effect="non-scaling-stroke" opacity="0"/>',
     '<line id="issline" x1="0" y1="0" x2="0" y2="-400" stroke="#C9B2FF" stroke-width="4" stroke-dasharray="12 10" vector-effect="non-scaling-stroke" opacity="0"/>',
     inv('<path d="M-60 6 Q-30 -26 0 -30 Q34 -26 60 6 Z" fill="#E9DDB8" stroke="#0B0B10" stroke-width="2.5"/><path d="M-8 -28 Q-6 -52 2 -66 M2 -66 q-16 -2 -26 8 M2 -66 q14 -6 26 2 M2 -66 q-6 -14 -18 -16" fill="none" stroke="#2F7D4F" stroke-width="4" stroke-linecap="round"/>'
         '<text x="40" y="-84" text-anchor="end" font-family="JBM" font-weight="800" font-size="22" fill="#fff">NÄCHSTES LAND</text>', "iv", 2688, 0).replace('class="iv"', 'class="iv" id="island"'),
     inv(BOAT, "iv", 0, 0).replace('class="iv"', 'class="iv" id="boat"'),
     inv('<circle r="30" fill="#C9B2FF" opacity=".25"/>' + ISS + '<text x="0" y="-36" text-anchor="middle" font-family="JBM" font-weight="800" font-size="22" fill="#fff">ISS</text>', "iv", 0, -400).replace('class="iv"', 'class="iv" id="issw"'),
     # Absturz-Objekt (Raumfrachter) + Fragmente
     inv('<circle r="60" fill="url(#glowg)" class="fglow"/><g class="fbody"><rect x="-26" y="-12" width="52" height="24" rx="6" fill="#DCDFE6" stroke="#0B0B10" stroke-width="2.2"/><rect x="-46" y="-8" width="18" height="16" fill="#3B5BA8" stroke="#0B0B10" stroke-width="1.6"/><rect x="28" y="-8" width="18" height="16" fill="#3B5BA8" stroke="#0B0B10" stroke-width="1.6"/></g>', "iv", 0, 0).replace('class="iv"', 'class="iv" id="faller"'),
     '<g id="frags">' + ''.join(f'<g class="frag iv" data-x="0" data-y="0"><circle r="{12 if k<3 else 5}" fill="url(#glowg)"/><rect x="{-7 if k<3 else -3}" y="{-5 if k<3 else -2}" width="{14 if k<3 else 6}" height="{10 if k<3 else 4}" fill="#F59E57" stroke="#0B0B10" stroke-width="1.4"/></g>' for k in range(14)) + '</g>',
     '<g id="splash">' + ''.join(f'<circle class="spl" r="4" fill="#BFE6F4" opacity="0"/>' for _ in range(18)) + '</g>',
     inv('<circle r="70" fill="url(#glowg)" class="iglow" opacity="0"/>' + ISS.replace('<g>', '<g transform="scale(1.5)">', 1), "iv", 0, -400).replace('class="iv"', 'class="iv" id="iss2"'),
     ]
wsvg = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0"><g id="camw">{"".join(W)}</g></svg>'

# ---------------- Ebene M (Karte) ----------------
g = geo
def ilab(key, name, dx, dy, anchor="start"):
    p = g[key]
    return inv(f'<circle r="9" fill="#19C6B4" stroke="#fff" stroke-width="3"/><text x="{dx}" y="{dy}" text-anchor="{anchor}" font-family="JBM" font-weight="800" font-size="22" fill="#0B0B10" paint-order="stroke" stroke="#fff" stroke-width="5">{name}</text>', "iv isl", p["x"], p["y"])
def tlab(key, name, size=26):
    p = g[key]
    return inv(f'<text x="0" y="0" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="{size}" fill="#5D616B" letter-spacing="2">{name}</text>', "iv mlab", p["x"], p["y"])
streaks = ''.join(f'<g class="stk"><line class="stl" x1="0" y1="0" x2="0" y2="0" stroke="#FFB347" stroke-linecap="round"/><circle class="sth" r="1" fill="#FFF4C2"/></g>' for _ in range(9))
M = [f'<rect x="-3000" y="-3000" width="6000" height="6000" fill="#CFE9F6"/>',
     f'<path d="{g["land"]}" fill="#F7F2E6" stroke="#2B2D35" stroke-width="1.4" vector-effect="non-scaling-stroke"/>',
     '<ellipse id="zone" cx="-20" cy="20" rx="170" ry="120" fill="#7B3FE4" opacity="0"/>',
     '<circle id="ring" cx="0" cy="0" r="268.8" fill="none" stroke="#7B3FE4" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>',
     '<g id="rays">' + ''.join(f'<line class="ray" x1="0" y1="0" x2="{g[k]["x"]}" y2="{g[k]["y"]}" stroke="#19C6B4" stroke-dasharray="6 6" vector-effect="non-scaling-stroke" stroke-width="2.5" opacity="0"/>' for k in ("ducie", "motunui", "maher")) + '</g>',
     tlab("nz", "NEUSEELAND"), tlab("sa", "SÜDAMERIKA"), inv('<text x="0" y="0" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="26" fill="#5D616B" letter-spacing="2">ANTARKTIS</text>', "iv mlab", 190, 395),
     inv('<text x="0" y="0" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="30" fill="#2C6E96" letter-spacing="6" opacity=".8">SÜDPAZIFIK</text>', "iv mlab", -60, -140),
     ilab("ducie", "DUCIE", 14, -10), ilab("motunui", "MOTU NUI", 14, -10), ilab("maher", "MAHER", 14, 26),
     f'<g id="streaks">{streaks}</g>',
     inv('<circle r="34" fill="none" stroke="#7B3FE4" stroke-width="3" class="pring"/><circle r="13" fill="#7B3FE4" stroke="#fff" stroke-width="4"/>'
         '<text x="22" y="-20" font-family="JBM" font-weight="800" font-size="26" fill="#7B3FE4" paint-order="stroke" stroke="#fff" stroke-width="6">POINT NEMO</text>', "iv", 0, 0).replace('class="iv"', 'class="iv" id="pin"'),
     ]
msvg = f'<svg id="msvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0;opacity:0"><g id="camm">{"".join(M)}</g></svg>'

# ---------------- Ebene T (Tiefe) ----------------
def fy(x):  # Meeresboden
    return 4000 + 18 * __import__("math").sin(x / 310) + 9 * __import__("math").sin(x / 97 + 1)
floor = "M-30000 4000 " + " ".join(f"L{x} {fy(x):.1f}" for x in range(-12000, 12001, 120)) + " L30000 4000 L30000 9000 L-30000 9000 Z"
mount = "M-2700 4010 L-2100 3500 L-1700 3300 L-1250 2600 L-900 2350 L-520 1700 L-260 1380 L0 1038 L190 1290 L470 1500 L780 2050 L1180 2300 L1500 2900 L1950 3300 L2400 3650 L2800 4010 Z"
deb = []
big = [(3050, "tank"), (3380, "panel"), (3700, "mod"), (4020, "nozz"), (4330, "panel2")]
def debris(kind, s=1.0):
    if kind == "tank": return f'<g transform="scale({s})"><rect x="-60" y="-28" width="120" height="56" rx="26" fill="#9AA0AA" stroke="#0B0B10" stroke-width="3"/><path d="M-30 -28 V28 M10 -28 V28" stroke="#6E7480" stroke-width="3"/></g>'
    if kind in ("panel", "panel2"): return f'<g transform="scale({s}) rotate({-14 if kind=="panel" else 9})"><rect x="-70" y="-22" width="140" height="44" fill="#2F4E8F" stroke="#0B0B10" stroke-width="3"/><path d="M-35 -22V22M0 -22V22M35 -22V22M-70 0H70" stroke="#6C8BD0" stroke-width="2"/></g>'
    if kind == "mod": return f'<g transform="scale({s}) rotate(8)"><path d="M-70 30 L-70 -20 L-30 -40 L60 -40 L70 -10 L50 30 Z" fill="#C9CDD6" stroke="#0B0B10" stroke-width="3"/><circle cx="10" cy="-6" r="12" fill="#5D616B" stroke="#0B0B10" stroke-width="2.5"/></g>'
    return f'<g transform="scale({s}) rotate(-20)"><path d="M-20 -30 L20 -30 L44 34 L-44 34 Z" fill="#7A7F8C" stroke="#0B0B10" stroke-width="3"/><rect x="-22" y="-44" width="44" height="16" fill="#9AA0AA" stroke="#0B0B10" stroke-width="2.5"/></g>'
for x, k in big:
    deb.append(f'<g class="bdeb" data-x="{x}" data-y="{fy(x)-22:.0f}">{debris(k)}</g>')
small = []
for i in range(64):
    x = random.uniform(2500, 5600); k = random.choice(["tank", "panel", "mod", "nozz"])
    small.append(f'<g class="sdeb" data-x="{x:.0f}" data-y="{fy(x)-8:.0f}">{debris(k, random.uniform(.22, .42))}</g>')
bio = ''.join(f'<circle class="bio" cx="{random.uniform(-700,700):.0f}" cy="{random.uniform(1050,3900):.0f}" r="3" fill="#6FF0E0"/>' for _ in range(40))
T = ['''<defs><linearGradient id="colg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="4000">
<stop offset="0" stop-color="#7FCBEB"/><stop offset=".05" stop-color="#3B88B5"/><stop offset=".25" stop-color="#0D2645"/><stop offset=".6" stop-color="#070D1E"/><stop offset="1" stop-color="#04060E"/></linearGradient>
<linearGradient id="skyt" gradientUnits="userSpaceOnUse" x1="0" y1="-900" x2="0" y2="0"><stop offset="0" stop-color="#3B4E80"/><stop offset="1" stop-color="#F4B98C"/></linearGradient>
<radialGradient id="lampg"><stop offset="0" stop-color="#E9DEFF" stop-opacity=".55"/><stop offset="1" stop-color="#E9DEFF" stop-opacity="0"/></radialGradient></defs>''',
     '<rect x="-30000" y="-3000" width="60000" height="3000" fill="url(#skyt)"/>',
     '<rect x="-30000" y="0" width="60000" height="4200" fill="url(#colg)"/>',
     f'<g id="biog">{bio}</g>',
     '<path id="twave" d="" fill="none" stroke="#BFE6F4" stroke-width="2"/>',
     '<g id="mountg" opacity="0"><path d="' + mount + '" fill="#4A4F5C" stroke="#AEB5C3" stroke-width="3" vector-effect="non-scaling-stroke"/>'
     '<path d="M-260 1380 L0 1038 L190 1290 L60 1250 L-60 1330 Z" fill="#6A7080"/></g>',
     f'<path d="{floor}" fill="#2A2620" stroke="#7E6E58" stroke-width="2" vector-effect="non-scaling-stroke"/>',
     '<line id="wabove" x1="0" y1="0" x2="0" y2="1038" stroke="#C9B2FF" stroke-width="3" stroke-dasharray="10 8" vector-effect="non-scaling-stroke" opacity="0"/>',
     '<g id="depl">' + ''.join(f'<line class="dl" data-k="{k}" x1="-30000" y1="{y}" x2="30000" y2="{y}" stroke="#fff" stroke-opacity=".55" stroke-width="2" stroke-dasharray="14 10" vector-effect="non-scaling-stroke" opacity="0"/>' for k, y in enumerate((200, 1000))) + '</g>',
     inv('<text x="0" y="-12" font-family="JBM" font-weight="800" font-size="22" fill="#fff">200 M · DÄMMRIG</text>', "iv tl", 40, 200),
     inv('<text x="0" y="-12" font-family="JBM" font-weight="800" font-size="22" fill="#fff">1.000 M · STOCKDUNKEL · 4 °C</text>', "iv tl", 40, 1000),
     inv('<text x="0" y="40" font-family="JBM" font-weight="800" font-size="22" fill="#E6D6B4">≈ 4.000 M · MEERESBODEN</text>', "iv tl", 40, 4000),
     inv('<path d="M0 -26 V-6 M-8 -18 H8" stroke="#fff" stroke-width="3"/><text x="16" y="-30" font-family="JBM" font-weight="800" font-size="24" fill="#fff">ZUGSPITZE 2.962 M</text>', "iv tl", 0, 1038).replace('class="iv tl"', 'class="iv tl" id="zlab"'),
     inv('<text x="14" y="0" font-family="JBM" font-weight="800" font-size="22" fill="#C9B2FF">≈ 1.000 M WASSER DARÜBER</text>', "iv tl", 0, 520).replace('class="iv tl"', 'class="iv tl" id="wlab"'),
     '<g id="debg">' + "".join(deb) + "".join(small) + '</g>',
     inv('<path d="M0 0 V-2000" stroke="#C9CDD6" stroke-width="1.5" opacity=".5"/><ellipse cx="0" cy="70" rx="46" ry="90" fill="url(#lampg)"/><circle r="26" fill="#7B3FE4" opacity=".35"/><circle r="15" fill="#7B3FE4" stroke="#fff" stroke-width="3.5"/><circle cx="-4" cy="-4" r="4" fill="#fff" opacity=".8"/>', "iv", 0, 0).replace('class="iv"', 'class="iv" id="probe"'),
     inv(BOAT, "iv", 0, 0).replace('class="iv"', 'class="iv" id="tboat"'),
     ]
tsvg = f'<svg id="tsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0;opacity:0"><g id="camt">{"".join(T)}</g></svg>'

stage.append(mm(wsvg + msvg + tsvg, 40, 440, 1000, 800, A("n1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
def big(inner, i, o, d=0.0, sub="", top=470, col="#FFFFFF", sfx="none"):
    s_ = f'<div class="mono" style="text-align:center;font-size:28px;font-weight:800;color:#0B0B10;margin-top:6px;background:rgba(255,255,255,.92);border-radius:8px;padding:3px 12px">{sub}</div>' if sub else ""
    stage.append(el(f'<div class="col"><div class="num" style="font-size:150px;color:{col};white-space:nowrap;text-align:center;text-shadow:0 0 22px rgba(0,0,0,.55),0 4px 10px rgba(0,0,0,.4)">{inner}</div>{s_}</div>',
                    40, top, A(i, o, d) + f' data-sfx="{sfx}"', 1000, CENTER))

big(f'{cnt(2700, "n2@rund", 0, 0)}&nbsp;KM', "n2@rund", "n3@Raumstation", -0.15, "BIS ZUM NÄCHSTEN LAND")
big(f'{cnt(400, "n3@gut", 0, 0)}&nbsp;KM', "n3@gut", "n4", -0.15, "BIS ZUR ISS – SENKRECHT NACH OBEN", col="#E2D4FF")
cmk("📍 POINT NEMO · SÜDPAZIFIK", "n4@Point", "n5", -0.1)
cmk("RUNDHERUM 2.700 KM BIS ZUM LAND", "n5@weiter", "n6", -0.1, "#0E8C7F")
stage.append(el('<div class="col"><div class="num" style="font-size:150px;color:#fff;white-space:nowrap;text-shadow:0 0 22px rgba(0,0,0,.6)"><span id="dep">0</span>&nbsp;M</div>'
                '<div class="mono" style="font-size:28px;font-weight:800;color:#0B0B10;margin-top:6px;background:rgba(255,255,255,.92);border-radius:8px;padding:3px 12px">TIEFE</div></div>',
                40, 1030, A("n6@Nach", "n9", -0.2) + ' data-sfx="none"', 1000, CENTER))
cmk("ZUGSPITZE: KOMPLETT UNTER WASSER", "n9@Zugspitze", "n10", 0.1)
cmk("🛰️ TRÜMMER AUS DEM WELTALL", "n10@Trümmer", "n11", -0.1, "#B4561F")
big("SEIT&nbsp;1971", "n11@Seit", "n12", -0.1, "RAUMSCHIFF-FRIEDHOF IM SÜDPAZIFIK", col="#7B3FE4")
cmk("✓ HIER TRIFFT ES NIEMANDEN", "n12@niemanden", "n13", -0.3, "#0E8C7F")
cmk("🔥 VIELES VERGLÜHT", "n13@verglüht", "n13@große", -0.1, "#C2410C")
cmk("GROSSE TEILE STÜRZEN INS MEER", "n13@große", "n14", 0.0, "#2C6E96")
big(f'{cnt(260, "n14@über", 0, 0)}+', "n14@über", "n15", -0.15, "RAUMFAHRZEUGE · RESTE AM BODEN")
big("2030", "n15@2030", "end", -0.15, "AUCH DIE ISS – NACH HEUTIGEM PLAN", col="#E2D4FF")
stage.append(el('<div class="note mono" style="font-size:18px">SCHEMATISCH · NICHT MASSSTÄBLICH</div>', 40, 1206, A("n2@rund", "n4", 0.4) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-end;padding-right:18px"))
stage.append(el('<div class="note mono" style="font-size:18px">SCHEMATISCH · NICHT MASSSTÄBLICH</div>', 40, 452, A("n9", "n15", 0.2) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-end;padding-right:18px"))
stage.append(el('<div class="note mono" style="font-size:16px">KARTE: NATURAL EARTH · ABSTANDSTREU UM POINT NEMO</div>', 40, 452, A("n4", "n6", 0.3) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-start;padding-left:18px"))

PANJS = dict(
 camw=[("n1", -1, 0, -95, 2.2), ("n1@Wasser", 0.6, 0, -95, 2.7), ("n2@nächsten", 0.0, 0, -95, 2.7), ("n2@rund", 0.5, 1420, -170, 0.30),
       ("n3@Raumstation", -0.1, 1420, -170, 0.30), ("n3@dich", 0.2, 700, -230, 0.42), ("n4", 0.0, 700, -230, 0.42), ("n12", 0.0, 700, -230, 0.42),
       ("n12", 0.02, -150, -70, 3.6), ("n13@Sturz", 0.4, -150, -55, 4.2), ("n14", 0.5, -150, -55, 4.2), ("n14", 0.52, -100, -280, 1.05), ("end", 0.0, -60, -240, 1.15)],
 camm=[("n4", -0.4, 0, 0, 0.42), ("n4@Nemo", 0.2, 0, 0, 0.62), ("n5", 0.0, 0, 0, 0.66), ("n6@Und", 0.0, 0, 0, 0.7), ("n6@dir", 0.25, 0, 0, 9.0),
       ("n10", 0.0, 0, 0, 9.0), ("n10", 0.02, 0, -110, 0.5), ("n11@Raumstationen", 0.0, 0, -110, 0.62), ("n12@niemanden", 0.6, 0, -110, 0.6)],
 camt=[("n6@Und", 0.0, 0, 40, 2.2), ("n6@Nach", 0.0, 0, 120, 1.6), ("n7", -0.2, 0, 330, 1.0), ("n7@stockdunkel", 0.0, 0, 1080, 0.9),
       ("n8@Boden", -0.25, 0, 3880, 0.9), ("n9", 0.0, 0, 3880, 0.9), ("n9@Zugspitze", 0.0, 400, 2050, 0.168), ("n9@versinken", 0.35, 400, 2050, 0.168),
       ("n10@unten", 0.15, 3700, 3820, 0.95), ("n11", 0.0, 3700, 3820, 0.95), ("n13", 0.0, 3700, 3820, 0.95), ("n13", 0.02, 4000, 3700, 0.36), ("n15", 0.0, 4100, 3760, 0.42)],
 probe=[("n6@Nach", 0.0, 0), ("n6@dämmrig", 0.15, 200), ("n7@stockdunkel", 0.0, 1000), ("n8@Boden", -0.15, 3978)],
)
