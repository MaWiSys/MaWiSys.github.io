// Menü schließen beim Tippen daneben, Film anhalten, Druckvorlagen zählen; alles ohne Speichern und ohne Cookies
(function () {
  var m = document.querySelector('.menue');
  if (m) {
    document.addEventListener('click', function (e) { if (m.open && (!m.contains(e.target) || e.target.closest('.menue div a'))) m.open = false; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && m.open) { m.open = false; m.querySelector('summary').focus(); } });
  }
  // Druckvorlagen zählen: Das PDF öffnet sich wie immer von unserer Seite. Dazu wird dieselbe Datei einmal bei GitHub abgerufen,
  // weil GitHub dort nur die Anzahl zählt (bau/downloads.py). "omit" heißt: Cookies werden weder gesendet noch gespeichert.
  if (/^(www\.)?mawisys-games\.de$|^mawisys\.github\.io$/.test(location.hostname) && window.fetch) document.querySelectorAll('a[href$=".pdf"]').forEach(function (a) {
    a.addEventListener('click', function () {
      var n = a.getAttribute('href').match(/druck\/(de|en|es)\/([a-z-]+)\.pdf$/);
      if (n) fetch('https://github.com/MaWiSys/mawisys.github.io/releases/download/druckvorlagen/' + n[2] + '-' + n[1] + '.pdf', { mode: 'no-cors', credentials: 'omit', keepalive: true, cache: 'no-store', referrerPolicy: 'no-referrer' }).catch(function () {});
    });
  });
  document.querySelectorAll('.halt').forEach(function (k) {
    var v = k.parentNode.querySelector('video'); if (!v) return;
    function zeig() { k.setAttribute('aria-pressed', v.paused ? 'true' : 'false'); }
    v.addEventListener('play', zeig); v.addEventListener('pause', zeig);
    if (matchMedia('(prefers-reduced-motion:reduce)').matches) { v.removeAttribute('autoplay'); v.pause(); }
    k.addEventListener('click', function () { if (v.paused) v.play(); else v.pause(); });
    zeig();
  });
})();
