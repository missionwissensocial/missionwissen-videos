# 🌊 Wo ist der einsamste Ort der Welt? – Point Nemo

Slot: Do 10.12.2026 asap (Alex: „Das sollte heute gepostet werden. Lass uns das asap posten.“). Storyline von Alex: mitten im Nirgendwo → Land 2.700 km weg, ISS näher → Was ist hier? → Hintergrund → runter in die Tiefe (Zonen) → Meerestiefe mit versenkter Zugspitze → Raumfahrt-Wracks am Boden.
45,5 s inkl. CTA, Theo Teacher (eleven_v4, 1 Variante), 1,3x. Vertont mit 131 Wörtern; „mitten im Südpazifik“ und „statt unkontrolliert irgendwo“ für die Länge aus der Tonspur geschnitten (Südpazifik steht auf der Karte), Sprechpausen > 0,32 s gekürzt (toolkit/cut_nemo.py, cuts_nemo.json).

## Sprechtext (im Video)
Rundherum nur Wasser. Bis zum nächsten Land: rund 2.700 Kilometer.
Fliegt die Raumstation ISS über dich, sind dir die Astronauten näher: nur gut 400 Kilometer.
Wo bist du? Am Point Nemo. Kein Punkt im Meer ist weiter von jedem Land entfernt.
Und unter dir? Nach 200 Metern wird es dämmrig. Ab 1.000 Metern: stockdunkel und nur noch vier Grad kalt. Erst nach etwa 4.000 Metern kommt der Boden.
Selbst die Zugspitze, knapp 3.000 Meter hoch, würde komplett versinken.
Dort unten liegen Trümmer aus dem Weltall. Seit 1971 lassen Raumfahrtbehörden ausgediente Raumstationen und Versorgungsraumschiffe gezielt in dieser Gegend abstürzen. Denn hier treffen sie niemanden. Vieles verglüht, große Teile überstehen den Sturz. Reste von über 260 Raumfahrzeugen liegen schon da. Um 2030 soll auch die ISS folgen.

## Belege
| Aussage | Bewertung (Faktencheck-Agent) | Quelle |
|---|---|---|
| Nächstes Land ≈ 2.688 km (Ducie, Motu Nui, Maher Island) | korrekt | https://oceanservice.noaa.gov/facts/nemo.html ; https://www.guinnessworldrecords.com/world-records/66641-remotest-spot-from-land |
| ISS ≈ 400 km, Überflug möglich (Bahnneigung 51,6°, Nemo 48,9° S) | korrekt | https://www.skyatnightmagazine.com/earth-from-space/point-nemo |
| 200 m dämmrig, ab 1.000 m dunkel, ≈ 4 °C | korrekt | https://noaa.gov/jetstream/ocean/layers-of-ocean |
| Tiefe ≈ 4.000 m | korrekt | https://www.livescience.com/planet-earth/rivers-oceans/what-is-point-nemo-the-remote-watery-satellite-graveyard-where-the-iss-will-go-to-die |
| Zugspitze 2.962 m → komplett unter Wasser | korrekt (folgt) | – |
| Seit 1971 gezielt in dieser Gegend (Raumschiff-Friedhof, großes Gebiet um Point Nemo) | korrekt mit „in dieser Gegend“ | https://en.wikipedia.org/wiki/Spacecraft_cemetery |
| Reste von über 260 Raumfahrzeugen (≥ 264 bis 2016) | vertretbar | Wikipedia Spacecraft cemetery; https://geographical.co.uk/news/geo-explainer-point-nemo-the-planets-most-isolated-place |
| ISS um 2030 (Ende 2030 / Anfang 2031) | vereinfacht-vertretbar | https://www.space.com/space-exploration/international-space-station/meet-point-nemo-where-the-international-space-station-will-die-in-2030 |

## Gates
- Faktencheck (unabhängiger Agent): Freigabe mit Pflichtänderungen „in dieser Gegend“, „Trümmer“, „Reste von über 260“ – übernommen; optional „vier Grad“, „rund 2.700“ übernommen.
- Erstzuhörer-Test: 3 Runden. R1: 2× mittel (Warum kein Verglühen? „260 was?“) → „Vieles verglüht, große Teile überstehen den Sturz“, „Raumfahrzeugen“. R2: 1× mittel (warum überhaupt abstürzen lassen?) → „statt unkontrolliert irgendwo“ (später für die Länge wieder herausgeschnitten; „Denn hier treffen sie niemanden“ trägt den Grund, bewusst abgewogen).
- Transkript (Scribe) = Script (131 Wörter). Länge 45,5 s. Lautheit −14,6 LUFS. Dauerton-Check: längste aktive Strecke 1,2 s. Frame 0 = Hook-Szene (kein Thumbnail).
- Karte: Natural Earth 50m (Public Domain), azimutal-abstandstreu um Point Nemo (Ring = 2.688 km). Querschnitte schematisch, gekennzeichnet.
- Build: toolkit/build_nemo.py + stage_nemo.py/.js + geo_nemo.py + sfx_nemo.py + thumb_nemo.json.
