/* Place search, taken unchanged from the chart page. The list itself stays in /chart/cities-*.txt. */
window.OphiPlaces = (function () {
'use strict';
/* ---------- places ---------- */
var cities = null, loading = null, regionNames = null, active = -1, shown = [];
try { regionNames = new Intl.DisplayNames(['en'], { type: 'region' }); } catch (e) { }
function fold(s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
/* Search key for a place name: lower case, accents off, punctuation dropped, and the usual short forms spelled one
   way, so "St. John's", "Saint Johns" and "st johns" all meet. */
function skey(s) {
  var t = fold(s);
  if (/^[a-z ]+$/.test(t) && !/(saint|mount|fort|ste)\b/.test(t)) return t;
  return t.replace(/[.'’`,()]/g, '').replace(/[-\/]/g, ' ').replace(/\b(saint|sainte|ste)\b/g, 'st').replace(/\bmount\b/g, 'mt').replace(/\bfort\b/g, 'ft').replace(/\s+/g, ' ').trim();
}
/* province, state and country short forms people type after the town */
var PLACE_ABBR = (function () {
  var m = {}, add = function (cc, list) { list.split(',').forEach(function (x) { var kv = x.split(':'); (m[kv[0]] = m[kv[0]] || []).push([kv[1], cc]); }); };
  add('CA', 'ab:alberta,bc:british columbia,mb:manitoba,nb:new brunswick,nl:newfoundland and labrador,nfld:newfoundland and labrador,ns:nova scotia,nt:northwest territories,nwt:northwest territories,nu:nunavut,on:ontario,ont:ontario,pe:prince edward island,pei:prince edward island,qc:quebec,que:quebec,sk:saskatchewan,sask:saskatchewan,yt:yukon,alta:alberta,man:manitoba');
  add('US', 'al:alabama,ak:alaska,az:arizona,ar:arkansas,ca:california,co:colorado,ct:connecticut,de:delaware,fl:florida,ga:georgia,hi:hawaii,id:idaho,il:illinois,in:indiana,ia:iowa,ks:kansas,ky:kentucky,la:louisiana,me:maine,md:maryland,ma:massachusetts,mi:michigan,mn:minnesota,ms:mississippi,mo:missouri,mt:montana,ne:nebraska,nv:nevada,nh:new hampshire,nj:new jersey,nm:new mexico,ny:new york,nc:north carolina,nd:north dakota,oh:ohio,ok:oklahoma,or:oregon,pa:pennsylvania,ri:rhode island,sc:south carolina,sd:south dakota,tn:tennessee,tx:texas,ut:utah,vt:vermont,va:virginia,wa:washington,wv:west virginia,wi:wisconsin,wy:wyoming,dc:district of columbia');
  [['usa', 'US'], ['us', 'US'], ['america', 'US'], ['united states of america', 'US'], ['uk', 'GB'], ['britain', 'GB'], ['great britain', 'GB'], ['england', 'GB'], ['scotland', 'GB'], ['wales', 'GB'], ['uae', 'AE'], ['holland', 'NL'], ['korea', 'KR'], ['russia', 'RU']].forEach(function (r) { (m[r[0]] = m[r[0]] || []).push(['', r[1]]); });
  return m;
})();
/* The place list comes in four parts, biggest places first. The search starts working as soon as the first part is in,
   and the rest are added in order as they arrive. If the parts cannot be fetched, the single full list is tried. */
var PLACE_HINT = 'Type at least two letters, then pick the town from the list. Add a province, state or country after a comma to narrow it.';
function addPlaces(t) {
  var nl = t.indexOf('\n'), lines = t.slice(nl + 1).split('\n'), i, j, ln, bar, c0, key;
  if (!cities) cities = { tz: t.slice(0, nl).split(','), lines: [], norm: [], alts: [], first: {} };
  for (j = 0; j < lines.length; j++) {
    ln = lines[j]; if (!ln) continue; i = cities.lines.length; bar = ln.indexOf('|'); key = skey(ln.slice(0, bar));
    cities.lines.push(ln); cities.norm.push(key); c0 = key.charAt(0); (cities.first[c0] = cities.first[c0] || []).push(i);
    /* big cities carry their other names in a seventh field */
    c0 = ln.charCodeAt(ln.length - 1); if (c0 < 48 || c0 > 57) { var f = ln.split('|'); if (f.length > 6 && f[6]) cities.alts.push({ i: i, raw: f[6].split(';'), keys: f[6].split(';').map(skey) }); }
  }
}
function parseCity(i) {
  var f = cities.lines[i].split('|'), country = f[2]; try { if (regionNames) country = regionNames.of(f[2]) || f[2]; } catch (e) { }
  return { name: f[0], region: f[1], cc: f[2], country: country, lat: +f[3], lon: +f[4], tz: cities.tz[+f[5]] };
}
/* does this place sit in the province, state or country the person typed? */
function inRegion(c, quals) {
  if (!quals.length) return true;
  var hay = ' ' + fold(c.region + ' ' + c.country) + ' ', cc = c.cc;
  return quals.every(function (q) {
    if (hay.indexOf(' ' + q) >= 0 || cc.toLowerCase() === q) return true;
    return (PLACE_ABBR[q] || []).some(function (a) { return a[1] === cc && (!a[0] || hay.indexOf(' ' + a[0]) >= 0); });
  });
}
/* how far the typed name is from the start of a place name, counting each wrong, missing or extra letter as one */
function nearStart(q, name, max) {
  var m = q.length, n = Math.min(name.length, m + max), prev = [], cur, i, j, best;
  for (j = 0; j <= n; j++) prev[j] = j;
  for (i = 1; i <= m; i++) {
    cur = [i]; best = i;
    for (j = 1; j <= n; j++) { cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (q.charCodeAt(i - 1) === name.charCodeAt(j - 1) ? 0 : 1)); if (cur[j] < best) best = cur[j]; }
    if (best > max) return max + 1; prev = cur;
  }
  best = prev[0]; for (j = 1; j <= n; j++) if (prev[j] < best) best = prev[j];
  return best;
}
/* Finds places for what was typed. Bigger places come first within each step:
   the name as typed, then other names of big cities (Bombay, Peking), then a later word of the name ("Prairie"),
   then near spellings ("Grand Prairie" finds Grande Prairie). A province, state or country can follow the town,
   with or without a comma. */
function searchNamed(name, quals, limit, seen, out) {
  var N = cities.norm, i, c, k, exact = [], pre = [], word = [], take = function (list, note) {
    for (var x = 0; x < list.length && out.length < limit; x++) { var idx = list[x].i !== undefined ? list[x].i : list[x]; if (seen[idx]) continue; c = parseCity(idx); if (!inRegion(c, quals)) continue; seen[idx] = 1; if (list[x].also) c.also = list[x].also; out.push(c); }
  };
  if (name.length < 2) return;
  var cap = quals.length ? 4000 : 60, sp = ' ' + name;
  for (i = 0; i < N.length; i++) {
    k = N[i];
    if (k.lastIndexOf(name, 0) === 0) { if (k.length === name.length) exact.push(i); else if (pre.length < cap) pre.push(i); }
    else if (name.length > 2 && word.length < cap && k.indexOf(sp) > 0) word.push(i);
  }
  /* a big city's other name typed in full (Bombay, Kiev) ranks with exact names, biggest place first */
  var top = exact.map(function (x) { return { i: x }; });
  if (name.length >= 4) cities.alts.forEach(function (a) { var x = a.keys.indexOf(name); if (x >= 0) top.push({ i: a.i, also: a.raw[x] }); });
  top.sort(function (a, b) { return a.i - b.i; });
  if (name.length >= 4) take(top); else pre = exact.concat(pre).sort(function (a, b) { return a - b; });
  take(pre);
  if (out.length < limit) { var al = []; cities.alts.forEach(function (a) { for (var x = 0; x < a.keys.length; x++) if (a.keys[x].lastIndexOf(name, 0) === 0) { al.push({ i: a.i, also: a.raw[x] }); break; } }); take(al); }
  if (out.length < limit) take(word);
  if (out.length < Math.min(limit, 5) && name.length >= 5) {
    var max = name.length > 8 ? 2 : 1, near = [], bucket = cities.first[name.charAt(0)] || [], d;
    for (i = 0; i < bucket.length; i++) { if (seen[bucket[i]]) continue; d = nearStart(name, N[bucket[i]], max); if (d <= max) near.push({ i: bucket[i], d: d }); }
    near.sort(function (a, b) { return a.d - b.d || a.i - b.i; }); take(near);
  }
}
function searchCities(q) {
  var out = [], seen = {}, limit = 10, parts = q.split(','), name = skey(parts[0]), quals = parts.slice(1).map(function (x) { return fold(x).replace(/[.]/g, '').trim(); }).filter(Boolean);
  if (!cities || name.length < 2) return out;
  searchNamed(name, quals, limit, seen, out);
  /* no comma: the last one to three words may be the province or country */
  if (parts.length === 1 && out.length < limit) {
    var w = name.split(' '), k;
    for (k = 1; k <= 3 && k < w.length && out.length < limit; k++) {
      var tail = w.slice(w.length - k), head = w.slice(0, w.length - k).join(' '), q1 = [tail.join(' ')], sub = [];
      searchNamed(head, q1, limit, seen, sub);
      /* "alberta canada": try the tail as two separate qualifiers as well */
      if (!sub.length && k > 1) searchNamed(head, tail, limit, seen, sub);
      sub.forEach(function (c) { if (out.length < limit) out.push(c); });
    }
  }
  /* Nothing by that name in the region typed: offer the same name elsewhere and say so, instead of an empty list.
     Places that match part of what was typed (the right country, say) come first. */
  if (!out.length) {
    var tries = quals.length ? [[name, quals]] : [], ww = name.split(' '), kk, words;
    if (parts.length === 1) for (kk = 1; kk <= 3 && kk < ww.length; kk++) tries.push([ww.slice(0, ww.length - kk).join(' '), ww.slice(ww.length - kk)]);
    for (kk = 0; kk < tries.length && !out.length; kk++) {
      var found = []; searchNamed(tries[kk][0], [], 40, {}, found);
      /* only names that begin as typed: a near spelling in the wrong region is too loose a guess */
      found = found.filter(function (c) { return skey(c.name).lastIndexOf(tries[kk][0], 0) === 0 || c.also; });
      if (!found.length) continue;
      words = tries[kk][1].join(' ').split(' ').filter(Boolean);
      found.forEach(function (c, n) { var hay = ' ' + fold(c.region + ' ' + c.country) + ' '; c.hit = words.filter(function (x) { return hay.indexOf(' ' + x) >= 0 || c.cc.toLowerCase() === x || (PLACE_ABBR[x] || []).some(function (a) { return a[1] === c.cc; }); }).length; c.n = n; });
      found.sort(function (a, b) { return b.hit - a.hit || a.n - b.n; });
      out = found.slice(0, limit); out.elsewhere = tries[kk][1].join(' ');
    }
  }
  return out;
}
function placeLabel(c) { return c.name + (c.region ? ', ' + c.region : '') + (c.cc !== 'US' && c.cc !== 'CA' || !c.region ? ', ' + c.country : ''); }

/* load the four parts in order, biggest places first; onPart runs after each one */
function load(base, onPart) {
  if (loading) return loading;
  loading = [1, 2, 3, 4].reduce(function (chain, n) {
    var f = fetch(base + 'cities-' + n + '.txt').then(function (r) { if (!r.ok) throw new Error('missing part ' + n); return r.text(); });
    f.catch(function () {});
    return chain.then(function () { return f; }).then(function (t) { addPlaces(t); if (onPart) onPart(n); });
  }, Promise.resolve());
  return loading;
}
return { load: load, search: searchCities, label: placeLabel, ready: function () { return !!cities; } };
})();
