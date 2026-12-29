// Menü schließen beim Tippen daneben, Film anhalten; alles ohne Speichern und ohne fremde Dienste
(function () {
  var m = document.querySelector('.menue');
  if (m) {
    document.addEventListener('click', function (e) { if (m.open && (!m.contains(e.target) || e.target.closest('.menue div a'))) m.open = false; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && m.open) { m.open = false; m.querySelector('summary').focus(); } });
  }
  document.querySelectorAll('.halt').forEach(function (k) {
    var v = k.parentNode.querySelector('video'); if (!v) return;
    function zeig() { k.setAttribute('aria-pressed', v.paused ? 'true' : 'false'); }
    v.addEventListener('play', zeig); v.addEventListener('pause', zeig);
    if (matchMedia('(prefers-reduced-motion:reduce)').matches) { v.removeAttribute('autoplay'); v.pause(); }
    k.addEventListener('click', function () { if (v.paused) v.play(); else v.pause(); });
    zeig();
  });

  // Pferderätsel: nichts wird gespeichert, falsche Antworten werden nur blass
  document.querySelectorAll('.raetsel').forEach(function (q) {
    var d = JSON.parse(q.dataset.r), n = 0, bild = q.querySelector('img'), nr = q.querySelector('.nr'), wahl = q.querySelector('.wahl'), a = q.querySelector('.antwort'), w = q.querySelector('.naechstes');
    var bilder = d.b.map(function (u) { return u; });
    function frage() {
      var f = d.f[n]; bild.src = bilder[f[0]]; nr.textContent = d.nr + ' ' + (n + 1) + ' ' + d.von + ' ' + d.f.length; a.textContent = ''; w.hidden = true; wahl.innerHTML = '';
      f[1].forEach(function (k) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'btn rand'; b.textContent = d.r[k];
        b.addEventListener('click', function () {
          if (k !== f[0]) { b.classList.add('leise'); b.disabled = true; a.textContent = d.nein; return; }
          b.classList.add('gut'); wahl.querySelectorAll('button').forEach(function (x) { x.disabled = true; if (x !== b) x.classList.add('leise'); });
          var ende = n === d.f.length - 1; a.textContent = d.gut + d.r[k] + '.' + (ende ? ' ' + d.ende : ''); w.textContent = ende ? d.neu : d.weiter; w.hidden = false; w.focus({ preventScroll: true });
        });
        wahl.appendChild(b);
      });
    }
    w.addEventListener('click', function () { n = (n + 1) % d.f.length; frage(); var e = wahl.querySelector('button'); if (e) e.focus({ preventScroll: true }); });
    frage();
  });
})();
