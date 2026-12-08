# ================= Bühne "Geld-Säulen" (GTA 6 vs. Kino-Rekord) =================
# SVG 1000x800 an Seite (40,450). Szenen: Säulen (Hook–s6) → Preis (s7–s8) → Vorbestellungen (s9–s11) → Verteilung (s12–s13)
GOLD = "#F2B632"; GOLDD = "#B9821A"; GREY = "#8A8F99"
K = 140  # px pro Mrd $
st = []
st.append('''<style>
.tkt{width:210px;height:86px;border-radius:14px;background:#fff;border:3px solid #0B0B10;display:flex;align-items:center;justify-content:center;gap:14px;font-family:Unbounded;font-weight:600;font-size:30px;box-shadow:0 6px 14px rgba(26,31,51,.12);position:relative}
.tkt::before{content:"";position:absolute;left:80px;top:8px;bottom:8px;border-left:3px dashed #B8BCC6}
.tkt b{font-family:JBM;font-size:16px;color:#8A8F99;font-weight:700;margin-right:18px}
.gbox{width:280px;height:360px;border-radius:26px;background:linear-gradient(160deg,#2A1B4D,#0B0B10 70%);border:4px solid #7B3FE4;box-shadow:0 0 34px rgba(123,63,228,.35),0 10px 24px rgba(26,31,51,.25);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff}
.gbox .t{font-family:Unbounded;font-weight:700;font-size:76px;letter-spacing:-2px}
.gbox .s{font-family:JBM;font-size:20px;color:#B79BFF;margin-top:8px;letter-spacing:.1em}
.pchip{font-family:Unbounded;font-weight:600;font-size:40px;background:#7B3FE4;color:#fff;border-radius:999px;padding:16px 36px;box-shadow:0 0 24px rgba(123,63,228,.35)}
.bigc{font-family:Unbounded;font-weight:600;font-size:150px;letter-spacing:-5px;line-height:1;color:#7B3FE4}
.qq{font-family:Unbounded;font-weight:600;font-size:230px;color:#7B3FE4;line-height:1}
</style>''')
st.append(mm('', 40, 450, 1000, 800, A("s1", "end", -0.6)))

def svgtxt(id_, x, y, s, size, col="#0B0B10", fam="Unbounded", wt=600, anchor="middle", op=1, extra=""):
    return f'<text id="{id_}" x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{wt}" font-size="{size}" fill="{col}" opacity="{op}" {extra}>{s}</text>'

defs = f'''<defs>
<pattern id="coins" width="170" height="16" patternUnits="userSpaceOnUse"><rect width="170" height="16" fill="{GOLD}"/><path d="M0 15.5H170" stroke="{GOLDD}" stroke-width="2.2"/><path d="M0 2H170" stroke="#FFE19A" stroke-width="2"/></pattern>
<pattern id="coins2" width="200" height="16" patternUnits="userSpaceOnUse"><rect width="200" height="16" fill="{GOLD}"/><path d="M0 15.5H200" stroke="{GOLDD}" stroke-width="2.2"/><path d="M0 2H200" stroke="#FFE19A" stroke-width="2"/></pattern>
<pattern id="pre" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#7B3FE4" opacity=".22"/><line x1="0" y1="0" x2="0" y2="14" stroke="#7B3FE4" stroke-width="5" opacity=".55"/></pattern>
<filter id="glw" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>'''

# ---- Szene 1: zwei Säulen ----
cols = []
cols.append('<line x1="60" y1="640" x2="940" y2="640" stroke="#2B2D35" stroke-width="4" stroke-linecap="round"/>')
cols.append(f'<rect id="glowG" x="205" y="640" width="190" height="0" rx="12" fill="#7B3FE4" opacity="0" filter="url(#glw)"/>')
cols.append(f'<rect id="barG" x="215" y="640" width="170" height="0" rx="8" fill="url(#coins)" stroke="#7B3FE4" stroke-width="5"/>')
cols.append(f'<rect id="barK" x="615" y="640" width="170" height="0" rx="8" fill="url(#coins)" stroke="#5D616B" stroke-width="5"/>')
cols.append('<g id="valGg">' + svgtxt("valG", 300, 600, "0", 92, "#7B3FE4") + svgtxt("unG", 300, 600, "MRD $", 26, "#7B3FE4", "JBM", 800) + '</g>')
cols.append('<g id="valKg">' + svgtxt("valK", 700, 600, "0", 92, "#5D616B") + svgtxt("unK", 700, 600, "MRD $", 26, "#5D616B", "JBM", 800) + '</g>')
# Spiel-Schachtel (eigene, neutrale Gestaltung)
cols.append('<g id="boxG"><rect x="240" y="656" width="120" height="96" rx="14" fill="#1C1430" stroke="#7B3FE4" stroke-width="4"/>'
            + svgtxt("", 300, 715, "GTA 6", 30, "#fff", "Unbounded", 700) + '</g>')
# Filmklappe (eigene Zeichnung)
cols.append('<g id="clap"><rect x="650" y="690" width="100" height="62" rx="8" fill="#0B0B10"/>'
            '<g transform="rotate(-14 650 690)"><rect x="650" y="664" width="100" height="22" rx="4" fill="#0B0B10"/>'
            '<path d="M668 664 l-10 22 M692 664 l-10 22 M716 664 l-10 22 M740 664 l-10 22" stroke="#fff" stroke-width="6"/></g>'
            + svgtxt("", 700, 731, "KINO", 22, "#fff", "JBM", 800) + '</g>')
cols.append(svgtxt("tagG", 300, 786, "1 TAG", 26, "#7B3FE4", "JBM", 800))
cols.append(svgtxt("tagK", 700, 786, "GANZE KINOZEIT", 26, "#5D616B", "JBM", 800))

# ---- Szene 3: Vorbestellungen ----
MON = ["JUN", "JUL", "AUG", "SEP", "OKT", "NOV"]
pre = []
pre.append('<line x1="60" y1="640" x2="940" y2="640" stroke="#2B2D35" stroke-width="4" stroke-linecap="round"/>')
pre.append('<line x1="90" y1="712" x2="910" y2="712" stroke="#B8BCC6" stroke-width="3"/>')
for i, m in enumerate(MON):
    x = 120 + i * 152
    col = "#7B3FE4" if m == "NOV" else "#5D616B"
    pre.append(f'<g class="mon" opacity="0"><circle cx="{x}" cy="712" r="7" fill="{col}"/>' + svgtxt("", x, 760, m, 28, col, "JBM", 800) + '</g>')
pre.append(f'<g class="mon" opacity="0">' + svgtxt("", 880, 792, "START 19.11.", 20, "#7B3FE4", "JBM", 800) + '</g>')
pre.append(f'<rect id="preBar" x="400" y="640" width="200" height="0" rx="8" fill="url(#coins2)" stroke="#7B3FE4" stroke-width="5"/>')
pre.append(f'<rect id="preHatch" x="400" y="640" width="200" height="0" rx="8" fill="url(#pre)"/>')
pre.append(f'<rect id="dayBar" x="400" y="352" width="200" height="0" rx="8" fill="url(#coins2)" stroke="#7B3FE4" stroke-width="5"/>')
pre.append('<g id="preLab" opacity="0">' + svgtxt("", 630, 470, "ÜBER 2 MRD $", 40, "#7B3FE4", anchor="start") + svgtxt("", 632, 506, "VORBESTELLT · GROB GERECHNET", 20, "#5D616B", "JBM", 800, "start") + '</g>')
pre.append('<g id="brk" opacity="0"><path d="M372 184 H352 V640 H372" fill="none" stroke="#0B0B10" stroke-width="5" stroke-linecap="round"/>'
           + svgtxt("", 330, 300, "ZAHL VOM", 22, "#0B0B10", "JBM", 800, "end") + svgtxt("", 330, 330, "1. TAG", 22, "#0B0B10", "JBM", 800, "end")
           + svgtxt("", 330, 392, "3,8", 64, "#7B3FE4", anchor="end") + svgtxt("", 330, 426, "MRD $", 22, "#7B3FE4", "JBM", 800, "end") + '</g>')
pre.append("".join(f'<circle class="coin" r="15" fill="{GOLD}" stroke="{GOLDD}" stroke-width="3" opacity="0"/>' for _ in range(22)))

# ---- Szene 4: Verteilung über die Zeit ----
hist = []
hist.append(svgtxt("", 90, 70, "KINO", 40, "#5D616B", anchor="start"))
hist.append('<line x1="80" y1="330" x2="930" y2="330" stroke="#2B2D35" stroke-width="3"/>')
import math
for i in range(26):
    h = 200 * math.exp(-i / 6.5) + 10
    hist.append(f'<rect class="hk" x="{86 + i*32}" y="{330-h:.0f}" width="24" height="{h:.0f}" rx="4" fill="{GOLD}" stroke="{GOLDD}" stroke-width="2" opacity="0"/>')
hist.append('<g id="hkLab" opacity="0">' + svgtxt("", 930, 372, "MONATE →", 26, "#5D616B", "JBM", 800, "end") + '</g>')
hist.append(svgtxt("", 140, 470, "SPIEL", 40, "#7B3FE4", anchor="start"))
hist.append('<line x1="80" y1="730" x2="930" y2="730" stroke="#2B2D35" stroke-width="3"/>')
hist.append(f'<rect id="spikeGlow" x="80" y="730" width="44" height="0" rx="8" fill="#7B3FE4" opacity="0" filter="url(#glw)"/>')
hist.append(f'<rect id="spike" x="86" y="730" width="32" height="0" rx="5" fill="{GOLD}" stroke="#7B3FE4" stroke-width="4"/>')
for i in range(1, 26):
    hist.append(f'<rect class="hs" x="{86 + i*32}" y="722" width="24" height="8" rx="3" fill="{GOLD}" stroke="{GOLDD}" stroke-width="1.5" opacity="0"/>')
hist.append('<g id="hsLab" opacity="0">' + svgtxt("", 140, 520, "← FAST ALLES AN TAG 1", 26, "#7B3FE4", "JBM", 800, "start") + '</g>')

svg = (f'<svg id="stg" width="1000" height="800" viewBox="0 0 1000 800" style="position:absolute;left:40px;top:450px;overflow:visible">{defs}'
       f'<g id="gCols"><g id="gColsT">{"".join(cols)}</g></g><g id="gPre" opacity="0">{"".join(pre)}</g><g id="gHist" opacity="0">{"".join(hist)}</g></svg>')
st.append(svg)

# ---- HTML-Overlays (je Szene max. 1 gleichzeitig) ----
st.append(f'<div class="el" {A("s2@November","s3",0)} style="left:445px;top:700px"><div class="cal"><div class="calh">NOV 2026</div><div class="calb">19</div></div></div>')
st.append(el(f'<div class="chip pu row" style="gap:10px;font-weight:700">{ic(I["globe"],34,PUR,3.4)}WELTWEIT</div>', 452, 940, A("s3@weltweit", "s4")))
st.append(el('<div class="note">QUELLE: TAKE-TWO (HERSTELLER), SCHÄTZUNG BIS ENDE 19.11.2026</div>', 70, 1258, A("s3@Hersteller", "s4")))
st.append(el('<div class="note">EINSPIELERGEBNIS WELTWEIT, NICHT INFLATIONSBEREINIGT</div>', 70, 1258, A("s4@Kino-Rekord", "s6")))
st.append(el('<div class="gcard" style="padding:10px 22px;text-align:left"><div class="mono" style="font-size:17px;color:#8A8F99;font-weight:700">KINO-REKORD · JE ≈ 2,9 MRD $</div>'
             '<div style="font-family:Unbounded;font-weight:600;font-size:27px;line-height:1.25">AVATAR<br>AVENGERS: ENDGAME</div></div>', 478, 456, A("s5@Avatar", "s6")))
st.append(f'<div class="el" {A("s6@das","s7")} style="left:440px;top:700px"><div class="qq">?</div></div>')
# Preis-Szene
st.append(el('<div class="pchip">1 · DER PREIS</div>', 330, 480, A("s7", "s8@so")))
st.append(el('<div class="gbox"><div class="t">GTA 6</div><div class="s">VIDEOSPIEL</div></div>', 90, 600, A("s7@Preis", "s9")))
st.append(el('<div style="font-family:Unbounded;font-weight:600;font-size:96px;letter-spacing:-3px;color:#7B3FE4;width:280px;text-align:center;white-space:nowrap">80 €</div>', 90, 985, A("s8@80", "s9")))
st.append(el('<div style="font-family:Unbounded;font-weight:600;font-size:120px;color:#0B0B10">=</div>', 420, 720, A("s8@so", "s9")))
for k in range(8):
    x = 540 + (k % 2) * 230; y = 600 + (k // 2) * 108
    d = round(k * 0.16, 2)
    st.append(f'<div class="el" data-sfx="plop" {A("s8@so","s9",d)} style="left:{x}px;top:{y}px"><div class="tkt"><b>KINO</b>10 €</div></div>')
st.append(el('<div class="mono" style="font-size:32px;font-weight:800;color:#7B3FE4;white-space:nowrap">8 × 10 € = 80 €</div>', 570, 1040, A("s8@Kinotickets", "s9", 0.1)))
# Vorbestell-Szene
st.append(el('<div class="pchip">2 · VORHER BEZAHLT</div>', 280, 480, A("s9", "s10@32")))
st.append(el(f'<div style="text-align:center;width:1000px"><div class="bigc">{cnt(32,"s10@32")} MIO.</div><div class="mono" style="font-size:26px;font-weight:800;color:#5D616B;margin-top:6px">SPIELE VOR DEM START VERKAUFT</div></div>', 40, 470, A("s10@32", "s11")))
st.append(f'<div class="el" {A("s11@mit","s12")} style="left:660px;top:640px"><div class="stamp mono">MITGEZÄHLT</div></div>')
st.append(el('<div class="note">SCHEMATISCH</div>', 70, 1258, A("s12", "end")))
stage.extend(st)
PANJS = {}
