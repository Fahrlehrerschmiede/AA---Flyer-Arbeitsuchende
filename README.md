# Flyer Arbeitsuchende – Auf Achse München

Quadratischer Flyer (148er Quadrat, 2 Seiten) für Arbeitslose und bald Arbeitslose:
LKW- und Bus-Führerschein mit Bildungsgutschein, Förder-Check buchen.

## Bauen

```bash
python3 build_flyer.py
```

Erzeugt `out/Flyer_Arbeitsuchende_Quadrat148.html` (zum Ansehen/Bearbeiten) und
`out/Flyer_Arbeitsuchende_Quadrat148.pdf`. Braucht Node.js mit Playwright/Chromium.
Falls `require('playwright')` nicht gefunden wird: `NODE_PATH=$(npm root -g) python3 build_flyer.py`.

- **Texte:** oben in `build_flyer.py`, Block `TEXTE`.
- **QR-Code:** `CALENDLY_URL` oben in `build_flyer.py` setzen und `pip install qrcode`.
  Solange leer, steht im QR-Feld ein Platzhalter.
- **Referenz:** `referenz/Flyer_Arbeitsuchende_Quadrat148_v7_1.pdf` ist die PDF von v7.1,
  aus der dieser Nachbau entstanden ist.
