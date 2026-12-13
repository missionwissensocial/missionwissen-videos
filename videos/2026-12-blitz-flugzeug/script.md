# ⚡ Was passiert, wenn der Blitz ins Flugzeug einschlägt?

Slot: So 13.12.2026, asap (Alex: „1 und bitte asap posten“; Thema 1 der Galileo-Liste vom 13.12.). 42,5 s inkl. CTA, 138 Wörter, Theo Teacher (eleven_v4, 1 Variante), 1,3x, Sprechpausen nicht gekürzt.

## Sprechtext
Dein Flugzeug wird vom Blitz getroffen. Was passiert jetzt mit dir? Fast immer: gar nichts. Dabei passiert das jedem Verkehrsflugzeug etwa einmal pro Jahr. Der Blitz schlägt oft vorne an der Nase ein. Warum landet er nicht bei dir in der Kabine? Weil die Außenhaut aus Metall ist. Moderne Rümpfe aus Kohlefaser haben dafür ein feines Metallgitter. Durch Metall kommt Strom viel leichter als durch Luft, Sitze oder Menschen. Also läuft der Blitz außen über die Hülle um dich herum. Am Heck oder an einer Flügelspitze springt er zurück in die Luft. Innen bist du geschützt wie in einem Käfig aus Metall. Das nennt man einen Faradayschen Käfig. Du siehst höchstens einen hellen Blitz und hörst einen Knall. Und der Treibstoff? Die Tanks sind so gebaut, dass kein Funke hineinkommt. Nach der Landung prüfen Techniker das Flugzeug trotzdem.

## Belege
| Aussage | Bewertung (Faktencheck-Agent) | Quelle |
|---|---|---|
| Fast immer passiert nichts Ernstes; Blitz + Knall wahrnehmbar | korrekt | https://www.scientificamerican.com/article/what-happens-when-lightni/ |
| Etwa 1× pro Jahr je Verkehrsflugzeug | korrekt | https://safetyfirst.airbus.com/lightning-strikes/ ; https://www.weather.gov/safety/lightning-planes ; https://skybrary.aero/articles/lightning-protection-certification-aircraft |
| Eintritt oft an Nase, Austritt Heck/Flügelspitze | korrekt | SciAm, Airbus Safety First, SKYbrary |
| Außenhaut Metall bzw. Kohlefaser mit Metallgitter | korrekt (nach Korrektur) | https://archive.seattletimes.com/archive/20060305/boeing05/building-the-787--when-lightning-strikes |
| Strom nimmt den leichteren Weg über Metall; Faradayscher Käfig | vereinfacht-vertretbar | SciAm; aeroTELEGRAPH (Boeing) |
| Tanks gegen Funken geschützt | korrekt | SciAm; FAA-Anforderungen |
| Inspektion nach Einschlag | korrekt | aeroTELEGRAPH |

## Gates
- Faktencheck: Freigabe; „Außenhaut leitet Strom“ um Kohlefaser/Metallgitter ergänzt.
- Erstzuhörer-Test: 2 Runden. R1: 3× mittel (Rest von „meistens“, warum leichtester Weg, Tanks) → umformuliert. R2: 3× mittel (Rest von „meistens“, Gitter-Begründung, Elektronik/Landung) → „Fast immer“, Kohlefaser-Satz, Schluss-Satz Techniker. Rest gering (Elektronik nicht erwähnt – bewusst weggelassen, Länge).
- Transkript (Scribe) = Script (138 Wörter). Länge 42,5 s. Lautheit −14,5 LUFS. Dauerton-Check: kein Einzelsound > 1,5 s (Donner 1,2 s); längste aktive Strecke 2,1 s = Abfolge verschiedener Akzente, kein Dauerton. Frame 0 = Hook-Szene (Flugzeug + Blitz, Headline).
- Build: toolkit/build_blitz.py + stage_blitz.py/.js + sfx_blitz.py + thumb_blitz.json. Flugzeug SCHEMATISCH.
