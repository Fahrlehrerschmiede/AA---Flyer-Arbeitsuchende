#!/usr/bin/env python3
"""Flyer Arbeitsuchende, Quadrat 148, zwei Seiten.

Nachbau von v7.1 (Referenz: referenz/Flyer_Arbeitsuchende_Quadrat148_v7_1.pdf).
Alle Texte stehen oben in TEXTE, das Layout darunter.

    python3 build_flyer.py           -> out/Flyer_Arbeitsuchende_Quadrat148.html + .pdf

Das PDF rendert Chromium über Playwright (Node.js), wie beim Original.
Maße in pt. Seite 426 × 426 pt (≈ 150,3 mm) wie die Referenz.
"""
import base64
import html
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
NAME = "Flyer_Arbeitsuchende_Quadrat148"

# --------------------------------------------------------------------------
# Texte
# --------------------------------------------------------------------------
# Kalender-Link für den Förder-Check. Leer = Platzhalterkasten statt QR-Code.
CALENDLY_URL = ""

TEXTE = {
    "kopf_1": "Zertifizierter Bildungsträger",
    "kopf_2": "Berufskraftfahrer LKW & Bus · München",
    # Seite 1
    "stoerer": "Für Arbeitslose & bald Arbeitslose",
    "headline_1": "LKW- & Bus-Führerschein",
    "headline_2": "Umsonst.",
    "intro": "<b>Mit Bildungsgutschein</b> vom Jobcenter oder der Agentur für Arbeit.<br>"
             "Inklusive IHK-Prüfung als Berufskraftfahrer/in.",
    "hinweis_1": "Ob die Kosten übernommen werden, entscheidet Ihr Jobcenter oder die Agentur "
                 "für Arbeit, nicht Auf Achse.",
    # Seite 2
    "titel_2": "So kommen Sie ans <em>Steuer.</em>",
    "unter_2": "Berufskraftfahrer/in für LKW oder Bus, mit Führerschein und IHK-Prüfung.",
    "schritte": [
        ("Förder-Check mit uns",
         "Termin per QR-Code, WhatsApp oder Telefon. Online oder bei uns vor Ort."),
        ("Bildungsgutschein holen",
         "Erst danach zum Jobcenter oder zur Agentur für Arbeit. Dort beantragen Sie ihn, "
         "wir sagen Ihnen wie."),
        ("Ausbildung starten",
         "Führerschein und IHK-Prüfung bei Auf Achse in München."),
    ],
    "vorteile": [  # (Icon, Titel, Text) – Reihenfolge: links oben, rechts oben, links unten, rechts unten
        ("medaille", "Über 90 % bestehen <span class=\"quelle\">Stand November 2026</span>",
         "Führerschein und IHK-Prüfung bei uns."),
        ("sprechblase", "Unterricht auf Deutsch",
         "Nur die Prüfungsfragen gibt es auch in Ihrer Sprache."),
        ("pin", "Mitten in München", "Stahlgruberring 3, zu Fuß ab U-Bahn Moosfeld."),
        ("schild", "Zugelassen für den Bildungsgutschein",
         "Geprüfter Bildungsträger. Über 1.000 Fahrer pro Jahr."),
    ],
    "englisch": "Truck or bus licence for free for jobseekers with an education voucher. "
                "Book your funding check.",
    "fuss_2": "Ob die Kosten übernommen werden, entscheidet Ihr Jobcenter oder die Agentur für Arbeit, "
              "nicht Auf Achse.<br>"
              "Auf Achse GmbH · Stahlgruberring 3 · 81829 München<br>"
              "berufskraftfahrer-muenchen.de · info@auf-achse-muenchen.de",
    # Buchungsleiste (beide Seiten)
    "cta": "Jetzt <em>Förder-Check</em> buchen.",
    "cta_unter": "Einfach QR-Code scannen. Online oder bei uns vor Ort.",
    "whatsapp": "0162 4105017",
    "telefon": "089 69 64 64",
}

# --------------------------------------------------------------------------
# Farben
# --------------------------------------------------------------------------
DUNKEL = "#231f20"
BLAU = "#a1d9f7"
LOGOBLAU = "#99def9"
ORANGE = "#f8a363"
GRAU = "#4a4647"
HELLGRAU = "#f2f2f2"  # wie die grauen Flächen im LKW-/Bus-Flyer

# --------------------------------------------------------------------------
# Icons (eigene, einfache Strichzeichnungen)
# --------------------------------------------------------------------------
ICONS = {
    "globus": '<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.8 2.9 4.2 6 4.2 9.5S14.8 18.6 12 21.5M12 2.5C9.2 5.4 7.8 8.5 7.8 12s1.4 6.6 4.2 9.5"/>',
    "medaille": '<circle cx="12" cy="9" r="6"/><path d="M8.6 13.9 7 21.5l5-2.6 5 2.6-1.6-7.6"/><path d="m9.6 9 1.7 1.7 3.2-3.2"/>',
    "sprechblase": '<path d="M3.5 4.5h17v12h-11l-6 4.5z"/>',
    "pin": '<path d="M12 21.5s-7-6.4-7-12a7 7 0 0 1 14 0c0 5.6-7 12-7 12z"/><circle cx="12" cy="9.5" r="2.6"/>',
    # Telefonhörer und Sprechblase mit Hörer (eigene Zeichnung, kein WhatsApp-Markenlogo)
    "telefon": '<path d="M8.2 3.5H5.6A1.6 1.6 0 0 0 4 5.2c.3 8 6.8 14.5 14.8 14.8a1.6 1.6 0 0 0 1.7-1.6v-2.6a1 1 0 0 0-.8-1l-3.3-.8a1 1 0 0 0-1 .3l-1.4 1.5a12 12 0 0 1-5.8-5.8l1.5-1.4a1 1 0 0 0 .3-1l-.8-3.3a1 1 0 0 0-1-.8z"/>',
    "whatsapp": '<path d="M12 2.8a9.2 9.2 0 0 0-7.9 13.9L2.8 21.2l4.6-1.3A9.2 9.2 0 1 0 12 2.8z"/><path transform="translate(6.3 6.3) scale(.48)" stroke-width="3.6" d="M8.2 3.5H5.6A1.6 1.6 0 0 0 4 5.2c.3 8 6.8 14.5 14.8 14.8a1.6 1.6 0 0 0 1.7-1.6v-2.6a1 1 0 0 0-.8-1l-3.3-.8a1 1 0 0 0-1 .3l-1.4 1.5a12 12 0 0 1-5.8-5.8l1.5-1.4a1 1 0 0 0 .3-1l-.8-3.3a1 1 0 0 0-1-.8z"/>',
    "schild": '<path d="M12 2.5 4.5 5.5v6c0 4.6 3.1 8.4 7.5 10 4.4-1.6 7.5-5.4 7.5-10v-6z"/><path d="m8.6 12 2.4 2.4 4.6-4.6"/>',
}


def icon(name, size):
    return (f'<svg class="icon" width="{size}pt" height="{size}pt" viewBox="0 0 24 24" fill="none" '
            f'stroke="{DUNKEL}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONS[name]}</svg>')


def font_faces():
    css = []
    for w in (300, 400, 500, 600, 700):
        for sub, rng in (("latin", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2190-2199,U+2212,U+2215"),
                         ("latin-ext", "U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF")):
            data = (ROOT / f"assets/fonts/poppins-{sub}-{w}-normal.woff2").read_bytes()
            css.append(f"@font-face{{font-family:Poppins;font-weight:{w};unicode-range:{rng};"
                       f"src:url(data:font/woff2;base64,{base64.b64encode(data).decode()}) format('woff2')}}")
    return "\n".join(css)


def qr_block():
    if CALENDLY_URL:
        try:
            import qrcode
            import qrcode.image.svg
            img = qrcode.make(CALENDLY_URL, image_factory=qrcode.image.svg.SvgPathImage, border=0)
            svg = img.to_string(encoding="unicode")
            return f'<div class="qr"><div class="qr-code">{svg}</div></div>'
        except ImportError:
            print("Hinweis: Paket 'qrcode' fehlt (pip install qrcode) – Platzhalter bleibt.")
    return '<div class="qr"><div class="qr-platzhalter">QR → Calendly-<br>Link fehlt</div></div>'


# --------------------------------------------------------------------------
# Bausteine
# --------------------------------------------------------------------------
def kopf():
    tq = base64.b64encode((ROOT / "assets/tq-cert.jpg").read_bytes()).decode()
    return f"""
<div class="logo"><span class="logo-box"></span><span class="logo-txt">AUF<br>ACHSE</span><span class="logo-strich"></span></div>
<div class="kopf-txt"><b>{TEXTE['kopf_1']}</b><br>{TEXTE['kopf_2']}</div>
<img class="tq" src="data:image/jpeg;base64,{tq}" alt="TQ Cert">
<div class="kopf-linie"></div>"""


PFEIL = (f'<svg class="pfeil" viewBox="0 0 97 35" fill="none" stroke="{ORANGE}" stroke-width="2.8" '
         f'stroke-linecap="round" stroke-linejoin="round"><path d="M2 9 C 28 -1, 68 1, 92 28"/>'
         f'<path d="M79 29.5 L93 29.5 L91 16"/></svg>')


def leiste(fuss, dt, dq, voll=True):
    # Vorderseite schlank (voll=False): nur Aufruf, WhatsApp, QR-Code und Kostenhinweis.
    # Rückseite vollständig: zusätzlich Unterzeile, Telefon, Pfeil, Impressum.
    # dt/dq: Versatz von Text bzw. QR-Code, damit beide oben und unten gleich viel Luft haben
    # (gemessen an der Druckfarbe mit tools/abstaende_messen.py).
    whatsapp = f"{icon('whatsapp', 9.5)} WhatsApp <b>{TEXTE['whatsapp']}</b>"
    if not voll:
        return f"""
<div class="leiste schlank" style="--dt:{dt}pt;--dq:{dq}pt">
  <div class="cta">{TEXTE['cta']}</div>
  <div class="kontakt">{whatsapp}</div>
  <div class="fuss">{fuss}</div>
  {qr_block()}
</div>"""
    return f"""
<div class="leiste" style="--dt:{dt}pt;--dq:{dq}pt">
  <div class="cta">{TEXTE['cta']}</div>
  <div class="cta-unter">{TEXTE['cta_unter']}</div>
  <div class="kontakt">{whatsapp} <span class="punkt"></span>{icon('telefon', 9)} Tel. <b>{TEXTE['telefon']}</b></div>
  <div class="fuss">{fuss}</div>
  {PFEIL}
  {qr_block()}
</div>"""


def seite_1():
    return f"""
<section class="seite">
  {kopf()}
  <div class="band"></div>
  <div class="kicker">{TEXTE['stoerer']}</div>
  <div class="h1">{TEXTE['headline_1']}</div>
  <div class="h0">{TEXTE['headline_2']}</div>
  <div class="intro">{TEXTE['intro']}</div>
  {leiste(TEXTE['hinweis_1'], 14.25, 6.3, voll=False)}
</section>"""


def seite_2():
    schritte = "".join(
        f'<div class="schritt s{i}"><div class="nr">{i}</div><div class="s-titel">{t}</div>'
        f'<div class="s-text">{x}</div></div>'
        for i, (t, x) in enumerate(TEXTE["schritte"], 1))
    vorteile = "".join(
        f'<div class="vorteil">{icon(ic, 12.5)}<div><div class="v-titel">{t}</div>'
        f'<div class="v-text">{x}</div></div></div>'
        for ic, t, x in TEXTE["vorteile"])
    return f"""
<section class="seite">
  {kopf()}
  <div class="band band-2"></div>
  <div class="titel-2">{TEXTE['titel_2']}</div>
  <div class="unter-2">{TEXTE['unter_2']}</div>
  {schritte}
  <div class="vorteile">{vorteile}</div>
  <div class="englisch">{TEXTE['englisch']}</div>
  {leiste(TEXTE['fuss_2'], 2.35, 6.3)}
</section>"""


CSS = f"""
@page {{ size: 426pt 426pt; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ font-family: Poppins, 'DejaVu Sans', sans-serif; color: {DUNKEL};
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.seite {{ position: relative; width: 426pt; height: 426pt; overflow: hidden; background: #fff;
  page-break-after: always; }}
.seite > * {{ position: absolute; }}
b {{ font-weight: 700; }}

/* Kopf */
.logo {{ left: 29pt; top: 27pt; width: 49pt; height: 38pt; }}
.logo-box {{ position: absolute; left: 10pt; top: 0; width: 38pt; height: 35pt; background: {LOGOBLAU}; }}
.logo-txt {{ position: absolute; left: 0; top: 6.2pt; font-weight: 700; font-size: 12.6pt; line-height: 12pt;
  letter-spacing: -.01em; }}
.logo-strich {{ position: absolute; left: 10pt; top: 35.6pt; width: 38pt; height: 1.6pt; background: {DUNKEL}; }}
.kopf-txt {{ right: 77pt; top: 30.4pt; text-align: right; font-size: 6.3pt; line-height: 9pt;
  letter-spacing: .09em; text-transform: uppercase; font-weight: 400; }}
.kopf-txt b {{ font-weight: 700; }}
.tq {{ left: 362pt; top: 28pt; width: 35pt; }}
.kopf-linie {{ left: 29pt; top: 73.8pt; width: 368pt; height: 1.1pt; background: {DUNKEL}; }}

/* Seite 1 – Hausstil wie Förder-Flyer 10/2023: hellblaue Fläche, große weiße Schrift. Keine Fahrzeugbilder. */
.band {{ left: 0; top: 85.4pt; width: 426pt; height: 230.6pt; background: {BLAU}; }}
.kicker {{ left: 29pt; top: 121.75pt; font-weight: 700; font-size: 9pt; line-height: 1.4; text-transform: uppercase;
  letter-spacing: .1em; }}
.h1 {{ left: 28pt; top: 137.75pt; font-weight: 700; font-size: 26pt; line-height: 1.4; text-transform: uppercase;
  letter-spacing: -.005em; white-space: nowrap; }}
.h0 {{ left: 24pt; top: 153.75pt; font-weight: 700; font-size: 72pt; line-height: 1.4;
  text-transform: uppercase; letter-spacing: -.02em; white-space: nowrap; color: #fff; }}
.intro {{ left: 29pt; top: 249.75pt; font-size: 11pt; line-height: 15.5pt; font-weight: 400; }}
.intro b {{ font-weight: 600; }}

/* Seite 2 – wie Seite 1: hellblaue Titelfläche, Schritte als graue Kästen, kein Schwarz */
.band-2 {{ height: 48pt; }}
.titel-2 {{ left: 29pt; top: 90.3pt; font-weight: 700; font-size: 18pt; line-height: 1.4; }}
.titel-2 em {{ font-style: normal; color: #fff; }}
.unter-2 {{ left: 29pt; top: 114.8pt; font-weight: 400; font-size: 7.6pt; line-height: 1.4; }}
.schritt {{ top: 143pt; width: 117.3pt; height: 91.6pt; background: {HELLGRAU}; padding: 9pt 9pt 0 9pt; }}
.schritt.s1 {{ left: 29pt; }} .schritt.s2 {{ left: 154.3pt; }} .schritt.s3 {{ left: 279.7pt; }}
.nr {{ width: 20pt; height: 20pt; border-radius: 50%; background: {BLAU}; color: {DUNKEL}; font-weight: 700;
  font-size: 8.6pt; display: flex; align-items: center; justify-content: center; }}
.s1 .nr {{ background: {ORANGE}; }}
.s-titel {{ margin-top: 6pt; font-weight: 700; font-size: 7.8pt; line-height: 1.4; white-space: nowrap; }}
.s-text {{ margin-top: 1.6pt; font-weight: 300; font-size: 6.5pt; line-height: 9pt; color: {GRAU}; }}
.vorteile {{ left: 29pt; top: 244pt; width: 368pt; display: grid; grid-template-columns: 176pt 192pt;
  row-gap: 5pt; }}
.vorteil {{ display: flex; gap: 8.6pt; align-items: flex-start; }}
.vorteil .icon {{ margin-top: 1.6pt; flex: none; }}
.v-titel {{ font-weight: 600; font-size: 7pt; line-height: 9.5pt; }}
.v-text {{ font-weight: 300; font-size: 6.5pt; line-height: 9pt; color: {GRAU}; }}
.v-titel .quelle {{ font-weight: 400; font-size: 5.6pt; color: #6f6d6d; margin-left: 3pt; }}
.englisch {{ left: 29pt; top: 295pt; font-weight: 300; font-size: 6.4pt; line-height: 1.4; color: {GRAU}; }}

/* Buchungsleiste */
.leiste {{ left: 0; top: 316pt; width: 426pt; height: 110pt; background: {HELLGRAU}; color: {DUNKEL}; }}
.leiste > * {{ position: absolute; }}
.cta {{ left: 29pt; top: calc(17pt + var(--dt)); font-weight: 700; font-size: 13pt; line-height: 1.4; white-space: nowrap; }}
.cta em {{ font-style: normal; background: {ORANGE}; padding: 0 3pt; margin: 0 -1pt; }}
.cta-unter {{ left: 29pt; top: calc(37pt + var(--dt)); font-weight: 300; font-size: 7pt; line-height: 1.4; }}
.kontakt {{ left: 29pt; top: calc(50.5pt + var(--dt)); font-weight: 400; font-size: 7pt; line-height: 1.4; white-space: nowrap; }}
.kontakt b {{ font-weight: 700; font-size: 8.6pt; }}
.kontakt .punkt {{ display: inline-block; width: 9pt; }}
.kontakt .icon {{ vertical-align: -2pt; margin-right: 1.5pt; }}
.fuss {{ left: 29pt; top: calc(71pt + var(--dt)); font-weight: 300; font-size: 4.8pt; line-height: 6pt; color: #6f6d6d; }}
.pfeil {{ left: 229pt; top: calc(16pt + var(--dt)); width: 97pt; height: 35pt; }}
.qr {{ left: 333pt; top: calc(17pt + var(--dq)); width: 63.6pt; height: 63.8pt; background: #fff; border: 3.2pt solid {ORANGE};
  padding: 3.5pt; }}
.leiste.schlank .cta {{ font-size: 15pt; }}
.leiste.schlank .kontakt {{ top: calc(41pt + var(--dt)); font-size: 8pt; }}
.leiste.schlank .kontakt b {{ font-size: 10.5pt; }}
.leiste.schlank .kontakt .icon {{ width: 11pt; height: 11pt; vertical-align: -2.4pt; }}
.leiste.schlank .fuss {{ top: calc(60pt + var(--dt)); font-size: 5.4pt; }}
.qr-platzhalter {{ width: 100%; height: 100%; border: 1pt dashed #e6007e; background: #fff0f8; color: #e6007e;
  font-weight: 600; font-size: 5.6pt; line-height: 7.6pt; display: flex; align-items: center;
  justify-content: center; text-align: center; }}
.qr-code svg {{ width: 100%; height: 100%; display: block; }}
"""


def main():
    OUT.mkdir(exist_ok=True)
    doc = (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{NAME}</title>'
           f'<style>{font_faces()}\n{CSS}</style></head><body>{seite_1()}{seite_2()}</body></html>')
    html_path = OUT / f"{NAME}.html"
    pdf_path = OUT / f"{NAME}.pdf"
    html_path.write_text(doc, encoding="utf-8")
    js = (
        "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
        "const p=await b.newPage();await p.goto('file://'+process.argv[1]);"
        "await p.evaluate(()=>document.fonts.ready);"
        "await p.pdf({path:process.argv[2],width:'568px',height:'568px',printBackground:true,"
        "preferCSSPageSize:true});await b.close();})();"
    )
    subprocess.run(["node", "-e", js, str(html_path), str(pdf_path)], check=True)
    print(f"geschrieben: {html_path.relative_to(ROOT)}, {pdf_path.relative_to(ROOT)}")
    if not CALENDLY_URL:
        print("OFFEN: CALENDLY_URL ist leer – im QR-Feld steht der Platzhalter.")


if __name__ == "__main__":
    sys.exit(main())
