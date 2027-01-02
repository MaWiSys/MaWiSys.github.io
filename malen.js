// Ausmalen am Bildschirm mit Finger, Stift oder Maus. Alles bleibt auf dem Gerät: nichts wird verschickt oder gespeichert, bis man selbst auf "Sichern" tippt.
(function () {
  var D = window.MALEN, el = function (i) { return document.getElementById(i); };
  var name = location.hash.slice(1); if (!D.bilder[name]) name = Object.keys(D.bilder)[0];
  var blatt = el('blatt'), farbe = el('farbe'), linie = el('linie'), c = farbe.getContext('2d', { willReadFrequently: true });
  var B, H, wand, kern, nah, art = 'stift', ton = '#E5322D', dick = 34, zurueck = [], bytes = 0, bemalt = false, bereit = false;
  var vorher = document.createElement('canvas'), vc = vorher.getContext('2d', { willReadFrequently: true });
  var zelle = document.createElement('canvas'), zc = zelle.getContext('2d'), tupf = document.createElement('canvas'), tc = tupf.getContext('2d');
  document.title = D.bilder[name] + ' – MaWiSys'; el('titel').textContent = D.bilder[name];

  linie.onload = function () {
    B = linie.naturalWidth; H = linie.naturalHeight;
    [farbe, vorher, zelle, tupf].forEach(function (k) { k.width = B; k.height = H; });
    tc.drawImage(linie, 0, 0); var d = tc.getImageData(0, 0, B, H).data; tc.clearRect(0, 0, B, H);
    wand = new Uint8Array(B * H); for (var i = 0; i < wand.length; i++) wand[i] = d[i * 4 + 3] > 110 ? 1 : 0;
    engen();
    passend(); bereit = true; document.body.classList.add('bereit');
  };
  linie.onerror = function () { el('titel').textContent = D.fehler; };
  linie.src = D.pfad + 'linie-' + name + '.webp';
  function passend() {
    var p = el('platz').getBoundingClientRect(), f = Math.min((p.width - 12) / B, (p.height - 12) / H);
    blatt.style.width = Math.floor(B * f) + 'px'; blatt.style.height = Math.floor(H * f) + 'px';
  }
  addEventListener('resize', function () { if (B) passend(); });
  addEventListener('hashchange', function () { bemalt = false; location.reload(); });

  // ---- Damit die Farbe nicht durch schmale Lücken ausläuft
  // kern: freie Punkte, die mindestens ENG Punkte von jeder Linie entfernt sind. nah: freie Punkte dicht an einem Kern.
  // Große Flächen füllt der Eimer nur so weit, wie der Kern reicht: An Durchgängen, die schmaler als etwa 9 Punkte sind, hört die Farbe auf.
  var ENG = 4, GROSS = 0.015, KLEIN = 0.0012;
  function engen() {
    var n = B * H, a = new Uint8Array(n), b = new Uint8Array(n), t, i, x, y, o, g;
    for (i = 0; i < n; i++) a[i] = wand[i] ? 0 : 1;
    for (g = 0; g < ENG; g++) {   // schrumpfen, der Bildrand zählt als Linie
      for (y = 0; y < H; y++) for (x = 0, o = y * B; x < B; x++, o++) b[o] = a[o] && x > 0 && y > 0 && x < B - 1 && y < H - 1 && a[o - 1] && a[o + 1] && a[o - B] && a[o + B] ? 1 : 0;
      t = a; a = b; b = t;
    }
    kern = a; a = new Uint8Array(kern); b = new Uint8Array(n);
    for (g = 0; g < ENG + 2; g++) {   // wieder wachsen, aber nur auf freier Fläche
      for (y = 0; y < H; y++) for (x = 0, o = y * B; x < B; x++, o++) b[o] = a[o] || (!wand[o] && ((x > 0 && a[o - 1]) || (x < B - 1 && a[o + 1]) || (y > 0 && a[o - B]) || (y < H - 1 && a[o + B]))) ? 1 : 0;
      t = a; a = b; b = t;
    }
    nah = a;
  }
  // Füllt von Punkt s aus alles, was "darf" erlaubt, und gibt die Liste der Punkte zurück (höchstens "hoechstens" werden gesammelt, gefüllt wird trotzdem fertig).
  function fuellen(s, darf, ziel, wert, hoechstens) {
    var st = [s], liste = [], o, x;
    ziel[s] = wert;
    while (st.length) {
      o = st.pop(); if (liste.length <= hoechstens) liste.push(o); x = o % B;
      if (x > 0 && !ziel[o - 1] && darf(o - 1)) { ziel[o - 1] = wert; st.push(o - 1); }
      if (x < B - 1 && !ziel[o + 1] && darf(o + 1)) { ziel[o + 1] = wert; st.push(o + 1); }
      if (o >= B && !ziel[o - B] && darf(o - B)) { ziel[o - B] = wert; st.push(o - B); }
      if (o < B * H - B && !ziel[o + B] && darf(o + B)) { ziel[o + B] = wert; st.push(o + B); }
    }
    return liste;
  }
  function eng(m, s) {
    var n = B * H, grenze = Math.round(KLEIN * n), i, o, x, y, g;
    // nächsten Kern suchen (höchstens 60 Schritte weit)
    function zumKern(von) {
      if (kern[von]) return von;
      var da = new Uint8Array(n), reihe = [von], naechste, tiefe = 0, p, q, k; da[von] = 1;
      while (reihe.length && tiefe < 60) {
        naechste = [];
        for (i = 0; i < reihe.length; i++) {
          p = reihe[i]; x = p % B;
          for (k = 0; k < 4; k++) {
            q = k === 0 ? p - 1 : k === 1 ? p + 1 : k === 2 ? p - B : p + B;
            if ((k === 0 && x === 0) || (k === 1 && x === B - 1) || q < 0 || q >= n || da[q] || !m[q]) continue;
            if (kern[q]) return q; da[q] = 1; naechste.push(q);
          }
        }
        reihe = naechste; tiefe++;
      }
      return -1;
    }
    var start = s;
    if (!nah[s]) {   // schmale Stelle: eigenes Feld, außer es ist winzig
      var duenn = new Uint8Array(n), stueck = fuellen(s, function (p) { return m[p] && !nah[p]; }, duenn, 1, grenze);
      if (stueck.length > grenze) return duenn;
      start = zumKern(s); if (start < 0) return duenn;
    } else { start = zumKern(s); if (start < 0) return m; }
    var k = new Uint8Array(n), a = B, b = H, e = 0, f = 0;
    fuellen(start, function (p) { return kern[p]; }, k, 1, 0);
    for (y = 0, o = 0; y < H; y++) for (x = 0; x < B; x++, o++) if (k[o]) { if (x < a) a = x; if (x > e) e = x; if (y < b) b = y; if (y > f) f = y; }
    for (g = 1; g <= ENG + 2; g++) {   // vom Kern bis an die Linien wachsen
      a = Math.max(0, a - 1); b = Math.max(0, b - 1); e = Math.min(B - 1, e + 1); f = Math.min(H - 1, f + 1);
      for (y = b; y <= f; y++) for (x = a, o = y * B + a; x <= e; x++, o++) if (!k[o] && !wand[o] && ((x > 0 && k[o - 1] && k[o - 1] <= g) || (x < B - 1 && k[o + 1] && k[o + 1] <= g) || (y > 0 && k[o - B] && k[o - B] <= g) || (y < H - 1 && k[o + B] && k[o + B] <= g))) k[o] = g + 1;
    }
    // kleine Reste (Spitzen, schmale Zipfel) gehören dazu, große bleiben eigene Felder
    var gesehen = new Uint8Array(n), rest = function (p) { return m[p] && !k[p] && !nah[p]; }, nb = [0, 0, 0, 0], teil, j;
    for (y = b; y <= f; y++) for (x = a, o = y * B + a; x <= e; x++, o++) {
      if (!k[o] || k[o] === 255) continue;
      nb[0] = x > 0 ? o - 1 : -1; nb[1] = x < B - 1 ? o + 1 : -1; nb[2] = y > 0 ? o - B : -1; nb[3] = y < H - 1 ? o + B : -1;
      for (i = 0; i < 4; i++) { var q = nb[i]; if (q < 0 || gesehen[q] || !rest(q)) continue; teil = fuellen(q, rest, gesehen, 1, grenze); if (teil.length <= grenze) for (j = 0; j < teil.length; j++) k[teil[j]] = 255; }
    }
    return k;
  }

  // ---- Fläche zwischen den Linien suchen
  function flaeche(x, y) {
    x = Math.round(x); y = Math.round(y);
    if (x < 0 || y < 0 || x >= B || y >= H) return null;
    if (wand[y * B + x]) {   // genau auf eine Linie getippt: nächste freie Stelle nehmen
      var t = null; for (var r = 1; r < 26 && !t; r++) for (var w = 0; w < 16 && !t; w++) { var u = Math.round(x + r * Math.cos(w * Math.PI / 8)), v = Math.round(y + r * Math.sin(w * Math.PI / 8)); if (u >= 0 && v >= 0 && u < B && v < H && !wand[v * B + u]) t = [u, v]; }
      if (!t) return null; x = t[0]; y = t[1];
    }
    var m = new Uint8Array(B * H), s = [x, y], a = B, b = H, e = 0, f = 0;
    while (s.length) {
      var q = s.pop(), p = s.pop(), z = q * B; if (m[z + p] || wand[z + p]) continue;
      var l = p, k = p; while (l > 0 && !wand[z + l - 1] && !m[z + l - 1]) l--; while (k < B - 1 && !wand[z + k + 1] && !m[z + k + 1]) k++;
      for (var i = l; i <= k; i++) m[z + i] = 1;
      if (l < a) a = l; if (k > e) e = k; if (q < b) b = q; if (q > f) f = q;
      [q - 1, q + 1].forEach(function (n) { if (n < 0 || n >= H) return; var zn = n * B, an = false; for (var i = l; i <= k; i++) { var frei = !wand[zn + i] && !m[zn + i]; if (frei && !an) s.push(i, n); an = frei; } });
    }
    // große Fläche: an schmalen Lücken aufhören
    var zahl = 0; for (var u2 = b; u2 <= f; u2++) for (var v2 = a, o2 = u2 * B + a; v2 <= e; v2++, o2++) if (m[o2]) zahl++;
    if (zahl >= GROSS * B * H) {
      m = eng(m, y * B + x); a = B; b = H; e = 0; f = 0;
      for (u2 = 0, o2 = 0; u2 < H; u2++) for (v2 = 0; v2 < B; v2++, o2++) if (m[o2]) { if (v2 < a) a = v2; if (v2 > e) e = v2; if (u2 < b) b = u2; if (u2 > f) f = u2; }
    }
    // drei Punkte unter die Linie wachsen lassen, damit kein weißer Rand bleibt
    a = Math.max(0, a - 3); b = Math.max(0, b - 3); e = Math.min(B - 1, e + 3); f = Math.min(H - 1, f + 3);
    for (var g = 0; g < 3; g++) { var neu = []; for (var yy = b; yy <= f; yy++) for (var xx = a; xx <= e; xx++) { var o = yy * B + xx; if (!m[o] && wand[o] && ((xx > 0 && m[o - 1]) || (xx < B - 1 && m[o + 1]) || (yy > 0 && m[o - B]) || (yy < H - 1 && m[o + B]))) neu.push(o); } for (var n = 0; n < neu.length; n++) m[neu[n]] = 1; }
    var br = e - a + 1, ho = f - b + 1, bild = zc.createImageData(br, ho); for (yy = 0; yy < ho; yy++) for (xx = 0; xx < br; xx++) if (m[(yy + b) * B + xx + a]) bild.data[(yy * br + xx) * 4 + 3] = 255;
    zc.clearRect(0, 0, B, H); zc.putImageData(bild, a, b);
    return [a, b, br, ho];
  }

  // ---- Rückgängig: nur den veränderten Ausschnitt merken
  function merken(r) {
    var x = Math.max(0, Math.floor(r[0])), y = Math.max(0, Math.floor(r[1])), b = Math.min(B, Math.ceil(r[0] + r[2])) - x, h = Math.min(H, Math.ceil(r[1] + r[3])) - y; if (b <= 0 || h <= 0) return;
    var d = vc.getImageData(x, y, b, h); zurueck.push([d, x, y]); bytes += d.data.length;
    while (zurueck.length > 40 || (bytes > 6e7 && zurueck.length > 1)) bytes -= zurueck.shift()[0].data.length;
    vc.clearRect(x, y, b, h); vc.drawImage(farbe, x, y, b, h, x, y, b, h); bemalt = true; knoepfe();
  }
  function zurueckEins() { var z = zurueck.pop(); if (!z) return; bytes -= z[0].data.length; c.putImageData(z[0], z[1], z[2]); vc.putImageData(z[0], z[1], z[2]); knoepfe(); }
  function knoepfe() { el('zurueck').disabled = !zurueck.length; }

  // ---- Malen
  var zug = null, stiftDa = false;
  function ort(e) { var r = farbe.getBoundingClientRect(); return [(e.clientX - r.left) * B / r.width, (e.clientY - r.top) * H / r.height]; }
  function strich(p, q, b) {
    var k = art === 'zauber' ? tc : c, x = Math.min(p[0], q[0]) - b, y = Math.min(p[1], q[1]) - b, w = Math.abs(p[0] - q[0]) + 2 * b, h = Math.abs(p[1] - q[1]) + 2 * b;
    x = Math.floor(x); y = Math.floor(y); w = Math.ceil(w) + 1; h = Math.ceil(h) + 1;
    k.save(); if (art === 'radierer') k.globalCompositeOperation = 'destination-out';
    k.strokeStyle = k.fillStyle = ton; k.lineWidth = b; k.lineCap = k.lineJoin = 'round'; k.beginPath();
    if (p[0] === q[0] && p[1] === q[1]) { k.arc(p[0], p[1], b / 2, 0, 7); k.fill(); } else { k.moveTo(p[0], p[1]); k.lineTo(q[0], q[1]); k.stroke(); }
    k.restore();
    if (art === 'zauber') { tc.save(); tc.beginPath(); tc.rect(x, y, w, h); tc.clip(); tc.globalCompositeOperation = 'destination-in'; tc.drawImage(zelle, 0, 0); tc.restore(); c.drawImage(tupf, x, y, w, h, x, y, w, h); tc.clearRect(x, y, w, h); }
    var r = zug.r; r[0] = Math.min(r[0], x); r[1] = Math.min(r[1], y); r[2] = Math.max(r[2], x + w); r[3] = Math.max(r[3], y + h);
  }
  function breite(e) { var b = art === 'radierer' ? dick * 1.4 : dick; return e.pointerType === 'pen' && e.pressure > 0 ? b * (0.55 + 0.9 * e.pressure) : b; }
  blatt.addEventListener('pointerdown', function (e) {
    if (!bereit || zug || e.button > 0) return;
    if (e.pointerType === 'pen') stiftDa = true; else if (stiftDa && e.pointerType === 'touch' && Math.max(e.width, e.height) > 40) return;   // Handballen neben dem Stift
    e.preventDefault(); var p = ort(e);
    if (art === 'eimer') { var r = flaeche(p[0], p[1]); if (!r) return; tc.drawImage(zelle, 0, 0); tc.globalCompositeOperation = 'source-in'; tc.fillStyle = ton; tc.fillRect(0, 0, B, H); tc.globalCompositeOperation = 'source-over'; c.drawImage(tupf, 0, 0); tc.clearRect(0, 0, B, H); merken(r); return; }
    if (art === 'zauber' && !flaeche(p[0], p[1])) return;
    try { blatt.setPointerCapture(e.pointerId); } catch (f) {}
    zug = { id: e.pointerId, p: p, r: [1e9, 1e9, -1, -1] }; strich(p, p, breite(e));
  });
  blatt.addEventListener('pointermove', function (e) {
    if (!zug || e.pointerId !== zug.id) return; e.preventDefault();
    var l = e.getCoalescedEvents ? e.getCoalescedEvents() : []; (l.length ? l : [e]).forEach(function (k) { var q = ort(k); strich(zug.p, q, breite(k)); zug.p = q; });
  });
  function ende(e) { if (!zug || e.pointerId !== zug.id) return; var r = zug.r; zug = null; merken([r[0], r[1], r[2] - r[0], r[3] - r[1]]); }
  blatt.addEventListener('pointerup', ende); blatt.addEventListener('pointercancel', ende);
  ['touchstart', 'touchmove', 'gesturestart'].forEach(function (n) { blatt.addEventListener(n, function (e) { e.preventDefault(); }, { passive: false }); });

  // ---- Knöpfe
  function waehle(gruppe, k) { document.querySelectorAll(gruppe).forEach(function (n) { n.setAttribute('aria-pressed', n === k ? 'true' : 'false'); }); }
  document.querySelectorAll('[data-art]').forEach(function (k) { k.addEventListener('click', function () { art = k.dataset.art; waehle('[data-art]', k); }); });
  document.querySelectorAll('[data-ton]').forEach(function (k) { k.addEventListener('click', function () { ton = k.dataset.ton; waehle('[data-ton]', k); document.body.style.setProperty('--ton', ton); if (art === 'radierer') document.querySelector('[data-art=stift]').click(); }); });
  document.querySelectorAll('[data-dick]').forEach(function (k) { k.addEventListener('click', function () { dick = +k.dataset.dick; waehle('[data-dick]', k); }); });
  el('zurueck').addEventListener('click', zurueckEins);
  function frage(text, ja) { var d = el('frage'); el('fragetext').textContent = text; el('ja').onclick = function () { d.close(); ja(); }; d.showModal(); }
  el('nein').addEventListener('click', function () { el('frage').close(); });
  el('neu').addEventListener('click', function () { if (bemalt) frage(D.neu, function () { c.clearRect(0, 0, B, H); merken([0, 0, B, H]); bemalt = false; }); });
  el('heim').addEventListener('click', function (e) { if (!bemalt) return; e.preventDefault(); var z = this.href; frage(D.weg, function () { bemalt = false; location.href = z; }); });
  addEventListener('beforeunload', function (e) { if (bemalt) { e.preventDefault(); e.returnValue = ''; } });
  function fertig() { var k = document.createElement('canvas'), x = k.getContext('2d'); k.width = B; k.height = H; x.fillStyle = '#fff'; x.fillRect(0, 0, B, H); x.drawImage(farbe, 0, 0); x.drawImage(linie, 0, 0, B, H); return k; }
  el('sichern').addEventListener('click', function () {
    if (!bereit) return;
    fertig().toBlob(function (b) {
      var f = new File([b], name + '.png', { type: 'image/png' });
      function laden() { var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name + '.png'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 20000); }
      if (matchMedia('(pointer:coarse)').matches && navigator.canShare && navigator.canShare({ files: [f] })) navigator.share({ files: [f] }).catch(function (e) { if (e.name !== 'AbortError') laden(); }); else laden();
    }, 'image/png');
  });
  el('drucken').addEventListener('click', function () { if (!bereit) return; var i = el('druckbild'); i.onload = function () { print(); }; i.src = fertig().toDataURL('image/png'); });
  document.querySelector('[data-ton="#E5322D"]').click(); knoepfe();
})();
