#!/usr/bin/env python3
"""Teilt die Sammel-PDFs in einzelne Ausmalbilder (druck/<sprache>/<name>.pdf) und macht die kleinen Bilder für die Bilderwand (img/<sprache>/mal-<name>.webp).
Nach bau/druck.py laufen lassen. Braucht pypdf, Pillow und pdftoppm."""
import pathlib, subprocess
from pypdf import PdfReader, PdfWriter
from PIL import Image
W = pathlib.Path(__file__).resolve().parent.parent
SEITEN = {'ausmalbilder': ('hella-hof', 'hella-koppel', 'hella-rahmen', 'fernanda-box', 'fernanda-springplatz', 'fernanda-rahmen'),
          'tiere': ('ida-backstube', 'ida-teig', 'wasti-naschstand', 'wasti-sparen')}
for l in ('de', 'en', 'es'):
    for pdf, namen in SEITEN.items():
        q = PdfReader(W / f'druck/{l}/{pdf}.pdf'); assert len(q.pages) == len(namen), (l, pdf)
        for n, s in zip(namen, q.pages):
            a = PdfWriter(); a.add_page(s); a.compress_identical_objects(remove_unreferenced=True); a.write(W / f'druck/{l}/{n}.pdf')
def bild(l, pdf, ziel, kasten, breite):
    subprocess.run(['pdftoppm', '-r', '150', '-singlefile', '-png', str(pdf), '/tmp/_mal'], check=True)
    i = Image.open('/tmp/_mal.png').convert('L'); b, h = i.size; x0, y0, x1, y1 = kasten
    i = i.crop((int(b * x0), int(h * y0), int(b * x1), int(h * y1))); i.resize((breite, round(breite * i.height / i.width)), Image.LANCZOS).save(W / f'img/{l}/mal-{ziel}.webp', quality=72, method=6); return i.size
for l in ('de', 'en', 'es'):
    for namen in SEITEN.values():
        for n in namen: bild(l, W / f'druck/{l}/{n}.pdf', n, (.138, .154, .878, .932), 420)
    bild(l, W / f'druck/{l}/dorf.pdf', 'dorf', (.1, .03, .905, .915), 860)
print('fertig: 10 Einzelbilder und 11 kleine Bilder je Sprache')
