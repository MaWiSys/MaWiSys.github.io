#!/usr/bin/env python3
"""Macht aus den Ausmalbildern durchsichtige Linienbilder für malen.html: img/<sprache>/linie-<name>.webp (schwarze Linien, Rest durchsichtig),
und die kleinen Bilder der Bilderwand: img/<sprache>/mal-<name>.webp (immer das ganze Bild, nichts abgeschnitten).
Aufruf: python3 bau/malbilder.py   Braucht Playwright und Pillow, vorher bau/druck.py."""
import io, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from druck import W, L, CSS, ausmalen, tiermalen, dorf
from einzeln_namen import SEITEN
from luecken import schliessen
from playwright.sync_api import sync_playwright
from PIL import Image, ImageOps
B, H = 1200, 1800   # hochkant; das Dorf quer 1800 breit
with sync_playwright() as p:
    b = p.chromium.launch()
    for l in L:
        for f, namen in ((ausmalen, SEITEN['ausmalbilder']), (tiermalen, SEITEN['tiere']), (dorf, ('dorf',))):
            br, ho = (1800, 1394) if f is dorf else (B, H)
            g = b.new_page(viewport={'width': br, 'height': ho})
            d = W / 'bau' / '_mal.html'; d.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{f(l)}'); g.goto(d.as_uri()); g.wait_for_timeout(300)
            # nur das Bild samt Schriftzug zeigen, ohne Rahmen und Blatt
            g.evaluate("([b,h])=>{const k=[...document.querySelectorAll('.mal>div>div')];document.body.replaceChildren(...k);k.forEach(e=>e.style.cssText=`position:relative;width:${b}px;height:${h}px;overflow:hidden`)}", [br, ho])
            for i, n in enumerate(namen):
                a = Image.open(io.BytesIO(g.locator('body>div').nth(i).screenshot())).convert('L'); assert a.size == (br, ho), a.size
                x = Image.new('RGBA', a.size, (17, 17, 17, 0)); x.putalpha(ImageOps.invert(a).point(lambda v: 0 if v < 16 else v))
                x = schliessen(x, n)   # offene Stellen für den Farbeimer schließen
                z = W / f'img/{l}/linie-{n}.webp'; x.save(z, lossless=True, method=6)
                kl = (1200, 929) if f is dorf else (560, 840); a.resize(kl, Image.LANCZOS).save(W / f'img/{l}/mal-{n}.webp', quality=85, method=6); print(l, n, z.stat().st_size // 1024, 'KB')
            d.unlink(); g.close()
    b.close()
