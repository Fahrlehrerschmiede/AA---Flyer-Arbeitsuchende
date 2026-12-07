# Flyer Arbeitsuchende (Auf Achse München)

Kontext für Claude Code. Vor Änderungen lesen.

## Herkunft
v7.1 entstand am 06.12.2026 in einer Claude-Code-Sitzung von Christian; deren Quelldateien
wurden nie gepusht. Dieses Repo ist ein **Nachbau nach der PDF** (`referenz/…v7_1.pdf`),
erstellt am 07.12.2026. Layout und Texte entsprechen der Referenz; Icons, Pfeil und
Pinselstrich sind nachgezeichnet. Bei Abweichungen gilt die Referenz-PDF.

## Aufbau
- `build_flyer.py`: Texte (`TEXTE`), Farben, Layout (HTML/CSS in pt) → Chromium-PDF.
- Seite 426 × 426 pt (≈ 150,3 mm) wie die Referenz. **Beschnitt mit der Druckerei klären**
  (148 mm Endformat + 3 mm Beschnitt wären 154 mm).
- Schrift Poppins (OFL, `assets/fonts`), Arabisch fällt auf DejaVu Sans zurück.
- Farben: Dunkel `#231f20`, Hellblau `#a1d9f7`, Logo-Blau `#99def9`, Orange `#f8a363`.
- `assets/tq-cert.jpg`: TQ-Cert-Siegel, aus der Referenz-PDF entnommen.
- `assets/bus.png`, `assets/lkw_sattelzug.png`: Fahrzeuge aus den eigenen Flyern (aus CMYK nach RGB gewandelt).

## Änderungen nach v7.1
- 07.12.2026 (v8): Seite 1 beruhigt (Rückmeldung: „zu unruhig, zu viel Text“). Schräger Störer
  → gerade Dachzeile, Pinselstrich weg, Sprachen-Block mit Globus und orange Linie weg
  (Sprachhinweis steht auf Seite 2). Seite 2 unverändert (gefällt so).
- 07.12.2026: Seite 1 nur noch weiß (Kopf) – blau – schwarz (Leiste): blaue Fläche reicht bis zur
  Leiste, Einleitungstext steht im Blau (Rückmeldung: weiß/blau/weiß/schwarz wirkt komisch).
- 07.12.2026: Buchungsleiste auf beiden Seiten hellgrau `#f2f2f2` statt schwarz, „Förder-Check“ orange
  hinterlegt (Rückmeldung: Schwarz trägt zu stark auf). Vorbild: LKW-/Bus-Flyer A4 von 08/2023
  (viel Weiß, hellgraue Flächen, Orange `#f79252` und Sand `#eed597` als Akzente, kein Schwarz).
  Schreibregel aus dessen Korrekturen: „Bus Führerschein“ auseinander und ohne Bindestrich.
- 07.12.2026: Vorderseite im Stil des Förder-Flyers 10/2023: „UMSONST.“ groß in Weiß auf Hellblau,
  Bus und Sattelzug (freigestellt, aus den Auf-Achse-Flyern 08/2023 und 10/2023, `assets/bus.png`,
  `assets/lkw_sattelzug.png`, ca. 300 ppi in dieser Größe) stehen auf der grauen Leiste.

## Regeln
- Sie-Form (Zielgruppe Arbeitsuchende).
- Hinweis „Ob die Kosten übernommen werden, entscheidet Ihr Jobcenter …“ bleibt drin.
- Keine Zahlen, Telefonnummern oder Links erfinden.

## Offen
- `CALENDLY_URL` (QR-Ziel Förder-Check) fehlt.
- „Über 90 % bestehen*“: Beleg (Teilnehmer Dez. 2025 – Nov. 2026) vor Druck prüfen.
- Beschnitt/Endformat mit der Druckerei.
