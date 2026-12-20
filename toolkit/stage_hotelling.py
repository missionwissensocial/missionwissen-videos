# ================= Bühne "Hotelling-Gesetz" =================
# Durchgehend: lange Straße in Draufsicht auf Millimeterpapier, 100 Häuser (25 Spalten × 4 Reihen, gleich verteilt),
# zwei eigene neutrale Burger-Läden (lila = Hauptdarsteller links, türkis rechts; KEINE Markenlogos/-farben).
# Kundengrenze = Mitte zwischen den Läden (verzögert), Häuser färben sich, große Zähler oben.
# Maßstabswechsel: Hook stark gezoomt auf die zwei Läden Tür an Tür -> Rauszoom auf die ganze Straße -> am Ende wieder rein.
CENTER = "display:flex;justify-content:center"
X0, X1, RY = 70, 930, 430                 # Straße: x(u)=X0+(X1-X0)*u, Mitte y=RY
NC = 20; ROWS = [282, 332, 378, 484, 534]
WATER = "#DDF5F2"; GR = "#8A8F99"; TQD = "#0E8C7F"; ROAD = "#E4E6EB"; SAND = "#F4E6BF"
def X(u): return X0 + (X1 - X0) * u
G = []
G.append(f'''<defs><filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="hot" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFC83D" stop-opacity=".55"/><stop offset="1" stop-color="#FFC83D" stop-opacity="0"/></radialGradient>
<marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="{INK}"/></marker></defs>''')
G.append('<g id="world">')
# Meer (Strand-Szene)
G.append(f'<g id="sea" opacity="0"><rect x="-200" y="120" width="1400" height="175" fill="{WATER}"/>'
         + "".join(f'<path d="M{x} {y} q15 -9 30 0 t30 0" fill="none" stroke="{TQ}" stroke-width="2.5" stroke-linecap="round" opacity=".7"/>' for x in range(20, 980, 120) for y in (170, 235))
         + f'<text x="500" y="210" text-anchor="middle" font-family="JBM" font-weight="800" font-size="24" fill="{TQD}" letter-spacing="6">MEER</text></g>')
# Querstraße (Verkehr)
G.append(f'<g id="cross" opacity="0"><rect x="470" y="-300" width="60" height="1400" fill="{ROAD}"/><line x1="500" y1="-300" x2="500" y2="1100" stroke="#fff" stroke-width="3" stroke-dasharray="16 14"/></g>')
G.append(f'<circle id="hotc" cx="500" cy="{RY}" r="230" fill="url(#hot)" opacity="0"/>')
# Straße
G.append(f'<rect id="road" x="{X0-30}" y="{RY-25}" width="{X1-X0+60}" height="50" rx="25" fill="{ROAD}" stroke="{INK}" stroke-width="2.5"/>'
         f'<line x1="{X0}" y1="{RY}" x2="{X1}" y2="{RY}" stroke="#fff" stroke-width="3" stroke-dasharray="18 14"/>')
# Autos
G.append('<g id="cars">' + "".join(f'<g class="car" data-i="{i}" opacity="0"><rect x="-13" y="-7" width="34" height="18" rx="6" fill="#fff" stroke="{INK}" stroke-width="2.5"/></g>' for i in range(14)) + '</g>')
# Häuser
HOUSE = '<path d="M-15 12 V-4 L0 -16 L15 -4 V12 Z" stroke-width="2.6" stroke-linejoin="round"/>'
G.append('<g id="houses">' + "".join(
    f'<g class="hs" data-c="{c}" data-r="{r}" transform="translate({X((c+.5)/NC):.1f} {y})" fill="#fff" stroke="{INK}">{HOUSE}</g>'
    for r, y in enumerate(ROWS) for c in range(NC)) + '</g>')
# Beispiel-Wege (Szene "nächster Laden")
G.append(f'<g id="demo" opacity="0" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="6 5">'
         f'<path d="M{X(3.5/NC):.0f} {ROWS[2]+16} Q{X(3.5/NC):.0f} {RY-20} {X(.25)-30:.0f} {RY-14}" marker-end="url(#ah)"/>'
         f'<path d="M{X(8.5/NC):.0f} {ROWS[3]-16} Q{X(8.5/NC):.0f} {RY+20} {X(.25)+30:.0f} {RY+14}" marker-end="url(#ah)"/>'
         f'<path d="M{X(13.5/NC):.0f} {ROWS[2]+16} Q{X(13.5/NC):.0f} {RY-20} {X(.75)-30:.0f} {RY-14}" marker-end="url(#ah)"/>'
         f'<path d="M{X(18.5/NC):.0f} {ROWS[3]-16} Q{X(18.5/NC):.0f} {RY+20} {X(.75)+30:.0f} {RY+14}" marker-end="url(#ah)"/></g>')
# Grenze
G.append(f'<g id="bnd" opacity="0"><line x1="0" y1="300" x2="0" y2="560" stroke="{INK}" stroke-width="3.5" stroke-dasharray="10 8"/>'
         f'<rect x="-62" y="268" width="124" height="30" rx="8" fill="#fff" stroke="{INK}" stroke-width="2.5"/><text y="290" text-anchor="middle" font-family="JBM" font-weight="800" font-size="19" fill="{INK}">GRENZE</text>'
         f'<text id="barr" y="588" text-anchor="middle" font-family="JBM" font-weight="800" font-size="34" fill="{INK}" opacity="0">→</text></g>')
# Lineal
G.append(f'<g id="ruler" opacity="0"><line x1="{X0}" y1="610" x2="{X1}" y2="610" stroke="{INK}" stroke-width="2.5"/>'
         + "".join(f'<line x1="{X(u):.0f}" y1="598" x2="{X(u):.0f}" y2="622" stroke="{INK}" stroke-width="2.5"/><text x="{X(u):.0f}" y="652" text-anchor="middle" font-family="JBM" font-weight="800" font-size="24" fill="{c}">{l}</text>'
                   for u, l, c in ((0, "0", INK), (.25, "1/4", PUR), (.5, "1/2", INK), (.75, "3/4", TQD), (1, "1", INK)))
         + f'<text x="500" y="684" text-anchor="middle" font-family="JBM" font-weight="700" font-size="18" fill="#5D616B">LÄNGE DER STRASSE</text></g>')
# Laufwege (Haken)
G.append(f'<g id="walk" opacity="0"><circle cx="{X(.5/NC):.1f}" cy="{ROWS[4]}" r="24" fill="none" stroke="{RED}" stroke-width="3"/>'
         f'<line id="wOld" x1="{X(.5/NC):.1f}" y1="610" x2="{X(.25):.1f}" y2="610" stroke="{GR}" stroke-width="6" stroke-dasharray="10 8" stroke-linecap="round"/>'
         f'<text x="{X(.25)+14:.0f}" y="618" font-family="JBM" font-weight="800" font-size="22" fill="{GR}">VORHER: 1/4 STRASSE</text>'
         f'<line id="wNew" x1="{X(.5/NC):.1f}" y1="650" x2="{X(.5/NC):.1f}" y2="650" stroke="{PUR}" stroke-width="8" stroke-linecap="round"/>'
         f'<text id="wNewT" x="{X(.485)+14:.0f}" y="659" font-family="JBM" font-weight="800" font-size="22" fill="{PUR}" opacity="0">JETZT: FAST 1/2</text></g>')
# Geister-Laden (alte Position)
G.append(f'<g id="ghost" opacity="0" transform="translate({X(.25):.1f} {RY})"><rect x="-30" y="-27" width="60" height="54" rx="10" fill="none" stroke="{PUR}" stroke-width="3" stroke-dasharray="7 6"/></g>')
# Läden
def shop(i, col):
    return (f'<g class="shop" data-i="{i}" opacity="0"><g class="shb">'
            f'<rect x="-30" y="-27" width="60" height="54" rx="10" fill="#fff" stroke="{col}" stroke-width="3.5"/>'
            f'<path d="M-30 -14 H30" stroke="{col}" stroke-width="3"/>'
            + "".join(f'<path d="M{-30+k*12} -27 h12 v13 h-12z" fill="{col if k%2==0 else "#fff"}" fill-opacity="{.9 if k%2==0 else 1}"/>' for k in range(5)) +
            f'<rect x="-30" y="-27" width="60" height="54" rx="10" fill="none" stroke="{col}" stroke-width="3.5"/>'
            f'<text class="ico" y="19" text-anchor="middle" font-size="26">🍔</text></g>'
            f'<g class="slab" opacity="0" transform="translate(0 {-92 if i==0 else 0})"><rect x="-58" y="34" width="116" height="24" rx="6" fill="#fff" stroke="{col}" stroke-width="2"/>'
            f'<text y="52" text-anchor="middle" font-family="JBM" font-weight="800" font-size="14" fill="{col}">{["McDONALD&#8217;S","BURGER KING"][i]}</text></g></g>')
G.append(shop(0, PUR) + shop(1, TQD))
G.append(f'<g id="eye" opacity="0"><g transform="scale(1.7)"><path d="M0 0 L-14 -22 L14 -22Z" fill="#fff" stroke="{TQD}" stroke-width="2.5"/><rect x="-36" y="-72" width="72" height="52" rx="14" fill="#fff" stroke="{TQD}" stroke-width="3"/><text y="-36" text-anchor="middle" font-size="30">👀</text></g></g>')
G.append('</g>')  # world
# Zähler
G.append(f'<g id="cnts" opacity="0"><text id="cL" x="250" y="205" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="118" letter-spacing="-4" fill="{PUR}" style="paint-order:stroke" stroke="#fff" stroke-width="10">50</text>'
         f'<text id="cR" x="750" y="205" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="118" letter-spacing="-4" fill="{TQD}" style="paint-order:stroke" stroke="#fff" stroke-width="10">50</text>'
         f'<text x="500" y="165" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="64" fill="#C9CCD3">:</text>'
         f'<text x="500" y="250" text-anchor="middle" font-family="JBM" font-weight="800" font-size="21" fill="#5D616B">KUNDEN VON 100 · SCHEMATISCH</text></g>')
xs = "".join(G)
stage.append(mm(f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0">{xs}</svg>', 40, 440, 1000, 800, A("h1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1170, sfx="marker"):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:30px">{text}</span></div>',
                    40, top, A(i, o, d) + f' data-sfx="{sfx}"', 1000, CENTER))
def chip(text, i, o, d=0.0, cls="pu", col=PUR, top=1160, sfx=""):
    stage.append(el(f'<div class="chip {cls} mono" style="font-size:34px;font-weight:800;color:{col};background:#fff">{text}</div>', 40, top, A(i, o, d) + sfx, 1000, CENTER))
def stampx(text, x, y, i, o, d=0.0, fs=40):
    stage.append(el(f'<div class="stamp mono" style="font-size:{fs}px">{text}</div>', x, y, A(i, o, d)))

cmk("100 LEUTE · GLEICH VERTEILT", "h2@hundert", "h3", -0.1, INK)
cmk("JEDER GEHT ZUM NÄCHSTEN LADEN", "h3@nächsten", "h4", -0.2, INK)
cmk("JE 1/4 VOM ENDE ENTFERNT", "h4@Viertel", "h5", -0.1, PUR)
chip("50 : 50", "h5@Hälfte", "h6", -0.1, sfx=' data-sfx="glass"')
cmk("GRENZE = MITTE ZWISCHEN DEN LÄDEN", "h6@Grenze", "h7", -0.1, INK)
cmk("LILA RÜCKT ZUR MITTE", "h7@rückt", "h8", -0.1, PUR)
cmk("MEHR KUNDEN FÜR LILA", "h8@nächste", "h10", -0.2, PUR)
cmk("TÜRKIS VERLIERT KUNDEN → RÜCKT NACH", "h10@weniger", "h11", -0.1, TQD)
cmk("✕ KEINER KANN ZURÜCK", "h12@keiner", "h13", -0.1, RED, sfx="fail")
cmk("WEGRÜCKEN = KUNDEN VERLIEREN", "h13@verliert", "h14", -0.1, RED)
cmk("2× SO WEIT", "h14@doppelt", "h15", -0.1, RED)
stampx("HOTELLING-GESETZ", 250, 1010, "h15@Hotelling-Gesetz", "h16", -0.1, 44)
stage.append(el('<div class="note mono" style="font-size:19px">HAROLD HOTELLING · ÖKONOM · 1929</div>', 40, 1180, A("h15@Harold", "h16", -0.2) + ' data-sfx="none"', 1000, CENTER))
cmk("🍦 EISDIELEN AM STRAND", "h16@Eisdielen", "h16@Tankstellen", -0.1, TQD)
cmk("⛽ TANKSTELLEN", "h16@Tankstellen", "h17", -0.1, INK)
cmk("VIELE LEUTE KOMMEN VORBEI", "h17@viele", "h18", -0.1, "#B57F00")
cmk("SCHAUEN SICH DEN STANDORT AB", "h18@schauen", "h19", -0.1, TQD)
chip("TÜR AN TÜR", "h19@Tür", "end", -0.1, sfx=' data-sfx="success"')
stage.append(el('<div class="note mono" style="font-size:17px">MODELL: HOTELLING 1929 · SCHEMATISCH · EIGENE ZEICHNUNG, KEINE LOGOS</div>', 40, 452, A("h2", "h17", 0.4) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-start;padding-left:18px"))

# Laden-Positionen (u entlang der Straße): (anchor, offset, uL, uR)
POS = [("h1", -1, .465, .535), ("h3", -0.3, .465, .535), ("h3@Burgerladen", 0.0, .25, .75),
       ("h7@rückt", -0.1, .25, .75), ("h7@rückt", 0.8, .40, .75),
       ("h10@rückt", -0.1, .40, .75), ("h10@rückt", 0.8, .40, .60),
       ("h11@weiter", -0.2, .40, .60), ("h11@weiter", 0.4, .455, .60), ("h11@weiter", 0.8, .455, .545),
       ("h11@weiter", 1.2, .465, .545), ("h11@weiter", 1.6, .465, .535),
       ("h13@wegrückt", -0.1, .465, .535), ("h13@wegrückt", 0.45, .37, .535), ("h13@anderen", 0.5, .37, .535), ("h13@anderen", 1.0, .465, .535)]
PANJS = dict(X0=X0, X1=X1, RY=RY, NC=NC, POS=POS)
