#!/usr/bin/env python3
"""Holt die Store-Bilder der vier Spiele für Große aus den Nachbar-Repositories und verkleinert sie nach img/<sprache>/."""
import pathlib
from PIL import Image
W = pathlib.Path(__file__).resolve().parent.parent
B = {'kw': ('kawumm', ['ipad/01_sprengen', 'handy/02_boss', 'ipad/03_welten', 'handy/04_bonus', 'handy/05_karte']),
     'bo': ('boxbert', ['ipad/02_hafen', 'handy/01_lager', 'ipad/05_golf', 'handy/08_story', 'ipad/07_editor']),
     'go': ('golemball', ['ipad/02_endgegner', 'handy/01_spielen', 'handy/03_welten', 'ipad/04_bonus', 'handy/05_duell']),
     'ga': ('gassenfaeuste', ['ipad/01_kampf', 'handy/03_stadion', 'ipad/04_zweispieler', 'handy/05_ubahn', 'handy/06_titel'])}
for k, (r, b) in B.items():
    for l in ('de', 'en', 'es'):
        for n, x in enumerate(b, 1):
            o, f = x.split('/'); i = Image.open(W.parent / r / 'store/screenshots' / o / (('' if l == 'de' else l + '_') + f + '.jpg')).convert('RGB')
            i.thumbnail((1000, 760) if i.width > i.height else (900, 1000), Image.LANCZOS); i.save(W / f'img/{l}/{k}-{n}.webp', quality=80, method=6)
