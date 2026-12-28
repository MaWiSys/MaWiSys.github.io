#!/usr/bin/env python3
"""Erzeugt das Vorschaubild zum Teilen (1200x630) je Sprache. Braucht Playwright und Pillow."""
import pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
W=pathlib.Path(__file__).resolve().parent.parent; U=W.as_uri()
T={'de':('LERNSPIELE','Spielen, das <em>fürs Leben</em> etwas bringt.','Für Kinder von 4 bis 8 Jahren.<br>Ohne Werbung, ohne Datensammeln.'),
   'en':('LEARNING GAMES','Play that gives them something <em>for life</em>.','For children aged 4 to 8.<br>No ads, no data collection.'),
   'es':('JUEGOS','Jugar con algo que sirve <em>para la vida</em>.','Para niños de 4 a 8 años.<br>Sin anuncios, sin recopilar datos.')}
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1200,'height':630})
    for l,(k,h,t) in T.items():
        z=W/'bau'/'_vorschau.html'; z.write_text(f'''<meta charset=utf-8><style>@font-face{{font-family:B;src:url({U}/schrift/baloo-2.woff2);font-weight:400 800}}@font-face{{font-family:N;src:url({U}/schrift/nunito.woff2);font-weight:200 1000}}
body{{margin:0;width:1200px;height:630px;background:#F2F9FF;overflow:hidden;position:relative;color:#12325B;font-family:N}}.a{{position:absolute}}em{{font-style:normal;color:#0A74C9}}.s{{border-radius:26px;box-shadow:0 18px 40px rgba(18,50,91,.28);object-fit:cover}}</style>
<div class=a style="right:-40px;top:40px;width:560px;height:560px;border-radius:60px;background:#C4E5FF"></div><div class=a style="right:-30px;top:-40px;width:280px;height:280px;border-radius:50%;background:#FFE27A"></div><div class=a style="right:480px;top:430px;width:90px;height:90px;border-radius:50%;background:#FFCF33"></div>
<img class="a s" src="{U}/img/ausritt.webp" style="right:282px;top:62px;width:262px;height:458px;transform:rotate(-5deg)"><img class="a s" src="{U}/img/{l}/sb-geld.webp" style="right:35px;top:85px;width:235px;transform:rotate(4deg)">
<div class=a style="left:64px;top:56px;display:flex;align-items:center;gap:18px"><span style="width:84px;height:84px;border-radius:24px;background:#12325B;display:flex;align-items:center;justify-content:center"><img src="{U}/img/logo.webp" width=60></span><span style="line-height:1"><b style="font:800 46px/1 B">MaWiSys</b><br><b style="color:#0B66B5;font-weight:800;font-size:18px;letter-spacing:.2em">{k}</b></span></div>
<div class=a style="left:64px;top:198px;width:570px;font:800 {72 if l=='de' else 62}px/1.03 B;letter-spacing:-.02em">{h}</div><div class=a style="left:64px;top:478px;width:530px;font-size:27px;line-height:1.35;font-weight:700;color:#35496A">{t}</div>''')
        g.goto(z.as_uri()); g.wait_for_timeout(500); g.screenshot(path='/tmp/_v.png'); z.unlink(); Image.open('/tmp/_v.png').convert('RGB').save(W/'img'/l/'vorschau.jpg',quality=88)
    b.close()
