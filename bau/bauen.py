#!/usr/bin/env python3
"""Baut die Webseite in Deutsch, Englisch und Spanisch.
Aufruf: python3 bau/bauen.py   (schreibt *.html im Hauptordner sowie in en/ und es/)
Texte: hier, dazu bau/hilfe.html und bau/datenschutz.html (Deutsch) mit bau/en.txt und bau/es.txt (Übersetzung je Absatz)."""
import re, pathlib, html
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
GP = 'https://play.google.com/store/apps/details?id=de.winsauer.pferdehof'

def store(k, l): return AS[k] % ('de/' if l == 'de' else '')

def seite(l, name, titel, text, inhalt, extra=''):
    t = lambda *a: a[I[l]]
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
<meta property="og:image" content="{ADR}img/{l}/vorschau.jpg">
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
  <a class="marke" href="{start or '#start'}"><i><img src="{p}img/logo.webp" alt=""></i><span><b>MaWiSys</b><small>{t('Lernspiele', 'Learning games', 'Juegos')}</small></span></a>
  <nav class="wege" aria-label="{t('Hauptmenü', 'Main menu', 'Menú principal')}">
    <a href="{start}#eltern">{t('Für Eltern', 'For parents', 'Para familias')}</a>
    <a href="{start}#fragen">{t('Fragen', 'Questions', 'Preguntas')}</a>
    <a href="{start}#haltung">{t('Unsere Haltung', 'What we believe', 'Nuestra postura')}</a>
    <a href="{start}#kontakt">{t('Kontakt', 'Contact', 'Contacto')}</a>
  </nav>
  <details class="menue"><summary>{t('Spiele', 'Games', 'Juegos')}</summary><div>
    <a href="pferdehof.html"><img src="{p}img/ic-pferdehof.webp" alt="">{t(*PF)}</a>
    <a href="schlaubergen.html"><img src="{p}img/ic-schlaubergen.webp" alt="">{t(*SB)}</a>
    <a href="{start}#grosse"><img src="{p}img/ic-golemball.webp" alt="">{t('Spiele für Große', 'Games for grown-ups', 'Juegos para mayores')}</a>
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
      <p class="lauf">{t('Schreib uns, wir antworten persönlich. Folgt uns für Neues vom Hof und aus Schlaubergen.', 'Write to us, we reply personally. Follow us for news from the stables and from Schlaubergen.', 'Escríbenos, respondemos personalmente. Síguenos para saber novedades de los establos y de Schlaubergen.')}</p>
      <div class="reihe">
        <a class="btn blau" href="mailto:mawisys.games@gmail.com">mawisys.games@gmail.com</a>
        <a class="btn rand" href="https://www.instagram.com/mawisys.games/">Instagram</a>
        <a class="btn rand" href="https://www.youtube.com/@mawisysgames">YouTube</a>
      </div>
    </div>
    <nav aria-label="{t('Hilfe und Rechtliches', 'Help and legal', 'Ayuda y avisos legales')}">
      <a href="hilfe.html">{t('Hilfe zu den Spielen', 'Help with the games', 'Ayuda con los juegos')}</a>
      <a href="hilfe.html#impressum">{t('Impressum', 'Legal notice', 'Aviso legal')}</a>
      <a href="datenschutz.html">{t('Datenschutz', 'Privacy', 'Privacidad')}</a>
    </nav>
  </div>
  <div class="band"><img src="{p}img/logo-schrift.webp" alt="MaWiSys Apps"><span>© 2026 MaWiSys</span><span>{t('Lernspiele, mit Liebe gemacht', 'Learning games, made with love', 'Juegos para aprender, hechos con cariño')}</span></div>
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
    a = ('Hella galoppiert mit einem Kind im Sattel über die Abendwiese', 'Hella canters across the evening meadow with a child in the saddle', 'Hella galopa por el prado al atardecer con un niño en la silla')[I[l]]
    h = ('Film anhalten oder abspielen', 'Pause or play the clip', 'Pausar o reproducir el vídeo')[I[l]]
    return f'''<video class="film" muted loop playsinline autoplay preload="metadata" width="480" height="840" poster="{p}img/ausritt.webp" aria-label="{a}"><source src="{p}img/ausritt.mp4" type="video/mp4"><img src="{p}img/ausritt.webp" alt="{a}"></video>
    <button class="halt" type="button" aria-pressed="false" aria-label="{h}"><svg class="p1" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg><svg class="p2" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg></button>'''

def fragen(liste): return '<div class="fragen">' + ''.join(f'<details><summary>{f}</summary><div>{a}</div></details>' for f, a in liste) + '</div>'

IC = {'aus': '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>', 'schild': '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
      'schloss': '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>', 'puls': '<path d="M3 12h4l2-6 4 12 2-6h6"/>'}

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
    gross = lambda k, ic, n, x: f'<a href="{store(k, l)}"><img src="{p}img/{ic}.webp" alt=""><b>{n}</b><span>{x}</span></a>'
    ap = t('Im App Store', 'App Store', 'App Store'); go = t('Bei Google Play', 'Google Play', 'Google Play'); mehr = t('Mehr erfahren', 'Learn more', 'Más información')
    c = f'''<section id="start" class="titel breit">
  <div>
    <p class="schild">{t('Für Kinder von 4 bis 8 · und ihre Eltern', 'For children aged 4 to 8 · and their parents', 'Para niños de 4 a 8 años · y sus familias')}</p>
    <h1>{t('Spielen, das <em>fürs Leben</em> etwas bringt.', 'Play that gives them something <em>for life</em>.', 'Jugar con algo que sirve <em>para la vida</em>.')}</h1>
    <p class="lauf">{t('Pferde versorgen, Brezen zählen, Wechselgeld geben, die Uhr lesen. Unsere Lernspiele sind kurz, ruhig und ehrlich gemacht: ohne Werbung, ohne Datensammeln und auch offline spielbar.', 'Caring for horses, counting pretzels, giving change, telling the time. Our learning games are short, calm and honest: no ads, no data collection, and playable offline too.', 'Cuidar caballos, contar pretzels, dar el cambio, leer la hora. Nuestros juegos son cortos, tranquilos y honestos: sin anuncios, sin recopilar datos y también sin conexión.')}</p>
    <div class="reihe"><a class="btn gelb" href="pferdehof.html">{t(*PF)}</a><a class="btn blau" href="schlaubergen.html">Schlaubergen</a></div>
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
  <div class="drei">
    <div class="feld a"><h3>{t('Lernen im Spiel', 'Learning through play', 'Aprender jugando')}</h3><p>{t('Kinder lernen, indem sie etwas tun: einem Pferd die Hufe auskratzen, Wechselgeld abzählen. Fehler erklären die Figuren freundlich mit einer Hilfe.', 'Children learn by doing: picking out a horse’s hooves, counting out change. The characters explain mistakes kindly and offer help.', 'Los niños aprenden haciendo: limpiar los cascos de un caballo, contar el cambio. Los personajes explican los errores con cariño y ofrecen ayuda.')}</p></div>
    <div class="feld b"><h3>{t('Ruhig statt süchtig', 'Calm, not addictive', 'Tranquilo, no adictivo')}</h3><p>{t('Kurze Runden, große Knöpfe, wenig Text. Es gibt keinen Zeitdruck, keine Lootboxen und keine Kaufaufforderung an Kinder.', 'Short rounds, big buttons, little text. There is no time pressure, there are no loot boxes and children are never urged to buy.', 'Rondas cortas, botones grandes, poco texto. Sin prisas, sin cajas de premios y sin invitar a los niños a comprar.')}</p></div>
    <div class="feld c"><h3>{t('Drei Sprachen', 'Three languages', 'Tres idiomas')}</h3><p>{t('Deutsch, Englisch und Spanisch. Im Pferdehof lassen sich Text und Stimme getrennt einstellen, ideal zum Sprachenlernen nebenbei.', 'German, English and Spanish. In Sunny Meadow Stables, text and voice can be set separately, handy for picking up a language along the way.', 'Alemán, inglés y español. En Establos Prado del Sol, el texto y la voz se ajustan por separado, ideal para practicar otro idioma.')}</p></div>
  </div>
  <div id="fragen" style="padding-top:70px">
    <h2>{t('Fragen und Antworten', 'Questions and answers', 'Preguntas y respuestas')}</h2>
    {fragen(alle_fragen(l))}
  </div>
</div></section>

<section id="haltung" class="breit ab"><div class="haltung">
  <div>
    <p class="ober">{t('Unsere Haltung', 'What we believe', 'Nuestra postura')}</p>
    <blockquote>{t('„Ein eigenes Smartphone gehört nicht in Kinderhände unter 12 Jahren. Wenn Kinder doch spielen, dann bitte etwas, bei dem sie fürs Leben lernen.“', '“Children under 12 shouldn’t have a smartphone of their own. If they do play, then please something that teaches them for life.”', '«Un móvil propio no debe estar en manos de menores de 12 años. Y si juegan, que sea a algo con lo que aprendan para la vida.»')}</blockquote>
    <p class="lauf">{t('Hinter MaWiSys steht ein einzelner Entwickler. Er baut die Spiele, die er sich für Kinder wünscht: gemeinsam spielbar, mit klarem Lernziel und ohne Tricks, die Kinder am Bildschirm halten.', 'Behind MaWiSys is a single developer. He makes the games he would like children to have: playable together, with a clear learning goal and without tricks that keep children glued to the screen.', 'Detrás de MaWiSys hay un solo desarrollador. Hace los juegos que desea para los niños: para jugar juntos, con un objetivo claro y sin trucos que los retengan ante la pantalla.')}</p>
  </div>
  <div style="margin:0 auto"><div class="ring"><img src="{p}img/logo.webp" alt=""><b>MaWiSys</b></div></div>
</div></section>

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
</section>
<section class="weiss"><div class="breit ab">
  <h2>{t('Was ist gratis, was ist in der Vollversion?', 'What is free, what is in the full version?', '¿Qué es gratis y qué incluye la versión completa?')}</h2>
  <div class="zwei">
    <div class="feld b"><h3>{t('Gratis', 'Free', 'Gratis')}</h3><ul class="liste">{''.join(f'<li>{x}</li>' for x in t(['Hella und Fernanda', 'Füttern und tränken', 'Hufe auskratzen', 'Waschen und striegeln', 'Das Fohlen Sunny'], ['Hella and Fernanda', 'Feeding and watering', 'Picking out hooves', 'Washing and grooming', 'Sunny the foal'], ['Hella y Fernanda', 'Dar de comer y de beber', 'Limpiar los cascos', 'Lavar y cepillar', 'El potrillo Sunny']))}</ul></div>
    <div class="feld a"><h3>{t('Vollversion, einmalig', 'Full version, one payment', 'Versión completa, un solo pago')}</h3><ul class="liste">{''.join(f'<li>{x}</li>' for x in t(['Alle sechs Pferde und das zweite Fohlen', 'Ausreiten, Turnier und Hofrennen', 'Reithalle mit Hufschlagfiguren und Voltigieren', 'Eigenes Reiterkind', 'Mähne flechten und schmücken', 'Hufschmiedin, Tierärztin, Weide und Hofladen', 'Alle späteren Erweiterungen'], ['All six horses and the second foal', 'Rides, shows and farm races', 'Riding arena with school figures and vaulting', 'Your own rider', 'Braiding and decorating manes', 'Farrier, vet, field and farm shop', 'All later additions'], ['Los seis caballos y el segundo potrillo', 'Paseos, concursos y carreras en la granja', 'Picadero con figuras y volteo', 'Tu propio jinete', 'Trenzar y decorar las crines', 'Herradora, veterinaria, prado y tienda', 'Todas las ampliaciones futuras']))}</ul></div>
  </div>
  <div class="feld c bald" style="margin-top:24px"><h3>{t('Bald im Spiel', 'Coming soon', 'Próximamente')}</h3><p>{t('Daran arbeiten wir gerade. Das ist noch nicht im Spiel:', 'We are working on this. It is not in the game yet:', 'Estamos trabajando en ello. Todavía no está en el juego:')}</p><ul class="liste">{''.join(f'<li>{x}</li>' for x in t(['Kutsche fahren, mit Anspannen', 'Zähne putzen und pflegen beim Pferd', 'Fragerunden rund ums Pferd', 'Das Pferd satteln und durch den Stall hinausführen'], ['Driving a carriage, including harnessing', 'Looking after a horse’s teeth', 'Question rounds all about horses', 'Saddling the horse and leading it out through the stable'], ['Conducir un carruaje y enganchar el caballo', 'Cuidar los dientes del caballo', 'Rondas de preguntas sobre caballos', 'Ensillar el caballo y sacarlo del establo']))}</ul></div>
</div></section>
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
  </div>
  <div class="schau s">{bild(l, 'sb-dorf', gal[0][1][I[l]], faul=False)}</div>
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
<section class="breit ab grund"><h2>{t('Fragen von Eltern', 'Questions from parents', 'Preguntas de las familias')}</h2>{fragen(alle_fragen(l))}</section>'''
    seite(l, 'schlaubergen.html', t(*SB) + ' – MaWiSys', t('Zählen, rechnen, Uhr lesen und mit Geld umgehen: ein Dorf voller Lernspiele für Kinder von 4 bis 8 Jahren. Ohne Werbung, ohne Abo.', 'Counting, maths, telling the time and handling money: a village full of learning games for children aged 4 to 8. No ads, no subscription.', 'Contar, calcular, leer la hora y manejar dinero: un pueblo lleno de juegos para niños de 4 a 8 años. Sin anuncios ni suscripción.'), c)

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
    for l in L: startseite(l); pferdehof(l); schlaubergen(l); textseiten(l)
    print('fertig: 5 Seiten in 3 Sprachen')
