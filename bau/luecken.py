#!/usr/bin/env python3
"""Schließt offene Stellen in den Linienbildern fürs Ausmalen am Bildschirm, damit der Farbeimer nicht ausläuft.
Nur für img/<sprache>/linie-<name>.webp, die Druckvorlagen bleiben wie gezeichnet.
Aufruf: python3 bau/luecken.py   zeichnet die Schlusslinien in die vorhandenen Linienbilder (mehrfach aufrufen schadet nicht).
bau/malbilder.py ruft schliessen() beim Neubauen selbst auf."""
import pathlib
from PIL import Image, ImageDraw
W = pathlib.Path(__file__).resolve().parent.parent; L = ('de', 'en', 'es')
# je Bild: Bögen aus Anfang, Zugpunkt und Ende (in Bildpunkten des Linienbildes), Strichdicke 7
LINIEN = {
    'fernanda-rahmen': [((398, 1436), (432, 1462), (472, 1442)),   # Brust unten: Umriss bis zur Spitze
                        ((541, 1281), (560, 1262), (569, 1229))],  # Brust rechts: Spitze bis zur Mähne
    'hella-rahmen': [((725, 1484), (723, 1496), (722, 1508))],     # Mähnenspitze rechts unten bis zur Blume
}
DICK, FEIN = 7, 4

def schliessen(bild, name):
    """Gibt das Linienbild mit den Schlusslinien zurück (unverändert, wenn für das Bild keine hinterlegt sind)."""
    if name not in LINIEN: return bild
    gross = Image.new('L', (bild.width * FEIN, bild.height * FEIN), 0); z = ImageDraw.Draw(gross)
    for a, m, e in LINIEN[name]:
        pkt = [(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * m[0] + t * t * e[0]) * FEIN, ((1 - t) ** 2 * a[1] + 2 * (1 - t) * t * m[1] + t * t * e[1]) * FEIN) for t in (k / 40 for k in range(41))]
        z.line(pkt, fill=255, width=DICK * FEIN, joint='curve')
        for x, y in (pkt[0], pkt[-1]): z.ellipse([x - DICK * FEIN / 2, y - DICK * FEIN / 2, x + DICK * FEIN / 2, y + DICK * FEIN / 2], fill=255)
    neu = bild.convert('RGBA'); neu.paste(Image.new('RGBA', bild.size, (17, 17, 17, 255)), mask=gross.resize(bild.size, Image.LANCZOS))
    return neu

if __name__ == '__main__':
    for l in L:
        for n in LINIEN:
            d = W / f'img/{l}/linie-{n}.webp'; schliessen(Image.open(d), n).save(d, lossless=True, method=6); print(l, n, d.stat().st_size // 1024, 'KB')
