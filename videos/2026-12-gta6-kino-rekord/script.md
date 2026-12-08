# GTA 6: Wie bringt ein Spiel an einem Tag mehr als der Kino-Rekord?

Slot: Mi 09.12.2026, 18:00 (Metricool, ein Post für IG/TikTok/YouTube) · Länge 43,0 s (Stimme 39,6 s nach Pausen-Schnitt + 1,3x, plus CTA) · 123 Wörter · Wahl Alex 08.12. (Hype-Runde, Thema 1)

## Sprechtext
Wie kann ein Videospiel an seinem ersten Tag mehr einbringen als der erfolgreichste Kinofilm aller Zeiten? Das Spiel GTA 6 kam im November raus. Laut Hersteller wurden am ersten Tag Spiele für fast 3,8 Milliarden Dollar verkauft – weltweit. Der Kino-Rekord liegt bei knapp 3 Milliarden Dollar. Das haben Avatar und Avengers: Endgame geschafft – in ihrer ganzen Kinozeit. Wie geht das? Erstens: der Preis. Das Spiel kostet rund 80 Euro – so viel wie etwa acht Kinotickets. Zweitens: Viele hatten schon lange vorher bezahlt. Über 32 Millionen Spiele waren vor dem Start verkauft – grob gerechnet über zwei Milliarden Dollar. Diese Vorbestellungen stecken mit in der Zahl vom ersten Tag. Beim Film verteilt sich das Geld über Monate. Beim Spiel landet fast alles auf einem Tag.

## Belege
| Aussage | Beleg |
|---|---|
| Start 19.11.2026; 3,79 Mrd. $ „day one retail sales“, weltweit, Schätzung bis Ende 19.11.; 32,5 Mio. Einheiten „pre-release“ | Take-Two-Pressemitteilung 20.11.2026 (auch SEC 8-K, Exhibit 99.1): https://www.take2games.com/ir/news/grand-theft-auto-vi-shatters-entertainment-box-office-records · https://www.sec.gov/Archives/edgar/data/0000946581/000162828026075217/exhibit9918k.htm |
| Kino-Rekord ≈ 2,92 Mrd. $ (Avengers: Endgame nach Wiederaufführung Okt. 2026 knapp vor Avatar 2,923 Mrd. $) | https://www.avclub.com/avengers-endgame-encore-avatar-box-office-champion · https://de.euronews.com/2026/10/05/avengers-endgame-uberholt-avatar-erneut-als-erfolgreichster-film-aller-zeiten |
| Standard-Edition 79,99 € | https://www.stuttgarter-zeitung.de/unterhaltung/es-wird-keine-physische-disc-geben-endlich-vorbestellbar-gta-6-kostet-in-deutschland-79-99-euro-79252283.html |
| Kinoticket Ø 10,05 € (2025) → 80 € ≈ 8 Tickets | FFA Kinojahr 2025 kompakt |
| „grob gerechnet über 2 Mrd. $“ | eigene Überschlagsrechnung 32,5 Mio. × 70–80 $ (im Video als „GROB GERECHNET“ gekennzeichnet) |

## Gates
- Faktencheck (separater Agent): alle Aussagen korrekt bzw. vereinfacht-vertretbar. Abgewogen: Dass die Vorbestellungen in den 3,79 Mrd. $ stecken, sagt Take-Two nicht wörtlich; „day one retail sales through end of day Nov 19“ bei max. ~100 $ pro Spiel ergibt aber ≥ 38 Mio. Einheiten und schließt die 32,5 Mio. vorab verkauften Einheiten praktisch ein (auch Forbes/gagadget sehen das so). „einbringen“ = Verkaufserlös, nicht Gewinn – Vergleich mit Kino-Einspielergebnis (ebenfalls Brutto) fair.
- Erstzuhörer-Test: 4 Runden. Letzte Änderungen: Hook ehrlich „an seinem ersten Tag“, „Spiele für … verkauft“, beide Rekordfilme genannt, Preis als 80 € = 8 Kinotickets, Vorbestellungen in Geld übersetzt, Schluss als Kontrast Monate vs. ein Tag. Rest-„mittel“ (Zahlenmenge) bewusst abgewogen: Kernzahlen bleiben 3,8 vs. knapp 3.
- Transkript (Scribe) = Script ✓ · Storyboard-Selbstcheck ✓ · SFX-Gate ✓ (max. 1,3 s ohne Pause) · Lautheit −14,5 LUFS · Frame 0 = Hook ✓

## Build
toolkit/build_gta.py + stage_gta.py/.js + sfx_gta.py + thumb_gta.json (Geld-Säulen mit Zähler, Preis-Szene 1 Spiel = 8 Tickets, Münzen fliegen aus Monaten in den Vorbestell-Stapel, Verteilung Kino über Monate vs. Spike an Tag 1).
