# ================= Bühne "Schiff aus Stahl" (14.12.2026) =================
# Ein durchgehendes Wasserbecken im Querschnitt (SCHEMATISCH) mit SVG-Kamera.
# Welt: Wasseroberfläche y=0, Grund y=900. Knete bei x=-900, Nagel bei x=0, Containerschiff bei x=1400 (Länge 1400 Welt-Einheiten).
CENTER = "display:flex;justify-content:center"
G = ['''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DCE8F7"/><stop offset="1" stop-color="#F4F8FC"/></linearGradient>
<linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FD3E6" stop-opacity=".5"/><stop offset="1" stop-color="#2D7FA8" stop-opacity=".78"/></linearGradient>
<linearGradient id="hullg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A4F5C"/><stop offset=".6" stop-color="#2B2D35"/><stop offset=".61" stop-color="#B23A3A"/><stop offset="1" stop-color="#8C2B2B"/></linearGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9AA1AE"/><stop offset=".5" stop-color="#D5D9E1"/><stop offset="1" stop-color="#7A808C"/></linearGradient>
<pattern id="hatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#19C6B4" fill-opacity=".35"/><path d="M0 0.5H12" stroke="#0E8C7F" stroke-width="2.4"/></pattern>
<marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#19C6B4"/></marker>
</defs>''',
     '<rect x="-4000" y="-3000" width="10000" height="3000" fill="url(#sky)"/>',
     '<rect x="-4000" y="900" width="10000" height="600" fill="#E8D9B0"/><path d="M-4000 900 ' + " ".join(f"Q{x+50} 890 {x+100} 900" for x in range(-4000, 6000, 100)) + ' V1500 H-4000 Z" fill="#E2CF9C"/>']
# Steine am Grund
import random
rnd = random.Random(3)
G.append("".join(f'<ellipse cx="{rnd.uniform(-3000,4500):.0f}" cy="{902+rnd.uniform(0,8):.0f}" rx="{rnd.uniform(8,22):.0f}" ry="{rnd.uniform(5,10):.0f}" fill="#C9B47E"/>' for _ in range(60)))
# ---- Knete ----
ball = '<g id="ball"><circle r="58" fill="#7B3FE4" stroke="#0B0B10" stroke-width="4"/><path d="M-18 -22 q10 -8 22 -4" stroke="#fff" stroke-width="5" fill="none" opacity=".5" stroke-linecap="round"/></g>'
BOWL_SUB = "M-92 0 L-86 30 Q-80 52 0 52 Q80 52 86 30 L92 0 Z"
bowl = ('<g id="bowl" opacity="0"><path id="bowlsub" d="' + BOWL_SUB + '" fill="url(#hatch)" opacity="0"/>'
        '<path d="M-110 -30 Q-104 52 0 52 Q104 52 110 -30 L94 -30 Q90 36 0 36 Q-90 36 -94 -30 Z" fill="#7B3FE4" stroke="#0B0B10" stroke-width="4"/>'
        '<g id="coin" opacity="0"><ellipse cx="0" cy="22" rx="34" ry="12" fill="#F2C94C" stroke="#0B0B10" stroke-width="3"/><ellipse cx="0" cy="14" rx="34" ry="12" fill="#FFD966" stroke="#0B0B10" stroke-width="3"/></g>'
        '<g id="arrowsB" opacity="0">' + "".join(f'<line class="arB" data-x="{x}" x1="{x}" y1="150" x2="{x}" y2="70" stroke="#19C6B4" stroke-width="12" marker-end="url(#ah)"/>' for x in (-60, 0, 60)) + '</g></g>')
G.append(f'<g transform="translate(-900 0)">{ball}{bowl}</g>')
# ---- Nagel ----
nail = ('<g id="nail"><rect x="-22" y="-8" width="44" height="12" rx="3" fill="url(#steel)" stroke="#0B0B10" stroke-width="3"/>'
        '<path d="M-7 4 L7 4 L7 70 L0 86 L-7 70 Z" fill="url(#steel)" stroke="#0B0B10" stroke-width="3"/></g>')
G.append(f'<g id="nailw" transform="scale(1.8)">{nail}</g>')
G.append('<g id="bubbles">' + "".join(f'<circle class="bub" r="{rnd.uniform(3,8):.1f}" fill="none" stroke="#fff" stroke-width="2" opacity="0"/>' for _ in range(16)) + '</g>')
G.append('<g id="ncube" opacity="0"><rect x="70" y="850" width="34" height="34" fill="url(#hatch)" stroke="#0E8C7F" stroke-width="2.5"/></g>')
# ---- Schiff ----
HULL = "M-700 -90 L640 -90 L705 -70 L668 80 L-640 80 L-700 10 Z"
SUB = "M-700 10 L-640 80 L668 80 L688 0 L-700 0 Z"
cont = []
cols = ["#7B3FE4", "#19C6B4", "#E5484D", "#F2A93B", "#5D6372", "#2D7FA8"]
k = 0
for x in range(-520, 600, 64):
    for tier in range(4):
        k += 1; c = cols[(k * 7 + tier * 3) % len(cols)]
        cont.append(f'<rect class="ct" data-tier="{tier}" data-x="{x}" x="{x}" y="{-90-40*(tier+1)}" width="60" height="38" rx="3" fill="{c}" stroke="#0B0B10" stroke-width="2"/>')
extra = []
for x in range(-520, 600, 64):
    k += 1; c = cols[(k * 5) % len(cols)]
    extra.append(f'<rect class="cx" data-x="{x}" x="{x}" y="-290" width="60" height="38" rx="3" fill="{c}" stroke="#0B0B10" stroke-width="2" opacity="0"/>')
ship = ('<g id="ship" transform="translate(1400 0)">'
        f'<path id="sub" d="{SUB}" fill="url(#hatch)" opacity="0"/>'
        + "".join(cont) + "".join(extra) +
        '<rect x="-660" y="-290" width="90" height="200" fill="#F4F4F6" stroke="#0B0B10" stroke-width="3"/>' + "".join(f'<rect x="-650" y="{y}" width="70" height="14" fill="#2B3247"/>' for y in (-276, -246, -216)) +
        '<rect x="-640" y="-330" width="26" height="40" fill="#5D6372" stroke="#0B0B10" stroke-width="3"/>'
        f'<path d="{HULL}" fill="url(#hullg)" stroke="#0B0B10" stroke-width="4"/>'
        '<g id="xray" opacity="0"><path d="M-660 -74 L630 -74 L680 -56 L652 64 L-626 64 L-680 8 Z" fill="#EAF6FF" stroke="#0B0B10" stroke-width="3"/>'
        + "".join(f'<line x1="{x}" y1="-74" x2="{x}" y2="64" stroke="#9AA1AE" stroke-width="5"/>' for x in range(-520, 640, 130)) +
        '<text x="0" y="-4" text-anchor="middle" font-family="Unbounded" font-weight="700" font-size="60" fill="#2D7FA8">LUFT</text></g>'
        '<g id="draft">' + "".join(f'<line x1="660" y1="{y}" x2="690" y2="{y}" stroke="#fff" stroke-width="4"/>' for y in range(-40, 80, 20)) + '</g>'
        '<g id="arrowsS" opacity="0">' + "".join(f'<line class="arS" x1="{x}" y1="300" x2="{x}" y2="110" stroke="#19C6B4" stroke-width="22" marker-end="url(#ah)"/>' for x in range(-500, 600, 200)) + '</g>'
        '</g>')
G.append(ship)
G.append('<g id="len" opacity="0"><path d="M700 -420 V-380 M700 -400 H2105 M2105 -420 V-380" stroke="#7B3FE4" stroke-width="6" fill="none"/></g>')
# Wasser (halbtransparent vor allem, mit welliger Oberfläche)
G.append('<path id="water" d="" fill="url(#wat)"/>')
G.append('<path id="surf" d="" fill="none" stroke="#2D7FA8" stroke-width="4"/>')
world = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0"><g id="camg">{"".join(G)}</g></svg>'
stage.append(mm(world, 40, 440, 1000, 800, A("s1", "end", -0.6) + ' data-sfx="none"'))

# Waage (Bildschirm-Overlay oben in der Bühne)
bal = ('<svg width="620" height="300" viewBox="-310 -40 620 300" style="overflow:visible">'
       '<rect x="-8" y="10" width="16" height="230" fill="#5D6372"/><rect x="-80" y="236" width="160" height="16" rx="6" fill="#5D6372"/>'
       '<g id="beam"><rect x="-250" y="-6" width="500" height="12" rx="6" fill="#0B0B10"/><circle r="14" fill="#7B3FE4"/>'
       '<g id="panL" transform="translate(-230 0)"><line x1="0" y1="0" x2="-50" y2="110" stroke="#0B0B10" stroke-width="3"/><line x1="0" y1="0" x2="50" y2="110" stroke="#0B0B10" stroke-width="3"/><path d="M-70 110 H70 Q60 140 0 140 Q-60 140 -70 110 Z" fill="#D5D9E1" stroke="#0B0B10" stroke-width="3"/>'
       '<g id="lNail"><g transform="translate(0 70) rotate(90) scale(.55)"><rect x="-22" y="-8" width="44" height="12" rx="3" fill="#C9CDD6" stroke="#0B0B10" stroke-width="3"/><path d="M-7 4 L7 4 L7 70 L0 86 L-7 70 Z" fill="#C9CDD6" stroke="#0B0B10" stroke-width="3"/></g></g>'
       '<g id="lShip" opacity="0"><path d="M-60 90 L56 90 L62 92 L58 108 L-54 108 L-60 98 Z" fill="#2B2D35"/><rect x="-46" y="72" width="90" height="18" fill="#7B3FE4"/><rect x="-58" y="62" width="12" height="28" fill="#F4F4F6" stroke="#0B0B10" stroke-width="2"/></g></g>'
       '<g id="panR" transform="translate(230 0)"><line x1="0" y1="0" x2="-50" y2="110" stroke="#0B0B10" stroke-width="3"/><line x1="0" y1="0" x2="50" y2="110" stroke="#0B0B10" stroke-width="3"/><path d="M-70 110 H70 Q60 140 0 140 Q-60 140 -70 110 Z" fill="#D5D9E1" stroke="#0B0B10" stroke-width="3"/>'
       '<g id="rCube"><rect x="-10" y="90" width="20" height="20" fill="url(#hatch)" stroke="#0E8C7F" stroke-width="2.5"/></g>'
       '<g id="rBlock" opacity="0"><path d="M-62 64 H62 L56 110 H-56 Z" fill="#19C6B4" fill-opacity=".45" stroke="#0E8C7F" stroke-width="3"/></g></g>'
       '</g></svg>')
stage.append(el(f'<div id="bal" style="background:rgba(255,255,255,.88);border-radius:22px;padding:10px 0 4px;box-shadow:0 6px 16px rgba(26,31,51,.12)">{bal}</div>', 40, 470, 'data-in="s9" data-out="end" data-sfx="glass"', 1000, CENTER))
stage.append(el('<div class="col"><div class="num" style="color:#0B0B10;font-size:180px"><span id="c400">0</span>&nbsp;M</div><div class="mono" style="font-size:30px;font-weight:700;color:#7B3FE4">LÄNGE · GRÖSSTE CONTAINERSCHIFFE</div></div>', 40, 470, A("s2@400", "s3", -0.3) + ' data-sfx="stamp"', 1000, CENTER))
stage.append(el('<div class="col" style="background:rgba(255,255,255,.88);border-radius:22px;padding:14px 34px"><div class="num" style="color:#0B0B10;font-size:150px">2.000+</div><div class="mono" style="font-size:30px;font-weight:700;color:#7B3FE4">JAHRE · ARCHIMEDES</div></div>', 40, 480, A("s15@2000", "end", -0.4) + ' data-sfx="stamp"', 1000, CENTER))

def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
cmk("STAHL: ✕ SINKT", "s1@unter", "s2", -0.1, RED)
cmk("KLUMPEN: SINKT", "s4@sinkt", "s5", -0.1, RED)
cmk("SCHALE: SCHWIMMT ✓", "s5@schwimmt", "s6", -0.15, "#0E8C7F")
cmk("AUFTRIEB: WASSER DRÜCKT NACH OBEN", "s6@drückt", "s7", -0.1, "#0E8C7F")
cmk("MEHR VERDRÄNGT = MEHR AUFTRIEB", "s7@stärker", "s8", -0.2, "#0E8C7F")
cmk("KLEIN, ABER SCHWER", "s8@schwer", "s9", -0.15, RED)
cmk("NAGEL SCHWERER ALS SEIN WASSER", "s9@weniger", "s11", -0.2, RED)
cmk("RUMPF: HOHL, VOLLER LUFT", "s11@Luft", "s12", -0.2)
cmk("VERDRÄNGTES WASSER", "s12@Mengen", "s13", -0.2, "#0E8C7F")
cmk("✓ GLEICH SCHWER: SCHIFF = WASSER", "s13@genauso", "s14", -0.1, "#0E8C7F")
cmk("MEHR LADUNG → TIEFER", "s14@tiefer", "s15", -0.3)
stage.append(el('<div class="note mono" style="font-size:18px">SCHEMATISCH · NICHT MASSSTÄBLICH</div>', 40, 452, A("s3", "s15", 0.2) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-end;padding-right:18px"))

PANJS = dict(cam=[
 ("s1", -1, 0, -130, 1.5, 0), ("s1@sofort", 0.0, 0, 120, 1.5, 0), ("s1@unter", 0.2, 0, 560, 0.95, 0), ("s2", 0.0, 0, 560, 0.95, 0),
 ("s2@Schiff", -0.2, 1400, -80, 0.6, 0), ("s3", 0.0, 1400, -70, 0.6, 0), ("s4", -1.0, 1400, -60, 0.62, 0), ("s4", -0.2, -900, 400, 0.75, 0), ("s5", -0.2, -900, 400, 0.75, 0),
 ("s5@Schale", 0.0, -900, 10, 1.6, 0), ("s6", -0.2, -900, 40, 1.7, 0), ("s7", 0.0, -900, 40, 1.7, 0), ("s8", -0.9, -900, 40, 1.7, 0), ("s8", -0.1, 0, 820, 2.2, 0),
 ("s10", 0.4, 0, 820, 2.4, 0), ("s11", 0.0, 1150, -20, 1.0, 0), ("s12", 0.0, 1400, 0, 0.62, 0), ("s14", 0.0, 1400, -70, 0.6, 0),
 ("s15", 0.0, 1400, -70, 0.6, 0), ("s15@Archimedes", 0.0, 900, 60, 0.42, 0), ("end", 0.0, 900, 60, 0.4, 0)])
