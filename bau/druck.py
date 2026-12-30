#!/usr/bin/env python3
"""Erzeugt die Druckvorlagen (PDF, A4, schwarz-weiß) in drei Sprachen: druck/<sprache>/*.pdf und die Bildchen dazu.
Aufruf: python3 bau/druck.py   Braucht Playwright, Pillow und pdftoppm. Bilder: bau/druck/ (Herkunft in docs/LIZENZEN.md)."""
import pathlib, random, subprocess, os
from playwright.sync_api import sync_playwright
from PIL import Image
W = pathlib.Path(__file__).resolve().parent.parent; U = W.as_uri(); L = ('de', 'en', 'es')
PF = ('Pferdehof Sonnenalm', 'Sunny Meadow Stables', 'Establos Prado del Sol')

CSS = f'''@font-face{{font-family:B;src:url({U}/schrift/baloo-2.woff2);font-weight:400 800}}@font-face{{font-family:N;src:url({U}/schrift/nunito.woff2);font-weight:200 1000}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:N;color:#111;font-size:12.5pt;line-height:1.35}}
.s{{width:210mm;height:297mm;padding:13mm 14mm 11mm;position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}}.s:last-child{{page-break-after:auto}}
h1{{font:800 27pt/1.05 B;margin:0}}h2{{font:800 15pt/1.1 B;margin:0 0 2mm}}p{{margin:0}}.un{{font-size:12pt;margin-top:1.5mm}}
.name{{margin-top:4mm;font-weight:700;display:flex;gap:8mm}}.name span{{flex:1;border-bottom:1.4pt solid #111;padding-bottom:1mm}}.name span+span{{flex:0 0 55mm}}
.fuss{{margin-top:auto;padding-top:3mm;border-top:.8pt solid #999;font-size:9.5pt;color:#444;display:flex;justify-content:space-between}}
table{{border-collapse:collapse;width:100%;margin-top:5mm}}td,th{{border:1.1pt solid #111;padding:1.6mm 2mm;text-align:center}}th{{font:800 12pt B}}td.t{{text-align:left}}
.z{{display:flex;gap:3mm;align-items:center;min-height:17.8mm}}.z img{{width:15mm;height:15mm;object-fit:contain;flex:none}}.z b{{display:block;font-size:12.5pt;line-height:1.15}}.z small{{font-size:10pt;line-height:1.2;display:block;color:#222}}
.k{{display:inline-block;width:8mm;height:8mm;border:1.3pt solid #111;border-radius:2mm}}
.zw{{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-top:5mm}}.f{{border:1.4pt solid #111;border-radius:5mm;padding:4mm 5mm}}.f ul{{margin:0;padding-left:5mm}}.f li{{margin-top:1mm}}
.mal{{flex:1;position:relative;margin-top:4mm}}.mal svg{{position:absolute;inset:0;width:100%;height:100%}}
.a{{border:1.4pt solid #111;border-radius:5mm;padding:3mm 5mm;margin-top:3.6mm;position:relative}}.nr{{display:inline-grid;place-items:center;width:7.5mm;height:7.5mm;border-radius:50%;background:#111;color:#fff;font:800 12pt/1 B;margin-right:2.5mm}}
.g{{display:grid;gap:2.2mm 8mm;margin-top:2mm;white-space:nowrap;font:700 17pt/1.25 B}}.g i{{font-style:normal;display:inline-block;width:13mm;height:9.5mm;border:1.3pt solid #111;border-radius:2mm;vertical-align:middle;text-align:center;font-weight:800;line-height:9mm}}
.tier{{position:absolute;right:14mm;top:9mm;height:33mm;filter:none}}.loes i{{background:#eee}}'''

def seite(l, titel, unter, inhalt, spiel, kopf=''):
    t = ('Kostenlos zum Ausdrucken und Weitergeben. mawisys.github.io', 'Free to print and share. mawisys.github.io', 'Gratis para imprimir y compartir. mawisys.github.io')[L.index(l)]
    return f'<div class="s">{kopf}<h1>{titel}</h1><p class="un">{unter}</p>{inhalt}<div class="fuss"><span>{spiel} · MaWiSys</span><span>{t}</span></div></div>'

def schrift(text, x, y, gr, breit, art='DejaVu Serif', strich=8):
    """Schrift zum Ausmalen: weiße Buchstaben mit schwarzem Umriss, Maße in Bildpunkten des Bildes (1638 x 2457)."""
    return f'<text x="{x}" y="{y}" text-anchor="middle" textLength="{breit}" lengthAdjust="spacingAndGlyphs" style="font:800 {gr}px {art};paint-order:stroke" fill="#fff" stroke="#111" stroke-width="{strich*2}" stroke-linejoin="round">{text}</text>'
def malseite(l, bild, name, satz, spiel, dazu=''):
    """Eine Ausmalseite: Das gezeichnete Bild (2:3) füllt das Blatt."""
    t = lambda *a: a[L.index(l)]
    return seite(l, name, satz, f'<p class="name"><span>{t("Gemalt von", "Coloured by", "Pintado por")}:</span><span>{t("Alter", "Age", "Edad")}:</span></p><div class="mal"><div style="position:absolute;inset:0 0 4mm;display:flex;justify-content:center"><div style="position:relative;height:100%;aspect-ratio:2/3;border:1.400pt solid #111;border-radius:5mm;overflow:hidden"><img src="{U}/bau/druck/{bild}.png" style="width:100%;height:100%;display:block"><svg viewBox="0 0 1638 2457" style="position:absolute;inset:0;width:100%;height:100%">{dazu}</svg></div></div></div>', spiel)
def ausmalen(l):
    t = lambda *a: a[L.index(l)]
    he = t('Hella, der Haflinger', 'Hella the Haflinger', 'Hella, la haflinger'); fe = t('Fernanda, die Friesin', 'Fernanda the Friesian', 'Fernanda, la frisona')
    logo = schrift(t(*PF), 819, 200, 150, 1480)   # Schriftzug des Spiels im Himmel, wo Platz ist
    return ''.join(malseite(l, b, n, x, t(*PF), logo if b in ('hella_2', 'fernanda_2') else '') for b, n, x in (
        ('hella_1', he, t('Hella steht auf unserem Hof.', 'Hella is standing in our yard.', 'Hella está en nuestro patio.')),
        ('hella_2', he, t('Hella galoppiert über die Koppel.', 'Hella is cantering across the paddock.', 'Hella galopa por el prado.')),
        ('hella_3', he, t('Ein Bild von Hella zum Aufhängen.', 'A picture of Hella to hang on the wall.', 'Un retrato de Hella para colgar.')),
        ('fernanda_1', fe, t('Fernanda in ihrer Box. Male sie, wie du magst!', 'Fernanda in her box. Colour her any way you like!', 'Fernanda en su cuadra. ¡Píntala como quieras!')),
        ('fernanda_2', fe, t('Fernanda trabt über den Springplatz.', 'Fernanda is trotting across the jumping field.', 'Fernanda trota por la pista de saltos.')),
        ('fernanda_3', fe, t('Ein Bild von Fernanda zum Aufhängen.', 'A picture of Fernanda to hang on the wall.', 'Un retrato de Fernanda para colgar.'))))

# ---- Rechenblätter
def _breze():
    """Bayerische Breze: dicker Bauch mit Riss, dünne verschlungene Ärmchen, Salz."""
    ring = 'M12 8.500C6 9.500 3.500 14 4 20C5 33 16 45 32 45C48 45 59 33 60 20C60.500 14 58 9.500 52 8.500'
    bauch = 'M13 36.500C21 45 43 45 51 36.500'
    arme = (('M54 9.200L52 8.500C44 6.500 37 11 32.500 18C28 25 22 29 18.500 37', 18.5, 37), ('M10 9.200L12 8.500C20 6.500 27 11 31.500 18C36 25 42 29 45.500 37', 45.5, 37))
    arm = lambda d, x, y: f'<path d="{d}" stroke="#111" stroke-width="8.300"/><circle cx="{x}" cy="{y}" r="4.150" fill="#111"/><path d="{d}" stroke="#fff" stroke-width="5.500"/><circle cx="{x}" cy="{y}" r="2.750" fill="#fff"/>'
    salz = ''.join(f'<circle cx="{x}" cy="{y}" r="1" fill="#111"/>' for x, y in ((4.5, 23), (59.5, 23), (12, 36), (52, 36), (26, 39.300), (38, 39.300), (43, 8.6), (21, 8.6)))
    return ('<svg viewBox="-1 0 66 54" style="width:10.200mm;height:8.500mm;margin:.3mm .2mm"><g fill="none" stroke-linejoin="round">'
            f'<path d="{ring}" stroke="#111" stroke-width="8.300"/><path d="{bauch}" stroke="#111" stroke-width="15" stroke-linecap="round"/><path d="{ring}" stroke="#fff" stroke-width="5.500"/><path d="{bauch}" stroke="#fff" stroke-width="12.200" stroke-linecap="round"/>'
            + ''.join(arm(*a) for a in arme) + '<path d="M23 45.300Q32 41.800 41 45.300Q32 48.600 23 45.300z" fill="#fff" stroke="#111" stroke-width="1.200"/>' + salz + '</g></svg>')
BREZE = _breze()
SEMMEL = '<svg viewBox="0 0 60 48" style="width:9.500mm;height:7.700mm;margin:.3mm .4mm"><path d="M5 30C5 14 18 6 30 6s25 8 25 24c0 9-8 12-25 12S5 39 5 30z" fill="#fff" stroke="#111" stroke-width="3.500"/><path d="M18 14q6 8 0 18M30 11q6 10 0 20M42 14q6 8 0 18" fill="none" stroke="#111" stroke-width="3"/></svg>'
def muenze(e): return f'<span style="display:inline-grid;place-items:center;width:{11 if e==1 else 12.500}mm;height:{11 if e==1 else 12.500}mm;border:1.500pt solid #111;outline:1pt solid #111;outline-offset:-2.200mm;border-radius:50%;font:800 12pt/1 B;margin-right:1mm">{e}&nbsp;€</span>'
def schein(e): return f'<span style="display:inline-grid;place-items:center;width:20mm;height:11.500mm;border:1.500pt solid #111;border-radius:1.500mm;font:800 14pt/1 B;margin-right:1.500mm">{e} €</span>'
def rechnen(l):
    t = lambda *a: a[L.index(l)]; out = []
    for loes in (0, 1):
        r = random.Random(7)
        K = lambda v: f'<i>{v if loes else ""}</i>'
        kasten = lambda n, s, i: f'<div class="a"><h2><span class="nr">{n}</span>{s}</h2>{i}</div>'
        tier = lambda n: f'<img class="tier" src="{U}/bau/druck/{n}.png">'
        nm = '' if loes else f'<p class="name" style="margin-right:38mm"><span>{t("Name", "Name", "Nombre")}:</span></p>'
        zus = ' – ' + t('Lösungen', 'Answers', 'Soluciones') if loes else ''
        # Stufe 1
        z = [4, 7, 9]; b = [BREZE, SEMMEL, BREZE]
        a1 = '<div class="g" style="grid-template-columns:1fr 1fr 1fr;gap:4mm">' + ''.join(f'<div><div style="min-height:17mm;line-height:0;white-space:normal">{x*n}</div>{K(n)}</div>' for x, n in zip(b, z)) + '</div>'
        p = [(2, 1), (3, 2), (4, 4), (5, 3), (6, 2), (7, 3), (1, 8), (5, 5)]
        a2 = '<div class="g" style="grid-template-columns:repeat(4,1fr)">' + ''.join(f'<div>{x} + {y} = {K(x+y)}</div>' for x, y in p) + '</div>'
        m = [(4, 1), (5, 2), (6, 3), (8, 4), (9, 2), (10, 5), (7, 7), (10, 1)]
        a3 = '<div class="g" style="grid-template-columns:repeat(4,1fr)">' + ''.join(f'<div>{x} − {y} = {K(x-y)}</div>' for x, y in m) + '</div>'
        def reihe(anf, s, weg): return '<div>' + ' '.join(K(anf+s*k) if k in weg else f'<span style="display:inline-block;width:13mm;text-align:center">{anf+s*k}</span>' for k in range(8)) + '</div>'
        a4 = '<div class="g">' + reihe(1, 1, (2, 5)) + reihe(3, 1, (1, 4, 6)) + reihe(10, -1, (2, 3, 6)) + '</div>'
        v = [(3, 5), (8, 6), (10, 9), (4, 7)]
        a5 = '<div class="g" style="grid-template-columns:repeat(4,1fr)">' + ''.join(f'<div>{x} {K("&lt;" if x<y else "&gt;")} {y}</div>' for x, y in v) + '</div>'
        out.append(seite(l, t('Rechnen mit Ida', 'Maths with Ida', 'Cuentas con Ida') + zus, t('Stufe 1: zählen und rechnen bis 10', 'Level 1: counting and sums up to 10', 'Nivel 1: contar y calcular hasta 10'), nm +
            kasten(1, t('Wie viele sind es?', 'How many are there?', '¿Cuántos hay?'), a1) + kasten(2, t('Zusammenzählen', 'Adding', 'Sumar'), a2) + kasten(3, t('Abziehen', 'Taking away', 'Restar'), a3) + kasten(4, t('Welche Zahlen fehlen?', 'Which numbers are missing?', '¿Qué números faltan?'), a4) + kasten(5, t('Größer oder kleiner? Setze &gt; oder &lt; ein.', 'Greater or less? Write &gt; or &lt;.', '¿Mayor o menor? Escribe &gt; o &lt;.'), a5), 'Schlaubergen', tier('ida')))
        # Stufe 2
        p = [(8, 5), (9, 4), (7, 6), (12, 7), (6, 9), (11, 8), (14, 6), (13, 5)]
        m = [(13, 5), (15, 7), (12, 9), (18, 6), (11, 4), (20, 8), (16, 9), (17, 3)]
        e = [(8, 15), (12, 20), (9, 14), (6, 13)]
        b1 = '<div class="g" style="grid-template-columns:repeat(4,1fr);font-size:16pt">' + ''.join(f'<div>{x} + {y} = {K(x+y)}</div>' for x, y in p) + '</div>'
        b2 = '<div class="g" style="grid-template-columns:repeat(4,1fr);font-size:16pt">' + ''.join(f'<div>{x} − {y} = {K(x-y)}</div>' for x, y in m) + '</div>'
        b3 = '<div class="g" style="grid-template-columns:repeat(4,1fr);font-size:16pt">' + ''.join(f'<div>{x} + {K(s-x)} = {s}</div>' for x, s in e) + '</div>'
        g = [(muenze(2)*2 + muenze(1), 5), (schein(5) + muenze(2) + muenze(1), 8), (schein(10) + muenze(2)*2, 14), (schein(10) + schein(5) + muenze(1)*2, 17)]
        b4 = '<div class="g" style="grid-template-columns:1fr 1fr">' + ''.join(f'<div style="display:flex;align-items:center">{x}&nbsp;= {K(n)}&nbsp;€</div>' for x, n in g) + '</div>'
        txt = [(t('Eine Breze kostet 2 €. Oki kauft 3 Brezen. Wie viel bezahlt er?', 'A pretzel costs €2. Oki buys 3 pretzels. How much does he pay?', 'Un pretzel cuesta 2 €. Oki compra 3 pretzels. ¿Cuánto paga?'), 6), (t('Ein Kuchen kostet 12 €. Lotti gibt Ida 20 €. Wie viel bekommt sie zurück?', 'A cake costs €12. Lotti gives Ida €20. How much change does she get?', 'Una tarta cuesta 12 €. Lotti le da a Ida 20 €. ¿Cuánto le devuelven?'), 8)]
        b5 = ''.join(f'<p style="margin-top:3mm;font-size:13.500pt;font-weight:600;display:flex;justify-content:space-between;align-items:center;gap:4mm"><span>{x}</span><span class="g" style="margin:0;white-space:nowrap;display:inline-block">{K(n)} €</span></p>' for x, n in txt)
        out.append(seite(l, t('Einkaufen mit Wasti', 'Shopping with Wasti', 'De compras con Wasti') + zus, t('Stufe 2: rechnen bis 20 und mit Geld', 'Level 2: sums up to 20 and money', 'Nivel 2: calcular hasta 20 y con dinero'), nm +
            kasten(1, t('Zusammenzählen', 'Adding', 'Sumar'), b1) + kasten(2, t('Abziehen', 'Taking away', 'Restar'), b2) + kasten(3, t('Was fehlt?', 'What is missing?', '¿Qué falta?'), b3) + kasten(4, t('Wie viel Geld ist das?', 'How much money is this?', '¿Cuánto dinero es?'), b4) + kasten(5, t('In der Backstube', 'In the bakery', 'En la panadería'), b5), 'Schlaubergen', tier('wasti')))
    return out[0] + out[1]   # out[2] und out[3] wären die Lösungen, Marco möchte sie nicht dabei haben

def tiermalen(l):
    t = lambda *a: a[L.index(l)]
    schild = {'ida_1': schrift(t('Idas Backstube', 'Ida’s Bakery', 'Panadería de Ida'), 880, 446, 92, 540, 'B', 5), 'wasti_1': schrift(t('Naschstand', 'Sweet Shop', 'Golosinas'), 826, 285, 130, 600, 'B', 6)}
    return ''.join(malseite(l, b, n, x, 'Schlaubergen', schild.get(b, '')) for b, n, x in (
        ('ida_1', 'Ida', t('Ida hat frische Brezen gebacken.', 'Ida has baked fresh pretzels.', 'Ida ha horneado pretzels.')),
        ('ida_2', 'Ida', t('In der Backstube gibt es viel zu tun.', 'There is a lot to do in the bakery.', 'En la panadería hay mucho que hacer.')),
        ('wasti_1', 'Wasti', t('Wasti steht vor seinem Naschstand.', 'Wasti is standing in front of his Sweet Shop.', 'Wasti está delante de su puesto de dulces.')),
        ('wasti_2', 'Wasti', t('Wasti spart sein Taschengeld.', 'Wasti is saving his pocket money.', 'Wasti ahorra su paga.'))))
FIG = ['ida', 'wasti']
def figuren(l):
    t = lambda *a: a[L.index(l)]; o = ''; alle = FIG + [''] * 4
    for s in range(1):
        zellen = ''
        for n in alle[s*6:s*6+6]:
            b = f'<img src="{U}/bau/druck/figur_{n}.jpg" style="max-width:100%;max-height:88mm;display:block">' if n else f'<div style="height:88mm;display:grid;place-items:center;text-align:center;font:800 15pt/1.2 B;color:#888;padding:0 5mm">{t("Male hier dein eigenes Tier!", "Draw your own animal here!", "¡Dibuja aquí tu propio animal!")}</div>'
            zellen += f'<div style="border:1.200pt dashed #555;border-radius:3mm 3mm 0 0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:113mm"><div style="flex:1;display:flex;align-items:flex-end;padding:2mm 2mm 0">{b}</div><div style="width:100%;height:18mm;border-top:1pt dotted #555;display:grid;place-items:center;font:800 15pt/1 B;background:#FFF1B8">{n.capitalize() or "&nbsp;"}</div></div>'
        o += seite(l, t('Figuren zum Ausschneiden', 'Cut-out characters', 'Figuras para recortar'), t('An der gestrichelten Linie ausschneiden, den gelben Fuß nach hinten knicken, aufstellen. Dickes Papier hält am besten.', 'Cut along the dashed line, fold the yellow foot back and stand it up. Thick paper works best.', 'Recorta por la línea discontinua, dobla el pie amarillo hacia atrás y ponlo de pie. Mejor con papel grueso.'),
                   f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm 4mm;margin-top:4mm">{zellen}</div>', 'Schlaubergen')
    return o

# ---- Sparplan (ohne Beträge und Ratschläge, Wunsch Marco 29.12.2026)
def sparplan(l):
    t = lambda *a: a[L.index(l)]; tier = f'<img class="tier" src="{U}/bau/druck/wasti.png">'
    linie = lambda x, w='': f'<span style="{w}">{x}</span>'
    kreis = ''.join(f'<span style="display:grid;place-items:center;width:25mm;height:25mm;border:1.600pt solid #111;outline:.9pt solid #111;outline-offset:-2.600mm;border-radius:50%;font:800 17pt/1 B">{k}</span>' for k in range(1, 13))
    plan = f'''<p class="name" style="margin-right:38mm"><span>{t('Name', 'Name', 'Nombre')}:</span></p>
<div class="f" style="margin-top:7mm;height:124mm;display:flex;flex-direction:column"><h2>{t('Darauf spare ich', 'I am saving for', 'Estoy ahorrando para')}</h2><p style="font-size:11.500pt;color:#444">{t('Male deinen Wunsch in das Feld.', 'Draw your wish in the box.', 'Dibuja tu deseo en el recuadro.')}</p><p class="name" style="margin-top:auto"><span style="flex:0 0 58mm;border:0;white-space:nowrap">{t('Es kostet', 'It costs', 'Cuesta')}: <i style="display:inline-block;width:24mm;border-bottom:1.400pt solid #111">&nbsp;</i> €</span><span style="flex:1;border:0;white-space:nowrap">{t('Ich lege jede Woche zurück', 'I put aside every week', 'Cada semana guardo')}: <i style="display:inline-block;width:20mm;border-bottom:1.400pt solid #111">&nbsp;</i> €</span></p></div>
<div class="f" style="margin-top:6mm"><h2>{t('Zwölf Wochen sparen', 'Twelve weeks of saving', 'Doce semanas ahorrando')}</h2><p style="font-size:11.500pt;color:#444">{t('Male für jede Woche, in der du etwas zurückgelegt hast, eine Münze aus.', 'Colour in one coin for every week you put something aside.', 'Colorea una moneda por cada semana en la que hayas guardado algo.')}</p><div style="display:grid;grid-template-columns:repeat(6,25mm);justify-content:space-between;gap:4mm 0;margin-top:4mm">{kreis}</div></div>'''
    o = seite(l, t('Mein Sparplan mit Wasti', 'My savings plan with Wasti', 'Mi plan de ahorro con Wasti'), t('Für alle, die auf etwas Schönes sparen', 'For everyone saving up for something nice', 'Para quien ahorra para algo bonito'), plan, 'Schlaubergen', tier)
    return o

# ---- Uhr zum Basteln (Zeigerfarben wie im Rathaus im Spiel: kurz rot, lang blau)
def zifferblatt(r, minuten=True, zeit=None, zahl=None):
    """Eine Uhr als SVG-Teil um den Punkt 0/0, Radius r in mm. zeit = (Stunde, Minute) zeichnet die Zeiger ein."""
    from math import sin, cos, radians
    P = lambda w, d: (d * sin(radians(w)), -d * cos(radians(w))); f = r / 80; zahl = zahl or 13 * f
    o = f'<circle r="{r}" fill="#fff" stroke="#111" stroke-width="{1.2*f+.25}"/>'
    aussen = 69 * f if minuten else 76 * f
    if minuten: o += f'<circle r="{aussen}" fill="none" stroke="#111" stroke-width=".35"/>'
    for m in range(60):
        gross = m % 5 == 0
        if not minuten and not gross: continue
        a, b = P(m * 6, aussen), P(m * 6, aussen - (6 if gross else 3) * f)
        o += f'<path d="M{a[0]:.2f} {a[1]:.2f}L{b[0]:.2f} {b[1]:.2f}" stroke="#111" stroke-width="{(1.3 if gross else .5)*f+.1:.2f}"/>'
    txt = lambda x, y, g, s: f'<text x="{x:.2f}" y="{y + g*.35:.2f}" text-anchor="middle" style="font:800 {g:.2f}px B">{s}</text>'
    for h in range(1, 13):
        if minuten: o += txt(*P(h * 30, 74.6 * f), 6.2 * f, h * 5)
        o += txt(*P(h * 30, (54 if minuten else 58) * f), zahl, h)
    if zeit:
        for w, d, b in (((zeit[0] % 12 + zeit[1] / 60) * 30, 25 * f, 7.5 * f), (zeit[1] * 6, 43 * f, 4.5 * f)):
            x, y = P(w, d); o += f'<path d="M0 0L{x:.2f} {y:.2f}" stroke="#111" stroke-width="{b:.2f}" stroke-linecap="round"/>'
    return o + f'<circle r="{(2.2 if minuten else 5)*f:.2f}" fill="{"#fff" if minuten else "#111"}" stroke="#111" stroke-width=".4"/>'
def uhr(l):
    t = lambda *a: a[L.index(l)]
    tiere = ''.join(f'<image href="{U}/bau/druck/{n}.png" x="{x}" y="7" width="22" height="30" preserveAspectRatio="xMidYMax meet"/>' for n, x in (('ida', -26), ('wasti', 4)))
    def zeiger(lang, name):   # liegender Pfeil mit Loch, ab dem Loch gemessen
        return f'<path d="M-7 0a7 7 0 0 1 7-7h{lang-14}v-4.500L{lang} 0l-14 11.500V7H0a7 7 0 0 1-7-7z" fill="#fff" stroke="#111" stroke-width=".9" stroke-linejoin="round"/><circle r="2.200" fill="#fff" stroke="#111" stroke-width=".5"/><text x="{(lang-10)/2+1}" y="2" text-anchor="middle" style="font:700 5.600px B">{name}</text>'
    s = lambda n, x: f'<p style="display:flex;gap:2mm;font-size:11.500pt;line-height:1.25"><b style="font:800 13pt/1.1 B">{n}.</b><span>{x}</span></p>'
    s1 = f"""<svg viewBox="-91 -81.500 182 163" style="width:182mm;height:163mm;margin-top:3mm;flex:none">{zifferblatt(80)}{tiere}<circle r="2.200" fill="#fff" stroke="#111" stroke-width=".5"/></svg>
<svg viewBox="0 0 182 25" style="width:182mm;height:25mm;margin-top:2mm;flex:none"><g transform="translate(18 12.500)">{zeiger(44, t('Stunde', 'hour', 'hora'))}</g><g transform="translate(92 12.500)">{zeiger(66, t('Minuten', 'minutes', 'minutos'))}</g></svg>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.500mm 7mm;margin-top:2.500mm">{s(1, t('Male die Uhr an: den kurzen Zeiger rot, den langen blau.', 'Colour in the clock: short hand red, long hand blue.', 'Colorea el reloj: la aguja corta roja y la larga azul.'))}{s(2, t('Klebe alles auf festes Papier und schneide es aus.', 'Glue everything onto card and cut it out.', 'Pégalo todo en cartulina y recórtalo.'))}{s(3, t('Ein Erwachsener sticht die drei Löcher in die Kreise.', 'Ask a grown-up to make the three holes in the circles.', 'Pide a un adulto que haga los tres agujeros en los círculos.'))}{s(4, t('Stecke die Zeiger mit einer Musterklammer fest. Fertig!', 'Fix the hands with a split pin. Done!', 'Sujeta las agujas con un encuadernador. ¡Listo!'))}</div>
<p style="font-size:9.500pt;color:#444;margin-top:2mm">{t('Achtung: Die Klammer ist ein Kleinteil und gehört nicht in die Hände von Kindern unter 3 Jahren.', 'Warning: the split pin is a small part. Keep it away from children under 3.', 'Atención: el encuadernador es una pieza pequeña. Mantenlo fuera del alcance de menores de 3 años.')}</p>"""
    u = lambda z, unten: f'<div style="text-align:center"><svg viewBox="-24 -24 48 48" style="width:48mm;height:48mm;display:block;margin:0 auto">{zifferblatt(23, False, z, 5.6)}</svg><p style="font:800 15pt/1.2 B;margin-top:1.500mm">{unten}</p></div>'
    leer = f'<span style="display:inline-block;width:12mm;border-bottom:1.300pt solid #111">&nbsp;</span> : <span style="display:inline-block;width:12mm;border-bottom:1.300pt solid #111">&nbsp;</span>{t(" Uhr", "", "")}'
    gitter = lambda x: f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm 4mm;margin-top:1.500mm">{x}</div>'
    voll = lambda h: t(f'{h} Uhr', f'{h} o’clock', f'Las {h}'); halb = lambda h: t(f'halb {h % 12 + 1}', f'half past {h}', f'Las {h} y media')
    kasten = lambda n, h, i: f'<div class="a" style="padding-bottom:2.500mm"><h2><span class="nr">{n}</span>{h}</h2>{i}</div>'
    s2 = f'<p class="name" style="margin-right:38mm"><span>{t("Name", "Name", "Nombre")}:</span></p>' + kasten(1, t('Wie spät ist es?', 'What time is it?', '¿Qué hora es?'), gitter(''.join(u(z, leer) for z in ((3, 0), (7, 0), (10, 0), (4, 30), (8, 30), (1, 30)))))
    s2 += kasten(2, t('Zeichne die Zeiger ein', 'Draw the hands', 'Dibuja las agujas'), gitter(u(None, voll(5)) + u(None, voll(11)) + u(None, halb(6))))
    s2 += f'<p style="margin-top:3mm;font-size:12pt"><b>{t("Tipp:", "Tip:", "Truco:")}</b> {t("Bei halb steht der lange Zeiger auf der 6. Der kurze steht genau zwischen zwei Zahlen.", "At half past, the long hand points to the 6. The short hand is exactly between two numbers.", "En las medias, la aguja larga señala el 6. La corta queda justo entre dos números.")}</p>'
    tier = f'<img class="tier" src="{U}/bau/druck/wasti.png">'
    return seite(l, t('Meine Uhr zum Basteln', 'Make your own clock', 'Mi reloj para recortar'), t('Mit Ida und Wasti die Uhr lernen', 'Learn to tell the time with Ida and Wasti', 'Aprende la hora con Ida y Wasti'), s1, 'Schlaubergen') + seite(l, t('Wie spät ist es?', 'What time is it?', '¿Qué hora es?'), t('Volle und halbe Stunden', 'Full hours and half hours', 'Horas en punto y medias'), s2, 'Schlaubergen', tier)

def dorf(l):
    """Das Logo zum Ausmalen, A4 quer."""
    from logobild import schild
    t = lambda *a: a[L.index(l)]
    x = seite(l, '', '', f'<div class="mal" style="margin:0 0 3mm"><div style="position:absolute;inset:0;display:flex;justify-content:center"><div style="position:relative;height:100%;aspect-ratio:1388/1075"><img src="{U}/bau/druck/dorf.png" style="width:100%;height:100%;display:block"><svg viewBox="22 18 1388 1075" style="position:absolute;inset:0;width:100%;height:100%">{schild(l, True)}</svg></div></div></div>', 'Schlaubergen · ' + t('Bild mit KI erstellt', 'Picture created with AI', 'Imagen creada con IA'))
    return x.replace('<div class="s">', '<style>@page{size:A4 landscape}</style><div class="s" style="width:297mm;height:210mm;padding:7mm 10mm 7mm">').replace('<h1></h1><p class="un"></p>', '')

if __name__ == '__main__':
    for n in ('ida', 'wasti'):   # Tiere in Grautönen
        i = Image.open(W / f'img/tiere/{n}.webp').convert('RGBA'); r = i.convert('L').point(lambda v: int(60 + v * .76)); Image.merge('RGBA', (r, r, r, i.split()[3])).resize((i.width * 2, i.height * 2), Image.LANCZOS).save(W / f'bau/druck/{n}.png')
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page()
        for l in L:
            z = W / 'druck' / l; z.mkdir(parents=True, exist_ok=True)
            for n, f in (('ausmalbilder', ausmalen), ('tiere', tiermalen), ('figuren', figuren), ('rechenblatt', rechnen), ('sparplan', sparplan), ('uhr', uhr), ('dorf', dorf)):
                h = W / 'bau' / '_druck.html'; ti = {'ausmalbilder': 'Ausmalbilder', 'rechenblatt': 'Rechenblatt', 'tiere': 'Ausmalbilder Schlaubergen', 'figuren': 'Figuren zum Ausschneiden', 'sparplan': 'Sparplan', 'uhr': 'Uhr zum Basteln', 'dorf': 'Schlaubergen zum Ausmalen'}[n]
                h.write_text(f'<!doctype html><html lang="{l}"><meta charset="utf-8"><title>MaWiSys {ti}</title><style>{CSS}</style>{f(l)}'); g.goto(h.as_uri()); g.wait_for_timeout(300)
                ue = g.evaluate("()=>[...document.querySelectorAll('.s')].map(s=>{const f=s.querySelector('.fuss').getBoundingClientRect(),r=s.getBoundingClientRect();return Math.round(r.bottom-f.bottom)})")
                if min(ue) < 25: print('ZU VOLL', l, n, ue)
                g.pdf(path=str(z / f'{n}.pdf'), format='A4', landscape=n == 'dorf', print_background=True, prefer_css_page_size=True); h.unlink()
                subprocess.run(['pdftoppm', '-r', '60', '-png', str(z / f'{n}.pdf'), f'/tmp/_{l}_{n}'], check=True)
                s = sorted(x for x in os.listdir('/tmp') if x.startswith(f'_{l}_{n}'))
                Image.open('/tmp/' + s[0]).convert('RGB').save(W / 'img' / l / f'druck-{n}.webp', quality=80, method=6)
                print(l, n, len(s), 'Seiten', (z / f'{n}.pdf').stat().st_size // 1024, 'KB', ue)
        b.close()
