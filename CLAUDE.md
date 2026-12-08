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
- Schrift: **Poppins** (OFL, `assets/fonts`, im PDF eingebettet). Entscheidung 07.12.2026: bleibt Poppins,
  keine Proxima Nova (nur über Adobe Fonts, Dateien dürften nicht ins öffentliche Repo).
  Arabisch fällt auf DejaVu Sans zurück.
- Farben: Dunkel `#231f20`, Hellblau `#a1d9f7`, Logo-Blau `#99def9`, Orange `#f8a363`.
- `assets/tq-cert.jpg`: TQ-Cert-Siegel, aus der Referenz-PDF entnommen.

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
- 07.12.2026: Vorderseite im Stil des Förder-Flyers 10/2023: „UMSONST.“ groß in Weiß auf Hellblau.
- 07.12.2026: Rückseite an Vorderseite angeglichen: hellblaue Titelfläche („Steuer.“ weiß),
  Schritte als hellgraue Kästen, Nummernkreise orange/hellblau, schwarze Verbindungslinie weg.
- 07.12.2026: Symbole vor WhatsApp und Telefon in der Leiste (eigene Strichzeichnungen, kein Markenlogo).
- 07.12.2026: Graue Leiste höher (110 pt statt 94 pt) mit mehr Innenabstand (Rückmeldung: gequetscht);
  Inhalte darüber auf beiden Seiten etwas kompakter, Vorteile auf Seite 2 jetzt einzeilig.
- 08.12.2026: Leiste mit Rollenverteilung: Vorderseite schlank (Aufruf größer, WhatsApp, QR-Code,
  Kostenhinweis), Rückseite vollständig (zusätzlich Telefon, Pfeil, Kostenhinweis, Impressum,
  Fußnote). QR-Code bleibt auf beiden Seiten, weil in der Auslage jede Seite oben liegen kann.
- 08.12.2026: Sternchen bei „Über 90 % bestehen“ entfernt. Die Grundlage steht ohne Sternchen ganz klein als
  letzte Zeile im Kleingedruckten der Rückseite („Über 90 % bestehen: unsere Teilnehmer LKW und Bus,
  Dezember 2025 bis November 2026.“). Datumsspanne oder „Stand …“ an der Überschrift wurde verworfen.
- 08.12.2026: Leiste Rückseite entlastet (Rückmeldung: wieder gequetscht): Unterzeile „Einfach QR-Code
  scannen …“ entfällt (steht sinngemäß in Schritt 1), Adresse und Web/Mail in einer Zeile.

## Regeln
- Sie-Form (Zielgruppe Arbeitsuchende).
- **Keine LKW- und Bus-Bilder** (Entscheidung 07.12.2026: generell raus).
- Hinweis „Ob die Kosten übernommen werden, entscheidet Ihr Jobcenter …“ bleibt drin.
- Keine Zahlen, Telefonnummern oder Links erfinden.
- **Text in Blöcken mittig:** oben und unten gleich viel Platz (blaue Flächen, graue Leiste, längster
  Schritt-Kasten). Nach Text- oder Größenänderungen mit `tools/abstaende_messen.py` prüfen und die
  `top`-Werte bzw. `leiste(…, dt, dq)` nachziehen.

## Offen
- `CALENDLY_URL` (QR-Ziel Förder-Check) fehlt.
- „Über 90 % bestehen“ (Teilnehmer LKW und Bus, 12/2025 – 11/2026): Beleg vor Druck prüfen.
- Beschnitt/Endformat mit der Druckerei.
