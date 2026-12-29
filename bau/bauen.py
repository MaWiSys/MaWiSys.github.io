#!/usr/bin/env python3
"""Baut die Webseite in Deutsch, Englisch und Spanisch.
Aufruf: python3 bau/bauen.py   (schreibt *.html im Hauptordner sowie in en/ und es/)
Texte: hier, dazu bau/hilfe.html und bau/datenschutz.html (Deutsch) mit bau/en.txt und bau/es.txt (Übersetzung je Absatz)."""
import re, os, json, pathlib, html
W = pathlib.Path(__file__).resolve().parent.parent
B = W / 'bau'
ADR = 'https://mawisys.github.io/'
L = ('de', 'en', 'es'); I = {l: i for i, l in enumerate(L)}
PF = ('Pferdehof Sonnenalm', 'Sunny Meadow Stables', 'Establos Prado del Sol')
SB = ('Schlaubergen Rechnen und mehr', 'Schlaubergen: Math and More', 'Schlaubergen: Mates y más')
KI = ('Grafik mit KI erstellt', 'Graphics created with AI', 'Gráficos creados con IA')
AS = {'pf': 'https://apps.apple.com/%sapp/id6837782602', 'sb': 'https://apps.apple.com/%sapp/id6842813001', 'kw': 'https://apps.apple.com/%sapp/id6837781263',
      'go': 'https://apps.apple.com/%sapp/id6837781772', 'bo': 'https://apps.apple.com/%sapp/id6837782089', 'ga': 'https://apps.apple.com/%sapp/id6837782224'}
# Einführungspreis Schlaubergen (App Store Connect: 2,99 € bis 31.01.2027, danach 4,99 €). Danach leeren: ('', '', '')
PREIS_SB = ('Einführungspreis im deutschen App Store: 2,99 € bis 31. Januar 2027, danach 4,99 €.',
            'Introductory price in the German App Store: €2.99 until 31 January 2027, then €4.99.',
            'Precio de lanzamiento en la App Store alemana: 2,99 € hasta el 31 de enero de 2027, después 4,99 €.')
GOO = 'https://play.google.com/store/apps/details?id=de.winsauer.%s'
GP = GOO % 'pferdehof'
# Freiwillige Unterstützung: hier den Bezahl-Link von Marco eintragen (z. B. PayPal). Leer = Seite und Knöpfe fehlen ganz.
# Für die Vorschau ohne Link: VORSCHAU=1 python3 bau/bauen.py
SPENDE = ''
MITSPENDE = bool(SPENDE or os.environ.get('VORSCHAU'))
# Seiten ohne Links nach außen (außer Store-Knöpfen) und Seiten der Spiele für Große
KIND = ('pferdehof.html', 'schlaubergen.html', 'ausdrucken.html', 'pferderassen.html')
GROSS = ('kawumm.html', 'boxbert.html', 'golemball.html', 'gassenfaeuste.html')

def store(k, l): return AS[k] % ('de/' if l == 'de' else '')

def seite(l, name, titel, text, inhalt, extra=''):
    t = lambda *a: a[I[l]]
    vs = 'vorschau-' + name[:-5] + '.jpg'; vs = vs if (W / 'img' / l / vs).exists() else 'vorschau.jpg'
    grs = name in GROSS
    p = '' if l == 'de' else '../'
    ziel = lambda s, n=name: (p if s == 'de' else p + s + '/') + n
    adr = lambda s: ADR + ('' if s == 'de' else s + '/') + ('' if name == 'index.html' else name)
    start = 'index.html' if name != 'index.html' else ''
    k = f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{text}">
<link rel="canonical" href="{adr(l)}">
''' + ''.join(f'<link rel="alternate" hreflang="{s}" href="{adr(s)}">\n' for s in L) + f'''<link rel="alternate" hreflang="x-default" href="{adr('de')}">
<meta name="theme-color" content="#F2F9FF">
<!-- Vorschau beim Teilen (WhatsApp, Instagram, Facebook, iMessage) -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="MaWiSys">
<meta property="og:locale" content="{t('de_DE', 'en_GB', 'es_ES')}">
<meta property="og:url" content="{adr(l)}">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{text}">
<meta property="og:image" content="{ADR}img/{l}/{vs}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="MaWiSys">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}logo/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}logo/apple-touch-icon.png">
<link rel="preload" href="{p}schrift/baloo-2.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}schrift/nunito.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}stil.css">
{extra}</head>
<body>
<header class="kopf breit">
  <a class="marke" href="{start or '#start'}"><i><img src="{p}img/logo.webp" alt=""></i><span><b>MaWiSys</b><small>{t('Spiele', 'Games', 'Juegos') if grs else t('Lernspiele', 'Learning games', 'Juegos')}</small></span></a>
  <nav class="wege" aria-label="{t('Hauptmenü', 'Main menu', 'Menú principal')}">
    <a href="{start}#eltern">{t('Für Eltern', 'For parents', 'Para familias')}</a>
    <a href="ausdrucken.html">{t('Zum Ausdrucken', 'Printables', 'Para imprimir')}</a>
    <a href="neuigkeiten.html">{t('Neuigkeiten', 'News', 'Novedades')}</a>
    <a href="{start}#fragen">{t('Fragen', 'Questions', 'Preguntas')}</a>
    <a href="{start}#kontakt">{t('Kontakt', 'Contact', 'Contacto')}</a>
  </nav>
  <details class="menue"><summary>{t('Spiele', 'Games', 'Juegos')}</summary><div>
    <a href="pferdehof.html"><img src="{p}img/ic-pferdehof.webp" alt="">{t(*PF)}</a>
    <a href="schlaubergen.html"><img src="{p}img/ic-schlaubergen.webp" alt="">{t(*SB)}</a>
    <b>{t('Für Große', 'For grown-ups', 'Para mayores')}</b>
    <a href="boxbert.html"><img src="{p}img/ic-boxbert.webp" alt="">Boxbert</a>
    <a href="golemball.html"><img src="{p}img/ic-golemball.webp" alt="">Golemball</a>
    <a href="kawumm.html"><img src="{p}img/ic-kawumm.webp" alt="">Kawumm!</a>
    <a href="gassenfaeuste.html"><img src="{p}img/ic-gassenfaeuste.webp" alt="">Gassenfäuste</a>
    <a class="nur" href="ausdrucken.html">{t('Zum Ausdrucken', 'Printables', 'Para imprimir')}</a>
    <a class="nur" href="neuigkeiten.html">{t('Neuigkeiten', 'News', 'Novedades')}</a>
  </div></details>
  <nav class="sprachen" aria-label="{t('Sprache', 'Language', 'Idioma')}">''' + ''.join(
        f'<a href="{ziel(s)}" hreflang="{s}" lang="{s}" aria-label="{n}"' + (' aria-current="true"' if s == l else '') + f'>{s.upper()}</a>'
        for s, n in zip(L, ('Deutsch', 'English', 'Español'))) + f'''</nav>
</header>
<main>
{inhalt}
</main>
<footer id="kontakt" class="fuss breit">
  <div>
    <div>
      <h2>{t('Fragen, Wünsche, Ideen?', 'Questions, wishes, ideas?', '¿Preguntas, deseos, ideas?')}</h2>
      <p class="lauf">{t('Schreib uns, wir antworten persönlich.', 'Write to us, we reply personally.', 'Escríbenos, respondemos personalmente.')}{'' if name in KIND or grs else t(' Folgt uns für Neues vom Hof und aus Schlaubergen.', ' Follow us for news from the stables and from Schlaubergen.', ' Síguenos para saber novedades de los establos y de Schlaubergen.')}</p>
      <div class="reihe">
        <a class="btn blau" href="mailto:mawisys.games@gmail.com">mawisys.games@gmail.com</a>
{'' if name in KIND else '''        <a class="btn rand" href="https://www.instagram.com/mawisys.games/">Instagram</a>
        <a class="btn rand" href="https://www.youtube.com/@mawisysgames">YouTube</a>
'''}      </div>
    </div>
    <nav aria-label="{t('Hilfe und Rechtliches', 'Help and legal', 'Ayuda y avisos legales')}">
      <a href="ausdrucken.html">{t('Zum Ausdrucken', 'Printables', 'Para imprimir')}</a>
      <a href="pferderassen.html">{t('Pferderassen', 'Horse breeds', 'Razas de caballos')}</a>
      <a href="neuigkeiten.html">{t('Neuigkeiten', 'News', 'Novedades')}</a>
{f'''      <a href="unterstuetzen.html">{t('Entwickler unterstützen', 'Support the developer', 'Apoyar al desarrollador')}</a>
''' if MITSPENDE else ''}      <a href="hilfe.html">{t('Hilfe zu den Spielen', 'Help with the games', 'Ayuda con los juegos')}</a>
      <a href="hilfe.html#impressum">{t('Impressum', 'Legal notice', 'Aviso legal')}</a>
      <a href="datenschutz.html">{t('Datenschutz', 'Privacy', 'Privacidad')}</a>
    </nav>
  </div>
  <div class="band"><img src="{p}img/logo-schrift.webp" alt="MaWiSys Apps"><span>© 2026 MaWiSys</span><span>{t('Spiele, mit Liebe gemacht', 'Games, made with love', 'Juegos hechos con cariño') if grs else t('Lernspiele, mit Liebe gemacht', 'Learning games, made with love', 'Juegos para aprender, hechos con cariño')}</span></div>
</footer>
<script src="{p}seite.js"></script>
</body>
</html>
'''
    z = W / name if l == 'de' else W / l / name
    z.parent.mkdir(exist_ok=True); z.write_text(k)

def bild(l, n, alt, kl='bild', faul=True):
    p = '' if l == 'de' else '../'
    return f'<img class="{kl}" src="{p}img/{l}/{n}.webp" width="560" height="1212" alt="{html.escape(alt)}"' + (' loading="lazy"' if faul else '') + '>'

def film(l):
    p = '' if l == 'de' else '../'
    a = ('Hella galoppiert mit einem Kind im Sattel über die Abendwiese und springt über einen Baumstamm', 'Hella canters across the evening meadow with a child in the saddle and jumps over a log', 'Hella galopa por el prado al atardecer con un niño en la silla y salta un tronco')[I[l]]
    h = ('Film anhalten oder abspielen', 'Pause or play the clip', 'Pausar o reproducir el vídeo')[I[l]]
    return f'''<video class="film" muted loop playsinline autoplay preload="metadata" width="480" height="840" poster="{p}img/ausritt.webp" aria-label="{a}"><source src="{p}img/ausritt.mp4" type="video/mp4"><img src="{p}img/ausritt.webp" alt="{a}"></video>
    <button class="halt" type="button" aria-pressed="false" aria-label="{h}"><svg class="p1" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg><svg class="p2" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg></button>'''

def fragen(liste): return '<div class="fragen">' + ''.join(f'<details><summary>{f}</summary><div>{a}</div></details>' for f, a in liste) + '</div>'

IC = {'aus': '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>', 'schild': '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
      'schloss': '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>', 'puls': '<path d="M3 12h4l2-6 4 12 2-6h6"/>'}

def qr(l, k):
    """QR-Codes zum Abfotografieren, nur auf breiten Bildschirmen mit Maus zu sehen (stil.css, .qr). Codes aus bau/qr.py."""
    t = lambda *a: a[I[l]]; p = '' if l == 'de' else '../'
    a = t('QR-Code zur Seite im App Store', 'QR code for the App Store page', 'Código QR de la App Store'); g = t('QR-Code zur Seite bei Google Play', 'QR code for the Google Play page', 'Código QR de Google Play')
    c = f'<figure><img src="{p}img/qr/{k}-apple.svg" width="112" height="112" alt="{a}"><figcaption>iPhone, iPad</figcaption></figure>'
    if (W / f'img/qr/{k}-google.svg').exists(): c += f'<figure><img src="{p}img/qr/{k}-google.svg" width="112" height="112" alt="{g}"><figcaption>Android</figcaption></figure>'
    return f'<div class="qr">{c}<p>{t("Mit der Handykamera abfotografieren, dann öffnet sich die Store-Seite.", "Point your phone camera at the code to open the store page.", "Apunta con la cámara del móvil y se abre la página de la tienda.")}</p></div>'

DRUCK = [('pflegeplan', ('Pflege-Plan', 'Care plan', 'Plan de cuidados'), ('Was braucht ein Pferd jeden Tag? Eine Woche zum Abhaken.', 'What does a horse need every day? One week to tick off.', '¿Qué necesita un caballo cada día? Una semana para marcar.'), 1),
         ('ausmalbilder', ('Ausmalbilder', 'Colouring pages', 'Dibujos para colorear'), ('Hella und Fernanda auf dem Hof, in der Box und auf der Koppel.', 'Hella and Fernanda in the yard, in the box and in the paddock.', 'Hella y Fernanda en el patio, en la cuadra y en el prado.'), 6),
         ('rechenblatt', ('Rechenblätter', 'Maths sheets', 'Fichas de cuentas'), ('Stufe 1 mit Ida bis 10, Stufe 2 mit Wasti bis 20 und mit Geld.', 'Level 1 with Ida up to 10, level 2 with Wasti up to 20 and with money.', 'Nivel 1 con Ida hasta 10, nivel 2 con Wasti hasta 20 y con dinero.'), 2),
         ('tiere', ('Tiere zum Ausmalen', 'Animals to colour', 'Animales para colorear'), ('Ida an der Backstube und Wasti am Naschstand.', 'Ida at the bakery and Wasti at his Sweet Shop.', 'Ida en la panadería y Wasti en su puesto de dulces.'), 4),
         ('figuren', ('Figuren zum Ausschneiden', 'Cut-out characters', 'Figuras para recortar'), ('Ida und Wasti in Farbe zum Aufstellen, dazu vier Plätze für eigene Tiere.', 'Ida and Wasti in colour to stand up, plus four spaces for your own animals.', 'Ida y Wasti en color para poner de pie y cuatro huecos para tus animales.'), 1),
         ('sparplan', ('Sparplan mit Wasti', 'Savings plan with Wasti', 'Plan de ahorro con Wasti'), ('Einen Wunsch malen und zwölf Wochen lang Münzen ausmalen.', 'Draw a wish and colour in coins for twelve weeks.', 'Dibuja un deseo y colorea monedas durante doce semanas.'), 1),
         ('dorf', ('Das ganze Dorf', 'The whole village', 'Todo el pueblo'), ('Schlaubergen mit fünf Tieren im Querformat, für alle, die gern lange malen.', 'Schlaubergen with five animals in landscape format, for children who love to colour for a long time.', 'Schlaubergen con cinco animales en formato horizontal, para quien disfruta coloreando con calma.'), 1)]
def druckkarten(l, nur=None):
    t = lambda *a: a[I[l]]; p = '' if l == 'de' else '../'
    return '<div class="druck">' + ''.join(f'<a href="{p}druck/{l}/{n}.pdf"><img src="{p}img/{l}/druck-{n}.webp" width="{702 if n == "dorf" else 496}" height="{496 if n == "dorf" else 702}" alt="" loading="lazy"><span><b>{ti[I[l]]}</b><span>{x[I[l]]}</span><i>PDF, A4, {s} {t("Seite" if s == 1 else "Seiten", "page" if s == 1 else "pages", "página" if s == 1 else "páginas")}</i></span></a>' for n, ti, x, s in (sorted((d for d in DRUCK if d[0] in nur), key=lambda d: nur.index(d[0])) if nur else DRUCK)) + '</div>'

# ---------------------------------------------------------------- Fragen für Eltern
def alle_fragen(l):
    t = lambda *a: a[I[l]]
    return [
      (t('Was kosten die Lernspiele?', 'How much do the learning games cost?', '¿Cuánto cuestan los juegos?'),
       t('<p>Beide könnt ihr kostenlos laden und ausprobieren. Wer mehr möchte, kauft einmalig die Vollversion. Es gibt kein Abo und keine weiteren Käufe.</p><p>Im deutschen App Store kostet die Vollversion beim Pferdehof 4,99 €. Bei Schlaubergen gilt bis 31. Januar 2027 der Einführungspreis von 2,99 €, danach kostet sie ebenfalls 4,99 €. Es gilt immer der Preis, der im Store steht.</p>',
         '<p>You can download and try both for free. If you want more, you buy the full version once. There is no subscription and there are no further purchases.</p><p>In the German App Store the full version costs €4.99 for Sunny Meadow Stables. Schlaubergen has an introductory price of €2.99 until 31 January 2027; after that it also costs €4.99. The price shown in your store always applies.</p>',
         '<p>Los dos se pueden descargar y probar gratis. Quien quiera más compra la versión completa una sola vez. No hay suscripción ni más compras.</p><p>En la App Store alemana, la versión completa cuesta 4,99 € en Establos Prado del Sol. Schlaubergen tiene un precio de lanzamiento de 2,99 € hasta el 31 de enero de 2027; después también costará 4,99 €. Siempre vale el precio que aparece en tu tienda.</p>')),
      (t('Können Kinder aus Versehen etwas kaufen?', 'Can children buy something by accident?', '¿Puede un niño comprar algo sin querer?'),
       t('<p>Gekauft wird nur im Elternbereich. Davor steht eine Rechenaufgabe für Erwachsene, danach fragt zusätzlich der Store nach eurer Bestätigung.</p>',
         '<p>Purchases are only possible in the parents’ area. It is protected by a maths question for adults, and the store then asks for your confirmation as well.</p>',
         '<p>Solo se puede comprar en el área para padres. Antes hay una cuenta para adultos y después la tienda pide además vuestra confirmación.</p>')),
      (t('Welche Daten sammeln die Lernspiele?', 'What data do the learning games collect?', '¿Qué datos recopilan los juegos?'),
       t('<p>Keine persönlichen Daten. Es gibt kein Konto, keine Werbung und keine Auswertung des Spielverhaltens. Der Spielstand liegt nur auf eurem Gerät. Käufe wickelt der Store ab, wir bekommen keine Zahlungsdaten. Alles Genaue steht in der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>',
         '<p>No personal data. There is no account, no advertising and no analysis of how your child plays. Progress is stored only on your device. Purchases are handled by the store; we receive no payment data. The details are in the <a href="datenschutz.html">privacy policy</a>.</p>',
         '<p>Ningún dato personal. No hay cuenta, ni anuncios, ni análisis de cómo juega el niño. La partida está solo en vuestro dispositivo. Las compras las gestiona la tienda y no recibimos datos de pago. Los detalles están en la <a href="datenschutz.html">política de privacidad</a>.</p>')),
      (t('Funktionieren sie ohne Internet?', 'Do they work without internet?', '¿Funcionan sin internet?'),
       t('<p>Ja. Nach dem Laden laufen beide Lernspiele offline, zum Beispiel im Auto oder im Flugzeug. Internet braucht ihr nur, um die Vollversion zu kaufen oder den Kauf wiederherzustellen.</p>',
         '<p>Yes. Once downloaded, both learning games run offline, for example in the car or on a plane. You only need the internet to buy the full version or to restore that purchase.</p>',
         '<p>Sí. Una vez descargados, los dos juegos funcionan sin conexión, por ejemplo en el coche o en el avión. Solo hace falta internet para comprar la versión completa o restaurar la compra.</p>')),
      (t('Laufen sie auch auf dem Tablet?', 'Do they run on tablets too?', '¿Funcionan también en tabletas?'),
       t('<p>Ja. Der Pferdehof läuft auf iPhone, iPad, Android-Handys und Android-Tablets, Schlaubergen auf iPhone und iPad. Auf dem Tablet ist alles größer, das ist für kleine Hände angenehm.</p>',
         '<p>Yes. Sunny Meadow Stables runs on iPhone, iPad, Android phones and Android tablets, Schlaubergen on iPhone and iPad. Everything is bigger on a tablet, which is comfortable for little hands.</p>',
         '<p>Sí. Establos Prado del Sol funciona en iPhone, iPad, móviles y tabletas Android; Schlaubergen, en iPhone y iPad. En la tableta todo se ve más grande, algo cómodo para manos pequeñas.</p>')),
      (t('Für welches Alter sind sie gedacht?', 'What age are they made for?', '¿Para qué edad están pensados?'),
       t('<p>Der Pferdehof und Schlaubergen sind beide für Kinder von 4 bis 8 Jahren gemacht. In Schlaubergen wählt ihr beim Start die passende Altersgruppe. Lesen müssen Kinder dafür noch nicht können: Aufgaben werden gesprochen und mit Bildern gezeigt.</p>',
         '<p>Sunny Meadow Stables and Schlaubergen are both made for children aged 4 to 8. In Schlaubergen you choose the right age group at the start. Children don’t need to be able to read yet: tasks are spoken and shown with pictures.</p>',
         '<p>Establos Prado del Sol y Schlaubergen están hechos para niños de 4 a 8 años. En Schlaubergen elegís al empezar el grupo de edad adecuado. No hace falta saber leer: las tareas se dicen en voz alta y se muestran con imágenes.</p>')),
      (t('Neues Gerät: Wie hole ich meinen Kauf zurück?', 'New device: how do I get my purchase back?', 'Dispositivo nuevo: ¿cómo recupero la compra?'),
       t('<p>Installiert das Spiel auf dem neuen Gerät und meldet euch im Store mit derselben Apple-ID oder demselben Google-Konto an wie beim Kauf. Öffnet dann im Spiel den Elternbereich und tippt auf „Käufe wiederherstellen“. Das kostet nichts.</p><p>Der Spielstand zieht nicht mit um, er liegt nur auf dem alten Gerät.</p>',
         '<p>Install the game on the new device and sign in to the store with the same Apple ID or Google account you used for the purchase. Then open the parents’ area in the game and tap “Restore purchases”. This is free.</p><p>Your child’s progress does not move with it; it is stored only on the old device.</p>',
         '<p>Instala el juego en el dispositivo nuevo e inicia sesión en la tienda con el mismo ID de Apple o la misma cuenta de Google que en la compra. Abre después el área para padres del juego y toca la opción para restaurar compras. No cuesta nada.</p><p>La partida no se traslada: está solo en el dispositivo antiguo.</p>')),
    ]

# ---------------------------------------------------------------- Startseite
def startseite(l):
    t = lambda *a: a[I[l]]; p = '' if l == 'de' else '../'
    kachel = lambda k, i, a, b: f'<div class="kachel {k}"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{IC[i]}</svg><div><b>{a}</b><span>{b}</span></div></div>'
    gross = lambda k, ic, n, x: f'<a href="{ic[3:]}.html"><img src="{p}img/{ic}.webp" alt=""><b>{n}</b><span>{x}</span></a>'
    ap = t('Im App Store', 'App Store', 'App Store'); go = t('Bei Google Play', 'Google Play', 'Google Play'); mehr = t('Mehr erfahren', 'Learn more', 'Más información')
    c = f'''<section id="start" class="titel breit">
  <div>
    <p class="schild">{t('Für Kinder von 4 bis 8 · und ihre Eltern', 'For children aged 4 to 8 · and their parents', 'Para niños de 4 a 8 años · y sus familias')}</p>
    <h1>{t('Spielen, das <em>fürs Leben</em> etwas bringt.', 'Play that gives them something <em>for life</em>.', 'Jugar con algo que sirve <em>para la vida</em>.')}</h1>
    <p class="lauf">{t('Pferde versorgen, Brezen zählen, Wechselgeld geben, die Uhr lesen. Unsere Lernspiele sind kurz, ruhig und ehrlich gemacht: ohne Werbung, ohne Datensammeln und auch offline spielbar.', 'Caring for horses, counting pretzels, giving change, telling the time. Our learning games are short, calm and honest: no ads, no data collection, and playable offline too.', 'Cuidar caballos, contar pretzels, dar el cambio, leer la hora. Nuestros juegos son cortos, tranquilos y honestos: sin anuncios, sin recopilar datos y también sin conexión.')}</p>
    <div class="holen">
      <div class="h1k"><a class="wer" href="pferdehof.html"><img src="{p}img/ic-pferdehof.webp" alt=""><b>{t(*PF)}</b></a><span><a class="btn dunkel" href="{store('pf', l)}">App Store</a><a class="btn rand" href="{GP}">Google Play</a></span></div>
      <div class="h2k"><a class="wer" href="schlaubergen.html"><img src="{p}img/ic-schlaubergen.webp" alt=""><b>Schlaubergen</b></a><span><a class="btn dunkel" href="{store('sb', l)}">App Store</a></span></div>
      <p class="klein">{t('Beide kostenlos ausprobieren, ohne Anmeldung.', 'Try both for free, no sign-up.', 'Prueba los dos gratis, sin registro.')}</p>
    </div>
  </div>
  <div class="buehne">
    <div class="f1"></div><div class="f2"></div><div class="f3"></div><div class="f4"></div>
    {film(l)}
    {bild(l, 'sb-geld', t('Schlaubergen: Waschbär Wasti fragt, was man mit 3 Euro Taschengeld kaufen kann', 'Schlaubergen: Wasti the raccoon asks what you can buy with 3 euros of pocket money', 'Schlaubergen: el mapache Wasti pregunta qué se puede comprar con 3 euros de paga'), faul=False)}
    <img class="sym s1" src="{p}img/ic-pferdehof.webp" alt=""><img class="sym s2" src="{p}img/ic-schlaubergen.webp" alt="">
    <p class="ki">{t(*KI)}</p>
  </div>
</section>

<section class="breit" aria-label="{t('Unser Versprechen', 'Our promise', 'Nuestra promesa')}"><div class="vier">
  {kachel('k1', 'aus', t('Keine Werbung', 'No ads', 'Sin anuncios'), t('Nichts blinkt, nichts lockt weg.', 'Nothing flashes, nothing lures them away.', 'Nada parpadea, nada distrae.'))}
  {kachel('k2', 'schild', t('Keine Datensammlung', 'No data collection', 'Sin recopilar datos'), t('Kein Konto, kein Chat, alles bleibt auf dem Gerät.', 'No account, no chat, everything stays on the device.', 'Sin cuenta, sin chat, todo queda en el dispositivo.'))}
  {kachel('k3', 'schloss', t('Elternsperre', 'Parental gate', 'Control parental'), t('Käufe nur nach einer Rechenaufgabe für Erwachsene.', 'Purchases only after a maths question for adults.', 'Solo se compra tras una cuenta para adultos.'))}
  {kachel('k4', 'puls', t('Kurze Runden', 'Short rounds', 'Rondas cortas'), t('Mit gesprochener Anleitung, auf Handy und Tablet.', 'With spoken instructions, on phone and tablet.', 'Con instrucciones habladas, en móvil y tableta.'))}
</div></section>

<section id="spiele" class="breit ab" style="padding-bottom:36px">
  <p class="ober">{t('Unsere Lernspiele', 'Our learning games', 'Nuestros juegos')}</p>
  <h2 style="max-width:760px">{t('Jedes Spiel hat ein Lernziel, das im Spielen steckt, nicht auf Texttafeln.', 'Every game has a learning goal that lives in the play, not on text screens.', 'Cada juego tiene un objetivo que está en el juego mismo, no en carteles de texto.')}</h2>
</section>

<div class="breit karten">
<section id="spiel-pferdehof" class="karte pferd">
  <div class="worte">
    <div class="app"><img src="{p}img/ic-pferdehof.webp" alt=""><div><h3>{t(*PF)}</h3><span>{t('4 bis 8 Jahre · Handy und Tablet', 'Ages 4 to 8 · phone and tablet', 'De 4 a 8 años · móvil y tableta')}</span></div></div>
    <p class="lauf">{t('Sechs Pferde warten jeden Tag auf dein Kind: füttern, tränken, Hufe auskratzen, waschen, striegeln. Dazu ausreiten, voltigieren und ein eigenes Reiterkind gestalten.', 'Six horses wait for your child every day: feeding, watering, picking out hooves, washing, grooming. Plus rides, vaulting and designing your own little rider.', 'Seis caballos esperan a tu hijo cada día: darles de comer y de beber, limpiar los cascos, lavar y cepillar. Y además pasear, hacer volteo y diseñar su propio jinete.')}</p>
    <div class="ziel"><b>{t('Lernziel', 'Learning goal', 'Objetivo')}</b><p>{t('Verantwortung für ein Tier übernehmen und wissen, was ein Pferd jeden Tag braucht.', 'Taking responsibility for an animal and knowing what a horse needs every day.', 'Hacerse responsable de un animal y saber qué necesita un caballo cada día.')}</p></div>
    <div class="reihe"><a class="btn dunkel" href="{store('pf', l)}">{ap}</a><a class="btn rand" href="{GP}">{go}</a><a class="btn rand" href="pferdehof.html">{mehr}</a></div>
    <p class="klein">{t('Kostenlos ausprobieren. Die Vollversion kaufen Eltern einmalig, ohne Abo.', 'Free to try. Parents buy the full version once, no subscription.', 'Se prueba gratis. La versión completa la compran los padres una sola vez, sin suscripción.')}</p>
  </div>
  <div class="bilder">
    {bild(l, 'pf-reiterkind', t('Das bin ich: Kinder stellen Haut, Frisur und Kleidung ihres Reiterkinds ein', 'Children choose the skin, hair and clothes of their rider', 'Los niños eligen la piel, el peinado y la ropa de su jinete'))}
    {bild(l, 'pf-pflege', t('Carmen im Stall, darunter Heu, Karotte und Apfel zum Füttern', 'Carmen in the stable, with hay, carrot and apple to feed her', 'Carmen en el establo, con heno, zanahoria y manzana para darle de comer'))}
    {bild(l, 'pf-volti', t('Voltigieren auf dem galoppierenden Haflinger', 'Vaulting on the cantering Haflinger', 'Volteo sobre la haflinger al galope'))}
  </div>
</section>
<section id="spiel-schlaubergen" class="karte schlau">
  <div class="bilder">
    {bild(l, 'sb-dorf', t('Das Dorf Schlaubergen mit Rathaus, Backstube, Eisdiele und Kickerwiese', 'The village with town hall, bakery, ice cream shop and football pitch', 'El pueblo con ayuntamiento, panadería, heladería y campo de fútbol'))}
    {bild(l, 'sb-uhr', t('Der Bürgermeister fragt: Wie spät ist es jetzt?', 'The mayor asks: what time is it?', 'El alcalde pregunta: ¿qué hora es?'))}
    {bild(l, 'sb-eisbahn', t('Auf der Eisbahn: Wie viele Läufer sind auf dem Eis?', 'At the ice rink: how many skaters are on the ice?', 'En la pista de hielo: ¿cuántos patinadores hay?'))}
  </div>
  <div class="worte">
    <div class="app"><img src="{p}img/ic-schlaubergen.webp" alt=""><div><h3>Schlaubergen</h3><span>{t('Rechnen und mehr · 4 bis 8 Jahre · iPhone und iPad', 'Math and More · ages 4 to 8 · iPhone and iPad', 'Mates y más · de 4 a 8 años · iPhone y iPad')}</span></div></div>
    <p class="lauf">{t('Ein ganzes Dorf voller Lernspiele: in Idas Backstube zählen, mit Taschengeld einkaufen, beim Bürgermeister die Uhr lesen und auf der Eisbahn Paare finden. Die Aufgaben passen sich von selbst an.', 'A whole village full of learning games: counting in Ida’s bakery, shopping with pocket money, telling the time with the mayor and finding pairs at the ice rink. The tasks adapt by themselves.', 'Un pueblo entero lleno de juegos: contar en la panadería de Ida, comprar con la paga, leer la hora con el alcalde y formar parejas en la pista de hielo. Las tareas se adaptan solas.')}</p>
    <div class="ziel"><b>{t('Lernziel', 'Learning goal', 'Objetivo')}</b><p>{t('Sicher zählen und rechnen und mit Geld umgehen. Fehler werden freundlich erklärt, nie bestraft.', 'Counting and calculating with confidence and handling money. Mistakes are explained kindly, never punished.', 'Contar y calcular con seguridad y manejar dinero. Los errores se explican con cariño, nunca se castigan.')}</p></div>
    <div class="reihe"><a class="btn dunkel" href="{store('sb', l)}">{ap}</a><a class="btn rand" href="schlaubergen.html">{mehr}</a></div>
    <p class="klein">{t('Kostenlos ausprobieren. Die Vollversion kaufen Eltern einmalig, ohne Abo.', 'Free to try. Parents buy the full version once, no subscription.', 'Se prueba gratis. La versión completa la compran los padres una sola vez, sin suscripción.')} {t(*PREIS_SB)}</p>
  </div>
</section>
</div>

<section id="eltern" class="weiss"><div class="breit ab">
  <p class="ober">{t('Für Eltern', 'For parents', 'Para familias')}</p>
  <h2>{t('Was wir Eltern versprechen.', 'What we promise parents.', 'Lo que prometemos a las familias.')}</h2>
  <div class="drei wisch">
    <div class="feld a"><h3>{t('Lernen im Spiel', 'Learning through play', 'Aprender jugando')}</h3><p>{t('Kinder lernen, indem sie etwas tun: einem Pferd die Hufe auskratzen, Wechselgeld abzählen. Fehler erklären die Figuren freundlich mit einer Hilfe.', 'Children learn by doing: picking out a horse’s hooves, counting out change. The characters explain mistakes kindly and offer help.', 'Los niños aprenden haciendo: limpiar los cascos de un caballo, contar el cambio. Los personajes explican los errores con cariño y ofrecen ayuda.')}</p></div>
    <div class="feld b"><h3>{t('Ruhig statt süchtig', 'Calm, not addictive', 'Tranquilo, no adictivo')}</h3><p>{t('Kurze Runden, große Knöpfe, wenig Text. Es gibt keinen Zeitdruck, keine Lootboxen und keine Kaufaufforderung an Kinder.', 'Short rounds, big buttons, little text. There is no time pressure, there are no loot boxes and children are never urged to buy.', 'Rondas cortas, botones grandes, poco texto. Sin prisas, sin cajas de premios y sin invitar a los niños a comprar.')}</p></div>
    <div class="feld c"><h3>{t('Drei Sprachen', 'Three languages', 'Tres idiomas')}</h3><p>{t('Deutsch, Englisch und Spanisch. Im Pferdehof lassen sich Text und Stimme getrennt einstellen, ideal zum Sprachenlernen nebenbei.', 'German, English and Spanish. In Sunny Meadow Stables, text and voice can be set separately, handy for picking up a language along the way.', 'Alemán, inglés y español. En Establos Prado del Sol, el texto y la voz se ajustan por separado, ideal para practicar otro idioma.')}</p></div>
  </div>
  <div id="fragen" style="padding-top:70px">
    <h2>{t('Fragen und Antworten', 'Questions and answers', 'Preguntas y respuestas')}</h2>
    {fragen(alle_fragen(l))}
  </div>
</div></section>

<section id="ausdrucken" class="breit ab grund" style="padding-bottom:0">
  <p class="ober">{t('Gratis für Eltern', 'Free for parents', 'Gratis para familias')}</p><h2>{t('Zum Ausdrucken, ganz ohne Bildschirm.', 'Printables, no screen needed.', 'Para imprimir, sin pantalla.')}</h2>
  {druckkarten(l, ('ausmalbilder', 'dorf', 'sparplan'))}
  <p style="margin-top:26px"><a class="btn rand" href="ausdrucken.html">{t(f'Alle {len(DRUCK)} Vorlagen ansehen', f'See all {len(DRUCK)} printables', f'Ver las {len(DRUCK)} fichas')}</a></p>
</section>

<section id="haltung" class="breit ab"><div class="haltung">
  <div>
    <p class="ober">{t('Unsere Haltung', 'What we believe', 'Nuestra postura')}</p>
    <blockquote>{t('„Ein eigenes Smartphone gehört nicht in Kinderhände unter 12 Jahren. Wenn Kinder doch spielen, dann bitte etwas, bei dem sie fürs Leben lernen.“', '“Children under 12 shouldn’t have a smartphone of their own. If they do play, then please something that teaches them for life.”', '«Un móvil propio no debe estar en manos de menores de 12 años. Y si juegan, que sea a algo con lo que aprendan para la vida.»')}</blockquote>
    <p class="lauf">{t('Hinter MaWiSys steht ein einzelner Entwickler. Er baut die Spiele, die er sich für Kinder wünscht: gemeinsam spielbar, mit klarem Lernziel und ohne Tricks, die Kinder am Bildschirm halten.', 'Behind MaWiSys is a single developer. He makes the games he would like children to have: playable together, with a clear learning goal and without tricks that keep children glued to the screen.', 'Detrás de MaWiSys hay un solo desarrollador. Hace los juegos que desea para los niños: para jugar juntos, con un objetivo claro y sin trucos que los retengan ante la pantalla.')}</p>
  </div>
  <div class="ringplatz" style="margin:0 auto"><div class="ring"><img src="{p}img/logo.webp" alt=""><b>MaWiSys</b></div></div>
</div></section>

{spendenkarte(l)}
<section id="grosse" class="gross"><div class="breit ab">
  <p class="ober">{t('Für Große', 'For grown-ups', 'Para mayores')}</p>
  <h2>{t('Knobeln und Action für Jugendliche und Erwachsene', 'Puzzles and action for teens and adults', 'Ingenio y acción para jóvenes y adultos')}</h2>
  <div class="vier">
    {gross('kw', 'ic-kawumm', 'Kawumm!', t('Bomben-Labyrinth: sprengen, sammeln, 100 Level.', 'Bomb maze: blast, collect, 100 levels.', 'Laberinto de bombas: explota, recoge, 100 niveles.'))}
    {gross('go', 'ic-golemball', 'Golemball', t('Retro-Ballspiel: zerschlag die Mauer, 210 Level.', 'Retro ball game: smash the wall, 210 levels.', 'Juego de pelota retro: derriba el muro, 210 niveles.'))}
    {gross('bo', 'ic-boxbert', 'Boxbert', t('Kisten-Rätsel: schieb die Kisten ins Ziel.', 'Box puzzle: push the crates into place.', 'Rompecabezas: empuja las cajas a su sitio.'))}
    {gross('ga', 'ic-gassenfaeuste', 'Gassenfäuste', t('Retro-Kampfspiel im Comic-Stil, auch zu zweit.', 'Retro fighting game in comic style, also for two.', 'Juego de lucha retro estilo cómic, también para dos.'))}
  </div>
  <p class="klein">{t('Alle vier für Handy und Tablet, im App Store und bei Google Play. Kawumm!, Golemball und Gassenfäuste enthalten freiwillige Werbevideos.', 'All four for phone and tablet, on the App Store and Google Play. Kawumm!, Golemball and Gassenfäuste contain optional video ads.', 'Los cuatro para móvil y tableta, en la App Store y Google Play. Kawumm!, Golemball y Gassenfäuste contienen anuncios en vídeo voluntarios.')}</p>
</div></section>'''
    um = '''<script>
// Früher war hier die Hilfe. In den Stores stehen Links wie mawisys.github.io/#pferdehof: sie führen weiter zur Hilfe.
(function(){
  function alterLink(){ var h=location.hash; if(h==='#english') location.replace('en/hilfe.html'); else if(/^#(gassenfaeuste|golemball|boxbert|kawumm|pferdehof|rechenbaeckerei|impressum)$/.test(h)) location.replace('hilfe.html'+h); }
  alterLink(); addEventListener('hashchange',alterLink);
})();
</script>
'''
    seite(l, 'index.html', t('MaWiSys – Lernspiele für Kinder', 'MaWiSys – Learning games for children', 'MaWiSys – Juegos para aprender'),
          t('Lernspiele für Kinder von 4 bis 8: Pferdehof Sonnenalm und Schlaubergen. Ohne Werbung, ohne Datensammeln, offline spielbar.', 'Learning games for children aged 4 to 8: Sunny Meadow Stables and Schlaubergen. No ads, no data collection, playable offline.', 'Juegos para niños de 4 a 8 años: Establos Prado del Sol y Schlaubergen. Sin anuncios, sin recopilar datos, también sin conexión.'), c, um if l == 'de' else '')

# ---------------------------------------------------------------- Pferdehof
def pferdehof(l):
    t = lambda *a: a[I[l]]; p = '' if l == 'de' else '../'
    G = t('gratis', 'free', 'gratis')
    pf = [('Hella', ('Haflinger', 'Haflinger', 'Haflinger'), 1), ('Fernanda', ('Friese', 'Friesian', 'Frisón'), 1), ('Wolke', ('Kaltblut', 'Draught horse', 'Caballo de tiro'), 0),
          ('Carmen', ('Andalusier', 'Andalusian', 'Andaluz'), 0), ('Victoria', ('Englisches Vollblut', 'Thoroughbred', 'Purasangre inglés'), 0), ('Amadeus', ('Tinker', 'Irish Cob', 'Irish Cob'), 0)]
    gal = [('hof', ('Der Hof: Wer braucht dich heute?', 'The farm: who needs you today?', 'La granja: ¿quién te necesita hoy?')), ('pflege', ('Füttern, was dem Pferd guttut', 'Feeding what is good for the horse', 'Dar de comer lo que le sienta bien')),
           ('schmied', ('Neue Hufeisen bei der Hufschmiedin', 'New shoes from the farrier', 'Herraduras nuevas con la herradora')), ('reiterkind', ('Das eigene Reiterkind gestalten', 'Designing your own rider', 'Diseñar su propio jinete')),
           ('volti', ('Voltigieren in der Reithalle', 'Vaulting in the riding arena', 'Volteo en el picadero')), ('dressur', ('Dressur: Figuren nach Buchstaben reiten', 'Dressage: riding figures by letters', 'Doma: figuras siguiendo las letras')),
           ('weide', ('Alle sechs auf der Weide', 'All six in the field', 'Los seis en el prado')), ('fohlen', ('Ein Fohlen großziehen', 'Raising a foal', 'Criar un potrillo'))]
    c = f'''<p class="brot breit"><a href="index.html">← {t('Alle Spiele', 'All games', 'Todos los juegos')}</a></p>
<section class="spieltitel breit">
  <div>
    <div class="app"><img src="{p}img/ic-pferdehof.webp" alt=""><span>{t('4 bis 8 Jahre · Handy und Tablet', 'Ages 4 to 8 · phone and tablet', 'De 4 a 8 años · móvil y tableta')}</span></div>
    <h1>{t(*PF)}</h1>
    <p class="lauf">{t('Sechs Pferde, ein Hof und jeden Tag etwas zu tun. Dein Kind füttert, tränkt, kratzt Hufe aus, wäscht und striegelt. Jeder Handgriff wird vorgesprochen und mit einer Hand gezeigt.', 'Six horses, one farm and something to do every day. Your child feeds, waters, picks out hooves, washes and grooms. Every step is spoken and shown by a hand.', 'Seis caballos, una granja y algo que hacer cada día. Tu hijo les da de comer y de beber, limpia los cascos, lava y cepilla. Cada paso se explica con voz y lo muestra una mano.')}</p>
    <div class="ziel"><b>{t('Lernziel', 'Learning goal', 'Objetivo')}</b><p>{t('Verantwortung für ein Tier übernehmen und wissen, was ein Pferd jeden Tag braucht.', 'Taking responsibility for an animal and knowing what a horse needs every day.', 'Hacerse responsable de un animal y saber qué necesita un caballo cada día.')}</p></div>
    <div class="reihe"><a class="btn dunkel" href="{store('pf', l)}">{t('Im App Store', 'App Store', 'App Store')}</a><a class="btn rand" href="{GP}">{t('Bei Google Play', 'Google Play', 'Google Play')}</a></div>
    {qr(l, 'pf')}
  </div>
  <div class="schau p">{film(l)}</div>
</section>
<section class="weiss"><div class="breit ab">
  <p class="ober">{t('Bilder aus dem Spiel', 'Pictures from the game', 'Imágenes del juego')}</p><h2>{t('Ein Tag auf dem Hof', 'A day on the farm', 'Un día en la granja')}</h2>
  <div class="galerie" tabindex="0" role="group" aria-label="{t('Bilder, zum Wischen', 'Pictures, swipe', 'Imágenes, desliza')}">{''.join(f'<figure>{bild(l, "pf-" + n, x[I[l]])}<figcaption>{x[I[l]]}</figcaption></figure>' for n, x in gal)}</div>
  <p class="klein">{t('Echte Bilder aus dem Spiel. ' + KI[0] + '.', 'Real pictures from the game. ' + KI[1] + '.', 'Imágenes reales del juego. ' + KI[2] + '.')}</p>
</div></section>
<section class="breit ab grund">
  <p class="ober">{t('Die Pferde', 'The horses', 'Los caballos')}</p><h2>{t('Sechs Pferde, sechs Rassen', 'Six horses, six breeds', 'Seis caballos, seis razas')}</h2>
  <div class="pferde">{''.join(f'<div><img src="{p}img/pferde/{n.lower()}.webp" alt=""><b>{n}</b><span>{r[I[l]]}</span>' + (f'<br><i class="gratis" style="font-style:normal">{G}</i>' if f else '') + '</div>' for n, r, f in pf)}</div>
  <p style="margin-top:26px"><a class="btn rand" href="pferderassen.html">{t('Pferderassen und Rätsel', 'Horse breeds and puzzle', 'Razas de caballos y acertijo')}</a></p>
</section>
<section class="weiss"><div class="breit ab">
  <h2>{t('Was ist gratis, was ist in der Vollversion?', 'What is free, what is in the full version?', '¿Qué es gratis y qué incluye la versión completa?')}</h2>
  <div class="zwei">
    <div class="feld b"><h3>{t('Gratis', 'Free', 'Gratis')}</h3><ul class="liste">{''.join(f'<li>{x}</li>' for x in t(['Hella und Fernanda', 'Füttern und tränken', 'Hufe auskratzen', 'Waschen und striegeln', 'Das Fohlen Sunny'], ['Hella and Fernanda', 'Feeding and watering', 'Picking out hooves', 'Washing and grooming', 'Sunny the foal'], ['Hella y Fernanda', 'Dar de comer y de beber', 'Limpiar los cascos', 'Lavar y cepillar', 'El potrillo Sunny']))}</ul></div>
    <div class="feld a"><h3>{t('Vollversion, einmalig', 'Full version, one payment', 'Versión completa, un solo pago')}</h3><ul class="liste">{''.join(f'<li>{x}</li>' for x in t(['Alle sechs Pferde und das zweite Fohlen', 'Ausreiten, Turnier und Hofrennen', 'Reithalle mit Hufschlagfiguren und Voltigieren', 'Eigenes Reiterkind', 'Mähne flechten und schmücken', 'Hufschmiedin, Tierärztin, Weide und Hofladen', 'Alle späteren Erweiterungen'], ['All six horses and the second foal', 'Rides, shows and farm races', 'Riding arena with school figures and vaulting', 'Your own rider', 'Braiding and decorating manes', 'Farrier, vet, field and farm shop', 'All later additions'], ['Los seis caballos y el segundo potrillo', 'Paseos, concursos y carreras en la granja', 'Picadero con figuras y volteo', 'Tu propio jinete', 'Trenzar y decorar las crines', 'Herradora, veterinaria, prado y tienda', 'Todas las ampliaciones futuras']))}</ul></div>
  </div>
  <div class="feld c bald" style="margin-top:24px"><h3>{t('Bald im Spiel', 'Coming soon', 'Próximamente')}</h3><p>{t('Daran arbeiten wir gerade. Das ist noch nicht im Spiel:', 'We are working on this. It is not in the game yet:', 'Estamos trabajando en ello. Todavía no está en el juego:')}</p><ul class="liste">{''.join(f'<li>{x}</li>' for x in t(['Kutsche fahren, mit Anspannen', 'Zähne putzen und pflegen beim Pferd', 'Fragerunden rund ums Pferd', 'Das Pferd satteln und durch den Stall hinausführen'], ['Driving a carriage, including harnessing', 'Looking after a horse’s teeth', 'Question rounds all about horses', 'Saddling the horse and leading it out through the stable'], ['Conducir un carruaje y enganchar el caballo', 'Cuidar los dientes del caballo', 'Rondas de preguntas sobre caballos', 'Ensillar el caballo y sacarlo del establo']))}</ul></div>
</div></section>
<section class="breit ab grund" style="padding-bottom:0"><p class="ober">{t('Gratis für Eltern', 'Free for parents', 'Gratis para familias')}</p><h2>{t('Pferde zum Ausdrucken', 'Horses to print', 'Caballos para imprimir')}</h2>{druckkarten(l, ('pflegeplan', 'ausmalbilder'))}</section>
<section class="breit ab grund"><h2>{t('Fragen von Eltern', 'Questions from parents', 'Preguntas de las familias')}</h2>{fragen(alle_fragen(l))}</section>'''
    seite(l, 'pferdehof.html', t(*PF) + ' – MaWiSys', t('Pferde pflegen, ausreiten und voltigieren: ein ruhiges Spiel für Kinder von 4 bis 8 Jahren. Ohne Werbung, ohne Abo.', 'Caring for horses, riding and vaulting: a calm game for children aged 4 to 8. No ads, no subscription.', 'Cuidar caballos, pasear y hacer volteo: un juego tranquilo para niños de 4 a 8 años. Sin anuncios ni suscripción.'), c)

# ---------------------------------------------------------------- Schlaubergen
def schlaubergen(l):
    t = lambda *a: a[I[l]]; p = '' if l == 'de' else '../'
    H = [('ida', ('Idas Backstube', 'Ida’s Bakery', 'Panadería de Ida'), ('Backwaren zählen, Preise rechnen, Wechselgeld geben', 'Counting baked goods, adding prices, giving change', 'Contar panes, sumar precios, dar el cambio'), 1),
         ('wasti', ('Naschstand', 'Sweet Shop', 'Golosinas'), ('Mit Taschengeld umgehen und sparen', 'Handling pocket money and saving', 'Manejar la paga y ahorrar'), 1),
         ('bummel', ('Rathaus', 'Town Hall', 'Ayuntamiento'), ('Die Uhr lesen', 'Telling the time', 'Leer la hora'), 0),
         ('fina', ('Arztpraxis', 'Doctor', 'Consulta'), ('Erste Hilfe bei kleinen Unfällen', 'First aid for little accidents', 'Primeros auxilios para pequeños accidentes'), 0),
         ('kapi', ('Kapis Obst &amp; Gemüse', 'Kapi’s Fruit &amp; Veg', 'Frutería de Kapi'), ('Mehr und weniger vergleichen', 'Comparing more and fewer', 'Comparar más y menos'), 0),
         ('pino', ('Pinos Werkstatt', 'Pino’s Workshop', 'Taller de Pino'), ('Formen und Muster', 'Shapes and patterns', 'Formas y series'), 0),
         ('oki', ('Okis Kickerwiese', 'Oki’s Football Pitch', 'Campo de Oki'), ('Tore zählen und Elfmeter schießen', 'Counting goals and taking penalties', 'Contar goles y tirar penaltis'), 0),
         ('lotti', ('Lottis Eisdiele', 'Lotti’s Ice Cream', 'Heladería de Lotti'), ('Gerecht teilen', 'Sharing fairly', 'Repartir de forma justa'), 0),
         ('ingo', ('Hotel', 'Hotel', 'Hotel'), ('Wochentage, Kalender, Koffer packen', 'Days of the week, calendar, packing a suitcase', 'Días de la semana, calendario, hacer la maleta'), 0),
         ('polli', ('Verkehrsschule', 'Road Safety', 'Educación vial'), ('Ampel, Zebrastreifen und Schilder', 'Traffic lights, zebra crossings and signs', 'Semáforo, paso de cebra y señales'), 0),
         ('emil', ('Wertstoffhof', 'Recycling Yard', 'Punto limpio'), ('Müll trennen und zählen', 'Sorting and counting rubbish', 'Separar y contar la basura'), 0),
         ('frieda', ('Park', 'Park', 'Parque'), ('Gefühle benennen und gerecht teilen', 'Naming feelings and sharing fairly', 'Poner nombre a las emociones y repartir'), 0),
         ('tilda', ('Bücherei', 'Library', 'Biblioteca'), ('Zählen, Zahlenreihen, Wochentage', 'Counting, number patterns, days of the week', 'Contar, series de números, días de la semana'), 0),
         ('rocco', ('Feuerwache', 'Fire Station', 'Bomberos'), ('Sicher handeln, wenn es brennt', 'Acting safely when there is a fire', 'Actuar con seguridad si hay fuego'), 0),
         ('mo', ('Gärtnerei', 'Garden Centre', 'Vivero'), ('Obst, Gemüse und was man nie essen darf', 'Fruit, vegetables and what you must never eat', 'Frutas, verduras y lo que no se debe comer nunca'), 0),
         ('kamil', ('Malatelier', 'Art Studio', 'Estudio de arte'), ('Farben mischen, Formen und Muster', 'Mixing colours, shapes and patterns', 'Mezclar colores, formas y series'), 0),
         ('kira', ('Musikpavillon', 'Bandstand', 'Quiosco de música'), ('Laut und leise, Takte, Rücksicht', 'Loud and quiet, beats, being considerate', 'Fuerte y suave, compases, respeto'), 0),
         ('polli', ('Eisbahn', 'Ice Rink', 'Pista de hielo'), ('Paare bilden, Runden rechnen, aufeinander achten', 'Making pairs, working out laps, looking out for each other', 'Formar parejas, calcular vueltas, cuidar de los demás'), 0)]
    gal = [('dorf', ('Der Dorfplatz: Wohin gehst du heute?', 'The village square: where to today?', 'La plaza: ¿adónde vas hoy?')), ('geld', ('Was kann ich mir für 3 Euro kaufen?', 'What can I buy with 3 euros?', '¿Qué puedo comprar con 3 euros?')), ('uhr', ('Die Uhr lesen mit Bürgermeister Bummel', 'Telling the time with Mayor Bummel', 'Leer la hora con el alcalde Bummel')),
           ('erstehilfe', ('Aufgeschürftes Knie: Was machst du zuerst?', 'A grazed knee: what do you do first?', 'Una rodilla raspada: ¿qué haces primero?')), ('buecher', ('Zusammenzählen in der Bücherei', 'Adding up in the library', 'Sumar en la biblioteca')), ('muell', ('Was kommt in welche Tonne?', 'What goes in which bin?', '¿Qué va en cada cubo?')),
           ('farben', ('Farben mischen im Malatelier', 'Mixing colours in the art studio', 'Mezclar colores en el estudio')), ('eisbahn', ('Zählen auf der Eisbahn', 'Counting at the ice rink', 'Contar en la pista de hielo')), ('park', ('Am Park warten weitere Häuser', 'More houses wait by the park', 'Más casas junto al parque'))]
    c = f'''<p class="brot breit"><a href="index.html">← {t('Alle Spiele', 'All games', 'Todos los juegos')}</a></p>
<section class="spieltitel breit">
  <div>
    <div class="app"><img src="{p}img/ic-schlaubergen.webp" alt=""><span>{t('4 bis 8 Jahre · iPhone und iPad', 'Ages 4 to 8 · iPhone and iPad', 'De 4 a 8 años · iPhone y iPad')}</span></div>
    <h1>{t(*SB)}</h1>
    <p class="lauf">{t('Ein Dorf mit 18 Häusern und Plätzen, und in jedem steckt ein eigenes Lernspiel. Dein Kind zählt Brezen, liest die Uhr, teilt Taschengeld ein und lernt Erste Hilfe. Die Aufgaben werden vorgelesen und passen sich von selbst an.', 'A village with 18 houses and places, each with its own learning game. Your child counts pretzels, tells the time, plans pocket money and learns first aid. The tasks are read aloud and adapt by themselves.', 'Un pueblo con 18 casas y lugares, y en cada uno hay un juego distinto. Tu hijo cuenta pretzels, lee la hora, organiza la paga y aprende primeros auxilios. Las tareas se leen en voz alta y se adaptan solas.')}</p>
    <div class="ziel"><b>{t('Lernziel', 'Learning goal', 'Objetivo')}</b><p>{t('Sicher zählen und rechnen und mit Geld umgehen. Fehler werden freundlich erklärt, nie bestraft.', 'Counting and calculating with confidence and handling money. Mistakes are explained kindly, never punished.', 'Contar y calcular con seguridad y manejar dinero. Los errores se explican con cariño, nunca se castigan.')}</p></div>
    <div class="reihe"><a class="btn dunkel" href="{store('sb', l)}">{t('Im App Store', 'App Store', 'App Store')}</a></div>
    {qr(l, 'sb')}
  </div>
  <div class="logobild"><img src="{p}img/{l}/logo-schlaubergen.webp" width="1080" height="838" alt="{t('Schlaubergen, Vorschule und mehr: Raupe Pino, Capybara Kapi, Igel Ida, Waschbär Wasti und Axolotl Lotti stehen vor dem Dorf', 'Schlaubergen, Preschool and More: Pino the caterpillar, Kapi the capybara, Ida the hedgehog, Wasti the raccoon and Lotti the axolotl in front of the village', 'Schlaubergen, Infantil y más: la oruga Pino, la capibara Kapi, la eriza Ida, el mapache Wasti y la ajolote Lotti delante del pueblo')}"><p class="klein">{t('Bild mit KI erstellt', 'Picture created with AI', 'Imagen creada con IA')}</p></div>
</section>
<section class="weiss"><div class="breit ab">
  <p class="ober">{t('Bilder aus dem Spiel', 'Pictures from the game', 'Imágenes del juego')}</p><h2>{t('Ein Spaziergang durchs Dorf', 'A walk through the village', 'Un paseo por el pueblo')}</h2>
  <div class="galerie" tabindex="0" role="group" aria-label="{t('Bilder, zum Wischen', 'Pictures, swipe', 'Imágenes, desliza')}">{''.join(f'<figure>{bild(l, "sb-" + n, x[I[l]])}<figcaption>{x[I[l]]}</figcaption></figure>' for n, x in gal)}</div>
  <p class="klein">{t('Echte Bilder aus dem Spiel. ' + KI[0] + '.', 'Real pictures from the game. ' + KI[1] + '.', 'Imágenes reales del juego. ' + KI[2] + '.')}</p>
</div></section>
<section class="breit ab grund">
  <p class="ober">{t('Die Häuser', 'The houses', 'Las casas')}</p><h2>{t('Wer wohnt wo, und was gibt es dort zu lernen?', 'Who lives where, and what is there to learn?', '¿Quién vive dónde y qué se aprende allí?')}</h2>
  <div class="haeuser">{''.join(f'<div class="haus"><img src="{p}img/tiere/{f}.webp" alt=""><div><b>{n[I[l]]}</b><span>{x[I[l]]}</span>' + (f'<span class="gratis">{t("gratis", "free", "gratis")}</span>' if g else '') + '</div></div>' for f, n, x, g in H)}</div>
</section>
<section class="weiss"><div class="breit ab">
  <h2>{t('Was ist gratis, was ist in der Vollversion?', 'What is free, what is in the full version?', '¿Qué es gratis y qué incluye la versión completa?')}</h2>
  <div class="zwei">
    <div class="feld b"><h3>{t('Gratis', 'Free', 'Gratis')}</h3><ul class="liste">{''.join(f'<li>{x}</li>' for x in t(['Idas Backstube und Wastis Naschstand in allen Altersgruppen', 'In der jüngsten Altersgruppe „Kleine Bäcker“ sogar das ganze Dorf'], ['Ida’s Bakery and Wasti’s Sweet Shop in all age groups', 'In the youngest age group, “Little bakers”, even the whole village'], ['La panadería de Ida y el puesto de dulces de Wasti en todos los grupos de edad', 'En el grupo más pequeño, «Pequeños panaderos», incluso todo el pueblo']))}</ul></div>
    <div class="feld a"><h3>{t('Vollversion, einmalig', 'Full version, one payment', 'Versión completa, un solo pago')}</h3><ul class="liste">{''.join(f'<li>{x}</li>' for x in t(['Alle anderen Häuser im Dorf in allen Altersgruppen', 'Alle künftigen Häuser', 'Gilt bei Apple über die Familienfreigabe für die ganze Familie'], ['All other houses in the village in all age groups', 'All future houses', 'With Apple Family Sharing it works for the whole family'], ['Todas las demás casas del pueblo en todos los grupos de edad', 'Todas las casas futuras', 'Con En familia de Apple sirve para toda la familia']))}</ul>{'<p style="margin-top:14px"><b>' + t(*PREIS_SB) + '</b></p>' if PREIS_SB[0] else ''}</div>
  </div>
  <div class="feld c bald" style="margin-top:24px"><h3>{t('Bald im Spiel', 'Coming soon', 'Próximamente')}</h3><p>{t('Daran arbeiten wir gerade. Das ist noch nicht im Spiel:', 'We are working on this. It is not in the game yet:', 'Estamos trabajando en ello. Todavía no está en el juego:')}</p><ul class="liste"><li>{t('Ein Restaurant, in dem Kinder Tischmanieren üben', 'A restaurant where children practise table manners', 'Un restaurante donde practicar buenos modales en la mesa')}</li></ul></div>
</div></section>
<section class="breit ab grund" style="padding-bottom:0"><p class="ober">{t('Gratis für Eltern', 'Free for parents', 'Gratis para familias')}</p><h2>{t('Rechnen, malen, basteln', 'Maths, colouring, crafts', 'Cuentas, dibujos y manualidades')}</h2>{druckkarten(l, ('dorf', 'sparplan', 'rechenblatt', 'tiere', 'figuren'))}</section>
<section class="breit ab grund"><h2>{t('Fragen von Eltern', 'Questions from parents', 'Preguntas de las familias')}</h2>{fragen(alle_fragen(l))}</section>'''
    seite(l, 'schlaubergen.html', t(*SB) + ' – MaWiSys', t('Zählen, rechnen, Uhr lesen und mit Geld umgehen: ein Dorf voller Lernspiele für Kinder von 4 bis 8 Jahren. Ohne Werbung, ohne Abo.', 'Counting, maths, telling the time and handling money: a village full of learning games for children aged 4 to 8. No ads, no subscription.', 'Contar, calcular, leer la hora y manejar dinero: un pueblo lleno de juegos para niños de 4 a 8 años. Sin anuncios ni suscripción.'), c)

# ---------------------------------------------------------------- Spiele für Große
# Altersfreigabe: nachgesehen in der Google Play Console am 29.12.2026 (USK, PEGI). Bilder: bau/spielbilder.py
GR = {
 'kw': dict(datei='kawumm', name=('Kawumm! Bomben-Labyrinth', 'Kawumm! Bomb &amp; Maze Game', 'Kawumm! Laberinto de bombas'), usk=6, pegi=7, quer=0,
   fuer=('Für Jugendliche und Erwachsene', 'For teens and adults', 'Para jóvenes y adultos'),
   text=('Leg Bomben, spreng Kisten und sei der letzte Roboter auf dem Feld. 100 Level in 10 Welten warten, am Ende jeder Welt ein Boss mit Krone. Wer mag, tritt im freien Spiel gegen drei Roboter an.',
         'Place bombs, blow up crates and be the last robot standing. There are 100 levels in 10 worlds, each ending with a boss wearing a crown. If you like, take on three robots in free play.',
         'Pon bombas, vuela cajas y sé el último robot en pie. Te esperan 100 niveles en 10 mundos, con un jefe con corona al final de cada uno. Y en el juego libre te enfrentas a tres robots.'),
   geld=('Alle 100 Level sind kostenlos. Werbevideos gibt es nur, wenn du selbst eines für Münzen startest. Münzen und ein Münzverdoppler lassen sich kaufen, ohne Abo.', 'All 100 levels are free. There are video ads only when you start one for coins yourself. Coins and a coin doubler can be bought, no subscription.', 'Los 100 niveles son gratis. Solo hay anuncios en vídeo si tú inicias uno para conseguir monedas. Se pueden comprar monedas y un duplicador, sin suscripción.'),
   bild=[('Explosionen im Bomben-Labyrinth', 'Explosions in the bomb maze', 'Explosiones en el laberinto'), ('Kampf gegen einen Boss mit Krone', 'Fighting a boss with a crown', 'Combate contra un jefe con corona'), ('Die Neon-Stadt, eine der zehn Welten', 'Neon City, one of the ten worlds', 'La ciudad de neón, uno de los diez mundos'), ('Bonusrunde mit Münzregen', 'Bonus round with coin rain', 'Ronda extra con lluvia de monedas'), ('Levelkarte mit drei Sternen je Level', 'Level map with three stars per level', 'Mapa de niveles con tres estrellas por nivel')]),
 'bo': dict(datei='boxbert', name=('Boxbert: Kisten-Rätsel', 'Boxbert: Box Logic Puzzle', 'Boxbert: Puzzle de lógica'), usk=0, pegi=3, quer=0,
   fuer=('Zum Knobeln für alle', 'Brain teasers for everyone', 'Para pensar, para todos'),
   text=('Boxbert ist ein Gabelstapler mit Köpfchen: Er schiebt jede Kiste auf ihre Markierung, ziehen kann er nicht. Los geht es mit 120 lösbaren Rätseln, alle 14 Tage kommen zehn neue dazu. Mit dem Level-Editor baust du eigene Rätsel und teilst sie als Code.',
         'Boxbert is a forklift with brains: he pushes every crate onto its marker, but he can’t pull. It starts with 120 solvable puzzles, and ten new ones arrive every 14 days. In the level editor you build your own puzzles and share them as a code.',
         'Boxbert es una carretilla con cabeza: empuja cada caja hasta su marca, pero no puede tirar de ellas. Empieza con 120 puzles con solución y cada 14 días llegan diez nuevos. En el editor creas tus propios puzles y los compartes con un código.'),
   geld=('36 Level sind kostenlos. Weitere Hallen gibt es einzeln oder im Komplettpaket, ohne Abo. Boxbert ist ohne Werbung und erfasst keine Daten.', '36 levels are free. More halls are available individually or as a complete bundle, no subscription. Boxbert has no ads and collects no data.', '36 niveles son gratis. Hay más naves por separado o en un paquete completo, sin suscripción. Boxbert no tiene anuncios ni recopila datos.'),
   bild=[('Kisten schieben am Hafen', 'Pushing crates at the harbour', 'Empujar cajas en el puerto'), ('Ein Rätsel in der Lagerhalle', 'A puzzle in the warehouse', 'Un puzle en el almacén'), ('Der Golfplatz mit Wasser und Bunkern', 'The golf course with water and bunkers', 'El campo de golf con agua y búnkeres'), ('Hilde und Boxbert erzählen eine Geschichte', 'Hilde and Boxbert tell a story', 'Hilde y Boxbert cuentan una historia'), ('Eigene Level bauen im Editor', 'Building your own levels in the editor', 'Crear niveles propios en el editor')]),
 'go': dict(datei='golemball', name=('Golemball: Retro Ballspiel', 'Golemball: Brick Breaker', 'Golemball: Juego de bolas'), usk=6, pegi=3, quer=0,
   fuer=('Retro-Spaß für Groß und Klein', 'Retro fun for all ages', 'Diversión retro para grandes y pequeños'),
   text=('Lenk die Planke mit dem Finger, schick den Ball gegen die Mauer und räum Level für Level ab. 210 Level in vier Welten, jedes mit eigenem Bild aus Ziegeln. Am Ende jeder Welt wartet ein Golem mit Ziegelrüstung.',
         'Steer the paddle with your finger, send the ball into the wall and clear level after level. There are 210 levels in four worlds, each one a picture made of bricks. A golem in brick armour waits at the end of every world.',
         'Mueve la pala con el dedo, lanza la bola contra el muro y despeja nivel tras nivel. Hay 210 niveles en cuatro mundos, cada uno con su dibujo de ladrillos. Al final de cada mundo espera un gólem con armadura de ladrillos.'),
   geld=('Die ersten 10 Level sind kostenlos, die Vollversion kaufst du einmalig, ohne Abo. Werbevideos gibt es nur, wenn du selbst eines für eine Belohnung startest.', 'The first 10 levels are free; you buy the full version once, no subscription. There are video ads only when you start one for a reward yourself.', 'Los 10 primeros niveles son gratis; la versión completa se compra una sola vez, sin suscripción. Solo hay anuncios en vídeo si tú inicias uno a cambio de una recompensa.'),
   bild=[('Kampf gegen den ersten Golem', 'Fighting the first golem', 'Combate contra el primer gólem'), ('Eine Pyramide aus Ziegeln', 'A pyramid made of bricks', 'Una pirámide de ladrillos'), ('Die Unterwelt, eine der vier Welten', 'The Underworld, one of the four worlds', 'El inframundo, uno de los cuatro mundos'), ('Bonusrunde mit Brockis Rad', 'Bonus round with Brocki’s wheel', 'Ronda extra con la ruleta de Brocki'), ('Duell gegen Brocki', 'Duel against Brocki', 'Duelo contra Brocki')]),
 'ga': dict(datei='gassenfaeuste', name=('Gassenfäuste: Kampfspiel', 'Gassenfäuste: Fighting Game', 'Gassenfäuste: Juego de peleas'), usk=12, pegi=7, quer=1,
   fuer=('Für Jugendliche und Erwachsene, kein Kinderspiel', 'For teens and adults, not a children’s game', 'Para jóvenes y adultos, no es un juego infantil'),
   text=('Die Stahlhunde haben eure Boxhalle zerlegt, jetzt holt ihr sie euch: vom Hafen bis in die letzte U-Bahn. Zwölf Kämpfer mit eigenem Stil, fünf Missionen und fünf Bosse, im Stil alter Spielautomaten. Allein oder zu zweit an einem Gerät. Enthält Comic-Gewalt.',
         'The Steel Dogs trashed your boxing gym, now you take the fight to them: from the harbour to the last train of the night. Twelve fighters with their own style, five missions and five bosses, in the spirit of old arcade machines. Solo or for two on one device. Contains cartoon violence.',
         'Los Steel Dogs han destrozado vuestro gimnasio y ahora os toca a vosotros: del puerto al último metro de la noche. Doce luchadores con su propio estilo, cinco misiones y cinco jefes, al estilo de las viejas máquinas arcade. Solo o entre dos en un dispositivo. Contiene violencia de cómic.'),
   geld=('Mission 1 ist kostenlos, die Vollversion kaufst du einmalig, ohne Abo. Ohne Kauf kannst du nach einem K. o. freiwillig ein Werbevideo ansehen und weiterkämpfen. Ein Kostüm-Paket gibt es extra.', 'Mission 1 is free; you buy the full version once, no subscription. Without a purchase you can choose to watch a video ad after a knockout and keep fighting. A costume pack is sold separately.', 'La misión 1 es gratis; la versión completa se compra una sola vez, sin suscripción. Sin comprar, puedes ver voluntariamente un anuncio en vídeo tras un KO y seguir luchando. Hay un paquete de trajes aparte.'),
   bild=[('Kampf am Hafen bei Sonnenuntergang', 'Fight at the harbour at sunset', 'Pelea en el puerto al atardecer'), ('Mission im Stadion', 'Mission in the stadium', 'Misión en el estadio'), ('Zu zweit an einem Gerät', 'Two players on one device', 'Dos jugadores en un dispositivo'), ('Kampf in der U-Bahn-Station', 'Fight in the underground station', 'Pelea en la estación de metro'), ('Das Titelbild', 'The title screen', 'La pantalla de título')]),
}
def grosses(l, k):
    t = lambda *a: a[I[l]]; p = '' if l == 'de' else '../'; g = GR[k]; x = lambda n: g[n][I[l]]
    def im(n, faul=True):
        from PIL import Image
        w, h = Image.open(W / f'img/{l}/{k}-{n}.webp').size
        return f'<img src="{p}img/{l}/{k}-{n}.webp" width="{w}" height="{h}" alt="{html.escape(g["bild"][n-1][I[l]])}"' + (' loading="lazy"' if faul else '') + '>'
    alter = t('Freigabe bei Google Play: USK ' + ('0' if g['usk'] == 0 else f'ab {g["usk"]}'), f'Google Play rating: PEGI {g["pegi"]}', f'Clasificación en Google Play: PEGI {g["pegi"]}')
    c = f"""<div class="buehne2"><p class="brot breit"><a href="index.html#grosse">← {t('Alle Spiele', 'All games', 'Todos los juegos')}</a></p>
<section class="spieltitel breit">
  <div>
    <div class="app"><img src="{p}img/ic-{g['datei']}.webp" alt=""><span>{x('fuer')}<br>{alter}</span></div>
    <h1>{x('name')}</h1>
    <p class="lauf">{x('text')}</p>
    <div class="reihe"><a class="btn gelb" href="{store(k, l)}">{t('Im App Store', 'App Store', 'App Store')}</a><a class="btn hell" href="{GOO % g['datei']}">{t('Bei Google Play', 'Google Play', 'Google Play')}</a></div>
    {qr(l, k)}
  </div>
  <div class="gb{' quer' if g['quer'] else ''}">{im(1, False)}</div>
</section></div>
<section class="weiss"><div class="breit ab">
  <p class="ober">{t('Bilder aus dem Spiel', 'Pictures from the game', 'Imágenes del juego')}</p><h2>{t('So sieht es aus', 'What it looks like', 'Así es el juego')}</h2>
  <div class="galerie hoch{' quer' if g['quer'] else ''}" tabindex="0" role="group" aria-label="{t('Bilder, zum Wischen', 'Pictures, swipe', 'Imágenes, desliza')}">{''.join(f'<figure>{im(n)}<figcaption>{g["bild"][n-1][I[l]]}</figcaption></figure>' for n in range(2, 6))}</div>
  <p class="klein">{t('Echte Bilder aus dem Spiel, auf Handy und iPad.', 'Real pictures from the game, on phone and iPad.', 'Imágenes reales del juego, en móvil y iPad.')}</p>
</div></section>
<section class="breit ab grund"><div class="zwei" style="margin-top:0">
  <div class="feld a"><h3>{t('Was kostet es?', 'What does it cost?', '¿Cuánto cuesta?')}</h3><p>{x('geld')}</p></div>
  <div class="feld b"><h3>{t('Gut zu wissen', 'Good to know', 'Bueno saberlo')}</h3><p>{t('Läuft auf iPhone, iPad, Android-Handys und Android-Tablets, auch ohne Internet und ohne Konto. Sprachen: Deutsch, Englisch und Spanisch.', 'Runs on iPhone, iPad, Android phones and Android tablets, also without internet and without an account. Languages: English, German and Spanish.', 'Funciona en iPhone, iPad, móviles y tabletas Android, también sin internet y sin cuenta. Idiomas: español, inglés y alemán.')}</p><p><a href="hilfe.html#{g['datei']}">{t('Hilfe zum Spiel', 'Help with the game', 'Ayuda con el juego')}</a> · <a href="datenschutz.html#{g['datei']}">{t('Datenschutz', 'Privacy', 'Privacidad')}</a> · <a href="neuigkeiten.html#{g['datei']}">{t('Neuigkeiten', 'News', 'Novedades')}</a></p></div>
</div></section>"""
    satz = re.match(r'.*?[.](?= |$)', x('text'))[0]
    seite(l, g['datei'] + '.html', x('name') + ' – MaWiSys', satz + ' ' + t('Für Handy und Tablet, auch offline.', 'For phone and tablet, offline too.', 'Para móvil y tableta, también sin conexión.'), c)

# ---------------------------------------------------------------- Zum Ausdrucken
def ausdrucken(l):
    t = lambda *a: a[I[l]]
    ab = lambda o, h, x, n, k: f'<section class="{k}"><div class="breit ab"><p class="ober">{o}</p><h2>{h}</h2><p class="lauf" style="margin-top:14px;max-width:720px">{x}</p>{druckkarten(l, n)}</div></section>'
    c = f"""<p class="brot breit"><a href="index.html">← {t('Startseite', 'Home', 'Inicio')}</a></p>
<section class="breit" style="padding-top:26px;padding-bottom:50px">
  <p class="schild">{t('Gratis für Eltern', 'Free for parents', 'Gratis para familias')}</p>
  <h1>{t('Zum Ausdrucken', 'Printables', 'Para imprimir')}</h1>
  <p class="lauf" style="margin-top:18px;font-size:20px;max-width:720px">{t('Etwas für den Kühlschrank: Pferde und Tiere ausmalen, einen Pflege-Plan abhaken, rechnen und Figuren basteln. Ohne Anmeldung, auf A4 und bis auf die Figuren in Schwarz-Weiß, damit es wenig Tinte braucht.', 'Something for the fridge door: colour in horses and animals, tick off a care plan, do sums and make characters. No sign-up, on A4 and, apart from the characters, in black and white to save ink.', 'Algo para la puerta de la nevera: colorear caballos y animales, marcar un plan de cuidados, hacer cuentas y recortar figuras. Sin registro, en A4 y, salvo las figuras, en blanco y negro para gastar poca tinta.')}</p>
</section>
{ab(t(*PF), t('Rund ums Pferd', 'All about horses', 'Todo sobre caballos'), t('Der Plan zeigt, was ein Pferd jeden Tag braucht. Auf den Ausmalbildern sind Hella und Fernanda an Orten aus dem Spiel zu sehen.', 'The plan shows what a horse needs every day. The colouring pages show Hella and Fernanda in places from the game.', 'El plan muestra lo que un caballo necesita cada día. Los dibujos muestran a Hella y Fernanda en lugares del juego.'), ('pflegeplan', 'ausmalbilder'), 'weiss')}
{ab('Schlaubergen', t('Rechnen, malen, basteln', 'Maths, colouring, crafts', 'Cuentas, dibujos y manualidades'), t('Die Rechenblätter haben zwei Stufen: Ida zählt und rechnet bis 10, Wasti bis 20 und mit Geld. Dazu gibt es beide zum Ausmalen und in Farbe zum Ausschneiden.', 'The maths sheets have two levels: Ida counts and calculates up to 10, Wasti up to 20 and with money. Both are also there to colour in, and in colour to cut out.', 'Las fichas tienen dos niveles: Ida cuenta y calcula hasta 10; Wasti, hasta 20 y con dinero. Además, los dos para colorear y, en color, para recortar.'), ('dorf', 'sparplan', 'rechenblatt', 'tiere', 'figuren'), 'grund')}
<section class="breit" style="padding-bottom:20px"><p class="klein">{t('Zuhause, in Kita und Schule dürft ihr alles kostenlos ausdrucken, kopieren und weitergeben. Bitte nicht verkaufen.', 'At home, in nursery and at school you may print, copy and share everything for free. Please don’t sell it.', 'En casa, en la guardería y en el colegio podéis imprimir, copiar y compartir todo gratis. Por favor, no lo vendáis.')}</p></section>
{spendenkarte(l)}"""
    seite(l, 'ausdrucken.html', t('Zum Ausdrucken: Pferde und Rechnen – MaWiSys', 'Printables: horses and maths – MaWiSys', 'Para imprimir: caballos y cuentas – MaWiSys'), t('Kostenlose Vorlagen für Kinder: Ausmalbilder, Figuren zum Ausschneiden, Pflege-Plan fürs Pferd und Rechenblätter bis 20. Ohne Anmeldung.', 'Free printables for children: colouring pages, cut-out characters, a horse care plan and maths sheets up to 20. No sign-up.', 'Fichas gratis para niños: dibujos para colorear, figuras para recortar, plan de cuidados del caballo y cuentas hasta 20. Sin registro.'), c)

# ---------------------------------------------------------------- Entwickler unterstützen (freiwillig, nur für Erwachsene)
HERZ = '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M12 21C5 15 2 11 2 7.500A5 5 0 0 1 12 6a5 5 0 0 1 10 1.500C22 11 19 15 12 21z"/></svg>'
def spendenkarte(l):
    if not MITSPENDE: return ''
    t = lambda *a: a[I[l]]
    return f'''<section class="breit" style="padding-top:20px;padding-bottom:50px"><div class="spende"><div><p class="ober">{t('Für Eltern', 'For parents', 'Para familias')}</p><h2>{t('Gefällt euch, was wir machen?', 'Do you like what we make?', '¿Os gusta lo que hacemos?')}</h2><p class="lauf">{t('Die Vorlagen sind und bleiben kostenlos. Wer möchte, kann den Entwickler freiwillig unterstützen.', 'The printables are free and stay free. If you like, you can support the developer voluntarily.', 'Las fichas son y seguirán siendo gratis. Quien quiera puede apoyar al desarrollador de forma voluntaria.')}</p></div><a class="btn dunkel" href="unterstuetzen.html">{HERZ}{t('Spende für den Entwickler', 'Donate to the developer', 'Donar al desarrollador')}</a></div></section>'''
def unterstuetzen(l):
    ziel = W / 'unterstuetzen.html' if l == 'de' else W / l / 'unterstuetzen.html'
    if not MITSPENDE: ziel.unlink(missing_ok=True); return
    t = lambda *a: a[I[l]]
    knopf = f'<a class="btn gelb" href="{SPENDE}" rel="noopener">{HERZ}{t("Mit PayPal spenden", "Donate with PayPal", "Donar con PayPal")}</a>' if SPENDE else f'<span class="btn gelb">{HERZ}{t("Mit PayPal spenden", "Donate with PayPal", "Donar con PayPal")}</span><p class="klein">{t("Vorschau: Der Bezahl-Link fehlt noch.", "Preview: the payment link is still missing.", "Vista previa: falta el enlace de pago.")}</p>'
    feld = lambda k, h, x: f'<div class="feld {k}"><h3>{h}</h3><p>{x}</p></div>'
    c = f'''<p class="brot breit"><a href="index.html">← {t('Startseite', 'Home', 'Inicio')}</a></p>
<section class="breit" style="padding-top:26px;padding-bottom:40px">
  <p class="schild">{t('Nur für Erwachsene', 'For adults only', 'Solo para adultos')}</p>
  <h1>{t('Spende für den Entwickler', 'Donate to the developer', 'Donar al desarrollador')}</h1>
  <p class="lauf" style="margin-top:18px;font-size:20px;max-width:720px">{t('Hinter MaWiSys steht ein einzelner Entwickler: Marco aus Augsburg. Wenn euch die Spiele oder die Vorlagen zum Ausdrucken gefallen, könnt ihr seine Arbeit freiwillig unterstützen. Den Betrag bestimmt ihr selbst.', 'Behind MaWiSys is a single developer: Marco from Augsburg, Germany. If you like the games or the printables, you can support his work voluntarily. You choose the amount.', 'Detrás de MaWiSys hay un solo desarrollador: Marco, de Augsburgo (Alemania). Si os gustan los juegos o las fichas para imprimir, podéis apoyar su trabajo de forma voluntaria. La cantidad la decidís vosotros.')}</p>
  <div style="margin-top:28px">{knopf}</div>
</section>
<section class="weiss"><div class="breit ab"><h2>{t('Gut zu wissen', 'Good to know', 'Conviene saber')}</h2><div class="drei">
{feld('a', t('Ganz freiwillig', 'Entirely voluntary', 'Totalmente voluntario'), t('Alle Vorlagen auf dieser Seite bleiben kostenlos, auch ohne Spende. In den Spielen ändert sich durch eine Spende nichts, sie schaltet auch keine Vollversion frei.', 'All printables on this site stay free, with or without a donation. A donation changes nothing in the games and does not unlock a full version.', 'Todas las fichas de esta página siguen siendo gratis, con o sin donación. Una donación no cambia nada en los juegos ni desbloquea la versión completa.'))}
{feld('b', t('Keine Spendenquittung', 'No tax receipt', 'Sin certificado fiscal'), t('MaWiSys ist kein gemeinnütziger Verein. Die Unterstützung geht direkt an den Entwickler und lässt sich nicht von der Steuer absetzen.', 'MaWiSys is not a charity. Your support goes directly to the developer and is not tax-deductible.', 'MaWiSys no es una entidad benéfica. El apoyo va directamente al desarrollador y no desgrava.'))}
{feld('c', t('So läuft es ab', 'How it works', 'Cómo funciona'), t('Der Knopf öffnet die Seite von PayPal, bezahlt wird dort. Es gilt die Datenschutzerklärung von PayPal. Bitte liebe Kinder: Das ist nur etwas für Erwachsene.', 'The button opens the PayPal website and you pay there. PayPal’s privacy policy applies. Dear children: this is only for grown-ups.', 'El botón abre la página de PayPal y el pago se hace allí. Se aplica la política de privacidad de PayPal. Queridos niños: esto es solo para mayores.'))}
</div></div></section>'''
    seite(l, 'unterstuetzen.html', t('Spende für den Entwickler – MaWiSys', 'Donate to the developer – MaWiSys', 'Donar al desarrollador – MaWiSys'), t('Die Arbeit an den Spielen und Druckvorlagen von MaWiSys freiwillig unterstützen.', 'Voluntarily support the work on the MaWiSys games and printables.', 'Apoya de forma voluntaria el trabajo en los juegos y las fichas de MaWiSys.'), c)

# ---------------------------------------------------------------- Neuigkeiten
# Nur Versionen eintragen, die im Store live sind. Neueste zuerst. (Version, wo, (de, en, es))
DEZ = ('Dezember 2026', 'December 2026', 'Diciembre de 2026')
NEU = [
 ('pferdehof', 'pferdehof', PF, [
   ('2.3.3', 'a', ('Die Hindernisse und Satteldecken sind neu gestaltet, im Winter liegt Schnee darauf. Beim Turnier tragen die Pferde festliche Zöpfe. Alles passt besser auf kleine Handys und große Tablets.', 'The jumps and saddle pads have a new look, with snow on the jumps in winter. Horses wear festive braids at the show. Everything fits better on small phones and large tablets.', 'Los obstáculos y los sudaderos tienen un nuevo aspecto, con nieve en los obstáculos en invierno. En el concurso, los caballos lucen trenzas festivas. Todo se adapta mejor a móviles pequeños y tabletas grandes.')),
   ('2.3.2', 'ag', ('Die Reiterkinder sind jetzt richtig gemalt, mit Gesicht, Reitjacke, Stiefeln und sechs Frisuren. Die Pferde gehen, traben und galoppieren viel natürlicher.', 'The riders are now fully painted, with a face, riding jacket, boots and six hairstyles. The horses walk, trot and canter much more naturally.', 'Los jinetes ahora están pintados de verdad, con cara, chaqueta, botas y seis peinados. Los caballos van al paso, al trote y al galope con mucha más naturalidad.')),
   ('2.3.1', 'ag', ('Text und Stimme lassen sich getrennt einstellen, zum Beispiel deutscher Text mit spanischer Stimme. Jedes Pferd begrüßt dich einmal am Tag auf seine eigene Art.', 'Text and voice can be set separately, for example English text with a Spanish voice. Each horse greets you once a day in its own way.', 'El texto y la voz se ajustan por separado, por ejemplo texto en español con voz en inglés. Cada caballo te saluda una vez al día a su manera.'))]),
 ('schlaubergen', 'schlaubergen', ('Schlaubergen',) * 3, [
   ('1.7.0', 'a', ('Die Tiere bewegen beim Sprechen den Mund und blinzeln auch in ihren Häusern. An der Hotelrezeption begrüßt dich ein neu gemaltes Alpaka. Ein Lautsprecher-Knopf schaltet den Ton auf jeder Seite aus und an.', 'The animals move their mouths when they talk and blink inside their houses too. A newly painted alpaca welcomes you at the hotel. A speaker button turns the sound off and on on every screen.', 'Los animales mueven la boca al hablar y también parpadean en sus casas. En el hotel te recibe una alpaca recién dibujada. Un botón de altavoz apaga y enciende el sonido en cada pantalla.')),
   ('1.6.2', 'a', ('Neu im Elternbereich: der Lernstand zeigt, was dein Kind schon gut kann und was es noch übt. Wastis Naschstand ist jetzt für alle kostenlos.', 'New in the parents’ area: the learning report shows what your child already does well and what still needs practice. Wasti’s Sweet Shop is now free for everyone.', 'Novedad en el área para padres: el progreso muestra lo que tu hijo ya domina y lo que aún practica. El puesto de dulces de Wasti ahora es gratis para todos.')),
   ('1.6.0', 'a', ('Die Eisbahn ist da: Läufer zählen, Paare bilden, Runden ausrechnen und aufeinander achten. Im Winter ist das ganze Dorf verschneit.', 'The ice rink is here: count skaters, make pairs, work out laps and look out for each other. In winter the whole village is covered in snow.', 'Llega la pista de hielo: contar patinadores, formar parejas, calcular vueltas y cuidar de los demás. En invierno todo el pueblo está nevado.'))]),
 ('kawumm', 'kawumm', ('Kawumm!',) * 3, [('1.1.0', 'a', ('Jetzt auch für das iPad, mit größeren Anzeigen und Knöpfen. Kettenreaktionen werden angezeigt. Neues App-Symbol.', 'Now available for iPad, with larger displays and buttons. Chain reactions get a callout. New app icon.', 'Ahora también para iPad, con indicadores y botones más grandes. Se muestran las reacciones en cadena. Nuevo icono.'))]),
 ('boxbert', 'boxbert', ('Boxbert',) * 3, [('1.1.0', 'a', ('Jetzt auch für das iPad, mit größerer Schrift, größeren Knöpfen und größerem Spielfeld.', 'Now available for iPad, with larger text, buttons and playing field.', 'Ahora también para iPad, con texto, botones y tablero más grandes.'))]),
 ('golemball', 'golemball', ('Golemball',) * 3, [('1.0.1', 'a', ('Neues App-Symbol und neues Startbild.', 'New app icon and new launch screen.', 'Nuevo icono y nueva pantalla de inicio.'))]),
 ('gassenfaeuste', 'gassenfaeuste', ('Gassenfäuste',) * 3, [('1.1.0', 'a', ('Jetzt auch für das iPad, mit voller Bildbreite. Neues App-Symbol. Das Bildschirmwackeln beachtet die Einstellung „Bewegung reduzieren“.', 'Now available for iPad, using the full screen width. New app icon. Screen shake respects the Reduce Motion setting.', 'Ahora también para iPad, a pantalla completa. Nuevo icono. El temblor de pantalla respeta el ajuste «Reducir movimiento».'))]),
]
# ---------------------------------------------------------------- Pferderassen
# Fakten geprüft am 29.12.2026 (Zuchtverbände und Rasseporträts, siehe docs/LIZENZEN.md). Größen sind gerundete Richtwerte.
RASSEN = [
 ('hella', 'Hella', ('Haflinger', 'Haflinger', 'Haflinger'), ('Südtirol, Italien', 'South Tyrol, Italy', 'Tirol del Sur, Italia'), (138, 155),
  ('goldbraun, helle Mähne', 'golden brown, pale mane', 'castaño dorado, crin clara'),
  ('Ein trittsicheres Pferd aus den Bergen. Früher trug es Lasten über steile Wege, heute ist es ein beliebtes Familienpferd.', 'A sure-footed horse from the mountains. It once carried loads along steep paths; today it is a popular family horse.', 'Un caballo de montaña de paso seguro. Antes llevaba cargas por caminos empinados; hoy es un caballo familiar muy querido.'),
  ('Alle Haflinger stammen von einem einzigen Hengst ab. Er hieß Folie und kam 1874 zur Welt.', 'All Haflingers descend from a single stallion. His name was Folie and he was born in 1874.', 'Todos los haflinger descienden de un solo semental. Se llamaba Folie y nació en 1874.')),
 ('fernanda', 'Fernanda', ('Friese', 'Friesian', 'Frisón'), ('Friesland, Niederlande', 'Friesland, Netherlands', 'Frisia, Países Bajos'), (155, 175),
  ('fast immer schwarz', 'almost always black', 'casi siempre negro'),
  ('Lange gewellte Mähne, stolzer Hals und viel Behang an den Beinen: Friesen erkennt man sofort. Sie zogen früher Kutschen.', 'A long wavy mane, a proud neck and lots of feathering on the legs: you spot a Friesian at once. They used to pull carriages.', 'Crin larga y ondulada, cuello orgulloso y mucho pelo en las patas: al frisón se le reconoce enseguida. Antes tiraba de carruajes.'),
  ('Vor gut hundert Jahren gab es nur noch wenige Friesenhengste. Züchter haben die Rasse gerettet.', 'About a hundred years ago only a few Friesian stallions were left. Breeders saved the breed.', 'Hace unos cien años quedaban muy pocos sementales frisones. Los criadores salvaron la raza.')),
 ('wolke', 'Wolke', ('Kaltblut', 'Draught horse', 'Caballo de tiro'), ('ganz Europa', 'all over Europe', 'toda Europa'), (150, 195),
  ('alle Farben', 'all colours', 'todos los colores'),
  ('Kaltblut ist keine einzelne Rasse, sondern eine Gruppe von schweren, kräftigen Pferden. Dazu gehören Noriker, Percheron und Shire Horse.', 'Draught horses are not one breed but a group of heavy, strong horses. Noriker, Percheron and Shire belong to it.', 'El caballo de tiro no es una sola raza, sino un grupo de caballos pesados y fuertes, como el noriker, el percherón y el shire.'),
  ('Das Blut ist genauso warm wie bei anderen Pferden. „Kalt“ meint das ruhige Wesen.', 'In German they are called “cold-bloods”. Their blood is just as warm; “cold” means their calm nature.', 'También se les llama de «sangre fría». Su sangre es igual de caliente: «fría» se refiere a su carácter tranquilo.')),
 ('carmen', 'Carmen', ('Andalusier', 'Andalusian', 'Andaluz'), ('Spanien', 'Spain', 'España'), (154, 165),
  ('meistens weiß', 'mostly white', 'casi siempre blanco'),
  ('Ein edles, kluges Pferd mit üppiger Mähne. Andalusier lernen gern und zeigen oft die Hohe Schule der Reitkunst.', 'A noble, clever horse with a thick mane. Andalusians love to learn and often perform classical dressage.', 'Un caballo noble e inteligente de crin abundante. Aprende con gusto y suele lucirse en la alta escuela.'),
  ('Weiße Pferde heißen Schimmel. Als Fohlen sind sie dunkel und werden erst mit den Jahren hell.', 'White horses are called greys. They are born dark and only turn pale over the years.', 'Los caballos blancos se llaman tordos. Nacen oscuros y se aclaran con los años.')),
 ('victoria', 'Victoria', ('Englisches Vollblut', 'Thoroughbred', 'Purasangre inglés'), ('England', 'England', 'Inglaterra'), (157, 173),
  ('meistens braun oder Fuchs', 'mostly bay or chestnut', 'casi siempre castaño o alazán'),
  ('Schlank, schnell und voller Temperament. Das Englische Vollblut wurde für Rennen gezüchtet.', 'Slim, fast and full of energy. The Thoroughbred was bred for racing.', 'Esbelto, rápido y lleno de energía. El purasangre inglés se crio para las carreras.'),
  ('Im Galopp schafft es über 60 Kilometer in der Stunde. So schnell darf ein Auto in der Stadt nicht fahren.', 'At a gallop it reaches more than 60 kilometres (about 40 miles) an hour, faster than cars usually may drive in town.', 'Al galope supera los 60 kilómetros por hora, más de lo que puede ir un coche por la ciudad.')),
 ('amadeus', 'Amadeus', ('Tinker', 'Irish Cob', 'Irish Cob'), ('Irland und Großbritannien', 'Ireland and Great Britain', 'Irlanda y Gran Bretaña'), (128, 160),
  ('oft schwarz-weiß gescheckt', 'often black and white', 'a menudo pío blanco y negro'),
  ('Freundlich, stark und geduldig. Tinker zogen früher die Wohnwagen von fahrenden Familien durch Irland und Großbritannien.', 'Friendly, strong and patient. Cobs used to pull the living wagons of travelling families through Ireland and Great Britain.', 'Amable, fuerte y paciente. Antes tiraba de los carromatos de familias viajeras por Irlanda y Gran Bretaña.'),
  ('Die langen Haare an den Beinen heißen Behang. Sie müssen gut gepflegt werden.', 'The long hair on the legs is called feathering. It needs good care.', 'El pelo largo de las patas se llama cernejas. Necesita buenos cuidados.'))]
def pferderassen(l):
    t = lambda *a: a[I[l]]; p = '' if l == 'de' else '../'; i = I[l]
    m = lambda a: f'{a[0]}–{a[1]} cm'
    karten = ''.join(f'''<article class="rasse" id="{d}"><img src="{p}img/pferde/{d}-gross.webp" width="620" height="548" alt="{r[i]}: {fa[i]}" loading="lazy"><div><h3>{r[i]}</h3><p class="wer2">{t(f'Im Spiel heißt sie {n}.' if n != 'Amadeus' else f'Im Spiel heißt er {n}.', f'In the game the horse is called {n}.', f'En el juego se llama {n}.')}</p><p>{x[i]}</p><p class="wusst"><b>{t('Wusstest du?', 'Did you know?', '¿Sabías que…?')}</b> {w[i]}</p></div></article>''' for d, n, r, h, g, fa, x, w in RASSEN)
    tab = ''.join(f'<tr><th scope="row">{r[i]}</th><td>{h[i]}</td><td>{m(g)}</td><td>{fa[i]}</td></tr>' for d, n, r, h, g, fa, x, w in RASSEN)
    reihe = [5, 0, 1, 3, 4, 2]
    wahl = [(5, 0, 1), (4, 0, 3), (1, 5, 4), (0, 3, 1), (5, 4, 2), (2, 1, 0)]
    daten = html.escape(json.dumps({'r': [r[2][i] for r in RASSEN], 'b': [f'{p}img/pferde/{r[0]}-gross.webp' for r in RASSEN], 'f': [[q, list(w)] for q, w in zip(reihe, wahl)],
        'gut': t('Richtig! Das ist: ', 'Correct! This is: ', '¡Correcto! Es: '), 'nein': t('Noch nicht. Schau noch einmal genau hin.', 'Not yet. Take another close look.', 'Todavía no. Míralo otra vez con atención.'), 'weiter': t('Nächstes Pferd', 'Next horse', 'Siguiente caballo'), 'ende': t('Geschafft! Du kennst jetzt alle sechs.', 'Well done! You know all six now.', '¡Muy bien! Ya conoces a los seis.'), 'neu': t('Noch einmal', 'Play again', 'Otra vez'), 'nr': t('Pferd', 'Horse', 'Caballo'), 'von': t('von', 'of', 'de')}, ensure_ascii=False), quote=True)
    F = t([('Welche Rasse passt zu Kindern?', 'Das hängt weniger von der Rasse ab als vom einzelnen Pferd: Es sollte ruhig, gut ausgebildet und passend groß sein. Am besten entscheidet das eine Reitlehrerin oder ein Reitlehrer.'), ('Was ist der Unterschied zwischen Pony und Pferd?', 'Vor allem die Größe. Bis 148 Zentimeter spricht man im Reitsport von einem Pony, darüber von einem Pferd. Gemessen wird am Widerrist, der höchsten Stelle zwischen Hals und Rücken.'), ('Was bedeuten Warmblut, Kaltblut und Vollblut?', 'Es geht um Körperbau und Wesen, nicht um die Temperatur des Blutes. Kaltblüter sind schwer und ruhig, Vollblüter schlank und schnell, Warmblüter liegen dazwischen und sind typische Reitpferde.')],
          [('Which breed suits children?', 'It depends less on the breed than on the individual horse: it should be calm, well trained and the right size. A riding instructor is the best person to decide.'), ('What is the difference between a pony and a horse?', 'Mainly the height. In equestrian sport, up to 148 centimetres is a pony and anything taller is a horse. It is measured at the withers, the highest point between neck and back.'), ('What do “hot-blood”, “warmblood” and “cold-blood” mean?', 'They describe build and temperament, not the temperature of the blood. Cold-bloods are heavy and calm, Thoroughbreds slim and fast, and warmbloods are in between and make typical riding horses.')],
          [('¿Qué raza es adecuada para niños?', 'Depende menos de la raza que de cada caballo: debe ser tranquilo, estar bien enseñado y tener el tamaño adecuado. Lo mejor es que lo decida una profesora o un profesor de equitación.'), ('¿Qué diferencia hay entre un poni y un caballo?', 'Sobre todo la altura. En la hípica, hasta 148 centímetros es un poni y por encima es un caballo. Se mide en la cruz, el punto más alto entre el cuello y la espalda.'), ('¿Qué significan sangre caliente, templada y fría?', 'Describen la complexión y el carácter, no la temperatura de la sangre. Los de sangre fría son pesados y tranquilos, los purasangres esbeltos y rápidos, y los de sangre templada están en medio y son los típicos caballos de montar.')])
    c = f'''<p class="brot breit"><a href="pferdehof.html">← {t(*PF)}</a></p>
<section class="breit" style="padding-top:26px;padding-bottom:44px"><p class="schild">{t('Für Kinder und Eltern', 'For children and parents', 'Para niños y familias')}</p>
  <h1>{t('Pferderassen kennenlernen', 'Getting to know horse breeds', 'Conoce las razas de caballos')}</h1>
  <p class="lauf" style="margin-top:18px;font-size:20px;max-width:720px">{t('Woran erkennt man einen Friesen? Warum ist Hella so blond? Auf unserem Pferdehof leben sechs ganz verschiedene Pferde. Lest zusammen, was sie besonders macht, und löst am Ende das Rätsel.', 'How do you recognise a Friesian? Why is Hella so blonde? Six very different horses live at our stables. Read together what makes each one special, then solve the puzzle at the end.', '¿Cómo se reconoce a un frisón? ¿Por qué Hella es tan rubia? En nuestros establos viven seis caballos muy distintos. Leed juntos qué tiene de especial cada uno y resolved el acertijo del final.')}</p>
  <div class="reihe" style="margin-top:26px"><a class="btn gelb" href="#raetsel">{t('Gleich zum Rätsel', 'Straight to the puzzle', 'Ir al acertijo')}</a></div></section>
<section class="weiss"><div class="breit ab"><div class="rassen">{karten}</div><p class="klein">{t(*KI)}. {t('Die Pferde sind aus unserem Spiel, echte Pferde sehen immer ein bisschen anders aus.', 'The horses are from our game; real horses always look a little different.', 'Los caballos son de nuestro juego; los de verdad siempre son un poco distintos.')}</p></div></section>
<section class="breit ab"><h2>{t('Alle auf einen Blick', 'All at a glance', 'Todos de un vistazo')}</h2>
  <div class="tabrahmen" tabindex="0" role="group" aria-label="{t('Tabelle, zum Wischen', 'Table, swipe', 'Tabla, desliza')}"><table class="rtab"><thead><tr><th scope="col">{t('Rasse', 'Breed', 'Raza')}</th><th scope="col">{t('Herkunft', 'Origin', 'Origen')}</th><th scope="col">{t('Größe', 'Height', 'Altura')}</th><th scope="col">{t('Farbe', 'Colour', 'Color')}</th></tr></thead><tbody>{tab}</tbody></table></div>
  <p class="klein">{t('Größe bis zum Widerrist, gerundet. Einzelne Pferde können kleiner oder größer sein.', 'Height at the withers, rounded. Individual horses can be smaller or taller.', 'Altura hasta la cruz, redondeada. Cada caballo puede ser más bajo o más alto.')}</p></section>
<section id="raetsel" class="weiss"><div class="breit ab"><p class="ober">{t('Rätsel', 'Puzzle', 'Acertijo')}</p><h2>{t('Welche Rasse ist das?', 'Which breed is this?', '¿Qué raza es?')}</h2>
  <div class="raetsel" data-r="{daten}"><img src="{p}img/pferde/{RASSEN[reihe[0]][0]}-gross.webp" width="620" height="548" alt="{t('Ein Pferd aus dem Spiel', 'A horse from the game', 'Un caballo del juego')}"><div><p class="nr">{t('Pferd', 'Horse', 'Caballo')} 1 {t('von', 'of', 'de')} 6</p><div class="wahl">{''.join(f'<button type="button" class="btn rand">{RASSEN[k][2][i]}</button>' for k in wahl[0])}</div><p class="antwort" role="status" aria-live="polite"></p><button type="button" class="btn gelb naechstes" hidden>{t('Nächstes Pferd', 'Next horse', 'Siguiente caballo')}</button></div></div></div></section>
<section class="breit ab"><p class="ober">{t('Gratis zum Ausdrucken', 'Free to print', 'Gratis para imprimir')}</p><h2>{t('Hella und Fernanda ausmalen', 'Colour in Hella and Fernanda', 'Colorea a Hella y Fernanda')}</h2>{druckkarten(l, ('ausmalbilder', 'pflegeplan'))}
  <div class="feld a" style="margin-top:28px"><h3>{t('Alle sechs Pferde versorgen', 'Look after all six horses', 'Cuidar de los seis caballos')}</h3><p>{t('Im Spiel füttern, putzen und reiten Kinder die Pferde jeden Tag. Hella und Fernanda sind kostenlos dabei, ohne Werbung und ohne Anmeldung.', 'In the game, children feed, groom and ride the horses every day. Hella and Fernanda are free, with no ads and no sign-up.', 'En el juego, los niños dan de comer, cepillan y montan a los caballos cada día. Hella y Fernanda son gratis, sin anuncios ni registro.')}</p><div class="reihe" style="margin-top:20px"><a class="btn dunkel" href="{store('pf', l)}">App Store</a><a class="btn rand" href="{GP}">Google Play</a><a class="btn rand" href="pferdehof.html">{t('Mehr erfahren', 'Learn more', 'Más información')}</a></div></div></section>
<section class="breit ab grund" style="padding-top:0"><h2>{t('Fragen und Antworten', 'Questions and answers', 'Preguntas y respuestas')}</h2>{fragen(F)}</section>'''
    seite(l, 'pferderassen.html', t('Pferderassen für Kinder: Bilder, Tabelle und Rätsel – MaWiSys', 'Horse breeds for kids: pictures, table and puzzle – MaWiSys', 'Razas de caballos para niños: imágenes, tabla y acertijo – MaWiSys'), t('Haflinger, Friese, Kaltblut, Andalusier, Vollblut und Tinker: Pferderassen für Kinder einfach erklärt, mit Bildern, Größen, Herkunft und einem Rätsel.', 'Haflinger, Friesian, draught horse, Andalusian, Thoroughbred and Irish Cob: horse breeds explained simply for children, with pictures, sizes, origins and a puzzle.', 'Haflinger, frisón, caballo de tiro, andaluz, purasangre e Irish Cob: razas de caballos explicadas para niños, con imágenes, alturas, origen y un acertijo.'), c)

SEITEN = ['index.html', 'pferdehof.html', 'schlaubergen.html', 'pferderassen.html', 'ausdrucken.html', 'neuigkeiten.html', 'kawumm.html', 'boxbert.html', 'golemball.html', 'gassenfaeuste.html', 'hilfe.html', 'datenschutz.html']
def seitenliste():
    """sitemap.xml und robots.txt: die Liste aller Seiten für Google und andere Suchmaschinen"""
    adr = lambda s, n: ADR + ('' if s == 'de' else s + '/') + ('' if n == 'index.html' else n)
    N = SEITEN + (['unterstuetzen.html'] if SPENDE else [])
    x = ''.join(f'<url><loc>{adr(s, n)}</loc>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{q}" href="{adr(q, n)}"/>' for q in L) + '</url>\n' for n in N for s in L)
    (W / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + x + '</urlset>\n')
    (W / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {ADR}sitemap.xml\n')

def neuigkeiten(l):
    t = lambda *a: a[I[l]]; p = '' if l == 'de' else '../'
    WO = {'a': 'App Store', 'ag': t('App Store und Google Play', 'App Store and Google Play', 'App Store y Google Play')}
    def block(d, ic, n, v): return f'<section id="{d}" class="neu"><div class="app"><img src="{p}img/ic-{ic}.webp" alt=""><div><h2>{n[I[l]]}</h2><a href="{d}.html">{t("Zum Spiel", "About the game", "Ver el juego")}</a></div></div><ol>' + ''.join(f'<li><h3>Version {a}</h3>'.replace('Version', t('Version', 'Version', 'Versión')) + f'<small>{WO[w]} · {DEZ[I[l]]}</small><p>{x[I[l]]}</p></li>' for a, w, x in v) + '</ol></section>'
    c = f"""<p class="brot breit"><a href="index.html">← {t('Startseite', 'Home', 'Inicio')}</a></p>
<section class="breit" style="padding-top:26px;padding-bottom:40px"><h1>{t('Neuigkeiten', 'News', 'Novedades')}</h1><p class="lauf" style="margin-top:16px;font-size:20px;max-width:720px">{t('Was in den letzten Updates dazugekommen ist. Hier steht nur, was ihr schon laden könnt.', 'What the latest updates brought. Only things you can already download are listed here.', 'Lo que han traído las últimas actualizaciones. Aquí solo aparece lo que ya se puede descargar.')}</p></section>
<div class="breit neues">{''.join(block(*x) for x in NEU)}
<p class="klein">{t('Bei Google Play haben die Spiele teils andere Versionsnummern, und Updates kommen dort manchmal etwas später an.', 'On Google Play some games have different version numbers, and updates sometimes arrive there a little later.', 'En Google Play algunos juegos tienen otros números de versión y las actualizaciones a veces llegan un poco más tarde.')}</p></div>"""
    seite(l, 'neuigkeiten.html', t('Neuigkeiten – MaWiSys', 'News – MaWiSys', 'Novedades – MaWiSys'), t('Die letzten Updates aller Spiele von MaWiSys: was neu ist und wo es das schon gibt.', 'The latest updates of all MaWiSys games: what is new and where it is available.', 'Las últimas actualizaciones de todos los juegos de MaWiSys: qué hay de nuevo y dónde está disponible.'), c)

# ---------------------------------------------------------------- Hilfe und Datenschutz (Deutsch ist die Vorlage)
BLOCK = re.compile(r'<(p|h2|h3|li|address|span)\b([^>]*)>(.*?)</\1>', re.S)
def quellen(): return (B / 'hilfe.html').read_text().strip(), (B / 'datenschutz.html').read_text().strip()
def bloecke():
    u = []
    for s in quellen():
        for m in BLOCK.finditer(s):
            for y in (re.findall(r'<span class="tag">(.*?)</span>', m[3]) or [m[3]]):
                if y not in u: u.append(y)
    return u
def uebersetze(s, l):
    if l == 'de': return s
    u = bloecke(); z = (B / f'{l}.txt').read_text().strip().split('\n')
    assert len(u) == len(z), (l, len(u), len(z))
    d = {a: b.split('|', 1)[1] for a, b in zip(u, z)}
    def f(m):
        i = m[3]
        i = re.sub(r'(<span class="tag">)(.*?)(</span>)', lambda q: q[1] + d[q[2]] + q[3], i) if '<span class="tag">' in i else d[i]
        return f'<{m[1]}{m[2]}>{i}</{m[1]}>'
    return BLOCK.sub(f, s)
def textseiten(l):
    t = lambda *a: a[I[l]]; h, d = (uebersetze(s, l) for s in quellen())
    sp = lambda *x: '<nav class="sprung" aria-label="' + t('Abschnitte', 'Sections', 'Apartados') + '">' + ''.join(f'<a href="{a}">{b}</a>' for a, b in x) + '</nav>'
    spiele = [('#gassenfaeuste', 'Gassenfäuste'), ('#golemball', 'Golemball'), ('#boxbert', 'Boxbert'), ('#kawumm', 'Kawumm!'), ('#pferdehof', t(*PF)), ('#rechenbaeckerei', 'Schlaubergen')]
    seite(l, 'hilfe.html', t('Hilfe zu den Spielen – MaWiSys', 'Help with the games – MaWiSys', 'Ayuda con los juegos – MaWiSys'), t('Hilfe, Kontakt und Impressum zu allen Spielen von MaWiSys.', 'Help, contact and legal notice for all MaWiSys games.', 'Ayuda, contacto y aviso legal de todos los juegos de MaWiSys.'),
          f'''<div class="text breit"><header><h1>{t('Hilfe und Kontakt', 'Help and contact', 'Ayuda y contacto')}</h1><p>{t('Fragen, Fehler oder Ideen? Schreib mir eine E-Mail mit dem Namen des Spiels und deinem Gerät. Ich antworte in der Regel innerhalb von zwei Werktagen.', 'Questions, bugs or ideas? Send me an email with the name of the game and your device. I usually reply within two working days.', '¿Preguntas, errores o ideas? Envíame un correo con el nombre del juego y tu dispositivo. Suelo responder en dos días laborables.')} <strong>mawisys.games@gmail.com</strong></p></header>
{sp(*spiele, ('#impressum', t('Impressum', 'Legal notice', 'Aviso legal')), ('datenschutz.html', t('Datenschutz', 'Privacy', 'Privacidad')))}
{h}</div>''')
    seite(l, 'datenschutz.html', t('Datenschutzerklärung – MaWiSys', 'Privacy policy – MaWiSys', 'Política de privacidad – MaWiSys'), t('Datenschutzerklärung für alle Spiele und die Webseite von MaWiSys.', 'Privacy policy for all MaWiSys games and this website.', 'Política de privacidad de todos los juegos y del sitio web de MaWiSys.'),
          f'''<div class="text breit"><header><h1>{t('Datenschutz&shy;erklärung', 'Privacy policy', 'Política de privacidad')}</h1><p>{t('Stand: Dezember 2026', 'As of December 2026. The German version is authoritative.', 'Diciembre de 2026. La versión alemana es la que tiene validez.')}</p></header>
{sp(('#allgemein', t('Für alle Spiele', 'For all games', 'Para todos los juegos')), *spiele, ('#rechte', t('Deine Rechte', 'Your rights', 'Tus derechos')), ('hilfe.html', t('Hilfe', 'Help', 'Ayuda')))}
{d}</div>''')

if __name__ == '__main__':
    for l in L:
        startseite(l); pferdehof(l); schlaubergen(l); textseiten(l); ausdrucken(l); unterstuetzen(l); pferderassen(l); neuigkeiten(l)
        for k in GR: grosses(l, k)
    seitenliste()
    print('fertig:', 13 if MITSPENDE else 12, 'Seiten in 3 Sprachen')
