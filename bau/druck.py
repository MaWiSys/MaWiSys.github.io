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

def pflegeplan(l):
    t = lambda *a: a[L.index(l)]; B = lambda n: f'<img src="{U}/bau/druck/{n}.png">'
    H = {'herz': '<path d="M12 21C5 15 2 11 2 7.500A5 5 0 0 1 12 6a5 5 0 0 1 10 1.500C22 11 19 15 12 21z"/>', 'auge': '<path d="M1 12s4-7 11-7 11 7 11 7-4 7-11 7S1 12 1 12z"/><circle cx="12" cy="12" r="3.500"/>', 'gabel': '<path d="M12 22V10M6 3v5q0 3 3 3h6q3 0 3-3V3M10 3v7M14 3v7"/>', 'weide': '<path d="M1 20h22M4 20V9l2-2 2 2v11M16 20V9l2-2 2 2v11M8 12h8M8 16h8"/>'}
    S = lambda n: f'<svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.600" stroke-linecap="round" stroke-linejoin="round" style="width:15mm;height:13mm;flex:none">{H[n]}</svg>'
    Z = [(B('ding_eimer_voll'), t('Frisches Wasser', 'Fresh water', 'Agua fresca'), t('immer da, Eimer oder Tränke sauber', 'always there, bucket or trough clean', 'siempre, con el cubo o bebedero limpio')),
         (B('ding_heu'), t('Heu', 'Hay', 'Heno'), t('über den Tag verteilt, mehrmals', 'several times, spread over the day', 'varias veces, repartido durante el día')),
         (B('tool_hufkratzer'), t('Hufe auskratzen', 'Pick out the hooves', 'Limpiar los cascos'), t('alle vier, Steinchen raus', 'all four, stones out', 'los cuatro, sin piedrecitas')),
         (B('ding_buerste'), t('Putzen und striegeln', 'Brush and groom', 'Cepillar'), t('dabei nach kleinen Wunden schauen', 'and look out for small wounds', 'y mirar si hay pequeñas heridas')),
         (S('weide'), t('Raus und bewegen', 'Out and moving', 'Salir y moverse'), t('am liebsten mit anderen Pferden', 'best of all with other horses', 'mejor con otros caballos')),
         (S('gabel'), t('Stall ausmisten', 'Muck out the stable', 'Limpiar la cuadra'), t('trockenes, sauberes Stroh', 'dry, clean straw', 'paja seca y limpia')),
         (S('auge'), t('Genau hinschauen', 'Take a close look', 'Mirar con atención'), t('Frisst es? Ist es munter? Läuft es gut?', 'Is it eating? Lively? Walking well?', '¿Come? ¿Está alegre? ¿Camina bien?'))]
    T = t('Mo Di Mi Do Fr Sa So', 'Mo Tu We Th Fr Sa Su', 'L M X J V S D').split()
    tab = '<table><tr><th style="text-align:left">' + t('Jeden Tag', 'Every day', 'Cada día') + '</th>' + ''.join(f'<th style="width:12.500mm">{x}</th>' for x in T) + '</tr>' + ''.join(f'<tr><td class="t"><div class="z">{b}<div><b>{n}</b><small>{x}</small></div></div></td>' + '<td><span class="k"></span></td>' * 7 + '</tr>' for b, n, x in Z) + '</table>'
    li = lambda *x: '<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>'
    unten = f'''<div class="zw"><div class="f"><h2>{t('Ab und zu, mit Fachleuten', 'Now and then, with experts', 'De vez en cuando, con expertos')}</h2>{li(*t(('Hufschmied oder Hufpflege: meist alle 6 bis 8 Wochen', 'Tierarzt: Impfungen und Zähne nachsehen lassen'), ('Farrier or hoof care: usually every 6 to 8 weeks', 'Vet: vaccinations and a look at the teeth'), ('Herrador: normalmente cada 6 a 8 semanas', 'Veterinario: vacunas y revisión de los dientes')))}</div>
<div class="f"><h2>{t('Das gehört nicht ins Pferd', 'Not for horses', 'Esto no es para caballos')}</h2>{li(*t(('Schokolade und Süßigkeiten', 'Rasenschnitt aus dem Mäher', 'Fremde Pferde nie füttern, ohne zu fragen'), ('Chocolate and sweets', 'Grass cuttings from the mower', 'Never feed other people’s horses without asking'), ('Chocolate y dulces', 'Césped recién cortado de la máquina', 'Nunca des de comer a un caballo ajeno sin preguntar')))}</div></div>'''
    return seite(l, t('Was braucht ein Pferd jeden Tag?', 'What does a horse need every day?', '¿Qué necesita un caballo cada día?'), t('Dein Pflege-Plan für eine Woche. Hak ab, was erledigt ist: beim echten Pferd, beim Spielzeugpferd oder im Spiel.', 'Your care plan for one week. Tick off what is done: with a real horse, a toy horse or in the game.', 'Tu plan de cuidados para una semana. Marca lo que ya está hecho: con un caballo de verdad, de juguete o en el juego.'),
                 f'<p class="name"><span>{t("Name des Pferdes", "Horse’s name", "Nombre del caballo")}:</span><span>{t("Woche", "Week", "Semana")}:</span></p>' + tab + unten, t(*PF))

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
        ('hella_1', he, t('Hella steht auf unserem Hof. Haflinger sind goldbraun und haben eine helle Mähne.', 'Hella is standing in our yard. Haflingers are golden brown with a pale mane.', 'Hella está en nuestro patio. Los haflinger son castaño dorado y tienen la crin clara.')),
        ('hella_2', he, t('Hella galoppiert über die Koppel.', 'Hella is cantering across the paddock.', 'Hella galopa por el prado.')),
        ('hella_3', he, t('Ein Bild von Hella zum Aufhängen.', 'A picture of Hella to hang on the wall.', 'Un retrato de Hella para colgar.')),
        ('fernanda_1', fe, t('Fernanda in ihrer Box. Friesen sind meistens ganz schwarz. Male sie, wie du magst!', 'Fernanda in her box. Friesians are usually all black. Colour her any way you like!', 'Fernanda en su cuadra. Los frisones suelen ser negros. ¡Píntala como quieras!')),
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

# ---- Taschengeld (Beträge: Deutsches Jugendinstitut, Expertise „Taschengeld und Gelderziehung“, September 2025; Liste in bauen.py)
from bauen import TG, betrag
def taschengeld(l):
    t = lambda *a: a[L.index(l)]; tier = f'<img class="tier" src="{U}/bau/druck/wasti.png">'
    linie = lambda x, w='': f'<span style="{w}">{x}</span>'
    kreis = ''.join(f'<span style="display:grid;place-items:center;width:25mm;height:25mm;border:1.600pt solid #111;outline:.9pt solid #111;outline-offset:-2.600mm;border-radius:50%;font:800 17pt/1 B">{k}</span>' for k in range(1, 13))
    plan = f'''<p class="name" style="margin-right:38mm"><span>{t('Name', 'Name', 'Nombre')}:</span></p>
<p class="name" style="margin-top:7mm"><span>{t('Mein Taschengeld', 'My pocket money', 'Mi paga')}:</span><span>{t('Immer am', 'Every', 'Cada')}:</span></p>
<div class="f" style="margin-top:7mm;height:114mm;display:flex;flex-direction:column"><h2>{t('Darauf spare ich', 'I am saving for', 'Estoy ahorrando para')}</h2><p style="font-size:11.500pt;color:#444">{t('Male deinen Wunsch in das Feld.', 'Draw your wish in the box.', 'Dibuja tu deseo en el recuadro.')}</p><p class="name" style="margin-top:auto"><span style="flex:0 0 58mm;border:0;white-space:nowrap">{t('Es kostet', 'It costs', 'Cuesta')}: <i style="display:inline-block;width:24mm;border-bottom:1.400pt solid #111">&nbsp;</i> €</span><span style="flex:1;border:0;white-space:nowrap">{t('Ich lege jede Woche zurück', 'I put aside every week', 'Cada semana guardo')}: <i style="display:inline-block;width:20mm;border-bottom:1.400pt solid #111">&nbsp;</i> €</span></p></div>
<div class="f" style="margin-top:6mm"><h2>{t('Zwölf Wochen sparen', 'Twelve weeks of saving', 'Doce semanas ahorrando')}</h2><p style="font-size:11.500pt;color:#444">{t('Male für jede Woche, in der du etwas zurückgelegt hast, eine Münze aus.', 'Colour in one coin for every week you put something aside.', 'Colorea una moneda por cada semana en la que hayas guardado algo.')}</p><div style="display:grid;grid-template-columns:repeat(6,25mm);justify-content:space-between;gap:4mm 0;margin-top:4mm">{kreis}</div></div>'''
    o = seite(l, t('Mein Sparplan mit Wasti', 'My savings plan with Wasti', 'Mi plan de ahorro con Wasti'), t('Für Kinder, die ihr erstes Taschengeld bekommen', 'For children with their first pocket money', 'Para niños con su primera paga'), plan, 'Schlaubergen', tier)
    J = lambda a: (a[L.index(l)] if isinstance(a, tuple) else a) + t(' Jahre', ' years', ' años')
    tab = '<table style="font-size:15.500pt">' + f'<tr><th style="text-align:left">{t("Alter", "Age", "Edad")}</th><th>{t("Empfehlung", "Suggested amount", "Recomendación")}</th><th>{t("Wie oft", "How often", "Frecuencia")}</th><th>{t("Bei uns", "In our family", "En casa")}</th></tr>' + ''.join(f'<tr><td class="t" style="padding:4.300mm 3mm"><b>{J(a)}</b></td><td>{betrag(l, x, y)}</td><td>{t("jede Woche", "every week", "cada semana") if w == "w" else t("jeden Monat", "every month", "cada mes")}</td><td style="width:42mm"></td></tr>' for a, x, y, w in TG) + '</table>'
    R = t(('Fester Tag: Das Geld kommt immer pünktlich, ohne dass dein Kind fragen muss.', 'Dein Kind entscheidet selbst, wofür es das Geld ausgibt. Auch ein Fehlkauf ist eine Erfahrung.', 'Taschengeld ist kein Lohn und keine Strafe. Es wird nicht gekürzt.', 'Einmal im Jahr, zum Beispiel am Geburtstag, sprecht ihr neu über die Höhe.'),
          ('A fixed day: the money always arrives on time, without your child having to ask.', 'Your child decides what to spend it on. A bad buy is a lesson too.', 'Pocket money is neither a wage nor a punishment. It is not cut.', 'Once a year, on a birthday for example, talk about the amount again.'),
          ('Un día fijo: el dinero llega siempre puntual, sin que tu hijo tenga que pedirlo.', 'Tu hijo decide en qué lo gasta. Equivocarse también enseña.', 'La paga no es un sueldo ni un castigo. No se recorta.', 'Una vez al año, por ejemplo en su cumpleaños, volved a hablar de la cantidad.'))
    o += seite(l, t('Wie viel Taschengeld ist richtig?', 'How much pocket money is right?', '¿Cuánta paga es adecuada?'), t('Zum Aufhängen am Kühlschrank', 'To hang on the fridge', 'Para colgar en la nevera'), '<div style="height:6mm"></div>' + tab +
        f'<p style="margin-top:3mm;font-size:10.500pt;color:#444">{t("Beträge: Empfehlung des Deutschen Jugendinstituts, September 2025, für Deutschland. Es sind Richtwerte, keine Vorschrift.", "Amounts: recommendation of the German Youth Institute (DJI), September 2025, for Germany. They are a guide, not a rule.", "Cantidades: recomendación del Instituto Alemán de la Juventud (DJI), septiembre de 2025, para Alemania. Son orientativas, no obligatorias.")}</p>' +
        f'<div class="f" style="margin-top:8mm;padding:6mm 7mm"><h2 style="font-size:18pt">{t("Vier Regeln, die sich bewährt haben", "Four rules that work well", "Cuatro reglas que funcionan")}</h2><ul style="font-size:15.500pt">{"".join(f"<li style=margin-top:3.500mm>{x}</li>" for x in R)}</ul></div>', 'Schlaubergen')
    return o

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
            for n, f in (('pflegeplan', pflegeplan), ('ausmalbilder', ausmalen), ('tiere', tiermalen), ('figuren', figuren), ('rechenblatt', rechnen), ('taschengeld', taschengeld), ('dorf', dorf)):
                h = W / 'bau' / '_druck.html'; ti = {'pflegeplan': 'Pflegeplan', 'ausmalbilder': 'Ausmalbilder', 'rechenblatt': 'Rechenblatt', 'tiere': 'Ausmalbilder Schlaubergen', 'figuren': 'Figuren zum Ausschneiden', 'taschengeld': 'Taschengeld', 'dorf': 'Schlaubergen zum Ausmalen'}[n]
                h.write_text(f'<!doctype html><html lang="{l}"><meta charset="utf-8"><title>MaWiSys {ti}</title><style>{CSS}</style>{f(l)}'); g.goto(h.as_uri()); g.wait_for_timeout(300)
                ue = g.evaluate("()=>[...document.querySelectorAll('.s')].map(s=>{const f=s.querySelector('.fuss').getBoundingClientRect(),r=s.getBoundingClientRect();return Math.round(r.bottom-f.bottom)})")
                if min(ue) < 25: print('ZU VOLL', l, n, ue)
                g.pdf(path=str(z / f'{n}.pdf'), format='A4', landscape=n == 'dorf', print_background=True, prefer_css_page_size=True); h.unlink()
                subprocess.run(['pdftoppm', '-r', '60', '-png', str(z / f'{n}.pdf'), f'/tmp/_{l}_{n}'], check=True)
                s = sorted(x for x in os.listdir('/tmp') if x.startswith(f'_{l}_{n}'))
                Image.open('/tmp/' + s[0]).convert('RGB').save(W / 'img' / l / f'druck-{n}.webp', quality=80, method=6)
                print(l, n, len(s), 'Seiten', (z / f'{n}.pdf').stat().st_size // 1024, 'KB', ue)
        b.close()
