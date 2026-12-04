# ================= Bühne "Nikolaus-Zeitreise" (durchgehende SVG-Kamera, Hauptdarsteller: der Stiefel) =================
# Szenen nebeneinander in einer Welt: A = Haustür heute (x≈500), B = Myra vor 1.700 Jahren (x≈1700), C = Haus der Legende (x≈2900). ILLUSTRATION.
CENTER = "display:flex;justify-content:center"
INKD = "#2B2D35"; RED = "#C8413B"; GOLD = "#F2B53A"
G = []
nik = ('<g id="nik">'
       '<path d="M-34 0 L-22 -92 Q0 -104 22 -92 L34 0 Z" fill="#C8413B" stroke="#2B2D35" stroke-width="3"/>'
       '<path d="M-4 -92 V0 M4 -92 V0" stroke="#F2B53A" stroke-width="3"/>'
       '<circle cx="0" cy="-112" r="16" fill="#F6D7C3" stroke="#2B2D35" stroke-width="3"/>'
       '<path d="M-16 -110 Q-18 -84 0 -78 Q18 -84 16 -110 Q8 -100 0 -102 Q-8 -100 -16 -110 Z" fill="#fff" stroke="#2B2D35" stroke-width="2.5"/>'
       '<path d="M-15 -124 L-12 -150 L0 -162 L12 -150 L15 -124 Z" fill="#fff" stroke="#2B2D35" stroke-width="3"/><path d="M-13 -134 H13" stroke="#F2B53A" stroke-width="3"/>'
       '<path d="M30 0 V-140 Q30 -158 44 -156 Q56 -152 50 -140" fill="none" stroke="#B8862E" stroke-width="5" stroke-linecap="round"/></g>')
G.append('<defs>' + nik + '''
<radialGradient id="fireg" cx=".5" cy=".8" r=".7"><stop offset="0" stop-color="#FFE08A"/><stop offset=".5" stop-color="#F29A3A"/><stop offset="1" stop-color="#E5484D" stop-opacity="0"/></radialGradient>
<clipPath id="calclip"><rect x="0" y="0" width="1" height="1"/></clipPath></defs>''')
# Nachthimmel + Sterne
G.append('<rect id="sky" x="-3000" y="-3000" width="10000" height="6000" fill="#232B52" opacity="0"/>')
G.append('<g id="stars" opacity="0">' + "".join(f'<circle cx="{-400+(k*263)%4200}" cy="{-200+(k*137)%560}" r="{2+(k%3)}" fill="#fff"/>' for k in range(70)) + '<circle cx="860" cy="90" r="46" fill="#FFF3C4"/><circle cx="880" cy="80" r="40" fill="#232B52" id="moonbite"/></g>')
G.append('<circle id="sun" cx="140" cy="120" r="54" fill="#FFD27A" stroke="#E8A33D" stroke-width="4" opacity="0"/>')
# ---- Szene A: Haustür heute ----
A_ = ('<rect x="-600" y="620" width="1700" height="700" fill="#F7F9FC" stroke="#2B2D35" stroke-width="3"/>'
      '<path d="M-600 622 Q-300 600 0 620 T600 616 T1100 620" fill="#fff" stroke="#BFD9E6" stroke-width="3"/>'
      '<rect x="250" y="210" width="500" height="410" fill="#EADCC8" stroke="#2B2D35" stroke-width="3"/>'
      '<path d="M220 214 L500 70 L780 214 Z" fill="#B5523B" stroke="#2B2D35" stroke-width="3"/>'
      '<path d="M226 214 Q260 196 300 210 T380 206 T460 210 T540 206 T620 210 T700 206 T776 214" fill="#fff" stroke="#BFD9E6" stroke-width="2"/>'
      '<rect x="420" y="380" width="160" height="240" rx="10" fill="#8B5A3C" stroke="#2B2D35" stroke-width="3"/><circle cx="560" cy="510" r="7" fill="#F2B53A" stroke="#2B2D35" stroke-width="2"/>'
      '<circle cx="500" cy="440" r="34" fill="none" stroke="#3E8E41" stroke-width="12"/><path d="M490 470 L500 460 L510 470" fill="#C8413B"/>'
      '<rect id="winA" x="290" y="290" width="100" height="100" fill="#FFF3C4" stroke="#2B2D35" stroke-width="3"/><path d="M340 290 V390 M290 340 H390" stroke="#2B2D35" stroke-width="3"/>'
      '<rect x="400" y="612" width="200" height="12" rx="4" fill="#9A7B5A" stroke="#2B2D35" stroke-width="2"/>')
boot = ('<g id="boot"><g id="gifts">'
        '<g class="gift" data-k="0"><ellipse cx="-10" cy="-96" rx="12" ry="9" fill="#B07A45" stroke="#2B2D35" stroke-width="2.5"/></g>'
        '<g class="gift" data-k="1"><circle cx="12" cy="-100" r="15" fill="#D9473E" stroke="#2B2D35" stroke-width="2.5"/><path d="M12 -115 q3 -8 9 -9" stroke="#3E8E41" stroke-width="3" fill="none"/></g>'
        '<g class="gift" data-k="2"><rect x="-26" y="-112" width="30" height="14" rx="7" fill="#fff" stroke="#2B2D35" stroke-width="2.5"/><path d="M-18 -112 l6 14 M-8 -112 l6 14" stroke="#7B3FE4" stroke-width="3"/></g></g>'
        '<path d="M-22 -92 H22 V-14 Q52 -12 58 4 V10 H-26 Z" fill="#7B3FE4" stroke="#2B2D35" stroke-width="3"/>'
        '<rect x="-28" y="-100" width="56" height="16" rx="7" fill="#fff" stroke="#2B2D35" stroke-width="3"/>'
        '<circle id="bglow" cx="5" cy="-60" r="60" fill="#FFD27A" opacity="0"/></g>')
G.append(f'<g id="sceneA">{A_}<g id="bootpos" transform="translate(660 616)">{boot}</g>'
         f'<g id="boot2" transform="translate(735 616) scale(.85)"><path d="M-20 -40 H20 V-10 Q44 -8 48 4 V10 H-24 Z" fill="#5D616B" stroke="#2B2D35" stroke-width="3"/></g>'
         f'<use id="nikA" href="#nik" opacity="0"/></g>')
# ---- Szene B: Myra ----
houses = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{620-y}" fill="#FBF6EC" stroke="#2B2D35" stroke-width="3"/><rect x="{x+w/2-8}" y="{y+20}" width="16" height="20" fill="#7FB2D9" stroke="#2B2D35" stroke-width="2"/>'
                 for x, y, w in [(1460, 520, 80), (1550, 500, 70), (1630, 540, 90), (1900, 510, 80), (1990, 530, 70)])
B_ = ('<path d="M1100 620 Q1300 420 1500 470 T1900 440 T2300 620 Z" fill="#E9E1C8" stroke="#2B2D35" stroke-width="3"/>'
      '<rect x="1100" y="620" width="1200" height="700" fill="#BFE3F2" stroke="#2B2D35" stroke-width="3"/>'
      + "".join(f'<path d="M{1120+k*90} {660+(k%3)*40} q22 -14 44 0 t44 0" fill="none" stroke="#5FA9CC" stroke-width="3"/>' for k in range(13))
      + houses +
      '<rect x="1740" y="470" width="110" height="150" fill="#FBF6EC" stroke="#2B2D35" stroke-width="3"/><path d="M1740 470 Q1795 400 1850 470 Z" fill="#E3D2B2" stroke="#2B2D35" stroke-width="3"/>'
      '<rect x="1780" y="560" width="30" height="60" rx="14" fill="#8B5A3C" stroke="#2B2D35" stroke-width="3"/>'
      '<g id="pinB"><path d="M1600 380 c-30 0 -30 -44 0 -44 c30 0 30 44 0 44 l0 30" fill="#7B3FE4" stroke="#2B2D35" stroke-width="3"/>'
      '<text x="1600" y="320" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="44" fill="#2B2D35">MYRA</text></g>')
G.append(f'<g id="sceneB">{B_}<use href="#nik" transform="translate(1930 620) scale(1.3)"/></g>')
# ---- Szene C: Haus der Legende (Querschnitt) ----
C_ = ('<rect x="2100" y="620" width="1400" height="700" fill="#E3D2B2" stroke="#2B2D35" stroke-width="3"/>'
      '<rect x="2450" y="160" width="900" height="460" fill="#F1E6D6" stroke="#2B2D35" stroke-width="3"/>'
      '<path d="M2420 164 L2900 30 L3380 164 Z" fill="#B5523B" stroke="#2B2D35" stroke-width="3"/>'
      '<rect x="2440" y="160" width="30" height="460" fill="#D6C2A2" stroke="#2B2D35" stroke-width="3"/>'
      '<rect x="2436" y="300" width="38" height="110" fill="#232B52" stroke="#2B2D35" stroke-width="3"/>'
      '<rect x="3100" y="360" width="210" height="260" fill="#B9A88E" stroke="#2B2D35" stroke-width="3"/><rect x="3140" y="440" width="130" height="180" rx="40" fill="#2B2D35"/>'
      '<g id="fire"><ellipse cx="3205" cy="580" rx="56" ry="70" fill="url(#fireg)"/><path id="flame1" d="M3180 615 Q3170 570 3195 540 Q3195 570 3210 575 Q3215 545 3235 525 Q3245 575 3225 615 Z" fill="#F29A3A" stroke="#E5484D" stroke-width="2"/></g>'
      + "".join(f'<path d="M{x-24} 614 Q{x-24} 596 {x-8} 594 H{x+14} Q{x+26} 600 {x+26} 614 Z" fill="#8B5A3C" stroke="#2B2D35" stroke-width="2.5"/>' for x in (3080, 3135, 3285, 3340))
      + '<circle id="shoeglow" cx="3135" cy="600" r="44" fill="#FFD27A" opacity="0"/>'
      # Vater + drei Töchter
      '<g id="family"><g transform="translate(2700 620)"><rect x="-20" y="-96" width="40" height="96" rx="14" fill="#8A909B" stroke="#2B2D35" stroke-width="3"/><circle cy="-114" r="18" fill="#F6D7C3" stroke="#2B2D35" stroke-width="3"/><path d="M-14 -102 Q0 -86 14 -102" fill="#C9CED6" stroke="#2B2D35" stroke-width="2"/></g>'
      + "".join(f'<g transform="translate({x} 620)"><path d="M-18 0 L-10 -64 H10 L18 0 Z" fill="{c}" stroke="#2B2D35" stroke-width="3"/><circle cy="-80" r="15" fill="#F6D7C3" stroke="#2B2D35" stroke-width="3"/><path d="M-15 -84 Q0 -102 15 -84 L17 -66 M-15 -84 L-17 -66" fill="none" stroke="#6B4A2E" stroke-width="5"/></g>'
                for x, c in [(2790, "#7FE0D4"), (2860, "#B79BFF"), (2930, "#F2B6C0")]) + '</g>'
      '<g id="bag" opacity="0"><circle r="16" fill="#F2B53A" stroke="#2B2D35" stroke-width="3"/><path d="M-6 -16 L0 -24 L6 -16" fill="#F2B53A" stroke="#2B2D35" stroke-width="3"/></g>')
G.append(f'<g id="sceneC">{C_}<use id="nikC" href="#nik" transform="translate(2330 620)"/></g>')
world = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0"><g id="camg">{"".join(G)}</g></svg>'
stage.append(mm(world, 40, 440, 1000, 800, A("n1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
def big(inner, i, o, d=0.0, sub="", top=462):
    s_ = f'<div class="mono" style="text-align:center;font-size:26px;font-weight:800;color:#5D616B;margin-top:4px;background:rgba(255,255,255,.85);border-radius:8px;padding:2px 10px">{sub}</div>' if sub else ""
    stage.append(el(f'<div class="col"><div class="num" style="font-size:140px;color:#7B3FE4;white-space:nowrap;text-align:center;text-shadow:0 0 18px #fff,0 0 8px #fff">{inner}</div>{s_}</div>',
                    40, top, A(i, o, d) + ' data-sfx="none"', 1000, CENTER))
stage.append(el('<div class="chip pu mono" style="font-size:28px;font-weight:800;color:#7B3FE4">6. DEZEMBER · NIKOLAUS</div>', 40, 470, A("n1", "n2", -0.6) + ' data-sfx="none"', 1000, CENTER))
big(f'{cnt(1700, "n2@1700", 0, 0)}&nbsp;JAHRE', "n2@1700", "n3", -0.1, "BISCHOF IN MYRA · HEUTE TÜRKEI")
cmk("📜 EINE LEGENDE", "n3@Legende", "n4", -0.1, "#B8862E")
cmk("MITGIFT = GELD FÜR DIE EHE", "n4@Mitgift", "n4@nicht", -0.1)
stage.append(el('<div class="stamp mono" style="font-size:54px">✕ KEINE HOCHZEIT</div>', 40, 1040, A("n4@nicht", "n5", -0.05), 1000, CENTER))
cmk("NACHTS: GOLD DURCHS FENSTER", "n5@Gold", "n6", -0.1, "#B8862E")
cmk("SPÄTER ERZÄHLT: IM SCHUH", "n6@landet", "n7", -0.1, "#B8862E")
big("HEUTE", "n7@Brauch", "n8", -0.1, "STIEFEL ODER SCHUHE RAUS")
cal = ('<div class="cal" style="width:260px;height:240px"><div class="calh" style="font-size:30px">DEZEMBER</div>'
       '<div class="calb" id="calnum" style="font-size:130px">5.</div></div>')
stage.append(el(f'<div class="col">{cal}<div class="mono" id="calsub" style="font-size:26px;font-weight:800;color:#5D616B;margin-top:8px;background:rgba(255,255,255,.9);border-radius:8px;padding:2px 10px">VORABEND</div></div>',
                0, 462, A("n8@Vorabend", "n9", -0.1) + ' data-sfx="glass"', 1080, CENTER))
cmk("🌙 IN DER NACHT DAVOR", "n9@Nacht", "n10", -0.1, "#4A3AA8")
cmk("NÜSSE · ÄPFEL · SÜSSES", "n10@Nüsse", "end", -0.1, "#19C6B4")
stage.append(el('<div class="note mono" style="font-size:20px">LEGENDE · ILLUSTRATION</div>', 40, 1206, A("n3", "n7", 0.4) + ' data-sfx="none"', 1000, CENTER))

cam = [("n1", -1, 500, 400, 0.95), ("n1@Stiefel", -0.4, 500, 400, 0.95), ("n1@Stiefel", 0.4, 640, 520, 1.7),
       ("n2", -0.2, 640, 520, 1.7), ("n2@Nikolaus", 0.2, 1720, 420, 0.95), ("n3", -0.2, 1720, 420, 0.95),
       ("n3", 0.8, 2900, 400, 0.9), ("n3@Töchter", -0.2, 2900, 400, 0.9), ("n3@Töchter", 0.6, 2820, 470, 1.4),
       ("n5", -0.2, 2820, 470, 1.4), ("n5", 0.6, 2780, 400, 0.82), ("n6@landet", -0.3, 2780, 400, 0.82), ("n6@landet", 0.5, 3170, 530, 1.7),
       ("n7", -0.2, 3170, 530, 1.7), ("n7", 1.4, 520, 420, 1.0), ("n9@Nacht", -0.2, 520, 420, 1.0), ("n9@Nacht", 0.6, 600, 470, 1.25),
       ("n10", -0.2, 600, 470, 1.25), ("n10", 0.6, 650, 540, 2.1), ("end", 0, 650, 540, 2.1)]
night = [("n1", -1, 1), ("n2@Nikolaus", -0.6, 1), ("n2@Nikolaus", 0.2, 0), ("n3", 0.0, 0), ("n3", 0.8, 1), ("n10", -0.4, 1), ("n10", 0.5, 0), ("end", 0, 0)]
PANJS = dict(cam=cam, night=night)
