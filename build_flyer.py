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
    "sprache_titel": "Prüfung auch in Ihrer Sprache.",
    "sprachen": ["English", "Türkçe", "العربية", "Polski", "Română", "Русский", "Hrvatski"],
    "hinweis_1": "Ob die Kosten übernommen werden, entscheidet Ihr Jobcenter oder die Agentur "
                 "für Arbeit, nicht Auf Achse.<br>Unterricht auf Deutsch.",
    # Seite 2
    "titel_2": "So kommen Sie ans Steuer.",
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
        ("medaille", "Über 90 % bestehen*", "Führerschein und IHK-Prüfung bei uns."),
        ("sprechblase", "Unterricht auf Deutsch",
         "Nur die Prüfungsfragen gibt es auch in Ihrer Sprache."),
        ("pin", "Mitten in München", "Stahlgruberring 3, zu Fuß ab U-Bahn Moosfeld."),
        ("schild", "Zugelassen für den Bildungsgutschein",
         "Geprüfter Bildungsträger. Über 1.000 Fahrer pro Jahr."),
    ],
    "englisch": "Truck or bus licence for free for jobseekers with an education voucher. "
                "Book your funding check.",
    "fuss_2": "Auf Achse GmbH · Stahlgruberring 3 · 81829 München<br>"
              "berufskraftfahrer-muenchen.de · info@auf-achse-muenchen.de<br>"
              "* Unsere Teilnehmer LKW und Bus, Dezember 2025 bis November 2026.",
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

# --------------------------------------------------------------------------
# Icons (eigene, einfache Strichzeichnungen)
# --------------------------------------------------------------------------
ICONS = {
    "globus": '<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.8 2.9 4.2 6 4.2 9.5S14.8 18.6 12 21.5M12 2.5C9.2 5.4 7.8 8.5 7.8 12s1.4 6.6 4.2 9.5"/>',
    "medaille": '<circle cx="12" cy="9" r="6"/><path d="M8.6 13.9 7 21.5l5-2.6 5 2.6-1.6-7.6"/><path d="m9.6 9 1.7 1.7 3.2-3.2"/>',
    "sprechblase": '<path d="M3.5 4.5h17v12h-11l-6 4.5z"/>',
    "pin": '<path d="M12 21.5s-7-6.4-7-12a7 7 0 0 1 14 0c0 5.6-7 12-7 12z"/><circle cx="12" cy="9.5" r="2.6"/>',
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


def leiste(fuss):
    return f"""
<div class="leiste">
  <div class="cta">{TEXTE['cta']}</div>
  <div class="cta-unter">{TEXTE['cta_unter']}</div>
  <div class="kontakt">WhatsApp <b>{TEXTE['whatsapp']}</b> <span class="punkt">·</span> Tel. <b>{TEXTE['telefon']}</b></div>
  <div class="fuss">{fuss}</div>
  {PFEIL}
  {qr_block()}
</div>"""


def seite_1():
    sprachen = ' · '.join(f'<span dir="auto">{html.escape(s)}</span>' for s in TEXTE["sprachen"])
    return f"""
<section class="seite">
  {kopf()}
  <div class="band"></div>
  <div class="stoerer">{TEXTE['stoerer']}</div>
  <div class="h1">{TEXTE['headline_1']}</div>
  <div class="h0">{TEXTE['headline_2']}</div>
  <svg class="pinsel" viewBox="0 0 400 10" preserveAspectRatio="none"><path d="M3 6 C 80 3, 200 2.5, 300 3.5 S 380 4, 397 3.2" stroke="{ORANGE}" stroke-width="3.4" fill="none" stroke-linecap="round"/><path d="M60 7.6 C 160 6.2, 260 5.8, 330 6.4" stroke="{ORANGE}" stroke-width="1.4" fill="none" stroke-linecap="round" opacity=".8"/></svg>
  <div class="intro">{TEXTE['intro']}</div>
  <div class="orange-linie"></div>
  <div class="sprache">{icon('globus', 20)}
    <div><div class="sprache-titel">{TEXTE['sprache_titel']}</div>
    <div class="sprachen">{sprachen}</div></div></div>
  {leiste(TEXTE['hinweis_1'])}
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
  <div class="titel-2">{TEXTE['titel_2']}</div>
  <div class="unter-2">{TEXTE['unter_2']}</div>
  <div class="schritt-linie"></div>
  {schritte}
  <div class="grau-linie"></div>
  <div class="vorteile">{vorteile}</div>
  <div class="englisch">{TEXTE['englisch']}</div>
  {leiste(TEXTE['fuss_2'])}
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

/* Seite 1 */
.band {{ left: 0; top: 85.4pt; width: 426pt; height: 152.4pt; background: {BLAU}; }}
.stoerer {{ left: 29pt; top: 96pt; background: {DUNKEL}; color: #fff; font-weight: 700; font-size: 11.4pt;
  line-height: 1; padding: 5.8pt 9pt 5.2pt 7.8pt; text-transform: uppercase; letter-spacing: .01em;
  transform: rotate(-2.3deg); transform-origin: left bottom; }}
.h1 {{ left: 28pt; top: 121.8pt; font-weight: 700; font-size: 26pt; line-height: 1.4; text-transform: uppercase;
  letter-spacing: -.005em; white-space: nowrap; }}
.h0 {{ left: 25pt; top: 145.3pt; font-weight: 700; font-size: 70pt; line-height: 1.4; text-transform: uppercase;
  letter-spacing: -.018em; white-space: nowrap; }}
.pinsel {{ left: 27pt; top: 219.5pt; width: 345pt; height: 9pt; }}
.intro {{ left: 29pt; top: 245.4pt; font-size: 10.6pt; line-height: 13.5pt; font-weight: 400; }}
.intro b {{ font-weight: 600; }}
.orange-linie {{ left: 29pt; top: 282.3pt; width: 368pt; height: 1.4pt; background: {ORANGE}; }}
.sprache {{ left: 29pt; top: 293pt; display: flex; gap: 11pt; align-items: flex-start; }}
.sprache .icon {{ margin-top: 2pt; }}
.sprache-titel {{ font-weight: 700; font-size: 11.5pt; line-height: 1.4; margin-top: -2pt; }}
.sprachen {{ font-weight: 300; font-size: 8pt; line-height: 1.4; color: {GRAU}; margin-top: 0.6pt; }}

/* Seite 2 */
.titel-2 {{ left: 29pt; top: 86pt; font-weight: 700; font-size: 16pt; line-height: 1.4; }}
.unter-2 {{ left: 29pt; top: 112.8pt; font-weight: 300; font-size: 7.6pt; line-height: 1.4; color: {GRAU}; }}
.schritt-linie {{ left: 43pt; top: 150.2pt; width: 340pt; height: 1pt; background: {DUNKEL}; }}
.schritt {{ top: 136.6pt; width: 115pt; }}
.schritt.s1 {{ left: 29pt; }} .schritt.s2 {{ left: 155.7pt; }} .schritt.s3 {{ left: 282.3pt; }}
.nr {{ width: 28.4pt; height: 28.4pt; border-radius: 50%; background: {DUNKEL}; color: #fff; font-weight: 700;
  font-size: 9.9pt; display: flex; align-items: center; justify-content: center; }}
.s1 .nr {{ background: {ORANGE}; color: {DUNKEL}; }}
.s-titel {{ margin-top: 6.4pt; font-weight: 700; font-size: 8.2pt; line-height: 1.4; white-space: nowrap; }}
.s-text {{ margin-top: 2.2pt; font-weight: 300; font-size: 6.5pt; line-height: 9pt; color: {GRAU}; width: 114pt; }}
.grau-linie {{ left: 29pt; top: 230.3pt; width: 368pt; height: .7pt; background: #c9c7c7; }}
.vorteile {{ left: 29pt; top: 240.2pt; width: 368pt; display: grid; grid-template-columns: 193.6pt 175pt;
  row-gap: 6.7pt; }}
.vorteil {{ display: flex; gap: 8.6pt; align-items: flex-start; }}
.vorteil .icon {{ margin-top: 1.6pt; flex: none; }}
.v-titel {{ font-weight: 600; font-size: 7pt; line-height: 9.5pt; }}
.v-text {{ font-weight: 300; font-size: 6.5pt; line-height: 9pt; color: {GRAU}; }}
.englisch {{ left: 29pt; top: 308.3pt; font-weight: 300; font-size: 6.4pt; line-height: 1.4; color: {GRAU}; }}

/* Buchungsleiste */
.leiste {{ left: 0; top: 332.2pt; width: 426pt; height: 93.8pt; background: {DUNKEL}; color: #fff; }}
.leiste > * {{ position: absolute; }}
.cta {{ left: 29pt; top: 7.4pt; font-weight: 700; font-size: 13pt; line-height: 1.4; white-space: nowrap; }}
.cta em {{ font-style: normal; color: {ORANGE}; }}
.cta-unter {{ left: 29pt; top: 26.4pt; font-weight: 300; font-size: 7pt; line-height: 1.4; }}
.kontakt {{ left: 29pt; top: 39pt; font-weight: 400; font-size: 7pt; line-height: 1.4; white-space: nowrap; }}
.kontakt b {{ font-weight: 700; font-size: 8.6pt; }}
.kontakt .punkt {{ margin: 0 2.2pt; }}
.fuss {{ left: 29pt; top: 56.5pt; font-weight: 300; font-size: 4.8pt; line-height: 6pt; color: #b9b6b6; }}
.pfeil {{ left: 229pt; top: 6pt; width: 97pt; height: 35pt; }}
.qr {{ left: 336pt; top: 7.4pt; width: 63.6pt; height: 63.8pt; background: #fff; border: 3.2pt solid {ORANGE};
  padding: 3.5pt; }}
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
