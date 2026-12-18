# ================= Bühne "Abnehmender Grenznutzen" =================
# Durchgehendes Diagramm: x = Vermögen (linear, Skala zoomt), y = persönlicher Nutzen (Modell u = ln(1 + m/1000)).
# Hauptdarsteller: Münze auf der Kurve. Maßstabswechsel: Rauszoom bis 1 Bio. €, danach zwei Lupen mit gleichem Maßstab.
CENTER = "display:flex;justify-content:center"
OX, OY, XW, YH = 120, 660, 790, 430
IC = dict(
 brot='<path d="M10 30c0-10 6-16 14-16s14 6 14 16v8H10z"/><path d="M18 22l3 5M24 20l2 6M30 22l1 5"/>',
 haus='<path d="M8 24L24 10l16 14"/><path d="M13 21v18h22V21"/><path d="M21 39v-9h6v9"/>',
 feuer='<path d="M24 41c-8 0-12-6-12-12 0-8 8-11 8-19 5 3 7 8 6 12 2-1 3-3 3-5 4 4 7 8 7 13 0 6-4 11-12 11z"/>',
 handy='<rect x="15" y="7" width="18" height="34" rx="4"/><path d="M21 35h6"/>',
 auto='<path d="M7 30l4-10h26l4 10v7H7z"/><circle cx="15" cy="37" r="4"/><circle cx="33" cy="37" r="4"/><path d="M13 20l3-6h16l3 6"/>',
 flug='<path d="M6 28l36-14-6 10 6 2-8 4-14 2-6 8h-4l2-9-6-3z"/>',
 villa='<path d="M6 40h36M10 40V22l14-10 14 10v18"/><path d="M18 40v-8h12v8M15 26h4M29 26h4"/>',
 uhr='<circle cx="24" cy="24" r="10"/><path d="M24 18v6l4 3M19 6h10l1 8M19 42h10l1-8"/>',
 ring='<circle cx="24" cy="30" r="11"/><path d="M18 13l6-7 6 7-6 6z"/>',
 sport='<path d="M4 32c4-8 10-11 20-11 8 0 13 3 20 9v5H4z"/><circle cx="13" cy="36" r="4"/><circle cx="35" cy="36" r="4"/><path d="M16 22l6-5h8"/>',
 chart='<path d="M6 40h36M8 34l10-10 8 6 14-16"/><path d="M32 14h8v8"/>',
 bild='<rect x="7" y="11" width="34" height="26" rx="2"/><path d="M11 33l9-10 7 7 5-5 6 8"/><circle cx="30" cy="18" r="3"/><path d="M18 11l6-6 6 6"/>')
def icon(k, col, s=42): return f'<svg width="{s}" height="{s}" viewBox="0 0 48 48" fill="none" stroke="{col}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</svg>'
TQD = "#0E8C7F"; GR = "#6B707B"
# Stufen: (m0, m1, farbe, icon, anker)
STEPS = [(0, 3000, TQ, "brot", "g4@Essen"), (3000, 8000, TQ, "haus", "g4@Miete"), (8000, 12000, TQ, "feuer", "g4@Heizung"),
         (12000, 30000, PUR, "handy", "g5@Handy"), (30000, 80000, PUR, "auto", "g5@Auto"), (80000, 150000, PUR, "flug", "g5@Fernreise"), (150000, 400000, PUR, "villa", "g5@Haus"),
         (400000, 1000000, "#8A8F99", "uhr", "g6@Uhren"), (1000000, 2000000, "#8A8F99", "ring", "g6@Schmuck"), (2000000, 3200000, "#8A8F99", "sport", "g6@Sportwagen"), (3200000, 4500000, "#8A8F99", "chart", "g6@an")]
MARK = [(1.3e6, "MINDESTLOHN · 45 J.", TQD, "g8@Mindestlohn"), (5.2e10, "REICHSTER DEUTSCHER", PUR, "g9@reichste"), (8.0e11, "REICHSTER MENSCH", RED, "g10@Welt")]
G = []
G.append(f'''<defs><linearGradient id="fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PUR}" stop-opacity=".20"/><stop offset="1" stop-color="{PUR}" stop-opacity="0"/></linearGradient>
<filter id="gl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="coin" cx=".35" cy=".3"><stop offset="0" stop-color="#FFF3B0"/><stop offset=".6" stop-color="#FFC83D"/><stop offset="1" stop-color="#E0A100"/></radialGradient>
<clipPath id="plot"><rect x="{OX-6}" y="60" width="{XW+40}" height="{OY-54}"/></clipPath></defs>''')
G.append('<g id="chart">')
G.append(f'<rect id="flatband" x="0" y="150" width="0" height="{OY-150}" fill="{TQ}" fill-opacity=".10" stroke="{TQ}" stroke-width="2" stroke-dasharray="8 6" opacity="0"/>')
G.append(f'<g clip-path="url(#plot)"><path id="carea" d="" fill="url(#fa)"/>')
G.append('<g id="steps">' + "".join(f'<rect class="stp" data-i="{i}" x="0" y="0" width="0" height="0" rx="7" fill="{c}" fill-opacity=".24" stroke="{c}" stroke-width="3" opacity="0"/>' for i, (_, _, c, _, _) in enumerate(STEPS)) + '</g>')
G.append(f'<path id="curve" d="" fill="none" stroke="{PUR}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" filter="url(#gl)"/><path id="curvehl" d="" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".55"/></g>')
# Achsen
G.append(f'<g id="xax"><line x1="{OX}" y1="{OY}" x2="{OX+XW+34}" y2="{OY}" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/><path d="M{OX+XW+48} {OY} l-20 -11 v22z" fill="{INK}"/></g>')
G.append(f'<g id="yax"><line x1="{OX}" y1="{OY}" x2="{OX}" y2="70" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/><path d="M{OX} 56 l-11 20 h22z" fill="{INK}"/></g>')
G.append(f'<rect id="xglow" x="{OX-10}" y="{OY-12}" width="{XW+66}" height="24" rx="12" fill="{PUR}" opacity="0"/>')
G.append(f'<rect id="yglow" x="{OX-12}" y="50" width="24" height="{OY-40}" rx="12" fill="{PUR}" opacity="0"/>')
G.append(f'<text id="xlab" x="{OX+XW+40}" y="{OY-22}" text-anchor="end" font-family="JBM" font-weight="800" font-size="28" fill="{INK}">x · VERMÖGEN →</text>')
G.append(f'<text id="ylab" transform="translate({OX-44} {OY-6}) rotate(-90)" font-family="JBM" font-weight="800" font-size="28" fill="{INK}">y · PERSÖNLICHER NUTZEN →</text>')
G.append('<g id="ticks">' + "".join(f'<g class="tk"><line x1="0" y1="{OY}" x2="0" y2="{OY+14}" stroke="{INK}" stroke-width="3"/><text x="0" y="{OY+44}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="21" fill="#5D616B"></text></g>' for _ in range(4)) + '</g>')
# Marker (Rauszoom)
G.append('<g id="marks">' + "".join(f'<g class="mk2" data-i="{i}" opacity="0"><line class="ml" x1="0" y1="{OY}" x2="0" y2="0" stroke="{c}" stroke-width="3" stroke-dasharray="7 6"/><circle class="md" r="13" fill="#fff" stroke="{c}" stroke-width="5"/>'
                       f'<rect class="mb" x="0" y="0" width="10" height="38" rx="9" fill="#fff" stroke="{c}" stroke-width="2.5"/><text class="mt" x="0" y="0" font-family="JBM" font-weight="800" font-size="21" fill="{c}" text-anchor="middle">{lab}</text></g>' for i, (_, lab, c, _) in enumerate(MARK)) + '</g>')
# Tangente (Grenznutzen)
G.append(f'<g id="tang" opacity="0"><line id="tl" x1="0" y1="0" x2="0" y2="0" stroke="{RED}" stroke-width="5" stroke-linecap="round"/><text id="tt" x="0" y="0" font-family="JBM" font-weight="800" font-size="24" fill="{RED}" text-anchor="middle">GRENZNUTZEN</text></g>')
# Münze
G.append('<g id="coin" opacity="0"><circle r="34" fill="#FFC83D" opacity=".25"/><circle r="23" fill="url(#coin)" stroke="#B57F00" stroke-width="2.5"/><text y="9" text-anchor="middle" font-family="Unbounded" font-weight="700" font-size="24" fill="#8A5E00">€</text></g>')
G.append('</g>')
# ---- Lupen (Studentin / Milliardär), gleicher Maßstab ----
def lens(cx, col, who, start, gid):
    w, h, x0, y0 = 400, 500, cx - 200, 150
    g = (f'<g id="{gid}" opacity="0"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="22" fill="#fff" stroke="{col}" stroke-width="5"/>'
         f'<text x="{cx}" y="{y0-22}" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="30" fill="{col}">{who}</text>'
         f'<text x="{cx}" y="{y0+46}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="22" fill="#5D616B">START: {start}</text>'
         f'<line x1="{x0+40}" y1="{y0+h-90}" x2="{x0+w-30}" y2="{y0+h-90}" stroke="{INK}" stroke-width="3.5"/><line x1="{x0+40}" y1="{y0+h-90}" x2="{x0+40}" y2="{y0+80}" stroke="{INK}" stroke-width="3.5"/>'
         f'<path class="lc" d="" fill="none" stroke="{PUR}" stroke-width="7" stroke-linecap="round"/>'
         f'<rect class="lbar" x="0" y="{y0+h-104}" width="0" height="28" rx="6" fill="{col}" fill-opacity=".3" stroke="{col}" stroke-width="2.5"/>'
         f'<text class="lbt" x="{cx+10}" y="{y0+h-40}" text-anchor="middle" font-family="JBM" font-weight="800" font-size="24" fill="{col}" opacity="0">+10 MIO. €</text>'
         f'<path class="larr" d="" stroke="{col}" stroke-width="8" stroke-linecap="round" fill="none" opacity="0"/><path class="larh" d="" fill="{col}" opacity="0"/>'
         f'<circle class="ldot" r="14" fill="#fff" stroke="{col}" stroke-width="5"/><text class="lres" x="0" y="0" font-family="JBM" font-weight="800" font-size="24" fill="{col}" text-anchor="middle" opacity="0"></text></g>')
    return g
G.append(lens(270, TQ, "STUDENTIN", "1.000 €", "lensA") + lens(730, RED, "MILLIARDÄR", "1 MRD. €", "lensB"))
G.append(f'<g id="paint" opacity="0" transform="translate(730 330)"><rect x="-58" y="-46" width="116" height="92" rx="6" fill="#FFF8E6" stroke="#B57F00" stroke-width="6"/><path d="M-44 30 l26 -30 l18 18 l14 -14 l30 26" fill="none" stroke="{PUR}" stroke-width="5" stroke-linejoin="round"/><circle cx="24" cy="-18" r="9" fill="#FFC83D"/></g>')
xs = "".join(G)
world = f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0">{xs}</svg>'
stage.append(mm(world, 40, 440, 1000, 800, A("g1", "end", -0.6) + ' data-sfx="none"'))
# Icons der Stufen (HTML über der Grafik, Position per JS)
for i, (m0, m1, c, k, a) in enumerate(STEPS):
    stage.append(f'<div class="sic" data-i="{i}" style="position:absolute;left:0;top:0;width:58px;height:58px;border-radius:50%;background:#fff;border:3px solid {c};display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px rgba(26,31,51,.14);opacity:0">{icon(k, c if c != "#8A8F99" else GR, 36)}</div>')

def cmk(text, i, o, d=0.0, col=PUR, top=1170):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:30px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
def big(inner, i, o, d=0.0, sub="", top=462, col="#7B3FE4", fs=140):
    s_ = f'<div class="mono" style="text-align:center;font-size:26px;font-weight:800;color:#5D616B;margin-top:4px;background:rgba(255,255,255,.9);border-radius:8px;padding:2px 10px">{sub}</div>' if sub else ""
    stage.append(el(f'<div class="col"><div class="num" style="font-size:{fs}px;color:{col};white-space:nowrap;text-align:center;text-shadow:0 0 18px #fff,0 0 8px #fff">{inner}</div>{s_}</div>',
                    40, top, A(i, o, d) + ' data-sfx="none"', 1000, CENTER))
def chip(text, i, o, d=0.0, cls="pu", col="#7B3FE4", top=1160, sfx=""):
    stage.append(el(f'<div class="chip {cls} mono" style="font-size:32px;font-weight:800;color:{col};background:#fff">{text}</div>', 40, top, A(i, o, d) + sfx, 1000, CENTER))

chip("ABNEHMENDER GRENZNUTZEN", "g1", "g2", -0.6, top=470, sfx=' data-sfx="none"')
cmk("WAAGERECHT: x-ACHSE = VERMÖGEN", "g2@waagerechten", "g3", -0.1)
cmk("VERTIKAL: y-ACHSE = PERSÖNLICHER NUTZEN", "g3@vertikalen", "g4", -0.1)
cmk("① GRUNDBEDÜRFNISSE", "g4@Nötigste", "g5", -0.1, TQD)
cmk("② LEBENSSTANDARD", "g5@Lebensstandard", "g6", -0.1)
cmk("③ LUXUS · GELD ANLEGEN", "g6@Luxus", "g7", -0.1, GR)
cmk("JEDER EURO BRINGT WENIGER ALS DER DAVOR", "g7@zusätzliche", "g8", -0.1, RED)
big("1,3&nbsp;MIO.&nbsp;€", "g8@1,3", "g9", -0.2, "45 JAHRE VOLLZEIT ZUM MINDESTLOHN · BRUTTO", col=TQD)
big("&gt;&nbsp;50&nbsp;MRD.&nbsp;€", "g9@50", "g10", -0.2, "REICHSTER DEUTSCHER · SCHÄTZUNG FORBES")
big("≈&nbsp;800&nbsp;MRD.&nbsp;€", "g10@800", "g11", -0.2, "REICHSTER MENSCH DER WELT · SCHÄTZUNG", col=RED)
cmk("FAST WAAGERECHT · KAUM ZUSÄTZLICHER NUTZEN", "g11@waagerecht", "g12", -0.1, TQD)
chip("GLEICHER MASSSTAB · BEIDE +10 MIO. €", "g12@10", "g13", -0.2, sfx=' data-sfx="none"')
cmk("NIE WIEDER GELDSORGEN", "g13@nie", "g14", -0.1, TQD)
cmk("HÖCHSTENS +1 % · EIN GEMÄLDE MEHR", "g14@höchstens", "g15", -0.1, RED)
chip("GLEICHES GELD · VÖLLIG ANDERER NUTZEN", "g15", "g16", -0.1, sfx=' data-sfx="success"')
cmk("NUTZEN IST SUBJEKTIV – DAS PRINZIP BLEIBT", "g16@jeder", "g17", -0.1, GR)
stage.append(el('<div class="stamp mono" style="font-size:34px">MODELL</div>', 700, 560, A("g16@Modell", "g17", -0.1)))
stage.append(el('<div class="col" style="background:rgba(255,255,255,.96);border:3px solid #7B3FE4;border-radius:22px;padding:22px 30px;box-shadow:0 0 30px rgba(123,63,228,.25)"><div style="font-family:Unbounded;font-weight:600;font-size:46px;line-height:1.15;text-align:center;letter-spacing:-1px">Ab wie viel Geld bringt dir mehr Geld <span style="color:#7B3FE4">kaum noch etwas?</span></div></div>',
                80, 470, A("g17", "end", -0.1) + ' data-sfx="glass"', 920))
chip("💬 SCHREIB'S IN DIE KOMMENTARE", "g17@denkst", "end", 0.4, sfx=' data-sfx="pop"')
stage.append(el('<div class="note mono" style="font-size:18px">MODELL: NUTZEN ~ LN(VERMÖGEN) · SCHEMATISCH</div>', 40, 1228, A("g4", "g17", 0.2) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-end;padding-right:18px"))
stage.append(el('<div class="note mono" style="font-size:17px">QUELLEN: MINDESTLOHN 13,90 €/H · FORBES/BLOOMBERG, DEZ. 2026</div>', 40, 452, A("g8@Mindestlohn", "g11", 0.3) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-start;padding-left:18px"))

# Skala der x-Achse (Anker, Offset, Xmax) – log-interpoliert
XK = [("g1", -1, 5e6), ("g2", -0.2, 5e6), ("g2", 0.4, 2e4), ("g5@Lebensstandard", -0.2, 2e4), ("g5@Haus", 0.4, 5e5), ("g6@Luxus", -0.2, 5e5), ("g6@an", 0.4, 5e6),
      ("g7@abnehmenden", -0.4, 5e6), ("g7@zusätzliche", -0.3, 5e5), ("g8@heraus", -0.4, 5e5), ("g8@heraus", 0.6, 8e6), ("g9", -0.2, 8e6), ("g9@50", 0.3, 8e10), ("g10", -0.2, 8e10), ("g10@800", 0.3, 1e12),
      ("g16", -0.3, 1e12), ("g16", 0.8, 5e6)]
DK = [("g4@Nötigste", -0.3, 1), ("g4@Essen", 0.0, 3000), ("g4@Miete", 0.0, 8000), ("g4@Heizung", 0.0, 12000), ("g5@Handy", 0.0, 30000), ("g5@Auto", 0.0, 80000),
      ("g5@Fernreise", 0.0, 150000), ("g5@Haus", 0.0, 400000), ("g6@Uhren", 0.0, 1e6), ("g6@Schmuck", 0.0, 2e6), ("g6@Sportwagen", 0.0, 3.2e6), ("g6@an", 0.0, 4.5e6)]
PANJS = dict(OX=OX, OY=OY, XW=XW, YH=YH, XK=XK, DK=DK, STEPS=[(a, b, k) for a, b, _, _, k in STEPS], MARK=[(m, k) for m, _, _, k in MARK])
