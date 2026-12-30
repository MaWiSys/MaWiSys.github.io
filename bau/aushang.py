#!/usr/bin/env python3
"""Aushang für Augsburg (A4, Farbe, mit Abreißzetteln). Aufruf: python3 bau/aushang.py <Zielordner>   Die Aushänge liegen nicht auf der Homepage."""
import pathlib, sys, subprocess
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parent.parent; U = W.as_uri(); Z = pathlib.Path(sys.argv[1]); Z.mkdir(parents=True, exist_ok=True)
CSS = f'''@font-face{{font-family:B;src:url({U}/schrift/baloo-2.woff2);font-weight:400 800}}@font-face{{font-family:N;src:url({U}/schrift/nunito.woff2);font-weight:200 1000}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:N;color:#12325B;width:210mm;height:297mm;position:relative;overflow:hidden;background:#fff}}
.oben{{height:158mm;background:#FFE58A;padding:13mm 14mm 0;position:relative;overflow:hidden}}
h1{{font:800 49pt/.98 B;letter-spacing:-.5pt}}.lauf{{font:700 17pt/1.3 N;margin-top:3.500mm;max-width:178mm}}
.blatt{{position:absolute;background:#fff;border-radius:2mm;box-shadow:0 1.500mm 5mm #12325b40;padding:3mm;width:52mm}}.blatt img{{width:100%;display:block}}
.qr{{position:absolute;right:14mm;top:72mm;width:60mm;background:#fff;border-radius:7mm;padding:3mm 3mm 4.500mm;text-align:center;box-shadow:0 1.500mm 5mm #12325b33}}.qr img{{width:54mm;display:block}}.qr b{{font:800 16pt/1.1 B;display:block}}.qr span{{font:700 11pt/1.25 N;display:block;margin-top:1mm}}
.unten{{padding:7mm 14mm 0}}h2{{font:800 21pt/1.1 B}}.spiele{{display:grid;grid-template-columns:1fr 1fr;gap:7mm;margin-top:4mm}}.sp{{display:flex;gap:4mm;align-items:center}}.sp>img{{width:29mm;height:29mm;border-radius:6.500mm;flex:none}}.sp b{{font:800 15pt/1.08 B;display:block}}.sp p{{font:600 11.500pt/1.28 N;margin-top:1mm}}.sp i{{font:800 10.500pt/1.2 N;display:block;margin-top:1mm;color:#0B6BB5}}
.streifen{{display:flex;justify-content:space-between;margin-top:5mm;background:#E3F2FD;border-radius:5mm;padding:3mm 6mm;font:800 14pt/1.2 B}}.wer{{font:600 10.500pt/1.3 N;margin-top:3mm}}
.ab{{position:absolute;left:0;right:0;bottom:0;height:57mm;border-top:.8pt dashed #7b8ba0;display:grid;grid-template-columns:repeat(8,1fr)}}.ab div{{border-right:.8pt dashed #7b8ba0;display:flex;flex-direction:column;align-items:center;padding-top:2mm}}.ab div:last-child{{border:0}}.ab img{{width:21mm;height:21mm}}.ab span{{writing-mode:vertical-rl;transform:rotate(180deg);font:800 9pt/1.15 N;height:26mm;text-align:center;white-space:nowrap}}.ab span b{{font:800 10pt/1.15 B}}'''
SP = lambda b, n, x, g: f'<div class="sp"><img src="{U}/img/{b}.webp"><div><b>{n}</b><p>{x}</p><i>{g}</i></div></div>'
PF = SP('ic-pferdehof', 'Pferdehof Sonnenalm', 'Füttern, striegeln, Hufe pflegen: lernen, was ein Pferd jeden Tag braucht.', 'iPhone, iPad und Android')
SB = SP('ic-schlaubergen', 'Schlaubergen', 'Zählen, rechnen, Uhr lesen, mit Geld umgehen: ein Dorf voller Lernspiele.', 'iPhone und iPad')
def blatt(l, t, w, bild, breite=52): return f'<div class="blatt" style="left:{l}mm;top:{t}mm;width:{breite}mm;transform:rotate({w}deg)"><img src="{bild}"></div>'
def aushang(kopf, satz, blaetter, spiele, zettel):
    ab = f'<div><img src="{U}/img/qr/ausdrucken.svg"><span><b>{zettel}</b><br>mawisys.github.io</span></div>' * 8
    return f'''<!doctype html><html lang="de"><meta charset="utf-8"><title>Aushang MaWiSys</title><style>{CSS}</style>
<div class="oben"><h1>{kopf}</h1><p class="lauf">{satz}</p>{blaetter}<div class="qr"><img src="{U}/img/qr/ausdrucken.svg"><b>Hier gratis holen</b><span>Handykamera auf den Code halten oder<br>mawisys.github.io eintippen</span></div></div>
<div class="unten"><h2>Dazu gibt es Lernspiele für Kinder von 4 bis 8 Jahren</h2><div class="spiele">{spiele}</div>
<div class="streifen"><span>Kostenlos testen</span><span>Ohne Werbung</span><span>Ohne Abo</span></div>
<p class="wer">Mehr Inhalte gibt es mit einem einmaligen Kauf im Elternbereich. Gemacht von Marco Winsauer (MaWiSys) aus Augsburg. Fragen: mawisys.games@gmail.com</p></div>
<div class="ab">{ab}</div>'''
D = U + '/bau/druck/'
A = {'Aushang_Familien': aushang('Gratis für Kinder:<br>malen und basteln', 'Ausmalbilder, Rechenblätter und eine Uhr zum Basteln. Einfach zu Hause ausdrucken, ohne Anmeldung.',
        blatt(10, 80, -7, D + 'hella_2.png', 47) + blatt(80, 82, 6, U + '/img/de/druck-uhr.webp', 47) + blatt(44, 74, -1, D + 'ida_1.png', 48), PF + SB, 'Gratis für Kinder'),
     'Aushang_Reitstall': aushang('Gratis-Ausmalbilder<br>für Pferdefans', 'Hella und Fernanda warten auf eure Farben. Einfach zu Hause ausdrucken, ohne Anmeldung.',
        blatt(10, 80, -7, D + 'hella_1.png', 47) + blatt(80, 82, 6, D + 'fernanda_3.png', 47) + blatt(44, 74, -1, D + 'hella_2.png', 48), PF + SB, 'Pferde ausmalen')}
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page()
    for n, h in A.items():
        d = W / 'bau' / '_aushang.html'; d.write_text(h); g.goto(d.as_uri()); g.wait_for_timeout(400)
        print(n, g.evaluate("()=>({frei:document.querySelector('.ab').getBoundingClientRect().top-document.querySelector('.wer').getBoundingClientRect().bottom})"))
        g.pdf(path=str(Z / f'{n}.pdf'), prefer_css_page_size=True, print_background=True); d.unlink()
        subprocess.run(['pdftoppm', '-r', '90', '-png', '-singlefile', str(Z / f'{n}.pdf'), f'/tmp/{n}'], check=True)
    b.close()
