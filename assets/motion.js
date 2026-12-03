/* Ophi scroll motion (Bri, 29 Nov 2026).
   Collage pieces and notes start on an outer ring around their section and travel in to their places as you scroll.
   Rewritten so it no longer glitches on phones:
   - positions are read from the layout (offsetLeft/offsetTop), so nothing is snapped home and thrown out again to measure;
   - a phone's address bar showing or hiding (a height-only resize) is ignored, so pieces don't jump mid-scroll;
   - each piece follows its section's live position, so images loading late can't make it arrive at the wrong moment;
   - updates run once per screen frame;
   - on phones pieces start at the edge of the screen (the page itself never widens) and glide in over a longer stretch, no fading.
   data-base   = the piece's own resting transform (kept after the motion)
   data-from   = "x,y,turn": Book page pieces, the turn sets their spin
   data-path   = "x,y,turn": a fixed path instead of the ring (tape behind titles)
   data-sway   = degrees: a gentle turn back and forth as the piece scrolls by (works on any element, sets --sw) */
(function () {
  'use strict';
  function phone() { return innerWidth <= 900 || matchMedia('(pointer:coarse)').matches; }
  function abs(el) { var x = 0, y = 0; while (el) { x += el.offsetLeft; y += el.offsetTop; el = el.offsetParent; } return [x, y]; }

  window.ophiFly = function (sel, o) {
    o = o || {};
    var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var pcs = [].slice.call(document.querySelectorAll(sel));
    var sw = [].slice.call(document.querySelectorAll('[data-sway]'));
    if (!pcs.length && !sw.length) return;
    var W = 0, VH = 0, raf = 0, PH = false;

    pcs.forEach(function (p) {
      if (p.getAttribute('data-base') === null) {
        var b = p.style.transform || '';
        if (!b && !p.classList.contains('rv')) { var c = getComputedStyle(p).transform; if (c && c !== 'none') b = c; }   // keep a tilt set in the CSS
        p.setAttribute('data-base', b);
      }
      p.style.transitionProperty = 'opacity';   // a transform transition fights the scroll and makes pieces rubber-band
    });

    function measure() {
      W = innerWidth; VH = innerHeight; PH = phone();
      var main = document.querySelector('main');
      if (main) main.style.overflowX = PH ? 'clip' : '';   // pieces on the ring never widen the page
      pcs.forEach(function (p, i) {
        var s = p.closest(o.scope || 'section');
        if (!s || !p.offsetParent || !p.offsetWidth) { p._v = null; p.style.transform = p.getAttribute('data-base'); p.style.opacity = ''; return; }
        var a = abs(p), b = abs(s), pw = p.offsetWidth, ph = p.offsetHeight;
        var cx = a[0] + pw / 2 - (b[0] + s.offsetWidth / 2), cy = a[1] + ph / 2 - (b[1] + s.offsetHeight / 2), d = Math.hypot(cx, cy) || 1;
        var f = (p.getAttribute('data-from') || '').split(',').map(Number), path = p.getAttribute('data-path');
        var turn = o.rot != null ? (cx > 0 ? o.rot : -o.rot) : (f[2] || 12) * 2, v;
        if (path) { v = path.split(',').map(Number); if (PH) v = [v[0] * .7, v[1] * .7, v[2] * .7]; }
        else if (PH) {   // phones: in from the nearer side (pieces stacked down the middle alternate sides), a short way, a small turn
          var sx = Math.abs(cx) > W * .08 ? (cx > 0 ? 1 : -1) : (i % 2 ? 1 : -1);
          v = [sx * W * .5, cy / d * VH * .06, sx * Math.abs(turn) * .7];   // Bri, 2 Dec 2026: from the edge of the screen, clearly visible
        }
        else v = [cx / d * Math.max(o.x0 || 220, W * (o.xk || .18)), cy / d * Math.max(o.y0 || 150, VH * (o.yk || .18)), turn];
        p._v = v; p._s = s; p._dy = a[1] + ph / 2 - b[1]; p._tr = null;
      });
      tick();
    }

    function tick() {
      raf = 0; var rects = new Map();
      pcs.forEach(function (p) {
        if (!p._v) return;
        var r = rects.get(p._s); if (!r) { r = p._s.getBoundingClientRect(); rects.set(p._s, r); }
        var t = PH ? (VH * 1.12 - (r.top + p._dy)) / (VH * .78) : (VH * 1.08 - (r.top + p._dy)) / (VH * .62); t = t < 0 ? 0 : t > 1 ? 1 : t;   // phones: a longer, easier glide
        var m = reduce ? 0 : Math.pow(1 - t, 2.2), v = p._v;
        var tr = 'translate3d(' + (v[0] * m).toFixed(1) + 'px,' + (v[1] * m).toFixed(1) + 'px,0) rotate(' + (v[2] * m).toFixed(2) + 'deg)' +
          (p.hasAttribute('data-sway') ? ' rotate(var(--sw,0deg))' : '') + ' ' + p.getAttribute('data-base');
        if (tr !== p._tr) { p._tr = tr; p.style.transform = tr; }
        if (!PH && !reduce) p.style.opacity = Math.max(0, 1 - 1.6 * m).toFixed(3); else p.style.opacity = '';
      });
      if (!reduce) sw.forEach(function (el) {
        var r = el.getBoundingClientRect(), c = (r.top + r.height / 2) / VH, amp = parseFloat(el.getAttribute('data-sway')) || 6;
        var k = Math.max(-1, Math.min(1, (.5 - c) * 2));
        el.style.setProperty('--sw', (amp * k).toFixed(2) + 'deg');
      });
    }
    function soon() { if (!raf) raf = requestAnimationFrame(tick); }
    function remeasure() { cancelAnimationFrame(raf); raf = requestAnimationFrame(measure); }

    addEventListener('scroll', soon, { passive: true });
    addEventListener('resize', function () { if (innerWidth !== W || !phone()) remeasure(); });   // height-only on phones = the address bar
    addEventListener('orientationchange', remeasure);
    addEventListener('load', remeasure);
    if (window.ResizeObserver) { var main = document.querySelector('main'); if (main) { var lastH = 0; new ResizeObserver(function () { var h = main.offsetHeight; if (h !== lastH) { lastH = h; remeasure(); } }).observe(main); } }
    measure();
  };
})();
