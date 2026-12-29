#!/usr/bin/env python3
"""Erzeugt das Vorschaubild zum Teilen (1200x630) je Sprache und je Seite. Danach bauen.py laufen lassen. Braucht Playwright und Pillow."""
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
    import sys; sys.path.insert(0, str(W/'bau'))
    from bauen import GR, PF, SB, I
    E={'pferdehof':(PF,('Verantwortung für ein Tier übernehmen.<br>4 bis 8 Jahre, ohne Werbung.','Taking responsibility for an animal.<br>Ages 4 to 8, no ads.','Hacerse responsable de un animal.<br>De 4 a 8 años, sin anuncios.'),'ic-pferdehof',('pf-pflege','pf-volti'),0),
       'schlaubergen':(('Schlaubergen',)*3,('Rechnen, Uhr, Geld und mehr.<br>4 bis 8 Jahre, ohne Werbung.','Maths, telling the time, money and more.<br>Ages 4 to 8, no ads.','Mates, la hora, el dinero y más.<br>De 4 a 8 años, sin anuncios.'),'ic-schlaubergen',('sb-dorf','sb-uhr'),0),
       'ausdrucken':(('Zum Ausdrucken','Printables','Para imprimir'),('Pferde ausmalen, Pflege-Plan, Rechnen bis 20.<br>Gratis, ohne Anmeldung.','Horses to colour, care plan, maths up to 20.<br>Free, no sign-up.','Caballos para colorear, plan de cuidados, cuentas.<br>Gratis, sin registro.'),'',('druck-ausmalbilder','druck-rechenblatt'),0),
       'neuigkeiten':(('Neuigkeiten','News','Novedades'),('Was in den letzten Updates dazugekommen ist.','What the latest updates brought.','Lo que han traído las últimas actualizaciones.'),'',('pf-hof','sb-dorf'),0)}
    for k,g0 in GR.items(): E[g0['datei']]=(g0['name'],g0['fuer'],'ic-'+g0['datei'],(k+'-1',) if g0['quer'] else (k+'-1',k+'-2'),1)
    for n,(ti,un,ic,bi,dunkel) in E.items():
        for l in T:
            i=I[l]; z=W/'bau'/'_vorschau.html'; q=len(bi)==1
            bs=f'<img class="a s" src="{U}/img/{l}/{bi[0]}.webp" style="right:44px;top:120px;width:540px">' if q else f'<img class="a s" src="{U}/img/{l}/{bi[0]}.webp" style="right:{270 if dunkel else 300}px;top:{105 if dunkel else 70}px;height:{400 if dunkel else 470}px;transform:rotate(-4deg)"><img class="a s" src="{U}/img/{l}/{bi[1]}.webp" style="right:44px;top:{135 if dunkel else 105}px;height:{400 if dunkel else 470}px;transform:rotate(4deg)">'
            z.write_text(f'''<meta charset=utf-8><style>@font-face{{font-family:B;src:url({U}/schrift/baloo-2.woff2);font-weight:400 800}}@font-face{{font-family:N;src:url({U}/schrift/nunito.woff2);font-weight:200 1000}}
body{{margin:0;width:1200px;height:630px;background:{'#12325B' if dunkel else '#F2F9FF'};overflow:hidden;position:relative;color:{'#fff' if dunkel else '#12325B'};font-family:N}}.a{{position:absolute}}.s{{border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.3)}}</style>
<div class=a style="right:-60px;top:30px;width:600px;height:580px;border-radius:70px;background:{'#1D4576' if dunkel else '#C4E5FF'}"></div><div class=a style="right:-50px;top:-60px;width:240px;height:240px;border-radius:50%;background:#FFCF33"></div>{bs}
<div class=a style="left:64px;top:52px;display:flex;align-items:center;gap:16px"><span style="width:66px;height:66px;border-radius:19px;background:{'#1D4576' if dunkel else '#12325B'};display:flex;align-items:center;justify-content:center"><img src="{U}/img/logo.webp" width=48></span><b style="font:800 36px/1 B">MaWiSys</b></div>
<div class=a style="left:64px;top:165px;width:500px">{f'<img src="{U}/img/{ic}.webp" style="width:104px;border-radius:24px;display:block;margin-bottom:22px">' if ic else '<div style="height:60px"></div>'}<div style="font:800 {62 if max(map(len,ti[i].split()))<11 else 50}px/1.03 B;letter-spacing:-.02em">{ti[i]}</div><div style="margin-top:20px;font-size:26px;line-height:1.35;font-weight:700;color:{'#D9E8FF' if dunkel else '#35496A'}">{un[i]}</div></div>''')
            g.goto(z.as_uri()); g.wait_for_timeout(250); g.screenshot(path='/tmp/_v.png'); z.unlink(); Image.open('/tmp/_v.png').convert('RGB').save(W/'img'/l/f'vorschau-{n}.jpg',quality=85)
    b.close()
