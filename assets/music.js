/* Ophi site music (Bri, 29 Nov 2026).
   - The music only starts when someone presses Music (the chip with the coral ring and the play sign).
   - Once it's playing, it keeps playing from page to page: while the music is on, moving between Home, About,
     How It Works, Readings, Your Chart and This Season swaps the page in place instead of reloading it, so the
     track never stops. With the music off, links work exactly as before.
   - Arriving at a page some other way with the music on (typing an address, the old pages, a refresh), it carries
     on from where it was; if the browser wants a tap first (iPhones do), it starts again on the first tap.
   - ?quiet in the address keeps it off for that tab (Claude's previews).
   Loaded first, in the <head>, on every redesigned page. */
(function () {
  'use strict';
  if (window.__ophiMusic) return;
  window.__ophiMusic = true;

  var KEY = 'ophi-music', OFF = 'ophi-music-off', SRC = '/assets/ophi-music-signs.mp3', VOL = .75;
  var SOFT = /^\/(about\/|readings\/|book\/|chart\/|this-season\/)?$/;   // the pages that share the new header
  var get = function (k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } };
  var set = function (k, v) { try { if (v === null) sessionStorage.removeItem(k); else sessionStorage.setItem(k, v); } catch (e) {} };
  if (/[?&]quiet(=|&|$)/.test(location.search)) { set(OFF, '1'); set(KEY, null); }

  /* ---------- page-scoped listeners (so a swapped-in page starts clean) ---------- */
  var ET = EventTarget.prototype, oAdd = ET.addEventListener, oRem = ET.removeEventListener, bag = [], mine = false;
  var TYPES = /^(scroll|resize|load|DOMContentLoaded|orientationchange|hashchange|visibilitychange|pointer\w*|mouse\w*|touch\w*|key\w*|wheel|click|input|change|focus|blur|ophi:\w+)$/;
  ET.addEventListener = function (t, f, o) {
    if (!mine && (this === window || this === document) && TYPES.test(t)) bag.push([this, t, f, o]);
    return oAdd.call(this, t, f, o);
  };
  var on_ = function (tg, t, f, o) { mine = true; try { tg.addEventListener(t, f, o); } finally { mine = false; } };

  /* ---------- the player ---------- */
  var el = new Audio(); el.loop = true; el.preload = 'none';
  var playing = false, want = false, fadeT = null, saved = 0, waiting = false;
  function btn() { return document.getElementById('music'); }
  function paint() {
    var b = btn(); if (!b) return;
    b.setAttribute('aria-pressed', playing ? 'true' : 'false');
    b.setAttribute('aria-label', playing ? 'Pause music' : 'Play music');
    b.classList.toggle('mu-wait', waiting && !playing);
  }
  function fade(to, ms, done) {
    clearInterval(fadeT); var from = el.volume, s0 = Date.now();
    fadeT = setInterval(function () { var k = Math.min(1, (Date.now() - s0) / ms); try { el.volume = from + (to - from) * k; } catch (e) {} if (k >= 1) { clearInterval(fadeT); if (done) done(); } }, 40);
  }
  function play(at, onfail) {
    want = true;
    if (!el.src) { el.preload = 'auto'; el.src = SRC; }
    if (at) { var seek = function () { try { if (Math.abs(el.currentTime - at) > 1) el.currentTime = at; } catch (e) {} };
      if (el.readyState >= 1) seek(); else el.addEventListener('loadedmetadata', seek, { once: true }); }
    el.volume = 0;
    var p = el.play();
    var ok = function () { playing = true; waiting = false; set(OFF, null); set(KEY, String(el.currentTime || at || 0)); fade(VOL, 900); paint(); };
    var no = function () { playing = false; want = false; paint(); if (onfail) onfail(); };
    if (p && p.then) p.then(ok, no); else ok();
  }
  function stop() {
    playing = false; want = false; waiting = false; set(KEY, null); set(OFF, '1'); paint();
    fade(0, 280, function () { try { el.pause(); } catch (e) {} });
  }
  el.addEventListener('timeupdate', function () { var n = Date.now(); if (playing && n - saved > 1500) { saved = n; set(KEY, String(el.currentTime)); } });
  on_(window, 'pagehide', function () { if (playing) set(KEY, String(el.currentTime || 0)); });

  // the Music chip (delegated, so it works on every swapped-in page)
  on_(document, 'click', function (e) {
    var b = e.target.closest && e.target.closest('#music'); if (!b) return;
    e.preventDefault();
    if (playing || want) stop(); else play(waiting ? (parseFloat(get(KEY)) || 0) : el.currentTime || 0);
  });

  // arriving with the music on: carry on; if the browser wants a tap first, the first tap anywhere starts it
  function arm() {
    waiting = true; paint();
    var go = function (e) {
      ['pointerup', 'touchend', 'keydown', 'mousedown'].forEach(function (t) { removeEventListener(t, go, true); });
      if (playing || want || (e.target && e.target.closest && e.target.closest('#music'))) return;
      play(parseFloat(get(KEY)) || 0);
    };
    ['pointerup', 'touchend', 'keydown', 'mousedown'].forEach(function (t) { on_(window, t, go, true); });
  }
  function boot() { paint(); var was = get(KEY); if (was !== null && get(OFF) !== '1') play(parseFloat(was) || 0, arm); }
  if (document.readyState === 'loading') on_(document, 'DOMContentLoaded', boot); else boot();

  /* ---------- moving between pages without stopping the music ---------- */
  var busy = false;
  function soft(u) { return u.origin === location.origin && SOFT.test(u.pathname); }
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function runScript(old) {   // a fresh copy of each script, so the browser runs it
    var s = document.createElement('script');
    for (var i = 0; i < old.attributes.length; i++) { var a = old.attributes[i]; if (a.name !== 'type' && a.name !== 'data-ot') s.setAttribute(a.name, a.value); }
    if (old.getAttribute('data-ot')) s.type = old.getAttribute('data-ot');
    s.text = old.text;
    var ext = !!old.src && !old.hasAttribute('async');
    if (old.src) s.async = old.hasAttribute('async');
    var p = ext ? new Promise(function (r) { s.onload = s.onerror = r; }) : Promise.resolve();
    old.replaceWith(s);
    return p;
  }
  function isJS(s) { var t = (s.type || '').toLowerCase(); return !t || t === 'text/javascript' || t === 'application/javascript'; }

  function go(href, push) {
    if (busy) return; busy = true;
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
    var u = new URL(href, location.href);
    fetch(u.pathname + u.search, { credentials: 'same-origin' }).then(function (r) {
      if (!r.ok) throw 0; return r.text();
    }).then(function (txt) {
      var doc = new DOMParser().parseFromString(txt, 'text/html');
      if (!doc.getElementById('music') || !doc.querySelector('.masthead')) throw 0;   // not one of the new pages
      [].forEach.call(doc.querySelectorAll('script'), function (sc) {   // held back until the page is in place
        if (!isJS(sc) || sc.hasAttribute('data-ophi-music')) return;
        if (sc.type) sc.setAttribute('data-ot', sc.type);
        sc.type = 'text/x-ophi';
      });
      // new stylesheets load before anything changes, so the page never shows unstyled
      var have = {}; [].forEach.call(document.querySelectorAll('link[rel=stylesheet]'), function (l) { have[l.href] = 1; });
      var pre = [].filter.call(doc.querySelectorAll('head link[rel=stylesheet]'), function (l) { return !have[new URL(l.getAttribute('href'), u).href]; })
        .map(function (l) { return new Promise(function (res) { var n = document.createElement('link'); n.rel = 'stylesheet'; n.href = l.getAttribute('href'); n.media = 'print'; n.onload = n.onerror = function () { n.remove(); res(); }; document.head.appendChild(n); }); });
      return Promise.race([Promise.all(pre), wait(2500)]).then(function () { return doc; });
    }).then(function (doc) {
      // 1. leave the old page: remember where we were, drop its listeners
      if (push) { try { history.replaceState({ ophi: 1, y: scrollY }, '', location.href); } catch (e) {} }
      bag.forEach(function (b) { oRem.call(b[0], b[1], b[2], b[3]); }); bag = [];
      // 2. the new address first, so the new page's scripts read the right one
      if (push) history.pushState({ ophi: 1, y: 0 }, '', u.href);
      // 3. head: everything but this script and its styles
      var title = doc.title;
      var keep = function (n) { return (n.hasAttribute && n.hasAttribute('data-ophi-music')) || (n.matches && n.matches('meta[charset],meta[name=viewport]')); };
      var olds = [].filter.call(document.head.childNodes, function (n) { return !keep(n); });
      [].slice.call(doc.head.childNodes).forEach(function (n) { if (!keep(n)) document.head.appendChild(document.adoptNode(n)); });
      olds.forEach(function (n) { n.remove(); });
      document.title = title;
      ['class', 'lang', 'style'].forEach(function (a) { var v = doc.documentElement.getAttribute(a); if (v === null) document.documentElement.removeAttribute(a); else document.documentElement.setAttribute(a, v); });
      // 4. body
      [].slice.call(document.body.attributes).forEach(function (a) { document.body.removeAttribute(a.name); });
      [].slice.call(doc.body.attributes).forEach(function (a) { document.body.setAttribute(a.name, a.value); });
      [].forEach.call(doc.querySelectorAll('audio#tune'), function (a) { a.remove(); });
      document.body.replaceChildren.apply(document.body, [].slice.call(doc.body.childNodes).map(function (n) { return document.adoptNode(n); }));
      paint();
      // 5. scroll: back/forward returns to where you were; a #link goes to its spot
      var y = (history.state && history.state.y) || 0, h = u.hash && document.getElementById(decodeURIComponent(u.hash.slice(1)));
      if (h) h.scrollIntoView(); else scrollTo(0, push ? 0 : y);
      // 6. run the new page's scripts in order (deferred ones last)
      var all = [].slice.call(document.querySelectorAll('script[type="text/x-ophi"]'));
      var now = all.filter(function (s) { return !s.defer || !s.src; }), later = all.filter(function (s) { return s.defer && s.src; });
      return now.concat(later).reduce(function (p, s) { return p.then(function () { return runScript(s); }); }, Promise.resolve());
    }).then(function () {
      // pages that wait for "load" (graphics measure themselves then) get it once the first images are in
      var imgs = [].filter.call(document.images, function (i) { return !i.complete && i.loading !== 'lazy'; });
      return Promise.race([Promise.all(imgs.map(function (i) { return new Promise(function (r) { i.addEventListener('load', r, { once: true }); i.addEventListener('error', r, { once: true }); }); })), wait(1800)]);
    }).then(function () {
      busy = false;
      window.dispatchEvent(new Event('load'));
    }).catch(function () { busy = false; location.href = u.href; });
  }

  on_(document, 'click', function (e) {
    if (!(playing || want) || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || (a.target && a.target !== '_self') || a.hasAttribute('download')) return;
    var u = new URL(a.href, location.href);
    if (!soft(u) || !SOFT.test(location.pathname)) return;
    if (u.pathname === location.pathname && u.search === location.search && u.hash) return;   // a jump within the page
    e.preventDefault();
    go(u.href, true);
  });
  var cur = location.pathname + location.search;
  on_(window, 'popstate', function () {
    var now = location.pathname + location.search;
    if (now === cur) return;                       // only the #part changed
    cur = now;
    if (soft(new URL(location.href)) && SOFT.test(location.pathname)) go(location.href, false); else location.reload();
  });
  ['pushState', 'replaceState'].forEach(function (k) {   // keep track of the address the page itself sets (This Season's month, #newsletter)
    var f = history[k];
    history[k] = function () { var r = f.apply(history, arguments); cur = location.pathname + location.search; return r; };
  });
})();
