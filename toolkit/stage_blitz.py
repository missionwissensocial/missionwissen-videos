# ================= Bühne "Blitz trifft Flugzeug" (13.12.2026) =================
# Ein durchgehender Gewitterhimmel mit Flugzeug in Seitenansicht (SCHEMATISCH), SVG-Kamera.
# Welt: Flugzeug-Mitte (0,0), Nase rechts bei x≈460, Heckflosse oben links (-476,-232), Flügelspitze (-272,112).
# Am Ende sinkt das Flugzeug per translate (Landung) auf die Landebahn (y=700).
CENTER = "display:flex;justify-content:center"
FUS = "M-430 -40 L-380 -55 L320 -55 C400 -55 450 -22 462 8 C452 36 405 55 320 55 L-300 55 C-360 50 -410 20 -430 -40 Z"
FIN = "M-428 -42 L-476 -232 L-408 -232 L-300 -55 Z"
STAB = "M-430 -14 L-540 6 L-520 18 L-360 10 Z"
WING = "M90 26 L-120 26 L-272 112 L-228 118 Z"
TANK = "M70 32 L-100 32 L-206 94 L-180 98 Z"
SKIN_TOP = "M462 8 C450 -22 400 -55 320 -55 L-380 -55 L-430 -40 L-476 -232"
SKIN_BOT = "M462 8 C452 36 405 55 320 55 L-300 55 C-360 50 -410 20 -430 -40"
SKIN_WING = "M60 55 L-120 30 L-272 112"
G = ['''<defs>
<linearGradient id="skyN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151827"/><stop offset=".6" stop-color="#262B40"/><stop offset="1" stop-color="#3A3F57"/></linearGradient>
<linearGradient id="skyD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FB6D8"/><stop offset=".7" stop-color="#D9E2EE"/><stop offset="1" stop-color="#EEF1F5"/></linearGradient>
<linearGradient id="fusg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#E3E6EC"/><stop offset="1" stop-color="#AEB4C0"/></linearGradient>
<linearGradient id="fuel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD966"/><stop offset="1" stop-color="#F2A93B"/></linearGradient>
<radialGradient id="cloudg" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#555B72"/><stop offset="1" stop-color="#363B50"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".35" stop-color="#E8DBFF"/><stop offset="1" stop-color="#B79BFF" stop-opacity="0"/></radialGradient>
<filter id="bglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="fclip"><path d="''' + FUS + '''"/></clipPath>
<pattern id="mesh" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0.5H14M0.5 0V14" stroke="#7B3FE4" stroke-width="1.6"/></pattern>
</defs>''',
     '<rect id="skyn" x="-4000" y="-3000" width="8000" height="6000" fill="url(#skyN)"/>',
     '<rect id="skyd" x="-4000" y="-3000" width="8000" height="6000" fill="url(#skyD)" opacity="0"/>']
import random
rnd = random.Random(4)
clouds = []
for k in range(14):
    x = rnd.uniform(-1600, 1600); y = rnd.choice([rnd.uniform(-720, -300), rnd.uniform(200, 520)]); s = rnd.uniform(0.7, 1.5)
    blobs = "".join(f'<ellipse cx="{dx*s:.0f}" cy="{dy*s:.0f}" rx="{rx*s:.0f}" ry="{ry*s:.0f}"/>' for dx, dy, rx, ry in [(0, 0, 160, 70), (-110, 20, 110, 55), (120, 18, 120, 58), (30, -40, 100, 60)])
    clouds.append(f'<g class="cld" data-x="{x:.0f}" data-y="{y:.0f}" data-v="{rnd.uniform(0.6,1.4):.2f}" fill="url(#cloudg)" opacity="{rnd.uniform(.75,1):.2f}">{blobs}</g>')
G.append('<g id="clouds">' + "".join(clouds) + '</g>')
G.append('<g id="rain">' + "".join(f'<line class="rd" data-x="{rnd.uniform(-1400,1400):.0f}" data-y="{rnd.uniform(-900,900):.0f}" x1="0" y1="0" x2="-14" y2="46" stroke="#8D95B3" stroke-width="2.5" stroke-linecap="round" opacity=".55"/>' for _ in range(90)) + '</g>')
G.append('<g id="ground" opacity="0"><rect x="-4000" y="700" width="8000" height="900" fill="#B9C2B0"/><rect x="-4000" y="700" width="8000" height="90" fill="#5D6372"/>'
         + "".join(f'<rect x="{x}" y="740" width="80" height="10" fill="#fff"/>' for x in range(-2000, 2000, 200)) + '</g>')
BOLT_IN = "M400 -720 L470 -520 L420 -500 L510 -300 L455 -285 L515 -90 L478 -80 L462 8"
BOLT_OUT1 = "M-476 -232 L-560 -330 L-530 -350 L-640 -470 L-600 -490 L-760 -640"
BOLT_OUT2 = "M-272 112 L-360 220 L-330 236 L-450 360 L-420 380 L-560 520"
win = "".join(f'<rect x="{x-9}" y="-26" width="18" height="24" rx="8" fill="#2B3247"/>' for x in range(-320, 330, 42))
seats = "".join(f'<rect x="{x-14}" y="-6" width="28" height="44" rx="6" fill="#C9CDD6" stroke="#5D616B" stroke-width="2"/>' for x in range(-330, 330, 42))
heads = "".join(f'<circle cx="{x+4}" cy="-16" r="10" fill="#8A8F99"/>' for x in range(-330, 330, 84) if abs(x - 90) > 30)
you = ('<g id="you"><circle cx="94" cy="-18" r="13" fill="#7B3FE4" stroke="#0B0B10" stroke-width="2.5"/><path d="M78 2 Q94 -6 110 2 L108 36 L80 36 Z" fill="#7B3FE4" stroke="#0B0B10" stroke-width="2.5"/></g>')
youlab = '<g id="youlab" opacity="0"><rect x="64" y="-98" width="60" height="34" rx="8" fill="#7B3FE4"/><text x="94" y="-74" text-anchor="middle" font-family="JBM" font-weight="800" font-size="22" fill="#fff">DU</text></g>'
cup = '<g id="cup"><rect x="120" y="14" width="16" height="18" rx="3" fill="#fff" stroke="#0B0B10" stroke-width="2"/><rect x="122" y="16" width="12" height="5" fill="#7A4A2A"/></g>'
plane = ('<g id="plane">'
         f'<path d="{STAB}" fill="#D5D9E1" stroke="#0B0B10" stroke-width="3"/>'
         f'<path d="{FIN}" fill="url(#fusg)" stroke="#0B0B10" stroke-width="3.5"/><path d="M-446 -160 L-420 -160 L-400 -120" fill="none" stroke="#7B3FE4" stroke-width="6"/>'
         f'<path d="{FUS}" fill="url(#fusg)" stroke="#0B0B10" stroke-width="4"/>'
         f'<g clip-path="url(#fclip)"><g id="inside" opacity="0"><rect x="-440" y="-60" width="920" height="120" fill="#FFF4DC"/>{seats}{heads}{you}{cup}</g>'
         f'<g id="wins">{win}</g>'
         '<rect id="meshr" x="-480" y="-70" width="960" height="140" fill="url(#mesh)" opacity="0"/>'
         '<g id="cage" opacity="0">' + "".join(f'<line x1="{x}" y1="-70" x2="{x}" y2="70" stroke="#19C6B4" stroke-width="4"/>' for x in range(-420, 470, 60)) + "".join(f'<line x1="-480" y1="{y}" x2="480" y2="{y}" stroke="#19C6B4" stroke-width="4"/>' for y in (-30, 0, 30)) + '</g>'
         '</g>'
         f'<path d="{FUS}" fill="none" stroke="#0B0B10" stroke-width="4"/>'
         + youlab +
         '<path d="M372 -30 L412 -30 L436 -6 L386 -6 Z" fill="#2B3247"/>'
         '<rect x="-40" y="52" width="140" height="56" rx="26" fill="#D5D9E1" stroke="#0B0B10" stroke-width="3"/><ellipse cx="98" cy="80" rx="8" ry="24" fill="#5D616B"/>'
         f'<path d="{WING}" fill="#E3E6EC" stroke="#0B0B10" stroke-width="3.5"/>'
         f'<path id="tank" d="{TANK}" fill="url(#fuel)" stroke="#C2410C" stroke-width="3" opacity="0"/>'
         f'<path id="tankwall" d="{TANK}" fill="none" stroke="#19C6B4" stroke-width="9" opacity="0" stroke-linejoin="round"/>'
         '<g id="gear" opacity="0"><line x1="240" y1="55" x2="240" y2="88" stroke="#0B0B10" stroke-width="7"/><circle cx="240" cy="96" r="14" fill="#2B2D35"/>'
         '<line x1="-60" y1="55" x2="-60" y2="88" stroke="#0B0B10" stroke-width="7"/><circle cx="-72" cy="96" r="14" fill="#2B2D35"/><circle cx="-46" cy="96" r="14" fill="#2B2D35"/></g>'
         f'<path id="skinGlow" d="{SKIN_TOP} {SKIN_BOT}" fill="none" stroke="#19C6B4" stroke-width="9" opacity="0" stroke-linejoin="round"/>'
         f'<path id="cTop" d="{SKIN_TOP}" pathLength="1" fill="none" stroke="#E8DBFF" stroke-width="10" stroke-linecap="round" stroke-dasharray="0.12 0.88" opacity="0" filter="url(#bglow)"/>'
         f'<path id="cBot" d="{SKIN_BOT}" pathLength="1" fill="none" stroke="#E8DBFF" stroke-width="10" stroke-linecap="round" stroke-dasharray="0.12 0.88" opacity="0" filter="url(#bglow)"/>'
         f'<path id="cWing" d="{SKIN_WING}" pathLength="1" fill="none" stroke="#E8DBFF" stroke-width="9" stroke-linecap="round" stroke-dasharray="0.18 0.82" opacity="0" filter="url(#bglow)"/>'
         '<g id="block" opacity="0"><path d="M175 -62 L118 -10" stroke="#E5484D" stroke-width="6" stroke-dasharray="10 8"/><text x="150" y="-40" text-anchor="middle" font-family="Unbounded" font-weight="700" font-size="40" fill="#E5484D" stroke="#fff" stroke-width="4" paint-order="stroke">✕</text></g>'
         '<g id="burn" opacity="0"><circle cx="452" cy="6" r="6" fill="#3A2A1E"/><circle cx="-468" cy="-224" r="5" fill="#3A2A1E"/><circle cx="452" cy="6" r="22" fill="none" stroke="#E5484D" stroke-width="4"/><circle cx="-468" cy="-224" r="22" fill="none" stroke="#E5484D" stroke-width="4"/></g>'
         '<circle id="hitN" cx="462" cy="8" r="70" fill="url(#glow)" opacity="0"/><circle id="hitT" cx="-476" cy="-232" r="70" fill="url(#glow)" opacity="0"/><circle id="hitW" cx="-272" cy="112" r="70" fill="url(#glow)" opacity="0"/>'
         '<g id="sparks">' + "".join('<circle class="spk" r="6" fill="#FFF3B0" stroke="#FFB347" stroke-width="2" opacity="0"/>' for _ in range(10)) + '</g>'
         '</g>')
G.append(plane)
for bid, d in (("boltIn", BOLT_IN), ("boltOut1", BOLT_OUT1), ("boltOut2", BOLT_OUT2)):
    G.append(f'<g id="{bid}" opacity="0" filter="url(#bglow)"><path d="{d}" fill="none" stroke="#E8DBFF" stroke-width="16" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linejoin="round"/></g>')
G.append('<g id="tech" opacity="0"><g transform="translate(600 700)"><circle cx="0" cy="-118" r="18" fill="#19C6B4" stroke="#0B0B10" stroke-width="3"/>'
         '<path d="M-24 -96 Q0 -104 24 -96 L20 -40 L-20 -40 Z" fill="#F2A93B" stroke="#0B0B10" stroke-width="3"/><path d="M-12 -40 L-14 0 M12 -40 L14 0" stroke="#0B0B10" stroke-width="8" stroke-linecap="round"/>'
         '<path d="M-20 -88 L-58 -120" stroke="#0B0B10" stroke-width="7" stroke-linecap="round"/><circle cx="-74" cy="-134" r="22" fill="rgba(255,255,255,.5)" stroke="#0B0B10" stroke-width="5"/></g></g>')
G.append('<g id="knall" opacity="0"><text x="-60" y="-100" font-family="Unbounded" font-weight="800" font-size="1" fill="none"></text></g>')
world = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0"><g id="camg">{"".join(G)}</g><rect id="flash" x="0" y="0" width="1000" height="800" fill="#fff" opacity="0"/></svg>'
stage.append(mm(world, 40, 440, 1000, 800, A("b1", "end", -0.6) + ' data-sfx="none"'))

stage.append(el('<div class="col"><div class="num" style="color:#fff;font-size:200px;text-shadow:0 0 34px rgba(183,155,255,.8)">≈&nbsp;1×</div>'
                '<div class="mono" style="color:#E8DBFF;font-size:34px;font-weight:700;margin-top:6px">PRO FLUGZEUG · PRO JAHR</div></div>',
                40, 470, A("b4@einmal", "b5", -0.25) + ' data-sfx="stamp"', 1000, CENTER))

stage.append(el('<div style="font-family:Unbounded;font-weight:800;font-size:120px;color:#FFD966;-webkit-text-stroke:5px #0B0B10;paint-order:stroke;transform:rotate(-6deg)">KNALL!</div>', 40, 500, A("b14@Knall", "b15", -0.05) + ' data-sfx="none"', 1000, CENTER))
def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
cmk("✓ FAST IMMER: NICHTS PASSIERT", "b3@nichts", "b4", -0.1, "#0E8C7F")
cmk("⚡ EINSCHLAG: NASE", "b5@Nase", "b6", -0.1, RED)
cmk("AUSSENHAUT: METALL", "b7@Metall", "b8", -0.1)
cmk("KOHLEFASER + METALLGITTER", "b8@Metallgitter", "b9", -0.2)
cmk("METALL ✓   LUFT · SITZE · MENSCHEN ✕", "b9@Luft", "b10", -0.3, "#0E8C7F")
cmk("STROM LÄUFT AUSSEN HERUM", "b10@außen", "b11", -0.1)
cmk("AUSTRITT: HECK / FLÜGELSPITZE", "b11@Heck", "b12", -0.1, RED)
cmk("FARADAYSCHER KÄFIG", "b13@Faradayschen", "b14", -0.15, "#0E8C7F")
cmk("TANKS: DICHT GEBAUT · KEIN FUNKE", "b16@Tanks", "b17", -0.1, "#C2410C")
cmk("✓ CHECK NACH DER LANDUNG", "b17@Techniker", "end", -0.2, "#0E8C7F")
stage.append(el('<div class="note mono" style="font-size:18px">SCHEMATISCH · NICHT MASSSTÄBLICH</div>', 40, 452, A("b3", "b17", 0.2) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-end;padding-right:18px"))

# Kamera: (anker, offset, x, y, zoom, folgen) – folgen=1: y relativ zur Flugzeug-Höhe (Landung)
PANJS = dict(cam=[
 ("b1", -1, -120, -200, 0.66, 0), ("b1@getroffen", 0.0, -100, -170, 0.72, 0), ("b2", 0.0, 60, -120, 0.9, 0), ("b3", 0.0, 120, 0, 1.6, 0), ("b4", -0.1, 0, -80, 0.72, 0),
 ("b5", -0.1, 0, -80, 0.72, 0), ("b5@Nase", -0.1, 380, -40, 1.9, 0), ("b6", 0.1, 380, -40, 1.9, 0), ("b6@Kabine", -0.2, 120, -10, 2.0, 0),
 ("b7", 0.0, 120, -10, 2.0, 0), ("b7@Metall", -0.1, 250, -50, 2.4, 0), ("b8@Kohlefaser", -0.1, 220, -45, 3.6, 0), ("b9", 0.0, 220, -45, 3.6, 0),
 ("b9@leichter", 0.0, 130, -20, 2.2, 0), ("b10", 0.0, 0, -60, 0.95, 0), ("b11", -0.1, 0, -60, 0.95, 0), ("b11@Heck", -0.2, -400, -150, 1.5, 0),
 ("b11@Flügelspitze", -0.2, -300, 60, 1.5, 0), ("b12", -0.1, 0, -20, 1.05, 0), ("b14", 0.0, 60, -40, 1.25, 0), ("b15", -0.55, 60, -40, 1.25, 0), ("b15", 0.0, -100, 70, 1.8, 0),
 ("b17", -0.2, -100, 70, 1.8, 0), ("b17@Landung", 0.4, 120, 120, 0.9, 1), ("end", 0.0, 120, 120, 0.9, 1)])
