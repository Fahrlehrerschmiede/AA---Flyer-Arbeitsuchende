"""Misst je Block den Abstand der Druckfarbe zur Ober- und Unterkante (in pt).

    pdftoppm -r 300 -png out/Flyer_Arbeitsuchende_Quadrat148.pdf /tmp/m
    python3 tools/abstaende_messen.py /tmp/m-1.png /tmp/m-2.png

Beide Zahlen je Zeile sollen gleich sein (Regel: oben und unten gleich viel Platz).
Kästen 1 und 3 sind oben bündig mit Kasten 2 und haben deshalb unten mehr Luft.
"""
import sys
from PIL import Image
pdfpng = sys.argv[1:]  # seite1.png seite2.png at 300dpi
F = 300/72
def gaps(im, x0, x1, y0, y1, bg):
    px = im.load(); rows = []
    for y in range(int(y0*F)+2, int(y1*F)-2):
        for x in range(int(x0*F), int(x1*F), 2):
            p = px[x, y]
            if max(abs(p[i]-bg[i]) for i in range(3)) > 40:
                rows.append(y); break
    if not rows: return None
    top = rows[0]/F - y0; bot = y1 - rows[-1]/F
    return round(top,1), round(bot,1)
p1 = Image.open(pdfpng[0]).convert('RGB'); p2 = Image.open(pdfpng[1]).convert('RGB')
BL=(0xa1,0xd9,0xf7); GR=(0xf2,0xf2,0xf2); W=(255,255,255)
print('S1 Blau      ', gaps(p1, 20, 410, 85.4, 316, BL))
print('S1 Leiste Txt', gaps(p1, 25, 225, 316, 426, GR))
print('S1 Leiste QR ', gaps(p1, 328, 405, 316, 426, GR))
print('S2 Blau      ', gaps(p2, 20, 410, 85.4, 133.4, BL))
print('S2 Leiste Txt', gaps(p2, 25, 225, 316, 426, GR))
print('S2 Leiste QR ', gaps(p2, 328, 405, 316, 426, GR))
# Kasten 2 (höchster Text): x 154.3..271.6, y top..bottom of card
for name,x0,x1 in (('Kasten1',29,146.3),('Kasten2',154.3,271.6),('Kasten3',279.7,397)):
    print('S2 '+name, gaps(p2, x0+3, x1-3, 143, 234.6, GR))
