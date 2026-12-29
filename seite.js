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
})();
