# ================= Bühne "Supermarkt-Spenden FR vs. DE" =================
# Durchgehende Welt auf Millimeterpapier mit SVG-Kamera: zwei identische Straßen (FR links, DE rechts, Versatz OX),
# je Supermarkt, Tafel/Hilfsorganisation, Mülltonne, Transporter. Hauptdarsteller: Kiste mit Resten (Brot + Joghurt).
# Nebenflächen in derselben Welt: Grundriss 400 m² (oben links), Spenden-Balken FR (oben rechts), 100er-Raster DE (unten).
# Maßstabswechsel per Kamera: Weitwinkel FR|DE -> Nahaufnahme Markt -> Grundriss -> Straße -> Tonne -> DE -> Balken -> Raster.
CENTER = "display:flex;justify-content:center"
OX = 1200
GROUND = 560
GR = "#8A8F99"; TQD = "#0E8C7F"; ROAD = "#E4E6EB"; WOOD = "#E9C68C"; BRD = "#C98B3A"; GOLD = "#F2B705"
G = []
G.append(f'''<defs><filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<marker id="ahT" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="{TQD}"/></marker>
<marker id="ahG" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="{GR}"/></marker>
<marker id="ahI" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="{INK}"/></marker></defs>''')
G.append('<g id="world">')

def T(x, y, s, size=22, col=INK, wt=800, anchor="middle", fam="JBM", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{wt}" font-size="{size}" fill="{col}" {extra}>{s}</text>'

def bread(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="30" ry="12" fill="#D9A25B" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M-16 -6 l6 10 M-3 -8 l6 11 M10 -7 l6 10" stroke="#9A6224" stroke-width="2.5" stroke-linecap="round"/></g>')
def yog(x, y, s=1.0, mhd=False):
    t = (f'<rect x="-30" y="-60" width="60" height="22" rx="5" fill="#fff" stroke="{RED}" stroke-width="2"/>' + T(0, -44, "MHD", 14, RED)) if mhd else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 -18 L14 -18 L10 14 L-10 14 Z" fill="#fff" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<rect x="-16" y="-24" width="32" height="7" rx="2" fill="{PUR}" stroke="{INK}" stroke-width="2"/>{t}</g>')
def crate(cid, extra=""):
    return (f'<g id="{cid}" class="crate" {extra}><g class="cin">'
            f'{bread(-10,-48,0.75)}{yog(18,-50,0.8)}'
            f'<rect x="-38" y="-46" width="76" height="46" rx="5" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-38 -30 H38 M-38 -15 H38" stroke="{BRD}" stroke-width="2"/>'
            f'<rect x="-38" y="-46" width="76" height="46" rx="5" fill="none" stroke="{PUR}" stroke-width="3.5"/></g></g>')
def market(x, flag, cid, y=GROUND):
    win = f'<rect x="{x-92}" y="{y-112}" width="70" height="58" rx="4" fill="#F7F8FA" stroke="{INK}" stroke-width="2.5"/><rect x="{x+22}" y="{y-112}" width="70" height="58" rx="4" fill="#F7F8FA" stroke="{INK}" stroke-width="2.5"/>'
    aw = "".join(f'<path d="M{x-120+k*30} {y-160} h30 v26 q-15 10 -30 0 z" fill="{PUR if k%2==0 else "#fff"}" stroke="{INK}" stroke-width="2"/>' for k in range(8))
    return (f'<g id="{cid}"><rect x="{x-115}" y="{y-150}" width="230" height="150" fill="#fff" stroke="{INK}" stroke-width="3"/>{win}'
            f'<rect x="{x-20}" y="{y-70}" width="40" height="70" fill="#EDEFF3" stroke="{INK}" stroke-width="2.5"/>{aw}'
            f'<rect x="{x-82}" y="{y-200}" width="164" height="36" rx="8" fill="#fff" stroke="{INK}" stroke-width="2.5"/>{T(x, y-175, "SUPERMARKT", 19)}'
            f'<g class="flag">{T(x, y-222, flag, 40, INK, 400, "middle", "sans-serif")}</g></g>')
def tafel(x, label, cid):
    y = GROUND
    return (f'<g id="{cid}"><path d="M{x-80} {y} V{y-95} L{x} {y-150} L{x+80} {y-95} V{y} Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M{x} {y-100} c-14 -16 -36 -2 -22 14 l22 20 l22 -20 c14 -16 -8 -30 -22 -14z" fill="{TQ}" stroke="{TQD}" stroke-width="2"/>'
            f'<rect x="{x-18}" y="{y-48}" width="36" height="48" fill="#EDEFF3" stroke="{INK}" stroke-width="2.5"/>'
            f'<rect x="{x-78}" y="{y+12}" width="156" height="30" rx="7" fill="#fff" stroke="{TQD}" stroke-width="2.5"/>{T(x, y+34, label, 15, TQD)}</g>')
def tbin(x, cid):
    y = GROUND
    return (f'<g id="{cid}"><path d="M{x-34} {y-78} L{x+34} {y-78} L{x+27} {y} L{x-27} {y} Z" fill="#9CA2AD" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M{x-14} {y-64} V{y-12} M{x} {y-64} V{y-12} M{x+14} {y-64} V{y-12}" stroke="#6F7581" stroke-width="2.5" stroke-linecap="round"/>'
            f'<g class="lid"><rect x="{x-40}" y="{y-90}" width="80" height="13" rx="4" fill="#7E8592" stroke="{INK}" stroke-width="3"/></g>'
            f'{T(x, y+30, "TONNE", 16, GR)}</g>')
def van(cid, label):
    return (f'<g id="{cid}" class="van"><rect x="-62" y="-50" width="88" height="44" rx="6" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M26 -40 h20 l16 18 v16 h-36 z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M32 -34 h12 l10 12 h-22z" fill="#DDF5F2" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M-18 -36 c-7 -8 -18 -1 -11 7 l11 10 l11 -10 c7 -8 -4 -15 -11 -7z" fill="{TQ}"/>'
            f'<circle cx="-36" cy="-5" r="11" fill="{INK}"/><circle cx="40" cy="-5" r="11" fill="{INK}"/><circle cx="-36" cy="-5" r="4" fill="#fff"/><circle cx="40" cy="-5" r="4" fill="#fff"/>'
            f'<g class="vcr" opacity="0" transform="translate(-18 -50) scale(0.6)">{bread(-10,-48,0.75)}{yog(18,-50,0.8)}<rect x="-38" y="-46" width="76" height="46" rx="5" fill="{WOOD}" stroke="{INK}" stroke-width="3"/><rect x="-38" y="-46" width="76" height="46" rx="5" fill="none" stroke="{PUR}" stroke-width="3.5"/></g></g>')
def person(x, y, col=INK, cid="", s=1.0):
    return (f'<g {f"id={chr(34)}{cid}{chr(34)}" if cid else ""} transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-58" r="13" fill="#fff" stroke="{col}" stroke-width="3"/>'
            f'<path d="M-20 0 v-22 q0 -20 20 -20 q20 0 20 20 v22" fill="#fff" stroke="{col}" stroke-width="3" stroke-linejoin="round"/></g>')
def bottle(cid):
    return (f'<g id="{cid}" opacity="0"><g class="btl"><path d="M-20 -70 h26 v12 q14 6 14 22 v36 h-54 v-36 q0 -16 14 -22z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="-14" y="-82" width="14" height="12" fill="{INK}"/><rect x="-28" y="-40" width="50" height="22" rx="3" fill="#E8F4FF" stroke="#4B8BD6" stroke-width="2"/>'
            f'{T(-3, -24, "BLEICHE", 11, "#2F6DB5")}</g>'
            + "".join(f'<circle class="drop" data-k="{k}" r="5" fill="#8EC5FF" stroke="#4B8BD6" stroke-width="1.5" opacity="0"/>' for k in range(8)) + '</g>')

def street(ox, flag, sfx):
    s = []
    s.append(f'<rect x="{ox+20}" y="{GROUND}" width="960" height="70" fill="{ROAD}"/><line x1="{ox+20}" y1="{GROUND+35}" x2="{ox+980}" y2="{GROUND+35}" stroke="#fff" stroke-width="4" stroke-dasharray="20 16"/>')
    s.append(f'<line x1="{ox+20}" y1="{GROUND}" x2="{ox+980}" y2="{GROUND}" stroke="{INK}" stroke-width="3"/>')
    s.append(market(ox + 300, flag, "mk" + sfx))
    s.append(tafel(ox + 820, "HILFSORGANISATION" if sfx == "F" else "TAFEL", "tf" + sfx))
    s.append(tbin(ox + 95, "bin" + sfx))
    return "".join(s)

# Länder-Überschriften (Hook)
G.append(f'<g id="cttl">{T(500, 250, "FRANKREICH", 64, INK, 800, "middle", "Unbounded")}{T(OX+500, 250, "DEUTSCHLAND", 64, INK, 800, "middle", "Unbounded")}'
         f'<line x1="1100" y1="180" x2="1100" y2="720" stroke="#C9CCD3" stroke-width="5" stroke-dasharray="14 12"/></g>')
G.append(street(0, "🇫🇷", "F") + street(OX, "🇩🇪", "D"))
G.append(van("vanF", "") + van("vanD", "") + crate("crF") + crate("crD"))
# Regal-Waren (b2) im linken Fenster FR
G.append(f'<g id="wares" opacity="0"><g class="w1">{bread(208,470,0.9)}</g><g class="w2">{yog(250,478,0.9,True)}</g><g class="w3">{yog(276,478,0.9)}</g></g>')
G.append(f'<g id="moon" opacity="0"><circle cx="420" cy="320" r="26" fill="#FFE9A8" stroke="{INK}" stroke-width="2.5"/><circle cx="432" cy="312" r="22" fill="#FCFCFD"/>{T(420, 380, "20:00", 22, INK)}</g>')
# Vertrag (b5)
G.append(f'<g id="contract" opacity="0"><path d="M570 455 C620 420 680 420 740 455" fill="none" stroke="{TQD}" stroke-width="3" stroke-dasharray="8 7" marker-end="url(#ahT)"/>'
         f'<path d="M570 455 C520 430 470 430 430 445" fill="none" stroke="{TQD}" stroke-width="3" stroke-dasharray="8 7" marker-end="url(#ahT)"/>'
         f'<g transform="translate(570 400)"><rect x="-48" y="-62" width="96" height="124" rx="6" fill="#fff" stroke="{INK}" stroke-width="3"/>'
         f'{T(0, -34, "VERTRAG", 15, INK)}<path d="M-32 -18 H32 M-32 -4 H32 M-32 10 H20" stroke="{GR}" stroke-width="3" stroke-linecap="round"/>'
         f'<path id="sig" d="M-30 40 c8 -16 14 8 22 -4 s10 -10 16 2 s10 2 20 -6" fill="none" stroke="{PUR}" stroke-width="3" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></g></g>')
G.append(f'<g id="contractX" opacity="0"><path d="M{OX+530} 350 L{OX+610} 450 M{OX+610} 350 L{OX+530} 450" stroke="{RED}" stroke-width="10" stroke-linecap="round"/></g>')
G.append(f'<g id="contractD" opacity="0"><g transform="translate({OX+570} 400)"><rect x="-48" y="-62" width="96" height="124" rx="6" fill="#fff" stroke="{GR}" stroke-width="3" stroke-dasharray="8 6"/>'
         f'{T(0, -34, "VERTRAG", 15, GR)}<path d="M-32 -18 H32 M-32 -4 H32 M-32 10 H20" stroke="#C9CCD3" stroke-width="3" stroke-linecap="round"/></g></g>')
# Kalender (b6)
G.append(f'<g id="cal" opacity="0"><rect x="680" y="250" width="280" height="64" rx="10" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
         + "".join(f'<g class="cd" data-k="{k}"><circle cx="{712+k*54}" cy="282" r="21" fill="#fff" stroke="{TQD}" stroke-width="2.5"/>{T(712+k*54, 289, d, 15, TQD)}</g>' for k, d in enumerate(["MO", "DI", "MI", "DO", "FR"])) + '</g>')
# Verbot (b7–b9)
G.append(f'<g id="ban" opacity="0"><circle cx="95" cy="{GROUND-60}" r="92" fill="none" stroke="{RED}" stroke-width="9"/><path d="M30 {GROUND-125} L160 {GROUND+5}" stroke="{RED}" stroke-width="9" stroke-linecap="round"/></g>')
G.append(f'<g transform="translate(160 {GROUND-140})">{bottle("btlF")}</g>')
G.append(f'<g transform="translate({OX+170} {GROUND})">{bottle("btlD")}</g>')
G.append(f'<g id="seeker" opacity="0">{person(-40, GROUND, INK, "", 1.0)}<g id="skq" opacity="0">{T(-40, GROUND-86, "?", 34, INK, 800, "middle", "Unbounded")}</g></g>')
G.append(f'<g id="coins" opacity="0">' + "".join(f'<g class="coin" data-k="{k}"><circle r="17" fill="{GOLD}" stroke="#A97F00" stroke-width="2.5"/>{T(0, 7, "€", 19, "#7A5C00", 800, "middle", "Inter")}</g>' for k in range(6)) + '</g>')
# Steuer-Balken (b10)
G.append(f'<g id="tax" opacity="0"><rect x="450" y="300" width="90" height="250" rx="8" fill="#F0F1F4" stroke="{INK}" stroke-width="2.5"/>'
         f'<rect id="taxb" x="450" y="300" width="90" height="250" rx="8" fill="{PUR}" fill-opacity=".85"/>{T(495, 290, "STEUER", 18, INK)}'
         f'<g id="taxm" opacity="0">{T(600, 420, "−", 70, TQD, 800, "middle", "Unbounded")}</g></g>')
# Pfeile Spenden vs. Wegwerfen (b11)
G.append(f'<g id="arrows" opacity="0"><path id="arT" d="M360 520 C480 470 600 470 700 520" fill="none" stroke="{TQD}" stroke-width="9" marker-end="url(#ahT)" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
         f'<rect x="440" y="410" width="200" height="40" rx="10" fill="#fff" stroke="{TQD}" stroke-width="3"/>{T(540, 438, "✓ SPENDEN", 22, TQD)}'
         f'<path d="M240 530 C200 500 170 495 140 500" fill="none" stroke="{GR}" stroke-width="6" stroke-dasharray="10 8" marker-end="url(#ahG)"/>'
         f'<path d="M170 470 l30 30 m0 -30 l-30 30" stroke="{RED}" stroke-width="6" stroke-linecap="round"/></g>')
# DE: kein Verbot (b13) – Haken-Schild
G.append(f'<g id="nolaw" opacity="0"><rect x="{OX+20}" y="{GROUND-230}" width="150" height="40" rx="9" fill="#fff" stroke="{GR}" stroke-width="2.5"/>{T(OX+95, GROUND-203, "KEIN VERBOT", 17, GR)}</g>')
# DE: Organisieren (b15)
G.append(f'<g id="org" opacity="0">{person(OX+440, GROUND, INK, "", 1.0)}'
         f'<g id="orgI"><g class="oi" data-k="0">{T(OX+390, 380, "📞", 40, INK, 400, "middle", "sans-serif")}</g><g class="oi" data-k="1">{T(OX+445, 350, "📋", 40, INK, 400, "middle", "sans-serif")}</g><g class="oi" data-k="2">{T(OX+500, 380, "⏰", 40, INK, 400, "middle", "sans-serif")}</g></g></g>')
G.append(f'<g id="freiw" opacity="0"><rect x="{OX+560}" y="{GROUND-250}" width="170" height="40" rx="9" fill="#fff" stroke="{TQD}" stroke-width="2.5"/>{T(OX+645, GROUND-223, "FREIWILLIG", 18, TQD)}</g>')

# Grundriss-Fläche (b3–b4), Zentrum (500,-560)
PX, PY = 500, -560
G.append(f'<g id="plan" opacity="0">'
         f'<g id="pdisc" opacity="0"><rect x="{PX-80}" y="{PY-60}" width="420" height="250" fill="none" stroke="{GR}" stroke-width="4" stroke-dasharray="14 10"/>'
         f'{T(PX+130, PY+225, "TYPISCHER DISCOUNTER ≈ 1.000 m²", 20, GR)}</g>'
         f'<rect id="psq" x="{PX-80}" y="{PY-10}" width="200" height="200" fill="rgba(123,63,228,.14)" stroke="{PUR}" stroke-width="5" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
         f'<g id="psqT" opacity="0">{T(PX+20, PY+100, "20 × 20 m", 22, PUR)}</g>'
         f'<g id="psml" opacity="0"><g transform="translate({PX+20} {PY+170}) scale(0.32)">' + market(0, "", "mkS", 0) + '</g></g>'
         f'<g id="year"></g>'
         f'<g id="lawdoc"><g transform="translate({PX+20} {PY+90})"><rect x="-120" y="-150" width="240" height="300" rx="10" fill="#fff" stroke="{INK}" stroke-width="4"/>'
         f'<rect x="-120" y="-150" width="80" height="18" fill="#2F5BD3"/><rect x="-40" y="-150" width="80" height="18" fill="#fff" stroke="#C9CCD3"/><rect x="40" y="-150" width="80" height="18" fill="{RED}"/>'
         f'{T(0, -80, "LOI", 34, INK, 600, "middle", "Unbounded")}'
         + "".join(f'<path class="ll" d="M-90 {-40+k*34} H{90 if k%3 else 50}" stroke="{GR}" stroke-width="7" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>' for k in range(6)) +
         f'</g></g>'
         f'</g>')
# Balken-Fläche FR (b16), Zentrum (1700,-560)
BX, BY = 1700, -560
G.append(f'<g id="bars" opacity="0"><line x1="{BX-260}" y1="{BY+200}" x2="{BX+260}" y2="{BY+200}" stroke="{INK}" stroke-width="3"/>'
         f'<rect id="bar0" x="{BX-190}" y="{BY+200-260}" width="140" height="260" fill="#C9CCD3" stroke="{INK}" stroke-width="2.5"/>'
         f'<rect id="bar1" x="{BX+50}" y="{BY+200-320}" width="140" height="320" fill="{PUR}" fill-opacity=".85" stroke="{INK}" stroke-width="2.5"/>'
         f'{T(BX-120, BY+235, "2015", 24, INK)}{T(BX+120, BY+235, "2018", 24, PUR)}'
         f'{T(BX-120, BY+200-275, "39.000 t", 22, INK)}<g id="bar1t">{T(BX+120, BY+200-335, "48.000 t", 22, PUR)}</g>'
         f'{T(BX, BY+275, "🇫🇷 SPENDEN DES HANDELS AN LEBENSMITTELBANKEN", 17, "#5D616B", 800, "middle", "JBM")}</g>')
# Raster DE (b17–b19), Zentrum (1100,1400)
RX, RY_ = 1100, 1400
cells = []
for k in range(100):
    r, c = divmod(k, 10)
    cat = "h" if k < 52 else ("r" if k < 59 else "o")
    cells.append(f'<rect class="cell" data-k="{k}" data-cat="{cat}" x="{RX-250+c*50+4}" y="{RY_-260+r*50+4}" width="42" height="42" rx="7" fill="#fff" stroke="#C9CCD3" stroke-width="2"/>')
G.append(f'<g id="grid" opacity="0">{"".join(cells)}'
         f'<g id="gbin"><g transform="translate({RX} {RY_+60}) scale(2.6)"><path d="M-34 -78 L34 -78 L27 0 L-27 0 Z" fill="#9CA2AD" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
         f'<rect x="-40" y="-90" width="80" height="13" rx="4" fill="#7E8592" stroke="{INK}" stroke-width="2.5"/></g>{T(RX, RY_+110, "WEGGEWORFENES ESSEN · 🇩🇪", 22, INK)}</g>'
         f'<g id="gsm" opacity="0"><g transform="translate({RX+290} {RY_+40}) scale(0.42)">' + market(0, "", "mkG", 0) + f'</g>'
         f'<path d="M{RX+225} {RY_-60} L{RX+355} {RY_+60} M{RX+355} {RY_-60} L{RX+225} {RY_+60}" stroke="{RED}" stroke-width="9" stroke-linecap="round"/></g>'
         f'</g>')
G.append('</g>')  # world
xs = "".join(G)
stage.append(mm(f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0">{xs}</svg>', 40, 440, 1000, 800, A("b1", "end", -0.6) + ' data-sfx="none"'))

# ---- große Zahlen (Bildschirm-Ebene, auf der Bühne) ----
def big(html, x, y, i, o, d=0.0, w=None, extra=""):
    stage.append(el(html, x, y, A(i, o, d) + ' data-sfx="glass"' + extra, w))
big(f'<div class="num" style="color:{INK};font-size:150px"><span style="color:#8A8F99">§</span> 2016</div>', 260, 520, "b3", "b3@400", 0.2)
big(f'<div class="num" style="color:{PUR};font-size:150px">{cnt(400, "b3@400", 0, -0.2)}<span style="font-size:70px;letter-spacing:-2px"> m²</span></div>', 300, 500, "b3@400", "b5", -0.2)
for n, a, o in (("1", "b5@Erstens", "b7"), ("2", "b7@Zweitens", "b10"), ("3", "b10@Drittens", "b11")):
    big(f'<div class="num" style="color:{PUR};font-size:150px;-webkit-text-stroke:0">{n}.</div>', 80, 470, a, o, -0.1)
big(f'<div class="num" style="color:{PUR};font-size:170px">+{cnt(23, "b16@stiegen", 0, 0)}<span style="font-size:110px"> %</span></div>', 300, 470, "b16@stiegen", "b17", -0.1)
big(f'<div class="num" style="color:{PUR};font-size:88px;letter-spacing:-3px;text-align:center;line-height:1">GUT DIE<br>HÄLFTE</div>', 40, 470, "b18@Hälfte", "end", -0.1, 1000, "")

def cmk(text, i, o, d=0.0, col=PUR, top=1170, sfx="marker"):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:30px">{text}</span></div>',
                    40, top, A(i, o, d) + f' data-sfx="{sfx}"', 1000, CENTER))
def chip(text, i, o, d=0.0, cls="pu", col=PUR, top=1160, sfx=""):
    stage.append(el(f'<div class="chip {cls} mono" style="font-size:34px;font-weight:800;color:{col};background:#fff">{text}</div>', 40, top, A(i, o, d) + sfx, 1000, CENTER))
def stampx(text, x, y, i, o, d=0.0, fs=40):
    stage.append(el(f'<div class="stamp mono" style="font-size:{fs}px">{text}</div>', x, y, A(i, o, d)))
def note(text, i, o, d=0.2, top=1214, left=False):
    stage.append(el(f'<div class="note mono" style="font-size:17px">{text}</div>', 40, top, A(i, o, d) + ' data-sfx="none"', 1000,
                    "display:flex;justify-content:flex-start;padding-left:18px" if left else CENTER))

cmk("JEDEN ABEND: RESTE", "b2@Abend", "b3", -0.1, INK)
cmk("SEIT 2016 · GESETZ IN FRANKREICH", "b3@Gesetz", "b3@400", -0.1, INK)
cmk("AB 400 m² VERKAUFSFLÄCHE", "b3@Quadratmetern", "b4", -0.2, PUR)
cmk("✓ AUCH KLEINE SUPERMÄRKTE", "b4@kleine", "b5", -0.1, TQD, sfx="success")
cmk("PFLICHT: SPENDENVERTRAG ANBIETEN", "b5@Spendenvertrag", "b6", -0.1, PUR)
cmk("REGELMÄSSIG ABHOLEN", "b6@regelmäßig", "b7", -0.1, TQD)
stampx("VERBOTEN", 580, 1010, "b7@verboten", "b9", -0.05, 48)
cmk("DAMIT NIEMAND ES AUS DER TONNE HOLT", "b8@niemand", "b9", -0.1, INK)
stampx("GELDSTRAFE", 560, 980, "b9@Geldstrafe", "b10", -0.1, 48)
note("HEUTE BIS 0,1 % DES JAHRESUMSATZES", "b9@Geldstrafe", "b10", 0.3)
cmk("WER SPENDET, ZAHLT WENIGER STEUERN", "b10@weniger", "b11", -0.1, PUR)
note("60 % DES SPENDENWERTS STEUERLICH ABZIEHBAR", "b10@Steuern", "b11", 0.2)
chip("SPENDEN: EINFACHER + BILLIGER", "b11@einfacher", "b12", -0.1, "tq", TQD, sfx=' data-sfx="success"')
cmk("✕ KEINE PFLICHT", "b12@kein", "b13", -0.1, RED, sfx="fail")
cmk("UNBRAUCHBARMACHEN: KEIN VERBOT", "b13@Unbrauchbarmachen", "b14", -0.1, GR)
cmk("SPENDEN = FREIWILLIG", "b14@freiwillig", "b15", -0.1, TQD)
cmk("SELBST ORGANISIEREN", "b15@selbst", "b15@Tonne", -0.1, INK)
cmk("TONNE = OFT EINFACHER", "b15@Tonne", "b16", -0.1, RED)
note("QUELLE: BANQUES ALIMENTAIRES, 2015 → 2018 (GERUNDET)", "b16", "b17", 0.4)
cmk("NICHT DAS MEISTE IM SUPERMARKT", "b17@nicht", "b18", -0.1, RED)
cmk("HAUSHALTE ≈ 52 % · HANDEL ≈ 7 %", "b18@Haushalten", "end", -0.2, PUR)
note("UBA 2026, DATEN 2024 · 100 FELDER = ALLES WEGGEWORFENE ESSEN", "b18", "end", 0.3)

# ---- Kamera-Keyframes: (anchor, offset, cx, cy, scale) ----
CAM = [("b1", -1, 1100, 740, 0.45), ("b1@Tonne", 0.3, 1100, 730, 0.48),
       ("b2", -0.2, 1100, 730, 0.48), ("b2", 0.6, 250, 470, 1.9), ("b2@Mindesthaltbarkeitsdatum", 0.6, 250, 470, 2.0),
       ("b3", -0.1, 250, 470, 2.0), ("b3", 0.9, 520, -560, 1.5), ("b3@400", -0.3, 520, -560, 1.5), ("b4", -0.2, 520, -560, 1.5), ("b4", 0.6, 640, -540, 1.25),
       ("b5", -0.2, 640, -540, 1.25), ("b5", 0.8, 520, 450, 0.95), ("b6", 0, 520, 450, 0.95),
       ("b7", -0.2, 520, 450, 0.95), ("b7", 0.6, 150, 470, 1.7), ("b9", 0, 150, 470, 1.7), ("b9", 0.6, 300, 470, 1.3),
       ("b10", -0.2, 300, 470, 1.3), ("b10", 0.5, 420, 450, 1.45), ("b11", -0.2, 420, 450, 1.45), ("b11", 0.5, 500, 450, 0.95),
       ("b12", -0.3, 500, 450, 0.95), ("b12", 0.9, OX+500, 450, 0.95), ("b13", -0.1, OX+500, 450, 0.95), ("b13", 0.5, OX+170, 470, 1.6),
       ("b14", -0.2, OX+170, 470, 1.6), ("b14", 0.5, OX+520, 450, 0.95), ("b15@selbst", -0.3, OX+520, 450, 0.95), ("b15@Tonne", -0.3, OX+300, 460, 1.15),
       ("b16", -0.3, OX+300, 460, 1.15), ("b16", 0.9, 1700, -640, 1.0), ("b17", -0.3, 1700, -640, 1.0), ("b17", 0.9, 1100, 1330, 0.9)]
# Kiste FR: (anchor, offset, x, y, scale, opacity)
CRF = [("b1", -1, 380, GROUND, 1, 1), ("b1", 0.6, 380, GROUND, 1, 1), ("b1@uns", -0.2, 520, GROUND, 1, 0), ("b2", 0, 380, GROUND, 1, 0),
       ("b2@Brot", -0.2, 380, GROUND, 1, 1), ("b6@abholen", -0.4, 380, GROUND, 1, 1), ("b6@abholen", 0.0, 452, GROUND-50, 0.6, 0),
       ("b7", 0.0, 380, GROUND, 1, 1), ("b7@unbrauchbar", -0.1, 380, GROUND, 1, 1), ("b7@unbrauchbar", 0.5, 95, GROUND-70, 0.8, 1),
       ("b9", 0.4, 95, GROUND-70, 0.8, 1), ("b9", 0.6, 95, GROUND-70, 0.8, 0), ("b10", -0.1, 380, GROUND, 1, 0), ("b11", -0.1, 380, GROUND, 1, 1)]
CRD = [("b1", -1, OX+380, GROUND, 1, 1), ("b1@uns", -0.1, OX+380, GROUND, 1, 1), ("b1@Tonne", 0.0, OX+95, GROUND-70, 0.8, 1), ("b1@Tonne", 0.6, OX+95, GROUND-70, 0.8, 0),
       ("b12", 0, OX+380, GROUND, 1, 0), ("b14", -0.1, OX+380, GROUND, 1, 1), ("b14@Tafeln", -0.4, OX+380, GROUND, 1, 1), ("b14@Tafeln", 0.0, OX+452, GROUND-50, 0.6, 0),
       ("b15", 0.0, OX+380, GROUND, 1, 1), ("b15@Tonne", -0.1, OX+380, GROUND, 1, 1), ("b15@Tonne", 0.5, OX+95, GROUND-70, 0.8, 1)]
# Transporter: (anchor, offset, x) – mit Kiste ab 'load'
VF = [("b1", -1, 700), ("b1", 0.3, 452), ("b1@Essen", 0.2, 452), ("b1@uns", 0.6, 700), ("b6", -0.1, 700), ("b6", 0.9, 452), ("b6@abholen", 0.3, 452), ("b6@abholen", 1.3, 700)]
VD = [("b1", -1, OX+700), ("b14", -0.1, OX+700), ("b14@freiwillig", -0.4, OX+452), ("b14@Tafeln", 0.2, OX+452), ("b14@Tafeln", 1.2, OX+700)]
LOADF = [("b1@Essen", -0.1, "b1@uns", 0.6), ("b6@abholen", 0.0, "b7", 0.0)]
LOADD = [("b14@Tafeln", 0.0, "b15", 0.0)]
PANJS = dict(OX=OX, GROUND=GROUND, CAM=CAM, CRF=CRF, CRD=CRD, VF=VF, VD=VD, LOADF=LOADF, LOADD=LOADD)
