#!/usr/bin/env python3
"""Teilt die Sammel-PDFs in einzelne Ausmalbilder (druck/<sprache>/<name>.pdf).
Nach bau/druck.py laufen lassen. Braucht pypdf."""
import pathlib
from pypdf import PdfReader, PdfWriter
W = pathlib.Path(__file__).resolve().parent.parent
from einzeln_namen import SEITEN
for l in ('de', 'en', 'es'):
    for pdf, namen in SEITEN.items():
        q = PdfReader(W / f'druck/{l}/{pdf}.pdf'); assert len(q.pages) == len(namen), (l, pdf)
        for n, s in zip(namen, q.pages):
            a = PdfWriter(); a.add_page(s); a.compress_identical_objects(remove_unreferenced=True); a.write(W / f'druck/{l}/{n}.pdf')
print('fertig: 10 Einzelbilder je Sprache. Die kleinen Bilder der Bilderwand macht bau/malbilder.py')
