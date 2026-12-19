# ================= Bühne "Tragik der Allmende" =================
# Durchgehend: Bucht in Draufsicht auf Millimeterpapier, 10 Boote rundum (lila = Hauptdarsteller), 100 Fische als Schwarm,
# Bestands-Anzeige rechts mit Nachwuchs-Grenze + große Prozentzahl. Maßstabswechsel: Bucht schrumpft in die Karte
# Neufundland/Grand Banks (Natural Earth 50m), danach Zoom zurück in die Bucht. Fische/Boote/Rauch per JS (stage.js).
import math, random
CENTER = "display:flex;justify-content:center"
GEO = json.load(open("geo.json"))
CX0, CY0, BRX, BRY = 430, 470, 330, 248          # Bucht (Wasser)
NB = 10; NF = 100
WATER = "#DDF5F2"; WATER2 = "#BFEDE7"; GR = "#8A8F99"; TQD = "#0E8C7F"
rnd = random.Random(4)
# Küstenlinie: unregelmäßige Ellipse
pts = []
for i in range(120):
    a = 2 * math.pi * i / 120
    r = 1 + 0.045 * math.sin(3 * a + 0.7) + 0.03 * math.sin(7 * a + 2.1) + 0.02 * math.sin(11 * a)
    pts.append((CX0 + BRX * r * math.cos(a), CY0 + BRY * r * math.sin(a)))
COAST = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
# Boote
BOATS = []
for k in range(NB):
    a = math.pi / 2 + 2 * math.pi * k / NB
    BOATS.append((CX0 + 268 * math.cos(a), CY0 + 196 * math.sin(a), math.degrees(a) + 90))
# Fische: Heimatpositionen im Inneren
FISH = []
while len(FISH) < NF:
    x, y = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
    if x * x + y * y < 1: FISH.append((CX0 + 200 * x, CY0 + 140 * y, rnd.uniform(0, 6.28), rnd.uniform(0.6, 1.2)))
G = []
G.append(f'''<defs><filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="wat" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="{WATER}"/><stop offset="1" stop-color="{WATER2}"/></radialGradient>
<radialGradient id="coin" cx=".35" cy=".3"><stop offset="0" stop-color="#FFF3B0"/><stop offset=".6" stop-color="#FFC83D"/><stop offset="1" stop-color="#E0A100"/></radialGradient>
<radialGradient id="smk" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#6B707B" stop-opacity=".55"/><stop offset="1" stop-color="#6B707B" stop-opacity="0"/></radialGradient>
<clipPath id="mapclip"><rect x="0" y="0" width="1000" height="800"/></clipPath></defs>''')
# ---- Karte (Maßstabswechsel) ----
gb, stj = GEO["gb"], GEO["stj"]
G.append(f'<g id="map" opacity="0" clip-path="url(#mapclip)"><g id="mapz"><rect x="-2000" y="-2000" width="5000" height="5000" fill="{WATER}" fill-opacity=".55"/>'
         f'<path d="{GEO["land"]}" fill="#F7F7F9" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
         f'<ellipse id="gbm" cx="{gb["x"]:.0f}" cy="{gb["y"]:.0f}" rx="120" ry="70" fill="{PUR}" fill-opacity=".10" stroke="{PUR}" stroke-width="3" stroke-dasharray="9 7"/>'
         f'<text x="{gb["x"]+10:.0f}" y="{gb["y"]+108:.0f}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="24" fill="{PUR}">GRAND BANKS</text>'
         f'<text x="250" y="300" text-anchor="middle" font-family="JBM" font-weight="800" font-size="30" fill="{INK}" letter-spacing="4">KANADA</text>'
         f'<text x="{stj["x"]-95:.0f}" y="{stj["y"]-70:.0f}" text-anchor="middle" font-family="JBM" font-weight="700" font-size="20" fill="#5D616B">NEUFUNDLAND</text>'
         f'<text x="820" y="700" text-anchor="middle" font-family="JBM" font-weight="700" font-size="22" fill="{TQD}" letter-spacing="3">ATLANTIK</text>')
SHIP = ('<path d="M-70 -16 L52 -16 L78 0 L52 16 L-70 16 Z" fill="#fff" stroke="#0B0B10" stroke-width="4" stroke-linejoin="round"/>'
        '<rect x="-52" y="-10" width="38" height="20" rx="3" fill="#0B0B10"/><rect x="0" y="-8" width="30" height="16" rx="3" fill="none" stroke="#0B0B10" stroke-width="3"/>'
        '<path d="M-70 -10 L-150 -42 M-70 10 L-150 42" stroke="#7A7F8C" stroke-width="2.5" stroke-dasharray="6 5"/>'
         '<path d="M-150 -42 Q-175 0 -150 42" fill="none" stroke="#7A7F8C" stroke-width="2.5" stroke-dasharray="6 5"/>')
for i in range(3):
    G.append(f'<g class="ship" data-i="{i}" opacity="0">{SHIP}</g>')
G.append('</g></g>')
# ---- Bucht ----
G.append('<g id="bay">')
G.append(f'<path d="{COAST}" fill="url(#wat)" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>')
for i, s in enumerate((0.78, 0.55)):
    G.append(f'<path d="{COAST}" fill="none" stroke="{TQ}" stroke-opacity=".28" stroke-width="2" stroke-dasharray="10 9" transform="translate({CX0*(1-s):.1f} {CY0*(1-s):.1f}) scale({s})"/>')
# Fabriken (Luft-Szene) an Land
FACT = [(95, 330), (785, 330), (72, 530), (800, 530), (95, 700)]
for i, (x, y) in enumerate(FACT):
    G.append(f'<g class="fac" data-i="{i}" opacity="0" transform="translate({x} {y})"><path d="M-34 0 V-26 L-18 -36 V-26 L-2 -36 V-26 L14 -36 V0 Z" fill="#fff" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>'
             f'<rect x="18" y="-62" width="12" height="62" fill="#fff" stroke="{INK}" stroke-width="3.2"/></g>')
G.append('<g id="fish">' + "".join(
    f'<g class="fi" data-i="{i}" opacity="0"><path d="M-15 0 Q-3 -11 13 0 Q-3 11 -15 0Z M-15 0 L-25 -8 L-24 8Z" fill="{PUR if i % 9 else TQD}" fill-opacity=".85"/></g>' for i in range(NF)) + '</g>')
# Netze + Boote
for k, (x, y, rot) in enumerate(BOATS):
    col = PUR if k == 0 else INK
    fill = PUR if k == 0 else "#fff"
    G.append(f'<g class="boat" data-i="{k}" transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
             f'<path class="net" d="M-40 -26 Q0 -110 40 -26" fill="{TQ}" fill-opacity=".18" stroke="#2B2D35" stroke-width="3" stroke-dasharray="5 4" opacity="0"/>'
             f'<path d="M0 -26 C14 -12 14 14 10 24 L-10 24 C-14 14 -14 -12 0 -26Z" fill="{fill}" stroke="{col}" stroke-width="3.4" stroke-linejoin="round"/>'
             f'<rect x="-5" y="2" width="10" height="12" rx="2" fill="{"#fff" if k == 0 else INK}"/>' + (f'<circle r="34" fill="none" stroke="{PUR}" stroke-width="3" stroke-dasharray="6 6" opacity=".6"/>' if k == 0 else '') + '</g>')
# Quoten-Schilder
for k, (x, y, rot) in enumerate(BOATS):
    a = math.pi / 2 + 2 * math.pi * k / NB
    sx, sy = CX0 + 330 * math.cos(a) * 1.0, CY0 + 262 * math.sin(a)
    G.append(f'<g class="quota" data-i="{k}" opacity="0" transform="translate({sx:.1f} {sy:.1f})"><rect x="-30" y="-17" width="60" height="34" rx="7" fill="#fff" stroke="{TQD}" stroke-width="3"/>'
             f'<text class="qt" y="9" text-anchor="middle" font-family="JBM" font-weight="800" font-size="22" fill="{TQD}">5</text></g>')
# Schadens-Tags (−1/10)
G.append('<g id="dmg">' + "".join(f'<g class="dm" data-i="{k}" opacity="0"><circle r="17" fill="#fff" stroke="{RED}" stroke-width="3"/><text y="7" text-anchor="middle" font-family="JBM" font-weight="800" font-size="18" fill="{RED}">−⅒</text></g>' for k in range(NB)) + '</g>')
# Münzen beim lila Boot
G.append('<g id="coins">' + "".join(f'<g class="cn" data-i="{i}" opacity="0"><ellipse rx="17" ry="7" fill="url(#coin)" stroke="#B57F00" stroke-width="2"/></g>' for i in range(10)) + '</g>')
G.append(f'<text id="cntxt" x="0" y="0" text-anchor="middle" font-family="JBM" font-weight="800" font-size="24" fill="#B57F00" opacity="0">+ €</text>')
# Zurückhaltendes Boot: Hand + Pfeil
G.append(f'<g id="hold" opacity="0"><circle r="24" fill="#fff" stroke="{GR}" stroke-width="3"/><text y="9" text-anchor="middle" font-size="26">✋</text></g>')
G.append(f'<path id="steal" d="" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="9 7" stroke-linecap="round" opacity="0"/>')
# Rauch
G.append('<g id="smoke">' + "".join(f'<circle class="sm" data-i="{i}" r="30" fill="url(#smk)" opacity="0"/>' for i in range(60)) + '</g>')
G.append(f'<rect id="haze" x="0" y="0" width="1000" height="800" fill="#6B707B" opacity="0"/>')
G.append('</g>')  # bay
# ---- Bestands-Anzeige ----
GX, GY0, GY1 = 884, 200, 680
G.append(f'<g id="gauge"><text x="{GX+28}" y="{GY0-22}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="20" fill="#5D616B">BESTAND</text>'
         f'<rect x="{GX}" y="{GY0}" width="56" height="{GY1-GY0}" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/>'
         f'<rect id="gfill" x="{GX+5}" y="{GY1-5}" width="46" height="0" rx="10" fill="{TQ}"/>'
         f'<line x1="{GX-14}" y1="{GY1-0.3*(GY1-GY0):.0f}" x2="{GX+70}" y2="{GY1-0.3*(GY1-GY0):.0f}" stroke="{RED}" stroke-width="3.5" stroke-dasharray="8 6"/>'
         f'<g id="glab"><text x="{GX+28}" y="{GY1+34}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="19" fill="{RED}">NACHWUCHS-</text><text x="{GX+28}" y="{GY1+56}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="19" fill="{RED}">GRENZE ┄</text></g></g>')
G.append(f'<text id="bign" x="{CX0}" y="150" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="112" letter-spacing="-4" fill="{PUR}" style="paint-order:stroke" stroke="#fff" stroke-width="10">100 %</text>')
G.append(f'<text id="bigl" x="{CX0}" y="188" text-anchor="middle" font-family="JBM" font-weight="800" font-size="22" fill="#5D616B">FISCHE IN DER BUCHT · SCHEMATISCH</text>')
# ---- Kabeljau-Raster (Kanada) ----
COD = '<path d="M-20 0 Q-6 -11 14 -3 L20 0 L14 3 Q-6 11 -20 0Z M-20 0 L-28 -8 L-27 8Z"/>'
cg = [f'<g id="codc" opacity="0"><rect x="190" y="150" width="620" height="460" rx="22" fill="#fff" stroke="{INK}" stroke-width="3"/>'
      f'<text x="500" y="196" text-anchor="middle" font-family="JBM" font-weight="800" font-size="24" fill="#5D616B">ERWACHSENE KABELJAUE · SPITZENZEIT = 100</text>']
for i in range(100):
    r_, c_ = divmod(i, 10)
    cg.append(f'<g class="cod" data-i="{i}" transform="translate({275+c_*50} {238+r_*36})" fill="{PUR}">{COD}</g>')
cg.append('</g>')
G.append("".join(cg))
# ---- Arbeitsplätze ----
PER = '<circle cx="0" cy="-14" r="8"/><path d="M-13 14 C-13 0 13 0 13 14Z"/>'
G.append('<g id="jobs" opacity="0">' + "".join(f'<g class="job" data-i="{i}" transform="translate({200+i*55} 735) scale(1.3)" fill="{INK}">{PER}</g>' for i in range(12)) + '</g>')
# ---- Weltweit: 3 Bestände ----
BIGF = '<path d="M-70 0 Q-20 -42 48 -10 L70 0 L48 10 Q-20 42 -70 0Z M-70 0 L-98 -28 L-94 28Z"/>'
G.append(f'<g id="world" opacity="0"><rect x="120" y="250" width="760" height="330" rx="22" fill="#fff" stroke="{INK}" stroke-width="3"/>'
         + "".join(f'<g class="wf" data-i="{i}" transform="translate({270+i*230} 380)" fill="{TQ if i < 2 else RED}">{BIGF}</g>' for i in range(3))
         + f'<text x="500" y="500" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="46" fill="{RED}">MEHR ALS 1 VON 3</text>'
         + f'<text x="500" y="548" text-anchor="middle" font-family="JBM" font-weight="800" font-size="22" fill="#5D616B">FISCHBESTÄNDE IM MEER · ÜBERFISCHT · FAO</text></g>')
xs = "".join(G)
world = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0">{xs}</svg>'
stage.append(mm(world, 40, 440, 1000, 800, A("a1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1170, sfx="marker"):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:30px">{text}</span></div>',
                    40, top, A(i, o, d) + f' data-sfx="{sfx}"', 1000, CENTER))
def chip(text, i, o, d=0.0, cls="pu", col=PUR, top=1160, sfx=""):
    stage.append(el(f'<div class="chip {cls} mono" style="font-size:32px;font-weight:800;color:{col};background:#fff">{text}</div>', 40, top, A(i, o, d) + sfx, 1000, CENTER))
def stampx(text, x, y, i, o, d=0.0, fs=40):
    stage.append(el(f'<div class="stamp mono" style="font-size:{fs}px">{text}</div>', x, y, A(i, o, d)))

chip("10 FISCHER · 1 SCHWARM", "a2@zehn", "a3", -0.1, sfx=' data-sfx="none"')
cmk("+ NACHWUCHS JEDES JAHR", "a3@nachwächst", "a3@aber", -0.1, TQD)
cmk("NUR WENN GENUG ÜBRIG BLEIBEN", "a3@genug", "a4", -0.1, RED)
cmk("1 NETZ MEHR", "a4@Netz", "a4@Extra-Fang", -0.1)
cmk("EXTRA-FANG = GANZ FÜR IHN", "a4@Extra-Fang", "a5", -0.1)
cmk("SCHADEN TRIFFT ALLE 10", "a5@Schaden", "a5@Gewinn", -0.1, RED)
# Gewinn vs. Schaden (ein Overlay)
stage.append(el(f'''<div class="card" style="position:relative;padding:22px 30px;width:760px">
<div class="row" style="gap:18px;margin-bottom:14px"><span class="mono" style="width:190px;font-size:26px;font-weight:800;color:{PUR}">GEWINN</span><div class="hbar" style="width:440px;height:34px"><div class="gbar2" id="gbarA" style="width:100%;background:{PUR}"></div></div><span class="mono" style="font-size:26px;font-weight:800;color:{PUR}">1/1</span></div>
<div class="row" style="gap:18px"><span class="mono" style="width:190px;font-size:26px;font-weight:800;color:{RED}">SCHADEN</span><div class="hbar" style="width:440px;height:34px"><div class="gbar2" id="gbarB" style="width:10%;background:{RED}"></div></div><span class="mono" style="font-size:26px;font-weight:800;color:{RED}">1/10</span></div>
<div class="mono small grey" style="margin-top:10px;text-align:center">FÜR DEN FISCHER MIT DEM EXTRA-NETZ</div></div>''',
                160, 1040, A("a5@Gewinn", "a6", -0.2) + ' data-sfx="glass"'))
cmk("✋ ZURÜCKHALTEN BRINGT NICHTS", "a6@zurückhält", "a6@anderen", 0.0, GR)
cmk("DIE ANDEREN FANGEN SIE", "a6@anderen", "a7", -0.1, RED)
cmk("ALLE FISCHEN MEHR", "a7@alle", "a7@wenige", -0.1)
cmk("UNTER DER NACHWUCHS-GRENZE", "a7@wenige", "a7@bricht", -0.1, RED)
stampx("LEER", 330, 760, "a7@zusammen", "a8", -0.05, 54)
stampx("TRAGIK DER ALLMENDE", 190, 760, "a8@Tragik", "a9", -0.1, 46)
cmk("ALLMENDE = ALLE DÜRFEN ES FREI NUTZEN", "a8@heißt", "a9", -0.2, PUR)
cmk("RIESIGE FANGFLOTTEN", "a9@riesigen", "a10", -0.1, INK)
stage.append(el(f'<div class="col"><div class="num" style="font-size:150px;color:{RED};text-shadow:0 0 18px #fff,0 0 8px #fff">1&nbsp;%</div><div class="mono" style="font-size:26px;font-weight:800;color:#5D616B;background:rgba(255,255,255,.92);border-radius:8px;padding:2px 10px">1992 · VERGLICHEN MIT SPITZENZEITEN</div></div>',
                40, 1060, A("a10@Prozent", "a11", -0.1) + ' data-sfx="none"', 1000, CENTER))
stampx("FANGVERBOT 1992", 560, 720, "a11@verbieten", "a12", -0.1, 40)
cmk("ZEHNTAUSENDE JOBS WEG", "a11@Zehntausende", "a12", -0.1, RED, top=1100)
cmk("FESTE FANGMENGEN · STAAT KONTROLLIERT", "a12@Feste", "a12@klappt", -0.1, TQD)
chip("✓ FISCHE ERHOLEN SICH", "a12@erholen", "a13", -0.2, "tq", TQD, sfx=' data-sfx="success"')
cmk("ZU HOCH · KAUM KONTROLLIERT", "a13@hoch", "a13@Deshalb", -0.1, RED)
cmk("JEDER NUTZT SIE – DEN SCHADEN TRAGEN ALLE", "a14@nutzt", "end", -0.1, GR)
stage.append(el('<div class="note mono" style="font-size:17px">QUELLEN: HARDIN 1968 · CANADIAN ENCYCLOPEDIA · FAO 2025/26</div>', 40, 452, A("a9", "a14", 0.3) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-start;padding-left:18px"))

KEYS = dict(
 pop=[("a1", -1, 0.72), ("a3@nachwächst", -0.2, 0.72), ("a3@nachwächst", 1.0, 1.0), ("a4@Netz", -0.2, 1.0), ("a4@Netz", 0.9, 0.9),
      ("a6@anderen", -0.3, 0.9), ("a6@anderen", 0.8, 0.82), ("a7@alle", -0.2, 0.82), ("a7@wenige", 0.0, 0.24), ("a7@bricht", -0.2, 0.24), ("a7@zusammen", 0.5, 0.03),
      ("a12@Feste", -0.2, 0.03), ("a12@erholen", 0.6, 0.62), ("a13@hoch", -0.2, 0.62), ("a13@Deshalb", 0.0, 0.40)],
)
PANJS = dict(CX0=CX0, CY0=CY0, NF=NF, NB=NB, BOATS=BOATS, FISH=FISH, FACT=FACT, GX=GX, GY0=GY0, GY1=GY1, GB=gb, KEYS=KEYS)
