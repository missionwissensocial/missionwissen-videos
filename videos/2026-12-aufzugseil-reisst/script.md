# 🛗 Was passiert, wenn das Aufzugseil reißt?

Slot: Fr 11.12.2026, 16:00 (Freitags-Slot). Wahl Alex 10.12. (Thema 2 der zweiten Liste, Backlog Galileo-Stil), Wunsch: „wie eine dramatische Szene und dann die Erklärung“. 36,5 s inkl. CTA, 117 Wörter, Theo Teacher (eleven_v4, 1 Variante, mit Regie-Tags [suspenseful]/[alarmed]/[calm] – nicht gesprochen, laut Wort-Timing je < 0,1 s), 1,3x, Sprechpausen bewusst nicht gekürzt (Dramatik).

## Sprechtext
Zwanzigster Stock. Du fährst allein im Aufzug. Plötzlich ein Ruck. Ein Knall. Ein Seil ist gerissen! Stürzt die Kabine jetzt in die Tiefe?
Nein. Ein Seil-Aufzug hängt an mehreren Stahlseilen. Jedes einzelne könnte die volle Kabine allein halten.
Und wenn alle reißen? Dann fällt die Kabine und wird immer schneller. Doch an ihr hängt noch ein dünnes Extra-Seil. Es trägt nichts, es dreht nur ein Rad oben im Schacht. Ist die Kabine zu schnell, schleudern im Rad kleine Gewichte nach außen und blockieren es. Das Seil bleibt stehen, die Kabine fällt weiter. Dadurch zieht das Seil an einem Hebel, der die Fangbremse auslöst: Bremsbacken krallen sich in die Schienen, an denen die Kabine entlangfährt. Die Kabine stoppt.

## Belege
| Aussage | Bewertung (Faktencheck-Agent) | Quelle |
|---|---|---|
| Mehrere Tragseile (EN 81-20: mind. 2 unabhängige Tragmittel, meist 3–8) | korrekt | https://elevatorworld.com/?p=66857 ; https://elevatorworld.com/?p=77825 |
| Jedes Seil allein hält die volle Kabine | vereinfacht-vertretbar | KONE: „each cable alone can support a fully loaded car“ https://www.kone.com/global/en/newsroom/stories/top-6-elevator-myths-debunked.html |
| Geschwindigkeitsbegrenzer: Begrenzerseil, Rad mit Fliehgewichten blockiert, Seil zieht Auslösehebel, Fangvorrichtung greift in Führungsschienen | korrekt (vereinfacht) | https://www.tkelevator.com/us-en/tools/classroom-on-demand/governor-module.html ; https://science.howstuffworks.com/transport/engines-equipment/elevator5.htm |
| Kabine stoppt (Verzögerung 0,2–1 g) | korrekt | https://elevatorworld.com/?p=77832 ; TRA 1350.10 |

## Gates
- Faktencheck: Freigabe mit Änderungen „Ein Seil ist gerissen“ (statt „Das Seil“); Otis-Satz entfiel aus Längengründen.
- Erstzuhörer-Test: 2 Runden (R1: 2× hoch zur Mechanik-Kette + Otis-Pointe, 3× mittel → umformuliert; R2: 1× mittel „woher weiß das Rad?“ → Fliehgewichte ergänzt).
- Transkript (Scribe) = Script. Länge 36,5 s. Lautheit −14,6 LUFS. Dauerton-Check: kein Einzelsound > 1,5 s; längste aktive Strecke 2,1 s = Abfolge verschiedener Akzente (Stopp-Thud, ✓, CTA), kein Dauerton. Frame 0 = Hook-Szene.
- Build: toolkit/build_aufzug.py + stage_aufzug.py/.js + sfx_aufzug.py + thumb_aufzug.json. Schacht SCHEMATISCH.
