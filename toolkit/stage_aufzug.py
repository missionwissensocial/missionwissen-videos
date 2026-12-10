# ================= Bühne "Aufzugseil reißt" =================
# Ein durchgehender Schacht-Querschnitt (SCHEMATISCH) mit SVG-Kamera, die der Kabine folgt.
# Welt: Stockwerk n hat Bodenhöhe y=(20-n)*240+400. Treibscheibe (0,-60), Begrenzer-Rad (200,-40), Schienen x=±150, Begrenzerseil x=200.
import json
CENTER = "display:flex;justify-content:center"
FL = 240
def fy(n): return (20 - n) * FL + 400
G = ['''<defs>
<linearGradient id="shg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#23262E"/><stop offset=".5" stop-color="#30343E"/><stop offset="1" stop-color="#23262E"/></linearGradient>
<pattern id="conc" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="#4A4F5C"/><circle cx="6" cy="7" r="1.6" fill="#5D6372"/><circle cx="18" cy="17" r="2.2" fill="#3F4450"/><circle cx="20" cy="5" r="1.2" fill="#626877"/></pattern>
<radialGradient id="lampw"><stop offset="0" stop-color="#FFF4DC"/><stop offset="1" stop-color="#F3D9A6"/></radialGradient>
<radialGradient id="sparkg"><stop offset="0" stop-color="#FFF7C2"/><stop offset=".5" stop-color="#FFB347"/><stop offset="1" stop-color="#FF5A1F" stop-opacity="0"/></radialGradient>
</defs>''',
     '<rect x="-3000" y="-600" width="6000" height="7000" fill="url(#conc)"/>',
     '<rect x="-230" y="-420" width="460" height="6200" fill="url(#shg)"/>',
     '<rect x="-230" y="-420" width="460" height="300" fill="#1B1D24"/>']
for n in range(0, 21):
    y = fy(n)
    G.append(f'<rect x="-3000" y="{y}" width="2770" height="26" fill="#5D6372"/><rect x="230" y="{y}" width="2770" height="26" fill="#5D6372"/>')
    G.append(f'<rect x="-82" y="{y-200}" width="164" height="200" fill="#2A2D35" stroke="#454A56" stroke-width="3"/><line x1="0" y1="{y-200}" x2="0" y2="{y}" stroke="#454A56" stroke-width="3"/>')
    G.append(f'<text x="-262" y="{y-70}" text-anchor="end" font-family="Unbounded" font-weight="600" font-size="64" fill="#8A8F99" class="fnum" data-n="{n}">{n}</text>')
for x in (-150, 150):
    G.append(f'<rect x="{x-6}" y="-200" width="12" height="6000" fill="#9AA1AE" stroke="#6B7280" stroke-width="2"/>')
    G.append("".join(f'<rect x="{x-14 if x<0 else x-2}" y="{y}" width="16" height="8" fill="#6B7280"/>' for y in range(-150, 5800, 160)))
# Treibscheibe + Maschine
G.append('<g id="sheave"><circle cx="0" cy="-60" r="78" fill="#5D6372" stroke="#0B0B10" stroke-width="4"/><circle cx="0" cy="-60" r="56" fill="#8A8F99" stroke="#0B0B10" stroke-width="3"/>'
         '<g id="spokes"><path d="M0 -116 V-4 M-56 -60 H56" stroke="#0B0B10" stroke-width="5"/></g><circle cx="0" cy="-60" r="10" fill="#0B0B10"/></g>')
G.append('<rect x="-190" y="-200" width="120" height="90" rx="10" fill="#6B7280" stroke="#0B0B10" stroke-width="3"/><text x="-130" y="-145" text-anchor="middle" font-family="JBM" font-weight="800" font-size="20" fill="#E6E8EE">MOTOR</text>')
# Begrenzerseil + Markierungen (Bewegung sichtbar)
G.append('<line id="grope" x1="200" y1="15" x2="200" y2="5600" stroke="#C9B2FF" stroke-width="4"/>')
G.append('<line id="gmarks" x1="200" y1="15" x2="200" y2="5600" stroke="#7B3FE4" stroke-width="8" stroke-dasharray="10 50"/>')
G.append(f'<circle cx="200" cy="5620" r="34" fill="#5D6372" stroke="#0B0B10" stroke-width="3"/>')
# Begrenzer-Rad: Ratschenring + drehende Scheibe mit 2 Fliehgewichten
teeth = "".join(f'<path d="M0 -64 L7 -54 L-7 -54 Z" transform="rotate({k*30})" fill="#0B0B10"/>' for k in range(12))
G.append(f'<g id="gov" transform="translate(200 -40)"><circle r="70" fill="#E6E8EE" stroke="#0B0B10" stroke-width="4"/>{teeth}'
         '<g id="gdisk"><circle r="50" fill="#B79BFF" stroke="#0B0B10" stroke-width="3"/>'
         '<g class="fw" data-s="1"><line x1="0" y1="0" x2="0" y2="-34" stroke="#0B0B10" stroke-width="5"/><circle cx="0" cy="-34" r="11" fill="#7B3FE4" stroke="#0B0B10" stroke-width="3"/></g>'
         '<g class="fw" data-s="-1"><line x1="0" y1="0" x2="0" y2="34" stroke="#0B0B10" stroke-width="5"/><circle cx="0" cy="34" r="11" fill="#7B3FE4" stroke="#0B0B10" stroke-width="3"/></g>'
         '<circle r="9" fill="#0B0B10"/></g>'
         '<text x="0" y="104" text-anchor="middle" font-family="JBM" font-weight="800" font-size="22" fill="#E6E8EE" id="govlab" opacity="0">RAD</text></g>')
# Tragseile (per JS gezeichnet)
G.append('<g id="ropes">' + "".join(f'<path class="rope" data-k="{k}" d="" fill="none" stroke="#C9CDD6" stroke-width="7" stroke-linecap="round"/>' for k in range(4)) + '</g>')
G.append('<g id="ropesUp">' + "".join(f'<path class="ropeu" data-k="{k}" d="" fill="none" stroke="#E5484D" stroke-width="7" stroke-linecap="round" opacity="0"/>' for k in range(4)) + '</g>')
# Kabine (lokal: Unterkante y=0)
person = ('<g id="pers" transform="translate(0 -20)"><circle cx="0" cy="-118" r="17" fill="#7B3FE4" stroke="#0B0B10" stroke-width="3"/>'
          '<path d="M-22 -96 Q0 -104 22 -96 L18 -40 L-18 -40 Z" fill="#7B3FE4" stroke="#0B0B10" stroke-width="3"/>'
          '<path d="M-12 -40 L-14 0 M12 -40 L14 0" stroke="#0B0B10" stroke-width="7" stroke-linecap="round"/>'
          '<g id="excl" opacity="0"><text x="30" y="-140" font-family="Unbounded" font-weight="700" font-size="44" fill="#E5484D">!</text></g></g>')
cab = ('<g id="cab"><rect x="-122" y="-212" width="244" height="16" fill="#5D6372" stroke="#0B0B10" stroke-width="3"/>'
       '<rect x="-120" y="-200" width="240" height="200" fill="url(#lampw)" stroke="#0B0B10" stroke-width="4" id="cabbody"/>'
       '<rect id="cabdark" x="-118" y="-198" width="236" height="196" fill="#0B0B10" opacity="0"/>'
       '<rect x="80" y="-150" width="22" height="34" rx="4" fill="#fff" stroke="#0B0B10" stroke-width="2"/><circle cx="91" cy="-140" r="4" fill="#7B3FE4"/><circle cx="91" cy="-126" r="4" fill="#9AA1AE"/>'
       + person +
       # Fangvorrichtung (Keile) an beiden Seiten unten
       '<g id="wedgeL"><path d="M-138 -46 L-126 -46 L-126 2 L-138 2 Z" fill="#E5484D" stroke="#0B0B10" stroke-width="2.5"/></g>'
       '<g id="wedgeR"><path d="M126 -46 L138 -46 L138 2 L126 2 Z" fill="#E5484D" stroke="#0B0B10" stroke-width="2.5"/></g>'
       '<rect x="-142" y="-50" width="20" height="56" fill="none" stroke="#0B0B10" stroke-width="2"/><rect x="122" y="-50" width="20" height="56" fill="none" stroke="#0B0B10" stroke-width="2"/>'
       # Hebel zum Begrenzerseil
       '<line x1="132" y1="-46" x2="132" y2="-140" stroke="#0B0B10" stroke-width="3"/>'
       '<g id="lever"><line x1="132" y1="-140" x2="200" y2="-140" stroke="#0B0B10" stroke-width="8" stroke-linecap="round"/><circle cx="200" cy="-140" r="9" fill="#7B3FE4" stroke="#0B0B10" stroke-width="3"/></g>'
       '<circle cx="132" cy="-140" r="7" fill="#0B0B10"/>'
       '</g>')
G.append(cab)
G.append('<g id="sparks">' + "".join(f'<circle class="spk" r="5" fill="url(#sparkg)" opacity="0"/>' for _ in range(28)) + '</g>')
world = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0"><g id="camg">{"".join(G)}</g><rect id="flash" x="0" y="0" width="1000" height="800" fill="#fff" opacity="0"/></svg>'
stage.append(mm(world, 40, 440, 1000, 800, A("a1", "end", -0.6) + ' data-sfx="none"'))

# Etagen-Anzeige (Hauptzahl)
stage.append(el('<div style="background:rgba(11,11,16,.9);border:3px solid #7B3FE4;border-radius:18px;padding:6px 22px 4px;box-shadow:0 0 24px rgba(123,63,228,.45)">'
                '<span id="farr" style="font-family:JBM;font-weight:800;font-size:52px;color:#B79BFF;vertical-align:18px">▲</span>'
                '<span id="flr" class="num" style="font-size:104px;color:#fff;letter-spacing:-3px">20</span></div>',
                70, 470, A("a1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
cmk("⚠️ EIN SEIL IST GERISSEN", "a5@gerissen", "a6", -0.1, RED)
stage.append(el('<div class="qbig" style="position:relative;font-size:260px;text-shadow:0 0 30px rgba(0,0,0,.5)">?</div>', 40, 620, A("a6@Tiefe", "a7", -0.2) + ' data-sfx="pop"', 1000, CENTER))
cmk("✓ NEIN – SIE STÜRZT NICHT", "a7", "a8", -0.05, "#0E8C7F")
cmk("MEHRERE TRAGSEILE", "a8@mehreren", "a9", -0.1)
cmk("1 SEIL WÜRDE SCHON REICHEN", "a9@allein", "a10", -0.2, "#0E8C7F")
cmk("UND WENN ALLE REISSEN?", "a10@alle", "a11", -0.1, RED)
cmk("EXTRA-SEIL · TRÄGT NICHTS", "a12@Extra-Seil", "a13@Rad", -0.1)
cmk("RAD OBEN IM SCHACHT", "a13@Rad", "a14", -0.1)
cmk("FLIEHGEWICHTE SCHLEUDERN NACH AUSSEN", "a14@schleudern", "a14@blockieren", 0.0)
stage.append(el('<div class="stamp mono" style="font-size:44px">BLOCKIERT</div>', 40, 1110, A("a14@blockieren", "a15", 0.05) + ' data-sfx="stamp"', 1000, CENTER))
cmk("SEIL STEHT · KABINE FÄLLT WEITER", "a15", "a16", 0.0)
cmk("HEBEL LÖST DIE FANGBREMSE AUS", "a16@Hebel", "a17", -0.1, RED)
cmk("BREMSBACKEN KRALLEN SICH IN DIE SCHIENEN", "a17@Bremsbacken", "a18", -0.1, "#C2410C")
cmk("✓ KABINE STOPPT", "a18@stoppt", "end", -0.2, "#0E8C7F")
stage.append(el('<div class="note mono" style="font-size:18px">SCHEMATISCH · NICHT MASSSTÄBLICH</div>', 40, 452, A("a4", "a18", 0.4) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-end;padding-right:18px"))

# Kamera: (anker, offset, x, y, zoom, folgen) – folgen=1: y ist relativ zur Kabinen-Unterkante
PANJS = dict(cam=[
 ("a1", -1, 0, -110, 1.2, 1), ("a3@Ruck", 0.0, 0, -120, 1.45, 1), ("a4", -0.1, 0, -120, 1.45, 1), ("a4@Knall", 0.15, 0, -240, 2.1, 1),
 ("a6", 0.0, 0, -240, 2.1, 1), ("a6@Tiefe", -0.2, 0, 900, 0.32, 1), ("a7", -0.1, 0, 900, 0.32, 1), ("a7", 0.35, 0, -140, 1.35, 1),
 ("a8", 0.0, 0, -140, 1.35, 1), ("a8@mehreren", 0.0, 0, 170, 1.15, 0), ("a10@reißen", 0.2, 0, 170, 1.15, 0),
 ("a11@fällt", 0.0, 0, -60, 1.0, 1), ("a11@schneller", 0.0, 0, -60, 0.85, 1), ("a12@Extra-Seil", -0.3, 90, -80, 0.7, 1),
 ("a13@dreht", -0.1, 90, -80, 0.7, 1), ("a13@Rad", 0.1, 200, -40, 1.9, 0), ("a14@schleudern", -0.2, 200, -40, 1.9, 0), ("a14@Rad", 0.1, 200, -40, 3.4, 0),
 ("a15", -0.15, 200, -40, 3.4, 0), ("a15", 0.45, 120, -110, 1.25, 1), ("a16@Hebel", -0.2, 120, -110, 1.25, 1), ("a16@Hebel", 0.3, 150, -90, 2.3, 1),
 ("a17@Bremsbacken", 0.2, 140, -40, 2.5, 1), ("a18", -0.1, 140, -40, 2.5, 1), ("a18@stoppt", 0.2, 0, -110, 1.25, 1), ("end", 0.0, 0, -110, 1.15, 1)])
