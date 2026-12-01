# ================= Bühne "Pfahl & Zaun im Schnee" (durchgehende SVG-Kamera, Hauptdarsteller: Zunge) =================
import math
CENTER = "display:flex;justify-content:center"
AMB = "#E8A33D"; PINK = "#F08A9A"; PINKD = "#C9566B"; ICE = "#DDF4FF"; ICEL = "#7CC7E8"; WOOD = "#C99A62"; WOODD = "#8B6239"
G = []
G.append(f'''<defs>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6E7480"/><stop offset=".35" stop-color="#D9DDE4"/><stop offset=".55" stop-color="#F4F6F9"/><stop offset="1" stop-color="#7D8490"/></linearGradient>
<linearGradient id="coldtint" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7CC7E8" stop-opacity=".45"/><stop offset=".5" stop-color="#BFE8F7" stop-opacity=".15"/><stop offset="1" stop-color="#7CC7E8" stop-opacity=".45"/></linearGradient>
<radialGradient id="warm"><stop offset="0" stop-color="{AMB}" stop-opacity=".45"/><stop offset="1" stop-color="{AMB}" stop-opacity="0"/></radialGradient>
<pattern id="mhatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#9AA0AA" stroke-width="2"/></pattern>
<pattern id="icehatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><line x1="0" y1="0" x2="0" y2="14" stroke="{ICEL}" stroke-width="2.4" opacity=".6"/></pattern>
<clipPath id="iceclip"><rect id="iceclipr" x="520" y="-500" width="0" height="1000"/></clipPath>
</defs>''')
# Boden / Schnee
G.append(f'<path d="M-800 720 Q-300 700 200 716 T1200 712 T2000 718 V1400 H-800 Z" fill="#fff" stroke="{ICEL}" stroke-width="3"/>')
G.append(f'<path d="M-800 760 Q-200 748 400 758 T1800 754" fill="none" stroke="#D6EEF7" stroke-width="2"/>')
# Metallpfahl (Laterne)
pole = (f'<rect x="300" y="-420" width="60" height="1140" fill="url(#metal)" stroke="#2B2D35" stroke-width="3"/>'
        f'<rect id="coldpole" x="300" y="-420" width="60" height="1140" fill="url(#coldtint)" opacity="0"/>'
        f'<rect x="286" y="690" width="88" height="34" rx="6" fill="#8A909B" stroke="#2B2D35" stroke-width="3"/>'
        f'<path d="M316 -420 V700" stroke="#fff" stroke-width="5" opacity=".55"/>'
        + "".join(f'<path class="frost" d="M{302+(k*13)%54} {160+k*47} l4 -4 m-4 0 l4 4" stroke="#fff" stroke-width="2" opacity="0"/>' for k in range(10)))
G.append(f'<g id="pole">{pole}</g>')
# Holzzaun
def plank(x, y, w, h):
    gr = "".join(f'<path d="M{x+8} {y+6+k*h/4:.0f} q{w/3:.0f} {-4+k*3} {w-16} 0" stroke="{WOODD}" stroke-width="1.6" fill="none" opacity=".55"/>' for k in range(3))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{WOOD}" stroke="{WOODD}" stroke-width="3"/>{gr}'
fence = plank(640, 300, 700, 44) + plank(640, 520, 700, 44)
for px in (700, 900, 1100, 1300):
    gr = "".join(f'<path d="M{px+10+k*12} 150 q{(-1)**k*5} 280 0 560" stroke="{WOODD}" stroke-width="1.6" fill="none" opacity=".5"/>' for k in range(4))
    fence += f'<path d="M{px} 160 L{px+35} 128 L{px+70} 160 V720 H{px} Z" fill="{WOOD}" stroke="{WOODD}" stroke-width="3"/>{gr}'
G.append(f'<g id="fence">{fence}</g>')
# Wärme-Teilchen
G.append("".join(f'<circle class="heat" r="{3.2 if k%3 else 4.2}" fill="{AMB}" opacity="0"/>' for k in range(28)))
# Zunge (lokal: Spitze bei 0,0, zeigt nach links)
def tongue(i, flip=False):
    tf = ' transform="scale(-1 1)"' if flip else ""
    drops = "".join(f'<circle class="drop{i}" cx="{18+k*26}" cy="{-24+(k%2)*5}" r="{3.4-(k%3)*0.6:.1f}" fill="#9FE6DE" stroke="#19C6B4" stroke-width="1"/>' for k in range(7))
    return (f'<g id="tg{i}"><g{tf}>'
            f'<ellipse cx="80" cy="0" rx="120" ry="70" fill="url(#warm)" class="tglow" opacity="0"/>'
            f'<path d="M188 -46 Q230 -50 236 0 Q230 50 188 46" fill="#E5636F" stroke="#2B2D35" stroke-width="3"/>'
            f'<path d="M0 0 C0 -24 18 -32 60 -32 L196 -32 L196 32 L60 32 C18 32 0 24 0 0 Z" fill="{PINK}" stroke="#2B2D35" stroke-width="3"/>'
            f'<path d="M30 2 H170" stroke="{PINKD}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M-3 -12 Q-7 0 -3 12" stroke="#19C6B4" stroke-width="4" fill="none" class="film{i}"/>'
            f'{drops}</g></g>')
G.append(tongue(0)); G.append(tongue(1, True))
# Eis-Kristall an der Kontaktstelle (Makro)
star = " ".join(f"{362+(26 if k%2==0 else 12)*math.cos(k*math.pi/6):.1f},{360+(26 if k%2==0 else 12)*math.sin(k*math.pi/6):.1f}" for k in range(12))
G.append(f'<g id="icem" opacity="0"><polygon points="{star}" fill="{ICE}" stroke="{ICEL}" stroke-width="2"/>'
         f'<path d="M362 338 V382 M343 349 L381 371 M343 371 L381 349" stroke="{ICEL}" stroke-width="1.6"/></g>')
# Mikro-Szene (an der Kontaktstelle, 1000x800 Mikro-Einheiten = 40x32 Welt)
bumps = "M-560 -460 H-170 " + "".join(f"V{-400+k*110} a40 40 0 0 1 0 80 " for k in range(8)) + "V460 H-560 Z"
notch = "M560 -460 H150 " + "".join(f"V{-360+k*120} l55 30 l-55 30 " for k in range(7)) + "V460 H560 Z"
icep = "M-170 -460 H205 V460 H-170 Z"
micro = (f'<rect x="-560" y="-460" width="1120" height="920" fill="#FCFCFD"/>'
         f'<rect x="-170" y="-460" width="375" height="920" fill="#9FE6DE" opacity=".55"/>'
         f'<path d="{icep}" fill="{ICE}" stroke="{ICEL}" stroke-width="5" clip-path="url(#iceclip)"/>'
         f'<path d="{icep}" fill="url(#icehatch)" clip-path="url(#iceclip)"/>'
         f'<path d="{bumps}" fill="{PINK}" stroke="#2B2D35" stroke-width="7"/>'
         f'<path d="{notch}" fill="#C9CED6" stroke="#2B2D35" stroke-width="7"/><path d="{notch}" fill="url(#mhatch)" opacity=".7"/>'
         f'<text x="-370" y="-290" text-anchor="middle" font-family="JBM" font-weight="800" font-size="52" fill="#fff" stroke="#2B2D35" stroke-width="2">ZUNGE</text>'
         f'<text x="370" y="-290" text-anchor="middle" font-family="JBM" font-weight="800" font-size="52" fill="#fff" stroke="#2B2D35" stroke-width="2">METALL</text>'
         f'<text id="mlab" x="18" y="-200" text-anchor="middle" font-family="JBM" font-weight="800" font-size="52" fill="#19C6B4">SPUCKE</text>')
G.append(f'<g id="micro" opacity="0" transform="translate(362 360) scale(0.04)">{micro}</g>')
# Becher mit lauwarmem Wasser
cup = (f'<g id="cup" opacity="0"><g transform="rotate(-35 420 230)"><path d="M392 190 H452 L446 262 H398 Z" fill="#fff" stroke="#2B2D35" stroke-width="3"/>'
       f'<path d="M396 205 H448 L446 230 H398 Z" fill="#9FE6DE"/></g></g>'
       f'<path id="stream" d="M392 214 Q372 260 366 350" stroke="#7FD8CF" stroke-width="7" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
       + "".join(f'<circle class="wdrop" r="2.6" fill="#7FD8CF" opacity="0"/>' for _ in range(10)))
G.append(cup)
world = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0"><g id="camg">{"".join(G)}</g></svg>'
flakes = "".join(f'<div class="flake" data-k="{k}" style="left:{(k * 137) % 960 + 10}px">✻</div>' for k in range(16))
temp = (f'<div id="tempbox" class="row" style="position:absolute;left:34px;top:26px;gap:14px;opacity:0">'
        f'<svg width="46" height="150" viewBox="0 0 46 150"><rect x="14" y="6" width="18" height="110" rx="9" fill="#fff" stroke="{INK}" stroke-width="4"/>'
        f'<rect id="merc" x="19" y="40" width="8" height="80" rx="4" fill="{TQ}"/><circle cx="23" cy="128" r="16" fill="{TQ}" stroke="{INK}" stroke-width="4" id="bulb"/></svg>'
        f'<div><div id="tempnum" class="num" style="font-size:150px;color:#19C6B4">0°</div><div class="note mono" style="display:inline-block">BEISPIEL</div></div></div>')
qm = '<div id="qm" class="qbig" style="left:430px;top:150px;opacity:0;font-size:200px">?</div>'
panel = world + flakes + temp + qm
stage.append(mm(panel, 40, 440, 1000, 800, A("s1", "end", -0.6) + ' data-sfx="none"'))

def omk(text, x, y, i, o, d=0.0, col=PUR):
    stage.append(f'<div class="el mk" {A(i, o, d)} style="left:{x}px;top:{y}px;gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:30px">{text}</span></div>')
omk("❄ EIS AUS SPUCKE", 380, 1172, "s2@Eis", "s3", -0.1, "#2E9CC8")
omk("WARM + NASS", 430, 1172, "s3@warm", "s4", -0.1, "#B87A1F")
heat = (f'<div class="gcard" style="width:700px;padding:22px 30px"><div class="mono" style="font-size:24px;font-weight:800;color:#5D616B">WÄRMELEITUNG</div>'
        f'<div class="row" style="gap:18px;margin-top:10px"><div class="mono" style="width:120px;font-size:26px;font-weight:800">METALL</div><div style="height:34px;width:390px;border-radius:8px;background:#8A909B" class="gbar2" id="hbm"></div></div>'
        f'<div class="row" style="gap:18px;margin-top:10px"><div class="mono" style="width:120px;font-size:26px;font-weight:800;color:{WOODD}">HOLZ</div><div style="height:34px;width:4px;border-radius:2px;background:{WOOD}"></div></div>'
        f'<div class="num" style="font-size:96px;color:#7B3FE4;margin-top:6px;letter-spacing:-3px;white-space:nowrap">ÜBER {cnt(100,"s4@leitet",0,0.2)}×</div></div>')
stage.append(el(heat, 0, 880, A("s4@leitet", "s5", -0.1) + ' data-sfx="glass"', 1080, CENTER))
omk("WÄRME FLIESST INS METALL", 290, 1172, "s5@Wärme", "s6", -0.1, "#B87A1F")
omk("ZUNGE ZU LANGSAM", 360, 1172, "s6", "s7", 0.25, PINKD)
stage.append(el('<div class="stamp mono" style="font-size:56px;color:#2E9CC8;border-color:#2E9CC8">❄ GEFROREN</div>', 40, 1080, A("s7@gefriert", "s8", -0.05), 1000, CENTER))
stage.append(el('<div class="note mono" style="font-size:22px">🔍 STARK VERGRÖSSERT</div>', 40, 1180, A("s8", "s10", 0.6) + ' data-sfx="none"', 1000, CENTER))
stage.append(el('<div class="stamp mono" style="font-size:56px">FEST VERBUNDEN</div>', 40, 1060, A("s9@verbindet", "s10", -0.05), 1000, CENTER))
omk("✓ SPUCKE BLEIBT FLÜSSIG", 290, 1172, "s11@warm", "s12", -0.1, TQ)
stage.append(el('<div class="stamp mono" style="font-size:60px">✕ NICHT ZIEHEN!</div>', 40, 1060, A("s13@Nicht", "s14", -0.05), 1000, CENTER))
omk("LAUWARMES WASSER", 370, 1172, "s14@Lauwarmes", "s14@taut", -0.1, TQ)
omk("✓ FREI", 470, 1172, "s14@frei", "end", -0.1, TQ)
stage.append(el('<div class="note mono">ILLUSTRATION · SCHEMATISCH</div>', 60, 1206, A("s2", "s14@Lauwarmes", 0.3) + ' data-sfx="none"'))

cam = [("s1", 0, 420, 380, 1.0), ("s2", -0.1, 420, 380, 1.0), ("s2", 0.6, 420, 360, 2.6),
       ("s4", -0.1, 420, 360, 2.6), ("s4", 0.6, 470, 390, 1.0),
       ("s5", -0.1, 470, 390, 1.0), ("s5", 0.8, 380, 360, 3.4),
       ("s8", -0.1, 380, 360, 3.4), ("s8", 1.1, 362, 360, 25.0),
       ("s10", -0.15, 362, 360, 25.0), ("s10", 0.9, 700, 370, 2.4),
       ("s12", -0.15, 700, 370, 2.4), ("s12", 0.7, 400, 330, 2.4), ("end", 0, 400, 330, 2.4)]
PANJS = dict(cam=cam)
