# ================= Bühne "Kiruna" (durchgehender Querschnitt Berg/Erzplatte/Stadt mit SVG-Kamera + Karten-Maßstabswechsel) =================
# Hauptdarsteller: die Holzkirche auf dem Schwerlast-Anhänger (Hook + Schluss) und die schräge Erzplatte (Mechanismus).
# Welt (SCHEMATISCH): Oberfläche y=300, Berg bei x≈-80, Stadt x 430..1180, neue Viertel x 1650..2250.
# Erzplatte: Westkante xW(y)=-40+(y-140)*0.577 (≈60° Einfallen nach Osten), Breite 92.
import json, random
CENTER = "display:flex;justify-content:center"
geo = json.load(open("geo.json"))
random.seed(11)
G = []
G.append('''<defs>
<pattern id="rockp" width="40" height="34" patternUnits="userSpaceOnUse"><rect width="40" height="34" fill="#E9E1D1"/><circle cx="8" cy="9" r="2.2" fill="#D3C7AF"/><circle cx="27" cy="22" r="2.8" fill="#CDBFA4"/><path d="M30 6 l5 2 l-3 3z" fill="#D8CDB6"/><circle cx="14" cy="27" r="1.4" fill="#C9BB9F"/></pattern>
<pattern id="orep" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="#45405A"/><circle cx="6" cy="7" r="2.4" fill="#6A6390"/><circle cx="18" cy="17" r="1.8" fill="#7D74A8"/><circle cx="20" cy="5" r="1.2" fill="#9A90C8"/></pattern>
<pattern id="rubp" width="36" height="30" patternUnits="userSpaceOnUse"><rect width="36" height="30" fill="#B8B1A4"/><path d="M2 4 l10 -2 l5 8 l-9 5z M18 14 l11 -1 l3 9 l-12 3z M4 20 l8 1 l1 8 l-9 -1z M24 2 l8 3 l-2 7 l-8 -2z" fill="#8F877A" stroke="#6E675C" stroke-width="1"/></pattern>
<pattern id="minedp" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><rect width="14" height="14" fill="#E4DEF6"/><path d="M0 7H14" stroke="#B9A9E8" stroke-width="2"/></pattern>
<clipPath id="gclip"><path id="gclipp" d=""/></clipPath>
<clipPath id="slabclip"><path id="slabclipp" d=""/></clipPath>
</defs>''')
# Boden (Querschnitt) – Pfad per JS (Absenkung)
G.append('<path id="ground" d="" fill="url(#rockp)"/>')
# Schacht + Stollen (Liegendseite, westlich)
G.append('<g id="shaft" opacity="0"><rect x="-206" y="300" width="14" height="1100" fill="#fff" stroke="#5D616B" stroke-width="2"/><rect x="-216" y="262" width="34" height="38" fill="#9AA1AE" stroke="#2B2D35" stroke-width="2"/><path d="M-212 262 L-199 236 L-186 262" fill="none" stroke="#2B2D35" stroke-width="2.5"/></g>')
LV = [220 + 80 * k for k in range(15)]
G.append('<g id="tunnels">' + "".join(f'<rect class="tun" data-y="{y}" x="-199" y="{y-7}" width="0" height="14" rx="4" fill="#fff" stroke="#5D616B" stroke-width="1.8" opacity="0"/>' for y in LV) + '</g>')
# Erzplatte + abgebauter Teil + Einsturz
G.append('<g clip-path="url(#gclip)">'
         '<path id="slab" d="" fill="url(#orep)" stroke="#7B3FE4" stroke-width="3" opacity="0"/>'
         '<path id="slabx" d="" fill="none" stroke="#7B3FE4" stroke-width="3" stroke-dasharray="12 9" opacity="0"/>'
         '<path id="mined" d="" fill="url(#minedp)" stroke="none" opacity="0"/>'
         '<path id="void" d="" fill="#FCFCFD" stroke="#2B2D35" stroke-width="2" stroke-dasharray="8 6" opacity="0"/>'
         '<path id="wedgeq" d="" fill="#7B3FE4" fill-opacity=".14" stroke="#7B3FE4" stroke-width="3" stroke-dasharray="10 7" opacity="0"/>'
         '<path id="cave" d="" fill="url(#rubp)" stroke="#6E675C" stroke-width="2" opacity="0"/>'
         '</g>')
G.append('<g id="lvls">' + "".join(f'<line class="lvl" data-y="{y}" x1="0" y1="{y}" x2="0" y2="{y}" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" opacity="0"/>' for y in LV) + '</g>')
# Dip-Pfeil (Brett)
G.append('<g id="diparr" opacity="0"><path d="M0 0 L0 0" id="dipl" stroke="#7B3FE4" stroke-width="10" stroke-linecap="round"/><path id="diph" d="" fill="#7B3FE4"/></g>')
# Bohrfächer, Sprengblitz, Erzbrocken, Lader
G.append('<g id="fan" opacity="0">' + "".join(f'<line class="fl" x1="0" y1="0" x2="0" y2="0" stroke="#FFD23F" stroke-width="2.2" stroke-dasharray="5 4"/>' for _ in range(7)) + '</g>')
G.append('<g id="blast" opacity="0"><path d="M0 -38 L9 -12 L36 -16 L14 2 L28 26 L2 12 L-18 32 L-12 6 L-38 -4 L-10 -12 Z" fill="#FFB020" stroke="#E5484D" stroke-width="2.5"/><circle r="9" fill="#FFF3B0"/></g>')
G.append('<g id="chunks">' + "".join(f'<path class="chk" d="M-6 -5 L5 -7 L8 3 L-2 8 L-8 2Z" fill="#5A5375" stroke="#2B2D35" stroke-width="1.2" opacity="0"/>' for _ in range(14)) + '</g>')
G.append('<g id="loader" opacity="0"><rect x="-26" y="-16" width="40" height="13" rx="3" fill="#FFB020" stroke="#2B2D35" stroke-width="1.8"/><rect x="-8" y="-27" width="14" height="12" fill="#BFE6F4" stroke="#2B2D35" stroke-width="1.5"/>'
         '<path d="M14 -14 L26 -14 L30 -4 L14 -4Z" fill="#9AA1AE" stroke="#2B2D35" stroke-width="1.6"/><path id="ldload" d="M15 -15 L25 -15 L27 -19 L17 -21Z" fill="#5A5375" opacity="0"/>'
         '<circle cx="-17" cy="-2" r="5" fill="#2B2D35"/><circle cx="7" cy="-2" r="5" fill="#2B2D35"/></g>')
# Fragezeichen + fallende Blöcke
G.append('<text id="qm" x="0" y="0" font-family="Unbounded" font-weight="600" font-size="90" fill="#7B3FE4" text-anchor="middle" opacity="0">?</text>')
G.append('<g id="blks">' + "".join(f'<path class="blk" d="M-9 -7 L8 -9 L11 5 L-3 10 L-11 3Z" fill="#9C9486" stroke="#5E574C" stroke-width="1.5" opacity="0"/>' for _ in range(16)) + '</g>')
# Risse (an der Oberfläche, Lage per JS)
G.append('<g id="cracks">' + "".join(f'<path class="crk" d="" fill="none" stroke="#E5484D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>' for _ in range(16)) + '</g>')
# Oberflächenlinie
G.append('<path id="surfl" d="" fill="none" stroke="#3D3F47" stroke-width="3"/>')
# Häuser (alte Stadt) + neue Viertel
HC = ["#F2C14E", "#E88D67", "#FFFFFF", "#9ED9CC", "#F2C14E", "#B8A6F0", "#FFFFFF", "#E88D67", "#9ED9CC", "#F2C14E"]
def house(cls, i, col, extra=""):
    return (f'<g class="{cls}" data-i="{i}" {extra}><g class="hb"><rect x="-24" y="-40" width="48" height="40" fill="{col}" stroke="#2B2D35" stroke-width="2.2"/>'
            f'<path d="M-29 -40 L0 -64 L29 -40Z" fill="#5D616B" stroke="#2B2D35" stroke-width="2.2"/>'
            f'<rect x="-15" y="-31" width="11" height="11" fill="#BFE6F4" stroke="#2B2D35" stroke-width="1.5"/><rect x="4" y="-31" width="11" height="11" fill="#BFE6F4" stroke="#2B2D35" stroke-width="1.5"/>'
            f'<rect x="-5" y="-15" width="10" height="15" fill="#7A5A3E" stroke="#2B2D35" stroke-width="1.5"/></g></g>')
OLDX = [280, 450, 530, 610, 690, 830, 910, 990, 1070, 1150]
NEWX = [1640, 1700, 1760, 1820, 1990, 2050, 2110, 2170, 2230, 2290]
G.append('<g id="nhouses">' + "".join(house("nhouse", i, HC[(i + 3) % len(HC)]) for i in range(6)) + '</g>')
G.append('<g id="houses">' + "".join(house("house", i, HC[i % len(HC)]) for i in range(len(OLDX))) + '</g>')
# Menschen-Punkte
PP = [(random.uniform(440, 1160), random.uniform(0, 1)) for _ in range(36)]
G.append('<g id="ppl">' + "".join(f'<circle class="pp" r="6" fill="#7B3FE4" stroke="#fff" stroke-width="1.6" opacity="0"/>' for _ in PP) + '</g>')
# Kirche auf Anhänger (Hauptdarsteller) – Holzkirche, rot, mit Glockenturm
church = ('<g id="church"><g id="chb">'
          '<rect x="-46" y="-26" width="92" height="12" fill="#5D616B" stroke="#2B2D35" stroke-width="2"/>'
          '<rect x="-52" y="-18" width="104" height="5" fill="#3D3F47"/>'
          + "".join(f'<g class="wh" data-x="{x}"><circle cx="{x}" cy="-6" r="6" fill="#2B2D35"/><path d="M{x-4} -6 H{x+4} M{x} -10 V-2" stroke="#9AA1AE" stroke-width="1.6"/></g>' for x in range(-44, 48, 11)) +
          '<path d="M-38 -26 L-38 -66 L38 -66 L38 -26Z" fill="#A8432F" stroke="#2B2D35" stroke-width="2.2"/>'
          + "".join(f'<path d="M{x} -64 V-28" stroke="#7E2F21" stroke-width="1.4"/>' for x in range(-32, 38, 7)) +
          '<path d="M-46 -64 L0 -104 L46 -64Z" fill="#4A3A35" stroke="#2B2D35" stroke-width="2.2"/>'
          '<path d="M-12 -26 V-44 Q0 -54 12 -44 V-26Z" fill="#F7E7C4" stroke="#2B2D35" stroke-width="1.8"/>'
          '<rect x="-30" y="-58" width="10" height="16" rx="5" fill="#F7E7C4" stroke="#2B2D35" stroke-width="1.5"/><rect x="20" y="-58" width="10" height="16" rx="5" fill="#F7E7C4" stroke="#2B2D35" stroke-width="1.5"/>'
          '<path d="M24 -88 L24 -122 L38 -122 L38 -76" fill="#A8432F" stroke="#2B2D35" stroke-width="2"/><path d="M21 -122 L31 -146 L41 -122Z" fill="#4A3A35" stroke="#2B2D35" stroke-width="2"/>'
          '<path d="M31 -146 V-156 M27 -152 H35" stroke="#2B2D35" stroke-width="2"/>'
          '</g></g>')
G.append(church)
# Pfeil Richtung Stadt (k12)
G.append('<g id="tarr" opacity="0"><path id="tarrl" d="" stroke="#E5484D" stroke-width="12" stroke-linecap="round" fill="none"/><path id="tarrh" d="" fill="#E5484D"/></g>')
xs = f'<g id="xs">{"".join(G)}</g>'

# ---- Karte (eigene Ebene) ----
K = geo["kir"]
mp = (f'<g id="mapg"><rect x="-3000" y="-3000" width="7000" height="7000" fill="#DCEFF7"/>'
      f'<path d="{geo["land"]}" fill="#F7F2E6" stroke="#2B2D35" stroke-width="1.4" vector-effect="non-scaling-stroke"/>'
      f'<path id="sepath" d="{geo["se"]}" fill="#E4DAFB" stroke="#7B3FE4" stroke-width="2.2" vector-effect="non-scaling-stroke"/>'
      f'<path d="{geo["lakes"]}" fill="#DCEFF7" stroke="none"/>'
      f'<circle id="mring" cx="{K["x"]:.2f}" cy="{K["y"]:.2f}" r="1" fill="none" stroke="#7B3FE4" stroke-width="3" vector-effect="non-scaling-stroke" opacity="0"/>'
      f'<circle id="kdot" cx="{K["x"]:.2f}" cy="{K["y"]:.2f}" r="6" fill="#7B3FE4" stroke="#fff" stroke-width="2" vector-effect="non-scaling-stroke"/>'
      f'<text id="kirt" x="{K["x"]:.2f}" y="{K["y"]:.2f}" font-family="JBM" font-weight="800" fill="#7B3FE4">KIRUNA</text>'
      f'<text id="swe" x="{geo["sto"]["x"]-120:.1f}" y="{geo["sto"]["y"]-120:.1f}" font-family="Unbounded" font-weight="600" font-size="34" fill="#7B3FE4" opacity=".85">SCHWEDEN</text>'
      f'<path id="polar" d="M-500 {(72-66.56)*40:.1f} H1500" stroke="#1C8FBF" stroke-width="2" stroke-dasharray="10 8" vector-effect="non-scaling-stroke"/>'
      f'<text id="polt" x="30" y="{(72-66.56)*40-8:.1f}" font-family="JBM" font-weight="700" font-size="16" fill="#1C8FBF">POLARKREIS</text></g>')

world = (f'<svg id="wsvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0"><g id="camg">{xs}</g></svg>'
         f'<svg id="msvg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:0;top:0;opacity:0"><g id="mcam">{mp}</g></svg>')
stage.append(mm(world, 40, 440, 1000, 800, A("k1", "end", -0.6) + ' data-sfx="none"'))

def cmk(text, i, o, d=0.0, col=PUR, top=1160):
    stage.append(el(f'<div class="row" style="gap:10px"><span class="pin" style="background:{col}"></span><span class="mono lab" style="color:{col};border-color:{col};font-size:32px">{text}</span></div>',
                    40, top, A(i, o, d) + ' data-sfx="marker"', 1000, CENTER))
def big(inner, i, o, d=0.0, sub="", top=462, col="#7B3FE4"):
    s_ = f'<div class="mono" style="text-align:center;font-size:28px;font-weight:800;color:#5D616B;margin-top:4px;background:rgba(255,255,255,.88);border-radius:8px;padding:2px 10px">{sub}</div>' if sub else ""
    stage.append(el(f'<div class="col"><div class="num" style="font-size:150px;color:{col};white-space:nowrap;text-align:center;text-shadow:0 0 18px #fff,0 0 8px #fff">{inner}</div>{s_}</div>',
                    40, top, A(i, o, d) + ' data-sfx="none"', 1000, CENTER))
def chip(text, i, o, d=0.0, cls="pu", col="#7B3FE4", top=1150):
    stage.append(el(f'<div class="chip {cls} mono" style="font-size:34px;font-weight:800;color:{col};background:#fff">{text}</div>', 40, top, A(i, o, d), 1000, CENTER))

stage.append(el('<div class="chip pu mono" style="font-size:28px;font-weight:800;color:#7B3FE4">MEGA-PROJEKTE · KIRUNA</div>', 40, 470, A("k1", "k2", -0.6) + ' data-sfx="none"', 1000, CENTER))
cmk("🇸🇪 KIRUNA · NORDSCHWEDEN", "k2@Kiruna", "k2@rollte", -0.1)
big(f'{cnt(5, "k2@August", 0, 0.0)}&nbsp;KM', "k2@rollte", "k3", 0.1, "AUGUST 2025 · QUER DURCH DIE STADT")
big("672&nbsp;T", "k3", "k4", -0.1, "SO SCHWER IST DIE HOLZKIRCHE")
cmk("⛰️ BERG DIREKT NEBEN DER STADT", "k4@Berg", "k4@riesige", -0.1, "#5D616B")
cmk("EISENERZ · EINE RIESIGE PLATTE", "k4@riesige", "k5", 0.0)
cmk("SCHRÄG · WIE EIN BRETT", "k5@schräg", "k6", -0.05)
cmk("LKAB · STOCKWERK FÜR STOCKWERK", "k6@LKAB", "k6@oben", -0.1)
cmk("⬇ VON OBEN NACH UNTEN", "k6@oben", "k7", -0.05)
cmk("💥 SPRENGEN → ABFAHREN", "k7", "k8", 0.0, "#E07B00")
cmk("KEIN HALT MEHR", "k8@keinen", "k9", -0.1, "#5D616B")
chip("✓ MIT ABSICHT", "k9@Absicht", "k9@niemand", -0.1, "tq", "#0E8C7F")
cmk("KEINE STÜTZEN NÖTIG", "k9@niemand", "k10", 0.0, "#0E8C7F")
cmk("EINSTURZ BIS ZUR OBERFLÄCHE", "k10@wächst", "k11", 0.0, "#5D616B")
cmk("⚠ BODEN SACKT AB · RISSE", "k11@sackt", "k12", 0.0, RED)
cmk("TIEFER GRABEN = NÄHER AN DER STADT", "k12@näher", "k13", -0.1, RED)
big("80&nbsp;%", "k13@80", "k14", -0.25, "DES IN DER EU ABGEBAUTEN EISENERZES · LKAB")
stage.append(el('<div class="chip mono" style="font-size:40px;font-weight:800;color:#E5484D;border-color:#E5484D;background:#fff">AUFHÖREN? ✕</div>', 40, 1150, A("k13", "k13@80", -0.1) + ' data-sfx="fail"', 1000, CENTER))
cmk("DIE STADT WEICHT ➜ OSTEN", "k14@weicht", "k15", -0.1)
big(f'{cnt(12000, "k15@12000", 0, -0.2)}', "k15", "k15@Viertel", -0.1, "MENSCHEN MÜSSEN UMZIEHEN")
cmk("NEUE VIERTEL WEITER ÖSTLICH", "k15@Viertel", "k16", -0.1, "#0E8C7F")
chip("⛪ DORTHIN ROLLTE AUCH DIE KIRCHE", "k16@Dorthin", "end", 0.0, "tq", "#0E8C7F")
stage.append(el('<div class="note mono" style="font-size:19px">SCHEMATISCH · NICHT MASSSTÄBLICH</div>', 40, 1210, A("k4", "k16", 0.3) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-end;padding-right:18px"))
stage.append(el('<div class="note mono" style="font-size:17px">QUELLEN: LKAB · GEMEINDE KIRUNA</div>', 40, 452, A("k4", "k12", 0.4) + ' data-sfx="none"', 1000, "display:flex;justify-content:flex-start;padding-left:18px"))

# Kamera (Anker, Offset, x, y, zoom) im Querschnitt
cam = [("k1", -1, 740, 222, 3.0), ("k1@Rädern", 0.3, 760, 218, 2.9),
       ("k2@rollte", -0.4, 830, 200, 2.4), ("k2@Ort", 0.2, 1150, 200, 2.4), ("k3", 0.1, 1260, 190, 3.0), ("k3@schwer", 0.3, 1290, 190, 3.1),
       ("k4", -0.1, 1290, 190, 3.1), ("k4@Berg", 0.0, 420, 250, 0.72), ("k4@riesige", -0.2, 420, 250, 0.72), ("k4@Eisenerz", 0.2, 140, 380, 1.15),
       ("k5", 0.0, 140, 380, 1.15), ("k5@Stadt", 0.0, 560, 800, 0.47), ("k6", -0.1, 560, 800, 0.47), ("k6@LKAB", 0.2, 60, 330, 1.25),
       ("k7", -0.2, 60, 330, 1.25), ("k7", 0.3, 120, 370, 2.6), ("k8", -0.3, 120, 370, 2.6), ("k8@Gestein", 0.2, 140, 300, 1.35),
       ("k10", -0.2, 140, 300, 1.35), ("k10@wächst", 0.1, 250, 300, 1.05), ("k11", -0.1, 250, 300, 1.05), ("k11@sackt", 0.1, 430, 280, 1.7),
       ("k12", -0.2, 430, 280, 1.7), ("k12@tiefer", 0.3, 560, 600, 0.52), ("k13", -0.2, 560, 600, 0.52), ("k13@Option", 0.2, 820, 420, 0.5),
       ("k14", -0.2, 820, 420, 0.5), ("k14@weicht", 0.2, 1350, 330, 0.5), ("k15@Viertel", 0.0, 1500, 300, 0.62), ("k16", 0.0, 1650, 280, 0.95),
       ("k16@Kirche", 0.6, 1880, 250, 1.6), ("end", 0.0, 1880, 250, 1.6)]
mcam = [("k2", -0.5, 330, 350, 0.95), ("k2@Norden", 0.0, 330, 350, 0.95), ("k2@Schweden", 0.3, K["x"], K["y"], 2.6), ("k2@rollte", -0.1, K["x"], K["y"], 7.0)]
PANJS = dict(cam=cam, mcam=mcam, LV=LV, OLDX=OLDX, NEWX=NEWX, PP=PP)
