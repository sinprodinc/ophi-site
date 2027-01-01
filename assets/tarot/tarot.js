/* Ophi tarot pages: the flip, the tilt, the background that follows you, the stamps, and Cast Your Chart. */
window.OphiTarot = (function () {
'use strict';
var INK = '#161310', CREAM = '#ece7dc', CORAL = '#ef5334', run = 0;
function mount(opt) {
  var me = ++run, B = document.body, id = B.dataset.card, base = opt.base, calm = matchMedia('(prefers-reduced-motion: reduce)');
  var $ = function (s) { return document.querySelector(s); }, all = function (s) { return [].slice.call(document.querySelectorAll(s)); };
  B.classList.remove('nojs');
  var stage = $('.stage'), card = $('.card'), hero = $('.hero');

  /* ---- pointer, finger and phone tilt all feed the same two numbers, -1 to 1 ---- */
  var P = { x: innerWidth / 2, y: innerHeight * .4, on: false, rx: 0, ry: 0, tx: 0, ty: 0, down: 0 }, vars = [card].concat(all('.scene'));
  function aim(x, y) { P.tx = Math.max(-1, Math.min(1, x)); P.ty = Math.max(-1, Math.min(1, y)); }
  function move(e) { if (me !== run) return; P.x = e.clientX; P.y = e.clientY; P.on = true; aim(e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1); }
  addEventListener('pointermove', move, { passive: true });
  addEventListener('pointerdown', function (e) { if (me !== run) return; move(e); burst(e.clientX, e.clientY, 7); }, { passive: true });
  var zero = null;
  function tilt(e) { if (me !== run || e.gamma === null) return; if (!zero) zero = e.beta; aim(e.gamma / 28, (e.beta - zero) / 28); }
  var tb = $('.tilt');
  if (window.DeviceOrientationEvent) {
    if (DeviceOrientationEvent.requestPermission) { if (matchMedia('(hover: none)').matches) { tb.hidden = false; tb.onclick = function () { DeviceOrientationEvent.requestPermission().then(function (r) { if (r === 'granted') addEventListener('deviceorientation', tilt); tb.hidden = true; }).catch(function () { tb.hidden = true; }); }; } }
    else addEventListener('deviceorientation', tilt);
  }

  /* ---- turn the card over ---- */
  var h1 = $('#who');
  card.onclick = function () {
    var up = !card.classList.contains('up'); card.classList.add('go'); card.classList.toggle('up', up);
    setTimeout(function () { card.classList.remove('go'); }, 1000);
    card.setAttribute('aria-label', up ? 'Turn the card face down' : 'Turn your card over');
    if (up) { hero.classList.add('shown'); $('.pull').textContent = 'You pulled ' + h1.dataset.t; $('.tap').hidden = true; var r = card.getBoundingClientRect(); setTimeout(function () { if (me === run) { burst(r.left + r.width / 2, r.top + r.height / 2, 34); } }, 380); }
    stage.classList.add('pop'); setTimeout(function () { stage.classList.remove('pop'); }, 1600);
  };

  /* ---- background: each card has its own weather ---- */
  var cv = $('#fx'), g = cv.getContext('2d'), W, H, dpr, bits = [], sparks = [], light = B.classList.contains('k');
  var fg = light ? CREAM : INK, ac = B.classList.contains('c') ? CREAM : CORAL;
  function size() { dpr = Math.min(2, devicePixelRatio || 1); W = innerWidth; H = innerHeight; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); }
  size(); addEventListener('resize', function () { if (me === run) { size(); if (calm.matches) draw(0); } });
  var R = Math.random, N = Math.round(Math.min(46, W / 14 + 12));
  for (var i = 0; i < N; i++) bits.push({ x: R() * W, y: R() * H, s: .4 + R() * 1, v: .2 + R() * .8, a: R() * 6.28, w: R() * 6.28, c: R() < .3 ? ac : fg, vx: 0, vy: 0 });
  function star(x, y, r, a, c) { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = c; g.beginPath(); for (var k = 0; k < 8; k++) { var q = k % 2 ? r * .24 : r, t = k * Math.PI / 4; g.lineTo(Math.cos(t) * q, Math.sin(t) * q); } g.fill(); g.restore(); }
  function burst(x, y, n) { if (calm.matches) return; for (var k = 0; k < n; k++) { var t = R() * 6.28, v = 2 + R() * 6; sparks.push({ x: x, y: y, vx: Math.cos(t) * v, vy: Math.sin(t) * v, r: 3 + R() * 8, a: R() * 6, l: 1, c: [CORAL, fg, B.classList.contains('p') ? INK : CREAM][k % 3] }); } if (sparks.length > 160) sparks.splice(0, sparks.length - 160); }
  function wrapB(b, m) { if (b.x < -m) b.x = W + m; if (b.x > W + m) b.x = -m; if (b.y < -m) b.y = H + m; if (b.y > H + m) b.y = -m; }
  function away(b, rad, f) { if (!P.on) return; var dx = b.x - P.x, dy = b.y - P.y, d = Math.hypot(dx, dy) || 1; if (d < rad) { b.vx += dx / d * f * (1 - d / rad); b.vy += dy / d * f * (1 - d / rad); } }
  var kinds = {
    pegasus: function (b) { b.x -= b.v * 2.2 + P.rx * 2; b.y += b.v * .5; g.strokeStyle = b.c; g.lineWidth = 1.2; g.globalAlpha = .5; g.beginPath(); g.moveTo(b.x, b.y); g.lineTo(b.x + 26 * b.s, b.y - 6 * b.s); g.stroke(); g.globalAlpha = 1; star(b.x, b.y, 5 * b.s, 0, b.c); },
    /* every star keeps its own spot on a loose grid, drifts a little, and leans at most 26px toward the cursor */
    wand: function (b, t, i) {
      var cols = Math.max(3, Math.round(Math.sqrt(bits.length * W / H))), rows = Math.ceil(bits.length / cols);
      if (b.jx === undefined) { b.jx = .2 + R() * .6; b.jy = .2 + R() * .6; b.ox = b.oy = 0; }
      var hx = (i % cols + b.jx) / cols * W + Math.sin(t / 2600 * b.v + b.w) * 9, hy = (Math.floor(i / cols) + b.jy) / rows * H + Math.cos(t / 3100 * b.v + b.a) * 9;
      var dx = P.x - hx, dy = P.y - hy, d = Math.hypot(dx, dy) || 1, pull = P.on ? Math.min(26, d * .3) * Math.exp(-d / 420) : 0;
      b.ox += (dx / d * pull - b.ox) * .07; b.oy += (dy / d * pull - b.oy) * .07;
      b.x = hx + b.ox; b.y = hy + b.oy;
      star(b.x, b.y, (4 + 4 * Math.sin(t / 700 + b.w)) * b.s + 2, b.w + t / 2400 * b.v, b.c);
    },
    butterfly: function (b, t) { b.w += (R() - .5) * .3; b.vx += Math.cos(b.w) * .05; b.vy += Math.sin(b.w) * .04 - .006; away(b, 130, .9); var f = Math.abs(Math.sin(t / 110 * b.v + b.a)), r = 9 * b.s + 3; g.save(); g.translate(b.x, b.y); g.rotate(Math.atan2(b.vy, b.vx) + 1.57); g.fillStyle = b.c; [-1, 1].forEach(function (d) { g.beginPath(); g.ellipse(d * r * .5 * f, -r * .25, r * .55 * f + .5, r * .6, d * .5, 0, 7); g.ellipse(d * r * .4 * f, r * .45, r * .4 * f + .5, r * .42, 0, 0, 7); g.fill(); }); g.restore(); },
    telescope: function (b, t, i) { b.x += b.v * .12; star(b.x, b.y, 3 + 4 * b.s, 0, b.c); if (P.on) { var d = Math.hypot(b.x - P.x, b.y - P.y); if (d < 190) { g.strokeStyle = ac; g.globalAlpha = 1 - d / 190; g.lineWidth = 1.2; g.beginPath(); g.moveTo(P.x, P.y); g.lineTo(b.x, b.y); g.stroke(); for (var j = 0; j < i; j++) { var o = bits[j]; if (Math.hypot(o.x - b.x, o.y - b.y) < 110 && Math.hypot(o.x - P.x, o.y - P.y) < 190) { g.beginPath(); g.moveTo(o.x, o.y); g.lineTo(b.x, b.y); g.stroke(); } } g.globalAlpha = 1; } } },
    potion: function (b, t) { b.y -= b.v * 1.1; b.x += Math.sin(t / 600 + b.w) * .4; away(b, 110, .7); var r = 4 + 9 * b.s; g.strokeStyle = b.c; g.lineWidth = 1.5; g.beginPath(); g.arc(b.x, b.y, r, 0, 7); g.stroke(); g.beginPath(); g.arc(b.x, b.y, r * .62, 3.5, 4.5); g.stroke(); },
    moon: function (b, t) { if (P.on) { b.vy += (P.y - H / 2) / H * .012 * b.v; b.vx += (P.x - W / 2) / W * .012 * b.v; } var r = (3 + 5 * b.s) * (.7 + .3 * Math.sin(t / 900 + b.w)); if (b.v > .82) { g.fillStyle = b.c; g.beginPath(); g.arc(b.x, b.y, r + 3, 0.6, 5.7); g.quadraticCurveTo(b.x - r * .1, b.y, b.x + (r + 3) * Math.cos(.6), b.y + (r + 3) * Math.sin(.6)); g.fill(); } else star(b.x, b.y, r, 0, b.c); },
    cards: function (b, t) { b.y += b.v * .8; b.a += .008 * b.v; away(b, 130, .8); var w = 13 * b.s + 6, h = w * 1.6, f = Math.cos(t / 900 + b.w); g.save(); g.translate(b.x, b.y); g.rotate(b.a); g.scale(f, 1); g.fillStyle = f > 0 ? INK : CORAL; g.fillRect(-w / 2, -h / 2, w, h); g.strokeStyle = CREAM; g.lineWidth = 1; g.strokeRect(-w / 2 + 2, -h / 2 + 2, w - 4, h - 4); star(0, 0, w * .24, 0, CREAM); g.restore(); }
  };
  function waves(t) { for (var k = 0; k < 11; k++) { var y0 = H * (k + .5) / 11; g.strokeStyle = k % 3 === 1 ? CORAL : CREAM; g.lineWidth = 2; g.globalAlpha = k % 3 === 1 ? .9 : .42; g.beginPath(); for (var x = -10; x <= W + 10; x += 12) { var d = P.on ? Math.exp(-(Math.pow(x - P.x, 2) / 26000 + Math.pow(y0 - P.y, 2) / 30000)) : 0; g.lineTo(x, y0 + Math.sin(x / 62 + t / 900 + k * .8) * (7 + 30 * d) + (y0 - P.y) * d * .35); } g.stroke(); } g.globalAlpha = 1; }
  function draw(t) {
    g.clearRect(0, 0, W, H);
    if (id === 'siren') waves(t);
    else bits.forEach(function (b, i) { b.x += b.vx; b.y += b.vy; b.vx *= .96; b.vy *= .96; wrapB(b, 40); kinds[id](b, t, i); });
    sparks = sparks.filter(function (s) { s.x += s.vx; s.y += s.vy; s.vy += .12; s.vx *= .97; s.a += .12; s.l -= .016; if (s.l > 0) star(s.x, s.y, s.r * s.l + 1, s.a, s.c); return s.l > 0; });
  }
  function frame(t) {
    if (me !== run) return;
    if (!document.hidden && !calm.matches) {
      P.rx += (P.tx - P.rx) * .09; P.ry += (P.ty - P.ry) * .09;
      vars.forEach(function (v) { v.style.setProperty('--rx', P.rx.toFixed(3)); v.style.setProperty('--ry', P.ry.toFixed(3)); });
      draw(t);
    }
    requestAnimationFrame(frame);
  }
  draw(0); requestAnimationFrame(frame);
  all('.win .ly').forEach(function (l) { l.style.setProperty('--d', l.dataset.d); });

  /* ---- sections rise as they arrive ---- */
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
  all('.rv').forEach(function (x) { io.observe(x); });

  /* ---- superpower stamps ---- */
  var tries = all('.try button');
  tries.forEach(function (b) { b.onclick = function () { var on = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', on); var n = tries.filter(function (x) { return x.getAttribute('aria-pressed') === 'true'; }).length; $('.done').textContent = n === tries.length ? 'All three complete. Revisit these practices whenever you need them.' : n ? n + ' of 3 complete.' : 'Choose a practice to try.'; if (on && n === tries.length) { var r = b.getBoundingClientRect(); burst(innerWidth / 2, r.top, 40); } }; });

  /* ---- Cast Your Chart ---- */
  var form = $('#cast'), F = function (k) { return $('#f-' + k); }, place = null, shown = [], act = -1, engine = null;
  var ZG = opt.zodiac, BG = opt.glyphs, SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces'];
  function script(u) { return new Promise(function (ok, no) { var s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = no; document.head.appendChild(s); }); }
  function need() { return engine || (engine = (window.OphiEngine ? Promise.resolve() : script(base + 'tarot/astronomy.js').then(function () { return script(base + 'tarot/engine.js'); })).catch(function (e) { engine = null; throw e; })); }
  function places() { OphiPlaces.load(opt.cities, function () { if (me === run && document.activeElement === F('place') && F('place').value && !place) list(); }).catch(function () { if (me === run && !OphiPlaces.ready()) err('The town list didn\u2019t load. Refresh and try once more.'); }); }
  form.addEventListener('focusin', function () { need().catch(function () {}); places(); }, { once: true });
  var ul = $('#towns'), inp = F('place');
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function list() { shown = OphiPlaces.search(inp.value).slice(0, 7); act = -1; ul.hidden = !shown.length; inp.setAttribute('aria-expanded', !ul.hidden); inp.removeAttribute('aria-activedescendant'); ul.innerHTML = shown.map(function (c, i) { return '<li role="option" id="town' + i + '" aria-selected="false">' + esc(OphiPlaces.label(c)) + '</li>'; }).join(''); }
  function pick(i) { if (!shown[i]) return; place = shown[i]; inp.value = OphiPlaces.label(place); ul.hidden = true; inp.setAttribute('aria-expanded', false); err(''); }
  inp.oninput = function () { place = null; if (OphiPlaces.ready()) list(); };
  inp.onkeydown = function (e) { if (ul.hidden) return; if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); act = (act + (e.key === 'ArrowDown' ? 1 : -1) + shown.length) % shown.length; [].forEach.call(ul.children, function (l, i) { l.setAttribute('aria-selected', i === act); }); inp.setAttribute('aria-activedescendant', 'town' + act); ul.children[act].scrollIntoView({ block: 'nearest' }); } else if (e.key === 'Enter') { e.preventDefault(); pick(act < 0 ? 0 : act); } else if (e.key === 'Escape') ul.hidden = true; };
  ul.onpointerdown = function (e) { e.preventDefault(); }; ul.onclick = function (e) { var l = e.target.closest('li'); if (l) pick([].indexOf.call(ul.children, l)); };
  inp.onblur = function () { setTimeout(function () { ul.hidden = true; inp.setAttribute('aria-expanded', false); }, 150); };
  F('unk').onchange = function () { ['h', 'mi', 'ap'].forEach(function (k) { F(k).disabled = F('unk').checked; }); };
  function err(m) { $('.err').textContent = m; }
  form.onsubmit = function (e) {
    e.preventDefault(); err('');
    var y = +F('y').value, mo = +F('mo').value, d = +F('d').value, unk = F('unk').checked, h = +F('h').value, mi = F('mi').value === '' ? NaN : +F('mi').value;
    var real = new Date(Date.UTC(y, mo - 1, d));
    if (!mo || !d || !y || real.getUTCMonth() !== mo - 1 || real.getUTCDate() !== d) return err('That date doesn\u2019t look right. Check the month, day and year.');
    if (y < 1901 || real > new Date()) return err('Use a year between 1901 and today.');
    if (!unk && (!(h >= 1 && h <= 12) || !(mi >= 0 && mi <= 59))) return err('Add a birth time, or tick \u201cI don\u2019t know my birth time.\u201d');
    if (!place && shown.length && inp.value) pick(0);
    if (!place) return err('Start typing the town, then pick it from the list.');
    var btn = $('.go-b'); btn.textContent = 'Casting\u2026'; btn.disabled = true;
    need().then(function () { if (me !== run) return; read({ y: y, mo: mo, d: d, h: unk ? 12 : h % 12 + (F('ap').value === 'PM' ? 12 : 0), mi: unk ? 0 : mi, tz: place.tz, lat: place.lat, lon: place.lon, timeKnown: !unk }); })
      .catch(function (x) { err('The chart didn\u2019t load. Check your connection and try again.'); if (window.console) console.error(x); })
      .then(function () { btn.textContent = 'Cast my chart'; btn.disabled = false; });
  };
  var ORD = ['First', 'Second', 'Third', 'Fourth', 'Fifth', 'Sixth', 'Seventh', 'Eighth', 'Ninth', 'Tenth', 'Eleventh', 'Twelfth'];
  function find(ch, k) { return ch.points.concat(ch.extras).filter(function (p) { return p.id === k; })[0]; }
  function read(inpt) {
    var E = OphiEngine, T = OPHI_TAROT, D = T[id], ch = E.chart(inpt), rows = [], title, lon, h;
    {
      var p = find(ch, D.body), alt = null; lon = p.lon; h = inpt.timeKnown ? p.house : 0;
      if (!inpt.timeKnown) { var g2 = function (hh, mm) { return find(E.chart(Object.assign({}, inpt, { h: hh, mi: mm, timeKnown: true })), D.body).sign; }, s0 = g2(0, 0), s1 = g2(23, 59); if (s0 !== s1) alt = s0 === p.sign ? s1 : s0; }
      var opp = function (s) { return SIGNS[(s + 6) % 12]; }, head = function (s) { return id === 'cards' ? 'North Node in ' + SIGNS[s] + ', South Node in ' + opp(s) : D.name + ' in ' + SIGNS[s]; };
      if (alt !== null) {
        title = 'Your ' + D.name + ' is in ' + p.signName + ' or ' + SIGNS[alt];
        rows.push(['Two possible signs', D.name + ' changed signs around your date of birth. Without a reliable birth time, more than one result may be possible.']);
      } else title = id === 'cards' ? 'Your North Node is in ' + p.signName + '; your South Node is in ' + opp(p.sign) : 'Your ' + D.name + ' is in ' + p.signName;
      rows.push([head(p.sign), D.signs[p.sign]]);
      if (alt !== null) rows.push([head(alt), D.signs[alt]]);
    }
    if (D.note) rows[rows.length - 1].push(D.note);
    if (h) rows.push([ORD[h - 1] + ' house: ' + T.houseName[h - 1], D.houses[h - 1]]);
    else rows.push(['No birth time', 'A reliable birth time is needed to calculate the houses. You may still be able to explore the sign placement.']);
    $('#rt').textContent = title;
    var rl = $('.rl'); rl.textContent = ''; rows.forEach(function (r) { var d = document.createElement('div'), a = document.createElement('h4'), b = document.createElement('p'); a.textContent = r[0]; b.textContent = r[1]; d.append(a, b); if (r[2]) { var n = document.createElement('p'); n.className = 'fine note'; n.textContent = r[2]; d.append(n); } rl.append(d); });
    form.parentNode.hidden = true; $('.res').hidden = false; wheel(lon, h ? ch.ascSign : null);
    $('.res').scrollIntoView({ block: 'start', behavior: calm.matches ? 'auto' : 'smooth' }); $('#rt').focus({ preventScroll: true });
  }
  $('.again').onclick = function () { $('.res').hidden = true; form.parentNode.hidden = false; form.parentNode.scrollIntoView({ block: 'start' }); };
  function gl(G, x, y, s, rot, fill) { var b = G[1], k = s / Math.max(b[2] - b[0], b[3] - b[1]); return '<g transform="translate(' + x + ' ' + y + ') rotate(' + rot + ') scale(' + k + ' ' + -k + ') translate(' + -(b[0] + b[2]) / 2 + ' ' + -(b[1] + b[3]) / 2 + ')"><path d="' + G[0] + '" fill="' + fill + '"/></g>'; }
  /* the wheel spins and stops with your placement under the arrow */
  function wheel(lon, asc) {
    var s = '', c = 170, pt = function (r, l) { var a = (-90 - l) * Math.PI / 180; return [(c + r * Math.cos(a)).toFixed(2), (c + r * Math.sin(a)).toFixed(2)]; }, i, a, b;
    s += '<circle cx="170" cy="170" r="150" fill="#fffdf8" stroke="#161310" stroke-width="2"/><circle cx="170" cy="170" r="114" fill="none" stroke="#161310" stroke-width="2"/><circle cx="170" cy="170" r="' + (asc === null ? 60 : 84) + '" fill="none" stroke="#161310" stroke-width="1.4"/>';
    var hot = Math.floor(lon / 30);
    a = pt(150, hot * 30); b = pt(150, hot * 30 + 30); var c1 = pt(114, hot * 30 + 30), d1 = pt(114, hot * 30);
    s += '<path d="M' + a + 'A150 150 0 0 0 ' + b + 'L' + c1 + 'A114 114 0 0 1 ' + d1 + 'Z" fill="#ef5334" stroke="#161310" stroke-width="2"/>';
    for (i = 0; i < 12; i++) { a = pt(150, i * 30); b = pt(asc === null ? 114 : 84, i * 30); s += '<path d="M' + a + 'L' + b + '" stroke="#161310" stroke-width="1.4"/>'; a = pt(132, i * 30 + 15); s += gl(ZG[i], a[0], a[1], 23, -(i * 30 + 15), INK); if (asc !== null) { a = pt(98, i * 30 + 15); s += '<text x="' + a[0] + '" y="' + a[1] + '" transform="rotate(' + -(i * 30 + 15) + ' ' + a[0] + ' ' + a[1] + ')" text-anchor="middle" dominant-baseline="central" font-family="KIN668,monospace" font-size="15" fill="#161310">' + ((i - asc + 12) % 12 + 1) + '</text>'; } }
    for (i = 0; i < 72; i++) { a = pt(150, i * 5); b = pt(i % 6 ? 154 : 158, i * 5); s += '<path d="M' + a + 'L' + b + '" stroke="#161310"/>'; }
    var body = OPHI_TAROT[id].body, mark = gl(BG[body], 170, 170, 62, 0, CORAL);
    var W2 = $('.wheel'); W2.innerHTML = '<g class="rot" style="transform-origin:170px 170px;transform:rotate(' + (lon - 700) + 'deg)">' + s + '</g><path d="M158 2h24l-12 24z" fill="#ef5334" stroke="#161310" stroke-width="2" stroke-linejoin="round"/>' + mark;
    W2.getBoundingClientRect(); requestAnimationFrame(function () { requestAnimationFrame(function () { W2.firstChild.style.transform = 'rotate(' + lon + 'deg)'; }); });
    setTimeout(function () { if (me !== run) return; var r = W2.getBoundingClientRect(); burst(r.left + r.width / 2, r.top + 14, 26); }, calm.matches ? 0 : 2600);
  }
}
return { mount: mount };
})();
