#!/usr/bin/env python3
"""Schlaubergen-Logo (ChatGPT, Entscheidung Marco 29.12.2026) für die Homepage: img/<sprache>/logo-schlaubergen.webp in Farbe und bau/druck/dorf.png zum Ausmalen.
Aufruf: python3 bau/logobild.py <logo_farbe.png> <logo_ausmalen.png>   In Englisch und Spanisch deckt ein Schild den deutschen Untertitel ab."""
import sys, pathlib, base64, io
from PIL import Image
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parent.parent; U = W.as_uri()
U2 = {'de': '', 'en': 'Preschool &amp; More', 'es': 'Infantil y más'}
def schild(l, malen=False):
    if not U2[l]: return ''
    f = ('#fff', '#111', '#fff', 4) if malen else ('#fff', '#123F7C', '#E8650E', 5)
    return f'<rect x="402" y="1000" width="592" height="74" rx="37" fill="{f[0]}" stroke="{f[1]}" stroke-width="{f[3]}"/><text x="698" y="1054" text-anchor="middle" style="font:800 52px B" fill="{f[2]}"' + (' stroke="#111" stroke-width="5" paint-order="stroke" stroke-linejoin="round"' if malen else '') + f'>{U2[l]}</text>'
if __name__ == '__main__':
    farbe, mal = sys.argv[1:3]
    # außerhalb des Rahmens durchsichtig machen: abgerundetes Rechteck
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': 1424, 'height': 1105})
        d = 'data:image/png;base64,' + base64.b64encode(pathlib.Path(farbe).read_bytes()).decode()
        for l in U2:
            z = W / 'bau' / '_logo.html'
            z.write_text(f'<!doctype html><meta charset=utf-8><style>@font-face{{font-family:B;src:url({U}/schrift/baloo-2.woff2);font-weight:400 800}}body{{margin:0;background:transparent}}</style><svg width="1424" height="1105"><clipPath id="r"><rect x="23" y="21" width="1379" height="1070" rx="66"/></clipPath><image href="{d}" width="1424" height="1105" clip-path="url(#r)"/>{schild(l)}</svg>')
            g.goto(z.as_uri()); g.evaluate('document.fonts.load("800 40px B")'); g.wait_for_timeout(400)
            i = Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA'); z.unlink()
            i = i.crop((23, 21, 1402, 1091)).resize((1080, 838), Image.LANCZOS); i.save(W / f'img/{l}/logo-schlaubergen.webp', quality=82, method=6)
        b.close()
    m = Image.open(mal).convert('L').crop((22, 18, 1410, 1093)); m = m.resize((m.width * 2, m.height * 2), Image.LANCZOS)
    m.point(lambda v: 0 if v < 95 else 255 if v > 175 else int((v - 95) * 255 / 80)).quantize(16).save(W / 'bau/druck/dorf.png', optimize=True); print(m.size)
